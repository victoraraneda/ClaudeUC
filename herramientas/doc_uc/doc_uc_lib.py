# Databricks notebook source
# MAGIC %md
# MAGIC # doc_uc_lib: lógica común de la documentación en Unity Catalog
# MAGIC Diseño: `planes/diseno_documentacion_replicable.md` (P-29). Se importa con `%run ./doc_uc_lib` desde los notebooks
# MAGIC `doc_uc_01_cargar_registro` y `doc_uc_02_aplicar`. Un solo lugar para vigencia, normalización, validación y generación de SQL.

# COMMAND ----------

import re, unicodedata, datetime

REGISTRO = "gold_dev.gobernanza"          # registro append-only (decisión P-15)
CATALOGOS = {"dev": "gold_dev", "prod": "gold_prod"}

VOCAB = {   # snake_case (decisión 2026-11-17)
    "clasificacion_producto": {"publico", "interno", "confidencial"},
    "sensibilidad_dato": {"normal", "personal", "sensible"},
    "origen_descripcion": {"especificacion", "generada_por_ia", "curada_manualmente"},
}
MULTI = "multiples_fuentes"
COLS_PROD = ["esquema", "objeto", "descripcion", "objetivo", "granularidad", "detalle_fuentes", "dominio", "subdominio",
             "data_owner", "data_steward_producto", "data_steward_origen", "responsable_tecnico", "clasificacion_producto",
             "origen_descripcion", "fecha_validacion_descripcion", "tarea_origen"]
COLS_COL = ["esquema", "objeto", "columna", "descripcion", "sensibilidad_dato", "origen_descripcion"]
OBLIG_PROD = ["esquema", "objeto", "descripcion", "objetivo", "granularidad", "dominio", "data_owner", "data_steward_producto",
              "data_steward_origen", "responsable_tecnico", "clasificacion_producto", "origen_descripcion", "tarea_origen"]
OBLIG_COL = ["esquema", "objeto", "columna", "descripcion", "sensibilidad_dato", "origen_descripcion"]
TAGS_PROD = ["dominio", "subdominio", "data_owner", "data_steward_producto", "data_steward_origen", "responsable_tecnico",
             "clasificacion_producto", "origen_descripcion", "fecha_validacion_descripcion", "tarea_origen"]
TAGS_COL = ["sensibilidad_dato", "origen_descripcion"]
SNAKE_PROD = ["dominio", "clasificacion_producto", "origen_descripcion"]   # subdominio: estricto (no se convierte)
SNAKE_COL = ["sensibilidad_dato", "origen_descripcion"]
LEGACY_TAGS = ["steward_producto", "steward_origen"]
SNAKE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)*$")
EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _norm(s):
    s = unicodedata.normalize("NFD", str(s).replace("_", " "))
    return " ".join("".join(c for c in s if unicodedata.category(c) != "Mn").casefold().split())


def a_snake(s):
    return _norm(s).replace(" ", "_")


def q(s):
    return "'" + str(s).replace("\\", "\\\\").replace("'", "''") + "'"


def compone_comment(p):
    """Anexo B: descripcion + Objetivo + Granularidad + Fuentes, en orden fijo."""
    partes = [p["descripcion"].strip(), f"Objetivo: {p['objetivo'].strip()}", f"Granularidad: {p['granularidad'].strip()}"]
    if (p.get("detalle_fuentes") or "").strip():
        partes.append(f"Fuentes: {p['detalle_fuentes'].strip()}")
    return "\n".join(partes)


def normalizar(fila, campos, avisos, etiqueta):
    """Convierte a snake_case los valores de vocabulario y avisa. Devuelve la fila (modificada)."""
    for c in campos:
        v = fila.get(c) or ""
        if v.strip() and not SNAKE.match(v):
            n = a_snake(v); avisos.append(f"{etiqueta} {c}: '{v}' -> '{n}'"); fila[c] = n
    v = fila.get("data_steward_origen") or ""
    if v.strip() and v != MULTI and _norm(v) == _norm(MULTI):
        avisos.append(f"{etiqueta} data_steward_origen: '{v}' -> '{MULTI}'"); fila["data_steward_origen"] = MULTI
    return fila


def validar_producto(p, subdominios_conocidos):
    err, avi = [], []
    k = (p.get("esquema"), p.get("objeto"))
    for c in OBLIG_PROD:
        if not (p.get(c) or "").strip():
            err.append(f"productos {k}: falta '{c}'")
    for t, v in VOCAB.items():
        if (p.get(t) or "").strip() and p[t] not in v:
            err.append(f"productos {k}: {t}='{p[t]}' fuera del vocabulario {sorted(v)}")
    rt = (p.get("responsable_tecnico") or "").strip()
    if rt and not EMAIL.match(rt):
        err.append(f"productos {k}: responsable_tecnico debe ser un correo, no '{rt}'")
    sd = p.get("subdominio") or ""
    if not sd.strip():
        avi.append(f"productos {k}: falta 'subdominio' (aún no definido); no se emite el tag")
    elif not SNAKE.match(sd):
        err.append(f"productos {k}: subdominio='{sd}' debe estar en snake_case; sugerido '{a_snake(sd)}'")
    elif sd not in subdominios_conocidos:
        par = [c for c in subdominios_conocidos if _norm(c) == _norm(sd)]
        if par:
            err.append(f"productos {k}: subdominio='{sd}' es variante de '{par[0]}'")
        else:
            avi.append(f"productos {k}: subdominio nuevo '{sd}' (no está en el vocabulario)")
    if p.get("data_steward_origen") == MULTI and not (p.get("detalle_fuentes") or "").strip():
        err.append(f"productos {k}: data_steward_origen='{MULTI}' exige detalle_fuentes")
    return err, avi


