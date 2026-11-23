# Cursos Dictados UC  (Productos_Refinados)

id: sql_12
template: sql
templateVersion: 1.0.0
name: fuente stvcoll
position:
  x: 1800
  y: 542.5
description:
  text: Assign a row number by collection code ordered by last update.
  hash: 5ad838bd
previewCodeHash: 877b17f25d47fcc5
codegenHash: 93d0fe419523af76
config:
  query: "SELECT stvcoll_code, stvcoll_desc,\r

    \    ROW_NUMBER() OVER (PARTITION BY stvcoll_code ORDER BY last_updated DESC) AS rn\r

    \  FROM silver_dev.saturn.stvcoll"
input: []

---
id: sql_18
template: sql
templateVersion: 1.0.0
name: Fuente scrslyn
position:
  x: 3000
  y: 465
description:
  text: Assign a row number in descending order of term code for each course grouped by subject and course number.
  hash: 898b2f6c
previewCodeHash: 626755b4c4f1e204
codegenHash: 93d0fe419523af76
config:
  query: "SELECT scrsyln_subj_code, scrsyln_crse_numb, scrsyln_long_course_title,\r

    \    ROW_NUMBER() OVER (PARTITION BY scrsyln_subj_code, scrsyln_crse_numb ORDER BY scrsyln_term_code_eff DESC) AS rn\r

    \  FROM silver_dev.saturn.scrsyln"
input: []

---
id: sql_2
template: sql
templateVersion: 1.0.0
name: Select desde Spriden
position:
  x: 0
  y: 155
description:
  text: Select specific columns and assign row numbers partitioned by ID, ordered by last update, filtering out rows with non-null change indicator.
  hash: 75243e1c
previewCodeHash: 3956bcf35a1fc5df
codegenHash: 93d0fe419523af76
config:
  query: "SELECT spriden_pidm, spriden_id, spriden_change_ind,\r

    \    ROW_NUMBER() OVER (PARTITION BY spriden_pidm ORDER BY last_updated DESC) AS rn\r

    \  FROM silver_dev.saturn.spriden\r

    \  WHERE spriden_change_ind IS NULL"
input: []

---
id: sql_21
template: sql
templateVersion: 1.0.0
name: Fuente shrtckn
position:
  x: 3300
  y: 620
description:
  text: Assign a unique row number for each course in a term, with the most recent first.
  hash: 5dda55fa
previewCodeHash: 84ef62802d76e252
codegenHash: 93d0fe419523af76
config:
  query: "SELECT shrtckn_term_code, shrtckn_crn, shrtckn_crse_title,\r

    \    ROW_NUMBER() OVER (PARTITION BY shrtckn_term_code, shrtckn_crn ORDER BY last_updated DESC) AS rn\r

    \  FROM silver_dev.saturn.shrtckn"
input: []

---
id: sql_25
template: sql
templateVersion: 1.0.0
name: Fuente stvschd
position:
  x: 3900
  y: 620
description:
  text: Add a row number for each schedule code ordered by latest update.
  hash: 4c2ee814
previewCodeHash: 56f6da7024999d56
codegenHash: 93d0fe419523af76
config:
  query: "SELECT stvschd_code, stvschd_desc,\r

    \    ROW_NUMBER() OVER (PARTITION BY stvschd_code ORDER BY last_updated DESC) AS rn\r

    \  FROM silver_dev.saturn.stvschd"
input: []

---
id: sql_28
template: sql
templateVersion: 1.0.0
name: fuente stvcipc
position:
  x: 4200
  y: 775
description:
  text: Assign a row number by code, ordering by most recent update.
  hash: ad526edc
previewCodeHash: 5eec5409edb140af
codegenHash: 93d0fe419523af76
config:
  query: "SELECT stvcipc_code, stvcipc_desc,\r

    \    ROW_NUMBER() OVER (PARTITION BY stvcipc_code ORDER BY last_updated DESC) AS rn\r

    \  FROM silver_dev.saturn.stvcipc"
input: []

---
id: sql_31
template: sql
templateVersion: 1.0.0
name: fuente ssrsccd
position:
  x: 4500
  y: 930
description:
  text: Assign row numbers by term and course, prioritizing primary indicators and recent dates.
  hash: 6a97adcd
previewCodeHash: 7d12facd3bc0533d
codegenHash: 93d0fe419523af76
config:
  query: "SELECT ssrsccd_term_code, ssrsccd_crn, ssrsccd_sccd_code,\r

    \    ROW_NUMBER() OVER (PARTITION BY ssrsccd_term_code, ssrsccd_crn ORDER BY ssrsccd_primary_ind DESC, ssrsccd_activity_date DESC) AS rn\r

    \  FROM silver_dev.saturn.ssrsccd"
input: []

---
id: sql_34
template: sql
templateVersion: 1.0.0
name: fuente stvsccd
position:
  x: 4800
  y: 1085
