# Graduaciones - VDP  (Build)

id: source_0
template: source
templateVersion: 3.0.0
name: shrdgmr
position:
  x: 0
  y: 775
description:
  text: Load data from a specified table in the data lake.
  hash: 0ceb721f
previewCodeHash: c3711eccd8d868f8
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792080820887
config:
  table_source:
    tableName: silver_dev.saturn.shrdgmr
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: sorlcur
position:
  x: 0
  y: 620
description:
  text: Read data from a specified table in the lakehouse.
  hash: 711a4f43
previewCodeHash: 57dd0fc66c4d5707
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792080841893
config:
  table_source:
    tableName: silver_dev.saturn.sorlcur
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: spriden
position:
  x: 0
  y: 465
description:
  text: Load data from a specified table.
  hash: 3b24db96
previewCodeHash: 8205d9d3d5fdb3da
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792080862048
config:
  table_source:
    tableName: silver_dev.saturn.spriden
checkpoint:
  mode: auto
input: []

---
id: source_3
template: source
templateVersion: 3.0.0
name: stvdegs
position:
  x: 0
  y: 310
description:
  text: Read data from a specified table.
  hash: 3ce7fed6
previewCodeHash: 16ee5847d8a6328c
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792080892201
config:
  table_source:
    tableName: silver_dev.saturn.stvdegs
checkpoint:
  mode: auto
input: []

---
id: source_4
template: source
templateVersion: 3.0.0
name: gorsdav
position:
  x: 0
  y: 155
description:
  text: Read data from a specified table.
  hash: 98b986fa
previewCodeHash: 3d24b521a6d422e5
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792080918510
config:
  table_source:
    tableName: silver_dev.general.gorsdav
checkpoint:
  mode: auto
input: []

---
id: source_5
template: source
templateVersion: 3.0.0
name: spbpers
position:
  x: 0
  y: 0
description:
  text: Load data from a specified table 'silver_dev.saturn.spbpers'.
  hash: 527f6d55
previewCodeHash: df7bd5d7b949a421
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792080943846
config:
  table_source:
    tableName: silver_dev.saturn.spbpers
checkpoint:
  mode: auto
input: []

---
id: sql_6
template: sql
templateVersion: 1.0.0
name: creacion_tabla
position:
  x: 300
  y: 387.5
description:
  text: Retrieve distinct student graduation details with program info, admission and academic terms, gender-specific degree descriptions, graduation date, and current execution date.
  hash: 4ab00c2f
