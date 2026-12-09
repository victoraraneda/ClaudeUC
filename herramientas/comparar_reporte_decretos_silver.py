"""Compara el reporte de solicitudes de nombramiento (xlsx) contra silver_dev.decretos (decrees_requests, decrees_dn_current o ambas) (y cruza con gold_dev.academico.decretos),
solo para las etapas «Firmado» y «Aprobado Nivel III» del reporte y los mismos estados en silver. Solo lectura y solo agregados.
Silver no trae el número de solicitud: la llave es (RUT, fecha de solicitud, código de categoría, código de unidad, fecha fin). El Excel de salida lleva números de solicitud y valores
no personales; nunca RUT, nombres ni correos.
Uso: python -X utf8 herramientas/comparar_reporte_decretos_silver.py RUTA_REPORTE SALIDA.xlsx"""
import sys, os, openpyxl, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "auditoria_airtable"))
from sql import run
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

f, salida = sys.argv[1], sys.argv[2]
ET = sys.argv[3].split(",") if len(sys.argv) > 3 else ["Firmado", "Aprobado Nivel III"]
ws = openpyxl.load_workbook(open(f, "rb"), read_only=True, data_only=True).worksheets[0]
it = ws.iter_rows(values_only=True); hdr = next(it)
keep = [i for i, h in enumerate(hdr) if h not in ("Nombre", "Email", "Sexo", "País")]
r = pd.DataFrame([[x[i] for i in keep] for x in it], columns=[hdr[i] for i in keep]); total = len(r)
r0 = r
if ET and ET[0].startswith("estado="):  # filtro por «Estado solicitud» (p. ej. estado=Finalizado); en silver se usan las etapas presentes en esas filas
    ESTADO = ET[0].split("=", 1)[1]; r = r[r["Estado solicitud"] == ESTADO].copy(); ET = sorted(r.Etapa.unique())
    print("Estado solicitud =", ESTADO, "| etapas presentes:", r.Etapa.value_counts().to_dict())
else:
    ESTADO = None; r = r[r.Etapa.isin(ET) & (r["Estado solicitud"] != "Rechazado")].copy()
if not ESTADO: print("omitidas por Estado solicitud = Rechazado:", int(((r0["Estado solicitud"] == "Rechazado") & r0.Etapa.isin(ET)).sum()), "(de las filas en etapa Firmado o Aprobado Nivel III)")
dr = lambda s: pd.to_datetime(s, format="%d/%m/%Y", errors="coerce").dt.strftime("%Y-%m-%d")
R = pd.DataFrame({"id": r["Nro solicitud"].astype(int), "rut": r.RUT.str.replace(".", "", regex=False).str.split("-").str[0], "fs": dr(r["Fecha solicitud"]), "cat": r["Cod categoría"], "ua": r["Cod UA"], "ff": dr(r["Fecha fin DN"]),
                  "fi": dr(r["Fecha inicio DN"]), "nd": pd.to_numeric(r["Nro decreto"], errors="coerce"), "f2": dr(r["Fecha aprobación nivel 2"]), "f3": dr(r["Fecha aprobación DN"]), "nc": pd.to_numeric(r["Nombramiento Compartido"], errors="coerce"),
                  "pl": r["Tipo Planta"].str.lower(), "tn": r["Tipo nombramiento"].str.strip().str.lower(), "estado": r.Etapa, "anio": r["Año decreto"], "nd_txt": r["Nro decreto"], "fsol": r["Fecha solicitud"]})
# silver
cs = ["rut_empleado", "nombre_estado", "codigo_categoria", "codigo_unidad_academica", "numero_decreto", "codigo_nom_compartido", "fecha_inicio", "fecha_fin", "solicitud_fecha_inicio", "solicitud_fecha_aprobado_nivel_ii", "solicitud_fecha_aprobado_nivel_iii", "nombre_tipo_planta_categoria", "nombre_tipo_nombramiento", "ano_decreto", "fecha_actualizacion_silver"]
rows = []
TABLAS = {"requests": ["decrees_requests"], "dn_current": ["decrees_dn_current"], "ambas": ["decrees_requests", "decrees_dn_current"]}[sys.argv[4] if len(sys.argv) > 4 else "requests"]  # 4.º argumento opcional: requests (por defecto), dn_current o ambas (la unión que usa gold)
for tb in TABLAS:
    for k in range(8): rows += run("SELECT " + ",".join(cs) + f" FROM silver_dev.decretos.{tb} WHERE mod(abs(hash(rut_empleado)),8)={k}")
