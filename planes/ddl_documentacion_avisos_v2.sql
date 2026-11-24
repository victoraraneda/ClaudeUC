-- Tabla de avisos v2 (P-32, condición B-5 / H16 del consejo 2026-11-23)
-- PROPUESTA, sin ejecutar. La v1 (gold_dev.gobernanza.documentacion_avisos, 11 columnas) se deja intacta.
-- Qué agrega la v2 respecto de la v1:
--   ambiente, bloque_version, estado_tarea, ejecutado_por, avisos_criticos  (la v1 no deja rastro de la versión del bloque
--   ni de quién corrió; sin eso no se detectan VDP con bloque desactualizado, H4).
-- Una tabla por ambiente: en prod se crea gold_prod.gobernanza.documentacion_avisos_v2 (lo hace Ingeniería, no yo).

CREATE TABLE IF NOT EXISTS gold_dev.gobernanza.documentacion_avisos_v2 (
  fecha_hora        TIMESTAMP COMMENT 'Momento de la ejecución del bloque de documentación',
  ambiente          STRING    COMMENT 'dev | prod (según el catálogo donde corre)',
  tabla             STRING    COMMENT 'Tabla documentada (catalogo.esquema.tabla)',
  task_id           STRING    COMMENT 'Id de la tarea de ClickUp que describe el producto',
  bloque_version    STRING    COMMENT 'DOC_BLOQUE_VERSION del VDP; permite detectar bloques desactualizados',
  modo              STRING    COMMENT 'Modo de ejecución (dev, prod, solo_documentar)',
  estado            STRING    COMMENT 'APLICADO | APLICADO_CON_BRECHAS | APLICADO_PARCIAL | APLICADO_SIN_LECTURA | PENDIENTE_REAPROBACION',
  estado_tarea      STRING    COMMENT 'Estado de la tarea en ClickUp al leerla (SIN_LECTURA si no se pudo)',
  lectura_clickup   STRING    COMMENT 'Resultado de la lectura de ClickUp',
  egreso_clickup    STRING    COMMENT 'Resultado del egreso de red hacia ClickUp',
  hash_aprobada     STRING    COMMENT 'Hash de la spec aprobada embebida en el VDP',
  hash_leida        STRING    COMMENT 'Hash de la spec leída desde ClickUp',
  sentencias        INT       COMMENT 'Sentencias COMMENT/SET TAGS aplicadas',
  avisos_criticos   INT       COMMENT 'Cantidad de avisos CRITICO (p. ej. columna sensible sin clasificar)',
  avisos            STRING    COMMENT 'Lista JSON de avisos "TIPO: detalle". Solo nombres de columnas y mensajes, nunca valores de datos',
  ejecutado_por     STRING    DEFAULT current_user() COMMENT 'Identidad que ejecutó el bloque (usuario o cuenta de servicio)'
)
COMMENT 'Registro de cada ejecución del bloque de documentación UC dentro de los VDP. Una fila por ejecución. Sin datos personales.'
TBLPROPERTIES (
  'delta.feature.allowColumnDefaults' = 'supported',
  'delta.logRetentionDuration'        = 'interval 400 days',   -- retención propuesta: 400 días (verificar con Gobierno)
  'delta.deletedFileRetentionDuration'= 'interval 30 days'
);

-- Permisos (verificar los nombres de grupo/cuenta con Ingeniería; no ejecutar sin OK):
-- GRANT SELECT ON TABLE gold_dev.gobernanza.documentacion_avisos_v2 TO `<grupo_gobierno_datos>`;
-- GRANT SELECT, MODIFY ON TABLE gold_dev.gobernanza.documentacion_avisos_v2 TO `<cuenta_de_servicio_del_job>`;

-- Retención de filas (mantención, a programar por Ingeniería; no ejecutar sin OK):
-- DELETE FROM gold_dev.gobernanza.documentacion_avisos_v2 WHERE fecha_hora < current_timestamp() - INTERVAL 400 DAYS;
