"""Compara el reporte de solicitudes de nombramiento (xlsx) contra gold_dev.academico.decretos USANDO LA LLAVE COMPUESTA (RUT + fecha de solicitud + código de categoría + código de unidad + fecha fin), sin usar el número de solicitud ni id_decreto, solo para las etapas «Firmado» y «Aprobado Nivel III» del reporte.
Solo lectura y solo agregados: el Excel de salida lleva números de solicitud y valores no personales; nunca RUT, nombres ni correos (los datos del archivo y de gold quedan solo en memoria).
Uso: python -X utf8 herramientas/comparar_reporte_decretos.py RUTA_REPORTE SALIDA.xlsx"""
import sys, os, openpyxl, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "auditoria_airtable"))
from sql import run
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

f, salida = sys.argv[1], sys.argv[2]
ETAPAS = sys.argv[3].split(",") if len(sys.argv) > 3 else ["Firmado", "Aprobado Nivel III"]  # etapas del reporte (y estados de gold) a comparar
ws = openpyxl.load_workbook(open(f, "rb"), read_only=True, data_only=True).worksheets[0]
it = ws.iter_rows(values_only=True); hdr = next(it)
keep = [i for i, h in enumerate(hdr) if h not in ("Nombre", "Email", "Sexo", "País")]
r = pd.DataFrame([[x[i] for i in keep] for x in it], columns=[hdr[i] for i in keep])
total_reporte = len(r)
r0 = r
if ETAPAS and ETAPAS[0].startswith("estado="):  # filtro por la columna «Estado solicitud» (p. ej. estado=Finalizado); las etapas salen de lo que haya en esas filas
    ESTADO = ETAPAS[0].split("=", 1)[1]; r = r[r["Estado solicitud"] == ESTADO].copy(); ETAPAS = sorted(r["Etapa"].unique())
    print("Estado solicitud =", ESTADO, "| etapas presentes:", r["Etapa"].value_counts().to_dict())
else:
    ESTADO = None; r = r[r["Etapa"].isin(ETAPAS) & (r["Estado solicitud"] != "Rechazado")].copy()
if not ESTADO: print("omitidas por Estado solicitud = Rechazado:", int(((r0["Estado solicitud"] == "Rechazado") & r0["Etapa"].isin(ETAPAS)).sum()), "(de las filas en etapa Firmado o Aprobado Nivel III)")
cols = ["id_decreto", "numero_decreto", "rut_academico", "estado_nombramiento", "id_categoria_academica", "categoria_academica", "planta_academica", "tipo_nombramiento", "id_unidad_academica", "id_nombramiento_compartido", "fecha_inicio_decreto", "fecha_fin_decreto", "solicitud_fecha_inicio", "solicitud_fecha_aprobado_nivel_ii", "solicitud_fecha_aprobado_nivel_iii", "solicitud_fecha_aprobado_firmado"]
q = "SELECT " + ",".join(f"cast({c} AS STRING)" for c in cols) + " FROM gold_dev.academico.decretos WHERE mod(id_decreto,8)={k}"
rows = []
for k in range(8): rows += run(q.format(k=k))
g = pd.DataFrame(rows, columns=cols)
r["id"] = r["Nro solicitud"].astype(int); g["id"] = g.id_decreto.astype(int)
g_todo = g.copy(); g = g[g.estado_nombramiento.isin(ETAPAS)].copy()
d = lambda s: pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")
R = pd.DataFrame({"id": r.id, "Etapa": r.Etapa, "rut": r["RUT"].str.replace(".", "", regex=False).str.split("-").str[0].astype("int64"), "nd": pd.to_numeric(r["Nro decreto"], errors="coerce"),
    "cat": pd.to_numeric(r["Cod categoría"]), "ua": pd.to_numeric(r["Cod UA"]), "fi": d(r["Fecha inicio DN"]), "ff": d(r["Fecha fin DN"]), "fs": d(r["Fecha solicitud"]), "f2": d(r["Fecha aprobación nivel 2"]), "f3": d(r["Fecha aprobación DN"]),
    "pl": r["Tipo Planta"].str.lower(), "tn": r["Tipo nombramiento"].str.strip().str.lower(), "nc": pd.to_numeric(r["Nombramiento Compartido"], errors="coerce"),
    "anio": r["Año decreto"], "nd_txt": r["Nro decreto"], "fsol": r["Fecha solicitud"], "codcat": r["Cod categoría"], "tplanta": r["Tipo Planta"], "codua": r["Cod UA"], "tipo": r["Tipo nombramiento"]})
