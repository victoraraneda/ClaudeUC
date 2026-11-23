# Programas Academicos - VDP  (Build)

id: source_0
template: source
templateVersion: 3.0.0
name: smrprle
position:
  x: 0
  y: 620
description:
  text: Load data from a specified table.
  hash: 39e3e601
previewCodeHash: 4a2231afea30eed3
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793727570923
config:
  table_source:
    tableName: silver_dev.saturn.smrprle
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: govsdav
position:
  x: 0
  y: 465
description:
  text: Load data from a specified table.
  hash: 74642bae
previewCodeHash: 35f4f5da224ef656
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793727696249
config:
  table_source:
    tableName: silver_dev.baninst1.govsdav
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: stvlevl
position:
  x: 0
  y: 310
description:
  text: Read data from a specified table.
  hash: c01d758e
previewCodeHash: ea532f42b8aa5301
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793727772674
config:
  table_source:
    tableName: silver_dev.saturn.stvlevl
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
  y: 155
description:
  text: Read data from a specified table or managed file source.
  hash: b6fc7aad
previewCodeHash: fbb3be5de154808c
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793727796358
config:
  table_source:
    tableName: silver_dev.saturn.stvcoll
checkpoint:
  mode: auto
input: []

---
id: source_4
template: source
templateVersion: 3.0.0
name: stvdegc
position:
  x: 0
  y: 0
description:
  text: Retrieve data from a specified table.
  hash: 948c810b
previewCodeHash: f99a4abf2a8795d6
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793727832468
config:
  table_source:
    tableName: silver_dev.saturn.stvdegc
checkpoint:
  mode: auto
input: []

---
id: sql_6
template: sql
templateVersion: 1.0.0
name: construccion_tabla
position:
  x: 300
  y: 310
description:
  text: Get distinct academic programs with latest details, including level, unit, degree, career, and current execution date.
  hash: 145cc691
