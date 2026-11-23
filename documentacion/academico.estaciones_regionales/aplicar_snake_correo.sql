-- Generado 2026-11-17 14:54 desde productos.csv y columnas.csv
-- Catálogo de destino: gold_dev. REVISAR antes de ejecutar. Los tags requieren APPLY TAG.
ALTER TABLE gold_dev.academico.estaciones_regionales SET TAGS ('dominio' = 'academico', 'responsable_tecnico' = 'belen.zelada@uc.cl', 'clasificacion_producto' = 'interno', 'origen_descripcion' = 'especificacion');
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN dv_academico SET TAGS ('sensibilidad_dato' = 'personal', 'origen_descripcion' = 'especificacion');
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN fecha_actualizacion SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN fecha_actualizacion_origen SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN fecha_creacion SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN fecha_creacion_origen SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN fecha_inicio_rol SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN fecha_termino_rol SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN fuente_origen SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN huella_registro SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN id_estacion_regional SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN nombre_estacion_regional SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN rol_academico SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN rut_academico SET TAGS ('sensibilidad_dato' = 'personal', 'origen_descripcion' = 'especificacion');
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN vigencia_rol SET TAGS ('sensibilidad_dato' = 'normal', 'origen_descripcion' = 'especificacion');
