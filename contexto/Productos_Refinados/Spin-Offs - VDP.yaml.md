# Spin-Offs - VDP  (Productos_Refinados)

id: source_0
template: source
templateVersion: 2.0.0
name: spinoffs_uc
position:
  x: 300
  y: 387.5
description:
  text: Read all data from the specified table.
  hash: eafb2dc8
previewCodeHash: fcacdbbaf4619fe5
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.dtd__spinoff.spinoffs_uc
input: []

---
id: source_1
template: source
templateVersion: 2.0.0
name: activity_instances
position:
  x: 0
  y: 0
description:
  text: Load all data from the specified activity instances table.
  hash: 987f2cd3
previewCodeHash: 37fc9f01c5ece89d
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.portafolio.activity_instances
input: []

---
id: source_10
template: source
templateVersion: 2.0.0
name: organizaciones
position:
  x: 900
  y: 620
description:
  text: Load all data from the 'organizaciones' table in the 'silver_dev.dtd__spinoff' database.
  hash: 5adf78d3
previewCodeHash: ddf8e874a77cc04e
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.dtd__spinoff.organizaciones
input: []

---
id: source_2
template: source
templateVersion: 2.0.0
name: personas
position:
  x: 600
  y: 542.5
description:
  text: Load all data from the 'silver_dev.dtd__spinoff.personas' table.
  hash: 1b234007
previewCodeHash: d0fef8566533544f
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.dtd__spinoff.personas
input: []

---
id: source_6
template: source
templateVersion: 2.0.0
name: user_activity_rels
position:
  x: 300
  y: 155
description:
  text: Load all data from the specified table.
  hash: 0a49fcc6
previewCodeHash: abe47a6fc30d306b
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.portafolio.user_activity_rels
input: []

---
id: source_8
template: source
templateVersion: 2.0.0
name: users
position:
  x: 600
  y: 232.5
description:
  text: Load all data from the silver_dev.portafolio.users table.
  hash: 25e03c40
previewCodeHash: cfe53ffe19179110
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.portafolio.users
input: []

---
id: sql_12
template: sql
templateVersion: 1.0.0
name: Extraer datos de activity_fields
position:
  x: 900
  y: 310
description:
  text: Group by activity instance and extract specific values for spin off name, technology, and year of constitution.
  hash: 0827753f
previewCodeHash: 76f14fbe5b83f45a
codegenHash: 93d0fe419523af76
config:
  query: "SELECT \r

    \    activity_instance_id,\r

    \    MAX(CASE WHEN activity_field_id IN (684) THEN value END) AS nombre_spin_off,\r

    \    MAX(CASE WHEN activity_field_id IN (685) THEN value END) AS tecnologia,\r

    \    MAX(CASE WHEN activity_field_id IN (686) THEN value END) AS ano_de_constitucion\r

    \  FROM silver_dev.portafolio.activity_instance_field_values\r

    \  WHERE activity_field_id IN (684, 685, 686)\r

    \  GROUP BY activity_instance_id"
input: []

---
id: prepare_3
template: prepare
templateVersion: 1.0.0
name: Explode de spinoffs por persona
position:
  x: 600
  y: 387.5
description:
  text: Create a new column by splitting a string into list items, cleaning characters, trimming spaces, and expanding the list into multiple rows.
  hash: d04b6bcb
previewCodeHash: 7be560c3044a672a
codegenHash: 0517a7ccfa379cb8
config:
  actions:
    - type: formula
      target: persona_licencia
      expression: explode(TRANSFORM(SPLIT(REGEXP_REPLACE(personas_para_dtd_final, '[\\[\\]"]', ''), ','), x -> TRIM(x)))
input:
  - node: source_0
    input_port: data
    output_port: data

---
id: filter_5
template: filter
templateVersion: 2.0.0
name: Filtrar Template 100
position:
  x: 300
  y: 0
description:
  text: Keep rows where activity_template_id is 100, separate others.
  hash: 0d78606d
previewCodeHash: 4230507036fa153f
codegenHash: d8c91e247e7ed9ff
previewMode: full
config:
  condition: activity_template_id = 100 AND is_local IN ('false')
input:
  - node: source_1
    input_port: data
    output_port: data

---
id: join_4
template: join
templateVersion: 3.0.0
name: Unir spinoff con persona Airtable
position:
  x: 900
  y: 465
description:
  text: Left join two inputs on persona_licencia matching id, omitting some specified columns.
  hash: ae822398
