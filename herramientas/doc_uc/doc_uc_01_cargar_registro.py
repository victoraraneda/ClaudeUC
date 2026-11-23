# Databricks notebook source
# MAGIC %md
# MAGIC # doc_uc_01_cargar_registro
# MAGIC Carga los 2 CSV de definiciones (ficha y columnas) al **registro append-only** `gold_dev.gobernanza.productos` y `.columnas`.
# MAGIC - Normaliza a snake_case los vocabularios, valida (obligatorios, vocabularios, correo del responsable técnico, subdominio).
# MAGIC - **Solo inserta** filas nuevas o cambiadas respecto de la versión vigente (nunca UPDATE ni DELETE).
# MAGIC - `ejecutar = false` solo muestra el reporte; `true` inserta. Si hay errores, no inserta nada.
# MAGIC
# MAGIC Parámetros: `ruta_productos`, `ruta_columnas` (CSV UTF-8 con los encabezados del manual UC v0.2 + `subdominio`), `ejecutar`.
# MAGIC Diseño: `planes/diseno_documentacion_replicable.md` (P-29).

# COMMAND ----------

# MAGIC %run ./doc_uc_lib

# COMMAND ----------

import json
import pandas as pd

dbutils.widgets.text("ruta_productos", "")
dbutils.widgets.text("ruta_columnas", "")
dbutils.widgets.dropdown("ejecutar", "false", ["false", "true"])
ruta_p, ruta_c, ejecutar = dbutils.widgets.get("ruta_productos"), dbutils.widgets.get("ruta_columnas"), dbutils.widgets.get("ejecutar") == "true"


def leer(ruta, columnas):
    df = pd.read_csv(ruta, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    filas = df.to_dict("records")
    for f in filas:  # acepta CSV con los nombres antiguos del manual y sin la columna subdominio
        for viejo, nuevo in (("steward_producto", "data_steward_producto"), ("steward_origen", "data_steward_origen")):
            if viejo in f and nuevo not in f:
                f[nuevo] = f.pop(viejo)
        for c in columnas:
            f.setdefault(c, "")
    return filas


errores, avisos = [], []
prods = [normalizar(f, SNAKE_PROD, avisos, "productos") for f in leer(ruta_p, COLS_PROD)]
cols = [normalizar(f, SNAKE_COL, avisos, "columnas") for f in leer(ruta_c, COLS_COL)]
conocidos = subdominios_registrados()
for p in prods:
    e, a = validar_producto(p, conocidos); errores += e; avisos += a
for c in cols:
    errores += validar_columna(c)
claves_prod = {(p["esquema"], p["objeto"]) for p in prods}
for c in cols:
    if (c["esquema"], c["objeto"]) not in claves_prod:
        errores.append(f"columnas ({c['esquema']}.{c['objeto']}.{c['columna']}): el objeto no tiene ficha en el CSV de productos")


def igual(a, b, campos):
    return all((a.get(k) or "").strip() == (b.get(k) or "").strip() for k in campos)


nuevos_p = []
for p in prods:
    v = vigente_producto(p["esquema"], p["objeto"])
    v = {k: ("" if x is None else str(x)) for k, x in v.items()} if v else None
    if v is None or not igual(p, v, [c for c in COLS_PROD if c not in ("fecha_validacion_descripcion",)]):
        nuevos_p.append(p)
nuevos_c = []
vig_cache = {}
for c in cols:
    k = (c["esquema"], c["objeto"])
    if k not in vig_cache:
        vig_cache[k] = vigentes_columnas(*k)
    v = vig_cache[k].get(c["columna"])
    if v is None or not igual(c, v, COLS_COL):
        nuevos_c.append(c)

print(f"Productos en el CSV: {len(prods)} | a insertar (nuevos o cambiados): {len(nuevos_p)}")
print(f"Columnas en el CSV: {len(cols)} | a insertar (nuevas o cambiadas): {len(nuevos_c)}")
for a in sorted(set(avisos)):
    print("ADVERTENCIA:", a)
for e in errores:
    print("ERROR:", e)

insertado = False
if errores:
    print("\nHay errores: no se inserta nada.")
elif not ejecutar:
    print("\nejecutar = false: no se insertó nada.")
else:
    if nuevos_p:
        spark.createDataFrame([[p.get(c, "") or None for c in COLS_PROD] for p in nuevos_p], schema=", ".join(f"{c} STRING" for c in COLS_PROD)).createOrReplaceTempView("nuevos_productos")
        sel = ", ".join("TRY_CAST(fecha_validacion_descripcion AS DATE)" if c == "fecha_validacion_descripcion" else c for c in COLS_PROD)
        spark.sql(f"INSERT INTO {REGISTRO}.productos ({', '.join(COLS_PROD)}, fecha_registro) SELECT {sel}, current_timestamp() FROM nuevos_productos")
    if nuevos_c:
        spark.createDataFrame([[c.get(k, "") or None for k in COLS_COL] for c in nuevos_c], schema=", ".join(f"{k} STRING" for k in COLS_COL)).createOrReplaceTempView("nuevas_columnas")
        spark.sql(f"INSERT INTO {REGISTRO}.columnas ({', '.join(COLS_COL)}, fecha_registro) SELECT {', '.join(COLS_COL)}, current_timestamp() FROM nuevas_columnas")
    insertado = True
    print(f"\nInsertadas {len(nuevos_p)} fila(s) de productos y {len(nuevos_c)} de columnas.")

dbutils.notebook.exit(json.dumps({"errores": errores, "avisos": sorted(set(avisos)), "a_insertar_productos": len(nuevos_p),
                                  "a_insertar_columnas": len(nuevos_c), "insertado": insertado}))
