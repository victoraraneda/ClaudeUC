# Centros ANID - VDP  (Productos_Refinados)

id: source_0
template: source
templateVersion: 2.0.0
name: postulaciones_proyectos
position:
  x: 0
  y: 0
description:
  text: Read all data from the specified table.
  hash: 8c6dff16
previewCodeHash: 226afae3ab7dd611
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.dinv__subnac__gestion.postulaciones_proyectos
input: []

---
id: source_2
template: source
templateVersion: 2.0.0
name: roles
position:
  x: 600
  y: 155
description:
  text: Retrieve all data from the specified roles table.
  hash: a903e088
previewCodeHash: f6571235121b6aa3
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.dinv__subnac__gestion.roles
input: []

---
id: filter_4
template: filter
templateVersion: 2.0.0
name: filter_4
position:
  x: 300
  y: 0
description:
  text: Filter data to keep rows where id is not null and instrumento is in a specified list.
  hash: ac7a03bc
previewCodeHash: 3b42af0735297b78
codegenHash: d8c91e247e7ed9ff
previewMode: full
config:
  condition: id IS NOT NULL AND instrumento IN ('BASAL', 'CENTRO DE INVESTIGACION APLICADA', 'CENTRO DE INVESTIGACION DE INTERES NACIONAL', 'FONDAP', 'INSTITUTOS MILENIO CIENCIAS NATURALES Y EXACTAS', 'INSTITUTOS MILENIO CIENCIAS SOCIALES', 'EDUCACION')
input:
  - node: source_0
    input_port: data
    output_port: data

---
id: prepare_1
template: prepare
templateVersion: 1.0.0
name: Cambiar nombre a ID
position:
  x: 600
  y: 0
description:
  text: Create new columns by copying an existing column and expanding a list into separate rows.
  hash: 9bae3915
codegenHash: 0517a7ccfa379cb8
previewMode: full
config:
  actions:
    - type: formula
      target: id_interno_proyecto_centro
      expression: id
    - type: formula
      target: id_interno_rol
      expression: explode(roles)
input:
  - node: filter_4
    input_port: data
    output_port: filtered_data

---
id: join_3
template: join
templateVersion: 2.0.0
name: join_3
position:
  x: 900
  y: 77.5
description:
  text: Join left and right data using the id columns, keeping only selected columns from the left and right data, and keeping all records from the left data.
  hash: c1fed4d8
codegenHash: 30697015d7b4eab3
previewMode: "1000"
config:
  join_type: left
  join_keys:
    - left: id_interno_rol
      right: id
  join_conditions: ""
  match_case: false
  left_columns:
    edits:
      - column: monto_aprobado_pecuniario_del_subsidio
        checked: false
      - column: monto_aprobado_pecuniario_otros_aportantes
        checked: false
      - column: monto_total_uc_pecuniario_aprobado
        checked: false
      - column: monto_total_pecuniario_aprobado
        checked: false
      - column: proyecto_abstract
        checked: false
      - column: proyecto_interdisciplinario
        checked: false
      - column: proyecto_palabras_claves
        checked: false
      - column: pa_estado_del_proyecto
        checked: false
      - column: pa_resultado_de_postulacion
        checked: false
      - column: pa_plazo_de_ejecucion
        checked: false
      - column: monto_total_pecuniario_promedio_anual_aprobado
        checked: false
      - column: pa_rut_from_roles
        checked: false
      - column: proyecto_area_ocde
        checked: false
      - column: proyecto_disciplina_ocde
        checked: false
      - column: proyecto_ods
        checked: false
      - column: ir_sexo_vri
        checked: false
      - column: roles
        checked: false
      - column: fecha_original_de_termino_proyecto
        checked: false
    ordered: []
  right_columns:
    edits:
      - column: folio_nombres
        checked: false
      - column: id
        checked: false
      - column: postulacion_proyecto_asociado
        checked: false
      - column: fecha_ingesta
        checked: false
      - column: last_updated
        checked: false
    ordered: []
input:
  - node: prepare_1
    input_port: left
    output_port: prepared_data
  - node: source_2
    input_port: right
    output_port: data

---
id: filter_5
template: filter
templateVersion: 2.0.0
name: filter_5
position:
  x: 1200
  y: 77.5
description:
  text: Filter data to keep rows where the first element of 'pa_rut' matches the given pattern, and separate excluded rows.
  hash: 3a9f8daf
previewCodeHash: 98b4557d9ecb68c5
codegenHash: d8c91e247e7ed9ff
previewMode: "1000"
config:
  condition: regexp_like(pa_rut[0], '^\\d{7,8}-[0-9Kk]$')
input:
  - node: join_3
    input_port: data
    output_port: joined_data

---
id: prepare_6
template: prepare
templateVersion: 1.0.0
name: prepare_6
position:
  x: 1500
  y: 77.5