previewCodeHash: 5a26a0d766f8cd7b
codegenHash: 93d0fe419523af76
updatedAt: 1793728342448
previewMode: full
config:
  query: "SELECT DISTINCT\r

    \        smrprle.smrprle_program as id_programa_academico,\r

    \        govsdav_nom_programa.govsdav_value_as_char as programa_academico,\r

    \        cast(govsdav_duracion.govsdav_value_as_char as int) as cantidad_semestres,\r

    \        smrprle.smrprle_levl_code as id_nivel_academico,\r

    \        levl.stvlevl_desc as nivel_academico,\r

    \        smrprle.smrprle_coll_code as id_unidad_academica,\r

    \        coll.stvcoll_desc as unidad_academica,\r

    \        smrprle.smrprle_degc_code as id_grado_academico,\r

    \        degc.stvdegc_desc as grado_academico,\r

    \        carrera.id_carrera,\r

    \        carrera.carrera,\r

    \        getdate() as fecha_ultima_ejecucion \r

    \        --campus.govsdav_value_as_char as cod_campus\r

    \    from    (\r

    \             SELECT smrprle_1.*\r

    \             FROM smrprle smrprle_1\r

    \                  inner join  (\r

    \                              SELECT smrprle_program, MAX(last_updated) AS last_updated\r

    \                              FROM smrprle\r

    \                              GROUP BY smrprle_program\r

    \                              ) smrprle_2\r

    \                        ON  smrprle_1.smrprle_program = smrprle_2.smrprle_program\r

    \                            AND smrprle_1.last_updated = smrprle_2.last_updated\r

    \             ) smrprle\r

    \    left join (select govsdav_1.* \r

    \               from govsdav govsdav_1\r

    \               inner join (select govsdav_pk_parenttab, MAX(last_updated) AS last_updated\r

    \                           from govsdav\r

    \                           WHERE govsdav_table_name = 'SMRPRLE'\r

    \                                 and govsdav_attr_name = 'DURACION'\r

    \                           GROUP BY govsdav_pk_parenttab \r

    \                           ) govsdav_2\r

    \                      on  govsdav_1.govsdav_pk_parenttab = govsdav_2.govsdav_pk_parenttab\r

    \                WHERE govsdav_1.govsdav_table_name = 'SMRPRLE'\r

    \                      and govsdav_1.govsdav_attr_name = 'DURACION'\r

    \                ) govsdav_duracion\r

    \        on govsdav_duracion.govsdav_pk_parenttab = smrprle.smrprle_program\r

    \    left join  (\r

    \               select govsdav_11.* \r

    \               from govsdav govsdav_11\r

    \               inner join (select govsdav_rowid, MAX(last_updated) AS last_updated\r

    \                           from govsdav\r

    \                           WHERE govsdav_table_name = 'SMRPRLE'\r

    \                                  and govsdav_attr_name = 'NOM_PROGRAMA'\r

    \                                  --and govsdav_attr_prompt = 'Nombre de Programa'\r

    \                           GROUP BY govsdav_rowid\r

    \                           ) govsdav_22\r

    \                      on  govsdav_11.govsdav_rowid = govsdav_22.govsdav_rowid\r

    \                      WHERE govsdav_11.govsdav_table_name = 'SMRPRLE'\r

    \                            and govsdav_11.govsdav_attr_name = 'NOM_PROGRAMA'\r

    \                ) govsdav_nom_programa\r

    \        on govsdav_nom_programa.govsdav_pk_parenttab = smrprle.smrprle_program\r

    \    left join (select distinct \r

    \                a.govsdav_pk_parenttab as id_programa_academico, \r

    \                a.govsdav_value_as_char as id_carrera,\r

    \                b.govsdav_value_as_char as carrera\r

    \                FROM \r

    \                (select a.*\r

    \                        FROM govsdav a\r

    \                        INNER JOIN (select govsdav_rowid, MAX(last_updated) AS last_updated\r

    \                                    FROM govsdav\r

    \                                    GROUP BY govsdav_rowid) b\r

    \                              ON  a.govsdav_rowid = b.govsdav_rowid\r

    \                              AND a.last_updated = b.last_updated\r

    \                 WHERE\r

    \                        a.govsdav_table_name = \"SMRPRLE\"\r

    \                        AND a.govsdav_attr_name = 'STVDRES_CODE'\r

    \                        ) a\r

    \                INNER JOIN \r

    \                           (select a.*\r

    \                                 FROM govsdav a\r

    \                                 INNER JOIN (select govsdav_pk_parenttab, MAX(last_updated) AS last_updated\r

    \                                              FROM govsdav\r

    \                                             GROUP BY govsdav_pk_parenttab) b\r

    \                                    ON  a.govsdav_pk_parenttab = b.govsdav_pk_parenttab\r

    \                                    AND a.last_updated = b.last_updated\r

    \                            WHERE a.govsdav_table_name = 'STVDRES'\r

    \                                      AND a.govsdav_attr_name = 'NOM_CARRERA'\r

    \                        ) b\r

    \                        ON   a.govsdav_value_as_char = b.govsdav_pk_parenttab) carrera\r

    \        ON  smrprle.smrprle_program = carrera.id_programa_academico\r

    \   left join  (select stvlevl_1.*\r

    \               FROM stvlevl stvlevl_1 \r

    \               INNER JOIN (select stvlevl_code, MAX(last_updated) AS last_updated\r

    \                           from stvlevl \r

    \                           group by stvlevl_code) stvlevl_2 \r

    \                      ON   stvlevl_1.stvlevl_code = stvlevl_2.stvlevl_code\r

    \                      AND  stvlevl_1.last_updated = stvlevl_2.last_updated) levl\r

    \        ON smrprle.smrprle_levl_code = levl.stvlevl_code\r

    \   left join  (select stvcoll_1.*\r

    \               FROM stvcoll stvcoll_1 \r

    \               INNER JOIN (select stvcoll_code, MAX(last_updated) AS last_updated\r

    \                           from stvcoll \r

    \                           group by stvcoll_code) stvcoll_2 \r

    \                      ON   stvcoll_1.stvcoll_code = stvcoll_2.stvcoll_code\r

    \                      AND  stvcoll_1.last_updated = stvcoll_2.last_updated) coll\r

    \        ON smrprle.smrprle_coll_code = coll.stvcoll_code\r

    \   left join  (select stvdegc_1.*\r

    \               FROM stvdegc stvdegc_1 \r

    \               INNER JOIN (select stvdegc_code, MAX(last_updated) AS last_updated\r

    \                           from stvdegc\r

    \                           group by stvdegc_code) stvdegc_2 \r

    \                      ON   stvdegc_1.stvdegc_code = stvdegc_2.stvdegc_code\r

    \                      AND  stvdegc_1.last_updated = stvdegc_2.last_updated) degc\r

    \        ON smrprle.smrprle_degc_code = degc.stvdegc_code\r

    \   /*left join   ( \r

    \                SELECT *\r

    \                FROM   (SELECT a.*\r

    \                        FROM silver_dev.baninst1.govsdav a\r

    \                        INNER JOIN (SELECT govsdav_pk_parenttab, MAX(last_updated) AS last_updated\r

    \                                FROM silver_dev.baninst1.govsdav\r

    \                                GROUP BY govsdav_pk_parenttab) b\r

    \                        ON  a.govsdav_pk_parenttab = b.govsdav_pk_parenttab\r

    \                        AND a.last_updated = b.last_updated) a\r

    \                                        WHERE govsdav_table_name = \"STVDRES\"\r

    \                                        AND govsdav_attr_name = \"COD_CAMPUS\"\r

    \                ) campus\r

    \        on   smrprle.smrprle_camp_code = campus.govsdav_value_as_char*/"
checkpoint:
  mode: auto
input:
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
id: output_6
template: output
templateVersion: 4.0.0
name: gold_dev.estudiante.programas_academicos
position:
  x: 580.0722232831018
  y: 309.00632272026706
description:
  text: Write data to a table gold_dev.estudiante.programas_academicos, overwriting it if it exists.
  hash: 57b9562d
previewCodeHash: d92ef86e2a6b5717
codegenHash: 3ffb65aedbea9b19
updatedAt: 1793728357474
config:
  output_type: table
  catalog: gold_dev
  schema: estudiante
  table_name: programas_academicos
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_6
    input_port: data
    output_port: result
