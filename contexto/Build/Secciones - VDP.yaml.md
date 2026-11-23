# Secciones - VDP  (Build)

id: source_0
template: source
templateVersion: 3.0.0
name: shrtckn
position:
  x: 0
  y: 0
description:
  text: Read data from a specified table.
  hash: dca7e15a
previewCodeHash: 5075cf74670fd0c1
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792082534950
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
name: ssbsect
position:
  x: 0
  y: 155
description:
  text: "Load data from one configured source: file, table, or managed cloud file, into a table format."
  hash: "41772096"
previewCodeHash: 939978a9bb855065
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792082550370
config:
  table_source:
    tableName: silver_dev.saturn.ssbsect
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: cursos
position:
  x: 0
  y: 310
description:
  text: Read data from a table named 'gold_dev.estudiante.cursos'.
  hash: 42e4c1bf
previewCodeHash: 1b4fcc3d85c89a01
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792082568528
config:
  table_source:
    tableName: gold_dev.estudiante.cursos
checkpoint:
  mode: auto
input: []

---
id: source_3
template: source
templateVersion: 3.0.0
name: stvschd
position:
  x: 0
  y: 465
description:
  text: Read data from a specified table.
  hash: 93f1e642
previewCodeHash: 105274f020fa8698
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792082595697
config:
  table_source:
    tableName: silver_dev.saturn.stvschd
checkpoint:
  mode: auto
input: []

---
id: source_4
template: source
templateVersion: 3.0.0
name: shrtckg
position:
  x: 0
  y: 620
description:
  text: Read data from a specified table.
  hash: ac4bef14
previewCodeHash: 99744a7018eba403
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792082613050
config:
  table_source:
    tableName: silver_dev.saturn.shrtckg
checkpoint:
  mode: auto
input: []

---
id: source_5
template: source
templateVersion: 3.0.0
name: stvgmod
position:
  x: -26.80366175762032
  y: 780.9563692794712
description:
  text: Read data from a specified table.
  hash: 79db594e
previewCodeHash: 4934fa71d3a5886f
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792082642490
config:
  table_source:
    tableName: silver_dev.saturn.stvgmod
checkpoint:
  mode: auto
input: []

---
id: source_6
template: source
templateVersion: 3.0.0
name: gtvinsm
position:
  x: 0
  y: 930
description:
  text: Read data from the specified table.
  hash: faa90a73
previewCodeHash: b37feed469383cdb
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792082701557
config:
  table_source:
    tableName: silver_dev.general.gtvinsm
checkpoint:
  mode: auto
input: []

---
id: source_7
template: source
templateVersion: 3.0.0
name: spriden
position:
  x: 0
  y: 1085
description:
  text: Read data from a specified table, optionally using a metric view selection.
  hash: f8017413
previewCodeHash: d7db1de439ebdde8
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792082727225
config:
  table_source:
    tableName: silver_dev.saturn.spriden
checkpoint:
  mode: auto
input: []

---
id: source_8
template: source
templateVersion: 3.0.0
name: sirasgn
position:
  x: 0
  y: 1240
description:
  text: Read data from a table named silver_dev.saturn.sirasgn.
  hash: e602d9d0
previewCodeHash: 347366fcd2e6981e
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792082754889
config:
  table_source:
    tableName: silver_dev.saturn.sirasgn
checkpoint:
  mode: auto
input: []

---
id: sql_9
template: sql
templateVersion: 1.0.0
name: sql_9
position:
  x: 796.2278328352488
  y: 421.10050780071543
description:
  text: Combine and filter course section data from legacy and current sources, then add student ID and execution date.
  hash: 69e63d6e