description:
  text: Create new columns by extracting parts, trimming, renaming, and setting default or null values.
  hash: e9d81210
previewCodeHash: ac54311d5901492f
codegenHash: 0517a7ccfa379cb8
previewMode: "1000"
config:
  actions:
    - type: formula
      target: rut_academico
      expression: CAST(SUBSTRING_INDEX(pa_rut[0], '-', 1) AS BIGINT)
    - type: formula
      target: dv_academico
      expression: LOWER(SUBSTRING_INDEX(pa_rut[0], '-', -1)) AS dv_academico
    - type: formula
      target: codigo_proyecto_centro
      expression: codigo_proyecto
    - type: formula
      target: nombre_centro_anid
      expression: TRIM(proyecto_titulo)
    - type: formula
      target: rol_academico
      expression: rol_investigador
    - type: formula
      target: fecha_inicio_participacion
      expression: fecha_inicio_rol
    - type: formula
      target: fecha_termino_participacion
      expression: fecha_termino_rol
    - type: formula
      target: instrumento_centro
      expression: instrumento
    - type: formula
      target: fuente_origen
      expression: '"Airtable Dirección de Investigación"'
    - type: formula
      target: fecha_creacion_origen
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      target: fecha_actualizacion_origen
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      target: fecha_creacion
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      target: fecha_actualizacion
      expression: CAST(NULL AS TIMESTAMP)
input:
  - node: filter_5
    input_port: data
    output_port: filtered_data

---
id: prepare_9
template: prepare
templateVersion: 1.0.0
name: prepare_9
position:
  x: 1800
  y: 77.5
description:
  text: Create a new column by hashing specified columns together.
  hash: af530751
codegenHash: 0517a7ccfa379cb8
config:
  actions:
    - type: formula
      target: huella_registro
      expression: "SHA2(CONCAT_WS('|',\r

        \  codigo_proyecto_centro,\r

        \  nombre_centro_anid,\r

        \  rol_academico,\r

        \  fecha_inicio_participacion,\r

        \  fecha_termino_participacion,\r

        \  instrumento_centro), 256)"
input:
  - node: prepare_6
    input_port: data
    output_port: prepared_data

---
id: select_7
template: transform
templateVersion: 3.0.0
name: select_7
position:
  x: 2100
  y: 77.5
description:
  text: Keep only selected columns in a specific order.
  hash: a3686c70
codegenHash: 1a3c17c6f2a1f062
previewMode: full
config:
  mode: select
  edits:
    - column: id_interno_proyecto_centro
    - column: id_interno_rol
    - column: huella_registro
    - column: rut_academico
    - column: dv_academico
    - column: codigo_proyecto_centro
    - column: nombre_centro_anid
    - column: rol_academico
    - column: fecha_inicio_participacion
    - column: fecha_termino_participacion
    - column: instrumento_centro
    - column: fuente_origen
    - column: fecha_creacion_origen
    - column: fecha_actualizacion_origen
    - column: fecha_creacion
    - column: fecha_actualizacion
  ordered:
    - id
    - agencia
    - anio_adjudicacion
    - anio_convocatoria
    - anio_postulacion
    - codigo_proyecto
    - fecha_de_termino_proyecto_extendido
    - fecha_inicio_proyecto
    - fuente_financiamiento
    - instrumento
    - proyecto_titulo
    - resultado_postulacion
    - unidad_academica_de_patrocinio
    - fecha_ingesta
    - last_updated
    - id_interno_proyecto_centro
    - id_interno_rol
    - huella_registro
    - rut_academico
    - dv_academico
    - codigo_proyecto_centro
    - nombre_centro_anid
    - rol_academico
    - fecha_inicio_participacion
    - fecha_termino_participacion
    - instrumento_centro
    - fuente_origen
    - fecha_creacion_origen
    - fecha_actualizacion_origen
    - fecha_creacion
    - fecha_actualizacion
    - fecha_inicio_rol
    - fecha_termino_rol
    - rol_investigador
    - institucion_investigador
    - pa_rut
    - fecha_creacion_silver
    - fecha_actualizacion_silver
input:
  - node: prepare_9
    input_port: data
    output_port: prepared_data

---
id: output_8
template: output
templateVersion: 3.0.0
name: gold_dev.security_prueba.centros_anid_vdp
position:
  x: 2400
  y: 77.5
description:
  text: Write data to a table named 'table_9', replacing any existing data.
  hash: 50f7c98c
codegenHash: 3c92dff8c411bd7d
previewMode: "1000"
config:
  output_type: table
  catalog: gold_dev
  schema: security_prueba
  table_name: centros_anid_vdp
  write_mode: overwrite
input:
  - node: select_7
    input_port: data
    output_port: transformed_data
