"""QA DEV de una vista (gold_dev.views.<vista>) contra el Excel de DWI adjunto en ClickUp: replica los criterios del Toolkit Comparación DWH de Patricio
(nombre de archivo, volumetría con normalización, estructura) y compara los tipos contra el HTML de DWI. Solo lectura y solo agregados: no imprime filas.
Uso: python -X utf8 herramientas/qa_vista_dev.py VISTA RUTA_EXCEL RUTA_HTML_DWI [catalogo]   (catalogo por defecto gold_dev; usar gold_prod para ver si está en producción)"""
import sys, os, re, html, json, unicodedata
from collections import Counter
import pandas as pd, openpyxl
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "auditoria_airtable"))
from sql import run

vista, ruta_x, ruta_h = sys.argv[1], sys.argv[2], sys.argv[3]
cat = sys.argv[4] if len(sys.argv) > 4 else "gold_dev"
MARC = {"null", "none", "nan", "n/a", "#n/a", "-", "--", ""}
# Criterios acordados con Victor el 11-12-2026: las columnas con vocabulario de nombre distinto aceptado quedan fuera de la comparación de filas (como EXCLUIR_DE_FILAS del toolkit)
# y los marcadores de «sin fecha» de DWI (1900-01-01, «sin informacion», «no aplica») se tratan como nulos en las columnas fecha_*
EXCLUIR_FILAS = set(os.environ.get("QA_EXCLUIR", "").split(",")) - {""}
SIN_FECHA = {"1900-01-01", "sin informacion", "no aplica"} if os.environ.get("QA_FECHAS_NULAS") == "1" else set()
TIL = str.maketrans("áéíóúàèìòùäëïöüâêîôûÁÉÍÓÚÀÈÌÒÙÄËÏÖÜÂÊÎÔÛ", "aeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiou")
TIPO = str.maketrans("–—‐“”„‘’'«»", "---\"\"\"\"\"\"\"\"")


def norm(v):
    """Misma normalización del toolkit (minúsculas, sin tildes salvo la ñ, espacios, fechas sin hora, miles, ceros decimales, listas ordenadas)."""
    if v is None: return None
    s = re.sub(r"\s+", " ", str(v)).strip().lower().translate(TIL).translate(TIPO)
    s = re.sub(r"^(\d{4}-\d{2}-\d{2})[ t]00:00:00(\.0+)?$", r"\1", s)
    if re.fullmatch(r"-?\d{1,3}([.,]\d{3})+", s): s = re.sub(r"[.,]", "", s)
    s = re.sub(r"^(-?\d+\.\d*?[1-9])0+$", r"\1", s); s = re.sub(r"^(-?\d+)\.0*$", r"\1", s)
    if re.search(r"[,;]", s): s = ", ".join(sorted(t.strip() for t in re.split(r"[,;]", s)))
    return None if (s == "" or s in MARC) else s


# Excel
ws = openpyxl.load_workbook(ruta_x, read_only=True, data_only=True).worksheets[0]
it = ws.iter_rows(values_only=True); hdr_raw = [str(c) for c in next(it)]
def a_str(v):
    if v is None: return None
    if isinstance(v, float) and v.is_integer(): return str(int(v))
    if hasattr(v, "strftime"): return v.strftime("%Y-%m-%d %H:%M:%S") if hasattr(v, "hour") else v.strftime("%Y-%m-%d")
    if isinstance(v, bool): return str(v).lower()
    return str(v)
