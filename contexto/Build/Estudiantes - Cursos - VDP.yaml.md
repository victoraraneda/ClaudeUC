# Estudiantes - Cursos - VDP  (Build)

id: source_0
template: source
templateVersion: 3.0.0
name: scbcrse
position:
  x: 0
  y: 465
description:
  text: Read data from a table named silver_dev.saturn.scbcrse.
  hash: dc01d474
previewCodeHash: 96841d844f4bed3c
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792076096099
config:
  table_source:
    tableName: silver_dev.saturn.scbcrse
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: scrsyln
position:
  x: 0
  y: 310
description:
  text: Read data from a Silver Dev Saturn table.
  hash: 34e2419d
previewCodeHash: 5047f2b5940d934d
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792076118134
config:
  table_source:
    tableName: silver_dev.saturn.scrsyln
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: stvcipc
position:
  x: 0
  y: 155
description:
  text: Load data from a specified table.
  hash: 036c10d7
previewCodeHash: 558e8fb4402c366d
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792076141271
config:
  table_source:
    tableName: silver_dev.saturn.stvcipc
checkpoint:
  mode: auto
input: []

---
id: source_3
template: source
templateVersion: 3.0.0
name: stvcoll
position:
  x: 0
  y: 0
description:
  text: Load data from a specified table.
  hash: b6fc7aad
previewCodeHash: fbb3be5de154808c
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792076160308
config:
  table_source:
    tableName: silver_dev.saturn.stvcoll
checkpoint:
  mode: auto
input: []

---
id: sql_4
template: sql
templateVersion: 1.0.0
name: creacion de tabla
position:
  x: 300
  y: 232.5
description:
  text: Get the latest course details with academic unit, level, name, validity, credits, and execution date.
  hash: "09378465"
