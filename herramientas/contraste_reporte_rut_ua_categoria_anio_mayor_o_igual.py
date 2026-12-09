"""Contraste del reporte de solicitudes de nombramiento (xlsx) contra gold_dev.academico.decretos y silver_dev.decretos (decrees_requests + decrees_dn_current),
por la llave RUT + NOMBRE de la unidad académica + NOMBRE de la categoría académica (sin año). Solo solicitudes con Estado solicitud = Finalizado.
Sobre el año de la fecha fin no se exige igualdad: se verifica que el año del reporte sea MAYOR O IGUAL al año que está en gold o en silver.
Por llave, año del reporte = el mayor año de fecha fin de sus filas; año de la fuente = el mayor año de fecha fin de sus filas (en conjunto: el mayor entre gold y silver).
Cumple si año del reporte >= año de la fuente. Se contrasta contra gold, silver y gold + silver en conjunto.
Solo lectura y solo agregados: el Excel no lleva RUT ni nombres de personas (solo números de solicitud y nombres de unidades y categorías).
Uso: python -X utf8 herramientas/contraste_reporte_rut_ua_categoria_anio_mayor_o_igual.py RUTA_REPORTE SALIDA.xlsx"""
import sys, os, re, unicodedata, openpyxl, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "auditoria_airtable"))
from sql import run
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

f, salida = sys.argv[1], sys.argv[2]


def norm(s):
    if s is None or (isinstance(s, float) and pd.isna(s)): return ""
    t = unicodedata.normalize("NFD", str(s)); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", t).strip().lower()


ws = openpyxl.load_workbook(open(f, "rb"), read_only=True, data_only=True).worksheets[0]
it = ws.iter_rows(values_only=True); hdr = next(it)
keep = [i for i, h in enumerate(hdr) if h not in ("Nombre", "Email", "Sexo", "País")]
r = pd.DataFrame([[x[i] for i in keep] for x in it], columns=[hdr[i] for i in keep])
r = r[r["Estado solicitud"] == "Finalizado"].copy(); ET = sorted(r.Etapa.unique())
yr = lambda s: pd.to_datetime(s, format="%d/%m/%Y", errors="coerce").dt.year
R = pd.DataFrame({"rut": r.RUT.str.replace(".", "", regex=False).str.split("-").str[0], "ua": r["UA"].map(norm), "cat": r["Categoría"].map(norm), "anio": yr(r["Fecha fin DN"]).astype("Int64"),
                  "id": r["Nro solicitud"].astype(int), "etapa": r.Etapa, "fsol": r["Fecha solicitud"], "tipo": r["Tipo nombramiento"], "ua_nombre": r["UA"], "cat_nombre": r["Categoría"], "nd": r["Nro decreto"]})
K = ["rut", "ua", "cat"]
rows = []
for k in range(8): rows += run(f"SELECT cast(rut_academico AS STRING), unidad_academica, categoria_academica, cast(year(fecha_fin_decreto) AS STRING), estado_nombramiento, cast(id_decreto AS STRING) FROM gold_dev.academico.decretos WHERE mod(id_decreto,8)={k}")
G = pd.DataFrame(rows, columns=K + ["anio", "estado", "id_gold"]); G = G[G.estado.isin(ET)].copy()
rows = []
for tb in ["decrees_requests", "decrees_dn_current"]:
    for k in range(8): rows += run(f"SELECT rut_empleado, nombre_unidad_academica, nombre_categoria, substr(fecha_fin,1,4), nombre_estado, codigo_unidad_academica, codigo_categoria, solicitud_fecha_inicio, fecha_fin, fecha_actualizacion_silver, '{tb}' FROM silver_dev.decretos.{tb} WHERE mod(abs(hash(rut_empleado)),8)={k}")
