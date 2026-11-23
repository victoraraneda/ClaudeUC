# Sabáticos - VDP  (Productos_Refinados)

id: source_0
template: source
templateVersion: 2.0.0
name: activity_instances
position:
  x: 0
  y: 155
description:
  text: Retrieve all records from the table 'silver_dev.portafolio.activity_instances'.
  hash: 078359ac
previewCodeHash: b6e550c325b6b8da
codegenHash: f9bd80fc93b51b62
previewMode: full
config:
  table_source:
    tableName: silver_dev.portafolio.activity_instances
input: []

---
id: source_1
template: source
templateVersion: 2.0.0
name: user_activity_rels
position:
  x: 900
  y: 155
description:
  text: Load all data from user activity relationships table.
  hash: fc595f8b
previewCodeHash: c3fff869fb1d51f1
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.portafolio.user_activity_rels
input: []

---
id: source_2
template: source
templateVersion: 2.0.0
name: users
position:
  x: 1200
  y: 232.5
description:
  text: Load all data from the 'silver_dev.portafolio.users' table.
  hash: a277781d
previewCodeHash: d36f2b460f31449f
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.portafolio.users
input: []

---
id: source_4
template: source
templateVersion: 2.0.0
name: choices
position:
  x: 2400
  y: 387.5
description:
  text: Load all data from the specified table without filtering or transformations.
  hash: 591385f5
previewCodeHash: ff61639c4144c49d
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.portafolio.choices
input: []

---
id: source_4_1
template: source
templateVersion: 2.0.0
name: choices 2
position:
  x: 3600
  y: 542.5
description:
  text: Read all data from the specified table.
  hash: b30b0701
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.portafolio.choices
input: []

---
id: sql_11
template: sql
templateVersion: 1.0.0
name: Seleccionar campos relevantes
position:
  x: 2100
  y: 310
description:
  text: Group by activity and get specific details for each using conditional columns.
  hash: 584fe17f
previewCodeHash: ad50dca05defa431
codegenHash: 93d0fe419523af76
previewMode: "1000"
config:
  query: "SELECT \r

    \    activity_instance_id,\r

    \    MAX(CASE WHEN activity_field_id IN (143) THEN value END) AS actividad_realizada,\r

    \    MAX(CASE WHEN activity_field_id IN (144) THEN value END) AS id_institucion_sabatico,\r

    \    MAX(CASE WHEN activity_field_id IN (146) THEN value END) AS fuente_financiamiento,\r

    \    MAX(CASE WHEN activity_field_id IN (147) THEN value END) AS id_institucion_financiamiento,\r

    \    MAX(CASE WHEN activity_field_id IN (149) THEN value END) AS fecha_inicio_sabatico,\r

    \    MAX(CASE WHEN activity_field_id IN (150) THEN value END) AS fecha_termino_sabatico\r

    \  FROM silver_dev.portafolio.activity_instance_field_values\r

    \  WHERE activity_field_id IN (143, 144, 146, 147, 149, 150)\r

    \  GROUP BY activity_instance_id"
input: []

---
id: sql_14
template: sql
templateVersion: 1.0.0
name: instituciones_data
position:
  x: 2700
  y: 465
description:
  text: Group by activity instance and collect related institution details into a list.
  hash: 9ec5ff48
previewCodeHash: 787b2b49f9fbd967
codegenHash: 93d0fe419523af76
previewMode: "1000"
config:
  query: "SELECT\r

    \  aifv.activity_instance_id,\r

    \  COLLECT_LIST(STRUCT(\r

    \    aifv.value AS id,\r

    \    c.value    AS nombre,\r

    \    c2.value   AS pais\r

    \  )) AS instituciones_data\r

    FROM silver_dev.portafolio.activity_instance_field_values aifv\r

    LEFT JOIN silver_dev.portafolio.choices c  ON aifv.value = c.id\r

    LEFT JOIN silver_dev.portafolio.choices c2 ON c.sub_choice_id = c2.id\r

    WHERE aifv.activity_field_id = 144\r

    \  AND aifv.value IS NOT NULL\r

    \  AND c.value IS NOT NULL\r

    GROUP BY aifv.activity_instance_id"
input: []

---
id: sql_14_copy
template: sql
templateVersion: 1.0.0
name: instituciones_financiamiento
position:
  x: 3900
  y: 620
description:
  text: Group financing data by activity instance and collect related details.
  hash: 604a30f0
