# transferencias_internas  (Productos_Refinados)

id: source_1
template: source
templateVersion: 3.0.0
name: estados_academicos
position:
  x: 451
  y: 369.5
description:
  text: Read data from a specified table.
  hash: 6196b4b9
previewCodeHash: 2e9d74626197765a
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793732423230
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
name: shrtckn
position:
  x: 451
  y: 514.5
description:
  text: Read data from a parquet table named silver_dev.saturn.shrtckn.
  hash: 912f990b
previewCodeHash: d879f00ebc88e84d
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793732499984
config:
  table_source:
    tableName: silver_dev.saturn.shrtckn
checkpoint:
  mode: auto
input: []

---
id: source_3
template: source
templateVersion: 3.0.0
name: personas
position:
  x: 451
  y: 659.5
description:
  text: Read data from a specified table.
  hash: ece444b1
previewCodeHash: e94b3ae09d86c04a
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793732560293
config:
  table_source:
    tableName: gold_dev.estudiante.personas
checkpoint:
  mode: auto
input: []

---
id: source_4
template: source
templateVersion: 3.0.0
name: secciones
position:
  x: 451
  y: 804.5
description:
  text: Read data from a specified table.
  hash: 9d8c2c3c
previewCodeHash: 4e22fe33c831cd1a
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793732611173
config:
  table_source:
    tableName: gold_dev.estudiante.secciones
checkpoint:
  mode: auto
input: []

---
id: source_5
template: source
templateVersion: 3.0.0
name: secciones_registradas
position:
  x: 451
  y: 949.5
description:
  text: Read data from a specified table.
  hash: ca96a839
previewCodeHash: afa5fde4e93dd62b
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793732650486
config:
  table_source:
    tableName: gold_dev.estudiante.secciones_registradas
checkpoint:
  mode: auto
input: []

---
id: source_6
template: source
templateVersion: 3.0.0
name: notas
position:
  x: 451
  y: 1094.5
description:
  text: Read data from a specified table.
  hash: b0dc25a4
previewCodeHash: faae7604fb52f6b7
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793732681037
config:
  table_source:
    tableName: gold_dev.estudiante.notas
checkpoint:
  mode: auto
input: []

---
id: sql_0
template: sql
templateVersion: 1.0.0
name: transferencias_internas
position:
  x: 742
  y: 711.5
description:
  text: Identify students who transferred sections between terms, including details on their enrollment, academic program, and if they are counted in a specific academic program, with the current date of execution.
  hash: 8c26ec4a
previewCodeHash: da1a419054cd83d1
codegenHash: 93d0fe419523af76
updatedAt: 1793732781704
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

    )\r

    , transferred AS (\r

    \        (\r

    \            SELECT DISTINCT\r

    \                pidm,\r

    \                source_term_id,\r

    \                nrc,\r

    \                section_number,\r

    \                source_study_plan,\r

    \                CAST(LEFT(value,6) AS int) AS target_term_id,\r

    \                CAST(RIGHT(value,1) AS int) AS target_study_plan\r

    \            FROM (\r

    \                  SELECT\r

    \                      shrtckn.shrtckn_pidm AS pidm,\r

    \                      shrtckn.shrtckn_term_code AS source_term_id,\r

    \                      shrtckn.shrtckn_crn AS nrc,\r

    \                      shrtckn_seq_numb AS section_number,\r

    \                      shrtckn_stsp_key_sequence AS source_study_plan,\r

    \                      EXPLODE(SPLIT(shrtckn.shrtckn_course_comment, ',')) AS value\r

    \                  FROM (SELECT shrtckn_1.*\r

    \                        FROM shrtckn shrtckn_1\r

    \                        INNER JOIN  (\r

    \                                      SELECT shrtckn_pidm, shrtckn_term_code, shrtckn_seq_no, max(last_updated) AS last_updated\r

    \                                      FROM shrtckn\r

    \                                      GROUP BY shrtckn_pidm, shrtckn_term_code, shrtckn_seq_no\r

    \                                    ) shrtckn_2\r

    \                                ON shrtckn_1.shrtckn_pidm = shrtckn_2.shrtckn_pidm\r

    \                                AND shrtckn_1.shrtckn_term_code = shrtckn_2.shrtckn_term_code\r

    \                                AND shrtckn_1.shrtckn_seq_no = shrtckn_2.shrtckn_seq_no\r

    \                                AND shrtckn_1.last_updated = shrtckn_2.last_updated\r

    \                        ) shrtckn\r

    \                  WHERE shrtckn.shrtckn_course_comment IS NOT NULL\r

    \                  )\r

    \        ) \r

    \r

    )\r

    SELECT  DISTINCT\r

    \        target_enrollment.rut,\r

    \        target_enrollment.pidm,\r

    \        target_enrollment.periodo_admision,\r

    \        target_enrollment.id_programa_academico,\r

    \        student_registers_section.nrc,\r

    \        student_registers_section.numero_seccion,\r

    \        transferred.target_term_id AS periodo_academico,\r

    \        CASE \r

    \            WHEN transferred_not_in_ppa.pidm is null THEN 1\r

    \            ELSE 0 \r

    \        END AS cuenta_en_ppa,\r

    \        getdate() as fecha_ultima_ejecucion\r

    \    FROM transferred\r

    \    JOIN personas person\r

    \        ON transferred.pidm = person.pidm\r

    \    JOIN estudiantes_inscripcion target_enrollment\r

    \        ON person.pidm = target_enrollment.pidm\r

    \        AND transferred.target_study_plan = target_enrollment.plan_estudio\r

    \    JOIN estudiantes_inscripcion source_enrollment\r

    \        ON person.pidm = source_enrollment.pidm\r

    \        AND source_study_plan = source_enrollment.plan_estudio\r

    \    JOIN secciones section\r

    \        ON transferred.source_term_id = section.periodo_academico\r

    \        AND transferred.nrc = section.nrc\r

    \        AND transferred.section_number = section.numero_seccion\r

    \    JOIN secciones_registradas student_registers_section\r

    \        ON source_enrollment.pidm = student_registers_section.pidm\r

    \        AND source_enrollment.periodo_admision = student_registers_section.periodo_admision\r

    \        AND source_enrollment.id_programa_academico = student_registers_section.id_programa_academico\r

    \        AND section.periodo_academico = student_registers_section.periodo_academico\r

    \        AND section.nrc = student_registers_section.nrc\r

    \        AND section.numero_seccion = student_registers_section.numero_seccion\r

    \    LEFT JOIN   (\r

    \                  SELECT *\r

    \                  FROM notas\r

    \                  WHERE modo_calificacion = 'C'\r

    \                ) transferred_not_in_ppa\r

    \        ON transferred.pidm = transferred_not_in_ppa.pidm\r

    \        AND transferred.nrc = transferred_not_in_ppa.nrc\r

    \        AND transferred.source_term_id = transferred_not_in_ppa.periodo_academico\r

    \        AND transferred.source_study_plan = transferred_not_in_ppa.secuencia"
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
  - node: source_6
    input_port: data
    output_port: data

---
id: output_7
template: output
templateVersion: 4.0.0
name: gold_dev.estudiante.transferencias_internas
position:
  x: 1002
  y: 711.5
description:
  text: Write data into a specified table with configurable write modes and formats.
  hash: 360e36ee
previewCodeHash: a9625b57917c505f
codegenHash: 3ffb65aedbea9b19
updatedAt: 1793732857453
config:
  output_type: table
  catalog: gold_dev
  schema: estudiante
  table_name: transferencias_internas
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_0
    input_port: data
    output_port: result
