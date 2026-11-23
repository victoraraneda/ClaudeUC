# Transferencias Externas - VDP  (Build)

id: source_0
template: source
templateVersion: 3.0.0
name: estados_academicos
position:
  x: 0
  y: 0
description:
  text: Read data from the table 'gold_dev.estudiante.estados_academicos'.
  hash: b4795d7d
previewCodeHash: a73af54924d0f06e
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793730747479
config:
  table_source:
    tableName: gold_dev.estudiante.estados_academicos
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: shrtrce
position:
  x: 0
  y: 155
description:
  text: Reads data from a configured source, which can be a file, a table, or a managed cloud file, and returns it as a dataset.
  hash: 2d3181e2
previewCodeHash: 65a10afa78bbf584
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793730773339
config:
  table_source:
    tableName: silver_dev.saturn.shrtrce
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: shrtrcr
position:
  x: 0
  y: 310
description:
  text: Read all data from the table silver_dev.saturn.shrtrcr.
  hash: c81134e2
previewCodeHash: 964bfc77e6fcb12f
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793730802346
config:
  table_source:
    tableName: silver_dev.saturn.shrtrcr
checkpoint:
  mode: auto
input: []

---
id: source_3
template: source
templateVersion: 3.0.0
name: shrtrit
position:
  x: 0
  y: 465
description:
  text: Load data from a specified table.
  hash: 99242ebf
previewCodeHash: 70d1008d460daa15
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793730846838
config:
  table_source:
    tableName: silver_dev.saturn.shrtrit
checkpoint:
  mode: auto
input: []

---
id: sql_4
template: sql
templateVersion: 1.0.0
name: construccion_tabla
position:
  x: 325.6999816894531
  y: 200.50623321533203
description:
  text: Retrieve distinct course and enrollment details with grades and academic periods, including the latest academic situation for students.
  hash: 452ee888
