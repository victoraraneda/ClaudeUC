# Estado Academico - VDP  (Build)

id: source_0
template: source
templateVersion: 3.0.0
name: planes_estudios
position:
  x: 0
  y: 155
description:
  text: Read data from a specified table.
  hash: f91ebdbe
previewCodeHash: 43bdef9377c38ee4
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792087582571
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
name: planes_periodicos
position:
  x: 0
  y: 0
description:
  text: Load data from a table named 'gold_dev.estudiante.planes_periodicos'.
  hash: 38b81d7a
previewCodeHash: 8521f31d4bdc07d5
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792087589734
config:
  table_source:
    tableName: gold_dev.estudiante.planes_periodicos
checkpoint:
  mode: auto
input: []

---
id: source_10
template: source
templateVersion: 3.0.0
name: stvcsts
position:
  x: 0
  y: 1550
description:
  text: Load data from the specified table silver_dev.saturn.stvcsts.
  hash: 880f2876
previewCodeHash: c72bc30afae47278
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792087865937
config:
  table_source:
    tableName: silver_dev.saturn.stvcsts
checkpoint:
  mode: auto
input: []

---
id: source_11
template: source
templateVersion: 3.0.0
name: smbpogn
position:
  x: 0
  y: 1705
description:
  text: Load data from a specified table.
  hash: 830c10ca
previewCodeHash: c970ca366e9b16bf
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792087894118
config:
  table_source:
    tableName: silver_dev.saturn.smbpogn
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: graduaciones
position:
  x: 0
  y: 310
description:
  text: Read data from a specified database table.
  hash: f5760648
previewCodeHash: e9a931204611cfe3
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792087637933
config:
  table_source:
    tableName: gold_dev.estudiante.graduaciones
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
  text: Read from a specified table.
  hash: ca170d8d
previewCodeHash: 006587f6f96011e1
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792087672178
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
name: sorlcur
position:
  x: 0
  y: 620
description:
  text: Get data from a table named silver_dev.saturn.sorlcur.
  hash: b88f920f
previewCodeHash: c606c0940e56e652
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792087689894
config:
  table_source:
    tableName: silver_dev.saturn.sorlcur
checkpoint:
  mode: auto
input: []

---
id: source_5
template: source
templateVersion: 3.0.0
name: sorlfos
position:
  x: 0
  y: 775
description:
  text: Read data from a specified table source.
  hash: 9036bcc0
previewCodeHash: 8f8ca37f09f869b2
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792087713648
config:
  table_source:
    tableName: silver_dev.saturn.sorlfos
checkpoint:
  mode: auto
input: []

---
id: source_6
template: source
templateVersion: 3.0.0
name: sgbstdn
position:
  x: 0
  y: 930
description:
  text: Load data from a specified table.
  hash: e982ee65
previewCodeHash: 2461388ae92fdf68
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792087739911
config:
  table_source:
    tableName: silver_dev.saturn.sgbstdn
checkpoint:
  mode: auto
input: []

---
id: source_7
template: source
templateVersion: 3.0.0
name: r_sorlfos_alumno
position:
  x: 0
  y: 1085
description:
  text: Read data from the specified table.
  hash: f53e9e3a
previewCodeHash: 60172b85b4731391
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792087763758
config:
  table_source:
    tableName: silver_dev.banner_uc.r_sorlfos_alumno
checkpoint:
  mode: auto
input: []

---
id: source_8
template: source
templateVersion: 3.0.0
name: shrdgmr
position:
  x: 0
  y: 1240
description:
  text: Read data from a table named silver_dev.saturn.shrdgmr.
  hash: "8559e000"
previewCodeHash: b430370bb83b3a73
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792087813227
config:
  table_source:
    tableName: silver_dev.saturn.shrdgmr
checkpoint:
  mode: auto
input: []

---
id: source_9
template: source
templateVersion: 3.0.0
name: personas
position:
  x: 0
  y: 1395
description:
  text: Read data from a specified table.
  hash: 778a2e5a
previewCodeHash: cfb00154e2e7cb4c
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792087844071
config:
  table_source:
    tableName: gold_dev.estudiante.personas
