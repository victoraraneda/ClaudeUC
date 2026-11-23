# Estudiantes_Personas - VDP  (Build)

id: source_0
template: source
templateVersion: 3.0.0
name: spriden
position:
  x: 0
  y: 1550
description:
  text: Read data from a single source, which can be a file, a table, or a managed cloud provider file, returning its content as a table.
  hash: efaff88c
previewCodeHash: d5ceaa779cd1041d
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792085532245
config:
  table_source:
    tableName: silver_dev.saturn.spriden
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: pers
position:
  x: 0
  y: 1395
description:
  text: Load data from the table silver_dev.uc_banner.pers.
  hash: a03855b6
previewCodeHash: 0b8b8bc49f46cb51
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792085548260
config:
  table_source:
    tableName: silver_dev.uc_banner.pers
checkpoint:
  mode: auto
input: []

---
id: source_10
template: source
templateVersion: 3.0.0
name: sprtele
position:
  x: 0
  y: 0
description:
  text: Read data from a Silver Dev Saturn table.
  hash: d4eb11e1
previewCodeHash: 053e5b07db6a8371
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792085809656
config:
  table_source:
    tableName: silver_dev.saturn.sprtele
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
  y: 1240
description:
  text: Load data from a specified table.
  hash: 9e02ccbd
previewCodeHash: 47551fe209243318
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792085571280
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
name: spbpers
position:
  x: 0
  y: 1085
description:
  text: Reads data from a specified source (file, table, or managed cloud service) and returns it as a table.
  hash: 469aba74
previewCodeHash: 31cb9b5ec8cc6845
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792085588586
config:
  table_source:
    tableName: silver_dev.saturn.spbpers
checkpoint:
  mode: auto
input: []

---
id: source_4
template: source
templateVersion: 3.0.0
name: spraddr
position:
  x: 0
  y: 930
description:
  text: Load data from a specified table.
  hash: 9d976223
previewCodeHash: 20f3fe7eacdc099c
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792085607644
config:
  table_source:
    tableName: silver_dev.saturn.spraddr
checkpoint:
  mode: auto
input: []

---
id: source_5
template: source
templateVersion: 3.0.0
name: stvcnty
position:
  x: 0
  y: 775
description:
  text: Load data from a specified table.
  hash: 6973c158
previewCodeHash: e51447418b0d0ee5
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792085629535
config:
  table_source:
    tableName: silver_dev.saturn.stvcnty
checkpoint:
  mode: auto
input: []

---
id: source_6
template: source
templateVersion: 3.0.0
name: stvnatn
position:
  x: 0
  y: 620
description:
  text: Read data from a specified table.
  hash: 2183c176
previewCodeHash: "03806713642e0468"
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792085657075
config:
  table_source:
    tableName: silver_dev.saturn.stvnatn
checkpoint:
  mode: auto
input: []

---
id: source_7
template: source
templateVersion: 3.0.0
name: stvmrtl
position:
  x: 0
  y: 465
description:
  text: Load data from a specified table.
  hash: cb7a3d08
previewCodeHash: 1dbe547211e8e0c4
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792085699936
config:
  table_source:
    tableName: silver_dev.saturn.stvmrtl
checkpoint:
  mode: auto
input: []

---
id: source_8
template: source
templateVersion: 3.0.0
name: stvstat
position:
  x: 0
  y: 310
description:
  text: Read data from a specified table.
  hash: c458aaa3
previewCodeHash: e0c07187190fc141
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792085753245
config:
  table_source:
    tableName: silver_dev.saturn.stvstat
checkpoint:
  mode: auto
input: []

---
id: source_9
template: source
templateVersion: 3.0.0
name: goremal
position:
  x: 0
  y: 155
description:
  text: Read data from the specified table.
  hash: 2acc603e
previewCodeHash: edf153f33e22415a
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792085771394
config:
  table_source:
    tableName: silver_dev.general.goremal
checkpoint:
  mode: auto
input: []

---
id: sql_11
template: sql
templateVersion: 1.0.0
name: sql_11
position:
  x: 300
  y: 775
description:
  text: Extract distinct student information including ID, name, gender, birthdate, address, contact details, and status from multiple joined data sources.
  hash: d9d43ca9
