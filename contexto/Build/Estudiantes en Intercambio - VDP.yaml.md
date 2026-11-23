# Estudiantes en Intercambio - VDP  (Build)

id: source_0
template: source
templateVersion: 3.0.0
name: sgbstdn
position:
  x: 0
  y: 0
description:
  text: Load data from a specified table.
  hash: 6700953c
previewCodeHash: 85770c4ff7258bac
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793731442772
config:
  table_source:
    tableName: silver_dev.saturn.sgbstdn
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: personas
position:
  x: 0
  y: 155
description:
  text: Read data from a specified table.
  hash: a07c94d8
previewCodeHash: 6ee51bb4d177d8fb
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793731484383
config:
  table_source:
    tableName: gold_dev.estudiante.personas
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: r_sorlfos_alumno
position:
  x: 0
  y: 310
description:
  text: Retrieve all data from the table silver_dev.banner_uc.r_sorlfos_alumno.
  hash: 9e02ccbd
previewCodeHash: 47551fe209243318
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793731495235
config:
  table_source:
    tableName: silver_dev.banner_uc.r_sorlfos_alumno
checkpoint:
  mode: auto
input: []

---
id: source_3
template: source
templateVersion: 3.0.0
name: periodos_academicos
position:
  x: 0
  y: 465
description:
  text: "Read data from a configured source: a file, a table, or a managed cloud provider file, returning it as a table."
  hash: ca170d8d
previewCodeHash: 006587f6f96011e1
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793731523055
config:
  table_source:
    tableName: gold_dev.estudiante.periodos_academicos
checkpoint:
  mode: auto
input: []

---
id: source_4
template: source
templateVersion: 3.0.0
name: sgbuser
position:
  x: 0
  y: 620
description:
  text: Read data from a configured table source.
  hash: 63bb02d2
previewCodeHash: ac27bfb846af680d
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793731544036
config:
  table_source:
    tableName: silver_dev.saturn.sgbuser
checkpoint:
  mode: auto
input: []

---
id: source_5
template: source
templateVersion: 3.0.0
name: stvsude
position:
  x: 0
  y: 775
description:
  text: Read data from a table named silver_dev.saturn.stvsude.
  hash: 7bf999d4
previewCodeHash: 63f5370f5bcca573
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793731574182
config:
  table_source:
    tableName: silver_dev.saturn.stvsude
checkpoint:
  mode: auto
input: []

---
id: source_6
template: source
templateVersion: 3.0.0
name: stvrate
position:
  x: 0
  y: 930
description:
  text: Retrieve data from a specified table.
  hash: bdaf4a51
previewCodeHash: 871f2657585e5908
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793731631427
config:
  table_source:
    tableName: silver_dev.saturn.stvrate
checkpoint:
  mode: auto
input: []

---
id: sql_7
template: sql
templateVersion: 1.0.0
name: construccion_tabla
position:
  x: 443.2859390260092
  y: 484.9342299883381
description:
  text: Get distinct student exchange program details with the latest data and execution date.
  hash: f6e2c7c6