S0 = pd.DataFrame(rows, columns=K + ["anio", "estado", "cua", "ccat", "fs", "ff", "act", "tabla"]); S0 = S0[S0.estado.isin(ET)].copy()
S0["_k"] = S0[["rut", "fs", "ccat", "cua", "ff"]].astype(str).agg("|".join, axis=1)
S = S0[S0.act == S0.groupby("_k").act.transform("max")].drop_duplicates(["_k", "estado", "tabla"]).copy()  # última versión de cada solicitud
for D in (G, S):
    D["ua"] = D.ua.map(norm); D["cat"] = D.cat.map(norm); D["anio"] = pd.to_numeric(D.anio, errors="coerce")
mx = lambda df: df.groupby(K).anio.max().rename("anio_max")
nf = lambda df: df.groupby(K).size().rename("filas")
rk = pd.concat([mx(R.assign(anio=R.anio.astype(float))), nf(R)], axis=1).reset_index().rename(columns={"anio_max": "anio_reporte", "filas": "filas_reporte"})
gk = pd.concat([mx(G), nf(G)], axis=1).reset_index().rename(columns={"anio_max": "anio_gold", "filas": "filas_gold"})
sk = pd.concat([mx(S), nf(S)], axis=1).reset_index().rename(columns={"anio_max": "anio_silver", "filas": "filas_silver"})
M = rk.merge(gk, on=K, how="outer", indicator="_g").rename(columns={"_g": "m_gold"}).merge(sk, on=K, how="outer", indicator="_s")
M["anio_conjunto"] = M[["anio_gold", "anio_silver"]].max(axis=1)
M["en_reporte"] = M.filas_reporte.notna(); M["en_gold"] = M.filas_gold.notna(); M["en_silver"] = M.filas_silver.notna(); M["en_conjunto"] = M.en_gold | M.en_silver
n = lambda x: f"{x:,}".replace(",", ".")
resumen = [["Alcance", "Reporte con Estado solicitud «Finalizado»; en gold y silver, los estados de sus etapas: " + ", ".join(ET), ""],
           ["Llave de contraste", "RUT + nombre de la unidad académica + nombre de la categoría académica (sin año)", "Nombres sin tildes ni mayúsculas; no se usan códigos, número de solicitud ni id_decreto"],
           ["Regla del año", "Cumple si el año de la fecha fin del reporte es mayor o igual al de la fuente", "Por llave: mayor año de fecha fin del reporte frente al mayor año de la fuente (en conjunto: el mayor entre gold y silver)"],
           ["Reporte", len(R), f"{n(int(M.en_reporte.sum()))} llaves distintas"]]
res_cols = {}
for nombre, col_en, col_anio in [("gold_dev.academico.decretos", "en_gold", "anio_gold"), ("silver_dev.decretos (requests + dn_current, última versión)", "en_silver", "anio_silver"), ("gold + silver en conjunto", "en_conjunto", "anio_conjunto")]:
    rep = M[M.en_reporte]; ambos = rep[rep[col_en]]
    cumple = ambos[ambos.anio_reporte >= ambos[col_anio]]; no = ambos[ambos.anio_reporte < ambos[col_anio]]
    sin = rep[~rep[col_en]]; solo_f = M[(~M.en_reporte) & M[col_en]]
    filas_r = lambda d: int(d.filas_reporte.sum())
    resumen += [[f"— {nombre}", "", ""],
                ["   Llaves en ambos", len(ambos), f"cumplen (año del reporte ≥ año de la fuente): {n(len(cumple))}; no cumplen (año del reporte menor): {n(len(no))}"],
                ["   Llaves solo en el reporte (no están en la fuente)", len(sin), f"{n(filas_r(sin))} filas del reporte"],
                ["   Llaves solo en la fuente (no están en el reporte)", len(solo_f), ""]]
    print(nombre, "| llaves reporte", len(rep), "| en ambos", len(ambos), "| cumplen", len(cumple), "| no cumplen", len(no), "| no están", len(sin), "(", filas_r(sin), "filas) | solo fuente", len(solo_f))
    res_cols[col_en] = (cumple, no, sin)
