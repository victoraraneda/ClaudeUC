# Planes de Estudios - VDP  (Build)

id: source_a1b2c3d4
template: source
templateVersion: 3.0.0
name: sorlcur
position:
  x: 0
  y: 0
description:
  text: Read data from the silver_dev.saturn.sorlcur table.
  hash: cbfbcbcc
previewCodeHash: cabbe8843eb05ea3
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792002112955
config:
  table_source:
    tableName: silver_dev.saturn.sorlcur
input: []

---
id: source_b2c3d4e5
template: source
templateVersion: 3.0.0
name: sorlfos
position:
  x: 0
  y: 145
description:
  text: Read data from a table source named silver_dev.saturn.sorlfos.
  hash: 2c8cf20d
previewCodeHash: 7ce14b88d59a3ef4
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792002112956
config:
  table_source:
    tableName: silver_dev.saturn.sorlfos
input: []

---
id: source_c3d4e5f6
template: source
templateVersion: 3.0.0
name: govsdav
position:
  x: 0
  y: 290
description:
  text: Read all data from table silver_dev.baninst1.govsdav.
  hash: 97e2680d
previewCodeHash: 0dc00e875f356470
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792002112956
config:
  table_source:
    tableName: silver_dev.baninst1.govsdav
input: []

---
id: source_d4e5f6a7
template: source
templateVersion: 3.0.0
name: stvadmt
position:
  x: 0
  y: 435
description:
  text: Load data from the table silver_dev.saturn.stvadmt.
  hash: cb048ccf
previewCodeHash: d2ec545ddc00d462
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792002112956
config:
  table_source:
    tableName: silver_dev.saturn.stvadmt
input: []

---
id: source_e5f6a7b8
template: source
templateVersion: 3.0.0
name: spriden
position:
  x: 0
  y: 580
description:
  text: Read data from the specified table.
  hash: 82b28db4
previewCodeHash: 8304186f5184a78d
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792002112956
config:
  table_source:
    tableName: silver_dev.saturn.spriden
input: []

---
id: sql_f6a7b8c9
template: sql
templateVersion: 1.0.0
name: Student study plan
position:
  x: 260
  y: 290
description:
  text: Get latest student study plans and related academic information with admission type and major details.
  hash: 45cae8c5