description:
  text: Add a row number for each code ordered by last update.
  hash: 9e1f8a34
previewCodeHash: e587b849d6658eaf
codegenHash: 93d0fe419523af76
config:
  query: "SELECT stvsccd_code, stvsccd_desc,\r

    \    ROW_NUMBER() OVER (PARTITION BY stvsccd_code ORDER BY last_updated DESC) AS rn\r

    \  FROM silver_dev.saturn.stvsccd"
input: []

---
id: sql_37
template: sql
templateVersion: 1.0.0
name: fuente gtvinsm
position:
  x: 5100
  y: 1240
description:
  text: Assign a row number ordered by last update within each gtvinsm_code group.
  hash: 18aeecdf
previewCodeHash: 046af21c4d3aa9f6
codegenHash: 93d0fe419523af76
config:
  query: "SELECT gtvinsm_code, gtvinsm_desc,\r

    \    ROW_NUMBER() OVER (PARTITION BY gtvinsm_code ORDER BY last_updated DESC) AS rn\r

    \  FROM silver_dev.general.gtvinsm"
input: []

---
id: sql_6
template: sql
templateVersion: 1.0.0
name: Fuente ssbsect
position:
  x: 1200
  y: 232.5
description:
  text: Keep all columns and add a row number per group based on term and crn, ordered by last update desc.
  hash: 63c3b1a7
previewCodeHash: 20493e04aae6f0ee
codegenHash: 93d0fe419523af76
updatedAt: 1793370514293
config:
  query: "SELECT ssbsect_term_code, ssbsect_crn, ssbsect_subj_code, ssbsect_crse_numb, ssbsect_seq_numb, ssbsect_enrl, ssbsect_schd_code, ssbsect_credit_hrs, ssbsect_insm_code, ssbsect_ptrm_start_date, ssbsect_ptrm_end_date, ssbsect_data_origin, ssbsect_acct_code,\r

    \    ROW_NUMBER() OVER (PARTITION BY ssbsect_term_code, ssbsect_crn ORDER BY last_updated DESC) AS rn\r

    \  FROM silver_dev.saturn.ssbsect"
input: []

---
id: sql_7
template: sql
templateVersion: 1.0.0
name: Fuente scbcrse
position:
  x: 1500
  y: 387.5
description:
  text: Assign a row number to each course within its subject and course number, ordered by most recent term, keeping course details.
  hash: 13dadb4f
previewCodeHash: 038126dc0e8ac470
codegenHash: 93d0fe419523af76
config:
  query: "SELECT scbcrse_subj_code, scbcrse_crse_numb, scbcrse_coll_code, scbcrse_title, scbcrse_cipc_code, scbcrse_data_origin,\r

    \    ROW_NUMBER() OVER (PARTITION BY scbcrse_subj_code, scbcrse_crse_numb ORDER BY scbcrse_eff_term DESC, scbcrse_cipc_code ASC) AS rn\r

    \  FROM silver_dev.saturn.scbcrse"
input: []

---
id: sql_a3f8b2e1
template: sql
templateVersion: 1.0.0
name: ultima asignacion por persona/curso
position:
  x: 300
  y: 0
description:
  text: Keep only the latest record for each term, course, and student.
  hash: 9253b3a1
previewCodeHash: adeea6a71178c57e
codegenHash: 93d0fe419523af76
config:
  query: |-
    SELECT *
    FROM (
      SELECT
        sirasgn_term_code,
        sirasgn_crn,
        sirasgn_pidm,
        sirasgn_category,
        sirasgn_percent_response,
        sirasgn_percent_sess,
        sirasgn_data_origin,
        sirasgn_activity_date,
        last_updated,
        sirasgn_primary_ind,
        ROW_NUMBER() OVER (
          PARTITION BY sirasgn_term_code, sirasgn_crn, sirasgn_pidm
          ORDER BY last_updated DESC, sirasgn_activity_date DESC
        ) AS rn
      FROM silver_dev.saturn.sirasgn
    ) a
    WHERE a.rn = 1
input: []

---
id: filter_13
template: filter
templateVersion: 2.0.0
name: Filtro por ultima actividad 4
position:
  x: 2100
  y: 542.5
description:
  text: Keep rows where 'rn' equals 1 and separate the rest.
  hash: f0cd87dc
previewCodeHash: 88ec20c8e1d77d04
codegenHash: d8c91e247e7ed9ff
config:
  condition: rn = 1
input:
  - node: sql_12
    input_port: data
    output_port: result

---
id: filter_19
template: filter
templateVersion: 2.0.0
name: Filtro por ultima actividad 5
position:
  x: 3300
  y: 465
description:
  text: Keep only rows where rn equals 1, exclude others.
  hash: 7bee3df2
previewCodeHash: dff6c0049603684a
codegenHash: d8c91e247e7ed9ff
config:
  condition: rn = 1