# lista de solicitudes del reporte para verificar
Rk = R.merge(M[K + ["anio_reporte", "anio_gold", "anio_silver", "anio_conjunto", "en_gold", "en_silver", "en_conjunto"]], on=K, how="left")
def motivo(row, en, an):
    if not row[en]: return "no está"
    if row.anio_reporte < row[an]: return "año del reporte menor"
    return ""
Rk["gold"] = Rk.apply(lambda w: motivo(w, "en_gold", "anio_gold"), axis=1); Rk["silver"] = Rk.apply(lambda w: motivo(w, "en_silver", "anio_silver"), axis=1); Rk["conjunto"] = Rk.apply(lambda w: motivo(w, "en_conjunto", "anio_conjunto"), axis=1)
lista = Rk[(Rk.gold != "") | (Rk.silver != "") | (Rk.conjunto != "")].copy()
num = lambda x: "" if pd.isna(x) else int(x)
lista_t = pd.DataFrame({"Nro solicitud": lista.id, "Contra gold": lista.gold, "Contra silver": lista.silver, "Contra gold + silver": lista.conjunto, "Año fecha fin (esta solicitud)": lista.anio.map(num), "Año máx. del reporte en la llave": lista.anio_reporte.map(num), "Año máx. en gold": lista.anio_gold.map(num), "Año máx. en silver": lista.anio_silver.map(num),
                        "Etapa": lista.etapa, "Fecha solicitud": lista.fsol, "Tipo nombramiento": lista.tipo, "Unidad académica": lista.ua_nombre, "Categoría": lista.cat_nombre, "Nro decreto": lista.nd}).sort_values("Nro solicitud")
for c in ["Contra gold", "Contra silver", "Contra gold + silver"]: print(c, lista_t[c].value_counts().to_dict())
# distribución de diferencias de año en las llaves que no cumplen
dif = []
for nombre, col_en, col_anio in [("gold", "en_gold", "anio_gold"), ("silver", "en_silver", "anio_silver"), ("gold + silver", "en_conjunto", "anio_conjunto")]:
    a = M[M.en_reporte & M[col_en]]; d = (a[col_anio] - a.anio_reporte)[a.anio_reporte < a[col_anio]]
    dif.append([nombre, len(d), int(d.min()) if len(d) else "", float(d.median()) if len(d) else "", int(d.max()) if len(d) else "", int((d == 1).sum()), int((d.between(2, 5)).sum()), int((d > 5).sum())])
dif_t = pd.DataFrame(dif, columns=["Fuente", "Llaves donde el reporte tiene año menor", "Mínimo de años de diferencia", "Mediana", "Máximo", "1 año", "de 2 a 5 años", "más de 5 años"])
print(dif_t.to_string())
solo_gold = M[(~M.en_reporte) & M.en_gold]
with pd.ExcelWriter(salida, engine="openpyxl") as w:
    pd.DataFrame(resumen, columns=["Qué se compara", "Cantidad", "Detalle"]).to_excel(w, sheet_name="Resumen", index=False)
    dif_t.to_excel(w, sheet_name="Diferencia de años", index=False)
    lista_t.to_excel(w, sheet_name="Reporte a verificar (nro sol)", index=False)
    pd.DataFrame({"Unidad académica": solo_gold.ua, "Categoría": solo_gold.cat, "Año máx. en gold": solo_gold.anio_gold.map(num), "Filas en gold": solo_gold.filas_gold.map(num)}).groupby(["Unidad académica", "Categoría", "Año máx. en gold"], as_index=False)["Filas en gold"].sum().to_excel(w, sheet_name="Solo en gold (resumen)", index=False)
    for sh in w.book.worksheets:
        for c in sh[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F3864")
        for i, col in enumerate(sh.columns, 1): sh.column_dimensions[get_column_letter(i)].width = min(110, max(14, max(len(str(c.value or "")) for c in list(col)[:200]) + 2))
        sh.freeze_panes = "A2"
print("excel ok")
