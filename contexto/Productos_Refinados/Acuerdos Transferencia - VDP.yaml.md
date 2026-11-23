# Acuerdos Transferencia - VDP  (Productos_Refinados)

id: source_0
template: source
templateVersion: 2.0.0
name: licencias
position:
  x: 0
  y: 0
description:
  text: Load all data from the specified table.
  hash: a8c16ac8
previewCodeHash: 6457f11f1a43af4e
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.dtd__licencias.licencias
input: []

---
id: source_1
template: source
templateVersion: 2.0.0
name: personas
position:
  x: 0
  y: 155
description:
  text: Read all data from the 'silver_dev.dtd__licencias.personas' table.
  hash: 0bba9a20
previewCodeHash: ae07c44e723039cb
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.dtd__licencias.personas
input: []

---
id: source_2
template: source
templateVersion: 2.0.0
name: organizaciones
position:
  x: 1209.4925651836136
  y: 314.1360605790775
description:
  text: Load data from the 'silver_dev.dtd__licencias.organizaciones' table.
  hash: 08c253a2
previewCodeHash: 6f071465ccc082e2
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.dtd__licencias.organizaciones
input: []

---
id: join_3
template: join
templateVersion: 2.0.0
name: Unir licencias y personas
position:
  x: 300
  y: 77.5
description:
  text: Keep all rows from the left table and add matching rows from the right table based on key columns.
  hash: 9d762827
codegenHash: 30697015d7b4eab3
previewMode: full
config:
  join_type: left
  join_keys:
    - left: investigador_a_principal
      right: id
  join_conditions: ""
  match_case: false
  left_columns:
    edits: []
    ordered: []
  right_columns:
    edits: []
    ordered: []
input:
  - node: source_0
    input_port: left
    output_port: data
  - node: source_1
    input_port: right
    output_port: data

---
id: unique_4
template: unique
templateVersion: 1.0.0
name: Deduplicar relación licencia - investigador
position:
  x: 600
  y: 77.5
description:
  text: Keep only unique rows based on selected columns without specific sorting.
  hash: 923759da
codegenHash: f37e4cbd06314ad6
previewMode: "1000"
config:
  unique_by_all_columns: false
  columns:
    - id
    - right_id
  sort_expressions: []
input:
  - node: join_3
    input_port: data
    output_port: joined_data

---
id: prepare_5
template: prepare
templateVersion: 1.0.0
name: Transformar columnas licencias-personas
position:
  x: 900
  y: 77.5
description:
  text: Create new columns by converting and transforming existing data columns.
  hash: 028db1e7
codegenHash: 0517a7ccfa379cb8
previewMode: "1000"
config:
  actions:
    - type: formula
      target: id_acuerdo_transferencia
      expression: CAST(id AS STRING)
    - type: formula
      target: id_academico_origen
      expression: CAST(investigador_a_principal AS STRING)
    - type: formula
      target: rut_academico
      expression: CAST(SPLIT(rut, '-')[0] AS BIGINT)
    - type: formula
      target: dv_academico
      expression: CAST(SPLIT(rut, '-')[1] AS STRING)
    - type: formula
      target: nombre_tecnologia
      expression: CAST(tecnologia AS STRING)
    - type: formula
      target: id_organizacion_licenciataria
      expression: SPLIT(licenciatario_link_organizacion, ',\s*')
    - type: formula
      target: exclusividad_acuerdo
      expression: "CASE \r

        \  WHEN LOWER(exclusividad) = 'exclusiva' THEN 'Exclusivo'\r

        \  WHEN LOWER(exclusividad) = 'no exclusiva' THEN 'No exclusivo'\r

        \  ELSE exclusividad\r

        END"
    - type: formula
      target: animo_retribucion_comercial
      expression: "CASE \r

        \  WHEN LOWER(animo_de_retribucion_comercial_si_no) = 'onerosa' THEN 'Oneroso'\r

        \  WHEN LOWER(animo_de_retribucion_comercial_si_no) = 'gratuita' THEN 'Gratuito'\r

        \  ELSE animo_de_retribucion_comercial_si_no\r

        END"
    - type: formula
      target: fecha_contrato
      expression: CAST(fecha_contrato AS DATE)
    - type: formula
      target: fecha_vigente_hasta
      expression: CAST(vigencia AS DATE)
    - type: formula
      target: vigencia
      expression: "CASE \r

        \  WHEN fecha_vigente_hasta >= CURRENT_DATE() THEN 'Vigente'\r

        \  ELSE 'No vigente'\r

        END"
    - type: formula
      target: unidad_asociada
      expression: TRANSFORM(facultad_1, x -> TRIM(x))
    - type: formula
      target: tipo_propiedad_intelectual_licenciada
      expression: TRANSFORM(tipo_from_pi_licenciada, x -> TRIM(x))
    - type: formula
      target: cantidad_derecho_autor_licenciado
      expression: SIZE(FILTER(tipo_from_pi_licenciada, x -> TRIM(x) = 'Derecho Autor'))
    - type: formula
      target: cantidad_secreto_industrial_licenciado
      expression: SIZE(FILTER(tipo_from_pi_licenciada, x -> TRIM(x) = 'Secreto Industrial'))
    - type: formula
      target: cantidad_variedad_vegetal_licenciada
      expression: SIZE(FILTER(tipo_from_pi_licenciada, x -> TRIM(x) = 'Variedad Vegetal'))
    - type: formula
      target: cantidad_derecho_autor_software_licenciado
      expression: SIZE(FILTER(tipo_from_pi_licenciada, x -> TRIM(x) = 'DA Software'))
    - type: formula
      target: cantidad_knowhow_licenciado
      expression: SIZE(FILTER(tipo_from_pi_licenciada, x -> TRIM(x) = 'Knowhow'))
    - type: formula
      target: cantidad_patente_licenciada
      expression: SIZE(FILTER(tipo_from_pi_licenciada, x -> TRIM(x) = 'Patente'))
    - type: formula
      target: fecha_creacion_origen
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      target: fecha_actualizacion_origen
      expression: CAST(NULL AS TIMESTAMP)
