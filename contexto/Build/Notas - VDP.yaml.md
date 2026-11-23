# Notas - VDP  (Build)

id: source_0
template: source
templateVersion: 3.0.0
name: shrtckn
position:
  x: -23.20001220703125
  y: -55.099998474121094
description:
  text: Read data from a configured source, either from a file, table, or managed cloud provider, and return it as a table.
  hash: dca7e15a
previewCodeHash: 5075cf74670fd0c1
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792077796551
config:
  table_source:
    tableName: silver_dev.saturn.shrtckn
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: shrtckg
position:
  x: -11.9937744140625
  y: 102.40937805175781
description:
  text: Load data from a specified table source.
  hash: c0534f5c
previewCodeHash: 232600d4a46ee0be
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792077822445
config:
  table_source:
    tableName: silver_dev.saturn.shrtckg
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: sfrstcr
position:
  x: 0.0062255859375
  y: 250.4093780517578
description:
  text: Load data from a configured source, supporting file paths, tables, or managed cloud file sources, and return the data as a table for further use.
  hash: f451b352
previewCodeHash: cc98abf52394d8f0
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792077849895
config:
  table_source:
    tableName: silver_dev.saturn.sfrstcr
checkpoint:
  mode: auto
input: []

---
id: source_3
template: source
templateVersion: 3.0.0
name: spriden
position:
  x: -1.9937744140625
  y: 426.4093780517578
description:
  text: Read data from a specified table.
  hash: 1cdd3369
previewCodeHash: a90942b862aec5dd
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792077872104
config:
  table_source:
    tableName: silver_dev.saturn.spriden
checkpoint:
  mode: auto
input: []

---
id: sql_4
template: sql
templateVersion: 1.0.0
name: creacion de tabla
position:
  x: 407.0062255859375
  y: 215.4093780517578
description:
  text: Combine latest student enrollment and grade records with student IDs and status descriptions.
  hash: 84ebf56d
