# Patentes - VDP  (Productos_Refinados)

id: source_0
template: source
templateVersion: 2.0.0
name: patentes
position:
  x: 0
  y: 0
description:
  text: Load all data from the silver_dev.dtd__patentes.patentes table.
  hash: 405f16e2
previewCodeHash: 3878dc539a117465
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.dtd__patentes.patentes
input: []

---
id: source_3
template: source
templateVersion: 2.0.0
name: personas
position:
  x: 600
  y: 155
description:
  text: Load all data from the silver_dev.dtd__patentes.personas table.
  hash: e4620b80
previewCodeHash: 787edf572ca211ed
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.dtd__patentes.personas
input: []

---
id: select_1
template: transform
templateVersion: 3.0.0
name: seleccionar y renombrar columnas utiles
position:
  x: 300
  y: 0
description:
  text: Keep all columns but rename selected ones, and omit unchecked columns.
  hash: 5838b396
previewCodeHash: e4b2e6920081cc9b
codegenHash: 1a3c17c6f2a1f062
updatedAt: 1793715529794
config:
  mode: passthrough
  edits:
    - column: identificador_unico
      alias: id_patente
    - column: id
      alias: id_airtable
    - column: contador_de_solicitudes
      checked: false
    - column: facultad_principal
      alias: unidad_academica
    - column: facultades_instituciones_secundarias
      alias: unidades_academicas_secundarias
    - column: fecha_de_concesion_date
      alias: fecha_concesion
    - column: fecha_de_solicitud_date
      alias: fecha_solicitud
    - column: n_de_solicitud
      alias: numero_solicitud
    - column: primera_prioridad
      alias: tipo_prioridad
    - column: ref_interna_familia
      alias: id_familia_patente
    - column: tipo_de_proteccion
      alias: tipo_proteccion
    - column: titulo_o_materia_de_la_solicitud
      alias: titulo_solicitud
    - column: estado_proceso_patentamiento_para_portafolio_academico
      alias: estado_patentamiento
    - column: pais
      alias: pais_solicitud
    - column: genero_investigador_principal
      alias: genero_inventor_principal
    - column: fecha_creacion_silver
      checked: false
    - column: fecha_actualizacion_silver
      checked: false
  ordered:
    - identificador_unico
    - id
    - contador_de_solicitudes
    - facultad_principal
    - facultades_instituciones_secundarias
    - fecha_de_concesion_date
    - fecha_de_solicitud_date
    - n_de_solicitud
    - primera_prioridad
    - ref_interna_familia
    - tipo_de_proteccion
    - titulo_o_materia_de_la_solicitud
    - inventores_agrupados_link
    - publicada
    - estado_proceso_patentamiento_para_portafolio_academico
    - pais
    - genero_investigador_principal
    - fecha_creacion_silver
    - fecha_actualizacion_silver
input:
  - node: source_0
    input_port: data
    output_port: data

---
id: prepare_2
template: prepare
templateVersion: 2.0.0
name: explode de inventores
position:
  x: 600
  y: 0
description:
  text: "Create new columns by transforming existing data: split and trim inventor names into individual entries; capitalize the first letter of protection type; replace priority type labels with clearer terms; clean gender data by removing brackets and quotes."
  hash: 1568cdc5
previewCodeHash: 566ea7922c452f1d
codegenHash: afd902ffa9fde381
updatedAt: 1793715610999
config:
  actions:
    - type: formula
      id: a_EclGQpRJ
      enabled: true
      target: investigadores
      expression: explode(TRANSFORM(SPLIT(REGEXP_REPLACE(inventores_agrupados_link, '[\\[\\]"]', ''), ','), x -> TRIM(x)))
    - type: formula
      id: a_n60OznHX
      enabled: true
      target: tipo_proteccion
      expression: "CONCAT(\r

        \    UPPER(SUBSTR(tipo_proteccion, 1, 1)),\r

        \    LOWER(SUBSTR(tipo_proteccion, 2))\r

        )"
    - type: formula
      id: a_WiprKD95
      enabled: true
      target: tipo_prioridad
      expression: "CASE\r

        \    WHEN tipo_prioridad = \"Sí\" THEN \"Prioridad\"\r

        \    WHEN tipo_prioridad = \"No\" THEN \"No prioridad\"\r

        \    ELSE tipo_prioridad\r

        END"
    - type: formula
      id: a_mhbs56oX
      enabled: true
      target: genero_inventor_principal
      expression: regexp_replace(genero_inventor_principal, '[\\[\\]"]', '')
    - type: formula
      id: a_7B0LcHVS
      enabled: true
      target: unidades_academicas_secundarias
      expression: from_json(NULLIF(TRIM(unidades_academicas_secundarias), ''), 'array<string>')