filas = [[a_str(v) for v in r] for r in it if any(x is not None for x in r)]
cols_x = [c.strip() for c in hdr_raw]; X = pd.DataFrame(filas, columns=cols_x, dtype=object)
n_x = len(X)
# DB
esq = run(f"SELECT column_name, data_type FROM {cat}.information_schema.columns WHERE table_schema='views' AND table_name='{vista}' ORDER BY ordinal_position")
if not esq: print(f"La vista {cat}.views.{vista} NO existe"); sys.exit(0)
cols_d = [c for c, _ in esq]; tipos_d = dict(esq)
sel = ", ".join((f"array_join(cast(`{c}` AS array<string>), ', ')" if t.startswith("array") else (f"date_format(`{c}`, 'yyyy-MM-dd HH:mm:ss')" if t in ("date", "timestamp", "timestamp_ntz") else f"cast(`{c}` AS string)")) + f" AS `{c}`" for c, t in esq)
total_db = int(run(f"SELECT count(*) FROM {cat}.views.{vista}")[0][0])
NCH = max(8, -(-total_db // 1000))  # trozos de ~1.000 filas: la API devuelve solo el primer bloque de cada consulta, así que se verifica el total
rows = []
for k in range(NCH): rows += run(f"SELECT {sel} FROM {cat}.views.{vista} WHERE mod(abs(hash(*)),{NCH})={k}")
assert len(rows) == total_db, f"Se leyeron {len(rows)} filas de {total_db}: lectura incompleta"
D = pd.DataFrame(rows, columns=cols_d, dtype=object); n_d = len(D)
# Estructura
set_d = set(cols_d); faltan = [c for c in hdr_raw if c not in set_d]; sobran = [c for c in cols_d if c not in set(hdr_raw)]
com_x = [c for c in hdr_raw if c in set_d]; com_d = [c for c in cols_d if c in set(hdr_raw)]
pos_ok = [c for i, c in enumerate(com_x) if i < len(com_d) and com_d[i] == c]
total = len(hdr_raw) + len(sobran); pct_est = len(pos_ok) / total * 100 if total else 0
# Volumetría (por patrón de nulos, multiconjunto)
if os.environ.get("QA_RENOMBRES") == "1":  # columnas renombradas aceptadas (revisión del Coordinador del 23-03-2026): se comparan por su nombre en DB
    REN = {"titulo_del_proyecto": "proyecto_titulo", "rol_del_academico_a": "rol", "fecha_inicio_rol": "fecha_de_inicio_rol", "fecha_termino_rol": "fecha_de_termino_rol"}
    X = X.rename(columns={a: b for a, b in REN.items() if a not in set_d and b in set_d}); X = X.rename(columns={b: a for a, b in REN.items() if b not in set_d and a in set_d}); cols_x = list(X.columns)
cmp_cols = [c for c in cols_x if c in set_d]
filas_cols = [c for c in cmp_cols if c not in EXCLUIR_FILAS]
def norm_c(c):
    return (lambda v: (None if (c.startswith("fecha_") and norm(v) in SIN_FECHA) else norm(v)))
Xn = pd.DataFrame({c: X[c].map(norm_c(c)) for c in filas_cols}); Dn = pd.DataFrame({c: D[c].map(norm_c(c)) for c in filas_cols}); cmp_cols_orig = cmp_cols; cmp_cols = filas_cols
pat = Xn.isna().apply(lambda r: "".join("1" if v else "0" for v in r), axis=1)
faltantes = 0; vacias = 0
for p in pat.unique():
    cn = [c for c, f in zip(cmp_cols, p) if f == "0"]
    if not cn: vacias += int((pat == p).sum()); continue
    cx = Counter(map(tuple, Xn.loc[pat == p, cn].values)); cd = Counter(map(tuple, Dn[cn].values))
    faltantes += sum(max(0, n - cd.get(k, 0)) for k, n in cx.items())
pct_vol = (n_x - faltantes) / n_x * 100 if n_x else 0
nulos_x = {c: int(Xn[c].isna().sum()) for c in cmp_cols if Xn[c].isna().sum()}
# Tipos contra el HTML de DWI
t = open(ruta_h, encoding="utf-8", errors="ignore").read()
t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S); t = html.unescape(re.sub(r"<[^>]+>", "|", t)); t = re.sub(r"\s+", " ", re.sub(r"\|\s*\|+", "|", t))
tip_dwi = {}
for m in re.finditer(r"\|(\d+)\|([a-z0-9_]+)\|(nvarchar|varchar|int|bigint|smallint|tinyint|bit|date|datetime|datetime2|decimal|numeric|float|real|char|nchar|text|ntext)\|(\d+)(?=\|)", t):
    tip_dwi.setdefault(m.group(2), m.group(3))
def fam_dwi(x): return {"nvarchar": "texto", "varchar": "texto", "char": "texto", "nchar": "texto", "text": "texto", "ntext": "texto", "int": "entero", "bigint": "entero", "smallint": "entero", "tinyint": "entero", "bit": "booleano", "date": "fecha", "datetime": "fecha", "datetime2": "fecha", "decimal": "decimal", "numeric": "decimal", "float": "decimal", "real": "decimal"}[x]
def fam_db(x):
    x = x.lower()
    if x in ("string",) or x.startswith("varchar") or x.startswith("char"): return "texto"
    if x in ("int", "bigint", "smallint", "tinyint"): return "entero"
    if x in ("double", "float") or x.startswith("decimal"): return "decimal"
    if x in ("date", "timestamp", "timestamp_ntz"): return "fecha"
    if x == "boolean": return "booleano"
    if x.startswith("array"): return "lista"
    return x
incomp = []; sin_dwi = []
for c in cols_d:
    if c not in tip_dwi: sin_dwi.append(c); continue
    fd, fb = fam_dwi(tip_dwi[c]), fam_db(tipos_d[c])
    if not ((fd, fb) in {("texto", "texto"), ("entero", "entero"), ("decimal", "decimal"), ("entero", "decimal"), ("fecha", "fecha"), ("booleano", "booleano"), ("texto", "lista")}): incomp.append((c, tip_dwi[c], tipos_d[c]))
evaluadas = len(cols_d) - len(sin_dwi); pct_tip = (evaluadas - len(incomp)) / evaluadas * 100 if evaluadas else 100
# Cobertura por columna: % de los valores distintos (normalizados) del Excel que aparecen en la misma columna de DB
cobertura = {}
for c in cmp_cols:
    sx = set(Xn[c].dropna()); sd = set(Dn[c].dropna())
    if sx: cobertura[c] = round(100 * len(sx & sd) / len(sx), 1)
bajas = {c: p for c, p in cobertura.items() if p < 99}
nombre_x = os.path.splitext(os.path.basename(ruta_x))[0]
res = {"vista": vista, "catalogo": cat, "existe": True, "filas_excel": n_x, "filas_db": n_d, "pct_nombre": 100.0 if nombre_x.lower() == vista.lower() else 0.0,
       "pct_volumetria": round(pct_vol, 2), "faltantes_normalizado": faltantes, "pct_estructura": round(pct_est, 1), "columnas_excel": len(hdr_raw), "columnas_db": len(cols_d), "solo_excel": faltan, "solo_db": sobran,
       "fuera_de_orden": [c for c in com_x if c not in pos_ok], "pct_tipos": round(pct_tip, 1), "tipos_incompatibles": incomp, "columnas_sin_tipo_en_html": sin_dwi, "nulos_excel": nulos_x, "cobertura_valores_por_columna_bajo_99": bajas, "columnas_comparadas": len(cmp_cols), "filas_excel_vacias": vacias, "excluidas_de_filas": sorted(EXCLUIR_FILAS), "fechas_sin_dato_como_nulo": bool(SIN_FECHA)}
print(json.dumps(res, ensure_ascii=False, indent=1))
json.dump(res, open(os.path.join(os.path.dirname(ruta_x), f"resultado_{vista}.json"), "w", encoding="utf-8"), ensure_ascii=False)