input:
  - node: sql_18
    input_port: data
    output_port: result

---
id: filter_3
template: filter
templateVersion: 2.0.0
name: Filtrar por última actividad
position:
  x: 300
  y: 155
description:
  text: Keep rows where rn equals 1, and separate out the rest.
  hash: dbb136fd
previewCodeHash: 201e0248c3483556
codegenHash: d8c91e247e7ed9ff
config:
  condition: rn = 1
input:
  - node: sql_2
    input_port: data
    output_port: result

---
id: filter_22
template: filter
templateVersion: 2.0.0
name: Filtro por ultima actividad 6
position:
  x: 3600
  y: 620
description:
  text: Keep rows where rn equals 1 and separate the rest.
  hash: 6004d4cc
previewCodeHash: d0bf7659cf271d50
codegenHash: d8c91e247e7ed9ff
config:
  condition: rn = 1
input:
  - node: sql_21
    input_port: data
    output_port: result

---
id: filter_26
template: filter
templateVersion: 2.0.0
name: Filtro por ultima actividad 7
position:
  x: 4200
  y: 620
description:
  text: Keep rows where rn equals 1, separate those that don't.
  hash: deb6a709
previewCodeHash: 47736074cd85659f
codegenHash: d8c91e247e7ed9ff
config:
  condition: rn = 1
input:
  - node: sql_25
    input_port: data
    output_port: result

---
id: filter_29
template: filter
templateVersion: 2.0.0
name: Filtro por ultima actividad 8
position:
  x: 4500
  y: 775
description:
  text: Keep rows where rn is 1 and separate others.
  hash: 6b5377f0
previewCodeHash: f4a113ce23adebba
codegenHash: d8c91e247e7ed9ff
config:
  condition: rn = 1
input:
  - node: sql_28
    input_port: data
    output_port: result

---
id: filter_32
template: filter
templateVersion: 2.0.0
name: Filtro por ultima actividad 9
position:
  x: 4800
  y: 930
description:
  text: Keep rows where rn is 1.
  hash: b4d284b2
previewCodeHash: 825d2c69b4390826
codegenHash: d8c91e247e7ed9ff
config:
  condition: rn = 1
input:
  - node: sql_31
    input_port: data
    output_port: result

---
id: filter_35
template: filter
templateVersion: 2.0.0
name: Filtro por ultima actividad 10
position:
  x: 5100
  y: 1085
description:
  text: Keep rows where rn equals 1; separate the rest.
  hash: 6a4d96f9
previewCodeHash: 07a26f6b81950c48
codegenHash: d8c91e247e7ed9ff
config:
  condition: rn = 1
input:
  - node: sql_34
    input_port: data
    output_port: result

---
id: filter_38
template: filter
templateVersion: 2.0.0
name: Filtro por ultima actividad 11
position:
  x: 5400
  y: 1240
description:
  text: Keep rows where rn equals 1; separate others.
  hash: 86cd874b
previewCodeHash: cf06e796203755b3
codegenHash: d8c91e247e7ed9ff
config:
  condition: rn = 1
input:
  - node: sql_37
    input_port: data
    output_port: result

---
id: filter_10
template: filter
templateVersion: 2.0.0
name: Filtro por ultima actividad 2
position:
  x: 1500
  y: 232.5
description:
  text: Keep rows where rn equals 1, separate others.
  hash: da8d4b80
previewCodeHash: 8f9fb263c43b0e62
codegenHash: c63d5f6ab0675849
config:
  condition: rn = 1
input:
  - node: sql_6
    input_port: data
    output_port: result

---
id: filter_10_1
template: filter
templateVersion: 2.0.0
name: Filtro por ultima actividad 3
position:
  x: 1800
  y: 387.5
description:
  text: Keep rows where rn equals 1 and separate the rest.
  hash: 1fbc6a0e
previewCodeHash: 45fd8cace24cf980
codegenHash: d8c91e247e7ed9ff
config:
  condition: rn = 1
input:
  - node: sql_7
    input_port: data
    output_port: result

---
id: join_4
template: join
templateVersion: 3.0.0
name: Union con spriden
position:
  x: 600
  y: 77.5
description:
  text: Perform a split join on two tables using matching ID columns, outputting matched rows and unmatched rows from each side separately.
  hash: "51469e07"
previewCodeHash: aad02221f68a244d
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
        - left: sirasgn_pidm
          right: spriden_pidm
      join_conditions: ""
  columns:
    - edits:
        - column: rn
          checked: false
      ordered: []
    - edits:
        - column: spriden_change_ind
          checked: false
        - column: rn
          checked: false
      ordered: []
input:
  - node: sql_a3f8b2e1
    input_port: left
    output_port: result
  - node: filter_3
    input_port: right
    output_port: filtered_data

---
id: filter_40
template: filter
templateVersion: 2.0.0
name: filtro ayudantes
position:
  x: 900
  y: 77.5