previewCodeHash: 27ee3c0d6f121545
codegenHash: 93d0fe419523af76
updatedAt: 1792076188199
previewMode: full
config:
  query: "SELECT  DISTINCT\r

    \        CONCAT(scbcrse.scbcrse_subj_code,scbcrse.scbcrse_crse_numb) AS id_curso,\r

    \        scbcrse.scbcrse_coll_code as id_unidad_academica,\r

    \        stvcoll.stvcoll_desc as unidad_academica,\r

    \        scbcrse.scbcrse_cipc_code as id_nivel_academico,\r

    \        stvcipc.stvcipc_desc as nivel_academico,\r

    \        scbcrse.scbcrse_eff_term as periodo_efectividad,\r

    \        scbcrse.scbcrse_subj_code as sigla_curso,\r

    \        scbcrse.scbcrse_crse_numb as numero_curso,\r

    \        CASE\r

    \            WHEN scrsyln.scrsyln_long_course_title is not null THEN scrsyln.scrsyln_long_course_title\r

    \            ELSE scbcrse.scbcrse_title\r

    \        END  nombre_curso,\r

    \        case\r

    \            when scbcrse.scbcrse_csta_code = 'A' then 1\r

    \            when scbcrse.scbcrse_csta_code = 'I' then 0\r

    \            else null\r

    \        end validez,\r

    \        scbcrse.scbcrse_credit_hr_low as creditos,\r

    \        getdate() AS fecha_ultima_ejecucion\r

    FROM\r

    \    \r

    \    (\r

    \    SELECT\r

    \        scbcrse_11.scbcrse_subj_code as course_subject,\r

    \        scbcrse_11.scbcrse_crse_numb as course_number,\r

    \        max(scbcrse_11.scbcrse_activity_date) as updated_at\r

    \    FROM  (\r

    \          SELECT scbcrse_1.*\r

    \          FROM silver_dev.saturn.scbcrse scbcrse_1 \r

    \          INNER JOIN  (\r

    \                        SELECT scbcrse_subj_code, scbcrse_crse_numb, scbcrse_eff_term, MAX(last_updated) as last_updated\r

    \                        FROM silver_dev.saturn.scbcrse\r

    \                        GROUP BY scbcrse_subj_code, scbcrse_crse_numb, scbcrse_eff_term\r

    \                      ) scbcrse_2\r

    \                ON  scbcrse_1.scbcrse_subj_code = scbcrse_2.scbcrse_subj_code\r

    \                AND scbcrse_1.scbcrse_crse_numb = scbcrse_2.scbcrse_crse_numb\r

    \                AND scbcrse_1.scbcrse_eff_term = scbcrse_2.scbcrse_eff_term\r

    \                AND scbcrse_1.last_updated = scbcrse_2.last_updated\r

    \           ) scbcrse_11\r

    \     GROUP BY scbcrse_11.scbcrse_subj_code, scbcrse_11.scbcrse_crse_numb\r

    \    ) course_initials\r

    \    inner join (\r

    \                SELECT scbcrse_1_2.*\r

    \                FROM silver_dev.saturn.scbcrse scbcrse_1_2\r

    \                     INNER JOIN (\r

    \                                  SELECT scbcrse_subj_code, scbcrse_crse_numb, scbcrse_eff_term, MAX(last_updated) AS last_updated\r

    \                                  FROM silver_dev.saturn.scbcrse\r

    \                                  GROUP BY scbcrse_subj_code, scbcrse_crse_numb, scbcrse_eff_term\r

    \                                ) scbcrse_2_2\r

    \                            ON  scbcrse_1_2.scbcrse_subj_code = scbcrse_2_2.scbcrse_subj_code\r

    \                            AND scbcrse_1_2.scbcrse_crse_numb = scbcrse_2_2.scbcrse_crse_numb\r

    \                            AND scbcrse_1_2.scbcrse_eff_term = scbcrse_2_2.scbcrse_eff_term\r

    \                            AND scbcrse_1_2.last_updated = scbcrse_2_2.last_updated\r

    \                ) scbcrse \r

    \          on course_initials.course_subject = scbcrse.scbcrse_subj_code\r

    \          and course_initials.course_number = scbcrse.scbcrse_crse_numb\r

    \          and course_initials.updated_at    = scbcrse.scbcrse_activity_date\r

    \    left join (\r

    \                SELECT crsyln_1.*\r

    \                FROM silver_dev.saturn.scrsyln crsyln_1\r

    \                INNER JOIN  (\r

    \                              SELECT scrsyln_subj_code, scrsyln_crse_numb, scrsyln_term_code_eff, MAX(last_updated) AS last_updated\r

    \                              FROM silver_dev.saturn.scrsyln\r

    \                              GROUP BY scrsyln_subj_code, scrsyln_crse_numb, scrsyln_term_code_eff\r

    \                            ) crsyln_2\r

    \                      ON  crsyln_1.scrsyln_subj_code = crsyln_2.scrsyln_subj_code\r

    \                      AND crsyln_1.scrsyln_crse_numb = crsyln_2.scrsyln_crse_numb\r

    \                      AND crsyln_1.scrsyln_term_code_eff = crsyln_2.scrsyln_term_code_eff\r

    \                      AND crsyln_1.last_updated = crsyln_2.last_updated\r

    \                  WHERE crsyln_1.scrsyln_long_course_title IS NOT NULL\r

    \              ) scrsyln\r

    \        on course_initials.course_subject = scrsyln.scrsyln_subj_code\r

    \        and course_initials.course_number = scrsyln.scrsyln_crse_numb\r

    \   left join (\r

    \                SELECT stvcipc_1_2.*\r

    \                FROM silver_dev.saturn.stvcipc stvcipc_1_2\r

    \                     INNER JOIN (\r

    \                                  SELECT stvcipc_code, MAX(last_updated) AS last_updated\r

    \                                  FROM silver_dev.saturn.stvcipc\r

    \                                  GROUP BY stvcipc_code\r

    \                                ) stvcipc_2_2\r

    \                            ON  stvcipc_1_2.stvcipc_code = stvcipc_2_2.stvcipc_code\r

    \                            and stvcipc_1_2.last_updated = stvcipc_2_2.last_updated\r

    \             ) stvcipc\r

    \        on scbcrse.scbcrse_cipc_code = stvcipc.stvcipc_code\r

    \    left join (\r

    \                SELECT stvcoll_1_2.*\r

    \                FROM silver_dev.saturn.stvcoll stvcoll_1_2\r

    \                     INNER JOIN (\r

    \                                  SELECT stvcoll_code, MAX(last_updated) AS last_updated\r

    \                                  FROM silver_dev.saturn.stvcoll\r

    \                                  GROUP BY stvcoll_code\r

    \                                ) stvcoll_2_2\r

    \                            ON  stvcoll_1_2.stvcoll_code = stvcoll_2_2.stvcoll_code\r

    \                            and stvcoll_1_2.last_updated = stvcoll_2_2.last_updated\r

    \             ) stvcoll\r

    \        on scbcrse.scbcrse_coll_code = stvcoll.stvcoll_code"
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
name: gold_dev.estudiante.cursos
position:
  x: 600
  y: 232.5
description:
  text: Write data to a specified table in overwrite mode with fast CSV export enabled.
  hash: 4585b5ef
previewCodeHash: 90ed0b0d5f3c7cf0
codegenHash: e556653ac6e0f4e0
updatedAt: 1792076780177
config:
  output_type: table
  catalog: gold_dev
  schema: estudiante
  table_name: cursos
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_4
    input_port: data
    output_port: result