s = pd.DataFrame(rows, columns=cs); total_silver = len(s)
s_todo = s; s = s[s.nombre_estado.isin(ET)].copy()
# versión más reciente: por llave (RUT, fecha de solicitud, categoría, unidad, fecha fin) se conservan las filas con la mayor fecha_actualizacion_silver (si hay empate, todas las empatadas)
s["_k"] = s[["rut_empleado", "solicitud_fecha_inicio", "codigo_categoria", "codigo_unidad_academica", "fecha_fin"]].astype(str).agg("|".join, axis=1)
filas_silver_antes = len(s); llaves_antes = s._k.nunique()
s = s[s.fecha_actualizacion_silver == s.groupby("_k").fecha_actualizacion_silver.transform("max")].copy()
print("silver: versión más reciente por llave:", filas_silver_antes, "->", len(s), "filas;", llaves_antes, "llaves")
S = pd.DataFrame({"rut": s.rut_empleado, "fs": s.solicitud_fecha_inicio, "cat": s.codigo_categoria, "ua": s.codigo_unidad_academica, "ff": s.fecha_fin, "fi": s.fecha_inicio, "nd": pd.to_numeric(s.numero_decreto, errors="coerce"),
                  "f2": s.solicitud_fecha_aprobado_nivel_ii, "f3": s.solicitud_fecha_aprobado_nivel_iii, "nc": pd.to_numeric(s.codigo_nom_compartido, errors="coerce"), "pl": s.nombre_tipo_planta_categoria.str.lower(),
                  "tn": s.nombre_tipo_nombramiento.str.strip().str.lower(), "estado": s.nombre_estado})
K = ["rut", "fs", "cat", "ua", "ff"]
# gold con la misma llave
cg = ["id_decreto", "rut_academico", "solicitud_fecha_inicio", "id_categoria_academica", "id_unidad_academica", "fecha_fin_decreto", "estado_nombramiento"]
rg = []
for k in range(8): rg += run("SELECT " + ",".join(f"cast({c} AS STRING)" for c in cg) + f" FROM gold_dev.academico.decretos WHERE mod(id_decreto,8)={k}")
G = pd.DataFrame(rg, columns=cg).rename(columns={"id_decreto": "id", "rut_academico": "rut", "solicitud_fecha_inicio": "fs", "id_categoria_academica": "cat", "id_unidad_academica": "ua", "fecha_fin_decreto": "ff", "estado_nombramiento": "estado"})
G["id"] = G.id.astype(int)
ks = lambda df: df[K].astype(str).agg("|".join, axis=1)
R["k"] = ks(R); S["k"] = ks(S); G["k"] = ks(G)
kr, ksil, kg = set(R.k), set(S.k), set(G.k)
# 1) llaves
falta = R[~R.k.isin(ksil)]
solo_s = S[~S.k.isin(kr)].drop_duplicates("k")
# 2) duplicados en silver
cnt = S.groupby("k").size(); dupk = cnt[cnt > 1]
Sd = S[S.k.isin(dupk.index)]
distintos_estado = Sd.groupby("k").estado.nunique().gt(1).sum(); distintos_nd = Sd.groupby("k").nd.nunique(dropna=False).gt(1).sum()
# 3) comparación de campos en llaves comunes
M = R.merge(S.drop(columns=["rut", "fs", "cat", "ua", "ff"]).assign(k=S.k), on="k", suffixes=("_r", "_g"))
campos = {"estado": "Estado (Etapa vs nombre_estado)", "nd": "Nº de decreto", "fi": "Fecha inicio del decreto", "f2": "Fecha aprobación nivel II", "f3": "Fecha aprobación nivel III", "nc": "Nombramiento compartido", "pl": "Tipo de planta", "tn": "Tipo de nombramiento"}
dif = {}
for c, nom in campos.items():
    a, b = M[c + "_r"], M[c + "_g"]; eq = (a == b) | (a.isna() & b.isna())
    ok = eq.groupby(M.id).any(); bad = ok[~ok].index; dif[c] = M[M.id.isin(bad)].drop_duplicates("id")
# 4) cruce con gold: las faltantes en gold ¿están en silver? el estado distinto ¿qué dice silver?
Rg = R.merge(G[["id", "estado", "k"]].drop_duplicates("id"), on="id", how="left", suffixes=("", "_gold"))
falta_gold = Rg[Rg.estado_gold.isna()]
en_silver = falta_gold.k.isin(ksil)
est_gold = Rg[(Rg.estado == "Firmado") & (Rg.estado_gold == "Aprobado Nivel III")]
sest = S.groupby("k").estado.agg(lambda x: "Firmado" if "Firmado" in set(x) else "Aprobado Nivel III")
est_en_silver = est_gold.k.map(sest)
print("archivo", total, "| reporte en alcance", len(R), "| silver total", total_silver, "| silver en alcance", len(S), "| silver estados", dict(s_todo.nombre_estado.value_counts()))
print("llaves únicas: reporte", len(kr), "silver", len(ksil), "gold", len(kg), "| comunes reporte-silver", len(kr & ksil))
print("reporte sin llave en silver", len(falta), dict(falta.estado.value_counts()), "| silver sin llave en reporte", len(solo_s), dict(solo_s.estado.value_counts()))
print("silver: filas extra por llave repetida", int((cnt - 1).sum()), "| llaves repetidas", len(dupk), "| con estado distinto entre filas", int(distintos_estado), "| con nº decreto distinto", int(distintos_nd))
for c, nom in campos.items(): print(nom, len(dif[c]))
print("de las", len(falta_gold), "solicitudes que faltan en gold: llave presente en silver", int(en_silver.sum()), "| ausente en silver", int((~en_silver).sum()))
print("de las", len(est_gold), "con estado distinto en gold: silver dice", dict(est_en_silver.value_counts(dropna=False)))
fm = lambda x: "(vacío)" if pd.isna(x) else str(x)[:10]
rws = []
for c, nom in campos.items():
    for _, w in dif[c].iterrows(): rws.append([nom, int(w.id), w.estado_r if "estado_r" in w else "", fm(w[c + "_r"]), fm(w[c + "_g"])])