description:
  text: Keep rows where a related record exists with specified attribute and value.
  hash: 5e02aa49
previewCodeHash: 530269fba763cf86
codegenHash: d8c91e247e7ed9ff
config:
  condition: "EXISTS (\r

    \    SELECT 1 FROM silver_dev.general.gorsdav g\r

    \    WHERE g.gorsdav_table_name = 'SIRASGN'\r

    \      AND g.gorsdav_attr_name = 'TIPO_AYUDANTE'\r

    \      AND g.gorsdav_value = 'AYU1'\r

    \      AND SPLIT(g.gorsdav_pk_parenttab, '\\u0001')[0] = CAST(sirasgn_term_code AS STRING)\r

    \      AND SPLIT(g.gorsdav_pk_parenttab, '\\u0001')[1] = CAST(sirasgn_crn AS STRING)\r

    \      AND SPLIT(g.gorsdav_pk_parenttab, '\\u0001')[2] = CAST(sirasgn_pidm AS STRING)\r

    \  )"
input:
  - node: join_4
    input_port: data
    output_port: joined_data

---
id: prepare_1
template: prepare
templateVersion: 1.0.0
name: Transformar columnas sirasgn
position:
  x: 1200
  y: 77.5
description:
  text: Create new columns by combining and transforming existing ones; convert two columns to numbers.
  hash: 9f30ecf8
previewCodeHash: 99e7de4832f807e0
codegenHash: 0517a7ccfa379cb8
config:
  actions:
    - type: formula
      target: id_curso
      expression: CONCAT(sirasgn_term_code, sirasgn_crn)
    - type: formula
      target: id_imparticion_curso
      expression: CONCAT(sirasgn_term_code, sirasgn_crn, SUBSTR(spriden_id, 1, LENGTH(spriden_id) - 1))
    - type: formula
      target: rut_academico
      expression: TRY_CAST(SUBSTR(spriden_id, 1, LENGTH(spriden_id) - 1) AS BIGINT)
    - type: formula
      target: dv_academico
      expression: RIGHT(spriden_id, 1)
    - type: formula
      target: categoria_participacion_academico
      expression: "CASE\r

        \    WHEN sirasgn_primary_ind = 'Y' THEN 'Principal'\r

        \    ELSE 'Secundario'\r

        \    END"
    - type: cast
      column: sirasgn_percent_response
      to: double
      on_error: "null"
    - type: cast
      column: sirasgn_percent_sess
      to: double
      on_error: "null"
input:
  - node: filter_40
    input_port: data
    output_port: excluded_data

---
id: select_5
template: transform
templateVersion: 3.0.0
name: Seleccionar columnas sirasgn
position:
  x: 1500
  y: 77.5
description:
  text: Keep selected columns with new names, drop unchecked columns, and order them as specified.
  hash: ef0098b5
previewCodeHash: 0163c22b2b856ec7
codegenHash: 1a3c17c6f2a1f062
previewMode: full
config:
  mode: passthrough
  edits:
    - column: sirasgn_term_code
      alias: periodo_academico
    - column: sirasgn_crn
      alias: nrc
    - column: sirasgn_percent_response
      alias: porcentaje_responsabilidad_academico
    - column: sirasgn_percent_sess
      alias: porcentaje_sesiones_academico
    - column: sirasgn_activity_date
      alias: fecha_actualizacion_origen
    - column: last_updated
      checked: false
    - column: sirasgn_category
      checked: false
    - column: sirasgn_pidm
      checked: false
    - column: sirasgn_data_origin
      checked: false
    - column: sirasgn_primary_ind
      checked: false
    - column: spriden_pidm
      checked: false
    - column: spriden_id
      checked: false
  ordered:
    - id_curso
    - id_imparticion_curso
    - sirasgn_term_code
    - sirasgn_crn
    - rut_academico
    - dv_academico
    - categoria_participacion_academico
    - sirasgn_percent_response
    - sirasgn_percent_sess
    - sirasgn_activity_date
    - last_updated
    - sirasgn_category
    - sirasgn_pidm
    - sirasgn_data_origin
    - sirasgn_primary_ind
    - spriden_pidm
    - spriden_id
input:
  - node: prepare_1
    input_port: data
    output_port: prepared_data

---
id: join_8
template: join
templateVersion: 3.0.0
name: Join con SSBSECT
position:
  x: 1800
  y: 155
description:
  text: Perform a left join on academic period and course code, excluding two columns from the right side.
  hash: 9cceb190
previewCodeHash: c90f98208cc99796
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
        - left: periodo_academico
          right: ssbsect_term_code
        - left: nrc
          right: ssbsect_crn
      join_conditions: ""
  columns:
    - edits: []
      ordered: []
    - edits:
        - column: ssbsect_seq_numb
          alias: seccion_curso
        - column: ssbsect_enrl
          alias: vacantes_ocupadas
        - column: ssbsect_data_origin
          checked: false
        - column: rn
          checked: false
      ordered: []
