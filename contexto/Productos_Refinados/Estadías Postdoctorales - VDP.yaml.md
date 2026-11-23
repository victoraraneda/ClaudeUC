# Estadías Postdoctorales - VDP  (Productos_Refinados)

id: source_0
template: source
templateVersion: 2.0.0
name: activity_instances
position:
  x: 0
  y: 0
description:
  text: Select all rows and columns from the activity instances table in the portafolio database.
  hash: 91c17fdc
previewCodeHash: 4e89584826db00fd
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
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
  text: Load all data from the user activity relationships table.
  hash: 12bea636
previewCodeHash: fd854268108c880d
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.portafolio.user_activity_rels
input: []

---
id: source_11
template: source
templateVersion: 2.0.0
name: choices
position:
  x: 2100
  y: 387.5
description:
  text: Load all data from the table silver_dev.portafolio.choices.
  hash: 19d8b927
previewCodeHash: cf4020d19bb88ac9
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.portafolio.choices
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
  text: Load all data from the users table.
  hash: a53159a7
previewCodeHash: d9318818fff1212c
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.portafolio.users
input: []

---
id: sql_13
template: sql
templateVersion: 1.0.0
name: datos de institución
position:
  x: 2400
  y: 465
description:
  text: Group by activity instance and gather related institution details into a list.
  hash: 40dd32ea
previewCodeHash: ff456c898ba673e4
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

    WHERE aifv.activity_field_id = 184\r

    \  AND aifv.value IS NOT NULL\r

    \  AND c.value IS NOT NULL\r

    GROUP BY aifv.activity_instance_id"
input: []

---
id: sql_9
template: sql
templateVersion: 1.0.0
name: Generar tabla de datos relevantes
position:
  x: 1800
  y: 310
description:
  text: Group by activity and extract institution id and start/end dates.
  hash: dce1931c
previewCodeHash: 5368b94b6cdd9d01
codegenHash: 93d0fe419523af76
previewMode: "1000"
config:
  query: "SELECT \r

    \    activity_instance_id,\r

    \    MAX(CASE WHEN activity_field_id IN (184) THEN value END) AS id_institucion_estadia,\r

    \    MAX(CASE WHEN activity_field_id IN (186) THEN value END) AS fecha_inicio,\r

    \    MAX(CASE WHEN activity_field_id IN (187) THEN value END) AS fecha_termino\r

    \  FROM silver_dev.portafolio.activity_instance_field_values\r

    \  WHERE activity_field_id IN (184, 186, 187)\r

    \  GROUP BY activity_instance_id"
input: []

---
id: filter_5
template: filter
templateVersion: 2.0.0
name: Filtro para estadías doctorales
position:
  x: 300
  y: 0
description:
  text: Keep rows where activity_template_id is 23 and is_local is false; separate the rest.
  hash: 90fa6692
previewCodeHash: 887bb65ae07fcb94
codegenHash: d8c91e247e7ed9ff
previewMode: full
config:
  condition: activity_template_id = 23 AND is_local = 'false'
input:
  - node: source_0
    input_port: data
    output_port: data

---
id: prepare_3
template: prepare
templateVersion: 1.0.0
name: ingresado_por
position:
  x: 600
  y: 0
description:
  text: Create new columns based on conditions and fixed values.
  hash: d63c6107
previewCodeHash: 97cd69ff97e4d4b6
codegenHash: 0517a7ccfa379cb8
previewMode: "1000"
config:
  actions:
    - type: formula
      target: ingresado_por
      expression: "CASE ownership_status\r

        \    WHEN 0 THEN 'Sistema institucional'\r

        \    WHEN 1 THEN 'Académico'\r

        \    WHEN 3 THEN 'Gestor de datos'\r

        \    ELSE CAST(ownership_status AS STRING)\r

        \  END"
    - type: formula
      target: fuente_origen
      expression: '"Portafolio Académico"'
input:
  - node: filter_5
    input_port: data
    output_port: filtered_data

---
id: select_2
template: transform
templateVersion: 3.0.0
name: cambiar nombre a columnas
position:
  x: 900
  y: 0
description:
  text: Keep only selected columns, rename some columns, and remove unchecked ones.
  hash: ce756b58
previewCodeHash: 0a297a3988401118
codegenHash: 1a3c17c6f2a1f062
previewMode: "1000"
config:
  mode: passthrough
  edits:
    - column: id
      alias: activity_instance_id
    - column: activity_template_id
      checked: false
    - column: name
      checked: false
    - column: legacy_id
      checked: false
    - column: discarded_at
      checked: false
    - column: ownership_status
      checked: false
    - column: activity_upload_id
      checked: false
    - column: original_version_id
      checked: false
    - column: calculated_id
      checked: false
    - column: is_local
      checked: false
    - column: created_at
      alias: fecha_creacion_origen
    - column: updated_at
      alias: fecha_actualizacion_origen
    - column: fecha_ingesta_silver
      alias: fecha_creacion
    - column: fecha_actualizacion_silver
      alias: fecha_actualizacion
  ordered:
    - id
    - activity_template_id
    - name
    - legacy_id
    - discarded_at
    - ownership_status
    - activity_upload_id
    - original_version_id
    - calculated_id
    - is_local
    - fuente_origen
    - ingresado_por
    - created_at
    - updated_at
    - fecha_ingesta_silver
    - fecha_actualizacion_silver