previewCodeHash: da212ba6b8572d6a
codegenHash: 93d0fe419523af76
updatedAt: 1793734032636
previewMode: full
config:
  query: "SELECT\r

    \      distinct_graduated.pidm,\r

    \      substr(distinct_graduated.spriden_id,1, length(distinct_graduated.spriden_id)-1) as rut,\r

    \      distinct_graduated.academic_program_id as id_programa_academico,\r

    \      distinct_graduated.term_code_admit as periodo_admision,\r

    \      shrdgmr.shrdgmr_term_code_sturec as periodo_academico,\r

    \      stvdegs.stvdegs_code as id_estado_grado, \r

    \      stvdegs.stvdegs_desc as estado_grado,\r

    \      shrdgmr.shrdgmr_majr_code_1 as major_id,\r

    \      CASE\r

    \            WHEN spbpers.spbpers_sex = 'M' THEN coalesce(dm.descriptor_masculino,nm.concentracion)\r

    \            WHEN spbpers.spbpers_sex = 'F' THEN coalesce(df.descriptor_femenino,nm.concentracion)\r

    \            ELSE nm.concentracion\r

    \      END AS grado_academico,\r

    \      shrdgmr.shrdgmr_grad_date as fecha_graduacion,\r

    \      getdate() as fecha_ultima_ejecucion \r

    FROM (SELECT\r

    \          shrdgmr_.shrdgmr_pidm AS pidm,\r

    \          spriden.spriden_id,\r

    \          sorlcur.sorlcur_program AS academic_program_id,\r

    \          sorlcur.sorlcur_term_code_admit AS term_code_admit,\r

    \          MIN(shrdgmr_.shrdgmr_seq_no) AS seq_no\r

    \      FROM (\r

    \            SELECT shrdgmr_1.*\r

    \            FROM shrdgmr shrdgmr_1\r

    \                 INNER JOIN (\r

    \                            SELECT shrdgmr_pidm, shrdgmr_seq_no, MAX(last_updated) AS last_updated\r

    \                            FROM shrdgmr\r

    \                            GROUP BY shrdgmr_pidm, shrdgmr_seq_no\r

    \                            ) shrdgmr_2\r

    \                          ON shrdgmr_1.shrdgmr_pidm = shrdgmr_2.shrdgmr_pidm\r

    \                             AND shrdgmr_1.shrdgmr_seq_no = shrdgmr_2.shrdgmr_seq_no\r

    \                             AND shrdgmr_1.last_updated = shrdgmr_2.last_updated\r

    \            ) shrdgmr_\r

    \          INNER JOIN (SELECT sorlcur_1.*\r

    \                      FROM sorlcur sorlcur_1\r

    \                      INNER JOIN (SELECT sorlcur_pidm, sorlcur_seqno, MAX(last_updated) AS last_updated\r

    \                                  FROM sorlcur\r

    \                                  GROUP BY sorlcur_pidm, sorlcur_seqno\r

    \                                  ) sorlcur_2\r

    \                            ON sorlcur_1.sorlcur_pidm = sorlcur_2.sorlcur_pidm\r

    \                            AND sorlcur_1.sorlcur_seqno = sorlcur_2.sorlcur_seqno\r

    \                            AND sorlcur_1.last_updated = sorlcur_2.last_updated\r

    \                      ) sorlcur\r

    \                ON shrdgmr_.shrdgmr_pidm = sorlcur.sorlcur_pidm\r

    \                    AND shrdgmr_.shrdgmr_seq_no = sorlcur.sorlcur_key_seqno\r

    \            LEFT JOIN (SELECT spriden_1.*\r

    \                        FROM spriden spriden_1\r

    \                              INNER JOIN (\r

    \                                          SELECT spriden_pidm, MAX(last_updated) AS last_updated\r

    \                                          FROM spriden\r

    \                                          WHERE spriden_change_ind IS NULL\r

    \                                          GROUP BY spriden_pidm\r

    \                                          ) spriden_2\r

    \                                    ON spriden_1.spriden_pidm = spriden_2.spriden_pidm\r

    \                                    AND spriden_1.last_updated = spriden_2.last_updated\r

    \                        WHERE spriden_1.SPRIDEN_CHANGE_IND IS NULL) spriden\r

    \                 ON   shrdgmr_.shrdgmr_pidm = spriden.spriden_pidm\r

    \      WHERE\r

    \            -- para definir solo titulos shrdgmr_.shrdgmr_degs_code IN ('TD', 'AW')\r

    \            sorlcur.sorlcur_lmod_code = 'OUTCOME'\r

    \      GROUP BY shrdgmr_.shrdgmr_pidm, spriden.spriden_id, sorlcur.sorlcur_program, sorlcur.sorlcur_term_code_admit\r

    \      ) distinct_graduated\r

    \     INNER JOIN (\r

    \                 SELECT shrdgmr_1.*\r

    \                 FROM shrdgmr shrdgmr_1\r

    \                      INNER JOIN (\r

    \                                  SELECT shrdgmr_pidm, shrdgmr_seq_no, MAX(last_updated) AS last_updated\r

    \                                  FROM shrdgmr\r

    \                                  GROUP BY shrdgmr_pidm, shrdgmr_seq_no\r

    \                                  ) shrdgmr_2\r

    \                              ON shrdgmr_1.shrdgmr_pidm = shrdgmr_2.shrdgmr_pidm\r

    \                                 AND shrdgmr_1.shrdgmr_seq_no = shrdgmr_2.shrdgmr_seq_no\r

    \                                 AND shrdgmr_1.last_updated = shrdgmr_2.last_updated\r

    \                ) shrdgmr\r

    \            ON distinct_graduated.pidm = shrdgmr.shrdgmr_pidm\r

    \               AND distinct_graduated.seq_no = shrdgmr.shrdgmr_seq_no\r

    \      LEFT JOIN   (\r

    \                        SELECT *\r

    \                        FROM (\r

    \                              SELECT *, ROW_NUMBER() OVER(PARTITION BY stvdegs_code ORDER BY last_updated DESC) AS rn\r

    \                              FROM stvdegs\r

    \                              )\r

    \                        WHERE rn = 1\r

    \                  ) stvdegs\r

    \            ON    shrdgmr.shrdgmr_degs_code = stvdegs.stvdegs_code\r

    -- descriptor masculino de los grados y titulos\r

    \      LEFT JOIN   (\r

    \                        SELECT DISTINCT gorsdav_pk_parenttab AS major_id, gorsdav_value AS descriptor_masculino\r

    \                        FROM (\r

    \                              SELECT gor2.*\r

    \                              FROM  (\r

    \                                          SELECT *, ROW_NUMBER() OVER(PARTITION BY gorsdav_pk_parenttab, gorsdav_value, gorsdav_table_name, gorsdav_attr_name ORDER BY last_updated DESC) AS rn\r

    \                                          FROM gorsdav \r

    \                                    ) gor2\r

    \                              WHERE rn = 1\r

    \                              )\r

    \                        WHERE gorsdav_table_name = 'STVMAJR'\r

    \                              AND gorsdav_attr_name = 'DESCRIPTOR_MASCULINO'\r

    \                  ) dm\r

    \            ON  shrdgmr.shrdgmr_majr_code_1 = dm.major_id\r

    -- descriptor femenino de los grados y titulos\r

    \      LEFT JOIN   (\r

    \                        SELECT DISTINCT gorsdav_pk_parenttab AS major_id, gorsdav_value AS descriptor_femenino\r

    \                        FROM (\r

    \                              SELECT gor2.*\r

    \                              FROM  (\r

    \                                          SELECT *, ROW_NUMBER() OVER(PARTITION BY gorsdav_pk_parenttab, gorsdav_value, gorsdav_table_name, gorsdav_attr_name ORDER BY last_updated DESC) AS rn\r

    \                                          FROM gorsdav \r

    \                                    ) gor2\r

    \                              WHERE rn = 1\r

    \                              )\r

    \                        WHERE gorsdav_table_name = 'STVMAJR'\r

    \                              AND gorsdav_attr_name = 'DESCRIPTOR_FEMENINO'\r

    \                  ) df\r

    \            ON  shrdgmr.shrdgmr_majr_code_1 = df.major_id\r

    \      LEFT JOIN     (\r

    \                         SELECT DISTINCT gorsdav_pk_parenttab AS major_id, gorsdav_value AS concentracion\r

    \                                   FROM (\r

    \                                         SELECT gor2.*\r

    \                                         FROM     (\r

    \                                                     SELECT *, ROW_NUMBER() OVER(PARTITION BY gorsdav_pk_parenttab, gorsdav_value, gorsdav_table_name, gorsdav_attr_name ORDER BY last_updated DESC ) AS rn\r

    \                                                     FROM gorsdav \r

    \                                                    ) gor2\r

    \                                        WHERE rn = 1\r

    \                                        )\r

    \                                   WHERE gorsdav_table_name = 'STVMAJR'\r

    \                                        AND gorsdav_attr_name = 'NOM_CONCEN' \r

    \                                        --AND  gorsdav_pk_parenttab = 'C553'\r

    \                    )nm\r

    \          ON    shrdgmr.shrdgmr_majr_code_1 = nm.major_id\r

    \      LEFT JOIN   (\r

    \                        SELECT *\r

    \                        FROM (\r

    \                                    SELECT *, ROW_NUMBER() OVER(PARTITION BY spbpers_pidm ORDER BY last_updated DESC) AS rn\r

    \                                    FROM spbpers\r

    \                              )\r

    \                        WHERE rn = 1\r

    \                  ) spbpers\r

    \            ON    shrdgmr.shrdgmr_pidm = spbpers.spbpers_pidm"
checkpoint:
  mode: auto
input:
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
id: output_7
template: output
templateVersion: 4.0.0
name: gold_dev.estudiante.graduaciones
position:
  x: 593.768307078782
  y: 387.51056975013023
description:
  text: Save or update data in a specified table in overwrite mode with fast CSV overwrite enabled.
  hash: "74809585"
previewCodeHash: 669dbce0bcbd219e
codegenHash: 3ffb65aedbea9b19
updatedAt: 1792081077938
config:
  output_type: table
  catalog: gold_dev
  schema: estudiante
  table_name: graduaciones
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_6
    input_port: data
    output_port: result