input:
  - node: select_5
    input_port: left
    output_port: transformed_data
  - node: filter_10
    input_port: right
    output_port: filtered_data

---
id: join_11
template: join
templateVersion: 3.0.0
name: Unir con scbcrse
position:
  x: 2100
  y: 232.5
description:
  text: Left join on subject code and course number columns.
  hash: 379420d5
previewCodeHash: 1ae9abdd8189d87e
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
        - left: ssbsect_subj_code
          right: scbcrse_subj_code
        - left: ssbsect_crse_numb
          right: scbcrse_crse_numb
      join_conditions: ""
  columns:
    - edits:
        - column: ssbsect_seq_numb
          alias: seccion_curso
      ordered: []
    - edits: []
      ordered: []
input:
  - node: join_8
    input_port: left
    output_port: joined_data
  - node: filter_10_1
    input_port: right
    output_port: filtered_data

---
id: join_14
template: join
templateVersion: 3.0.0
name: unir con stvcoll
position:
  x: 2400
  y: 310
description:
  text: Perform a split join on course and collection codes, returning matched records and unmatched records from both sides.
  hash: 88fdab22
previewCodeHash: bb325cabe0f1415a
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
        - left: scbcrse_coll_code
          right: stvcoll_code
      join_conditions: ""
  columns:
    - edits:
        - column: ssbsect_seq_numb
          alias: seccion_curso
      ordered: []
    - edits: []
      ordered: []
input:
  - node: join_11
    input_port: left
    output_port: joined_data
  - node: filter_13
    input_port: right
    output_port: filtered_data

---
id: filter_15
template: filter
templateVersion: 2.0.0
name: filtro scbcrse vacio
position:
  x: 2700
  y: 310
description:
  text: Keep rows where the code is not null and not 'PT'; separate the rest.
  hash: c32a4ae7
previewCodeHash: 24f5e3986880d09e
codegenHash: d8c91e247e7ed9ff
previewMode: full
config:
  condition: scbcrse_cipc_code IS NOT NULL AND scbcrse_cipc_code NOT IN ('PT')
input:
  - node: join_14
    input_port: data
    output_port: joined_data

---
id: prepare_16
template: prepare
templateVersion: 1.0.0
name: cambiar columnas disponibles
position:
  x: 3000
  y: 310
description:
  text: Add course type and English instruction flags, convert date columns, and set data source.
  hash: "88742796"
previewCodeHash: 60b207cf0a99cf4b
codegenHash: 0517a7ccfa379cb8
config:
  actions:
    - type: formula
      target: particularidad_curso
      expression: "CASE\r

        \    WHEN scbcrse_coll_code = 52 THEN 'CARA'\r

        \    WHEN scbcrse_coll_code = 53 THEN 'Deportivo'\r

        \    WHEN scbcrse_coll_code = 54 THEN 'Test de inglés o comunicación escrita'\r

        \    WHEN scbcrse_subj_code LIKE \"%ESM%\" THEN \"Dictado a Escuela Militar\"\r

        \    ELSE 'Tradicional'\r

        \    END"
    - type: formula
      target: dictado_en_ingles
      expression: "CASE\r

        \    WHEN ssbsect_acct_code IS NULL THEN false\r

        \    WHEN ssbsect_acct_code = 'Si' THEN true\r

        \    END"
    - type: cast
      column: ssbsect_ptrm_start_date
      to: date
      on_error: "null"
    - type: cast
      column: ssbsect_ptrm_end_date
      to: date
      on_error: "null"
    - type: formula
      target: fuente_origen
      expression: '"Banner"'
input:
  - node: filter_15
    input_port: data
    output_port: filtered_data

---
id: select_17
template: transform
templateVersion: 3.0.0
name: seleccionar columnas útiles
position:
  x: 3300
  y: 310
description:
  text: Rename selected columns, exclude some columns, and keep the rest unchanged.
  hash: 187e6a94