input:
  - node: prepare_3
    input_port: data
    output_port: prepared_data

---
id: join_5
template: join
templateVersion: 2.0.0
name: Unir con user_activity_rels
position:
  x: 1200
  y: 77.5
description:
  text: Join two tables on activity_instance_id showing all from the left and matching from the right, excluding certain right columns.
  hash: 9b2dea3c
previewCodeHash: 78b768b9af248e7e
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
  - node: select_2
    input_port: left
    output_port: transformed_data
  - node: source_1
    input_port: right
    output_port: data

---
id: join_7
template: join
templateVersion: 2.0.0
name: Unir con users
position:
  x: 1500
  y: 155
description:
  text: Perform a left join matching user_id with id, exclude certain columns from the right side.
  hash: d54b9f1d
previewCodeHash: 4938e88c8afecf7a
codegenHash: 30697015d7b4eab3
previewMode: "1000"
config:
  join_type: left
  join_keys:
    - left: user_id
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
  - node: join_5
    input_port: left
    output_port: joined_data
  - node: source_2
    input_port: right
    output_port: data

---
id: prepare_8
template: prepare
templateVersion: 1.0.0
name: Preparar RUT
position:
  x: 1800
  y: 155
description:
  text: Create two new columns by splitting and cleaning parts of the 'rut' column.
  hash: dcbd91e2
previewCodeHash: 18d7ef28b1e848ed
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
input:
  - node: join_7
    input_port: data
    output_port: joined_data

---
id: join_10
template: join
templateVersion: 2.0.0
name: unir con datos relevantes
position:
  x: 2100
  y: 232.5
description:
  text: Combine data matching by activity_instance_id, keep selected columns, and identify unmatched entries on both sides.
  hash: 4e16f5b2
previewCodeHash: d087b8ef1bc4ab64
codegenHash: 30697015d7b4eab3
previewMode: full
config:
  join_type: split_join
  join_keys:
    - left: activity_instance_id
      right: activity_instance_id
  join_conditions: ""
  match_case: false
  left_columns:
    edits:
      - column: user_id
        checked: false
      - column: rut
        checked: false
    ordered:
      - activity_instance_id
      - rut_academico
      - dv_academico
      - fuente_origen
      - ingresado_por
      - fecha_creacion_origen
      - fecha_actualizacion_origen
      - fecha_creacion
      - fecha_actualizacion
      - user_id
      - rut
  right_columns:
    edits:
      - column: activity_instance_id
        checked: false
    ordered: []
input:
  - node: prepare_8
    input_port: left
    output_port: prepared_data
  - node: sql_9
    input_port: right
    output_port: result

---
id: join_12
template: join
templateVersion: 2.0.0
name: unir con choices
position:
  x: 2400
  y: 310
description:
  text: Combine data from two sources matching on institution ID, keep selected columns, and separate unmatched records from each source.
  hash: fa880b3c
previewCodeHash: 4d83963836748f3d
codegenHash: 30697015d7b4eab3
previewMode: full
config:
  join_type: split_join
  join_keys:
    - left: id_institucion_estadia
      right: id
  join_conditions: ""
  match_case: false
  left_columns:
    edits:
      - column: id_institucion_estadia
        checked: false
    ordered:
      - activity_instance_id
      - rut_academico
      - dv_academico
      - fecha_inicio
      - fecha_termino
      - fuente_origen
      - ingresado_por
      - fecha_creacion_origen
      - fecha_actualizacion_origen
      - fecha_creacion
      - fecha_actualizacion
      - id_institucion_estadia
  right_columns:
    edits:
      - column: id
        checked: false
      - column: value
        alias: institucion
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
      - column: fecha_ingesta_silver
        checked: false
      - column: fecha_actualizacion_silver
        checked: false
    ordered: []
input:
  - node: join_10
    input_port: left
    output_port: joined_data
  - node: source_11
    input_port: right
    output_port: data

---
id: join_14
template: join
templateVersion: 2.0.0
name: join_14
position:
  x: 2700
  y: 387.5
description:
  text: Join the two data sets by activity_instance_id, keeping all entries from the left and matching those from the right, excluding the right key column from output.
  hash: 7c29aa1f