previewCodeHash: d5f45fdd37db4dfb
codegenHash: 93d0fe419523af76
previewMode: "1000"
config:
  query: "SELECT\r

    \  aifv.activity_instance_id,\r

    \  COLLECT_LIST(STRUCT(\r

    \    aifv.value AS id,\r

    \    c.value    AS nombre,\r

    \    c2.value   AS pais\r

    \  )) AS financiamiento_data\r

    FROM silver_dev.portafolio.activity_instance_field_values aifv\r

    LEFT JOIN silver_dev.portafolio.choices c  ON aifv.value = c.id\r

    LEFT JOIN silver_dev.portafolio.choices c2 ON c.sub_choice_id = c2.id\r

    WHERE aifv.activity_field_id = 147\r

    \  AND aifv.value IS NOT NULL\r

    \  AND c.value IS NOT NULL\r

    GROUP BY aifv.activity_instance_id"
input: []

---
id: filter_5
template: filter
templateVersion: 2.0.0
name: Filtro para sabáticos
position:
  x: 300
  y: 155
description:
  text: Keep rows matching the condition and separate those that don't.
  hash: e54935be
codegenHash: d8c91e247e7ed9ff
previewMode: full
config:
  condition: activity_template_id = 19 AND is_local = 'false'
input:
  - node: source_0
    input_port: data
    output_port: data

---
id: prepare_9
template: prepare
templateVersion: 1.0.0
name: Cambiar nombre a Id
position:
  x: 600
  y: 155
description:
  text: Create a new column 'activity_instance_id' by copying values from 'id'.
  hash: abadc144
codegenHash: 0517a7ccfa379cb8
previewMode: "1000"
config:
  actions:
    - type: formula
      target: activity_instance_id
      expression: id
input:
  - node: filter_5
    input_port: data
    output_port: filtered_data

---
id: select_6
template: transform
templateVersion: 3.0.0
name: Seleccionar columnas
position:
  x: 900
  y: 0
description:
  text: Keep all columns except those unchecked.
  hash: 6f412550
codegenHash: 1a3c17c6f2a1f062
previewMode: "1000"
config:
  mode: passthrough
  edits:
    - column: id
      checked: false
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
  ordered: []
input:
  - node: prepare_9
    input_port: data
    output_port: prepared_data

---
id: join_7
template: join
templateVersion: 2.0.0
name: Join Activity con user_id
position:
  x: 1200
  y: 77.5
description:
  text: Keep all rows from the left table and add matching data from the right table based on activity_instance_id, excluding certain columns from the right table.
  hash: 6e44eb96
codegenHash: 30697015d7b4eab3
previewMode: full
config:
  join_type: left
  join_keys:
    - left: activity_instance_id
      right: activity_instance_id
  join_conditions: ""
  match_case: false
  left_columns:
    edits: []
    ordered: []
  right_columns:
    edits:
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
      - column: last_updated
        checked: false
    ordered: []
input:
  - node: source_1
    input_port: right
    output_port: data
  - node: select_6
    input_port: left
    output_port: transformed_data

---
id: join_8
template: join
templateVersion: 2.0.0
name: Unir activity con rut
position:
  x: 1500
  y: 155
description:
  text: Join two tables on user ID without keeping ID columns, and separate matching and non-matching rows.
  hash: "53e70736"
previewCodeHash: f56c5d018c133336
codegenHash: 30697015d7b4eab3
previewMode: full
config:
  join_type: split_join
  join_keys:
    - left: user_id
      right: id
  join_conditions: ""
  match_case: false
  left_columns:
    edits:
      - column: user_id
        checked: false
    ordered: []
  right_columns:
    edits:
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
      - column: last_updated
        checked: false
    ordered: []
input:
  - node: join_7
    input_port: left
    output_port: joined_data
  - node: source_2
    input_port: right
    output_port: data

---
id: prepare_10
template: prepare
templateVersion: 1.0.0
name: Preparar RUT
position:
  x: 1800
  y: 155
description:
  text: Create new columns by transforming and casting existing data, including cleaning IDs and mapping ownership status.
  hash: 186b89a8
