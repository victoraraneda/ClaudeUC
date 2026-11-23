-- Generado 2026-11-17 15:34 desde productos.csv y columnas.csv
-- Catálogo de destino: gold_dev. REVISAR antes de ejecutar. Los tags requieren APPLY TAG.
COMMENT ON TABLE gold_dev.academico.secretos_comerciales IS 'Tabla que registra la relación entre cada secreto comercial documentado ante la Universidad y los académicos asociados a él, incluyendo la fecha de firma del acuerdo.
Objetivo: Permitir identificar qué acuerdos de confidencialidad y secretos comerciales existen documentados, asociados a académicos de la institución, a nivel de académico individual.
Granularidad: Una fila representa la relación entre un secreto comercial y uno de los académicos asociados a él.
Fuentes: Airtable VRIP (capa Silver): silver_dev.dtd__patentes.secretos_comerciales y silver_dev.dtd__patentes.personas.';
ALTER TABLE gold_dev.academico.secretos_comerciales SET TAGS ('dominio' = 'academico', 'data_owner' = 'Director/a de Transferencia y Desarrollo, DTD', 'data_steward_producto' = 'DDC - Analista QA', 'data_steward_origen' = 'Subdirector/a de Transferencia y Propiedad Intelectual, DTD', 'responsable_tecnico' = 'ignacio.marin@uc.cl', 'clasificacion_producto' = 'interno', 'origen_descripcion' = 'especificacion', 'tarea_origen' = 'https://app.clickup.com/t/86b8tqvgd');
COMMENT ON COLUMN gold_dev.academico.secretos_comerciales.dv_academico IS 'Dígito verificador del RUT del académico.';
ALTER TABLE gold_dev.academico.secretos_comerciales ALTER COLUMN dv_academico SET TAGS ('sensibilidad_dato' = 'personal', 'origen_descripcion' = 'especificacion');
COMMENT ON COLUMN gold_dev.academico.secretos_comerciales.fecha_actualizacion IS 'Fecha de última actualización del registro en Gold.';
ALTER TABLE gold_dev.academico.secretos_comerciales ALTER COLUMN fecha_actualizacion SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
COMMENT ON COLUMN gold_dev.academico.secretos_comerciales.fecha_actualizacion_origen IS 'Fecha de última actualización del registro en origen.';
ALTER TABLE gold_dev.academico.secretos_comerciales ALTER COLUMN fecha_actualizacion_origen SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
COMMENT ON COLUMN gold_dev.academico.secretos_comerciales.fecha_creacion IS 'Fecha de creación del registro en Gold.';
ALTER TABLE gold_dev.academico.secretos_comerciales ALTER COLUMN fecha_creacion SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
COMMENT ON COLUMN gold_dev.academico.secretos_comerciales.fecha_creacion_origen IS 'Fecha de creación del registro en origen.';
ALTER TABLE gold_dev.academico.secretos_comerciales ALTER COLUMN fecha_creacion_origen SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
COMMENT ON COLUMN gold_dev.academico.secretos_comerciales.fecha_firma_secreto IS 'Fecha de firma del acuerdo de secreto comercial.';
ALTER TABLE gold_dev.academico.secretos_comerciales ALTER COLUMN fecha_firma_secreto SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
COMMENT ON COLUMN gold_dev.academico.secretos_comerciales.fuente_origen IS 'Sistema de origen del registro.';
ALTER TABLE gold_dev.academico.secretos_comerciales ALTER COLUMN fuente_origen SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
COMMENT ON COLUMN gold_dev.academico.secretos_comerciales.genero_investigador_principal IS 'Género del investigador principal del secreto; se replica en todas las filas del mismo secreto.';
ALTER TABLE gold_dev.academico.secretos_comerciales ALTER COLUMN genero_investigador_principal SET TAGS ('sensibilidad_dato' = 'personal', 'origen_descripcion' = 'curada_manualmente');
COMMENT ON COLUMN gold_dev.academico.secretos_comerciales.huella_registro IS 'Hash de las columnas de negocio del registro, usado para detección de cambios.';
ALTER TABLE gold_dev.academico.secretos_comerciales ALTER COLUMN huella_registro SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
COMMENT ON COLUMN gold_dev.academico.secretos_comerciales.referencia_interna_secreto IS 'Identificador único del secreto comercial en Airtable VRIP.';
ALTER TABLE gold_dev.academico.secretos_comerciales ALTER COLUMN referencia_interna_secreto SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
COMMENT ON COLUMN gold_dev.academico.secretos_comerciales.rut_academico IS 'RUT del académico asociado al secreto.';
ALTER TABLE gold_dev.academico.secretos_comerciales ALTER COLUMN rut_academico SET TAGS ('sensibilidad_dato' = 'personal', 'origen_descripcion' = 'especificacion');