checkpoint:
  mode: auto
input: []

---
id: sql_12
template: sql
templateVersion: 1.0.0
name: sql_12
position:
  x: 300
  y: 852.5
description:
  text: Get distinct student academic details with program, admission, status, credits, and graduation info.
  hash: b5d9bc90
previewCodeHash: f4e6e9d42e84d7f7
codegenHash: 93d0fe419523af76
updatedAt: 1792088340360
config:
  query: "SELECT  DISTINCT\r

    \        person.rut,\r

    \        person.dv,\r

    \        person.pidm,\r

    \        new_info_by_term.periodo_academico,\r

    \        new_info_by_term.plan_estudio,\r

    \        student_study_plan_information.id_programa_academico,\r

    \        student_study_plan_information.programa_academico,\r

    \        student_study_plan_information.periodo_admision,\r

    \        student_study_plan_information.id_tipo_admision,\r

    \        student_study_plan_information.tipo_admision,\r

    \        student_study_plan_information.id_major,\r

    \        student_study_plan_information.major,\r

    \        r_sorlfos.tot_credito_inscrip_periodo,\r

    \        r_sorlfos.tot_credito_aprob AS tot_credito_aprobados,\r

    \        CASE\r

    \            WHEN new_info_by_term.periodo_academico = graduated.term_code THEN 'TITULADO'\r

    \            ELSE academicstatus.stvcsts_code\r

    \        END AS id_estado_academico,\r

    \        CASE\r

    \            WHEN new_info_by_term.periodo_academico = graduated.term_code THEN 'Titulado'\r

    \            ELSE academicstatus.stvcsts_desc\r

    \        END AS estado_academico,\r

    \        COALESCE(sorlcurfos.sgbstdn_stst_code, 'IS') AS valido,\r

    \        student_antecede.program_id_antecede as id_programa_antecede,\r

    \        student_antecede.admission_term_id_antecede as periodo_admision_programa_antecede,\r

    \        program_information.program_catalogue_term_id as periodo_catalogo_programa,\r

    \        program_information.required_credits as creditos_requeridos,\r

    \        sorlcurfos.sorlcur_term_code_end AS periodo_academico_sorlfos_fin,\r

    \        sorlcurfos.sorlcur_term_code AS plan_periodo,\r

    \        sorlcurfos.sorlfos_activity_date AS fecha_cambio_situacion,\r

    \        new_info_by_term.periodo_academico AS periodo_academico_info,\r

    \        graduated.term_code AS periodo_graduacion,\r

    \        person.fallecido,\r

    \        term.fecha_inicio,\r

    \        getdate() AS fecha_ultima_ejecucion\r

    \    FROM   (select\r

    \                coalesce(a.pidm, b.pidm) as pidm,\r

    \                coalesce(a.periodo_academico, b.periodo_academico) as periodo_academico,\r

    \                coalesce(a.plan_estudio, b.plan_estudio) as plan_estudio,\r

    \                a.secuencia\r

    \            from   (select\r

    \                        info_by_term.pidm,\r

    \                        info_by_term.periodo_academico,\r

    \                        info_study_plan.plan_estudio,\r

    \                        info_by_term.secuencia,\r

    \                        info_study_plan.id_programa_academico,\r

    \                        info_study_plan.periodo_admision\r

    \                    from gold_dev.estudiante.planes_periodicos info_by_term\r

    \                        inner join gold_dev.estudiante.planes_estudios info_study_plan\r

    \                                on info_by_term.pidm = info_study_plan.pidm\r

    \                                    and info_by_term.plan_estudio = info_study_plan.plan_estudio\r

    \                    ) a\r

    \                full outer join (select\r

    \                                    graduated.pidm,\r

    \                                    graduated.periodo_academico,\r

    \                                    graduated_study_plan.plan_estudio,\r

    \                                    graduated_study_plan.id_programa_academico,\r

    \                                    graduated_study_plan.periodo_admision\r

    \                                from gold_dev.estudiante.graduaciones graduated\r

    \                                inner join gold_dev.estudiante.planes_estudios  graduated_study_plan\r

    \                                    on graduated_study_plan.pidm = graduated.pidm\r

    \                                    and graduated_study_plan.id_programa_academico = graduated.id_programa_academico\r

    \                                    and graduated_study_plan.periodo_admision = graduated.periodo_admision\r

    \                                ) b\r

    \                        on a.pidm = b.pidm\r

    \                            and a.plan_estudio = b.plan_estudio\r

    \                            and a.periodo_academico = b.periodo_academico\r

    \            ) new_info_by_term\r

    \    INNER JOIN gold_dev.estudiante.periodos_academicos term\r

    \           ON new_info_by_term.periodo_academico = term.periodo_academico\r

    \    LEFT JOIN (select *\r

    \                from (SELECT sorlcur_1.*\r

    \                FROM silver_dev.saturn.sorlcur sorlcur_1\r

    \                INNER JOIN (SELECT sorlcur_pidm, sorlcur_seqno, MAX(last_updated) AS last_updated\r

    \                            FROM silver_dev.saturn.sorlcur\r

    \                            GROUP BY sorlcur_pidm, sorlcur_seqno\r

    \                            ) sorlcur_2\r

    \                      ON sorlcur_1.sorlcur_pidm = sorlcur_2.sorlcur_pidm\r

    \                      AND sorlcur_1.sorlcur_seqno = sorlcur_2.sorlcur_seqno\r

    \                      AND sorlcur_1.last_updated = sorlcur_2.last_updated\r

    \                ) sorlcur\r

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

    \                             ) sorlfos\r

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

    \                             ) sgbstdn\r

    \                    on sorlcur.sorlcur_pidm = sgbstdn.sgbstdn_pidm\r

    \                    and sorlcur.sorlcur_term_code = sgbstdn.sgbstdn_term_code_eff\r

    \                where sorlcur_lmod_code = 'LEARNER'\r

    \                ) sorlcurfos\r

    \            ON new_info_by_term.pidm = sorlcurfos.sorlcur_pidm\r

    \            AND new_info_by_term.secuencia = sorlcurfos.sorlcur_seqno\r

    \    LEFT JOIN  \r

    \                (\r

    \                    SELECT r_sorlfos_alumno_1.*\r

    \                    FROM \r

    \                        (\r

    \                            SELECT *, ROW_NUMBER() OVER(PARTITION BY sorlfos_pidm, sorlfos_lcur_seqno ORDER BY last_updated DESC) AS rn\r

    \                            FROM silver_dev.banner_uc.r_sorlfos_alumno\r

    \                        ) r_sorlfos_alumno_1\r

    \                    WHERE r_sorlfos_alumno_1.rn = 1\r

    \                ) r_sorlfos\r

    \            ON r_sorlfos.sorlfos_pidm = sorlcurfos.sorlcur_pidm\r

    \            AND r_sorlfos.sorlfos_lcur_seqno = sorlcurfos.sorlcur_seqno\r

    \    INNER JOIN gold_dev.estudiante.planes_estudios student_study_plan_information\r

    \            ON new_info_by_term.pidm = student_study_plan_information.pidm\r

    \            AND new_info_by_term.plan_estudio = student_study_plan_information.plan_estudio\r

    \    --INNER JOIN (\r

    \    LEFT JOIN (    \r

    \                SELECT DISTINCT\r

    \                    sorlcur.sorlcur_pidm AS pidm,\r

    \                    sorlcur.sorlcur_term_code_admit AS admission_term_id,\r

    \                    sorlcur.sorlcur_program AS academic_program_id,\r

    \                    sorlcur_antecede.sorlcur_term_code_admit AS admission_term_id_antecede,\r

    \                    r_sorlfos_alumno_antecede.sorlcur_program AS program_id_antecede\r

    \                FROM  (\r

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

    \                INNER JOIN  \r

    \                     (\r

    \                        SELECT r_sorlfos_alumno_1.*\r

    \                        FROM silver_dev.banner_uc.r_sorlfos_alumno r_sorlfos_alumno_1\r

    \                        INNER JOIN (SELECT sorlfos_pidm, sorlfos_lcur_seqno, MAX(last_updated) AS last_updated\r

    \                                    FROM silver_dev.banner_uc.r_sorlfos_alumno\r

    \                                    GROUP BY sorlfos_pidm, sorlfos_lcur_seqno\r

    \                                    ) r_sorlfos_alumno_2\r

    \                            ON r_sorlfos_alumno_1.sorlfos_pidm = r_sorlfos_alumno_2.sorlfos_pidm\r

    \                            AND r_sorlfos_alumno_1.sorlfos_lcur_seqno = r_sorlfos_alumno_2.sorlfos_lcur_seqno\r

    \                            AND r_sorlfos_alumno_1.last_updated = r_sorlfos_alumno_2.last_updated\r

    \                      ) r_sorlfos_alumno\r

    \                    ON r_sorlfos_alumno.sorlfos_pidm = sorlcur.sorlcur_pidm\r

    \                    AND r_sorlfos_alumno.sorlfos_lcur_seqno = sorlcur.sorlcur_seqno\r

    \                LEFT JOIN  (SELECT r_sorlfos_alumno_1.*\r

    \                            FROM silver_dev.banner_uc.r_sorlfos_alumno r_sorlfos_alumno_1\r

    \                            INNER JOIN (\r

    \                                        SELECT sorlfos_pidm, sorlfos_lcur_seqno, MAX(last_updated) AS last_updated\r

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

    \                    AND r_sorlfos_alumno_antecede.sorlfos_lcur_seqno = sorlcur_antecede.sorlcur_seqno \r

    \                ) student_antecede\r

    \        ON new_info_by_term.pidm = student_antecede.pidm\r

    \        AND student_study_plan_information.id_programa_academico = student_antecede.academic_program_id\r

    \        AND student_study_plan_information.periodo_admision = student_antecede.admission_term_id\r

    \    LEFT JOIN  (SELECT\r

    \                    distinct_graduated.pidm,\r

    \                    distinct_graduated.academic_program_id,\r

    \                    distinct_graduated.term_code_admit,\r

    \                    shrdgmr.shrdgmr_term_code_sturec AS term_code,\r

    \                    shrdgmr.shrdgmr_grad_date AS graduated_at\r

    \                FROM   (SELECT\r

    \                            shrdgmr.shrdgmr_pidm AS pidm,\r

    \                            sorlcur.sorlcur_program AS academic_program_id,\r

    \                            sorlcur.sorlcur_term_code_admit AS term_code_admit,\r

    \                            MIN(shrdgmr.shrdgmr_seq_no) AS seq_no\r

    \                        FROM    (SELECT shrdgmr_1.*\r

    \                                FROM silver_dev.saturn.shrdgmr shrdgmr_1\r

    \                                INNER JOIN (\r

    \                                            SELECT shrdgmr_pidm, shrdgmr_seq_no, MAX(last_updated) AS last_updated\r

    \                                            FROM silver_dev.saturn.shrdgmr\r

    \                                            GROUP BY shrdgmr_pidm, shrdgmr_seq_no\r

    \                                            ) shrdgmr_2\r

    \                                        ON shrdgmr_1.shrdgmr_pidm = shrdgmr_2.shrdgmr_pidm\r

    \                                        AND shrdgmr_1.shrdgmr_seq_no = shrdgmr_2.shrdgmr_seq_no\r

    \                                        AND shrdgmr_1.last_updated = shrdgmr_2.last_updated\r

    \                                )  shrdgmr\r

    \                        INNER JOIN (\r

    \                                    SELECT sorlcur_1.*\r

    \                                    FROM silver_dev.saturn.sorlcur sorlcur_1\r

    \                                    INNER JOIN (SELECT sorlcur_pidm, sorlcur_seqno, MAX(last_updated) AS last_updated\r

    \                                                FROM silver_dev.saturn.sorlcur\r

    \                                                GROUP BY sorlcur_pidm, sorlcur_seqno\r

    \                                                ) sorlcur_2\r

    \                                        ON sorlcur_1.sorlcur_pidm = sorlcur_2.sorlcur_pidm\r

    \                                        AND sorlcur_1.sorlcur_seqno = sorlcur_2.sorlcur_seqno\r

    \                                        AND sorlcur_1.last_updated = sorlcur_2.last_updated\r

    \                                    ) sorlcur\r

    \                            ON shrdgmr.shrdgmr_pidm = sorlcur.sorlcur_pidm\r

    \                                AND shrdgmr.shrdgmr_seq_no = sorlcur.sorlcur_key_seqno\r

    \                        WHERE\r

    \                            shrdgmr.shrdgmr_degs_code IN ('TD', 'AW')\r

    \                            AND sorlcur.sorlcur_lmod_code = 'OUTCOME'\r

    \                        GROUP BY shrdgmr.shrdgmr_pidm, sorlcur.sorlcur_program, sorlcur.sorlcur_term_code_admit\r

    \                        ) distinct_graduated\r

    \                INNER JOIN (SELECT shrdgmr_1.*\r

    \                            FROM silver_dev.saturn.shrdgmr shrdgmr_1\r

    \                            INNER JOIN (\r

    \                                        SELECT shrdgmr_pidm, shrdgmr_seq_no, MAX(last_updated) AS last_updated\r

    \                                        FROM silver_dev.saturn.shrdgmr\r

    \                                        GROUP BY shrdgmr_pidm, shrdgmr_seq_no\r

    \                                        ) shrdgmr_2\r

    \                                    ON shrdgmr_1.shrdgmr_pidm = shrdgmr_2.shrdgmr_pidm\r

    \                                    AND shrdgmr_1.shrdgmr_seq_no = shrdgmr_2.shrdgmr_seq_no\r

    \                                    AND shrdgmr_1.last_updated = shrdgmr_2.last_updated\r

    \                            ) shrdgmr\r

    \                    ON distinct_graduated.pidm = shrdgmr.shrdgmr_pidm\r

    \                        AND distinct_graduated.seq_no = shrdgmr.shrdgmr_seq_no\r

    \                ) graduated\r

    \        ON new_info_by_term.pidm = graduated.pidm\r

    \        AND student_study_plan_information.id_programa_academico = graduated.academic_program_id\r

    \        AND student_study_plan_information.periodo_admision = graduated.term_code_admit\r

    \    INNER JOIN gold_dev.estudiante.personas person\r

    \        ON new_info_by_term.pidm = person.pidm\r

    \    LEFT JOIN   (\r

    \                select stvcsts_1. *\r

    \                from silver_dev.saturn.stvcsts stvcsts_1\r

    \                     inner join (\r

    \                                select stvcsts_code, MAX(last_updated) as last_updated\r

    \                                from silver_dev.saturn.stvcsts\r

    \                                group by stvcsts_code\r

    \                                ) stvcsts_2\r

    \                            ON  stvcsts_1.stvcsts_code = stvcsts_2.stvcsts_code\r

    \                                AND stvcsts_1.last_updated = stvcsts_2.last_updated\r

    \                ) academicstatus     \r

    \        ON sorlcurfos.sorlfos_csts_code = academicstatus.stvcsts_code\r

    \    LEFT JOIN  (SELECT\r

    \                        info.pidm,\r

    \                        info.id_programa_academico,\r

    \                        smbpogn.smbpogn_term_code_catlg AS program_catalogue_term_id,\r

    \                        smbpogn.smbpogn_req_credits_overall AS required_credits\r

    \                FROM   (SELECT\r

    \                            student_study_plan_information.pidm,\r

    \                            student_study_plan_information.id_programa_academico,\r

    \                            MAX(smbpogn_.smbpogn_request_no) AS max_smbpogn_request\r

    \                        FROM gold_dev.estudiante.planes_estudios student_study_plan_information\r

    \                             INNER JOIN (SELECT smbpogn_1.*\r

    \                                         FROM silver_dev.saturn.smbpogn smbpogn_1\r

    \                                              INNER JOIN   (\r

    \                                                            SELECT smbpogn_pidm, smbpogn_request_no, MAX(last_updated) AS last_updated\r

    \                                                            FROM silver_dev.saturn.smbpogn\r

    \                                                            GROUP BY smbpogn_pidm, smbpogn_request_no\r

    \                                                            )smbpogn_2\r

    \                                                    ON  smbpogn_1.smbpogn_pidm =  smbpogn_2.smbpogn_pidm\r

    \                                                         AND smbpogn_1.smbpogn_request_no =  smbpogn_2.smbpogn_request_no\r

    \                                         )  smbpogn_\r

    \                                    ON student_study_plan_information.pidm = smbpogn_.smbpogn_pidm\r

    \                                        AND student_study_plan_information.id_programa_academico = try_cast(smbpogn_.smbpogn_program AS INT)\r

    \                        GROUP BY student_study_plan_information.pidm, student_study_plan_information.id_programa_academico\r

    \                        ) info\r

    \                INNER JOIN (SELECT smbpogn_1.*\r

    \                            FROM silver_dev.saturn.smbpogn smbpogn_1\r

    \                                 INNER JOIN (\r

    \                                            SELECT smbpogn_pidm, smbpogn_request_no, MAX(last_updated) AS last_updated\r

    \                                            FROM silver_dev.saturn.smbpogn\r

    \                                            GROUP BY smbpogn_pidm, smbpogn_request_no\r

    \                                            ) smbpogn_2\r

    \                                        ON  smbpogn_1.smbpogn_pidm =  smbpogn_2.smbpogn_pidm\r

    \                                            AND smbpogn_1.smbpogn_request_no =  smbpogn_2.smbpogn_request_no\r

    \                            ) smbpogn\r

    \                    ON pidm = smbpogn_pidm\r

    \                    AND id_programa_academico = try_cast(smbpogn_program AS INT)\r

    \                    AND max_smbpogn_request = smbpogn_request_no\r

    \                INNER JOIN gold_dev.estudiante.periodos_academicos term\r

    \                    ON term.periodo_academico = smbpogn_term_code_catlg\r

    \                ) program_information\r

    \        ON student_study_plan_information.id_programa_academico = program_information.id_programa_academico\r

    \        AND  student_study_plan_information.pidm = program_information.pidm\r

    \   /* WHERE\r

    \        (\r

    \            (\r

    \                academicstatus.stvcsts_code IN ('ANULESTUDIOS','AVG','AVG2','AVT','EGRESADO','INPROGRESS','SUSPDISCIPL','SUSPESTCOMPERMA',\r

    \                                         'SUSPESTUDIOS','USPFUERZMAYOR','SUSPSALUD','SUSPSANCACADEM','VIGENTEGRESADO')\r

    \                AND COALESCE(sorlcurfos.sorlcur_term_code_end, '1') != '400020' \r

    \            )\r

    \            OR new_info_by_term.term_id <= sorlcurfos.sorlcur_term_code\r

    \            OR sorlcurfos.sorlcur_term_code IS NULL \r

    \        )\r

    \        AND (\r

    \            graduated.term_code IS NULL\r

    \            OR new_info_by_term.term_id <= graduated.term_code\r

    \        )\r

    \        AND (\r

    \            person.dead_at IS NULL\r

    \            OR term.start_date < person.dead_at\r

    \        ) */"
checkpoint:
  mode: auto
input:
  - node: source_1
    input_port: data
    output_port: data
  - node: source_0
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
  - node: source_8
    input_port: data
    output_port: data
  - node: source_9
    input_port: data
    output_port: data
  - node: source_10
    input_port: data
    output_port: data
  - node: source_11
    input_port: data
    output_port: data

---
id: output_13
template: output
templateVersion: 4.0.0
name: gold_dev.estudiante.estados_academicos
position:
  x: 654.8509356016355
  y: 856.3719348406331
description:
  text: Overwrite or create a table in the specified catalog and schema with the given data.
  hash: b8679e4b
previewCodeHash: c529a879d59a9ea4
codegenHash: e556653ac6e0f4e0
updatedAt: 1792088444865
config:
  output_type: table
  catalog: gold_dev
  schema: estudiante
  table_name: estados_academicos
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_12
    input_port: data
    output_port: result