previewCodeHash: 4e818099ed689cb1
codegenHash: ea5821d113ebbb3b
previewMode: full
config:
  join_type: left
  match_case: false
  multi_table: false
  conditions:
    - left_input: 0
      right_input: 1
      join_keys:
        - left: persona_licencia
          right: id
      join_conditions: ""
  columns:
    - edits:
        - column: numero
          checked: false
        - column: fecha_creacion_silver
          checked: false
        - column: fecha_actualizacion_silver
          checked: false
      ordered: []
    - edits:
        - column: id
          checked: false
        - column: fecha_creacion_silver
          checked: false
        - column: fecha_actualizacion_silver
          checked: false
      ordered: []
input:
  - node: prepare_3
    input_port: left
    output_port: prepared_data
  - node: source_2
    input_port: right
    output_port: data

---
id: join_7
template: join
templateVersion: 3.0.0
name: Unir activity_instance_id con rels
position:
  x: 600
  y: 77.5
description:
  text: Join two tables using id and activity_instance_id columns, keeping only selected columns from the left table, and output matched and unmatched rows separately.
  hash: "2321e690"
previewCodeHash: 1955fafa923d45b0
codegenHash: ea5821d113ebbb3b
previewMode: full
config:
  join_type: split_join
  match_case: false
  multi_table: false
  conditions:
    - left_input: 0
      right_input: 1
      join_keys:
        - left: id
          right: activity_instance_id
      join_conditions: ""
  columns:
    - edits:
        - column: activity_template_id
          checked: false
        - column: name
          checked: false
        - column: legacy_id
          checked: false
        - column: discarded_at
          checked: false
        - column: activity_upload_id
          checked: false
        - column: original_version_id
          checked: false
        - column: calculated_id
          checked: false
        - column: is_local
          checked: false
        - column: fecha_ingesta_silver
          checked: false
        - column: fecha_actualizacion_silver
          checked: false
      ordered: []
    - edits:
        - column: id
          checked: false
        - column: activity_instance_id
          checked: false
        - column: favorite
          checked: false
        - column: discarded_at
          checked: false
        - column: created_at
          checked: false
        - column: updated_at
          checked: false
        - column: fecha_ingesta_silver
          checked: false
        - column: fecha_actualizacion_silver
          checked: false
      ordered: []
input:
  - node: filter_5
    input_port: left
    output_port: filtered_data
  - node: source_6
    input_port: right
    output_port: data

---
id: join_11
template: join
templateVersion: 3.0.0
name: Unir spinoff con organizacion airtable
position:
  x: 1200
  y: 542.5
description:
  text: Join two data sets on organization ID, excluding some columns from the right data set, and provide unmatched rows from both sides.
  hash: 4d19251b
previewCodeHash: 3511e80f7bf237af
codegenHash: ea5821d113ebbb3b
previewMode: full
config:
  join_type: split_join
  match_case: false
  multi_table: false
  conditions:
    - left_input: 0
      right_input: 1
      join_keys:
        - left: organizacion
          right: id
      join_conditions: ""
  columns:
    - edits:
        - column: id
          alias: id_spin_off_origen
      ordered: []
    - edits:
        - column: id
          checked: false
        - column: nombre
          alias: nombre_spin_off
        - column: fecha_creacion_silver
          checked: false
        - column: fecha_actualizacion_silver
          checked: false
      ordered: []
input:
  - node: join_4
    input_port: left
    output_port: joined_data
  - node: source_10
    input_port: right
    output_port: data

---
id: join_9
template: join
templateVersion: 3.0.0
name: Unir activity con user
position:
  x: 900
  y: 155
description:
  text: Join two tables on user ID and ID, excluding certain columns from the right table, and output matched and unmatched records separately.
  hash: 84e152d9
previewCodeHash: 0160dba5ca7296d6
codegenHash: ea5821d113ebbb3b
previewMode: full
config:
  join_type: split_join
  match_case: false
  multi_table: false
  conditions:
    - left_input: 0
      right_input: 1
      join_keys:
        - left: user_id
          right: id
      join_conditions: ""
  columns:
    - edits:
        - column: user_id
          checked: false
      ordered: []
    - edits:
        - column: id
          checked: false
        - column: user_code
          checked: false
        - column: username
          checked: false
        - column: created_at
          checked: false
        - column: updated_at
          checked: false
        - column: fecha_ingesta_silver
          checked: false
        - column: fecha_actualizacion_silver
          checked: false
      ordered: []
input:
  - node: join_7
    input_port: left
    output_port: joined_data
  - node: source_8
    input_port: right
    output_port: data

