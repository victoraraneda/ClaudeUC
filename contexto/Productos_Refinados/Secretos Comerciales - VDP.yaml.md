# Secretos Comerciales - VDP  (Productos_Refinados)

id: source_0
template: source
templateVersion: 3.0.0
name: secretos_comerciales
position:
  x: 0
  y: 0
description:
  text: Read data from a specified table in the silver_dev.dtd__patentes.secretos_comerciales database.
  hash: 6f5bb7d9
previewCodeHash: 54067b3b94ed39f4
codegenHash: f836ccce6b5bf6bc
config:
  table_source:
    tableName: silver_dev.dtd__patentes.secretos_comerciales
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: personas
position:
  x: 600
  y: 155
description:
  text: Read data from the silver_dev.dtd__patentes.personas table.
  hash: d02263b6
previewCodeHash: dc7a78231b40ff2c
codegenHash: f836ccce6b5bf6bc
config:
  table_source:
    tableName: silver_dev.dtd__patentes.personas
checkpoint:
  mode: auto
input: []

---
id: select_1
template: transform
templateVersion: 3.0.0
name: seleccionar columnas utiles
position:
  x: 300
  y: 0
description:
  text: Rename some columns and exclude specific date columns.
  hash: 000d55ed
previewCodeHash: 0f80d6e379374274
codegenHash: 1a3c17c6f2a1f062
config:
  mode: passthrough
  edits:
    - column: referencia_interna
      alias: referencia_interna_secreto
    - column: fecha
      alias: fecha_firma_secreto
    - column: sexo_investigador_principal
      alias: sexo_investigador_principal_secreto
    - column: fecha_creacion_silver
      checked: false
    - column: fecha_actualizacion_silver
      checked: false
  ordered: []
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data

---
id: prepare_3
template: prepare
templateVersion: 2.0.0
name: explode investigadores
position:
  x: 600
  y: 0
description:
  text: Split and explode cleaned academic researchers into individual rows.
  hash: bb2be15b
previewCodeHash: bf1637c448477790
codegenHash: 321b3c4363b82ef1
config:
  actions:
    - type: formula
      target: investigador
      expression: explode(TRANSFORM(SPLIT(REGEXP_REPLACE(investigadores_academicos_agrupados, '[\\[\\]"]', ''), ','), x -> TRIM(x)))
checkpoint:
  mode: auto
input:
  - node: select_1
    input_port: data
    output_port: transformed_data

---
id: join_4
template: join
templateVersion: 3.0.0
name: unir con personas
position:
  x: 900
  y: 77.5
description:
  text: Join two or more tables with options to match on specific columns and return matched rows and unmatched rows from each table separately.
  hash: "10045208"
previewCodeHash: f58b7c03fa5d79c5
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
        - left: investigador
          right: id
      join_conditions: ""
  columns:
    - edits:
        - column: investigadores_academicos_agrupados
          checked: false
        - column: investigador
          checked: false
      ordered: []
    - edits:
        - column: id
          alias: id_persona_origen
        - column: fecha_creacion_silver
          checked: false
        - column: fecha_actualizacion_silver
          checked: false
      ordered: []
checkpoint:
  mode: auto
input:
  - node: prepare_3
    input_port: left
    output_port: prepared_data
  - node: source_2
    input_port: right
    output_port: data

---
id: prepare_5
template: prepare
templateVersion: 2.0.0
name: transformar columnas
position:
  x: 1200
  y: 77.5
description:
  text: Create multiple new columns using formulas including splitting and casting an ID, setting constant values, timestamps to null, and a hash of concatenated secret fields.
  hash: 5b426f09
previewCodeHash: ca53c2e20c74d3fb
codegenHash: 321b3c4363b82ef1
config:
  actions:
    - type: formula
      target: rut_academico
      expression: CAST(SPLIT(rut, '-')[0] AS BIGINT)
    - type: formula
      target: dv_academico
      expression: CAST(SPLIT(rut, '-')[1] AS STRING)
    - type: formula
      target: fuente_origen
      expression: '"Airtable VRIP"'
    - type: formula
      target: fecha_creacion
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      target: fecha_actualizacion
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      target: fecha_creacion_origen
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      target: fecha_actualizacion_origen
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      target: huella_registro
      expression: "SHA2(CONCAT_WS('|',\r

        \  referencia_interna_secreto,\r

        \  fecha_firma_secreto,\r

        \  sexo_investigador_principal_secreto), 256)"
checkpoint:
  mode: auto
input:
  - node: join_4
    input_port: data
    output_port: joined_data

---
id: select_7
template: transform
templateVersion: 3.0.0
name: ordenar filas
position:
  x: 1500
  y: 77.5
description:
  text: Remove specific columns and rename one column while keeping the rest in order.
  hash: 5d26c7d5
previewCodeHash: 892a6f468ab5038e
codegenHash: 1a3c17c6f2a1f062
updatedAt: 1792417267700
config:
  mode: passthrough
  edits:
    - column: id_persona_origen
      checked: false
    - column: sexo_investigador_principal_secreto
      alias: genero_investigador_principal
    - column: rut
      checked: false
  ordered:
    - referencia_interna_secreto
    - huella_registro
    - rut_academico
    - dv_academico
    - id_persona_origen
    - fecha_firma_secreto
    - sexo_investigador_principal_secreto
    - fuente_origen
    - fecha_creacion
    - fecha_actualizacion
    - fecha_creacion_origen
    - fecha_actualizacion_origen
    - rut
checkpoint:
  mode: auto
input:
  - node: prepare_5
    input_port: data
    output_port: prepared_data

---
id: output_6
template: output
templateVersion: 4.0.0
name: gold_dev.academico.secretos_comerciales
position:
  x: 1800
  y: 77.5
description:
  text: Write the provided data to a table named 'secretos_comerciales' in the 'gold_dev.academico' catalog and schema, replacing existing data.
  hash: 66ea2a99
previewCodeHash: 1a3dd842c3f8ee0e
codegenHash: 3ffb65aedbea9b19
config:
  output_type: table
  catalog: gold_dev
  schema: academico
  table_name: secretos_comerciales
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: select_7
    input_port: data
    output_port: transformed_data
