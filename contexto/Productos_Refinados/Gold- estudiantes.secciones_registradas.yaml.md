# Gold: estudiantes.secciones_registradas  (Productos_Refinados)

id: source_1
template: source
templateVersion: 3.0.0
name: estados_academicos
position:
  x: 806.5
  y: 525
description:
  text: Read all data from the table gold_dev.estudiante.estados_academicos.
  hash: 6196b4b9
previewCodeHash: 2e9d74626197765a
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793730823075
config:
  table_source:
    tableName: gold_dev.estudiante.estados_academicos
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: notas
position:
  x: 806.5
  y: 670
description:
  text: "Load data from one source: a file, a table, or a managed cloud file, ensuring exactly one source type is used."
  hash: fd291bd0
previewCodeHash: 36aaf35663a27e0a
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793730973595
config:
  table_source:
    tableName: gold_dev.estudiante.notas
checkpoint:
  mode: auto
input: []

---
id: source_3
template: source
templateVersion: 3.0.0
name: secciones
position:
  x: 806.5
  y: 815
description:
  text: "Load data from a configured source: file, table, or managed cloud service. Return the data as a structured table."
  hash: 3823ee9b
previewCodeHash: 5310ef7fca5f9998
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793731017351
config:
  table_source:
    tableName: gold_dev.estudiante.secciones
checkpoint:
  mode: auto
input: []

---
id: source_4
template: source
templateVersion: 3.0.0
name: personas
position:
  x: 806.5
  y: 960
description:
  text: Read data from the 'gold_dev.estudiante.personas' table.
  hash: e2044905
previewCodeHash: e24d71613cb941eb
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793731055969
config:
  table_source:
    tableName: gold_dev.estudiante.personas
checkpoint:
  mode: auto
input: []

---
id: source_5
template: source
templateVersion: 3.0.0
name: r_sorlfos_alumno
position:
  x: 806.5
  y: 1105
previewCodeHash: feb2cebcfb53348c
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793731123676
config:
  table_source:
    tableName: silver_dev.banner_uc.r_sorlfos_alumno
checkpoint:
  mode: auto
input: []

---
id: sql_0
template: sql
templateVersion: 1.0.0
name: "Gold: estudiantes_secciones_registradas"
position:
  x: 1135.5
  y: 791
description:
  text: Retrieve distinct student enrollment and grade details with the latest academic and admission info.
  hash: 96c70663
previewCodeHash: b905f8503c3e2ec2
codegenHash: 93d0fe419523af76
updatedAt: 1793731560371
config:
  query: "WITH estudiantes_inscripcion AS (\r

    SELECT\r

    \        current_situation.rut,\r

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

    )\r

    SELECT  DISTINCT\r

    \        student.rut_estudiante, \r

    \        person.pidm,\r

    \        section.id_curso,\r

    \        section.numero_seccion,\r

    \        temp_graded_courses.nrc,\r

    \        temp_graded_courses.periodo_academico,\r

    \        grade.grade_id AS id_calificacion,\r

    \        enrollment.periodo_admision,\r

    \        enrollment.id_programa_academico,\r

    \        temp_graded_courses.id_tipo_registro_seccion,\r

    \        temp_graded_courses.tipo_registro_seccion,\r

    \        TRY_CAST(CONCAT(student.rut_estudiante,enrollment.id_programa_academico,enrollment.periodo_admision) AS BIGINT) AS id_inscripcion,\r

    \        TRY_CAST(CONCAT(temp_graded_courses.nrc,section.numero_seccion,temp_graded_courses.periodo_academico) AS BIGINT) AS id_seccion,\r

    \        current_timestamp() as fecha_ultima_ejecucion \r

    \    FROM notas temp_graded_courses\r

    \    JOIN secciones section\r

    \        ON temp_graded_courses.nrc = section.nrc\r

    \        AND temp_graded_courses.periodo_academico = section.periodo_academico\r

    \    JOIN personas person\r

    \        ON temp_graded_courses.pidm = person.pidm\r

    \    JOIN (SELECT DISTINCT person.pidm, person.rut_estudiante, person.dv_estudiante\r

    \                FROM personas person\r

    \                JOIN (\r

    \                        SELECT r_sorlfos_alumno_1.*\r

    \                        FROM r_sorlfos_alumno r_sorlfos_alumno_1\r

    \                        INNER JOIN (SELECT sorlfos_pidm, sorlfos_lcur_seqno, MAX(last_updated) AS last_updated\r

    \                                    FROM r_sorlfos_alumno\r

    \                                    GROUP BY sorlfos_pidm, sorlfos_lcur_seqno\r

    \                                    ) r_sorlfos_alumno_2\r

    \                            ON r_sorlfos_alumno_1.sorlfos_pidm = r_sorlfos_alumno_2.sorlfos_pidm\r

    \                            AND r_sorlfos_alumno_1.sorlfos_lcur_seqno = r_sorlfos_alumno_2.sorlfos_lcur_seqno\r

    \                            AND r_sorlfos_alumno_1.last_updated = r_sorlfos_alumno_2.last_updated\r

    \                    ) r_sorlfos_alumno\r

    \                ON r_sorlfos_alumno.sorlfos_pidm = person.pidm\r

    \            ) student\r

    \        ON student.pidm = person.pidm\r

    \    LEFT JOIN   (SELECT *\r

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

    \                ) grade\r

    \        ON temp_graded_courses.calificacion = grade.representation\r

    \    JOIN estudiantes_inscripcion enrollment\r

    \        ON student.pidm = enrollment.pidm\r

    \        AND temp_graded_courses.secuencia = enrollment.plan_estudio"
checkpoint:
  mode: auto
input:
  - node: source_1
    input_port: data
    output_port: data
  - node: source_2
    input_port: data
    output_port: data
  - node: source_3
    input_port: data
    output_port: data
  - node: source_4
    input_port: data
    output_port: data
  - node: source_5
    input_port: data
    output_port: data

---
id: output_6
template: output
templateVersion: 4.0.0
name: gold_dev.estudiante.secciones_registradas
position:
  x: 1395.5
  y: 791
description:
  text: Save the input data as a table gold_dev.estudiante.secciones_registradas, overwriting existing data.
  hash: 174a96b7
previewCodeHash: 07d9f9e70ac460ad
codegenHash: 3ffb65aedbea9b19
updatedAt: 1793732181656
config:
  output_type: table
  catalog: gold_dev
  schema: estudiante
  table_name: secciones_registradas
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_0
    input_port: data
    output_port: result
