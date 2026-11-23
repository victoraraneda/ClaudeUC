# VDP - cubo_especialidades_medicas_pa  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: formaciones_academicas
position:
  x: 0
  y: 0
description:
  text: Load data from one configured source, which can be a file, a table, or a managed cloud provider file. Validate configuration and read the data into a table format.
  hash: db18d320
previewCodeHash: c4d1070b2443a20e
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793632553513
config:
  table_source:
    tableName: gold_dev.academico.formaciones_academicas
checkpoint:
  mode: auto
input: []

---
id: sql_1
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 300
  y: 0
description:
  text: Get academic degrees with personal info for training subtype 9.
  hash: 6660e0e7
previewCodeHash: c0e1f5ee131e6057
codegenHash: 93d0fe419523af76
updatedAt: 1793632591010
config:
  query: "SELECT\r

    fa.rut_academico,\r

    p.nombres,\r

    p.primer_apellido AS apellido_paterno,\r

    p.segundo_apellido AS apellido_materno,\r

    p.email_uc,\r

    TRIM(regexp_replace(fa.nombre_formacion, '^[^-]*-', '')) AS nombre_grado_academico,\r

    fa.anio_obtencion AS ano_obtenido,\r

    TRIM(regexp_replace(fa.nombre_formacion, '^[^-]*-', '')) AS area_especializacion,\r

    TRIM(substring_index(fa.nombre_formacion, '-', 1)) AS tipo_grado_academico,\r

    fa.institucion AS institucion_grado,\r

    fa.pais_institucion AS pais_institucion\r

    FROM gold_dev.academico.formaciones_academicas fa\r

    LEFT JOIN gold_dev.funcionario.personas p ON fa.rut_academico = p.rut_funcionario\r

    WHERE fa.id_subtipo_formacion = '9'"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
