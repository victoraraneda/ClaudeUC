"""
uc_writer.py
============
Escribe los resultados del parser (ProductoRecord + ColumnaRecord) en dos
lugares, con propósitos distintos:

  1. gold_dev.gobernanza.productos / .columnas
     La copia "de negocio", consultable con SQL corriente por cualquiera
     (BI, otros equipos, auditoría), versionada como cualquier tabla Delta.

  2. Metadata nativa de Unity Catalog (COMMENT + tags gobernados) sobre la
     tabla y columnas reales en gold_dev.<schema>.<tabla>.
     Esto es lo que hace que la definición aparezca directamente en Catalog
     Explorer / se pueda descubrir con SEARCH TABLES o Genie, sin tener que
     saber que existe la tabla de gobernanza.

Ambas escrituras son idempotentes (MERGE / ALTER ... SET, no INSERT ciego),
así que reprocesar la misma tarea de ClickUp dos veces no duplica filas ni
folclore. La escritura a las tablas de gobernanza SIEMPRE se intenta,
incluso si la tabla física en gold_dev todavía no existe (para no perder
la especificación); la escritura de metadata nativa de UC se OMITE si la
tabla física no existe todavía, y se deja registrado en _sync_errors como
'table_not_found' (no es un error real: la tarea puede estar en 'gobd gate'
antes de que el build haya corrido).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from campos_parser import ColumnaRecord, ProductoRecord


def table_exists(spark, full_name: str) -> bool:
    try:
        return spark.catalog.tableExists(full_name)
    except Exception:
        # fallback por si tableExists no está disponible en la versión de runtime
        catalog, schema, table = full_name.split(".")
        rows = spark.sql(
            f"""
            SELECT 1 FROM {catalog}.information_schema.tables
            WHERE table_schema = '{schema}' AND table_name = '{table}'
            """
        ).collect()
        return len(rows) > 0


def _sql_string(value: Optional[str]) -> str:
    if value is None:
        return "NULL"
    escaped = value.replace("'", "''")
    return f"'{escaped}'"


def _sql_array(values: list[str]) -> str:
    if not values:
        return "array()"
    return "array(" + ", ".join(_sql_string(v) for v in values) + ")"


def upsert_producto(spark, producto: ProductoRecord, clickup_task_id: str, clickup_task_url: str, clickup_updated_at_iso: str) -> None:
    spark.sql(
        f"""
        MERGE INTO gold_dev.gobernanza.productos AS t
        USING (
          SELECT
            {_sql_string(producto.nombre_tabla)}      AS nombre_tabla,
            {_sql_string(producto.definicion)}        AS definicion,
            {_sql_array(producto.tags)}                AS tags,
            {_sql_string(clickup_task_id)}             AS clickup_task_id,
            {_sql_string(clickup_task_url)}            AS clickup_task_url,
            TIMESTAMP({_sql_string(clickup_updated_at_iso)}) AS clickup_updated_at,
            current_timestamp()                        AS sync_at
        ) AS s
        ON t.nombre_tabla = s.nombre_tabla
        WHEN MATCHED THEN UPDATE SET *
        WHEN NOT MATCHED THEN INSERT *
        """
    )


def upsert_columnas(spark, nombre_tabla: str, columnas: list[ColumnaRecord], clickup_task_id: str) -> None:
    if not columnas:
        return
    values_sql = ",\n".join(
        f"""(
            {_sql_string(nombre_tabla)},
            {_sql_string(c.nombre_columna)},
            {_sql_string(c.definicion)},
            {_sql_array(c.tags)},
            {_sql_string(clickup_task_id)},
            current_timestamp()
        )"""
        for c in columnas
    )
    spark.sql(
        f"""
        MERGE INTO gold_dev.gobernanza.columnas AS t
        USING (
          SELECT * FROM (VALUES
            {values_sql}
          ) AS v(nombre_tabla, nombre_columna, definicion, tags, clickup_task_id, sync_at)
        ) AS s
        ON t.nombre_tabla = s.nombre_tabla AND t.nombre_columna = s.nombre_columna
        WHEN MATCHED THEN UPDATE SET *
        WHEN NOT MATCHED THEN INSERT *
        """
    )
    # Limpieza: si una columna fue documentada antes y ya no aparece en la
    # tabla "Campos" (se eliminó o se renombró en ClickUp), no la dejamos
    # como basura huérfana.
    nombres_actuales = ", ".join(_sql_string(c.nombre_columna) for c in columnas)
    spark.sql(
        f"""
        DELETE FROM gold_dev.gobernanza.columnas
        WHERE nombre_tabla = {_sql_string(nombre_tabla)}
          AND nombre_columna NOT IN ({nombres_actuales})
        """
    )


def apply_uc_native_metadata(spark, producto: ProductoRecord, columnas: list[ColumnaRecord], enable_tags: bool = True) -> None:
    """Aplica COMMENT y (opcionalmente) tags gobernados directamente sobre la
    tabla física en gold_dev. Requiere que quien ejecuta el job tenga
    privilegio MODIFY / APPLY TAG sobre la tabla en Unity Catalog.

    enable_tags=False permite desactivar `SET TAGS` en workspaces donde los
    governed tags de Unity Catalog aún no están habilitados, sin perder el
    resto de la sincronización (los tags igual quedan en
    gold_dev.gobernanza.productos/columnas).
    """
    nombre_tabla = producto.nombre_tabla
    if producto.definicion:
        spark.sql(f"COMMENT ON TABLE {nombre_tabla} IS {_sql_string(producto.definicion)}")

    if enable_tags and producto.tags:
        tags_sql = ", ".join(f"{_sql_string(t)} = ''" for t in producto.tags)
        spark.sql(f"ALTER TABLE {nombre_tabla} SET TAGS ({tags_sql})")

    for columna in columnas:
        if columna.definicion:
            spark.sql(
                f"ALTER TABLE {nombre_tabla} ALTER COLUMN `{columna.nombre_columna}` "
                f"COMMENT {_sql_string(columna.definicion)}"
            )
        if enable_tags and columna.tags:
            tags_sql = ", ".join(f"{_sql_string(t)} = ''" for t in columna.tags)
            spark.sql(
                f"ALTER TABLE {nombre_tabla} ALTER COLUMN `{columna.nombre_columna}` SET TAGS ({tags_sql})"
            )


def upsert_sync_control(spark, clickup_task_id: str, nombre_tabla: Optional[str], clickup_status: str, clickup_updated_at_iso: str, trigger: str) -> None:
    spark.sql(
        f"""
        MERGE INTO gold_dev.gobernanza._sync_control AS t
        USING (
          SELECT
            {_sql_string(clickup_task_id)}                     AS clickup_task_id,
            {_sql_string(nombre_tabla)}                         AS nombre_tabla,
            {_sql_string(clickup_status)}                       AS clickup_status,
            TIMESTAMP({_sql_string(clickup_updated_at_iso)})     AS last_clickup_update,
            current_timestamp()                                  AS last_sync_at,
            {_sql_string(trigger)}                              AS last_sync_trigger
        ) AS s
        ON t.clickup_task_id = s.clickup_task_id
        WHEN MATCHED THEN UPDATE SET *
        WHEN NOT MATCHED THEN INSERT *
        """
    )


def log_sync_error(spark, clickup_task_id: str, error_type: str, error_message: str, raw_payload: str = "") -> None:
    spark.sql(
        f"""
        INSERT INTO gold_dev.gobernanza._sync_errors
        VALUES (
          {_sql_string(clickup_task_id)},
          {_sql_string(error_type)},
          {_sql_string(error_message[:2000])},
          current_timestamp(),
          {_sql_string(raw_payload[:2000])}
        )
        """
    )