input:
  - node: select_1
    input_port: data
    output_port: transformed_data

---
id: join_4
template: join
templateVersion: 3.0.0
name: unir patente con persona
position:
  x: 900
  y: 77.5
description:
  text: Perform a split join between two datasets, returning matched rows and unmatched rows from each side.
  hash: 9d678157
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
        - left: investigadores
          right: id
      join_conditions: ""
  columns:
    - edits:
        - column: inventores_agrupados_link
          checked: false
        - column: investigadores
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
  - node: prepare_2
    input_port: left
    output_port: prepared_data
  - node: source_3
    input_port: right
    output_port: data

---
id: prepare_5
template: prepare
templateVersion: 2.0.0
name: separar RUT
position:
  x: 1200
  y: 77.5
description:
  text: Create new columns by extracting and converting parts of an existing ID, setting source info, and initializing timestamp columns as empty.
  hash: ded8149c
codegenHash: afd902ffa9fde381
config:
  actions:
    - type: formula
      id: a_iUsutAup
      enabled: true
      target: rut_academico
      expression: CAST(SPLIT(rut, '-')[0] AS BIGINT)
    - type: formula
      id: a_4Tj4f9cv
      enabled: true
      target: dv_academico
      expression: CAST(LOWER(SPLIT(rut, '-')[1]) AS STRING)
    - type: formula
      id: a_5hMKZbSm
      enabled: true
      target: fuente_origen
      expression: '"Airtable VRIP"'
    - type: formula
      id: a_FV4aO0gI
      enabled: true
      target: fecha_creacion
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      id: a_ONZD25i-
      enabled: true
      target: fecha_actualizacion
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      id: a_ytiQ-Ogk
      enabled: true
      target: fecha_creacion_origen
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      id: a_jg1dCDbi
      enabled: true
      target: fecha_actualizacion_origen
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      id: a_xwwJPw1P
      enabled: true
      target: huella_registro
      expression: "SHA2(CONCAT_WS('|',\r

        \  numero_solicitud,\r

        \  id_familia_patente,\r

        \  titulo_solicitud,\r

        \  tipo_proteccion,\r

        \  tipo_prioridad,\r

        \  estado_patentamiento,\r

        \  pais_solicitud), 256)"
input:
  - node: join_4
    input_port: data
    output_port: joined_data

---
id: select_6
template: transform
templateVersion: 3.0.0
name: seleccionar columnas finales
position:
  x: 1500
  y: 77.5
description:
  text: Exclude the 'rut' column and keep all other columns in the specified order.
  hash: 3fef0833
previewCodeHash: bb85864bea97d421
codegenHash: 530d966450375246
updatedAt: 1793715699216
config:
  mode: passthrough
  edits:
    - column: rut
      checked: false
  ordered:
    - id_patente
    - id_airtable
    - huella_registro
    - rut_academico
    - dv_academico
    - numero_solicitud
    - id_familia_patente
    - rut
    - titulo_solicitud
    - tipo_proteccion
    - tipo_prioridad
    - estado_patentamiento
    - fecha_solicitud
    - fecha_concesion
    - pais_solicitud
    - genero_inventor_principal
    - unidad_academica
    - unidades_academicas_secundarias
    - publicada
    - fuente_origen
    - fecha_creacion
    - fecha_actualizacion
    - fecha_creacion_origen
    - fecha_actualizacion_origen
input:
  - node: prepare_5
    input_port: data
    output_port: prepared_data

---
id: output_7
template: output
templateVersion: 4.0.0
name: gold_dev.academico.patentes
position:
  x: 1800
  y: 77.5
description:
  text: Save the data to the table 'patentes' in the 'gold_dev.academico' schema, replacing any existing data.
  hash: 7847a2ed
previewCodeHash: c8fa2e194108cfdd
codegenHash: f501021499cad43f
config:
  output_type: table
  catalog: gold_dev
  schema: academico
  table_name: patentes
  write_mode: overwrite
input:
  - node: select_6
    input_port: data
    output_port: transformed_data
