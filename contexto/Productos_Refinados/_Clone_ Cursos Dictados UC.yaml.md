# (Clone) Cursos Dictados UC  (Productos_Refinados)

id: source_3
template: source
templateVersion: 3.0.0
name: general
position:
  x: -357.3760235823317
  y: 136.44449097819026
description:
  text: Read data from a specified table.
  hash: c23a2af3
previewCodeHash: f5ec51c9d8219997
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792676116050
config:
  table_source:
    tableName: gold_dev.estudiantes.general
checkpoint:
  mode: auto
input: []

---
id: source_4
template: source
templateVersion: 3.0.0
name: cursos
position:
  x: -359.8844996871427
  y: 359.6988643063682
description:
  text: Load data from the specified table gold_dev.academico.cursos.
  hash: 31f38bfb
previewCodeHash: e950a80344689d30
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792676155075
config:
  table_source:
    tableName: gold_dev.academico.cursos
checkpoint:
  mode: auto
input: []

---
id: sql_2
template: sql
templateVersion: 1.0.0
name: Select desde Spriden
position:
  x: 10.033904419243953
  y: 262.8644725068725
description:
  text: Select specific columns and assign row numbers partitioned by ID, ordered by last update, filtering out rows with non-null change indicator.
  hash: 75243e1c
previewCodeHash: 03aa31cf48fbdfc0
codegenHash: 93d0fe419523af76
config:
  query: "SELECT spriden_pidm, spriden_id, spriden_change_ind,\r

    \    ROW_NUMBER() OVER (PARTITION BY spriden_pidm ORDER BY last_updated DESC) AS rn\r

    \  FROM silver_dev.saturn.spriden\r

    \  WHERE spriden_change_ind IS NULL"
input:
  - node: source_4
    input_port: data
    output_port: data
  - node: source_3
    input_port: data
    output_port: data

---
id: unique_44
template: unique
templateVersion: 1.0.0
name: deduplicar id_imparticion_curso
position:
  x: 952.9841574431193
  y: 111.71711583132691
description:
  text: Keep only unique rows based on the specified column 'id_imparticion_curso', choosing the earliest row by 'fecha_actualizacion_origen' when duplicates exist.
  hash: b2c04dac
codegenHash: f37e4cbd06314ad6
previewMode: full
config:
  unique_by_all_columns: false
  columns:
    - id_imparticion_curso
  sort_expressions:
    - columnExpr:
        expr: fecha_actualizacion_origen
        type: column
      sortBy: ASC
input: []

---
id: output_44
template: output
templateVersion: 4.0.0
name: gold_dev.academico.cursos_uc
position:
  x: 463.5312046861335
  y: 129.67555166788316
description:
  text: Create or replace a table with the provided data, overwriting existing data in the specified catalog and schema.
  hash: 67b151c8
codegenHash: 3ffb65aedbea9b19
config:
  output_type: table
  catalog: gold_dev
  schema: academico
  table_name: cursos_uc
  write_mode: overwrite
input:
  - node: unique_44
    input_port: data
    output_port: unique_data