dif_t = pd.DataFrame(rws, columns=["Campo", "Nro solicitud", "Etapa (reporte)", "Valor reporte", "Valor silver"])
falta_t = pd.DataFrame({"Nro solicitud": falta.id, "Etapa (reporte)": falta.estado, "Fecha solicitud": falta.fsol, "Año decreto": falta.anio, "Nro decreto": falta.nd_txt, "Cod categoría": falta.cat, "Cod UA": falta.ua, "Fecha fin": falta.ff, "¿Está en gold?": falta.id.isin(G.id).map({True: "sí", False: "no"})}).sort_values("Nro solicitud")
solo_t = pd.DataFrame({"estado": solo_s.estado, "fecha solicitud": solo_s.fs, "cod categoría": solo_s.cat, "cod UA": solo_s.ua, "fecha inicio": solo_s.fi, "fecha fin": solo_s.ff, "nº decreto": solo_s.nd}).sort_values(["fecha solicitud"])
estg_t = pd.DataFrame({"Nro solicitud": est_gold.id, "Etapa (reporte)": est_gold.estado, "Estado gold": est_gold.estado_gold, "Estado en silver": est_en_silver.values, "Año decreto": est_gold.anio, "Fecha solicitud": est_gold.fsol}).sort_values("Nro solicitud")
n = lambda x: f"{x:,}".replace(",", ".")
res = [["Alcance", (f"Solo solicitudes del reporte con Estado solicitud «{ESTADO}»; en silver, los estados de sus etapas: " + ", ".join(ET) if ESTADO else "Solo Etapa «Firmado» o «Aprobado Nivel III» del reporte, sin las de Estado solicitud «Rechazado»; en silver, los mismos estados (nombre_estado). El resto se deja fuera"), ""],
       ["Llave de comparación", "RUT + fecha de solicitud + código de categoría + código de unidad + fecha fin", "silver_dev.decretos.decrees_requests no trae el número de solicitud"],
       ["Filas del reporte en el alcance", len(R), f"{n(len(kr))} llaves distintas ({len(R) - len(kr)} filas repetidas por llave)"],
       ["Filas de silver en el alcance (versión más reciente por llave, según fecha_actualizacion_silver)", len(S), f"de {n(filas_silver_antes)} filas antes de quedarse con la última versión (tabla completa: {n(total_silver)}); {n(len(ksil))} llaves distintas"],
       ["Llaves en ambos", len(kr & ksil), ""],
       ["Reporte sin llave en silver", len(falta), "; ".join(f"{a} {b}" for a, b in falta.estado.value_counts().items())],
       ["Silver sin llave en reporte", len(solo_s), "; ".join(f"{a} {b}" for a, b in solo_s.estado.value_counts().items())],
       ["Silver tras quedarse con la última versión: filas extra por llave repetida (empates de fecha)", int((cnt - 1).sum()), f"{n(len(dupk))} llaves con más de una fila; {int(distintos_estado)} con estado distinto entre filas y {int(distintos_nd)} con nº de decreto distinto"]]
for c, nom in campos.items(): res.append([f"Diferencia en: {nom}", len(dif[c]), "solicitudes en llaves comunes con valor distinto (silver puede tener varias filas: basta que una coincida)"])
res += [["Cruce con gold: faltan en gold", len(falta_gold), f"{int(en_silver.sum())} están en silver (el hueco es de Gold o su lógica) y {int((~en_silver).sum())} no están en silver (el hueco viene de Silver o del origen)"],
        ["Cruce con gold: estado distinto (reporte Firmado, gold Aprobado Nivel III)", len(est_gold), "; ".join(f"silver dice {a}: {b}" for a, b in est_en_silver.value_counts(dropna=False).items())]]
with pd.ExcelWriter(salida, engine="openpyxl") as w:
    for nm, t in [("Resumen", pd.DataFrame(res, columns=["Qué se compara", "Cantidad", "Detalle"])), ("Reporte sin silver", falta_t), ("Silver sin reporte", solo_t), ("Estado distinto en gold", estg_t), ("Diferencias por campo", dif_t)]: t.to_excel(w, sheet_name=nm, index=False)
    for sh in w.book.worksheets:
        for c in sh[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F3864")
        for i, col in enumerate(sh.columns, 1): sh.column_dimensions[get_column_letter(i)].width = min(90, max(14, max(len(str(c.value or "")) for c in list(col)[:200]) + 2))
        sh.freeze_panes = "A2"; sh.auto_filter.ref = sh.dimensions
print("excel ok")
