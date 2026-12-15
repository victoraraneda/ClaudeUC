-- =============================================================================
-- DDL: esquema de gobernanza para gold_dev
-- =============================================================================
-- Ejecutar una sola vez (o vía el notebook 00_setup en jobs/) para crear el
-- esquema gold_dev.gobernanza y sus tablas.
--
-- Diseño:
--   - productos / columnas: la copia "de negocio" versionada y consultable con
--     SQL corriente, pensada para que cualquiera (no solo Unity Catalog UI)
--     pueda auditar qué se documentó y cuándo.
--   - _sync_control: watermark de sincronización por tarea de ClickUp, para que
--     el job incremental sepa qué tareas ya procesó y evitar reprocesar todo el
--     tablero cada vez.
--   - _sync_errors: cola de errores por tarea, para que un producto mal
--     formateado en ClickUp no tumbe la sincronización de los demás.
-- =============================================================================

CREATE SCHEMA IF NOT EXISTS gold_dev.gobernanza
COMMENT 'Metadatos de gobernanza de datos (definiciones y tags) sincronizados desde ClickUp para las tablas de gold_dev.';

-- -----------------------------------------------------------------------------
-- Tabla de productos (una fila por tabla física en gold_dev)
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS gold_dev.gobernanza.productos (
  nombre_tabla        STRING      NOT NULL COMMENT 'Nombre completo de la tabla en gold_dev, formato catalogo.esquema.tabla (ej. gold_dev.academico.diplomado_docencia_uc).',
  definicion          STRING               COMMENT 'Objetivo/definición funcional del producto, extraído de la sección "Objetivo del producto" de la tarea ClickUp.',
  tags                ARRAY<STRING>        COMMENT 'Tags de clasificación del producto (ej. confidencial, público). Extraídos de la sección de documentación UC de la tarea.',
  clickup_task_id     STRING               COMMENT 'ID de la tarea ClickUp que es la fuente de verdad de este producto (permite ir directo a la tarea sin buscar por nombre).',
  clickup_task_url    STRING               COMMENT 'URL directa a la tarea ClickUp.',
  clickup_updated_at  TIMESTAMP            COMMENT 'date_updated de la tarea ClickUp en el momento de esta sincronización, usado como watermark.',
  sync_at             TIMESTAMP            COMMENT 'Momento en que este registro fue escrito/actualizado por el job de sincronización.',
  CONSTRAINT productos_pk PRIMARY KEY (nombre_tabla)
)
USING DELTA
COMMENT 'Definiciones y tags a nivel de tabla (producto de datos) para gold_dev, sincronizados desde ClickUp.';

-- -----------------------------------------------------------------------------
-- Tabla de columnas (una fila por columna documentada de cada producto)
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS gold_dev.gobernanza.columnas (
  nombre_tabla        STRING      NOT NULL COMMENT 'Nombre completo de la tabla en gold_dev a la que pertenece la columna.',
  nombre_columna      STRING      NOT NULL COMMENT 'Nombre de la columna, tal como aparece en la tabla "Campos" de la tarea ClickUp.',
  definicion          STRING               COMMENT 'Descripción/definición de la columna (incluye regla de negocio o transformación cuando la tarea la especifica).',
  tags                ARRAY<STRING>        COMMENT 'Tags de clasificación de la columna (ej. PK, confidencial, público, interno).',
  clickup_task_id     STRING               COMMENT 'ID de la tarea ClickUp de origen (la misma que en productos.clickup_task_id).',
  sync_at             TIMESTAMP            COMMENT 'Momento en que este registro fue escrito/actualizado por el job de sincronización.',
  CONSTRAINT columnas_pk PRIMARY KEY (nombre_tabla, nombre_columna)
)
USING DELTA
COMMENT 'Definiciones y tags a nivel de columna para las tablas de gold_dev, sincronizados desde ClickUp.';

-- -----------------------------------------------------------------------------
-- Control de sincronización (watermark incremental + idempotencia)
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS gold_dev.gobernanza._sync_control (
  clickup_task_id     STRING      NOT NULL COMMENT 'ID de la tarea producto en ClickUp.',
  nombre_tabla        STRING               COMMENT 'Nombre completo resuelto de la tabla gold_dev (si se pudo extraer).',
  clickup_status      STRING               COMMENT 'Status de la tarea en ClickUp al momento de la última sincronización (ej. gobd gate, complete).',
  last_clickup_update TIMESTAMP            COMMENT 'date_updated de la tarea en el último sync exitoso; se usa como filtro incremental en el job de reconciliación.',
  last_sync_at        TIMESTAMP            COMMENT 'Momento del último sync exitoso.',
  last_sync_trigger   STRING               COMMENT 'webhook | reconciliacion_nocturna | manual',
  CONSTRAINT sync_control_pk PRIMARY KEY (clickup_task_id)
)
USING DELTA
COMMENT 'Watermark de sincronización ClickUp -> Unity Catalog, por tarea/producto.';

-- -----------------------------------------------------------------------------
-- Cola de errores (para que una tarea mal formateada no bloquee el resto)
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS gold_dev.gobernanza._sync_errors (
  clickup_task_id     STRING               COMMENT 'ID de la tarea que falló al procesar.',
  error_type          STRING               COMMENT 'parse_error | table_not_found | uc_permission_error | clickup_api_error | otro.',
  error_message       STRING               COMMENT 'Detalle del error para debugging.',
  occurred_at         TIMESTAMP            COMMENT 'Momento en que ocurrió el error.',
  raw_payload         STRING               COMMENT 'Payload o contexto relevante (recortado) para reproducir el error.'
)
USING DELTA
COMMENT 'Errores de sincronización ClickUp -> Unity Catalog, para revisión manual sin detener el job completo.';