previewCodeHash: fa03876c846f0e35
codegenHash: 93d0fe419523af76
updatedAt: 1793194681623
previewMode: full
config:
  query: "select distinct\r

    \        substr(person.spriden_id,1, length(person.spriden_id)-1) as rut_estudiante,\r

    \        lower(substr(person.spriden_id,-1, 1)) as dv_estudiante,\r

    \        person.spriden_pidm AS pidm,\r

    \        uc_banner.cod_pers,\r

    \        spbpers.spbpers_legal_name as nombre_legal,\r

    \        person.spriden_first_name as nombres_estudiante,\r

    \        substring(person.spriden_last_name,1,charindex('|',person.spriden_last_name)-1) AS primer_apellido,\r

    \        substring(person.spriden_last_name,charindex('|',person.spriden_last_name)+1, len(person.spriden_last_name)) AS segundo_apellido,\r

    \        CASE \r

    \            WHEN spbpers.spbpers_sex = 'M' THEN 'Masculino'\r

    \            WHEN spbpers.spbpers_sex = 'F' THEN 'Femenino'\r

    \            WHEN spbpers.spbpers_sex = 'N' THEN 'No Informado'\r

    \            ELSE NULL\r

    \        END as genero_estudiante,\r

    \        spbpers.spbpers_birth_date as fecha_nacimiento_estudiante,\r

    \        spbpers.spbpers_dead_date as fecha_defuncion_estudiante,\r

    \        spbpers.spbpers_mrtl_code as id_estado_civil,\r

    \        stvmrtl.stvmrtl_desc as estado_civil,\r

    \        spbpers.spbpers_dead_ind as fallecido,\r

    \        spraddr.spraddr_street_line1 as calle_numerada,\r

    \        spraddr.spraddr_street_line2 as numero,\r

    \        spraddr.spraddr_street_line3 as departamento,\r

    \        --spraddr.spraddr_street_line4 as ciudad,\r

    \        spraddr.spraddr_atyp_code as id_tipo_direccion,\r

    \        spraddr.spraddr_zip as codigo_postal,\r

    \        spraddr.spraddr_cnty_code as id_comuna,\r

    \        stvcnty.stvcnty_desc as comuna,\r

    \        spraddr.spraddr_city AS ciudad,\r

    \        stvstat.stvstat_code AS id_region,\r

    \        stvstat.stvstat_desc AS region,\r

    \        spraddr.spraddr_natn_code as id_pais_direccion,\r

    \        stvnatn.stvnatn_nation as pais_direccion,\r

    \        spraddr2.spraddr_natn_code as id_pais_origen,\r

    \        stvnatn2.stvnatn_nation as pais_origen,\r

    \        LOWER(goremal_uc.goremal_email_address) AS email_uc,\r

    \        LOWER(goremal_no_uc.goremal_email_address) AS email_personal,\r

    \        sprtele.sprtele_phone_number AS telefono,\r

    \        case\r

    \            when spbpers.spbpers_dead_ind = 'y' then 1\r

    \            else 0\r

    \        end as flg_fallecido,\r

    \        case \r

    \            when r_sorlfos_alumno.sorlfos_pidm IS NULL THEN 0\r

    \            ELSE 1\r

    \        end as flg_estudiante,\r

    \        getdate() as fecha_ultima_ejecucion \r

    FROM  (\r

    \        SELECT *\r

    FROM (\r

    \        SELECT sprid.*, ROW_NUMBER() OVER(PARTITION BY spriden_id ORDER BY last_updated DESC) AS rn2\r

    \        FROM (  \r

    \                SELECT *\r

    \                FROM  (\r

    \                        SELECT *, ROW_NUMBER() OVER(PARTITION BY spriden_pidm ORDER BY last_updated DESC) AS rn\r

    \                        FROM (\r

    \                                SELECT *\r

    \                                FROM silver_dev.saturn.spriden\r

    \                                WHERE spriden_change_ind IS NULL\r

    \                                ) spr   \r

    \                        ) spri\r

    \                WHERE spri.rn = 1\r

    \                ) sprid\r

    \        ) spriden\r

    \        WHERE rn2 = 1\r

    \      )   person\r

    \    LEFT JOIN  (\r

    \                SELECT uc_banner.*\r

    \                FROM\r

    \                        (\r

    \                        SELECT *, ROW_NUMBER() OVER(PARTITION BY rut ORDER BY last_updated DESC) AS rn\r

    \                        FROM silver_dev.uc_banner.pers \r

    \                        )uc_banner\r

    \                WHERE uc_banner.rn = 1\r

    \                ) uc_banner\r

    \        ON substr(person.spriden_id,1, length(person.spriden_id)-1) = CAST(uc_banner.rut AS STRING) \r

    \    LEFT JOIN  (SELECT r_sorlfos_alumno_1.*\r

    \                FROM silver_dev.banner_uc.r_sorlfos_alumno r_sorlfos_alumno_1\r

    \                INNER JOIN (SELECT sorlfos_pidm, sorlfos_lcur_seqno, MAX(last_updated) AS last_updated\r

    \                            FROM silver_dev.banner_uc.r_sorlfos_alumno\r

    \                            GROUP BY sorlfos_pidm, sorlfos_lcur_seqno\r

    \                            ) r_sorlfos_alumno_2\r

    \                    ON r_sorlfos_alumno_1.sorlfos_pidm = r_sorlfos_alumno_2.sorlfos_pidm\r

    \                    AND r_sorlfos_alumno_1.sorlfos_lcur_seqno = r_sorlfos_alumno_2.sorlfos_lcur_seqno\r

    \                    AND r_sorlfos_alumno_1.last_updated = r_sorlfos_alumno_2.last_updated\r

    \                ) r_sorlfos_alumno\r

    \        on r_sorlfos_alumno.sorlfos_pidm = person.spriden_pidm\r

    \    LEFT JOIN (SELECT a.*\r

    \               FROM silver_dev.saturn.spbpers a\r

    \                    INNER JOIN (SELECT spbpers_pidm, MAX(last_updated) AS last_updated\r

    \                                FROM silver_dev.saturn.spbpers\r

    \                                GROUP BY spbpers_pidm\r

    \                                ) b\r

    \                           ON a.spbpers_pidm = b.spbpers_pidm\r

    \                           AND a.last_updated = b.last_updated\r

    \               ) spbpers\r

    \          on spbpers.spbpers_pidm = person.spriden_pidm\r

    \    left join \r

    \              (select \r

    \                    spraddr_1.spraddr_pidm,\r

    \                    spraddr_1.spraddr_street_line1,\r

    \                    spraddr_1.spraddr_street_line2,\r

    \                    spraddr_1.spraddr_street_line3,\r

    \                    spraddr_1.spraddr_street_line4,\r

    \                    spraddr_1.spraddr_atyp_code,\r

    \                    spraddr_1.spraddr_zip,\r

    \                    spraddr_1.spraddr_city,\r

    \                    spraddr_1.spraddr_cnty_code,\r

    \                    spraddr_1.spraddr_natn_code,\r

    \                    spraddr_1.spraddr_seqno,\r

    \                    spraddr_1.spraddr_stat_code\r

    \                    from (\r

    \                            select *, ROW_NUMBER() OVER(PARTITION BY spraddr_pidm ORDER BY last_updated DESC) rn\r

    \                            from silver_dev.saturn.spraddr\r

    \                            WHERE spraddr_status_ind IS NULL AND spraddr_atyp_code in ('PR','DP')\r

    \                          ) spraddr_1\r

    \                    WHERE rn = 1\r

    \                    ) spraddr\r

    \          on person.spriden_pidm = spraddr.spraddr_pidm\r

    \    left join (\r

    \                select \r

    \                    spraddr_1.spraddr_pidm,\r

    \                    spraddr_1.spraddr_street_line1,\r

    \                    spraddr_1.spraddr_street_line2,\r

    \                    spraddr_1.spraddr_street_line3,\r

    \                    spraddr_1.spraddr_street_line4,\r

    \                    spraddr_1.spraddr_atyp_code,\r

    \                    spraddr_1.spraddr_zip,\r

    \                    spraddr_1.spraddr_city,\r

    \                    spraddr_1.spraddr_cnty_code,\r

    \                    spraddr_1.spraddr_natn_code,\r

    \                    spraddr_1.spraddr_seqno,\r

    \                    spraddr_1.spraddr_stat_code\r

    \                    from (\r

    \                            select *, ROW_NUMBER() OVER(PARTITION BY spraddr_pidm ORDER BY last_updated asc) rn\r

    \                            from silver_dev.saturn.spraddr\r

    \                            WHERE spraddr_status_ind IS NULL AND spraddr_atyp_code in ('PR','DP','PA')\r

    \                          ) spraddr_1\r

    \                    WHERE rn = 1\r

    \                ) spraddr2\r

    \          on person.spriden_pidm = spraddr2.spraddr_pidm\r

    \    left join \r

    \            (select stvcnty_1.*  from silver_dev.saturn.stvcnty stvcnty_1\r

    \                    join (select stvcnty_code,max(last_updated) as last_updated \r

    \                    from silver_dev.saturn.stvcnty\r

    \                    group by 1\r

    \                    ) stvcnty_2\r

    \            on stvcnty_1.stvcnty_code = stvcnty_2.stvcnty_code\r

    \            and stvcnty_1.last_updated = stvcnty_2.last_updated\r

    \            ) stvcnty\r

    \        on spraddr.spraddr_cnty_code = stvcnty.stvcnty_code\r

    left join \r

    \        (select stvnatn_1.*  \r

    \          from silver_dev.saturn.stvnatn stvnatn_1\r

    \          join\r

    \              (select stvnatn_code,max(last_updated) as last_updated \r

    \              from silver_dev.saturn.stvnatn\r

    \              group by 1) stvnatn_2\r

    \              on stvnatn_1.stvnatn_code = stvnatn_2.stvnatn_code\r

    \              and stvnatn_1.last_updated = stvnatn_2.last_updated\r

    \        ) stvnatn\r

    \      on spraddr.spraddr_natn_code = stvnatn.stvnatn_code\r

    left join \r

    \        (select stvnatn_1.*  \r

    \          from silver_dev.saturn.stvnatn stvnatn_1\r

    \          join\r

    \              (select stvnatn_code,max(last_updated) as last_updated \r

    \              from silver_dev.saturn.stvnatn\r

    \              group by 1) stvnatn_2\r

    \              on stvnatn_1.stvnatn_code = stvnatn_2.stvnatn_code\r

    \              and stvnatn_1.last_updated = stvnatn_2.last_updated\r

    \        ) stvnatn2\r

    \      on spraddr2.spraddr_natn_code = stvnatn2.stvnatn_code\r

    left join \r

    \        (select stvmrtl_1.* from silver_dev.saturn.stvmrtl stvmrtl_1\r

    \          join (select stvmrtl_code, max(last_updated) as last_updated\r

    \                from silver_dev.saturn.stvmrtl\r

    \                group by 1\r

    \                ) stvmrtl_2\r

    \                  on stvmrtl_1.stvmrtl_code = stvmrtl_2.stvmrtl_code\r

    \                  and stvmrtl_1.last_updated = stvmrtl_2.last_updated\r

    \        ) stvmrtl\r

    \      on spbpers.spbpers_mrtl_code = stvmrtl.stvmrtl_code\r

    left join (\r

    \           select s1.*\r

    \           from silver_dev.saturn.stvstat s1\r

    \           inner join (\r

    \                       select stvstat_code, max(last_updated) AS last_updated\r

    \                       from silver_dev.saturn.stvstat\r

    \                       group by stvstat_code\r

    \                       ) s2\r

    \                 on s1.stvstat_code = s2.stvstat_code\r

    \                 and s1.last_updated = s2.last_updated\r

    \           ) stvstat\r

    \     on spraddr.spraddr_stat_code = stvstat.stvstat_code\r

    left join (\r

    \            select gor2.*\r

    \            from  (\r

    \                  select *, ROW_NUMBER() OVER(PARTITION BY goremal_pidm, goremal_emal_code ORDER BY last_updated DESC) AS rn\r

    \                  from silver_dev.general.goremal\r

    \                  ) gor2\r

    \            WHERE gor2.rn = 1 AND gor2.goremal_emal_code = 'STAN'\r

    \          ) goremal_uc\r

    \     on person.spriden_pidm = goremal_uc.goremal_pidm\r

    left join (\r

    \           select goremal_pidm, ARRAY_JOIN(COLLECT_LIST(TRIM(goremal_email_address)),'|') AS goremal_email_address\r

    \           from (   \r

    \                    select gor1.*\r

    \                    from silver_dev.general.goremal gor1\r

    \                    inner join (\r

    \                                select goremal_pidm, goremal_emal_code, goremal_email_address, max(last_updated) AS last_updated\r

    \                                from silver_dev.general.goremal\r

    \                                group by goremal_pidm, goremal_emal_code, goremal_email_address\r

    \                                ) gor2\r

    \                            on  gor1.goremal_pidm = gor2.goremal_pidm\r

    \                            and gor1.goremal_emal_code = gor2.goremal_emal_code\r

    \                            and gor1.goremal_email_address = gor2.goremal_email_address\r

    \                            and gor1.last_updated = gor2.last_updated\r

    \                ) gore\r

    \            where gore.goremal_emal_code = 'PERS' AND lower(gore.goremal_email_address) NOT LIKE '%@uc.cl'\r

    \            GROUP BY gore.goremal_pidm\r

    \          ) goremal_no_uc\r

    \     on person.spriden_pidm = goremal_no_uc.goremal_pidm\r

    left join (\r

    \           select a.*\r

    \           from (\r

    \                select telefon.*\r

    \                from (\r

    \                    select sprtele_1.*\r

    \                    from silver_dev.saturn.sprtele sprtele_1\r

    \                    inner join (\r

    \                                select sprtele_pidm, sprtele_seqno, sprtele_tele_code, max(last_updated) AS last_updated\r

    \                                from silver_dev.saturn.sprtele\r

    \                                group by sprtele_pidm, sprtele_seqno, sprtele_tele_code\r

    \                                ) sprtele_2\r

    \                            on   sprtele_1.sprtele_pidm = sprtele_2.sprtele_pidm\r

    \                            and  sprtele_1.sprtele_seqno = sprtele_2.sprtele_seqno\r

    \                            and  sprtele_1.sprtele_tele_code = sprtele_2.sprtele_tele_code\r

    \                            and  sprtele_1.last_updated = sprtele_2.last_updated\r

    \                    ) telefon\r

    \            inner join\r

    \                    (\r

    \                    select efe.sprtele_pidm, max(efe.sprtele_seqno) as sprtele_seqno\r

    \                    from (\r

    \                            select sprtele_1.*\r

    \                            from silver_dev.saturn.sprtele sprtele_1\r

    \                            inner join (\r

    \                                            select sprtele_pidm, sprtele_seqno, sprtele_tele_code, max(last_updated) AS last_updated\r

    \                                            from silver_dev.saturn.sprtele\r

    \                                            group by sprtele_pidm, sprtele_seqno, sprtele_tele_code\r

    \                                        ) sprtele_2\r

    \                                    on   sprtele_1.sprtele_pidm = sprtele_2.sprtele_pidm\r

    \                                    and  sprtele_1.sprtele_seqno = sprtele_2.sprtele_seqno\r

    \                                    and  sprtele_1.sprtele_tele_code = sprtele_2.sprtele_tele_code\r

    \                                    and  sprtele_1.last_updated = sprtele_2.last_updated\r

    \                          ) efe\r

    \                            group by efe.sprtele_pidm\r

    \                    ) telefon_1\r

    \                  on telefon.sprtele_pidm = telefon_1.sprtele_pidm\r

    \                  and telefon.sprtele_seqno = telefon_1.sprtele_seqno\r

    \                ) a\r

    \            where sprtele_tele_code = 'DP'\r

    \           ) sprtele\r

    \        on  person.spriden_pidm = sprtele.sprtele_pidm  \r

    WHERE person.spriden_change_ind IS NULL\r

    and substr(person.spriden_id,1, length(person.spriden_id)-1)  IS NOT NULL"
checkpoint:
  mode: auto
input:
  - node: source_10
    input_port: data
    output_port: data
  - node: source_9
    input_port: data
    output_port: data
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
id: output_12
template: output
templateVersion: 4.0.0
name: gold_dev.estudiante.personas
position:
  x: 641.037252902325
  y: 774.1521054814535
description:
  text: Write data to a table with options for overwrite, append, or merge modes, supporting file or materialized view outputs.
  hash: 6e9007fb
previewCodeHash: 3ae9766a498a8970
codegenHash: 3ffb65aedbea9b19
updatedAt: 1792086319610
config:
  output_type: table
  catalog: gold_dev
  schema: estudiante
  table_name: personas
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_11
    input_port: data
    output_port: result
