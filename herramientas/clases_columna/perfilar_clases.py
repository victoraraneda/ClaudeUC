"""Perfila las columnas STRING de silver_dev (solo agregados: largo, saltos de línea, URL; nunca filas) y propone la clase CORTA / LARGA / LISTA / ENLACE.
Entrada: auditoria_airtable/inventario_silver_dev_2026-12-09.csv (lista de tablas) + exclusiones. Salida: auditoria_airtable/clases_columna_silver_dev_AAAA-MM-DD.csv.
Criterio (sección 1 del documento de limpieza): LARGA mediana>=200 o promedio>=250; CORTA máximo<200 y promedio<100; el resto se decide a mano y se anota.
ENLACE: >=50 % de los valores no nulos empiezan con http(s):// o www., o terminan en extensión de archivo. LISTA: propuesta por nombre cuando hay saltos de línea (verificar).
Lee una muestra de hasta 2.000.000 filas por tabla (TABLESAMPLE ... ROWS): el máximo puede subestimarse en tablas más grandes."""
import csv, datetime as dt, json, os, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "auditoria_airtable"))
from sql import run
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
EX = {"_docs", "airtable_vri", "contrato", "estudiantes", "export_process", "histacademico", "odsmgr", "rplc_gob_datos", "rplc_hrprod", "vicente_f_test", "watermark"}
HOY = dt.date.today().isoformat()
NOM_LARGA = re.compile(r"(descrip|observ|comentar|resumen|detalle|abstract|justific|objetivo|metodolog|fundament|reflexion|bitacora|glosa|nota|texto|contenido|mensaje|motivo)", re.I)
NOM_LISTA = re.compile(r"(palabras?_?clave|keywords?|etiquetas?|tags?|^lista|_lista|listado|tipos?_de)", re.I)
NOM_ENL = re.compile(r"(url|link|enlace|hipervinculo|vinculo|archivo|adjunto|attachment|sitio_?web|pagina_?web|web$)", re.I)


def tablas():
    r = list(csv.DictReader(open(os.path.join(RAIZ, "auditoria_airtable", "inventario_silver_dev_2026-12-09.csv"), encoding="utf-8-sig"), delimiter=";"))
    return [x for x in r if x["esquema"] not in EX and not x["tabla"].lower().startswith("stg_") and x["categoria"] in ("Tabla de datos", "Auxiliar", "Streaming table (ingesta)") and int(x["columnas_string"] or 0) > 0]


def cols_de(esq):
    q = f"SELECT table_name, column_name, ordinal_position FROM silver_dev.information_schema.columns WHERE table_schema='{esq}' AND data_type='STRING' ORDER BY 1,3"
    d = {}
    for t, c, _ in run(q): d.setdefault(t, []).append(c)
    return d


def perfil(esq, tab, cols):
    out = []
    for i in range(0, len(cols), 40):
        ch = cols[i:i + 40]; sel = ["count(*) AS n"]
        for k, c in enumerate(ch):
            q = "`" + c.replace("`", "``") + "`"
            sel += [f"count({q}) AS nn{k}", f"coalesce(max(length({q})),0) AS mx{k}", f"coalesce(round(avg(length({q})),1),0) AS av{k}",
                    f"coalesce(percentile_approx(length({q}),0.5),0) AS md{k}", f"count_if({q} RLIKE '[\r\n\u0085\u2028\u2029]') AS nl{k}",
                    f"count_if(lower(trim({q})) RLIKE '^(https?://|www\\.)') AS ur{k}", f"count_if(lower(trim({q})) RLIKE '\\.(pdf|docx?|xlsx?|pptx?|png|jpe?g|gif|zip|rar|csv|txt)$') AS fx{k}"]
        sql = f"SELECT {', '.join(sel)} FROM (SELECT * FROM silver_dev.`{esq}`.`{tab}` TABLESAMPLE (2000000 ROWS))"
        r = run(sql)[0]; n = int(r[0] or 0)
        for k, c in enumerate(ch):
            b = 1 + k * 7; nn, mx, av, md, nl, ur, fx = (float(x or 0) for x in r[b:b + 7])
            out.append(dict(esquema=esq, tabla=tab, columna=c, filas_muestra=n, no_nulos=int(nn), largo_max=int(mx), largo_prom=av, largo_mediana=int(md), pct_salto=round(100 * nl / nn, 1) if nn else 0, pct_url=round(100 * ur / nn, 1) if nn else 0, pct_archivo=round(100 * fx / nn, 1) if nn else 0))
    return out


def clasificar(x):
    c = x["columna"].lower()
    if x["no_nulos"] == 0:
        cl = "ENLACE" if NOM_ENL.search(c) else ("LISTA" if NOM_LISTA.search(c) else ("LARGA" if NOM_LARGA.search(c) else "CORTA"))
        return cl, "sin datos: propuesta por nombre (verificar)"
    if x["pct_url"] >= 50 or (NOM_ENL.search(c) and x["pct_archivo"] >= 50): return "ENLACE", "por contenido: URL o nombre de archivo"
    if x["pct_salto"] > 0 and NOM_LISTA.search(c): return "LISTA", "propuesta por nombre con saltos de línea (verificar)"
    if x["largo_mediana"] >= 200 or x["largo_prom"] >= 250: return "LARGA", "por largo medido"
    if x["largo_max"] < 200 and x["largo_prom"] < 100: return "CORTA", "por largo medido"
    cl = "LARGA" if (x["pct_salto"] >= 5 or NOM_LARGA.search(c)) else "CORTA"
    return cl, "intermedia, decidida por saltos de línea o nombre (verificar)"


def main():
    ts = tablas(); print("tablas", len(ts), flush=True)
    por = {}
    for t in ts: por.setdefault(t["esquema"], []).append(t["tabla"])
    cols = {e: cols_de(e) for e in por}
    jobs = [(e, t, cols[e][t]) for e in por for t in por[e] if t in cols[e]]
    res = []; fallos = []
    def f(j):
        try: return perfil(*j)
        except Exception as ex: fallos.append((j[0], j[1], str(ex)[:200])); return []
    t0 = time.time()
    with ThreadPoolExecutor(6) as pool:
        for i, r in enumerate(pool.map(f, jobs), 1):
            res += r
            if i % 20 == 0: print(i, "/", len(jobs), int(time.time() - t0), "s", flush=True)
    for x in res: x["clase"], x["criterio"] = clasificar(x)
    ruta = os.path.join(RAIZ, "auditoria_airtable", f"clases_columna_silver_dev_{HOY}.csv")
    cab = ["esquema", "tabla", "columna", "clase", "criterio", "largo_max", "largo_prom", "largo_mediana", "pct_salto", "pct_url", "pct_archivo", "no_nulos", "filas_muestra"]
    with open(ruta, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, cab, delimiter=";", extrasaction="ignore"); w.writeheader(); w.writerows(sorted(res, key=lambda x: (x["esquema"], x["tabla"], x["columna"])))
    json.dump(fallos, open(os.path.join(tempfile.gettempdir(), "clases_fallos.json"), "w"), ensure_ascii=False)
    print("OK", len(res), "columnas;", len(fallos), "tablas con error", flush=True)


if __name__ == "__main__": main()
