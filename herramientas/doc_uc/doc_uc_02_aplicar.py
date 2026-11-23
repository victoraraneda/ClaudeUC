# Databricks notebook source
# MAGIC %md
# MAGIC # doc_uc_02_aplicar
# MAGIC Aplica la documentación vigente del **registro** (`gold_dev.gobernanza`) a un objeto de Unity Catalog: COMMENT de tabla y
# MAGIC columnas y tags. Solo escribe lo que está vacío o difiere (idempotente) y exige **0 sentencias pendientes** al terminar.
# MAGIC
# MAGIC - `modo = dev`: catálogo `gold_dev`; advierte las columnas sin definición y continúa.
# MAGIC - `modo = prod`: catálogo `gold_prod`; **falla** si hay columnas sin definición registrada o errores (lo ejecuta el service principal).
# MAGIC - `ejecutar = false` solo muestra el reporte y el SQL; `true` aplica. Con errores no aplica nada.
# MAGIC
# MAGIC Parámetros: `esquema`, `objeto`, `modo`, `ejecutar`. Diseño: `planes/diseno_documentacion_replicable.md` (P-29).

# COMMAND ----------

# MAGIC %run ./doc_uc_lib

# COMMAND ----------

import json

dbutils.widgets.text("esquema", "")
dbutils.widgets.text("objeto", "")
dbutils.widgets.dropdown("modo", "dev", ["dev", "prod"])
dbutils.widgets.dropdown("ejecutar", "false", ["false", "true"])
esquema, objeto, modo = dbutils.widgets.get("esquema"), dbutils.widgets.get("objeto"), dbutils.widgets.get("modo")
ejecutar = dbutils.widgets.get("ejecutar") == "true"
catalogo = CATALOGOS[modo]   # el catálogo no es parámetro: dev -> gold_dev, prod -> gold_prod

p = vigente_producto(esquema, objeto)
cols = vigentes_columnas(esquema, objeto)
salida = {"modo": modo, "catalogo": catalogo, "objeto": f"{catalogo}.{esquema}.{objeto}"}
if p is None:
    salida.update(errores=[f"{esquema}.{objeto}: no hay ficha vigente en {REGISTRO}.productos"], aplicado=False)
    print("ERROR:", salida["errores"][0]); dbutils.notebook.exit(json.dumps(salida))

p = {k: ("" if v is None else str(v)) for k, v in p.items()}
err, avi, sent, res = generar_sentencias(catalogo, esquema, objeto, p, cols)
e2, a2 = validar_producto(p, subdominios_registrados()); err += e2; avi += a2
for c in cols.values():
    err += validar_columna(c)
if modo == "prod" and res.get("sin_definicion", 0) > 0:
    err.append(f"modo prod: {res['sin_definicion']} columna(s) del objeto sin definición registrada (el despliegue falla)")

print(f"== {salida['objeto']}: {res.get('columnas_documentadas')}/{res.get('columnas_reales')} columnas con definición ({res.get('cobertura_pct')} %)")
print(f"Sentencias a ejecutar: {len(sent)}")
for a in avi:
    print("ADVERTENCIA:", a)
for e in err:
    print("ERROR:", e)

aplicado, pendientes = False, None
if err:
    print("\nHay errores: no se aplica nada.")
elif not ejecutar:
    print("\nejecutar = false: no se ejecutó nada. SQL propuesto:")
    for s in sent:
        print(s + ";")
else:
    for s in sent:
        spark.sql(s)
    aplicado = True
    e3, _, pend, _ = generar_sentencias(catalogo, esquema, objeto, p, cols)
    pendientes = len(pend) + len(e3)
    print(f"\nAplicadas {len(sent)} sentencia(s). Pendientes tras aplicar (debe ser 0): {pendientes}")

salida.update(resumen=res, sentencias=len(sent), errores=err, avisos=avi, aplicado=aplicado, pendientes_tras_aplicar=pendientes)
dbutils.notebook.exit(json.dumps(salida))
