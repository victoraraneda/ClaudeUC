-- BORRADOR v2 (2026-11-17, no ejecutado; ver planes/diseno_documentacion_replicable.md). Registro de documentación de productos Gold en gold_dev.
-- Origen: Manual UC v0.2 (secciones 3.1 y 3.2) con las decisiones del 2026-11-11 (P-15, P-17):
--   * vive en gold_dev (no en un catálogo `gobernanza` aparte);
--   * nombres de tag oficiales: data_steward_producto / data_steward_origen;
--   * append-only: una modificación inserta una fila nueva; nunca se actualiza ni se borra.
-- La vigencia se calcula al leer (ver Anexo A del manual):
--   ROW_NUMBER() OVER (PARTITION BY esquema, objeto ORDER BY fecha_registro DESC) = 1
--   (para columnas, PARTITION BY esquema, objeto, columna). No se crean vistas de vigencia.
-- Cambios v2: columna `subdominio` (aún sin definir: puede ir nula); vocabularios en snake_case; `multiples_fuentes`;
--   `responsable_tecnico` = correo. Los valores se normalizan a snake_case al CARGAR, no al aplicar.
-- Verificado el 2026-11-11: gold_dev.gobernanza.productos y .columnas NO existen todavía.
-- Los CSV deben ser generados por el Coordinador de Gobierno de Datos (etapa Spec Gold).
-- Se cargan cuando el producto está terminado; para pruebas basta con que esté desde la etapa `doc` en adelante.

CREATE TABLE IF NOT EXISTS gold_dev.gobernanza.productos (
  esquema                        STRING    NOT NULL COMMENT 'Esquema del objeto documentado (clave lógica, con objeto)',
  objeto                         STRING    NOT NULL COMMENT 'Nombre de la tabla u objeto documentado (clave lógica, con esquema)',
  descripcion                    STRING    COMMENT 'Qué es el producto; se compone en el COMMENT del objeto',
  objetivo                       STRING    COMMENT 'Para qué existe; se compone en el COMMENT del objeto',
  granularidad                   STRING    NOT NULL COMMENT 'Qué representa una fila; se compone en el COMMENT del objeto',
  detalle_fuentes                STRING    COMMENT 'Desglose por sistema de origen; obligatorio si el objeto es multi-fuente',
  dominio                        STRING    COMMENT 'Tag dominio (snake_case)',
  subdominio                     STRING    COMMENT 'Tag subdominio (snake_case; vocabulario abierto; alimenta indicadores del plan estratégico). Nulo mientras no esté definido',
  data_owner                     STRING    COMMENT 'Tag data_owner (se asigna por producto)',
  data_steward_producto          STRING    COMMENT 'Tag data_steward_producto',
  data_steward_origen            STRING    COMMENT 'Tag data_steward_origen; en objetos multi-fuente vale multiples_fuentes (exige detalle_fuentes)',
  responsable_tecnico            STRING    COMMENT 'Tag responsable_tecnico: correo de la persona (no el nombre)',
  clasificacion_producto         STRING    COMMENT 'Clasificación de la tabla: publico, interno o confidencial (distinta de sensibilidad_dato)',
  origen_descripcion             STRING    COMMENT 'especificacion, generada_por_ia o curada_manualmente',
  fecha_validacion_descripcion   DATE      COMMENT 'Fecha en que se validó la descripción; vacía si la spec no la trae',
  tarea_origen                   STRING    COMMENT 'Enlace a la tarea ClickUp de origen',
  fecha_registro                 TIMESTAMP NOT NULL COMMENT 'Auditoría: cuándo se insertó la fila; no se publica en Unity Catalog'
)
COMMENT 'Registro append-only de la ficha de documentación de cada producto Gold. Manual UC v0.2, sección 3.1.';

CREATE TABLE IF NOT EXISTS gold_dev.gobernanza.columnas (
  esquema             STRING    NOT NULL COMMENT 'Esquema del objeto (clave lógica)',
  objeto              STRING    NOT NULL COMMENT 'Objeto al que pertenece la columna (clave lógica)',
  columna             STRING    NOT NULL COMMENT 'Nombre de la columna (clave lógica)',
  descripcion         STRING    COMMENT 'Definición de la columna; se publica como COMMENT de la columna',
  sensibilidad_dato   STRING    COMMENT 'Clasificación del dato: normal, personal o sensible (distinta de clasificacion_producto)',
  origen_descripcion  STRING    COMMENT 'especificacion, generada_por_ia o curada_manualmente',
  fecha_registro      TIMESTAMP NOT NULL COMMENT 'Auditoría: cuándo se insertó la fila; no se publica en Unity Catalog'
)
COMMENT 'Registro append-only de la definición de cada columna de los productos Gold. Manual UC v0.2, sección 3.2.';
