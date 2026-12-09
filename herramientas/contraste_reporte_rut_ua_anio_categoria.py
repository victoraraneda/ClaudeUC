"""Contraste del reporte de solicitudes de nombramiento (xlsx) contra gold_dev.academico.decretos y silver_dev.decretos (decrees_requests + decrees_dn_current),
por la llave: RUT + NOMBRE de la unidad académica + año de la fecha fin + NOMBRE de la categoría académica (no los códigos). Solo solicitudes con Estado solicitud = Finalizado.
Se contrasta el reporte con gold, con silver y con gold + silver en conjunto (unión de llaves; filas = el mayor de los dos).
Los nombres se normalizan (minúsculas, sin tildes, espacios simples). Solo lectura y solo agregados: el Excel no lleva RUT, nombres de personas ni correos
(solo nombres de unidades y categorías, que no son datos personales).
Uso: python -X utf8 herramientas/contraste_reporte_rut_ua_anio_categoria.py RUTA_REPORTE SALIDA.xlsx"""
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
R = pd.DataFrame({"rut": r.RUT.str.replace(".", "", regex=False).str.split("-").str[0], "ua": r["UA"].map(norm), "anio_ff": yr(r["Fecha fin DN"]).astype("Int64").astype(str), "cat": r["Categoría"].map(norm), "id": r["Nro solicitud"].astype(int), "etapa": r.Etapa, "fsol": r["Fecha solicitud"], "tipo": r["Tipo nombramiento"], "ua_nombre": r["UA"], "cat_nombre": r["Categoría"], "nd": r["Nro decreto"]})
K = ["rut", "ua", "anio_ff", "cat"]
rows = []
for k in range(8): rows += run(f"SELECT cast(rut_academico AS STRING), unidad_academica, cast(year(fecha_fin_decreto) AS STRING), categoria_academica, estado_nombramiento, cast(id_decreto AS STRING) FROM gold_dev.academico.decretos WHERE mod(id_decreto,8)={k}")
G = pd.DataFrame(rows, columns=K + ["estado", "id_gold"]); G = G[G.estado.isin(ET)].copy()
rows = []
for tb in ["decrees_requests", "decrees_dn_current"]:
    for k in range(8): rows += run(f"SELECT rut_empleado, nombre_unidad_academica, substr(fecha_fin,1,4), nombre_categoria, nombre_estado, codigo_unidad_academica, codigo_categoria, solicitud_fecha_inicio, fecha_fin, fecha_actualizacion_silver, '{tb}' FROM silver_dev.decretos.{tb} WHERE mod(abs(hash(rut_empleado)),8)={k}")
S0 = pd.DataFrame(rows, columns=K + ["estado", "cua", "ccat", "fs", "ff", "act", "tabla"]); S0 = S0[S0.estado.isin(ET)].copy()
S0["_k"] = S0[["rut", "fs", "ccat", "cua", "ff"]].astype(str).agg("|".join, axis=1)  # una solicitud = RUT + fecha de solicitud + categoría + unidad + fecha fin; se queda la última versión
S = S0[S0.act == S0.groupby("_k").act.transform("max")].drop_duplicates(["_k", "estado", "tabla"]).copy()
for D in (G, S): D["ua"] = D.ua.map(norm); D["cat"] = D.cat.map(norm)
cuenta = lambda df: df.groupby(K).size().rename("n").reset_index()
cR, cG, cS = cuenta(R), cuenta(G), cuenta(S)
kset = lambda df: set(map(tuple, df[K].values))
kG, kS = kset(cG), kset(cS)
R["_k"] = list(map(tuple, R[K].values))
R["sin_gold"] = ~R._k.isin(kG); R["sin_silver"] = ~R._k.isin(kS); R["sin_ninguno"] = R.sin_gold & R.sin_silver
cGS = pd.concat([cG, cS]).groupby(K).n.max().reset_index()  # en conjunto: filas = el mayor de los dos lados
n = lambda x: f"{x:,}".replace(",", ".")
resumen = [["Alcance", "Reporte con Estado solicitud «Finalizado»; en gold y silver, los estados de sus etapas: " + ", ".join(ET), ""],
           ["Llave de contraste", "RUT + nombre de la unidad académica + año de la fecha fin + nombre de la categoría académica", "Nombres sin tildes ni mayúsculas; no se usan códigos, número de solicitud ni id_decreto"],
           ["Reporte", len(R), f"{n(len(cR))} llaves distintas; {n(int((cR.n > 1).sum()))} llaves con más de una fila"]]