def validar_columna(c):
    err = []
    k = (c.get("esquema"), c.get("objeto"), c.get("columna"))
    for campo in OBLIG_COL:
        if not (c.get(campo) or "").strip():
            err.append(f"columnas {k}: falta '{campo}'")
    for t in SNAKE_COL:
        if (c.get(t) or "").strip() and c[t] not in VOCAB[t]:
            err.append(f"columnas {k}: {t}='{c[t]}' fuera del vocabulario {sorted(VOCAB[t])}")
    return err


def subdominios_registrados():
    """Vocabulario abierto: los valores ya usados en el registro (más los iniciales aprobados)."""
    base = {"investigacion", "productividad_academica", "docencia"}
    try:
        usados = {r[0] for r in spark.sql(f"SELECT DISTINCT subdominio FROM {REGISTRO}.productos WHERE subdominio IS NOT NULL").collect()}
    except Exception:
        usados = set()
    return sorted(base | usados)


def vigente_producto(esquema, objeto):
    r = spark.sql(f"""SELECT * EXCEPT (rn, fecha_registro) FROM (
        SELECT *, ROW_NUMBER() OVER (PARTITION BY esquema, objeto ORDER BY fecha_registro DESC) rn FROM {REGISTRO}.productos
        WHERE esquema = {q(esquema)} AND objeto = {q(objeto)}) WHERE rn = 1""").collect()
    return r[0].asDict() if r else None


def vigentes_columnas(esquema, objeto):
    rows = spark.sql(f"""SELECT * EXCEPT (rn, fecha_registro) FROM (
        SELECT *, ROW_NUMBER() OVER (PARTITION BY esquema, objeto, columna ORDER BY fecha_registro DESC) rn FROM {REGISTRO}.columnas
        WHERE esquema = {q(esquema)} AND objeto = {q(objeto)}) WHERE rn = 1""").collect()
    return {r["columna"]: r.asDict() for r in rows}


def generar_sentencias(catalogo, esquema, objeto, p, cols):
    """Devuelve (errores, avisos, sentencias, resumen). Condición de escritura (Anexo C): solo lo vacío o distinto."""
    err, avi, sent = [], [], []
    fq = f"{catalogo}.{esquema}.{objeto}"
    info = spark.sql(f"SELECT comment FROM {catalogo}.information_schema.tables WHERE table_schema={q(esquema)} AND table_name={q(objeto)}").collect()
    if not info:
        err.append(f"{fq}: el objeto no existe"); return err, avi, sent, {}
    com_actual = info[0][0] or ""
    reales = {r[0]: (r[1] or "") for r in spark.sql(
        f"SELECT column_name, comment FROM {catalogo}.information_schema.columns WHERE table_schema={q(esquema)} AND table_name={q(objeto)}").collect()}
    declaradas = set(cols)
    for c in sorted(declaradas - set(reales)):
        err.append(f"{fq}: columna declarada '{c}' no existe en el objeto")
    sin_declarar = sorted(set(reales) - declaradas)
    for c in sin_declarar:
        avi.append(f"{fq}: columna del objeto sin definición registrada: '{c}'")
    tags_act = {r[0]: r[1] for r in spark.sql(
        f"SELECT tag_name, tag_value FROM {catalogo}.information_schema.table_tags WHERE schema_name={q(esquema)} AND table_name={q(objeto)}").collect()}
    ctags = {}
    for r in spark.sql(f"SELECT column_name, tag_name, tag_value FROM {catalogo}.information_schema.column_tags WHERE schema_name={q(esquema)} AND table_name={q(objeto)}").collect():
        ctags.setdefault(r[0], {})[r[1]] = r[2]
    nuevo = compone_comment(p)
    if com_actual.strip() != nuevo.strip():
        sent.append(f"COMMENT ON TABLE {fq} IS {q(nuevo)}")
    viejos = [t for t in LEGACY_TAGS if t in tags_act]
    if viejos:
        sent.append(f"ALTER TABLE {fq} UNSET TAGS ({', '.join(q(t) for t in viejos)})")
    vals = {t: ("" if p.get(t) is None else str(p[t])) for t in TAGS_PROD}
    tg = ", ".join(f"{q(t)} = {q(vals[t])}" for t in TAGS_PROD if vals[t].strip() and tags_act.get(t) != vals[t])
    if tg:
        sent.append(f"ALTER TABLE {fq} SET TAGS ({tg})")
    for c in sorted(declaradas & set(reales)):
        d = cols[c]
        if reales[c].strip() != (d["descripcion"] or "").strip():
            sent.append(f"COMMENT ON COLUMN {fq}.{c} IS {q(d['descripcion'].strip())}")
        ct = ", ".join(f"{q(t)} = {q(d[t])}" for t in TAGS_COL if (d.get(t) or "").strip() and ctags.get(c, {}).get(t) != d[t])
        if ct:
            sent.append(f"ALTER TABLE {fq} ALTER COLUMN {c} SET TAGS ({ct})")
    resumen = {"objeto": fq, "columnas_reales": len(reales), "columnas_documentadas": len(declaradas & set(reales)),
               "cobertura_pct": round(100.0 * len(declaradas & set(reales)) / max(1, len(reales)), 1), "sin_definicion": len(sin_declarar)}
    return err, avi, sent, resumen