previewCodeHash: 93ac92c4035e435f
codegenHash: 0517a7ccfa379cb8
previewMode: "1000"
config:
  actions:
    - type: formula
      target: rut_academico
      expression: CAST(REPLACE(SPLIT(rut, '-')[0], '.', '') AS BIGINT)
    - type: formula
      target: dv_academico
      expression: CAST(REPLACE(SPLIT(rut, '-')[1],'-','') AS STRING)
    - type: formula
      target: ingresado_por
      expression: "CASE ownership_status\r

        \    WHEN 0 THEN 'Sistema institucional'\r

        \    WHEN 1 THEN 'Académico'\r

        \    WHEN 3 THEN 'Gestor de datos'\r

        \    ELSE CAST(ownership_status AS STRING)\r

        \  END"
    - type: formula
      target: fecha_creacion_origen
      expression: CAST(created_at AS TIMESTAMP)
    - type: formula
      target: fecha_actualizacion_origen
      expression: CAST(updated_at AS TIMESTAMP)
    - type: formula
      target: fecha_actualizacion
      expression: "CAST(NULL AS TIMESTAMP) "
input:
  - node: join_8
    input_port: data
    output_port: joined_data

---
id: select_11
template: transform
templateVersion: 3.0.0
name: Seleccionar Datos - 2
position:
  x: 2100
  y: 155
description:
  text: Keep all columns except rut.
  hash: a181d742
codegenHash: 1a3c17c6f2a1f062
previewMode: "1000"
config:
  mode: passthrough
  edits:
    - column: ownership_status
      checked: false
    - column: created_at
      checked: false
    - column: updated_at
      checked: false
    - column: fecha_ingesta_silver
      checked: false
    - column: fecha_actualizacion_silver
      checked: false
    - column: right_fecha_ingesta_silver
      checked: false
    - column: right_fecha_actualizacion_silver
      checked: false
    - column: rut
      checked: false
    - column: right_fecha_ingesta_silver1
      checked: false
    - column: right_fecha_actualizacion_silver1
      checked: false
  ordered: []
input:
  - node: prepare_10
    input_port: data
    output_port: prepared_data

---
id: join_12
template: join
templateVersion: 2.0.0
name: Unir con campos relevantes
position:
  x: 2400
  y: 232.5
description:
  text: Combine data from two sources based on matching activity instance ID, keep unmatched data from both sides, and exclude certain columns from the right side.
  hash: 1a890c6f
codegenHash: 30697015d7b4eab3
previewMode: "1000"
config:
  join_type: split_join
  join_keys:
    - left: activity_instance_id
      right: activity_instance_id
  join_conditions: ""
  match_case: false
  left_columns:
    edits: []
    ordered: []
  right_columns:
    edits:
      - column: activity_instance_id
        checked: false
      - column: actividad_realizada
        checked: false
    ordered:
      - fecha_inicio_sabatico
      - fecha_termino_sabatico
      - id_institucion_sabatico
      - fuente_financiamiento
      - id_institucion_financiamiento
      - activity_instance_id
      - actividad_realizada
input:
  - node: select_11
    input_port: left
    output_port: transformed_data
  - node: sql_11
    input_port: right
    output_port: result

---
id: join_13
template: join
templateVersion: 2.0.0
name: Unir con instituciones
position:
  x: 2700
  y: 310
description:
  text: Perform left join on institution ID, exclude specified columns from the right table.
  hash: 3f735b17
codegenHash: 30697015d7b4eab3
previewMode: "1000"
config:
  join_type: left
  join_keys:
    - left: id_institucion_sabatico
      right: id
  join_conditions: ""
  match_case: false
  left_columns:
    edits: []
    ordered: []
  right_columns:
    edits:
      - column: id
        checked: false
      - column: namespace_id
        checked: false
      - column: created_at
        checked: false
      - column: updated_at
        checked: false
      - column: order_value
        checked: false
      - column: visibility
        checked: false
      - column: sub_choice_id
        checked: false
      - column: origin_id
        checked: false
      - column: secondary_option_excluded
        checked: false
      - column: last_updated
        checked: false
    ordered: []
input:
  - node: join_12
    input_port: left
    output_port: joined_data
  - node: source_4
    input_port: right
    output_port: data

---
id: join_15
template: join
templateVersion: 2.0.0
name: join_15
position:
  x: 3000
  y: 387.5
description:
  text: Left join on activity_instance_id excluding that column from the right side.
  hash: 342566f5
