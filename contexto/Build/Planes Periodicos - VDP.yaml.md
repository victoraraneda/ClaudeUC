# Planes Periodicos - VDP  (Build)

id: source_0
template: source
templateVersion: 3.0.0
name: planes_estudios
position:
  x: 0
  y: 0
description:
  text: Read data from a table named gold_dev.estudiante.planes_estudios.
  hash: f91ebdbe
previewCodeHash: 43bdef9377c38ee4
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792072834449
config:
  table_source:
    tableName: gold_dev.estudiante.planes_estudios
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: r_sorlfos_alumno
position:
  x: 0
  y: 155
description:
  text: Load data from a specified data table.
  hash: 960cf541
previewCodeHash: 83348eedf47915fb
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792072908325
config:
  table_source:
    tableName: silver_dev.banner_uc.r_sorlfos_alumno
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: sorlcur
position:
  x: 0
  y: 465
description:
  text: Read data from a specified table.
  hash: 222e05f3
previewCodeHash: 4fe1bf0ddda6e66e
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792072950022
config:
  table_source:
    tableName: silver_dev.saturn.sorlcur
checkpoint:
  mode: auto
input: []

---
id: source_3
template: source
templateVersion: 3.0.0
name: sorlfos
position:
  x: 0
  y: 620
description:
  text: Read data from a specified table.
  hash: 21876b94
previewCodeHash: a099f670b0947aa5
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792073038574
config:
  table_source:
    tableName: silver_dev.saturn.sorlfos
checkpoint:
  mode: auto
input: []

---
id: source_4
template: source
templateVersion: 3.0.0
name: sgbstdn
position:
  x: 0
  y: 775
description:
  text: Read data from a specified table.
  hash: 80226bf9
previewCodeHash: 3bf1d29f39965fff
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792073098459
config:
  table_source:
    tableName: silver_dev.saturn.sgbstdn
checkpoint:
  mode: auto
input: []

---
id: source_5
template: source
templateVersion: 3.0.0
name: periodos_academicos
position:
  x: 0
  y: 930
description:
  text: Load data from the specified academic periods table.
  hash: 561dd519
previewCodeHash: dfed599a4cfc5b3b
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792074743478
config:
  table_source:
    tableName: gold_dev.estudiante.periodos_academicos
checkpoint:
  mode: auto
input: []

---
id: source_6
template: source
templateVersion: 3.0.0
name: shrtckn
position:
  x: 0
  y: 1085
description:
  text: Read data from the table silver_dev.saturn.shrtckn.
  hash: 3a2c94df
previewCodeHash: 3a1dc904cf093190
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792074769891
config:
  table_source:
    tableName: silver_dev.saturn.shrtckn
checkpoint:
  mode: auto
input: []

---
id: source_7
template: source
templateVersion: 3.0.0
name: sfrstcr
position:
  x: 0
  y: 1240
description:
  text: Read data from a specified table.
  hash: 2004e45f
previewCodeHash: 1cdbc3905aa1570a
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792074796095
config:
  table_source:
    tableName: silver_dev.saturn.sfrstcr
checkpoint:
  mode: auto
input: []

---
id: source_8
template: source
templateVersion: 3.0.0
name: spriden
position:
  x: 0
  y: 310
description:
  text: "Read data from a specified source: a file path, a table, or a managed cloud service, and return it as a table."
  hash: 8e40016f
previewCodeHash: ba98d0e4e40359c2
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792074822852
config:
  table_source:
    tableName: silver_dev.saturn.spriden
checkpoint:
  mode: auto
input: []

---
id: sql_9
template: sql
templateVersion: 1.0.0
name: creacion_tabla
position:
  x: 300
  y: 775
description:
  text: Retrieve students' academic plans and their histories with periodic term details and IDs.
  hash: 4037c5fa