previewCodeHash: 016a5d7f298fe4bf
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
    ordered:
      - activity_instance_id
      - rut_academico
      - dv_academico
      - institucion
      - fecha_inicio
      - fecha_termino
      - fuente_origen
      - ingresado_por
      - fecha_creacion_origen
      - fecha_actualizacion_origen
      - fecha_creacion
      - fecha_actualizacion
  right_columns:
    edits:
      - column: activity_instance_id
        checked: false
    ordered: []
input:
  - node: join_12
    input_port: left
    output_port: joined_data
  - node: sql_13
    input_port: right
    output_port: result

---
id: prepare_15
template: prepare
templateVersion: 1.0.0
name: prepare_15
position:
  x: 3000
  y: 387.5
description:
  text: Create a new column for institution country from structured data, convert start and end dates to date format, and compute stay duration in months when the end date is known and in the past.
  hash: 0f2e2ae9
previewCodeHash: ff18e05f52c3452f
codegenHash: 0517a7ccfa379cb8
previewMode: "1000"
config:
  actions:
    - type: formula
      target: pais_institucion
      expression: TRANSFORM(instituciones_data, x -> NULLIF(x.pais, 'null'))[0]
    - type: cast
      column: fecha_inicio
      to: date
      on_error: "null"
    - type: cast
      column: fecha_termino
      to: date
      on_error: "null"
    - type: formula
      target: duracion_estadia_meses
      expression: "CASE\r

        \  WHEN fecha_termino IS NULL OR fecha_termino > CURRENT_DATE()\r

        \    THEN NULL\r

        \  ELSE CEIL(MONTHS_BETWEEN(fecha_termino, fecha_inicio))\r

        END"
input:
  - node: join_14
    input_port: data
    output_port: joined_data

---
id: select_16
template: transform
templateVersion: 3.0.0
name: select_16
position:
  x: 3224.2583769833673
  y: 388.783471954296
previewCodeHash: 8a9f1e8948c6acc4
codegenHash: 1a3c17c6f2a1f062
previewMode: "1000"
config:
  mode: passthrough
  edits:
    - column: institucion
      alias: institucion_estadia
    - column: pais_institucion
      alias: pais_institucion_estadia
    - column: fecha_inicio
      alias: fecha_inicio_estadia
    - column: fecha_termino
      alias: fecha_termino_estadia
    - column: instituciones_data
      checked: false
  ordered:
    - activity_instance_id
    - rut_academico
    - dv_academico
    - institucion
    - pais_institucion
    - fecha_inicio
    - fecha_termino
    - duracion_estadia_meses
    - fuente_origen
    - ingresado_por
    - fecha_creacion_origen
    - fecha_actualizacion_origen
    - fecha_creacion
    - fecha_actualizacion
    - instituciones_data
input:
  - node: prepare_15
    input_port: data
    output_port: prepared_data

---
id: prepare_18
template: prepare
templateVersion: 1.0.0
name: prepare_18
position:
  x: 3408.956334935346
  y: 387.44827212341585
description:
  text: Create a unique fingerprint by hashing selected columns combined with '|.'
  hash: c996602e
previewCodeHash: 93528159c7304aa7
codegenHash: 7226c492082e368b
config:
  actions:
    - type: formula
      target: huella_registro
      expression: "SHA2(CONCAT_WS('|',\r

        \  institucion_estadia, pais_institucion_estadia, fecha_inicio_estadia, fecha_termino_estadia, duracion_estadia_meses), 256)"
input:
  - node: select_16
    input_port: data
    output_port: transformed_data

---
id: select_19
template: transform
templateVersion: 3.0.0
name: select_19
position:
  x: 3626.809558097451
  y: 387.44827212341585
previewCodeHash: d183054d2893b7be
codegenHash: 1a3c17c6f2a1f062
config:
  mode: passthrough
  edits: []
  ordered:
    - activity_instance_id
    - huella_registro
    - rut_academico
    - dv_academico
    - institucion_estadia
    - pais_institucion_estadia
    - fecha_inicio_estadia
    - fecha_termino_estadia
    - duracion_estadia_meses
    - fuente_origen
    - ingresado_por
    - fecha_creacion_origen
    - fecha_actualizacion_origen
    - fecha_creacion
    - fecha_actualizacion
input:
  - node: prepare_18
    input_port: data
    output_port: prepared_data

---
id: output_17
template: output
templateVersion: 3.0.0
name: gold_dev.security_prueba.estadias_postdoctorales_vdp
position:
  x: 3842.602901399714
  y: 386.4656169741707
description:
  text: Overwrite the specified table with the input data.
  hash: d431d426
codegenHash: 3c92dff8c411bd7d
previewMode: "1000"
config:
  output_type: table
  catalog: gold_dev
  schema: security_prueba
  table_name: estadias_postdoctorales_vdp
  write_mode: overwrite
input:
  - node: select_19
    input_port: data
    output_port: transformed_data
