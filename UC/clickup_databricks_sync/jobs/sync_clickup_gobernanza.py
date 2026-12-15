# Databricks notebook source
# MAGIC %md
# MAGIC # Sincronización ClickUp -> Unity Catalog (gold_dev)
# MAGIC
# MAGIC Este notebook es el ÚNICO punto de entrada de la sincronización, y corre en
# MAGIC dos modos controlados por widgets (para poder usar el mismo Job de
# MAGIC Databricks tanto para el disparo por webhook como para la reconciliación
# MAGIC nocturna):
# MAGIC
# MAGIC - **`task_ids`** (opcional): lista de IDs de tarea de ClickUp separados por
# MAGIC   coma. Si se entrega, se procesan SOLO esas tareas (ruta rápida: el
# MAGIC   webhook receiver la llama con el ID de la tarea que cambió a estado
# MAGIC   `gobd gate`).
# MAGIC - Si `task_ids` viene vacío, el notebook corre en modo **reconciliación**:
# MAGIC   recorre las listas configuradas en `list_ids`, trae todas las tareas
# MAGIC   producto en estado `gobd gate` o posterior, actualizadas en la ventana de
# MAGIC   `lookback_days`, y las reprocesa. Esto es la red de seguridad si algún
# MAGIC   webhook se perdió, o si alguien corrigió la especificación después del
# MAGIC   gate.
# MAGIC
# MAGIC Ver `README.md` para la explicación completa de por qué se eligió este
# MAGIC diseño (IDs en vez de nombres, híbrido webhook + batch, etc.).

# COMMAND ----------

dbutils.widgets.text("task_ids", "", "IDs de tarea ClickUp (coma-separados; vacío = modo reconciliación)")
dbutils.widgets.text(
    "list_ids",
    "901414418086,901408157795",
    "IDs de lista ClickUp 'Productos base' a reconciliar (coma-separados)",
)
dbutils.widgets.text("lookback_days", "3", "Días hacia atrás a reconciliar si no hay watermark previo")
dbutils.widgets.dropdown("enable_uc_tags", "true", ["true", "false"], "Aplicar governed tags de Unity Catalog")
dbutils.widgets.text("sync_trigger", "manual", "Origen del disparo: webhook | reconciliacion_nocturna | manual")

task_ids_raw = dbutils.widgets.get("task_ids").strip()
list_ids = [x.strip() for x in dbutils.widgets.get("list_ids").split(",") if x.strip()]
lookback_days = int(dbutils.widgets.get("lookback_days"))
enable_uc_tags = dbutils.widgets.get("enable_uc_tags") == "true"
sync_trigger = dbutils.widgets.get("sync_trigger")

# Estados de la tarea "producto" (no de sus subtareas de pipeline) que
# consideramos "listos para gobernanza". Ver README para el mapeo completo
# del pipeline intake -> backlog -> xplore slvr -> spec gold -> build ->
# qa dev -> doc -> gobd gate -> paso a prod -> qa prod -> complete.
READY_STATUSES = ["gobd gate", "paso a prod", "qa prod", "complete"]

# COMMAND ----------

import sys

sys.path.append("/Workspace/Shared/clickup_databricks_sync/src")  # ajustar al path real del repo desplegado

from campos_parser import parse_producto_task
from clickup_client import ClickUpClient, get_token_from_databricks_secret
import uc_writer

client = ClickUpClient(api_token=get_token_from_databricks_secret(scope="clickup", key="api_token"))

# COMMAND ----------

def resolve_task_ids_reconciliacion() -> list[str]:
    """Modo reconciliación: junta los IDs de tareas 'producto' en estado
    gobd gate o posterior, en todas las listas configuradas, usando el
    watermark de _sync_control cuando existe (o lookback_days si es la
    primera corrida)."""
    from datetime import datetime, timedelta, timezone

    default_since = int((datetime.now(timezone.utc) - timedelta(days=lookback_days)).timestamp() * 1000)
    try:
        row = spark.sql(
            "SELECT COALESCE(MAX(UNIX_MILLIS(last_clickup_update)), 0) AS max_ms FROM gold_dev.gobernanza._sync_control"
        ).collect()[0]
        watermark_ms = row["max_ms"] or default_since
    except Exception:
        watermark_ms = default_since

    # Se usa el mínimo entre el watermark guardado y la ventana de lookback
    # como piso de seguridad, para no depender 100% de que _sync_control
    # esté siempre al día (ej. si el job estuvo caído varios días).
    since_ms = min(watermark_ms, default_since)

    ids: list[str] = []
    for list_id in list_ids:
        tasks = client.list_tasks_by_status(list_id, statuses=READY_STATUSES, updated_after_ms=since_ms)
        ids.extend(t.id for t in tasks)
    return ids


if task_ids_raw:
    task_ids = [t.strip() for t in task_ids_raw.split(",") if t.strip()]
    effective_trigger = sync_trigger if sync_trigger != "manual" else "webhook"
else:
    task_ids = resolve_task_ids_reconciliacion()
    effective_trigger = "reconciliacion_nocturna"

print(f"Modo: {'tareas explícitas' if task_ids_raw else 'reconciliación'} | {len(task_ids)} tarea(s) a procesar")

# COMMAND ----------

resumen = {"ok": 0, "sin_spec_gold": 0, "tabla_no_existe_aun": 0, "error": 0}

for task_id in task_ids:
    try:
        task = client.get_task(task_id)

        producto, columnas = parse_producto_task(task.markdown_description, clickup_task_name=task.name)

        if producto is None:
            # No se pudo determinar el nombre de tabla gold_dev: la tarea
            # probablemente no ha llegado a 'spec gold', o usa la plantilla
            # antigua. No es un error de sistema, así que se registra pero
            # no se trata como fallo.
            uc_writer.log_sync_error(
                spark, task_id, "sin_nombre_tabla",
                f"No se encontró 'gold_dev.<schema>.<tabla>' en la descripción de la tarea '{task.name}' (status={task.status}).",
            )
            resumen["sin_spec_gold"] += 1
            continue

        uc_writer.upsert_producto(spark, producto, task.id, task.url, task.date_updated_iso)
        uc_writer.upsert_columnas(spark, producto.nombre_tabla, columnas, task.id)

        if uc_writer.table_exists(spark, producto.nombre_tabla):
            uc_writer.apply_uc_native_metadata(spark, producto, columnas, enable_tags=enable_uc_tags)
        else:
            uc_writer.log_sync_error(
                spark, task_id, "table_not_found",
                f"'{producto.nombre_tabla}' aún no existe en gold_dev; se guardó la especificación en "
                f"gobernanza.productos/columnas pero no se aplicó COMMENT/TAGS nativos de UC todavía.",
            )
            resumen["tabla_no_existe_aun"] += 1

        uc_writer.upsert_sync_control(spark, task.id, producto.nombre_tabla, task.status, task.date_updated_iso, effective_trigger)
        resumen["ok"] += 1

    except Exception as exc:  # una tarea mal formateada no debe tumbar el resto
        uc_writer.log_sync_error(spark, task_id, "excepcion", str(exc))
        resumen["error"] += 1

print(resumen)
if resumen["error"]:
    dbutils.notebook.exit(f"Terminado con {resumen['error']} error(es); revisar gold_dev.gobernanza._sync_errors")