G = pd.DataFrame({"id_gold": g.id, "rut": pd.to_numeric(g.rut_academico), "nd": pd.to_numeric(g.numero_decreto), "cat": pd.to_numeric(g.id_categoria_academica), "ua": pd.to_numeric(g.id_unidad_academica),
    "fi": pd.to_datetime(g.fecha_inicio_decreto), "ff": pd.to_datetime(g.fecha_fin_decreto), "fs": pd.to_datetime(g.solicitud_fecha_inicio), "f2": pd.to_datetime(g.solicitud_fecha_aprobado_nivel_ii), "f3": pd.to_datetime(g.solicitud_fecha_aprobado_nivel_iii),
    "pl": g.planta_academica.str.lower(), "tn": g.tipo_nombramiento.str.strip().str.lower(), "nc": pd.to_numeric(g.id_nombramiento_compartido), "estado": g.estado_nombramiento})
ks = lambda df: df[["rut", "fs", "cat", "ua", "ff"]].astype(str).agg("|".join, axis=1)
R["k"] = ks(R); G["k"] = ks(G)
sr, sg = set(R.k), set(G.k)
dups = set(G.k.value_counts()[lambda s: s > 1].index)  # llaves repetidas en gold
M = R.merge(G.drop(columns=["rut", "fs", "cat", "ua", "ff"]), on="k", suffixes=("_r", "_g"))


def difs(c):
    a, b = M[c + "_r"], M[c + "_g"]; eq = (a == b) | (a.isna() & b.isna())
    ok = eq.groupby(M.id).any(); bad = ok[~ok].index
    return M[M.id.isin(bad)].drop_duplicates("id")


campos = {"nd": "Nº de decreto", "fi": "Fecha inicio del decreto", "nc": "Nombramiento compartido", "pl": "Tipo de planta", "tn": "Tipo de nombramiento", "f2": "Fecha aprobación nivel II", "f3": "Fecha aprobación nivel III"}  # RUT, fecha de solicitud, categoría, unidad y fecha fin están en la llave
D = {c: difs(c) for c in campos}
g_todo_k = set(pd.DataFrame({"rut": pd.to_numeric(g_todo.rut_academico), "fs": pd.to_datetime(g_todo.solicitud_fecha_inicio), "cat": pd.to_numeric(g_todo.id_categoria_academica), "ua": pd.to_numeric(g_todo.id_unidad_academica), "ff": pd.to_datetime(g_todo.fecha_fin_decreto)}).pipe(ks))
otro_estado = R[(~R.k.isin(sg)) & R.k.isin(g_todo_k)]
print("de las que faltan, existen en gold con otro estado:", len(otro_estado))
falta = R[~R.k.isin(sg)]; solog = G[~G.k.isin(sr)]
ok_est = (M.Etapa == M.estado).groupby(M.id).any(); est = M[M.id.isin(ok_est[~ok_est].index)].drop_duplicates("id")
print("archivo", total_reporte, "| en alcance", len(R), dict(R.Etapa.value_counts()), "| gold filas", len(G), "llaves", G.k.nunique(), dict(G.estado.value_counts()))
print("comunes", M.id.nunique(), "| solo reporte", len(falta), dict(falta.Etapa.value_counts()), "| solo gold", len(solog))
print("falta: sin nº decreto", int((falta.nd_txt == "-").sum()), "| desde 2026-10-01", int((falta.fs >= "2026-10-01").sum()), "| antes de 2026", int((falta.fs < "2026-01-01").sum()), "| año decreto", falta.anio.value_counts().head(5).to_dict())
print("solo gold", dict(solog.estado.value_counts()), solog.fs.min().date(), solog.fs.max().date())
print("estado distinto", len(est), {f"{a}->{b}": n for (a, b), n in est.groupby(["Etapa", "estado"]).size().items()})
for c in campos: print(campos[c], len(D[c]))
print("llaves repetidas en gold", len(dups), "| filas extra", len(G) - G.k.nunique())
nd = D["nd"]; print("nd: reporte vacío", int(nd.nd_r.isna().sum()), "gold vacío", int(nd.nd_g.isna().sum()), "| difiere estado", int((nd.Etapa != nd.estado).sum()))
nc = D["nc"]; print("nc: reporte vacío", int(nc.nc_r.isna().sum()), "gold vacío", int(nc.nc_g.isna().sum()))
fm = lambda x: "(vacío)" if pd.isna(x) else str(x)[:10]
rws = []
for c in campos:
    for _, w in D[c].iterrows():
        rws.append([campos[c], int(w.id), w.Etapa, w.estado, "" if c == "rut" else fm(w[c + "_r"]), "" if c == "rut" else fm(w[c + "_g"]), "sí" if w.k in dups else ""])