input:
  - node: unique_4
    input_port: data
    output_port: unique_data

---
id: select_6
template: transform
templateVersion: 3.0.0
name: seleccionar columnas licencias-personas
position:
  x: 1200
  y: 77.5
description:
  text: Remove specified columns from the data, keeping all others in the original order.
  hash: ca1b6504
codegenHash: 1a3c17c6f2a1f062
previewMode: "1000"
config:
  mode: passthrough
  edits:
    - column: id
      checked: false
    - column: cantidad_da
      checked: false
    - column: exclusividad
      checked: false
    - column: facultad_1
      checked: false
    - column: n_secreto_industrial
      checked: false
    - column: n_variedades_vegetales
      checked: false
    - column: n_da_software
      checked: false
    - column: n_knowhow
      checked: false
    - column: n_patentes
      checked: false
    - column: tecnologia
      checked: false
    - column: tipo_from_pi_licenciada
      checked: false
    - column: animo_de_retribucion_comercial_si_no
      checked: false
    - column: investigador_a_principal
      checked: false
    - column: licenciatario_link_organizacion
      checked: false
    - column: rut
      checked: false
    - column: right_id
      checked: false
    - column: fecha_creacion_silver
      checked: false
    - column: fecha_actualizacion_silver
      checked: false
    - column: right_fecha_creacion_silver
      checked: false
    - column: right_fecha_actualizacion_silver
      checked: false
  ordered:
    - id
    - id_acuerdo_transferencia
    - id_academico_origen
    - cantidad_da
    - exclusividad
    - facultad_1
    - fecha_contrato
    - genero_investigador_principal
    - n_secreto_industrial
    - n_variedades_vegetales
    - n_da_software
    - n_knowhow
    - n_patentes
    - tecnologia
    - tipo_from_pi_licenciada
    - vigencia
    - animo_de_retribucion_comercial_si_no
    - investigador_a_principal
    - licenciatario_link_organizacion
    - rut
    - right_id
    - rut_academico
    - dv_academico
    - nombre_tecnologia
    - id_organizacion_licenciataria
    - exclusividad_acuerdo
    - animo_retribucion_comercial
    - fecha_vigente_hasta
    - fecha_creacion_silver
    - fecha_actualizacion_silver
    - right_fecha_creacion_silver
    - right_fecha_actualizacion_silver
    - unidad_asociada
    - tipo_propiedad_intelectual_licenciada
    - cantidad_derecho_autor_licenciado
    - cantidad_secreto_industrial_licenciado
    - cantidad_variedad_vegetal_licenciada
    - cantidad_derecho_autor_software_licenciado
    - cantidad_knowhow_licenciado
    - cantidad_patente_licenciada
    - fecha_creacion_origen
    - fecha_actualizacion_origen
    - fecha_creacion
    - fecha_actualizacion
input:
  - node: prepare_5
    input_port: data
    output_port: prepared_data

---
id: python_e4f7a2b1
template: python
templateVersion: 1.0.0
name: Resolver nombres organizaciones
position:
  x: 1500
  y: 155
description:
  text: Replace license organization IDs with their names.
  hash: ac40c5b3