previewCodeHash: 073d354102495b5c
codegenHash: 93d0fe419523af76
updatedAt: 1792077903627
previewMode: full
config:
  query: "SELECT DISTINCT\r

    \    COALESCE(shrtckn.shrtckn_pidm, CAST(sfrstcr.sfrstcr_pidm AS INT)) AS pidm,\r

    \    substr(COALESCE(spriden_1.spriden_id, spriden_2.spriden_id),1, length(COALESCE(spriden_1.spriden_id, spriden_2.spriden_id))-1) AS rut,\r

    \    COALESCE(shrtckn.shrtckn_crn, sfrstcr.sfrstcr_crn) AS nrc,\r

    \    COALESCE(shrtckn.shrtckn_term_code, CAST(sfrstcr.sfrstcr_term_code AS INT)) AS periodo_academico,\r

    \    REPLACE(REPLACE(COALESCE(grades.shrtckg_grde_code_final, sfrstcr.sfrstcr_grde_code), 'E', ''), 'C', '') AS calificacion,\r

    \    COALESCE(shrtckn.shrtckn_seq_no, grades.shrtckg_tckn_seq_no) AS numero_seccion, \r

    \    COALESCE(shrtckn.shrtckn_stsp_key_sequence, CAST(sfrstcr.sfrstcr_stsp_key_sequence AS INT)) AS secuencia,\r

    \    COALESCE(sfrstcr.sfrstcr_rsts_code, 'RQ') AS id_tipo_registro_seccion,\r

    \    CASE\r

    \        WHEN sfrstcr.sfrstcr_rsts_code = 'CE' THEN 'Cerrado'\r

    \        WHEN sfrstcr.sfrstcr_rsts_code = 'CI' THEN 'Convalidación interna'\r

    \        WHEN sfrstcr.sfrstcr_rsts_code = 'CX' THEN 'Convalidación externa'\r

    \        WHEN sfrstcr.sfrstcr_rsts_code = 'DD' THEN 'Curso Eliminado'\r

    \        WHEN sfrstcr.sfrstcr_rsts_code = 'DS' THEN 'Retirado por salud'\r

    \        WHEN sfrstcr.sfrstcr_rsts_code = 'DW' THEN 'ELIMINAR'\r

    \        WHEN sfrstcr.sfrstcr_rsts_code = 'DX' THEN 'Retiro extraordinario'\r

    \        WHEN sfrstcr.sfrstcr_rsts_code = 'RE' THEN 'Inscrito'\r

    \        WHEN sfrstcr.sfrstcr_rsts_code = 'RQ' THEN 'Inscrito por deducción'\r

    \        WHEN sfrstcr.sfrstcr_rsts_code = 'RS' THEN 'Alumno Restablecido'\r

    \        WHEN sfrstcr.sfrstcr_rsts_code = 'RW' THEN '**Inscrito por Web**'\r

    \        ELSE 'Inscrito por deducción'\r

    \    END AS tipo_registro_seccion,\r

    \    grades.shrtckg_gmod_code AS modo_calificacion,\r

    \    getdate() as fecha_ultima_actualizacion\r

    FROM (\r

    \    -- Subquery to get the latest record from `shrtckn`\r

    \    SELECT shrtckn_1.*\r

    \    FROM silver_dev.saturn.shrtckn shrtckn_1\r

    \    INNER JOIN (\r

    \        SELECT shrtckn_pidm, shrtckn_term_code, shrtckn_crn, MAX(last_updated) AS last_updated\r

    \        FROM silver_dev.saturn.shrtckn\r

    \        GROUP BY shrtckn_pidm, shrtckn_term_code, shrtckn_crn\r

    \    ) shrtckn_2\r

    \    ON shrtckn_1.shrtckn_pidm = shrtckn_2.shrtckn_pidm\r

    \    AND shrtckn_1.shrtckn_term_code = shrtckn_2.shrtckn_term_code\r

    \    AND shrtckn_1.shrtckn_crn = shrtckn_2.shrtckn_crn\r

    \    AND shrtckn_1.last_updated = shrtckn_2.last_updated\r

    ) shrtckn\r

    FULL OUTER JOIN (\r

    \    -- Subquery to get the latest grades from `shrtckg`\r

    \    SELECT  shrtckg_up.shrtckg_pidm,\r

    \        shrtckg_up.shrtckg_grde_code_final,\r

    \        shrtckg_up.shrtckg_tckn_seq_no,\r

    \        shrtckg_up.shrtckg_term_code,\r

    \        shrtckg_up.shrtckg_gmod_code,\r

    \        shrtckg_up.shrtckg_seq_no\r

    \    FROM (SELECT\r

    \            shrtckg.shrtckg_pidm,\r

    \            CAST(LEFT(shrtckg.shrtckg_grde_code_final,3) AS VARCHAR(3)) AS shrtckg_grde_code_final,\r

    \            shrtckg.shrtckg_tckn_seq_no,\r

    \            shrtckg.shrtckg_term_code,\r

    \            shrtckg.shrtckg_gmod_code,\r

    \            shrtckg.shrtckg_seq_no\r

    \        FROM silver_dev.saturn.shrtckg shrtckg\r

    \        INNER JOIN (\r

    \                        SELECT shrtckg_pidm, shrtckg_term_code, shrtckg_tckn_seq_no, shrtckg_seq_no, MAX(last_updated) AS last_updated\r

    \                        FROM silver_dev.saturn.shrtckg\r

    \                        GROUP BY shrtckg_pidm, shrtckg_term_code, shrtckg_tckn_seq_no, shrtckg_seq_no\r

    \                    ) latest_grade\r

    \                ON shrtckg.shrtckg_pidm = latest_grade.shrtckg_pidm\r

    \                AND shrtckg.shrtckg_term_code = latest_grade.shrtckg_term_code\r

    \                AND shrtckg.shrtckg_tckn_seq_no = latest_grade.shrtckg_tckn_seq_no\r

    \                AND shrtckg.shrtckg_seq_no = latest_grade.shrtckg_seq_no\r

    \                AND shrtckg.last_updated = latest_grade.last_updated   \r

    \    ) shrtckg_up\r

    \    INNER JOIN (\r

    \        -- Subquery to get the latest grades from `shrtckg`\r

    \                SELECT\r

    \                    shrtckg.shrtckg_pidm,\r

    \                    shrtckg.shrtckg_tckn_seq_no,\r

    \                    shrtckg.shrtckg_term_code,\r

    \                    MAX(shrtckg.shrtckg_seq_no) AS shrtckg_seq_no\r

    \                FROM silver_dev.saturn.shrtckg shrtckg\r

    \                INNER JOIN (\r

    \                                SELECT shrtckg_pidm, shrtckg_term_code, shrtckg_tckn_seq_no, shrtckg_seq_no, MAX(last_updated) AS last_updated\r

    \                                FROM silver_dev.saturn.shrtckg\r

    \                                GROUP BY shrtckg_pidm, shrtckg_term_code, shrtckg_tckn_seq_no, shrtckg_seq_no\r

    \                            ) latest_grade\r

    \                ON shrtckg.shrtckg_pidm = latest_grade.shrtckg_pidm\r

    \                AND shrtckg.shrtckg_term_code = latest_grade.shrtckg_term_code\r

    \                AND shrtckg.shrtckg_tckn_seq_no = latest_grade.shrtckg_tckn_seq_no\r

    \                AND shrtckg.shrtckg_seq_no = latest_grade.shrtckg_seq_no\r

    \                AND shrtckg.last_updated = latest_grade.last_updated  \r

    \                GROUP BY \r

    \                        shrtckg.shrtckg_pidm,\r

    \                        shrtckg.shrtckg_tckn_seq_no,\r

    \                        shrtckg.shrtckg_term_code\r

    \                ) shrtckg_set\r

    \            ON shrtckg_up.shrtckg_pidm = shrtckg_set.shrtckg_pidm\r

    \            AND shrtckg_up.shrtckg_term_code = shrtckg_set.shrtckg_term_code\r

    \            AND shrtckg_up.shrtckg_tckn_seq_no = shrtckg_set.shrtckg_tckn_seq_no\r

    \            AND shrtckg_up.shrtckg_seq_no = shrtckg_set.shrtckg_seq_no\r

    ) grades\r

    ON shrtckn.shrtckn_pidm = grades.shrtckg_pidm\r

    AND shrtckn.shrtckn_seq_no = grades.shrtckg_tckn_seq_no\r

    AND shrtckn.shrtckn_term_code = grades.shrtckg_term_code\r

    FULL OUTER JOIN (\r

    \                    SELECT *           \r

    \                    FROM bronze_dev.saturn.sfrstcr \r

    \                ) sfrstcr\r

    ON sfrstcr.sfrstcr_pidm = shrtckn.shrtckn_pidm\r

    AND sfrstcr.sfrstcr_term_code = shrtckn.shrtckn_term_code\r

    AND sfrstcr.sfrstcr_crn = shrtckn.shrtckn_crn\r

    AND sfrstcr.sfrstcr_stsp_key_sequence = shrtckn.shrtckn_stsp_key_sequence\r

    LEFT JOIN silver_dev.saturn.spriden spriden_1\r

    \     ON   shrtckn.shrtckn_pidm = spriden_1.spriden_pidm\r

    LEFT JOIN silver_dev.saturn.spriden spriden_2\r

    \     ON   sfrstcr.sfrstcr_pidm = spriden_2.spriden_pidm\r

    --WHERE sfrstcr.sfrstcr_class_sort_key IS NOT NULL"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
  - node: source_1
    input_port: data
    output_port: data
  - node: source_2
    input_port: data
    output_port: data
  - node: source_3
    input_port: data
    output_port: data

---
id: output_5
template: output
templateVersion: 4.0.0
name: gold_dev.estudiante.notas
position:
  x: 684.0062255859375
  y: 215.4093780517578
description:
  text: Save data to a table named 'notas' in the 'gold_dev.estudiante' schema, replacing existing data.
  hash: b5203411
previewCodeHash: 9bfa62c72e5c1da1
codegenHash: e556653ac6e0f4e0
updatedAt: 1792078051203
config:
  output_type: table
  catalog: gold_dev
  schema: estudiante
  table_name: notas
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_4
    input_port: data
    output_port: result