previewCodeHash: ebbcdd1a3ac99a9b
codegenHash: 93d0fe419523af76
updatedAt: 1792075370497
previewMode: full
config:
  query: "WITH plan_de_estudios_general AS \r

    (\r

    \    SELECT\r

    \        student_antecede.pidm,\r

    \        banner_study_plan.id_plan_estudios AS plan_estudio,\r

    \        banner_study_plan_antecede.id_plan_estudios AS plan_estudio_antecede,\r

    \        banner_study_plan.id_programa_academico,\r

    \        banner_study_plan.programa_academico,\r

    \        banner_study_plan.periodo_admision,\r

    \        banner_study_plan.id_tipo_admision,\r

    \        banner_study_plan.tipo_admision,\r

    \        banner_study_plan.id_major,\r

    \        banner_study_plan.major\r

    \    FROM gold_dev.estudiante.planes_estudios banner_study_plan\r

    \        LEFT JOIN \r

    \              (SELECT DISTINCT\r

    \                    r_sorlfos_alumno.sorlfos_pidm AS pidm,\r

    \                    sorlcur.sorlcur_term_code_admit AS admission_term_id,\r

    \                    r_sorlfos_alumno.sorlcur_program AS academic_program_id,\r

    \                    sorlcur_antecede.sorlcur_term_code_admit AS admission_term_id_antecede,\r

    \                    r_sorlfos_alumno_antecede.sorlcur_program AS program_id_antecede\r

    \                FROM   (\r

    \                        SELECT r_sorlfos_alumno_1.*\r

    \                        FROM silver_dev.banner_uc.r_sorlfos_alumno r_sorlfos_alumno_1\r

    \                        INNER JOIN (SELECT sorlfos_pidm, sorlfos_lcur_seqno, MAX(last_updated) AS last_updated\r

    \                                    FROM silver_dev.banner_uc.r_sorlfos_alumno\r

    \                                    GROUP BY sorlfos_pidm, sorlfos_lcur_seqno\r

    \                                    ) r_sorlfos_alumno_2\r

    \                            ON r_sorlfos_alumno_1.sorlfos_pidm = r_sorlfos_alumno_2.sorlfos_pidm\r

    \                            AND r_sorlfos_alumno_1.sorlfos_lcur_seqno = r_sorlfos_alumno_2.sorlfos_lcur_seqno\r

    \                            AND r_sorlfos_alumno_1.last_updated = r_sorlfos_alumno_2.last_updated\r

    \                        ) r_sorlfos_alumno\r

    \                LEFT JOIN  (\r

    \                            SELECT sorlcur_1.*\r

    \                            FROM silver_dev.saturn.sorlcur sorlcur_1\r

    \                            INNER JOIN (SELECT sorlcur_pidm, sorlcur_seqno, MAX(last_updated) AS last_updated\r

    \                                        FROM silver_dev.saturn.sorlcur\r

    \                                        GROUP BY sorlcur_pidm, sorlcur_seqno\r

    \                                        ) sorlcur_2\r

    \                                ON sorlcur_1.sorlcur_pidm = sorlcur_2.sorlcur_pidm\r

    \                                AND sorlcur_1.sorlcur_seqno = sorlcur_2.sorlcur_seqno\r

    \                                AND sorlcur_1.last_updated = sorlcur_2.last_updated\r

    \                            ) sorlcur\r

    \                    ON r_sorlfos_alumno.sorlfos_pidm = sorlcur.sorlcur_pidm\r

    \                    AND (r_sorlfos_alumno.sorlfos_lcur_seqno = sorlcur.sorlcur_seqno OR r_sorlfos_alumno.sorlcur_program = sorlcur.sorlcur_program)\r

    \                LEFT JOIN  (SELECT r_sorlfos_alumno_1.*\r

    \                            FROM silver_dev.banner_uc.r_sorlfos_alumno r_sorlfos_alumno_1\r

    \                            INNER JOIN (SELECT sorlfos_pidm, sorlfos_lcur_seqno, MAX(last_updated) AS last_updated\r

    \                                        FROM silver_dev.banner_uc.r_sorlfos_alumno\r

    \                                        GROUP BY sorlfos_pidm, sorlfos_lcur_seqno\r

    \                                        ) r_sorlfos_alumno_2\r

    \                                ON r_sorlfos_alumno_1.sorlfos_pidm = r_sorlfos_alumno_2.sorlfos_pidm\r

    \                                AND r_sorlfos_alumno_1.sorlfos_lcur_seqno = r_sorlfos_alumno_2.sorlfos_lcur_seqno\r

    \                                AND r_sorlfos_alumno_1.last_updated = r_sorlfos_alumno_2.last_updated\r

    \                            ) r_sorlfos_alumno_antecede\r

    \                    ON r_sorlfos_alumno.cod_alumno_antecede = r_sorlfos_alumno_antecede.cod_alumno\r

    \                LEFT JOIN  (\r

    \                            SELECT sorlcur_1.*\r

    \                            FROM silver_dev.saturn.sorlcur sorlcur_1\r

    \                            INNER JOIN (SELECT sorlcur_pidm, sorlcur_seqno, MAX(last_updated) AS last_updated\r

    \                                        FROM silver_dev.saturn.sorlcur\r

    \                                        GROUP BY sorlcur_pidm, sorlcur_seqno\r

    \                                        ) sorlcur_2\r

    \                                ON sorlcur_1.sorlcur_pidm = sorlcur_2.sorlcur_pidm\r

    \                                AND sorlcur_1.sorlcur_seqno = sorlcur_2.sorlcur_seqno\r

    \                                AND sorlcur_1.last_updated = sorlcur_2.last_updated\r

    \                            ) sorlcur_antecede\r

    \                    ON r_sorlfos_alumno_antecede.sorlfos_pidm = sorlcur_antecede.sorlcur_pidm\r

    \                    AND r_sorlfos_alumno_antecede.sorlfos_lcur_seqno = sorlcur_antecede.sorlcur_seqno\r

    \                ) student_antecede\r

    \        ON student_antecede.pidm = banner_study_plan.pidm\r

    \        AND student_antecede.academic_program_id = banner_study_plan.id_programa_academico\r

    \        AND student_antecede.admission_term_id = banner_study_plan.periodo_admision\r

    \    LEFT JOIN gold_dev.estudiante.planes_estudios banner_study_plan_antecede\r

    \        ON student_antecede.pidm = banner_study_plan_antecede.pidm\r

    \        AND student_antecede.program_id_antecede = banner_study_plan_antecede.id_programa_academico\r

    \        AND student_antecede.admission_term_id_antecede = banner_study_plan_antecede.periodo_admision\r

    )\r

    ,\r

    plan_de_estudios_recursivo AS\r

    (\r

    select study_plan.pidm\r

    \       , study_plan.plan_estudio\r

    \       , study_plan.plan_estudio_antecede\r

    \       , study_plan.id_programa_academico\r

    \       , study_plan.programa_academico\r

    \       , study_plan.periodo_admision\r

    \       , study_plan.id_tipo_admision\r

    \       , study_plan.tipo_admision\r

    \       , study_plan.id_major\r

    \       , study_plan.major\r

    from plan_de_estudios_general study_plan \r

    \    \r

    union all\r

    \    \r

    select study_plan.pidm\r

    \       , study_plan.plan_estudio\r

    \       , study_plan.plan_estudio_antecede\r

    \       , study_plan.id_programa_academico\r

    \       , study_plan.programa_academico\r

    \       , study_plan.periodo_admision\r

    \       , study_plan.id_tipo_admision\r

    \       , study_plan.tipo_admision\r

    \       , study_plan.id_major\r

    \       , study_plan.major\r

    from plan_de_estudios_general study_plan\r

    \     join (\r

    \           select study_plan.pidm\r

    \                  , study_plan.plan_estudio\r

    \                  , study_plan.plan_estudio_antecede\r

    \           from plan_de_estudios_general study_plan\r

    \    \r

    \           union all\r

    \    \r

    \           select study_plan.pidm\r

    \                  , study_plan.plan_estudio\r

    \                  , study_plan.plan_estudio_antecede\r

    \           from plan_de_estudios_general study_plan\r

    \                join plan_de_estudios_general recursive_study_plan\r

    \                on recursive_study_plan.pidm = study_plan.pidm\r

    \                      and recursive_study_plan.plan_estudio_antecede = study_plan.plan_estudio\r

    \            ) recursive_study_plan\r

    \        on recursive_study_plan.pidm = study_plan.pidm\r

    \          and recursive_study_plan.plan_estudio_antecede = study_plan.plan_estudio\r

    )\r

    , plan_periodico AS (\r

    SELECT \r

    \        sorlcurfos.sorlcur_pidm AS pidm,\r

    \        term.periodo_academico,\r

    \        sorlcurfos.sorlcur_key_seqno AS plan_estudio,\r

    \        MAX(CAST(sorlcurfos.sorlcur_seqno AS INT)) AS secuencia\r

    \    FROM    (select *\r

    \            from   (SELECT sorlcur_1.*\r

    \                    FROM silver_dev.saturn.sorlcur sorlcur_1\r

    \                    INNER JOIN (SELECT sorlcur_pidm, sorlcur_seqno, MAX(last_updated) AS last_updated\r

    \                                FROM silver_dev.saturn.sorlcur\r

    \                                GROUP BY sorlcur_pidm, sorlcur_seqno\r

    \                                ) sorlcur_2\r

    \                        ON sorlcur_1.sorlcur_pidm = sorlcur_2.sorlcur_pidm\r

    \                        AND sorlcur_1.sorlcur_seqno = sorlcur_2.sorlcur_seqno\r

    \                        AND sorlcur_1.last_updated = sorlcur_2.last_updated\r

    \                    ) sorlcur\r

    \                inner join (SELECT sorlfos_1.*\r

    \                            FROM silver_dev.saturn.sorlfos sorlfos_1\r

    \                            INNER JOIN (SELECT sorlfos_pidm, sorlfos_lcur_seqno, sorlfos_seqno, MAX(last_updated) AS last_updated\r

    \                                        FROM silver_dev.saturn.sorlfos\r

    \                                        GROUP BY sorlfos_pidm, sorlfos_lcur_seqno, sorlfos_seqno\r

    \                                        ) sorlfos_2\r

    \                                  ON sorlfos_1.sorlfos_pidm = sorlfos_2.sorlfos_pidm\r

    \                                  AND sorlfos_1.sorlfos_lcur_seqno = sorlfos_2.sorlfos_lcur_seqno\r

    \                                  AND sorlfos_1.sorlfos_seqno = sorlfos_2.sorlfos_seqno\r

    \                                  AND sorlfos_1.last_updated = sorlfos_2.last_updated\r

    \                            ) sorlfos\r

    \                        on sorlcur.sorlcur_pidm = sorlfos.sorlfos_pidm\r

    \                        and sorlcur.sorlcur_seqno = sorlfos.sorlfos_lcur_seqno\r

    \                        and sorlfos.sorlfos_csts_code != 'CHANGED'\r

    \                        and sorlfos.sorlfos_lfst_code = 'MAJOR'\r

    \                inner join (SELECT sgbstdn_1.*\r

    \                            FROM silver_dev.saturn.sgbstdn sgbstdn_1\r

    \                            INNER JOIN (SELECT sgbstdn_pidm, sgbstdn_term_code_eff, MAX(last_updated) AS last_updated\r

    \                                        FROM silver_dev.saturn.sgbstdn\r

    \                                        GROUP BY sgbstdn_pidm, sgbstdn_term_code_eff\r

    \                                        ) sgbstdn_2\r

    \                                  ON sgbstdn_1.sgbstdn_pidm = sgbstdn_2.sgbstdn_pidm\r

    \                                  AND sgbstdn_1.sgbstdn_term_code_eff = sgbstdn_2.sgbstdn_term_code_eff\r

    \                                  AND sgbstdn_1.last_updated = sgbstdn_2.last_updated\r

    \                            ) sgbstdn\r

    \                    on sorlcur.sorlcur_pidm = sgbstdn.sgbstdn_pidm\r

    \                    and sorlcur.sorlcur_term_code = sgbstdn.sgbstdn_term_code_eff\r

    \                where sorlcur_lmod_code = 'LEARNER'\r

    \            ) sorlcurfos\r

    \    INNER JOIN gold_dev.estudiante.periodos_academicos current_term\r

    \        ON current_term.periodo_actual = 1\r

    \    INNER JOIN gold_dev.estudiante.periodos_academicos term\r

    \        ON sorlcurfos.sorlcur_term_code <= term.periodo_academico AND term.semestre != 24 AND term.periodo_academico <= current_term.periodo_academico\r

    \    LEFT JOIN (SELECT DISTINCT\r

    \                  shrtckn_pidm AS pidm,\r

    \                  all_study_plan.plan_estudio,\r

    \                  shrtckn_term_code AS term_code_id\r

    \              FROM (\r

    \                    SELECT shrtckn_1.*\r

    \                    FROM silver_dev.saturn.shrtckn shrtckn_1\r

    \                        inner join (\r

    \                                    SELECT shrtckn_pidm, shrtckn_term_code, shrtckn_crn, MAX(last_updated) AS last_updated\r

    \                                    FROM silver_dev.saturn.shrtckn\r

    \                                    GROUP BY shrtckn_pidm, shrtckn_term_code, shrtckn_crn\r

    \                                    ) shrtckn_2\r

    \                                on  shrtckn_1.shrtckn_pidm = shrtckn_2.shrtckn_pidm\r

    \                                  and shrtckn_1.shrtckn_term_code = shrtckn_2.shrtckn_term_code\r

    \                                  and shrtckn_1.shrtckn_crn = shrtckn_2.shrtckn_crn\r

    \                                  and shrtckn_1.last_updated = shrtckn_2.last_updated\r

    \                    ) shrtckn\r

    \              INNER JOIN (SELECT DISTINCT\r

    \                              pidm,\r

    \                              plan_estudio,\r

    \                              COALESCE(plan_estudio_antecede, plan_estudio) AS plan_estudio_antecede\r

    \                          FROM plan_de_estudios_recursivo study_plan\r

    \                          ) all_study_plan\r

    \                  ON shrtckn.shrtckn_pidm = all_study_plan.pidm\r

    \                    AND shrtckn.shrtckn_stsp_key_sequence = all_study_plan.plan_estudio_antecede\r

    \              ) shrtckn\r

    \        ON sorlcurfos.sorlcur_pidm = shrtckn.pidm\r

    \        AND term.periodo_academico = shrtckn.term_code_id\r

    \        AND sorlcurfos.sorlcur_key_seqno = shrtckn.plan_estudio\r

    \    LEFT JOIN  (SELECT DISTINCT\r

    \                       sfrstcr_pidm AS pidm,\r

    \                       all_study_plan.plan_estudio,\r

    \                       sfrstcr_term_code AS term_code_id\r

    \                FROM   (\r

    \                        SELECT sfrstcr_1.*\r

    \                    FROM silver_dev.saturn.sfrstcr sfrstcr_1\r

    \                        inner join (\r

    \                                    SELECT sfrstcr_term_code, sfrstcr_pidm, sfrstcr_crn, MAX(last_updated) AS last_updated\r

    \                                    FROM silver_dev.saturn.sfrstcr\r

    \                                    GROUP BY sfrstcr_term_code, sfrstcr_pidm, sfrstcr_crn\r

    \                                    ) sfrstcr_2\r

    \                                on  sfrstcr_1.sfrstcr_pidm = sfrstcr_2.sfrstcr_pidm\r

    \                                  and sfrstcr_1.sfrstcr_term_code = sfrstcr_2.sfrstcr_term_code\r

    \                                  and sfrstcr_1.sfrstcr_crn = sfrstcr_2.sfrstcr_crn\r

    \                                  and sfrstcr_1.last_updated = sfrstcr_2.last_updated\r

    \                        ) sfrstcr_\r

    \                            INNER JOIN plan_de_estudios_recursivo all_study_plan\r

    \                                ON sfrstcr_.sfrstcr_pidm = all_study_plan.pidm\r

    \                                    AND sfrstcr_.sfrstcr_stsp_key_sequence = all_study_plan.plan_estudio_antecede\r

    \                ) sfrstcr\r

    \        ON sorlcurfos.sorlcur_pidm = sfrstcr.pidm\r

    \        AND term.periodo_academico = sfrstcr.term_code_id\r

    \        AND sorlcurfos.sorlcur_key_seqno = sfrstcr.plan_estudio\r

    \    WHERE\r

    \        sorlcurfos.sorlcur_term_code = term.periodo_academico\r

    \        OR\r

    \        sfrstcr.pidm is not null\r

    \        OR\r

    \        shrtckn.pidm is not null\r

    \    GROUP BY\r

    \        sorlcurfos.sorlcur_pidm,\r

    \        term.periodo_academico,\r

    \        sorlcurfos.sorlcur_key_seqno\r

    )\r

    \r

    SELECT pidm,\r

    \       substr(spriden.spriden_id,1, length(spriden.spriden_id)-1) AS rut_estudiante,\r

    \       periodo_academico,\r

    \       plan_estudio AS id_plan_estudios,\r

    \       secuencia,\r

    \       getdate() AS fecha_ultima_ejecucion\r

    FROM plan_periodico per\r

    LEFT JOIN silver_dev.saturn.spriden spriden\r

    \         ON   per.pidm = spriden.spriden_pidm"
checkpoint:
  mode: auto
input:
  - node: source_8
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
  - node: source_7
    input_port: data
    output_port: data

---
id: select_11
template: transform
templateVersion: 3.0.0
name: select_11
position:
  x: 600
  y: 775
codegenHash: 1a3c17c6f2a1f062
updatedAt: 1793020759462
config:
  mode: passthrough
  edits: []
  ordered: []
checkpoint:
  mode: auto
input:
  - node: sql_9
    input_port: data
    output_port: result

---
id: output_10
template: output
templateVersion: 4.0.0
name: gold_dev.estudiante.planes_periodicos
position:
  x: 900
  y: 775
description:
  text: Write data to a table named 'planes_periodicos' in the 'gold_dev.estudiante' catalog and schema, replacing any existing data.
  hash: f9d1f074
codegenHash: 3ffb65aedbea9b19
updatedAt: 1792075396528
config:
  output_type: table
  catalog: gold_dev
  schema: estudiante
  table_name: planes_periodicos
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: select_11
    input_port: data
    output_port: transformed_data