previewCodeHash: 8bc4515b0f714554
codegenHash: 1a3c17c6f2a1f062
config:
  mode: passthrough
  edits:
    - column: scbcrse_coll_code
      alias: id_unidad_academica_impartidora
    - column: stvcoll_desc
      alias: unidad_academica_impartidora
    - column: ssbsect_seq_numb
      alias: seccion_curso
    - column: ssbsect_schd_code
      alias: id_tipo_curso
    - column: scbcrse_cipc_code
      alias: id_nivel_formativo
    - column: ssbsect_credit_hrs
      alias: creditos
    - column: ssbsect_ptrm_start_date
      alias: fecha_inicio_curso
    - column: ssbsect_ptrm_end_date
      alias: fecha_termino_curso
    - column: ssbsect_term_code
      checked: false
    - column: ssbsect_crn
      checked: false
    - column: scbcrse_subj_code
      checked: false
    - column: scbcrse_crse_numb
      checked: false
    - column: scbcrse_data_origin
      checked: false
    - column: rn
      checked: false
    - column: stvcoll_code
      checked: false
    - column: right_rn
      checked: false
  ordered:
    - id_curso
    - id_imparticion_curso
    - periodo_academico
    - nrc
    - rut_academico
    - dv_academico
    - categoria_participacion_academico
    - porcentaje_responsabilidad_academico
    - porcentaje_sesiones_academico
    - scbcrse_coll_code
    - stvcoll_desc
    - ssbsect_seq_numb
    - ssbsect_schd_code
    - scbcrse_cipc_code
    - ssbsect_credit_hrs
    - particularidad_curso
    - dictado_en_ingles
    - ssbsect_ptrm_start_date
    - ssbsect_ptrm_end_date
    - fuente_origen
    - fecha_actualizacion_origen
    - ssbsect_term_code
    - ssbsect_crn
    - ssbsect_subj_code
    - ssbsect_crse_numb
    - ssbsect_insm_code
    - ssbsect_acct_code
    - scbcrse_subj_code
    - scbcrse_crse_numb
    - scbcrse_title
    - scbcrse_data_origin
    - rn
    - stvcoll_code
    - right_rn
input:
  - node: prepare_16
    input_port: data
    output_port: prepared_data

---
id: join_20
template: join
templateVersion: 3.0.0
name: unir con scrslyn
position:
  x: 3600
  y: 387.5
description:
  text: Join two tables using specified keys and keep only matching or unmatched rows from the left side.
  hash: fe30d8e3
previewCodeHash: 557fe86c3e645f43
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
        - left: ssbsect_subj_code
          right: scrsyln_subj_code
        - left: ssbsect_crse_numb
          right: scrsyln_crse_numb
      join_conditions: ""
  columns:
    - edits: []
      ordered: []
    - edits: []
      ordered: []
input:
  - node: select_17
    input_port: left
    output_port: transformed_data
  - node: filter_19
    input_port: right
    output_port: filtered_data

---
id: join_23
template: join
templateVersion: 3.0.0
name: Unir con shrtckn
position:
  x: 3900
  y: 465
description:
  text: Join two datasets on academic period and course number, keeping all records from the first dataset.
  hash: 993ac574
previewCodeHash: 13da7f5a794cb86e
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
        - left: periodo_academico
          right: shrtckn_term_code
        - left: nrc
          right: shrtckn_crn
      join_conditions: ""
  columns:
    - edits: []
      ordered: []
    - edits: []
      ordered: []
input:
  - node: join_20
    input_port: left
    output_port: joined_data
  - node: filter_22
    input_port: right
    output_port: filtered_data

---
id: prepare_24
template: prepare
templateVersion: 1.0.0
name: crear nombre_curso
position:
  x: 4200
  y: 465
description:
  text: Create a new column 'nombre_curso' that uses the first available value from three course title columns.
  hash: 348b2ba9
previewCodeHash: b8c96fd3b7d9efed
codegenHash: 0517a7ccfa379cb8
config:
  actions:
    - type: formula
      target: nombre_curso
      expression: COALESCE(scrsyln_long_course_title, scbcrse_title, shrtckn_crse_title)
input:
  - node: join_23
    input_port: data
    output_port: joined_data

---
id: join_27
template: join
templateVersion: 3.0.0
name: unir con stvschd
position:
  x: 4500
  y: 542.5
description:
  text: Join two inputs on id_tipo_curso matching stvschd_code, keeping all left rows and matching right rows, and omit certain columns from output.
  hash: bad1d1a1
previewCodeHash: 32910d5476e91bc1
codegenHash: ea5821d113ebbb3b
config:
  join_type: left
  match_case: false
  multi_table: false
  conditions:
    - left_input: 0
      right_input: 1
      join_keys:
        - left: id_tipo_curso
          right: stvschd_code
      join_conditions: ""
  columns:
    - edits:
        - column: rn
          checked: false
        - column: shrtckn_term_code
          checked: false
        - column: shrtckn_crn
          checked: false
        - column: right_rn
          checked: false
      ordered: []
    - edits:
        - column: stvschd_code
          checked: false
        - column: rn
          checked: false
      ordered: []
input:
  - node: prepare_24
    input_port: left
    output_port: prepared_data
  - node: filter_26
    input_port: right
    output_port: filtered_data

---
id: join_30
template: join
templateVersion: 3.0.0
name: unir con stvcipc
position:
  x: 4800
  y: 620
description:
  text: Perform a left join between two datasets on matching id columns, renaming some columns for clarity and excluding others.
  hash: 5d25c374