codegenHash: fa6539b8f7350edd
previewMode: full
config:
  code: |
    from pyspark.sql import functions as F

    df = inputs["data"][0]
    orgs = inputs["data"][1]

    org_map_df = orgs.select(
        F.map_from_entries(F.collect_list(F.struct("id", "nombre"))).alias("_org_map")
    )

    result = (
        df.crossJoin(org_map_df)
        .withColumn(
            "organizacion_licenciataria",
            F.expr("TRANSFORM(id_organizacion_licenciataria, id -> _org_map[id])")
        )
        .drop("_org_map")
    )
input:
  - node: select_6
    input_port: data
    output_port: transformed_data
  - node: source_2
    input_port: data
    output_port: data

---
id: filter_10
template: filter
templateVersion: 2.0.0
name: Filtro de nulos
position:
  x: 2100
  y: 155
description:
  text: Keep rows where both academic ID and licensed intellectual property type are present; separate the rest.
  hash: f5f66afb
previewCodeHash: 779319aa0417fa43
codegenHash: d8c91e247e7ed9ff
previewMode: full
config:
  condition: rut_academico IS NOT NULL AND tipo_propiedad_intelectual_licenciada IS NOT NULL
input:
  - node: python_e4f7a2b1
    input_port: data
    output_port: result

---
id: prepare_12
template: prepare
templateVersion: 1.0.0
name: prepare_12
position:
  x: 2400
  y: 155
description:
  text: Create new columns by extracting or transforming existing data, convert text to lowercase, set timestamps to null, and generate a unique hash fingerprint of selected columns.
  hash: 353bf182
previewCodeHash: fda4526feb40cd2b
codegenHash: 0517a7ccfa379cb8
previewMode: full
config:
  actions:
    - type: formula
      target: genero_investigador_principal
      expression: genero_investigador_principal[0]
    - type: formula
      target: fecha_creacion
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      target: fecha_actualizacion
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      target: dv_academico
      expression: LOWER(dv_academico)
    - type: formula
      target: fecha_creacion
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      target: fecha_actualizacion
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      target: huella_registro
      expression: "SHA2(CONCAT_WS('|',\r

        \  nombre_tecnologia,\r

        \  id_organizacion_licenciataria,\r

        \  organizacion_licenciataria,\r

        \  exclusividad_acuerdo,\r

        \  animo_retribucion_comercial,\r

        \  fecha_contrato,\r

        \  fecha_vigente_hasta,\r

        \  vigencia,\r

        \  genero_investigador_principal,\r

        \  unidad_asociada,\r

        \  tipo_propiedad_intelectual_licenciada), 256)"
input:
  - node: filter_10
    input_port: data
    output_port: filtered_data

---
id: select_9
template: transform
templateVersion: 3.0.0
name: Reordenar Columnas
position:
  x: 2700
  y: 155
description:
  text: Keep all columns without changes in original order.
  hash: e6c03e4f
previewCodeHash: 3550b45b8eb0ca99
codegenHash: 1a3c17c6f2a1f062
previewMode: full
config:
  mode: passthrough
  edits: []
  ordered:
    - id_acuerdo_transferencia
    - huella_registro
    - id_academico_origen
    - rut_academico
    - dv_academico
    - nombre_tecnologia
    - id_organizacion_licenciataria
    - organizacion_licenciataria
    - exclusividad_acuerdo
    - animo_retribucion_comercial
    - fecha_contrato
    - fecha_vigente_hasta
    - vigencia
    - genero_investigador_principal
    - unidad_asociada
    - tipo_propiedad_intelectual_licenciada
    - cantidad_derecho_autor_licenciado
    - cantidad_secreto_industrial_licenciado
    - cantidad_variedad_vegetal_licenciada
    - cantidad_derecho_autor_software_licenciado
    - cantidad_knowhow_licenciado
    - cantidad_patente_licenciada
    - fecha_creacion_origen
    - fecha_actualizacion_origen
    - fecha_creacion
    - fecha_actualizacion
input:
  - node: prepare_12
    input_port: data
    output_port: prepared_data

---
id: output_11
template: output
templateVersion: 3.0.0
name: gold_dev.security_prueba.acuerdo_transferencia_vdp
position:
  x: 3000
  y: 155
description:
  text: Overwrite or replace the specified table with the input data.
  hash: 51917f68
codegenHash: 3c92dff8c411bd7d
previewMode: full
config:
  output_type: table
  catalog: gold_dev
  schema: security_prueba
  table_name: acuerdo_transferencia_vdp
  write_mode: overwrite
input:
  - node: select_9
    input_port: data
    output_port: transformed_data