previewCodeHash: 85d75d848f6abd14
codegenHash: 93d0fe419523af76
updatedAt: 1792083843153
previewMode: full
config:
  query: "WITH secciones AS (\r

    select distinct\r

    \        legacy_section_info.term_id AS periodo_academico,\r

    \        legacy_section_info.id_curso,\r

    \        cast(null as int) as id_campus,\r

    \        legacy_section_info.nrc,\r

    \        legacy_section_info.section_number as numero_seccion,\r

    \        cast(null as int) as vacantes_ofrecidas,\r

    \        1 as validez,\r

    \        null as tipo_clase,\r

    \        null as metodo_educacional,\r

    \        null as metodo_calificacion,\r

    \        null as aprobacion_especial,\r

    \        null as impartido_ingles,\r

    \        case\r

    \            when CAST(legacy_section_info.is_droppable AS STRING) = '1' then 1\r

    \            when CAST(legacy_section_info.is_droppable AS STRING) = 'nr' then 0\r

    \            else null\r

    \        end as descartable,\r

    \        legacy_section_info.shrtckn_coll_code AS id_unidad_academica,\r

    \        legacy_section_info.ssbsect_credit_hrs AS creditos\r

    from   (select distinct\r

    \t\t\t\tshrtckn.shrtckn_term_code as term_id,\r

    \t\t\t\tCONCAT(course.sigla_curso, course.numero_curso) AS id_curso,\r

    \t\t\t\tshrtckn.shrtckn_crn as nrc,\r

    \t\t\t\tshrtckn.shrtckn_seq_numb as section_number,\r

    \t\t\t\tshrtckn_ptrm_code as is_droppable,\r

    \                shrtckn.shrtckn_coll_code,\r

    \                ssbsect.ssbsect_credit_hrs\r

    \r

    \t\tfrom (\r

    \              SELECT shrtckn_1.*\r

    \              FROM silver_dev.saturn.shrtckn shrtckn_1\r

    \              inner join (SELECT shrtckn_pidm, shrtckn_term_code, shrtckn_seq_no, shrtckn_subj_code, shrtckn_crse_numb, MAX(last_updated) AS last_updated\r

    \                          FROM silver_dev.saturn.shrtckn\r

    \                          GROUP BY shrtckn_pidm, shrtckn_term_code, shrtckn_seq_no, shrtckn_subj_code, shrtckn_crse_numb\r

    \                          ) shrtckn_2\r

    \                    on  shrtckn_1.shrtckn_pidm = shrtckn_2.shrtckn_pidm\r

    \                    and shrtckn_1.shrtckn_term_code = shrtckn_2.shrtckn_term_code\r

    \                    and shrtckn_1.shrtckn_seq_no = shrtckn_2.shrtckn_seq_no\r

    \                    and shrtckn_1.shrtckn_subj_code = shrtckn_2.shrtckn_subj_code\r

    \                    and shrtckn_1.shrtckn_crse_numb = shrtckn_2.shrtckn_crse_numb\r

    \                    and shrtckn_1.last_updated = shrtckn_2.last_updated\r

    \              ) shrtckn\r

    \            left join \r

    \                        (\r

    \                        SELECT ssbsect_1.*\r

    \                        FROM silver_dev.saturn.ssbsect ssbsect_1\r

    \                             inner join (\r

    \                                        select ssbsect_term_code, ssbsect_crn, MAX(last_updated) AS last_updated\r

    \                                        from  silver_dev.saturn.ssbsect\r

    \                                        group by ssbsect_term_code, ssbsect_crn\r

    \                                        ) ssbsect_2\r

    \                                on  ssbsect_1.ssbsect_term_code = ssbsect_2.ssbsect_term_code\r

    \                                and ssbsect_1.ssbsect_crn = ssbsect_2.ssbsect_crn\r

    \                                and ssbsect_1.last_updated = ssbsect_2.last_updated\r

    \                        ) ssbsect\r

    \                    on CAST(ssbsect.ssbsect_crn AS STRING) = shrtckn.shrtckn_crn\r

    \                    and ssbsect.ssbsect_term_code = shrtckn.shrtckn_term_code\r

    \            join gold_dev.estudiante.cursos course\r

    \                    on shrtckn.shrtckn_subj_code = course.sigla_curso\r

    \                    and shrtckn.shrtckn_crse_numb = course.numero_curso\r

    \            left join \r

    \                        (\r

    \                        SELECT stvschd_1.*\r

    \                        FROM   silver_dev.saturn.stvschd  stvschd_1\r

    \                              inner join   (\r

    \                                            select stvschd_code, MAX(last_updated) AS last_updated\r

    \                                            from  silver_dev.saturn.stvschd \r

    \                                            group by stvschd_code\r

    \                                            ) stvschd_2\r

    \                                on  stvschd_1.stvschd_code = stvschd_2.stvschd_code\r

    \                                and stvschd_1.last_updated = stvschd_2.last_updated\r

    \                        ) stvschd\r

    \                    on stvschd.stvschd_code = shrtckn.shrtckn_schd_code\r

    \            join \r

    \                        (\r

    \                        SELECT shrtckg_1.*\r

    \                        FROM   silver_dev.saturn.shrtckg  shrtckg_1\r

    \                              inner join   (\r

    \                                            select shrtckg_pidm, shrtckg_term_code, shrtckg_tckn_seq_no, shrtckg_seq_no, MAX(last_updated) AS last_updated\r

    \                                            from  silver_dev.saturn.shrtckg\r

    \                                            group by shrtckg_pidm, shrtckg_term_code, shrtckg_tckn_seq_no, shrtckg_seq_no\r

    \                                            ) shrtckg_2\r

    \                                on  shrtckg_1.shrtckg_pidm = shrtckg_2.shrtckg_pidm\r

    \                                and shrtckg_1.shrtckg_term_code = shrtckg_2.shrtckg_term_code\r

    \                                and shrtckg_1.shrtckg_tckn_seq_no = shrtckg_2.shrtckg_tckn_seq_no\r

    \                                and shrtckg_1.shrtckg_seq_no = shrtckg_2.shrtckg_seq_no\r

    \                                and shrtckg_1.last_updated = shrtckg_2.last_updated\r

    \                        ) shrtckg\r

    \                    on shrtckg.shrtckg_tckn_seq_no = shrtckn.shrtckn_seq_no\r

    \                    and shrtckg.shrtckg_pidm = shrtckn.shrtckn_pidm\r

    \                    and shrtckg.shrtckg_term_code = shrtckn.shrtckn_term_code\r

    \            join       (\r

    \                        SELECT stvgmod_1.*\r

    \                        FROM   silver_dev.saturn.stvgmod stvgmod_1\r

    \                              inner join   (\r

    \                                            select stvgmod_code, MAX(last_updated) AS last_updated\r

    \                                            from  silver_dev.saturn.stvgmod  \r

    \                                            group by stvgmod_code\r

    \                                            ) stvgmod_2\r

    \                                on  stvgmod_1.stvgmod_code = stvgmod_2.stvgmod_code\r

    \                                and stvgmod_1.last_updated = stvgmod_2.last_updated\r

    \                        ) stvgmod\r

    \                    on shrtckg.shrtckg_gmod_code = stvgmod.stvgmod_code\r

    \t\twhere\r

    \t\t\t\tssbsect_crn is null\r

    \        ) legacy_section_info\r

    \    left join  (select\r

    \t\t\t\t\tterm_id,\r

    \t\t\t\t\tnrc\r

    \t\t\t\tfrom   (\r

    \                        select distinct\r

    \                                shrtckn.shrtckn_term_code as term_id,\r

    \                                CONCAT(course.sigla_curso, course.numero_curso) AS course_id,\r

    \                                shrtckn.shrtckn_crn as nrc,\r

    \                                shrtckn.shrtckn_seq_numb as section_number,\r

    \                                shrtckn_ptrm_code as is_droppable\r

    \                        from (\r

    \                                SELECT shrtckn_1.*\r

    \                                FROM silver_dev.saturn.shrtckn shrtckn_1\r

    \                                inner join (SELECT shrtckn_pidm, shrtckn_term_code, shrtckn_seq_no, shrtckn_subj_code, shrtckn_crse_numb, MAX(last_updated) AS last_updated\r

    \                                            FROM silver_dev.saturn.shrtckn\r

    \                                            GROUP BY shrtckn_pidm, shrtckn_term_code, shrtckn_seq_no, shrtckn_subj_code, shrtckn_crse_numb\r

    \                                            ) shrtckn_2\r

    \                                        on  shrtckn_1.shrtckn_pidm = shrtckn_2.shrtckn_pidm\r

    \                                        and shrtckn_1.shrtckn_term_code = shrtckn_2.shrtckn_term_code\r

    \                                        and shrtckn_1.shrtckn_seq_no = shrtckn_2.shrtckn_seq_no\r

    \                                        and shrtckn_1.shrtckn_subj_code = shrtckn_2.shrtckn_subj_code\r

    \                                        and shrtckn_1.shrtckn_crse_numb = shrtckn_2.shrtckn_crse_numb\r

    \                                        and shrtckn_1.last_updated = shrtckn_2.last_updated\r

    \                            ) shrtckn\r

    \                            left join \r

    \                                        (\r

    \                                        SELECT ssbsect_1.*\r

    \                                        FROM silver_dev.saturn.ssbsect ssbsect_1\r

    \                                            inner join (\r

    \                                                        select ssbsect_term_code, ssbsect_crn, MAX(last_updated) AS last_updated\r

    \                                                        from  silver_dev.saturn.ssbsect\r

    \                                                        group by ssbsect_term_code, ssbsect_crn\r

    \                                                        ) ssbsect_2\r

    \                                                on  ssbsect_1.ssbsect_term_code = ssbsect_2.ssbsect_term_code\r

    \                                                and ssbsect_1.ssbsect_crn = ssbsect_2.ssbsect_crn\r

    \                                                and ssbsect_1.last_updated = ssbsect_2.last_updated\r

    \                                        ) ssbsect\r

    \                                    on CAST(ssbsect.ssbsect_crn AS STRING) = shrtckn.shrtckn_crn\r

    \                                    and ssbsect.ssbsect_term_code = shrtckn.shrtckn_term_code\r

    \                            join gold_dev.estudiante.cursos course\r

    \                                    on shrtckn.shrtckn_subj_code = course.sigla_curso\r

    \                                    and shrtckn.shrtckn_crse_numb = course.numero_curso\r

    \                            left join \r

    \                                        (\r

    \                                        SELECT stvschd_1.*\r

    \                                        FROM   silver_dev.saturn.stvschd  stvschd_1\r

    \                                            inner join   (\r

    \                                                            select stvschd_code, MAX(last_updated) AS last_updated\r

    \                                                            from  silver_dev.saturn.stvschd \r

    \                                                            group by stvschd_code\r

    \                                                            ) stvschd_2\r

    \                                                on  stvschd_1.stvschd_code = stvschd_2.stvschd_code\r

    \                                                and stvschd_1.last_updated = stvschd_2.last_updated\r

    \                                        ) stvschd\r

    \                                    on stvschd.stvschd_code = shrtckn.shrtckn_schd_code\r

    \                            join \r

    \                                        (\r

    \                                        SELECT shrtckg_1.*\r

    \                                        FROM   silver_dev.saturn.shrtckg  shrtckg_1\r

    \                                            inner join   (\r

    \                                                            select shrtckg_pidm, shrtckg_term_code, shrtckg_tckn_seq_no, shrtckg_seq_no, MAX(last_updated) AS last_updated\r

    \                                                            from  silver_dev.saturn.shrtckg\r

    \                                                            group by shrtckg_pidm, shrtckg_term_code, shrtckg_tckn_seq_no, shrtckg_seq_no\r

    \                                                            ) shrtckg_2\r

    \                                                on  shrtckg_1.shrtckg_pidm = shrtckg_2.shrtckg_pidm\r

    \                                                and shrtckg_1.shrtckg_term_code = shrtckg_2.shrtckg_term_code\r

    \                                                and shrtckg_1.shrtckg_tckn_seq_no = shrtckg_2.shrtckg_tckn_seq_no\r

    \                                                and shrtckg_1.shrtckg_seq_no = shrtckg_2.shrtckg_seq_no\r

    \                                                and shrtckg_1.last_updated = shrtckg_2.last_updated\r

    \                                        ) shrtckg\r

    \                                    on shrtckg.shrtckg_tckn_seq_no = shrtckn.shrtckn_seq_no\r

    \                                    and shrtckg.shrtckg_pidm = shrtckn.shrtckn_pidm\r

    \                                    and shrtckg.shrtckg_term_code = shrtckn.shrtckn_term_code\r

    \                            join       (\r

    \                                        SELECT stvgmod_1.*\r

    \                                        FROM   silver_dev.saturn.stvgmod stvgmod_1\r

    \                                            inner join   (\r

    \                                                            select stvgmod_code, MAX(last_updated) AS last_updated\r

    \                                                            from  silver_dev.saturn.stvgmod  \r

    \                                                            group by stvgmod_code\r

    \                                                            ) stvgmod_2\r

    \                                                on  stvgmod_1.stvgmod_code = stvgmod_2.stvgmod_code\r

    \                                                and stvgmod_1.last_updated = stvgmod_2.last_updated\r

    \                                        ) stvgmod\r

    \                                    on shrtckg.shrtckg_gmod_code = stvgmod.stvgmod_code\r

    \                        where\r

    \                                ssbsect_crn is null\r

    \                        ) legacy\r

    \t\t\t\tgroup by term_id, nrc\r

    \t\t\t\thaving count(*) > 1\r

    \                ) as legacy_sections_repeated_nrc\r

    \        on legacy_section_info.term_id = legacy_sections_repeated_nrc.term_id\r

    \        and legacy_section_info.nrc = legacy_sections_repeated_nrc.nrc\r

    where legacy_sections_repeated_nrc.nrc is null\r

    \r

    UNION\r

    \r

    SELECT\r

    \        ssbsect.ssbsect_term_code AS periodo_academico,\r

    \        CONCAT(course.sigla_curso, course.numero_curso)  AS id_curso,\r

    \        TRY_CAST(ssbsect.ssbsect_camp_code AS INT) as id_campus,\r

    \        CAST(ssbsect.ssbsect_crn AS STRING) AS nrc,\r

    \        ssbsect.ssbsect_seq_numb AS numero_seccion,\r

    \        ssbsect.ssbsect_max_enrl AS vancantes_ofrecidas,\r

    \        CASE\r

    \            WHEN ssbsect.ssbsect_ssts_code = 'A' then 1\r

    \            WHEN ssbsect.ssbsect_ssts_code = 'I' then 0\r

    \        END AS validez,\r

    \        stvschd.stvschd_desc AS tipo_clase,\r

    \        COALESCE(gtvinsm.gtvinsm_desc, 'Presencial') AS metodo_educacional,\r

    \        stvgmod.stvgmod_desc AS metodo_calificacion,\r

    \        IFF(ssbsect.ssbsect_sapr_code = 'AE', 1, 0) AS aprovacion_especial,\r

    \        IFF(ssbsect.ssbsect_acct_code = 'Si', 1, 0) AS impartido_ingles,\r

    \        CASE\r

    \            WHEN ssbsect.ssbsect_ptrm_code = '1' then 1\r

    \            WHEN ssbsect.ssbsect_ptrm_code = 'NR' then 0\r

    \            ELSE null\r

    \        END AS descartable,\r

    \        null as id_unidad_academica,\r

    \        ssbsect.ssbsect_credit_hrs as creditos\r

    \r

    from   (\r

    \        SELECT ssbsect_1.*\r

    \        FROM silver_dev.saturn.ssbsect ssbsect_1\r

    \             inner join (\r

    \                            select ssbsect_term_code, ssbsect_crn, MAX(last_updated) AS last_updated\r

    \                            from  silver_dev.saturn.ssbsect\r

    \                            group by ssbsect_term_code, ssbsect_crn\r

    \                        ) ssbsect_2\r

    \                    on  ssbsect_1.ssbsect_term_code = ssbsect_2.ssbsect_term_code\r

    \                        and ssbsect_1.ssbsect_crn = ssbsect_2.ssbsect_crn\r

    \                        and ssbsect_1.last_updated = ssbsect_2.last_updated\r

    \        ) ssbsect \r

    \    join    (\r

    \             SELECT stvschd_1.*\r

    \             FROM   silver_dev.saturn.stvschd  stvschd_1\r

    \             inner join (\r

    \                         select stvschd_code, MAX(last_updated) AS last_updated\r

    \                         from  silver_dev.saturn.stvschd \r

    \                         group by stvschd_code\r

    \                        ) stvschd_2\r

    \                    on  stvschd_1.stvschd_code = stvschd_2.stvschd_code\r

    \                        and stvschd_1.last_updated = stvschd_2.last_updated\r

    \             ) stvschd\r

    \        on stvschd.stvschd_code = ssbsect.ssbsect_schd_code\r

    \    left join silver_dev.general.gtvinsm gtvinsm\r

    \        on gtvinsm.gtvinsm_code = ssbsect.ssbsect_insm_code\r

    \    join    (\r

    \             SELECT stvgmod_1.*\r

    \             FROM   silver_dev.saturn.stvgmod stvgmod_1\r

    \             inner join (\r

    \                         select stvgmod_code, MAX(last_updated) AS last_updated\r

    \                         from  silver_dev.saturn.stvgmod  \r

    \                         group by stvgmod_code\r

    \                        ) stvgmod_2\r

    \                    on  stvgmod_1.stvgmod_code = stvgmod_2.stvgmod_code\r

    \                     and stvgmod_1.last_updated = stvgmod_2.last_updated\r

    \             ) stvgmod\r

    \        on stvgmod.stvgmod_code  = ssbsect.ssbsect_gmod_code\r

    \    join gold_dev.estudiante.cursos course\r

    \        on ssbsect.ssbsect_subj_code = course.sigla_curso\r

    \           and ssbsect.ssbsect_crse_numb = course.numero_curso\r

    )\r

    \r

    SELECT DISTINCT\r

    \       section.*, \r

    \       substr(spriden.spriden_id,1, length(spriden.spriden_id)-1) as rut,\r

    \       getdate() as fecha_ultima_ejecucion \r

    FROM secciones section\r

    \    LEFT JOIN  (SELECT sirasgn_1.*\r

    \                FROM silver_dev.saturn.sirasgn sirasgn_1\r

    \                INNER JOIN  (\r

    \                            SELECT  sirasgn_term_code, sirasgn_crn, sirasgn_pidm, sirasgn_category, sirasgn_activity_date, max(last_updated) as last_updated\r

    \                            FROM silver_dev.saturn.sirasgn\r

    \                            GROUP BY sirasgn_term_code, sirasgn_crn, sirasgn_pidm, sirasgn_category, sirasgn_activity_date\r

    \                            ) sirasgn_2\r

    \                        ON  sirasgn_1.sirasgn_term_code = sirasgn_2.sirasgn_term_code\r

    \                        AND sirasgn_1.sirasgn_crn = sirasgn_2.sirasgn_crn\r

    \                        AND sirasgn_1.sirasgn_pidm = sirasgn_2.sirasgn_pidm\r

    \                        AND sirasgn_1.sirasgn_category = sirasgn_2.sirasgn_category\r

    \                        AND sirasgn_1.sirasgn_activity_date = sirasgn_2.sirasgn_activity_date\r

    \                        AND sirasgn_1.last_updated = sirasgn_2.last_updated\r

    \                ) sirasgn\r

    \            ON sirasgn.sirasgn_term_code = CAST(section.periodo_academico AS STRING)\r

    \            AND sirasgn.sirasgn_crn = section.nrc\r

    \    LEFT JOIN   (\r

    \                SELECT spriden_1.*\r

    \                FROM silver_dev.saturn.spriden spriden_1\r

    \                INNER JOIN (\r

    \                            SELECT spriden_pidm, MAX(last_updated) AS last_updated\r

    \                            FROM silver_dev.saturn.spriden\r

    \                            WHERE spriden_change_ind IS NULL\r

    \                            GROUP BY spriden_pidm\r

    \                            ) spriden_2\r

    \                        ON spriden_1.spriden_pidm = spriden_2.spriden_pidm\r

    \                        AND spriden_1.last_updated = spriden_2.last_updated\r

    \                WHERE spriden_1.SPRIDEN_CHANGE_IND IS NULL\r

    \                ) spriden\r

    \            ON sirasgn.sirasgn_pidm = spriden.spriden_pidm"
checkpoint:
  mode: auto
input:
  - node: source_8
    input_port: data
    output_port: data
  - node: source_7
    input_port: data
    output_port: data
  - node: source_6
    input_port: data
    output_port: data
  - node: source_5
    input_port: data
    output_port: data
  - node: source_4
    input_port: data
    output_port: data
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
id: output_10
template: output
templateVersion: 4.0.0
name: gold_dev.estudiante.secciones
position:
  x: 1070.220819690923
  y: 421.1005078007155
description:
  text: Write data to a table in the specified catalog and schema, overwriting existing data.
  hash: 837cf09e
previewCodeHash: 444ea7b9a5d47de6
codegenHash: e556653ac6e0f4e0
updatedAt: 1792084054044
config:
  output_type: table
  catalog: gold_dev
  schema: estudiante
  table_name: secciones
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_9
    input_port: data
    output_port: result