previewCodeHash: c80ef8990a07287b
codegenHash: ea5821d113ebbb3b
config:
  join_type: left
  match_case: false
  multi_table: false
  conditions:
    - left_input: 0
      right_input: 1
      join_keys:
        - left: id_nivel_formativo
          right: stvcipc_code
      join_conditions: ""
  columns:
    - edits:
        - column: stvschd_desc
          alias: tipo_curso
      ordered:
        - id_curso
        - id_imparticion_curso
        - periodo_academico
        - nrc
        - rut_academico
        - dv_academico
        - categoria_participacion_academico
        - porcentaje_responsabilidad_academico
        - porcentaje_sesiones_academico
        - id_unidad_academica_impartidora
        - unidad_academica_impartidora
        - id_tipo_curso
        - stvschd_desc
        - id_nivel_formativo
        - creditos
        - particularidad_curso
        - dictado_en_ingles
        - fecha_inicio_curso
        - fecha_termino_curso
        - fuente_origen
        - fecha_actualizacion_origen
        - ssbsect_subj_code
        - ssbsect_crse_numb
        - ssbsect_insm_code
        - ssbsect_acct_code
        - scbcrse_title
        - scrsyln_subj_code
        - scrsyln_crse_numb
        - scrsyln_long_course_title
        - shrtckn_crse_title
        - nombre_curso
    - edits:
        - column: stvcipc_code
          checked: false
        - column: stvcipc_desc
          alias: nivel_formativo
        - column: rn
          checked: false
      ordered: []
input:
  - node: join_27
    input_port: left
    output_port: joined_data
  - node: filter_29
    input_port: right
    output_port: filtered_data

---
id: join_33
template: join
templateVersion: 3.0.0
name: unir con ssrsccd
position:
  x: 5100
  y: 697.5
description:
  text: Perform a left join on two data sources by matching academic period and course code, excluding certain columns from the right side.
  hash: 6a281d9c
previewCodeHash: 111154dd8de9b388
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
        - left: periodo_academico
          right: ssrsccd_term_code
        - left: nrc
          right: ssrsccd_crn
      join_conditions: ""
  columns:
    - edits: []
      ordered: []
    - edits:
        - column: ssrsccd_term_code
          checked: false
        - column: ssrsccd_crn
          checked: false
        - column: rn
          checked: false
      ordered: []
input:
  - node: join_30
    input_port: left
    output_port: joined_data
  - node: filter_32
    input_port: right
    output_port: filtered_data

---
id: join_36
template: join
templateVersion: 3.0.0
name: unir con stvsccd
position:
  x: 5400
  y: 775
description:
  text: Join two tables on the ssrsccd_sccd_code and stvsccd_code columns, exclude those code columns, rename stvsccd_desc to area_formacion_general, and output matching and unmatched rows separately.
  hash: 69a800d9
previewCodeHash: 068dead7a5d05fc4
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
        - left: ssrsccd_sccd_code
          right: stvsccd_code
      join_conditions: ""
  columns:
    - edits:
        - column: ssrsccd_sccd_code
          checked: false
      ordered: []
    - edits:
        - column: stvsccd_code
          checked: false
        - column: stvsccd_desc
          alias: area_formacion_general
        - column: rn
          checked: false
      ordered: []
input:
  - node: join_33
    input_port: left
    output_port: joined_data
  - node: filter_35
    input_port: right
    output_port: filtered_data

---
id: join_39
template: join
templateVersion: 3.0.0
name: unir con gtvinsm
position:
  x: 5700
  y: 852.5
description:
  text: Perform a left join on two datasets using specified keys, keeping only selected columns from each.
  hash: cc8dd8f9
previewCodeHash: 40f5b6d2be09c649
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
        - left: ssbsect_insm_code
          right: gtvinsm_code
      join_conditions: ""
  columns:
    - edits:
        - column: ssbsect_insm_code
          checked: false
        - column: ssbsect_acct_code
          checked: false
        - column: scbcrse_title
          checked: false
        - column: scrsyln_subj_code
          checked: false
        - column: scrsyln_crse_numb
          checked: false
        - column: scrsyln_long_course_title
          checked: false
        - column: shrtckn_crse_title
          checked: false
      ordered:
        - id_curso
        - id_imparticion_curso
        - periodo_academico
        - nrc
        - rut_academico
        - dv_academico
        - categoria_participacion_academico
        - porcentaje_responsabilidad_academico
        - porcentaje_sesiones_academico
        - id_unidad_academica_impartidora
        - unidad_academica_impartidora
        - nombre_curso
        - id_tipo_curso
        - tipo_curso
        - id_nivel_formativo
        - nivel_formativo
        - creditos
        - area_formacion_general
        - particularidad_curso
        - dictado_en_ingles
        - fecha_inicio_curso
        - fecha_termino_curso
        - fuente_origen
        - fecha_actualizacion_origen
        - ssbsect_subj_code
        - ssbsect_crse_numb
        - ssbsect_insm_code
        - ssbsect_acct_code
        - scbcrse_title
        - scrsyln_subj_code
        - scrsyln_crse_numb
        - scrsyln_long_course_title
        - shrtckn_crse_title
        - seccion_curso
    - edits:
        - column: gtvinsm_code
          checked: false
        - column: gtvinsm_desc
          alias: modalidad_curso
        - column: rn
          checked: false
      ordered: []
