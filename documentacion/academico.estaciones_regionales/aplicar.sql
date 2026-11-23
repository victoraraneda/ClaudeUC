-- Generado 2026-11-11 13:57 desde productos.csv y columnas.csv
-- Catálogo de destino: gold_dev. REVISAR antes de ejecutar. Los tags requieren APPLY TAG.
COMMENT ON TABLE gold_dev.academico.estaciones_regionales IS 'Tabla que registra la participación histórica y vigente de académicos UC (Académico Miembro y Director) en Estaciones Regionales UC, según lo gestionado en Airtable VRIP, indicando la estación, el tipo de vínculo (rol) y el período de participación.
Objetivo: Permitir a VRIP y Portafolio Académico identificar qué académicos UC participan o han participado en Estaciones Regionales UC, y las características de dicha participación (estación, rol, período), para apoyar el seguimiento y gestión de la Red de Centros y Estaciones Regionales UC (RCER).
Granularidad: La participación de un académico UC (rol Académico miembro o Director) en una Estación Regional UC específica, para un período de vínculo determinado. Un mismo académico puede tener más de un rol registrado en la misma estación (p. ej. ha sido Académico miembro y, en otro período, Director de la misma estación); por eso la combinación estación + académico + rol define una fila distinta.
Fuentes: Airtable VRIP (capa Silver): silver_dev.rcer.roles_rcer (fuente principal) y silver_dev.rcer.centros_y_estaciones_regionales_uc (complementaria).';
ALTER TABLE gold_dev.academico.estaciones_regionales SET TAGS ('dominio' = 'Académico', 'data_owner' = 'Director/a de Investigación, DINV', 'steward_producto' = 'DDC - Analista QA', 'steward_origen' = 'Coordinador Ejecutivo RCER UC', 'responsable_tecnico' = 'Belén Zelada', 'clasificacion_producto' = 'Interno', 'origen_descripcion' = 'Especificación', 'tarea_origen' = 'https://app.clickup.com/t/86b8tqvf1');
COMMENT ON COLUMN gold_dev.academico.estaciones_regionales.dv_academico IS 'Dígito verificador del RUT del académico';
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN dv_academico SET TAGS ('sensibilidad_dato' = 'Personal', 'origen_descripcion' = 'Especificación');
COMMENT ON COLUMN gold_dev.academico.estaciones_regionales.fecha_actualizacion IS 'Fecha de última actualización del registro en Gold';
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN fecha_actualizacion SET TAGS ('sensibilidad_dato' = 'Normal', 'origen_descripcion' = 'Especificación');
COMMENT ON COLUMN gold_dev.academico.estaciones_regionales.fecha_actualizacion_origen IS 'Fecha de última actualización del registro en el sistema de origen';
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN fecha_actualizacion_origen SET TAGS ('sensibilidad_dato' = 'Normal', 'origen_descripcion' = 'Especificación');
COMMENT ON COLUMN gold_dev.academico.estaciones_regionales.fecha_creacion IS 'Fecha de creación del registro en Gold';
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN fecha_creacion SET TAGS ('sensibilidad_dato' = 'Normal', 'origen_descripcion' = 'Especificación');
COMMENT ON COLUMN gold_dev.academico.estaciones_regionales.fecha_creacion_origen IS 'Fecha de creación del registro en el sistema de origen';
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN fecha_creacion_origen SET TAGS ('sensibilidad_dato' = 'Normal', 'origen_descripcion' = 'Especificación');
COMMENT ON COLUMN gold_dev.academico.estaciones_regionales.fecha_inicio_rol IS 'Fecha de inicio del rol en la estación';
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN fecha_inicio_rol SET TAGS ('sensibilidad_dato' = 'Normal', 'origen_descripcion' = 'Especificación');
COMMENT ON COLUMN gold_dev.academico.estaciones_regionales.fecha_termino_rol IS 'Fecha de término del rol en la estación';
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN fecha_termino_rol SET TAGS ('sensibilidad_dato' = 'Normal', 'origen_descripcion' = 'Especificación');
COMMENT ON COLUMN gold_dev.academico.estaciones_regionales.fuente_origen IS 'Sistema de origen del registro';
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN fuente_origen SET TAGS ('sensibilidad_dato' = 'Normal', 'origen_descripcion' = 'Especificación');
COMMENT ON COLUMN gold_dev.academico.estaciones_regionales.huella_registro IS 'Huella (hash) calculada sobre las columnas de negocio del registro';
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN huella_registro SET TAGS ('sensibilidad_dato' = 'Normal', 'origen_descripcion' = 'Especificación');
COMMENT ON COLUMN gold_dev.academico.estaciones_regionales.id_estacion_regional IS 'Identificador de la Estación Regional UC';
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN id_estacion_regional SET TAGS ('sensibilidad_dato' = 'Normal', 'origen_descripcion' = 'Especificación');
COMMENT ON COLUMN gold_dev.academico.estaciones_regionales.nombre_estacion_regional IS 'Nombre de la Estación Regional UC';
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN nombre_estacion_regional SET TAGS ('sensibilidad_dato' = 'Normal', 'origen_descripcion' = 'Especificación');
COMMENT ON COLUMN gold_dev.academico.estaciones_regionales.rol_academico IS 'Tipo de vínculo del académico con la estación (vocabulario controlado)';
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN rol_academico SET TAGS ('sensibilidad_dato' = 'Normal', 'origen_descripcion' = 'Especificación');
COMMENT ON COLUMN gold_dev.academico.estaciones_regionales.rut_academico IS 'RUT del académico, sin DV';
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN rut_academico SET TAGS ('sensibilidad_dato' = 'Personal', 'origen_descripcion' = 'Especificación');
COMMENT ON COLUMN gold_dev.academico.estaciones_regionales.vigencia_rol IS 'Vigencia del rol (vocabulario controlado)';
ALTER TABLE gold_dev.academico.estaciones_regionales ALTER COLUMN vigencia_rol SET TAGS ('sensibilidad_dato' = 'Normal', 'origen_descripcion' = 'Especificación');