---
id: prepare_14
template: prepare
templateVersion: 1.0.0
name: Preparar columnas para el merge PA
position:
  x: 1500
  y: 542.5
description:
  text: Create new columns by splitting and converting parts of 'rut', convert 'anio_constitucion' to integer, parse JSON array from a text column, and set a constant text value in 'fuente_origen'.
  hash: 7277486a
previewCodeHash: c45af0a3b420d988
codegenHash: 0517a7ccfa379cb8
previewMode: full
config:
  actions:
    - type: formula
      target: rut_academico
      expression: CAST(SUBSTRING_INDEX(rut, '-', 1) AS BIGINT)
    - type: formula
      target: dv_academico
      expression: LOWER(SUBSTRING_INDEX(rut, '-', -1)) AS dv_academico
    - type: cast
      column: anio_constitucion
      to: int
      on_error: "null"
    - type: formula
      target: tecnologia_spin_off
      expression: FROM_JSON(tecnologia_from_licencia_asociada_2, 'ARRAY<STRING>')
    - type: formula
      target: fuente_origen
      expression: '"Airtable VRIP"'
    - type: formula
      target: ingresado_por
      expression: '"Sistema Institucional"'
input:
  - node: join_11
    input_port: data
    output_port: joined_data

---
id: join_13
template: join
templateVersion: 3.0.0
name: Unir activity con datos relevantes
position:
  x: 1200
  y: 232.5
description:
  text: Join two datasets with optional conditions, returning matched and unmatched rows separately.
  hash: 079a0e09
previewCodeHash: ba98da822edca19d
codegenHash: ea5821d113ebbb3b
previewMode: full
config:
  join_type: split_join
  match_case: false
  multi_table: false
  conditions:
    - left_input: 0
      right_input: 1
      join_keys:
        - left: id
          right: activity_instance_id
      join_conditions: ""
  columns:
    - edits:
        - column: id
          alias: id_spin_off_origen
        - column: created_at
          alias: fecha_creacion_origen
        - column: updated_at
          alias: fecha_actualizacion_origen
      ordered: []
    - edits:
        - column: activity_instance_id
          checked: false
        - column: ano_de_constitucion
          alias: anio_constitucion
      ordered: []
input:
  - node: join_9
    input_port: left
    output_port: joined_data
  - node: sql_12
    input_port: right
    output_port: result

---
id: select_16
template: transform
templateVersion: 3.0.0
name: Seleccionar columnas para Merge PA
position:
  x: 1800
  y: 542.5
description:
  text: Remove selected columns from the data.
  hash: e3116bb7
previewCodeHash: ba1ca57a2e46df46
codegenHash: 1a3c17c6f2a1f062
config:
  mode: passthrough
  edits:
    - column: licencia_asociada_texto
      checked: false
    - column: organizacion
      checked: false
    - column: personas_para_dtd_final
      checked: false
    - column: tecnologia_from_licencia_asociada_2
      checked: false
    - column: persona_licencia
      checked: false
    - column: rut
      checked: false
  ordered: []
input:
  - node: prepare_14
    input_port: data
    output_port: prepared_data

---
id: prepare_15
template: prepare
templateVersion: 1.0.0
name: Preparar columnas para el merge VRIP
position:
  x: 1500
  y: 232.5
description:
  text: Create new columns from 'rut' and others with transformations, set fixed values, convert data types, and clean the data for academic portfolio.
  hash: b4cda176
previewCodeHash: 843b8a85e635fe93
codegenHash: 0517a7ccfa379cb8
config:
  actions:
    - type: formula
      target: rut_academico
      expression: CAST(REPLACE(SPLIT(rut, '-')[0], '.', '') AS BIGINT)
    - type: formula
      target: dv_academico
      expression: CAST(REPLACE(SPLIT(rut, '-')[1], '.', '') AS STRING)
    - type: formula
      target: anio_constitucion
      expression: YEAR(anio_constitucion)
    - type: formula
      target: tecnologia_spin_off
      expression: |-
        CASE
          WHEN tecnologia IS NULL OR TRIM(tecnologia) = '' THEN NULL
          WHEN TRIM(tecnologia) LIKE '[%' THEN FROM_JSON(TRIM(tecnologia), 'ARRAY<STRING>')
          WHEN tecnologia LIKE '%;%' THEN FILTER(TRANSFORM(SPLIT(tecnologia, ';'), x -> TRIM(x)), x -> x <> '')
          WHEN SIZE(FILTER(TRANSFORM(SPLIT(tecnologia, ','), x -> TRIM(x)), x -> SIZE(SPLIT(x, '\\s+')) > 5 OR x RLIKE '\\.')) > 0
            THEN ARRAY(TRIM(tecnologia))
          ELSE FILTER(TRANSFORM(SPLIT(tecnologia, ','), x -> TRIM(x)), x -> x <> '')
        END
    - type: formula
      target: fuente_origen
      expression: '"Portafolio Académico"'
    - type: formula
      target: ingresado_por
      expression: "CASE ownership_status\r

        \    WHEN 0 THEN 'Sistema institucional'\r

        \    WHEN 1 THEN 'Académico'\r

        \    WHEN 3 THEN 'Gestor de datos'\r

        \    ELSE CAST(ownership_status AS STRING)\r

        \  END"
    - type: cast
      column: id_spin_off_origen
      to: string
      on_error: "null"