dif_t = pd.DataFrame(rws, columns=["Campo", "Nro solicitud (reporte)", "Etapa (reporte)", "Estado (gold)", "Valor reporte", "Valor gold", "llave repetida en gold"])
falta_t = pd.DataFrame({"Nro solicitud": falta.id, "Etapa (reporte)": falta.Etapa, "Tipo nombramiento": falta.tipo, "Año decreto": falta.anio, "Nro decreto": falta.nd_txt, "Fecha solicitud": falta.fsol, "Cod categoría": falta.codcat, "Tipo planta": falta.tplanta, "Cod UA": falta.codua}).sort_values("Nro solicitud")
solog_t = pd.DataFrame({"id_decreto (solo informativo)": solog.id_gold, "estado_nombramiento": solog.estado, "numero_decreto": solog.nd, "solicitud_fecha_inicio": solog.fs, "fecha_inicio_decreto": solog.fi, "fecha_fin_decreto": solog.ff, "id_categoria": solog.cat, "id_unidad": solog.ua}).sort_values("id_decreto (solo informativo)")
est_t = pd.DataFrame({"Nro solicitud": est.id, "Etapa (reporte)": est.Etapa, "Estado gold": est.estado, "Año decreto": est.anio, "Nro decreto": est.nd_txt, "Fecha solicitud": est.fsol, "Fecha aprobación nivel III en gold": est.f3_g}).sort_values("Nro solicitud")
n = lambda x: f"{x:,}".replace(",", ".")
res = [["Alcance", (f"Solo solicitudes del reporte con Estado solicitud «{ESTADO}» (etapas: " + ", ".join(ETAPAS) + "); en gold, solo esos estados" if ESTADO else "Solo solicitudes del reporte con Etapa en: " + ", ".join(ETAPAS) + " y Estado solicitud distinto de «Rechazado»; en gold, solo esos estados"), ""],
       ["Filas del archivo completo", total_reporte, "Solo se usan las de Etapa Firmado o Aprobado Nivel III"],
       ["Filas del reporte en el alcance", len(R), f"Firmado {n(int((R.Etapa == 'Firmado').sum()))} · Aprobado Nivel III {n(int((R.Etapa == 'Aprobado Nivel III').sum()))}"],
       ["Filas de gold_dev.academico.decretos", len(G), f"{n(G.k.nunique())} llaves distintas; Firmado {n(int((G.estado == 'Firmado').sum()))} · Aprobado Nivel III {n(int((G.estado == 'Aprobado Nivel III').sum()))}"],
       ["Llaves repetidas en gold (filas extra)", len(G) - G.k.nunique(), f"{len(dups)} llaves con más de una fila"],
       ["Llave de comparación", "RUT + fecha de solicitud + código de categoría + código de unidad + fecha fin", "No se usa el número de solicitud ni id_decreto"],
       ["Solicitudes en ambos", M.id.nunique(), "Se comparan campo por campo (basta que una fila de gold coincida)"],
       ["Solo en el reporte (faltan en gold)", len(falta), f"{len(otro_estado)} existen en gold con otro estado; Firmado {int((falta.Etapa == 'Firmado').sum())} · Aprobado Nivel III {int((falta.Etapa == 'Aprobado Nivel III').sum())}; sin nº de decreto {int((falta.nd_txt == '-').sum())}; solicitud desde el 1-oct-2026 {int((falta.fs >= '2026-10-01').sum())}; solicitud antes de 2026 {int((falta.fs < '2026-01-01').sum())}"],
       ["Solo en gold", len(solog), "Estados " + ", ".join(f"{a} {b}" for a, b in solog.estado.value_counts().items()) + f"; solicitudes del {solog.fs.min().date()} al {solog.fs.max().date()}"],
       ["Estado distinto entre reporte y gold", len(est), "; ".join(f"reporte {a} → gold {b}: {k}" for (a, b), k in est.groupby(["Etapa", "estado"]).size().items())]]
for c in campos: res.append([f"Diferencia en: {campos[c]}", len(D[c]), "ids con valor distinto"])
with pd.ExcelWriter(salida, engine="openpyxl") as w:
    for nm, t in [("Resumen", pd.DataFrame(res, columns=["Qué se compara", "Cantidad", "Detalle"])), ("Faltan en gold", falta_t), ("Solo en gold", solog_t), ("Estado distinto", est_t), ("Diferencias por campo", dif_t)]: t.to_excel(w, sheet_name=nm, index=False)
    for sh in w.book.worksheets:
        for c in sh[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F3864")
        for i, col in enumerate(sh.columns, 1): sh.column_dimensions[get_column_letter(i)].width = min(80, max(14, max(len(str(c.value or "")) for c in list(col)[:200]) + 2))
        sh.freeze_panes = "A2"; sh.auto_filter.ref = sh.dimensions
print("excel ok")