previewCodeHash: c89ec525d591be58
codegenHash: 93d0fe419523af76
updatedAt: 1793730902627
previewMode: full
config:
  query: "WITH estudiantes_inscripcion AS \r

    (\r

    SELECT\r

    \        current_situation.rut,\r

    \        current_situation.dv,\r

    \        current_situation.pidm,\r

    \        current_situation.plan_estudio,\r

    \        current_situation.id_programa_academico,\r

    \        current_situation.periodo_admision,\r

    \        current_situation.id_tipo_admision,\r

    \        current_situation.id_major,\r

    \        current_situation.id_programa_antecede,\r

    \        current_situation.periodo_admision_programa_antecede,\r

    \        current_situation.creditos_requeridos,\r

    \        current_situation.periodo_catalogo_programa\r

    FROM    (\r

    \        select\r

    \        academic_situation.*\r

    \        FROM    (\r

    \                SELECT\r

    \                    academic_situation.pidm,\r

    \                    academic_situation.plan_estudio,\r

    \                    MAX(academic_situation.periodo_academico) AS periodo_academico\r

    \                FROM estados_academicos academic_situation\r

    \                GROUP BY academic_situation.pidm, academic_situation.plan_estudio\r

    \                ) study_plan_last_term\r

    \        JOIN estados_academicos academic_situation\r

    \            ON study_plan_last_term.pidm = academic_situation.pidm\r

    \                AND study_plan_last_term.plan_estudio = academic_situation.plan_estudio\r

    \                AND study_plan_last_term.periodo_academico = academic_situation.periodo_academico\r

    \        ) current_situation\r

    \r

    )\r

    SELECT DISTINCT\r

    \        CONCAT(course.sigla_curso,course.numero_curso) AS id_curso,\r

    \        course.sigla_curso,\r

    \        course.numero_curso,\r

    \        enrollment.rut,\r

    \        enrollment.dv,\r

    \        enrollment.pidm,\r

    \        enrollment.periodo_admision,\r

    \        enrollment.id_programa_academico,\r

    \        shrtrce.shrtrce_term_code_eff AS periodo_academico,\r

    \        transferred.plan_estudio,\r

    \        grade.grade_id AS id_calificacion,\r

    \        CASE \r

    \            WHEN shrtrce.shrtrce_gmod_code = 'C' THEN 0\r

    \            ELSE 1\r

    \        END AS cuenta_en_ppa,\r

    \        getdate() as ultima_ejecucion\r

    \    FROM  ( SELECT shrtrce_1.*\r

    \            FROM shrtrce shrtrce_1\r

    \            INNER JOIN (\r

    \                          SELECT shrtrce_pidm, shrtrce_trit_seq_no, shrtrce_tram_seq_no, shrtrce_seq_no, shrtrce_trcr_seq_no, max(last_updated) as last_updated\r

    \                          FROM shrtrce\r

    \                          GROUP BY shrtrce_pidm, shrtrce_trit_seq_no, shrtrce_tram_seq_no, shrtrce_seq_no, shrtrce_trcr_seq_no\r

    \                        ) shrtrce_2\r

    \                    ON  shrtrce_1.shrtrce_pidm = shrtrce_2.shrtrce_pidm\r

    \                    AND shrtrce_1.shrtrce_trit_seq_no = shrtrce_2.shrtrce_trit_seq_no\r

    \                    AND shrtrce_1.shrtrce_tram_seq_no = shrtrce_2.shrtrce_tram_seq_no\r

    \                    AND shrtrce_1.shrtrce_seq_no = shrtrce_2.shrtrce_seq_no\r

    \                    AND shrtrce_1.shrtrce_trcr_seq_no = shrtrce_2.shrtrce_trcr_seq_no\r

    \                    AND shrtrce_1.last_updated = shrtrce_2.last_updated\r

    \          ) shrtrce\r

    \    JOIN (\r

    \            SELECT\r

    \                shrtrcr.shrtrcr_pidm,\r

    \                shrtrcr.shrtrcr_seq_no,\r

    \                shrtrcr.shrtrcr_trit_seq_no,\r

    \                shrtrcr.shrtrcr_tram_seq_no,\r

    \                shrtrce.shrtrce_seq_no,\r

    \                EXPLODE(SPLIT(shrtrcr.shrtrcr_tcrse_title, ',')) AS plan_estudio,\r

    \                CASE\r

    \                    WHEN shrtrce.shrtrce_grde_code = 'C' then 'C'\r

    \                    ELSE replace(SHRTRCE.shrtrce_grde_code, 'C', '')\r

    \                END AS grade\r

    \            FROM (\r

    \                    SELECT shrtrcr_1.*\r

    \                    FROM shrtrcr shrtrcr_1\r

    \                    INNER JOIN (\r

    \                                SELECT shrtrcr_pidm, shrtrcr_trit_seq_no, shrtrcr_tram_seq_no, shrtrcr_seq_no, max(last_updated) as last_updated\r

    \                                FROM shrtrcr\r

    \                                group by shrtrcr_pidm, shrtrcr_trit_seq_no, shrtrcr_tram_seq_no, shrtrcr_seq_no\r

    \                                ) shrtrcr_2\r

    \                            ON  shrtrcr_1.shrtrcr_pidm = shrtrcr_2.shrtrcr_pidm\r

    \                            AND shrtrcr_1.shrtrcr_trit_seq_no = shrtrcr_2.shrtrcr_trit_seq_no\r

    \                            AND shrtrcr_1.shrtrcr_tram_seq_no = shrtrcr_2.shrtrcr_tram_seq_no\r

    \                            AND shrtrcr_1.shrtrcr_seq_no = shrtrcr_2.shrtrcr_seq_no\r

    \                            AND shrtrcr_1.last_updated = shrtrcr_2.last_updated\r

    \                  ) shrtrcr \r

    \            JOIN  ( SELECT shrtrce_1.*\r

    \                    FROM shrtrce shrtrce_1\r

    \                    INNER JOIN (\r

    \                                SELECT shrtrce_pidm, shrtrce_trit_seq_no, shrtrce_tram_seq_no, shrtrce_seq_no, shrtrce_trcr_seq_no, max(last_updated) as last_updated\r

    \                                FROM shrtrce\r

    \                                GROUP BY shrtrce_pidm, shrtrce_trit_seq_no, shrtrce_tram_seq_no, shrtrce_seq_no, shrtrce_trcr_seq_no\r

    \                                ) shrtrce_2\r

    \                            ON  shrtrce_1.shrtrce_pidm = shrtrce_2.shrtrce_pidm\r

    \                            AND shrtrce_1.shrtrce_trit_seq_no = shrtrce_2.shrtrce_trit_seq_no\r

    \                            AND shrtrce_1.shrtrce_tram_seq_no = shrtrce_2.shrtrce_tram_seq_no\r

    \                            AND shrtrce_1.shrtrce_seq_no = shrtrce_2.shrtrce_seq_no\r

    \                            AND shrtrce_1.shrtrce_trcr_seq_no = shrtrce_2.shrtrce_trcr_seq_no\r

    \                            AND shrtrce_1.last_updated = shrtrce_2.last_updated\r

    \                  ) shrtrce\r

    \                ON shrtrce.shrtrce_pidm = shrtrcr.shrtrcr_pidm\r

    \                AND shrtrce.shrtrce_trcr_seq_no = shrtrcr.shrtrcr_seq_no\r

    \                AND  shrtrce.shrtrce_trit_seq_no = shrtrcr.shrtrcr_trit_seq_no\r

    \                AND shrtrce.shrtrce_tram_seq_no = shrtrcr.shrtrcr_tram_seq_no\r

    \        ) transferred\r

    \        ON shrtrce.shrtrce_pidm         = transferred.shrtrcr_pidm\r

    \        AND shrtrce.shrtrce_trcr_seq_no = transferred.shrtrcr_seq_no\r

    \        AND shrtrce.shrtrce_seq_no      = transferred.shrtrce_seq_no\r

    \        AND shrtrce.shrtrce_trit_seq_no = transferred.shrtrcr_trit_seq_no\r

    \        AND shrtrce.shrtrce_tram_seq_no = transferred.shrtrcr_tram_seq_no\r

    \    JOIN  ( \r

    \            SELECT shrtrit_1.*\r

    \            FROM shrtrit shrtrit_1\r

    \            INNER JOIN (\r

    \                          SELECT shrtrit_pidm, shrtrit_seq_no, max(last_updated) AS last_updated\r

    \                          FROM shrtrit\r

    \                          GROUP BY shrtrit_pidm, shrtrit_seq_no\r

    \                        ) shrtrit_2\r

    \                    ON  shrtrit_1.shrtrit_pidm = shrtrit_2.shrtrit_pidm\r

    \                    AND shrtrit_1.shrtrit_seq_no = shrtrit_2.shrtrit_seq_no\r

    \                    AND shrtrit_1.last_updated = shrtrit_2.last_updated\r

    \          ) shrtrit\r

    \        ON shrtrce.shrtrce_trit_seq_no = shrtrit.shrtrit_seq_no\r

    \        AND shrtrit.shrtrit_pidm = shrtrce.shrtrce_pidm\r

    \    JOIN gold_dev.estudiante.personas person\r

    \        ON person.pidm = shrtrce.shrtrce_pidm\r

    \    JOIN gold_dev.estudiante.cursos course\r

    \        ON course.sigla_curso = shrtrce.shrtrce_subj_code\r

    \        AND course.numero_curso = CAST(shrtrce.shrtrce_crse_numb AS STRING)\r

    \    JOIN (SELECT *\r

    \                  FROM (\r

    \                        SELECT *\r

    \                        FROM   (\r

    \                                  SELECT\r

    \                                    v AS grade_id,\r

    \                                    v/10 AS value,\r

    \                                    format_number(v/10, 1) as representation,\r

    \                                    1 as is_numeric\r

    \                                  FROM (\r

    \                                        SELECT explode(split(concat_ws(',', transform(sequence(10,70), x -> cast(x as string))), ',')) AS v\r

    \                                        ) b\r

    \                                ) c\r

    \                        UNION\r

    \                        SELECT *\r

    \                        from (\r

    \                                values\r

    \                                (105, 7.0,  'D', 0),\r

    \                                (104, 5.0,  'A', 0),\r

    \                                (103, 3.0,  'R', 0),\r

    \                                (102, NULL, 'P', 0),\r

    \                                (101, NULL, 'I', 0),\r

    \                                (106, NULL, 'C', 0)\r

    \                             )A\r

    \                        ) all\r

    \          ) grade\r

    \        ON transferred.grade = grade.representation\r

    \    JOIN estudiantes_inscripcion enrollment\r

    \        ON person.pidm = enrollment.pidm\r

    \            AND RIGHT(transferred.plan_estudio, LENGTH(transferred.plan_estudio ) - CHARINDEX('-', transferred.plan_estudio)) = enrollment.plan_estudio"
checkpoint:
  mode: auto
input:
  - node: source_3
    input_port: data
    output_port: data
  - node: source_2
    input_port: data
    output_port: data
  - node: source_1
    input_port: data
    output_port: data
  - node: source_0
    input_port: data
    output_port: data

---
id: output_5
template: output
templateVersion: 4.0.0
name: gold_dev.estudiante.transferencias_externas
position:
  x: 638.6999816894531
  y: 200.50623321533203
description:
  text: Overwrite a table in the specified location with the input data, using optimized CSV writing if possible.
  hash: 9595e4bd
previewCodeHash: 0e03394c752da3e7
codegenHash: 3ffb65aedbea9b19
updatedAt: 1793730963509
config:
  output_type: table
  catalog: gold_dev
  schema: estudiante
  table_name: transferencias_externas
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_4
    input_port: data
    output_port: result