input:
  - node: join_13
    input_port: data
    output_port: joined_data

---
id: select_17
template: transform
templateVersion: 3.0.0
name: Seleccionar columnas para Merge VRIP
position:
  x: 1800
  y: 232.5
description:
  text: Remove ownership_status, rut, and tecnologia columns.
  hash: bfcb71b0
previewCodeHash: fde502a5ddd358bc
codegenHash: 1a3c17c6f2a1f062
config:
  mode: passthrough
  edits:
    - column: ownership_status
      checked: false
    - column: rut
      checked: false
    - column: tecnologia
      checked: false
  ordered: []
input:
  - node: prepare_15
    input_port: data
    output_port: prepared_data

---
id: combine_18
template: combine
templateVersion: 2.0.0
name: Merge VRIP y PA
position:
  x: 2100
  y: 387.5
description:
  text: Combine two datasets by matching column names, keeping all unique rows, and allowing missing columns.
  hash: 393b322c
previewCodeHash: 0ccfe82f120bd5e0
codegenHash: fcd9d3979c7d02f2
config:
  operator: UNION
  quantifier: DISTINCT
  union_by_name: true
  allow_missing_columns: true
input:
  - node: select_17
    input_port: data
    output_port: transformed_data
  - node: select_16
    input_port: data
    output_port: transformed_data

---
id: prepare_19
template: prepare
templateVersion: 1.0.0
name: Preparar columnas de metadata
position:
  x: 2400
  y: 387.5
description:
  text: Create empty timestamp columns for creation and update dates, then add a column with a unique hash based on name, year, and technology.
  hash: 35c02750
previewCodeHash: 9242f78c2d1c6739
codegenHash: 7226c492082e368b
updatedAt: 1792413893646
config:
  actions:
    - type: formula
      target: fecha_creacion
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      target: fecha_actualizacion
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      target: huella_registro
      expression: "SHA2(CONCAT_WS('|',\r

        \  nombre_spin_off,\r

        \  anio_constitucion,\r

        \  tecnologia_spin_off), 256)"
    - type: formula
      target: licencia_uc
      expression: "CASE\r

        WHEN fuente_origen = \"Airtable VRIP\" THEN TRUE\r

        ELSE FALSE\r

        END"
input:
  - node: combine_18
    input_port: data
    output_port: combined_data

---
id: select_20
template: transform
templateVersion: 3.0.0
name: Ordenamiento final de columnas
position:
  x: 2700
  y: 387.5
description:
  text: Keep all columns in the specified order.
  hash: d6eb8068
previewCodeHash: 1fdc99e2f13d8fdc
codegenHash: 1a3c17c6f2a1f062
updatedAt: 1792413953179
previewMode: full
config:
  mode: passthrough
  edits: []
  ordered:
    - id_spin_off_origen
    - huella_registro
    - rut_academico
    - dv_academico
    - nombre_spin_off
    - anio_constitucion
    - tecnologia_spin_off
    - licencia_uc
    - fuente_origen
    - ingresado_por
    - fecha_creacion
    - fecha_actualizacion
    - fecha_creacion_origen
    - fecha_actualizacion_origen
input:
  - node: prepare_19
    input_port: data
    output_port: prepared_data

---
id: output_21
template: output
templateVersion: 4.0.0
name: gold_dev.academico.spin_offs
position:
  x: 3000
  y: 387.5
description:
  text: Write input data to a specified table in the catalog and schema with the chosen write mode, then read and display the resulting table.
  hash: 890df5a4
previewCodeHash: ee55aff0c82741d7
codegenHash: 3ffb65aedbea9b19
previewMode: full
config:
  output_type: table
  catalog: gold_dev
  schema: academico
  table_name: spin_offs
  write_mode: overwrite
input:
  - node: select_20
    input_port: data
    output_port: transformed_data