codegenHash: 30697015d7b4eab3
previewMode: "1000"
config:
  join_type: left
  join_keys:
    - left: activity_instance_id
      right: activity_instance_id
  join_conditions: ""
  match_case: false
  left_columns:
    edits: []
    ordered: []
  right_columns:
    edits:
      - column: activity_instance_id
        checked: false
    ordered: []
input:
  - node: join_13
    input_port: left
    output_port: joined_data
  - node: sql_14
    input_port: right
    output_port: result

---
id: prepare_16
template: prepare
templateVersion: 1.0.0
name: Preparar Instituciones
position:
  x: 3300
  y: 387.5
description:
  text: Create sorted and cleaned lists from institution data and convert start and end dates to date format, handling errors by setting invalid dates to null.
  hash: 158c762c
codegenHash: 0517a7ccfa379cb8
previewMode: "1000"
config:
  actions:
    - type: formula
      target: institucion_destino_sabatico
      expression: TRANSFORM(ARRAY_SORT(instituciones_data, (l, r) -> CASE WHEN l.nombre < r.nombre THEN -1 WHEN l.nombre > r.nombre THEN 1 ELSE 0 END), x -> x.nombre)
    - type: formula
      target: pais_destino_sabatico
      expression: TRANSFORM(ARRAY_SORT(instituciones_data, (l, r) -> CASE WHEN l.nombre < r.nombre THEN -1 WHEN l.nombre > r.nombre THEN 1 ELSE 0 END), x -> NULLIF(x.pais, 'null'))
    - type: cast
      column: fecha_inicio_sabatico
      to: date
      on_error: "null"
    - type: cast
      column: fecha_termino_sabatico
      to: date
      on_error: "null"
input:
  - node: join_15
    input_port: data
    output_port: joined_data

---
id: select_17
template: transform
templateVersion: 3.0.0
name: Seleccionar Instituciones
position:
  x: 3600
  y: 387.5
description:
  text: Remove specified columns and preserve the rest in original or specified order.
  hash: 9f14e130
codegenHash: 1a3c17c6f2a1f062
previewMode: "1000"
config:
  mode: passthrough
  edits:
    - column: id_institucion_sabatico
      checked: false
    - column: value
      checked: false
    - column: instituciones_data
      checked: false
  ordered:
    - activity_instance_id
    - rut_academico
    - dv_academico
    - fecha_inicio_sabatico
    - fecha_termino_sabatico
    - id_institucion_sabatico
    - institucion_destino_sabatico
    - pais_destino_sabatico
    - fuente_financiamiento
    - id_institucion_financiamiento
    - value
    - instituciones_data
input:
  - node: prepare_16
    input_port: data
    output_port: prepared_data

---
id: join_19
template: join
templateVersion: 2.0.0
name: Unir instituciones financiamiento
position:
  x: 3900
  y: 465
description:
  text: Combine rows from two tables by matching financial institution IDs, keeping all left table entries and selecting specific right table columns.
  hash: 9293ae4e
codegenHash: 30697015d7b4eab3
previewMode: full
config:
  join_type: left
  join_keys:
    - left: id_institucion_financiamiento
      right: id
  join_conditions: ""
  match_case: false
  left_columns:
    edits: []
    ordered: []
  right_columns:
    edits:
      - column: id
        checked: false
      - column: namespace_id
        checked: false
      - column: created_at
        checked: false
      - column: updated_at
        checked: false
      - column: order_value
        checked: false
      - column: visibility
        checked: false
      - column: sub_choice_id
        checked: false
      - column: origin_id
        checked: false
      - column: secondary_option_excluded
        checked: false
      - column: last_updated
        checked: false
    ordered: []
input:
  - node: select_17
    input_port: left
    output_port: transformed_data
  - node: source_4_1
    input_port: right
    output_port: data

---
id: join_21
template: join
templateVersion: 2.0.0
name: unir financiamiento
position:
  x: 4200
  y: 542.5
description:
  text: Join tables on activity_instance_id using a left join, excluding that column from the right table in results.
  hash: d50b3bb8
codegenHash: 30697015d7b4eab3
previewMode: "1000"
config:
  join_type: left
  join_keys:
    - left: activity_instance_id
      right: activity_instance_id
  join_conditions: ""
  match_case: false
  left_columns:
    edits: []
    ordered: []
  right_columns:
    edits:
      - column: activity_instance_id
        checked: false
    ordered: []
input:
  - node: join_19
    input_port: left
    output_port: joined_data
  - node: sql_14_copy
    input_port: right
    output_port: result

