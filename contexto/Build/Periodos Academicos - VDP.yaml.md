# Periodos Academicos - VDP  (Build)

id: source_0
template: source
templateVersion: 3.0.0
name: stvterm
position:
  x: 143.79998779296875
  y: 114.9000015258789
description:
  text: Read data from a specified table in the data lake.
  hash: 9f1d9502
previewCodeHash: 675e64243790a12d
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792073924495
config:
  table_source:
    tableName: silver_dev.saturn.stvterm
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: gtvsdax
position:
  x: 147.0062255859375
  y: 267.4093780517578
description:
  text: Read data from a specified table.
  hash: 23328f29
previewCodeHash: c0932a7ea21edafb
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792073946598
config:
  table_source:
    tableName: silver_dev.general.gtvsdax
checkpoint:
  mode: auto
input: []

---
id: sql_2
template: sql
templateVersion: 1.0.0
name: creacion de tabla
position:
  x: 438.0062255859375
  y: 178.4093780517578
description:
  text: Get academic periods with start and end dates, mark current period, and show execution date.
  hash: 4ecd8919
previewCodeHash: 070c76b3bfe30a9e
codegenHash: 93d0fe419523af76
updatedAt: 1793733269544
config:
  query: "SELECT\r

    \        CAST(stvterm.stvterm_code AS int) AS periodo_academico,\r

    \        CAST(LEFT(stvterm.stvterm_code, 4) AS int) AS ano,\r

    \        CAST(RIGHT(stvterm.stvterm_code, 2) AS int) AS semestre,\r

    \        CASE\r

    \            WHEN stvterm.stvterm_code like '%24'\r

    \            AND datediff(day, stvterm.stvterm_start_date , stvterm.stvterm_end_date) > 31\r

    \                THEN DATEADD(day, -30, stvterm.stvterm_end_date)\r

    \            ELSE stvterm.stvterm_start_date\r

    \        END AS fecha_inicio,\r

    \        stvterm.stvterm_end_date AS fecha_termino,\r

    \        CASE \r

    \             WHEN gtvsdax.gtvsdax_external_code IS NOT NULL THEN 1 \r

    \             ELSE 0\r

    \        END AS periodo_actual,\r

    \        getdate() as fecha_ultima_ejecucion \r

    \    FROM (SELECT stvterm_1.*\r

    \          FROM stvterm stvterm_1\r

    \               INNER JOIN (\r

    \                           SELECT stvterm_code, MAX(last_updated) AS last_updated\r

    \                           FROM stvterm \r

    \                           GROUP BY stvterm_code\r

    \                           ) stvterm_2\r

    \                      ON  stvterm_1.stvterm_code = stvterm_2.stvterm_code\r

    \                        AND stvterm_1.last_updated = stvterm_2.last_updated\r

    \           ) stvterm\r

    \          LEFT JOIN (SELECT gtvsdax_1.*\r

    \                     FROM gtvsdax gtvsdax_1\r

    \                          INNER JOIN (\r

    \                                      SELECT gtvsdax_external_code, MAX(last_updated) AS last_updated\r

    \                                      FROM gtvsdax\r

    \                                      WHERE gtvsdax_internal_code = 'PERACADVIG'\r

    \                                      GROUP BY gtvsdax_external_code\r

    \                                      ) gtvsdax_2\r

    \                                  ON  gtvsdax_1.gtvsdax_external_code = gtvsdax_2.gtvsdax_external_code\r

    \                                    AND gtvsdax_1.last_updated = gtvsdax_2.last_updated\r

    \                     ) gtvsdax\r

    \              ON stvterm.stvterm_code = gtvsdax.gtvsdax_external_code\r

    \    WHERE\r

    \        '195000' < stvterm.stvterm_code\r

    \        AND stvterm.stvterm_code < '210000'"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
  - node: source_1
    input_port: data
    output_port: data

---
id: output_3
template: output
templateVersion: 4.0.0
name: gold_dev.estudiante.periodos_academicos
position:
  x: 703.2273751971223
  y: 177.20196522287674
description:
  text: Create or replace a table in gold_dev.estudiante named periodos_academicos by overwriting with the input data.
  hash: 127fad04
previewCodeHash: c6d843c243d8008b
codegenHash: 3ffb65aedbea9b19
updatedAt: 1792074056110
config:
  output_type: table
  catalog: gold_dev
  schema: estudiante
  table_name: periodos_academicos
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_2
    input_port: data
    output_port: result