previewCodeHash: 5217169c49a7f81f
codegenHash: 93d0fe419523af76
updatedAt: 1793732334459
previewMode: full
config:
  query: "SELECT  DISTINCT\r

    \        student.rut AS rut,\r

    \        person.pidm,\r

    \        term.periodo_academico AS periodo_academico,\r

    \        sgbstdn.sgbstdn_rate_code AS id_programa_intercambio,\r

    \        exchange_program.name AS programa_intercambio,\r

    \        institution.institution_id AS id_institucion,\r

    \        getdate() AS fecha_ultima_ejecucion\r

    \    FROM (SELECT sgbstdn_1.*\r

    \          FROM sgbstdn sgbstdn_1\r

    \               INNER JOIN (SELECT sgbstdn_pidm, sgbstdn_term_code_eff, MAX(last_updated) AS last_updated\r

    \                           FROM sgbstdn\r

    \                           GROUP BY sgbstdn_pidm, sgbstdn_term_code_eff\r

    \                          ) sgbstdn_2\r

    \                      ON sgbstdn_1.sgbstdn_pidm = sgbstdn_2.sgbstdn_pidm\r

    \                      AND sgbstdn_1.sgbstdn_term_code_eff = sgbstdn_2.sgbstdn_term_code_eff\r

    \                      AND sgbstdn_1.last_updated = sgbstdn_2.last_updated\r

    \          ) sgbstdn\r

    \    INNER JOIN gold_dev.estudiante.personas person\r

    \        ON sgbstdn.sgbstdn_pidm = person.pidm\r

    \    INNER JOIN (SELECT DISTINCT person.rut_estudiante AS rut\r

    \                FROM gold_dev.estudiante.personas person\r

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

    \                        ) r_sorlfos_alumno\r

    \                    ON r_sorlfos_alumno.sorlfos_pidm = person.pidm) student\r

    \        ON person.rut_estudiante = student.rut\r

    \    INNER JOIN gold_dev.estudiante.periodos_academicos term\r

    \        ON cast(sgbstdn.sgbstdn_term_code_eff AS int) = term.periodo_academico\r

    \    LEFT JOIN ( SELECT sgbuser_1.*\r

    \                FROM sgbuser sgbuser_1\r

    \                     INNER JOIN (\r

    \                                  SELECT sgbuser_pidm, sgbuser_term_code, max(last_updated) AS last_updated\r

    \                                  FROM sgbuser\r

    \                                  group by sgbuser_pidm, sgbuser_term_code\r

    \                                ) sgbuser_2\r

    \                            ON  sgbuser_1.sgbuser_pidm = sgbuser_2.sgbuser_pidm\r

    \                            AND sgbuser_1.sgbuser_term_code = sgbuser_2.sgbuser_term_code\r

    \                            AND sgbuser_1.last_updated = sgbuser_2.last_updated\r

    \              ) sgbuser\r

    \        ON person.pidm = sgbuser.sgbuser_pidm\r

    \        AND sgbstdn.sgbstdn_term_code_eff = sgbuser.sgbuser_term_code\r

    \    INNER JOIN (\r

    \                SELECT  stvsude_1.stvsude_code AS institution_id,\r

    \                        stvsude_1.stvsude_desc AS name\r

    \                FROM stvsude stvsude_1\r

    \                INNER JOIN (SELECT  stvsude_code AS institution_id,\r

    \                                    stvsude_desc AS name,\r

    \                                    max(last_updated) AS last_updated\r

    \                            FROM stvsude\r

    \                            GROUP BY stvsude_code, stvsude_desc\r

    \                            ) stvsude_2\r

    \                        ON stvsude_1.stvsude_code = stvsude_2.institution_id\r

    \                        AND stvsude_1.stvsude_desc = stvsude_2.name\r

    \                        AND stvsude_1.last_updated = stvsude_2.last_updated\r

    \                ) institution\r

    \        ON sgbuser.sgbuser_sude_code = institution.institution_id\r

    \    INNER JOIN (SELECT stvrate_1.stvrate_code AS exchange_program_id,\r

    \                       stvrate_1.stvrate_desc AS name\r

    \                FROM stvrate stvrate_1\r

    \                INNER JOIN (\r

    \                            SELECT stvrate_code, max(last_updated) AS last_updated\r

    \                            FROM stvrate\r

    \                            GROUP BY stvrate_code\r

    \                            ) stvrate_2\r

    \                        ON stvrate_1.stvrate_code = stvrate_2.stvrate_code\r

    \                        AND stvrate_1.last_updated = stvrate_2.last_updated\r

    \                WHERE stvrate_1.stvrate_code in ('ARRES', 'DOGRA', 'DOTIT', 'IACAD', 'INVES', 'PASAN')\r

    \                ) exchange_program\r

    \        ON sgbstdn_rate_code = exchange_program.exchange_program_id"
checkpoint:
  mode: auto
input:
  - node: source_6
    input_port: data
    output_port: data
  - node: source_5
    input_port: data
    output_port: data
  - node: source_4
    input_port: data
    output_port: data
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
id: output_8
template: output
templateVersion: 4.0.0
name: gold_dev.estudiante.estudiantes_en_intercambio
position:
  x: 722.4687450946594
  y: 486.8420637266355
description:
  text: Save data to a specified table in overwrite mode with fast CSV optimization.
  hash: e2356496
previewCodeHash: 5b298df2c08efa34
codegenHash: 3ffb65aedbea9b19
updatedAt: 1793732403174
config:
  output_type: table
  catalog: gold_dev
  schema: estudiante
  table_name: estudiantes_en_intercambio
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_7
    input_port: data
    output_port: result