---
id: prepare_22
template: prepare
templateVersion: 1.0.0
name: prepare_22
position:
  x: 4564.687200403829
  y: 539.0033945727661
description:
  text: Create new columns with sorted and transformed data, set some columns to fixed or null values, convert a column to a number, and generate a unique hash identifier from selected columns.
  hash: eaba0c4c
codegenHash: 0517a7ccfa379cb8
previewMode: "1000"
config:
  actions:
    - type: formula
      target: fuente_financiamiento_sabatico
      expression: ARRAY_SORT(SPLIT(fuente_financiamiento, ','))
    - type: formula
      target: institucion_financiadora_sabatico
      expression: TRANSFORM(ARRAY_SORT(financiamiento_data, (l, r) -> CASE WHEN l.nombre < r.nombre THEN -1 WHEN l.nombre > r.nombre THEN 1 ELSE 0 END), x -> x.nombre)
    - type: formula
      target: pais_institucion_financiadora
      expression: TRANSFORM(ARRAY_SORT(financiamiento_data, (l, r) -> CASE WHEN l.nombre < r.nombre THEN -1 WHEN l.nombre > r.nombre THEN 1 ELSE 0 END), x -> NULLIF(x.pais, 'null'))
    - type: formula
      target: fecha_creacion
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      target: fuente_origen
      expression: '"Portafolio Académico"'
    - type: formula
      target: fecha_actualizacion
      expression: CAST(NULL AS TIMESTAMP)
    - type: cast
      column: activity_instance_id
      to: bigint
      on_error: "null"
    - type: formula
      target: huella_registro
      expression: "SHA2(CONCAT_WS('|',\r

        \  fecha_inicio_sabatico,\r

        \  fecha_termino_sabatico,\r

        \  institucion_destino_sabatico,\r

        \  pais_destino_sabatico,\r

        \  fuente_financiamiento,\r

        \  ARRAY_JOIN(institucion_financiadora_sabatico, ','),\r

        \  ARRAY_JOIN(pais_institucion_financiadora, ',')), 256)"
input:
  - node: join_21
    input_port: data
    output_port: joined_data

---
id: select_23
template: transform
templateVersion: 3.0.0
name: select_23
position:
  x: 4808.741513568084
  y: 542.5
description:
  text: Exclude specified columns from the data and keep all others in a specific order.
  hash: 00e91dca
previewCodeHash: ce44a4d7cbaff7e0
codegenHash: 530d966450375246
previewMode: "1000"
config:
  mode: passthrough
  edits:
    - column: fuente_financiamiento
      checked: false
    - column: id_institucion_financiamiento
      checked: false
    - column: value
      checked: false
    - column: financiamiento_data
      checked: false
    - column: fecha_ingesta_silver
      checked: false
    - column: fecha_actualizacion_silver
      checked: false
    - column: right_fecha_ingesta_silver
      checked: false
    - column: right_fecha_actualizacion_silver
      checked: false
  ordered:
    - activity_instance_id
    - huella_registro
    - rut_academico
    - dv_academico
    - fecha_inicio_sabatico
    - fecha_termino_sabatico
    - institucion_destino_sabatico
    - pais_destino_sabatico
    - fuente_financiamiento_sabatico
    - institucion_financiadora_sabatico
    - pais_institucion_financiadora
    - fuente_financiamiento
    - id_institucion_financiamiento
    - ingresado_por
    - fecha_creacion
    - fecha_actualizacion
    - fecha_creacion_origen
    - fecha_actualizacion_origen
    - value
    - financiamiento_data
    - fuente_origen
    - fecha_ingesta_silver
    - fecha_actualizacion_silver
    - right_fecha_ingesta_silver
    - right_fecha_actualizacion_silver
input:
  - node: prepare_22
    input_port: data
    output_port: prepared_data

---
id: output_24
template: output
templateVersion: 3.0.0
name: gold_dev.security_prueba.sabaticos_vdp
position:
  x: 5051.5451127057295
  y: 542.6139362068172
description:
  text: Write data to a table named 'table_25', replacing existing data.
  hash: a9dc295a
codegenHash: 3c92dff8c411bd7d
previewMode: "1000"
config:
  output_type: table
  catalog: gold_dev
  schema: security_prueba
  table_name: sabaticos_vdp
  write_mode: overwrite
input:
  - node: select_23
    input_port: data
    output_port: transformed_data