hojas = {}
for nombre, D, c in [("gold_dev.academico.decretos", G, cG), ("silver_dev.decretos (requests + dn_current, última versión)", S, cS), ("gold + silver en conjunto (unión de llaves)", None, cGS)]:
    m = cR.merge(c, on=K, how="outer", suffixes=("_reporte", "_otro"), indicator=True)
    both = m[m._merge == "both"]; solo_r = m[m._merge == "left_only"]; solo_o = m[m._merge == "right_only"]
    igual = int((both.n_reporte == both.n_otro).sum()); mas_r = int((both.n_reporte > both.n_otro).sum()); mas_o = int((both.n_reporte < both.n_otro).sum())
    filas_dif = int((both.n_reporte - both.n_otro).abs().sum())
    nf = len(D) if D is not None else int(c.n.sum())
    print(nombre, "| filas", nf, "| llaves", len(c), "| en ambos", len(both), "| igual nº filas", igual, "| reporte más", mas_r, "| fuente más", mas_o, "| solo reporte", len(solo_r), "(", int(solo_r.n_reporte.sum()), "filas) | solo fuente", len(solo_o), "(", int(solo_o.n_otro.sum()), "filas)")
    resumen += [[f"— {nombre}", nf, f"{n(len(c))} llaves distintas"],
                ["   Llaves en ambos", len(both), f"mismo nº de filas: {n(igual)}; el reporte tiene más filas: {n(mas_r)}; la fuente tiene más filas: {n(mas_o)} (diferencia total en esas llaves: {n(filas_dif)} filas)"],
                ["   Llaves solo en el reporte", len(solo_r), f"{n(int(solo_r.n_reporte.sum()))} filas del reporte"],
                ["   Llaves solo en la fuente", len(solo_o), f"{n(int(solo_o.n_otro.sum()))} filas de la fuente"]]
    pr = solo_r.groupby("anio_ff").n_reporte.sum().rename("filas solo en el reporte"); po = solo_o.groupby("anio_ff").n_otro.sum().rename("filas solo en la fuente")
    hojas["Por año · " + nombre.split(" ")[0].replace("_dev.", " ").replace("gold + silver", "gold+silver")[:20]] = pd.concat([pr, po], axis=1).fillna(0).astype(int).reset_index().rename(columns={"anio_ff": "Año fecha fin"})
    print("   solo reporte por año (top)", pr.sort_values(ascending=False).head(4).to_dict(), "| solo fuente por año (top)", po.sort_values(ascending=False).head(4).to_dict())
# listas para verificar: números de solicitud del reporte cuya llave no está en gold, en silver o en ninguno de los dos
lista = R[R.sin_gold | R.sin_silver].copy()
lista_t = pd.DataFrame({"Nro solicitud": lista.id, "No está en gold": lista.sin_gold.map({True: "sí", False: ""}), "No está en silver": lista.sin_silver.map({True: "sí", False: ""}), "No está en ninguno": lista.sin_ninguno.map({True: "sí", False: ""}),
                        "Etapa": lista.etapa, "Fecha solicitud": lista.fsol, "Tipo nombramiento": lista.tipo, "Unidad académica": lista.ua_nombre, "Categoría": lista.cat_nombre, "Año fecha fin": lista.anio_ff, "Nro decreto": lista.nd}).sort_values("Nro solicitud")
kR = set(map(tuple, cR[K].values))
G["_k"] = list(map(tuple, G[K].values)); solo_gold = G[~G._k.isin(kR)]
solo_gold_t = pd.DataFrame({"id_decreto (gold)": solo_gold.id_gold.astype(int), "Estado en gold": solo_gold.estado, "Unidad académica": solo_gold.ua, "Categoría": solo_gold.cat, "Año fecha fin": solo_gold.anio_ff}).sort_values("id_decreto (gold)")
print("para verificar: reporte sin gold", int(R.sin_gold.sum()), "| sin silver", int(R.sin_silver.sum()), "| sin ninguno", int(R.sin_ninguno.sum()), "| solo gold (filas)", len(solo_gold))
# solapamiento gold vs silver
mg = cG.merge(cS, on=K, how="outer", suffixes=("_gold", "_silver"), indicator=True)
resumen += [["— gold contra silver (solo para referencia)", "", ""], ["   Llaves en ambos", int((mg._merge == "both").sum()), f"solo en gold: {n(int((mg._merge == 'left_only').sum()))}; solo en silver: {n(int((mg._merge == 'right_only').sum()))}"]]
# nombres de unidad y categoría sin pareja (catálogos, sin datos personales)
def cat_names(col):
    a = R[col].value_counts().rename("filas reporte"); g = G[col].value_counts().rename("filas gold"); s = S[col].value_counts().rename("filas silver")
    t = pd.concat([a, g, s], axis=1).fillna(0).astype(int).reset_index().rename(columns={"index": col, col: col})
    t.columns = [col] + list(t.columns[1:]); t["en reporte"] = t["filas reporte"] > 0; t["en gold"] = t["filas gold"] > 0; t["en silver"] = t["filas silver"] > 0
    return t[~(t["en reporte"] & t["en gold"] & t["en silver"])].sort_values("filas reporte", ascending=False)
nu, nc = cat_names("ua"), cat_names("cat")
print("nombres de unidad sin pareja en alguna fuente:", len(nu), "| de categoría:", len(nc))
with pd.ExcelWriter(salida, engine="openpyxl") as w:
    pd.DataFrame(resumen, columns=["Qué se compara", "Cantidad", "Detalle"]).to_excel(w, sheet_name="Resumen", index=False)
    for nm, t in hojas.items(): t.to_excel(w, sheet_name=nm[:31], index=False)
    lista_t.to_excel(w, sheet_name="Reporte sin pareja (nro solicitud)", index=False)
    solo_gold_t.to_excel(w, sheet_name="Solo en gold (id_decreto)", index=False)
    nu.rename(columns={"ua": "Nombre de unidad (normalizado)"}).to_excel(w, sheet_name="Unidades sin pareja", index=False)
    nc.rename(columns={"cat": "Nombre de categoría (normalizado)"}).to_excel(w, sheet_name="Categorías sin pareja", index=False)
    for sh in w.book.worksheets:
        for c in sh[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F3864")
        for i, col in enumerate(sh.columns, 1): sh.column_dimensions[get_column_letter(i)].width = min(110, max(14, max(len(str(c.value or "")) for c in list(col)[:200]) + 2))
        sh.freeze_panes = "A2"
print("excel ok")