input:
  - node: join_36
    input_port: left
    output_port: joined_data
  - node: filter_38
    input_port: right
    output_port: filtered_data

---
id: prepare_41
template: prepare
templateVersion: 1.0.0
name: agregar metadata, sigla y huella
position:
  x: 6000
  y: 852.5
description:
  text: Create new columns with null timestamps, convert one column to timestamp, combine two columns into a course code, and generate a unique record hash from multiple fields.
  hash: 6b5aec2a
previewCodeHash: dc1f50e1086c79f9
codegenHash: 0c5418f1ece23ba0
config:
  actions:
    - type: formula
      id: a_vYaMi4q9
      enabled: true
      target: fecha_creacion
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      id: a_HJmzuj2Y
      enabled: true
      target: fecha_actualizacion
      expression: CAST(NULL AS TIMESTAMP)
    - type: formula
      id: a_KNNwnm42
      enabled: true
      target: fecha_creacion_origen
      expression: CAST(NULL AS TIMESTAMP)
    - type: cast
      id: a_myUC8_wm
      enabled: true
      column: fecha_actualizacion_origen
      to: timestamp
      on_error: "null"
    - type: formula
      id: a_AEIsZmQF
      enabled: true
      target: sigla_curso
      expression: CONCAT(ssbsect_subj_code, ssbsect_crse_numb)
    - type: formula
      id: a_VPrMTcGF
      enabled: true
      target: huella_registro
      expression: "SHA2(CONCAT_WS('|',\r

        \  periodo_academico,\r

        \  nrc,\r

        \  categoria_participacion_academico,\r

        \  porcentaje_responsabilidad_academico,\r

        \  porcentaje_sesiones_academico,\r

        \  id_unidad_academica_impartidora,\r

        \  nombre_curso,\r

        \  sigla_curso,\r

        \  seccion_curso,\r

        \  id_tipo_curso,\r

        \  id_nivel_formativo,\r

        \  creditos,\r

        \  area_formacion_general,\r

        \  modalidad_curso,\r

        \  particularidad_curso,\r

        \  dictado_en_ingles,\r

        \  fecha_inicio_curso,\r

        \  fecha_termino_curso), 256)"
input:
  - node: join_39
    input_port: data
    output_port: joined_data

---
id: select_42
template: transform
templateVersion: 3.0.0
name: ordenamiento final
position:
  x: 6300
  y: 852.5
description:
  text: Exclude specified columns and arrange remaining columns in a defined order.
  hash: da62e791
previewCodeHash: db899af92a87d2ac
codegenHash: 1a3c17c6f2a1f062
updatedAt: 1793370642970
previewMode: "1000"
config:
  mode: passthrough
  edits:
    - column: ssbsect_subj_code
      checked: false
    - column: ssbsect_crse_numb
      checked: false
  ordered:
    - id_curso
    - id_imparticion_curso
    - huella_registro
    - periodo_academico
    - nrc
    - rut_academico
    - dv_academico
    - categoria_participacion_academico
    - porcentaje_responsabilidad_academico
    - porcentaje_sesiones_academico
    - id_unidad_academica_impartidora
    - unidad_academica_impartidora
    - nombre_curso
    - sigla_curso
    - seccion_curso
    - vacantes_ocupadas
    - id_tipo_curso
    - tipo_curso
    - id_nivel_formativo
    - nivel_formativo
    - creditos
    - area_formacion_general
    - modalidad_curso
    - particularidad_curso
    - dictado_en_ingles
    - fecha_inicio_curso
    - fecha_termino_curso
    - fuente_origen
    - fecha_creacion
    - fecha_actualizacion
    - fecha_creacion_origen
    - fecha_actualizacion_origen
    - ssbsect_subj_code
    - ssbsect_crse_numb
input:
  - node: prepare_41
    input_port: data
    output_port: prepared_data

---
id: unique_44
template: unique
templateVersion: 1.0.0
name: deduplicar id_imparticion_curso
position:
  x: 6600
  y: 852.5
description:
  text: Keep only unique rows based on the specified column 'id_imparticion_curso', choosing the earliest row by 'fecha_actualizacion_origen' when duplicates exist.
  hash: b2c04dac
previewCodeHash: 922735e2314b44b8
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
input:
  - node: select_42
    input_port: data
    output_port: transformed_data

---
id: output_44
template: output
templateVersion: 4.0.0
name: gold_dev.academico.cursos_uc
position:
  x: 6900
  y: 852.5
description:
  text: Create or replace a table with the provided data, overwriting existing data in the specified catalog and schema.
  hash: 67b151c8
previewCodeHash: 936edc5701daa6b5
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