previewCodeHash: 81634cde40e6da58
codegenHash: 93d0fe419523af76
updatedAt: 1793732778347
previewMode: full
config:
  query: |-
    select
            student_study_plan.pidm,
            substr(spriden.spriden_id,1, length(spriden.spriden_id)-1) as rut,
            student_study_plan.study_plan as plan_estudio,
            student_study_plan.sorlcur_program as id_programa_academico,
            govsdav_nom_programa.govsdav_value_as_char as programa_academico,
            student_study_plan.sorlcur_term_code_admit as periodo_admision,
            sorlcurfos.sorlcur_admt_code as id_tipo_admision,
            stvadmt.stvadmt_desc as tipo_admision,
            sorlcurfos.sorlfos_majr_code as id_major,
            govsdav_mas.GOVSDAV_VALUE_AS_CHAR as major,
            getdate() as fecha_ultima_ejecucion
        from (select
                  sorlcur.sorlcur_pidm as pidm,
                  sorlcur.sorlcur_key_seqno as study_plan,
                  sorlcur.sorlcur_program,
                  sorlcur.sorlcur_term_code_admit,
                  max(sorlcur_seqno) as seq_no
              from (SELECT sorlcur_1.*
                    FROM sorlcur sorlcur_1
                    INNER JOIN (SELECT sorlcur_pidm, sorlcur_seqno, MAX(last_updated) AS last_updated
                                FROM sorlcur
                                GROUP BY sorlcur_pidm, sorlcur_seqno
                                ) sorlcur_2
                          ON sorlcur_1.sorlcur_pidm = sorlcur_2.sorlcur_pidm
                          AND sorlcur_1.sorlcur_seqno = sorlcur_2.sorlcur_seqno
                          AND sorlcur_1.last_updated = sorlcur_2.last_updated
                    ) sorlcur
              where sorlcur.sorlcur_lmod_code = 'LEARNER'
              group by sorlcur.sorlcur_pidm, sorlcur_key_seqno, sorlcur.sorlcur_program, sorlcur.sorlcur_term_code_admit
              ) student_study_plan
        inner join (select *
                    from (SELECT sorlcur_1.*
                            FROM sorlcur sorlcur_1
                            INNER JOIN (SELECT sorlcur_pidm, sorlcur_seqno, MAX(last_updated) AS last_updated
                                        FROM sorlcur
                                        GROUP BY sorlcur_pidm, sorlcur_seqno
                                        ) sorlcur_2
                                  ON sorlcur_1.sorlcur_pidm = sorlcur_2.sorlcur_pidm
                                  AND sorlcur_1.sorlcur_seqno = sorlcur_2.sorlcur_seqno
                                  AND sorlcur_1.last_updated = sorlcur_2.last_updated
                            ) sorlcur
                    inner join (SELECT sorlfos_1.*
                                FROM sorlfos sorlfos_1
                                INNER JOIN (SELECT sorlfos_pidm, sorlfos_lcur_seqno, sorlfos_seqno, MAX(last_updated) AS last_updated
                                            FROM sorlfos
                                            GROUP BY sorlfos_pidm, sorlfos_lcur_seqno, sorlfos_seqno
                                            ) sorlfos_2
                                      ON sorlfos_1.sorlfos_pidm = sorlfos_2.sorlfos_pidm
                                      AND sorlfos_1.sorlfos_lcur_seqno = sorlfos_2.sorlfos_lcur_seqno
                                      AND sorlfos_1.sorlfos_seqno = sorlfos_2.sorlfos_seqno
                                      AND sorlfos_1.last_updated = sorlfos_2.last_updated
                                 ) sorlfos
                            on sorlcur.sorlcur_pidm = sorlfos.sorlfos_pidm
                            and sorlcur.sorlcur_seqno = sorlfos.sorlfos_lcur_seqno
                            and sorlfos.sorlfos_csts_code != 'CHANGED'
                            and sorlfos.sorlfos_lfst_code = 'MAJOR'
                    where sorlcur_lmod_code = 'LEARNER'
                    ) sorlcurfos
            on student_study_plan.pidm = sorlcurfos.sorlcur_pidm
            and student_study_plan.seq_no = sorlcurfos.sorlcur_seqno
          left join  (
                      select govsdav_11.* 
                      from govsdav govsdav_11
                      inner join (select govsdav_pk_parenttab, MAX(last_updated) AS last_updated
                                  from govsdav
                                  WHERE govsdav_table_name = 'SMRPRLE'
                                        and govsdav_attr_name = 'NOM_PROGRAMA'
                                        --and govsdav_attr_prompt = 'Nombre de Programa'
                                  GROUP BY govsdav_pk_parenttab
                                  ) govsdav_22
                            on  govsdav_11.govsdav_pk_parenttab = govsdav_22.govsdav_pk_parenttab
                            WHERE govsdav_11.govsdav_table_name = 'SMRPRLE'
                                  and govsdav_11.govsdav_attr_name = 'NOM_PROGRAMA'
                    ) govsdav_nom_programa
                on  student_study_plan.sorlcur_program = govsdav_nom_programa.govsdav_pk_parenttab
          left join (SELECT stvadmt_1.*
                     FROM stvadmt stvadmt_1
                          inner join (
                                      select stvadmt_code, MAX(last_updated) AS last_updated
                                      from stvadmt
                                      group by stvadmt_code
                                     ) stvadmt_2
                                  on stvadmt_1.stvadmt_code = stvadmt_2.stvadmt_code
                                  and stvadmt_1.last_updated = stvadmt_2.last_updated
                      ) stvadmt
                on    CAST(sorlcurfos.sorlcur_admt_code AS STRING) = stvadmt.stvadmt_code
          left join (select govsdav.*
                     from  (
                            SELECT govsdav_1.*
                            FROM govsdav govsdav_1
                                  inner join (
                                              select govsdav_pk_parenttab, MAX(last_updated) AS last_updated
                                              from govsdav
                                              where govsdav_table_name = 'STVMAJR' 
                                                    and govsdav_attr_name = 'NOM_CONCEN'
                                              group by govsdav_pk_parenttab
                                              ) govsdav_2
                                              on govsdav_1.govsdav_pk_parenttab = govsdav_2.govsdav_pk_parenttab
                                              and govsdav_1.last_updated = govsdav_2.last_updated
                            where govsdav_1.govsdav_table_name = 'STVMAJR' 
                                  and govsdav_1.govsdav_attr_name = 'NOM_CONCEN'
                                  ) govsdav
                     ) govsdav_mas
                on sorlcurfos.sorlfos_majr_code = govsdav_mas.govsdav_pk_parenttab
          left join spriden spriden
               on   student_study_plan.pidm = spriden.spriden_pidm
input:
  - node: source_a1b2c3d4
    input_port: data
    output_port: data
  - node: source_b2c3d4e5
    input_port: data
    output_port: data
  - node: source_c3d4e5f6
    input_port: data
    output_port: data
  - node: source_d4e5f6a7
    input_port: data
    output_port: data
  - node: source_e5f6a7b8
    input_port: data
    output_port: data

---
id: output_6
template: output
templateVersion: 4.0.0
name: gold_dev.estudiante.planes_estudios
position:
  x: 555.7407815360353
  y: 291.4478491760068
description:
  text: Write data into a table named 'planes_estudios' in 'gold_dev.estudiante', replacing existing data.
  hash: 8b0e5f86
previewCodeHash: 1a5f079a5667a17e
codegenHash: 3ffb65aedbea9b19
updatedAt: 1792005051795
config:
  output_type: table
  catalog: gold_dev
  schema: estudiante
  table_name: planes_estudios
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_f6a7b8c9
    input_port: data
    output_port: result
