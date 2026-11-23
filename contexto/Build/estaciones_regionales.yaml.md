# estaciones_regionales  (Build)

id: source_0
template: source
templateVersion: 3.0.0
name: centros_y_estaciones_regionales_uc
position:
  x: -29
  y: 15.5
description:
  text: "Load data from a configured source: file, table, or managed cloud file, ensuring exactly one source type is selected."
  hash: 7327fe4f
previewCodeHash: 16116aa27708d473
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792007917582
config:
  table_source:
    tableName: silver_dev.rcer.centros_y_estaciones_regionales_uc
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: roles_rcer
position:
  x: -26
  y: 262.5
description:
  text: Load data from a specified table.
  hash: b356a36c
previewCodeHash: 145798e99f4f420e
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792007945435
config:
  table_source:
    tableName: silver_dev.rcer.roles_rcer
checkpoint:
  mode: auto
input: []

---
id: sql_2
template: sql
templateVersion: 1.0.0
name: tabla_principal_estaciones_regionales
position:
  x: 314
  y: 117
description:
  text: Select and transform academic roles with regional station info, filtering to 'Academic Member' and 'Director' roles only.
  hash: 925c13ae
previewCodeHash: d3c761f3b1b57f5f
codegenHash: 93d0fe419523af76
updatedAt: 1792419813280
previewMode: full
config:
  query: "SELECT \r

    CAST(r.centro_estacion_rol AS STRING) AS id_estacion_regional,\r

    sha2(concat_ws('|',\r

    \            cyeru.rcer_nombre_en_espaniol,\r

    \            r.rol_rcer,\r

    \            r.estado_rol,\r

    \            CAST(r.fecha_inicio_rol AS STRING),\r

    \            CAST(r.fecha_termino_rol AS STRING) \r

    \        ), 256) AS huella_registro,\r

    CASE\r

    WHEN len(replace(replace(TRIM(BOTH FROM r.rut_rol), '}', ''), '{', '')) < 6 THEN NULL\r

    ELSE CAST(substring(replace(replace(TRIM(BOTH FROM r.rut_rol), '}', ''), '{', ''), 1, len(replace(replace(TRIM(BOTH FROM r.rut_rol), '}', ''), '{', '')) - 2) AS BIGINT)\r

    END AS rut_academico,\r

    CASE\r

    WHEN len(replace(replace(TRIM(BOTH FROM r.rut_rol), '}', ''), '{', '')) < 6 THEN NULL\r

    ELSE CAST(right(replace(replace(TRIM(BOTH FROM r.rut_rol), '}', ''), '{', ''), 1) AS STRING)\r

    END AS dv_academico,\r

    CAST(cyeru.rcer_nombre_en_espaniol AS STRING) AS nombre_estacion_regional,\r

    CAST(CASE\r

    \        WHEN r.rol_rcer = \"Académico Miembro\" then \"Académico miembro\"\r

    \        ELSE r.rol_rcer\r

    \        END AS STRING) AS rol_academico,\r

    CAST(CASE\r

    \        WHEN r.estado_rol = \"No Vigente\" THEN \"No vigente\"\r

    \        ELSE r.estado_rol\r

    \        END AS STRING) AS vigencia_rol,\r

    CAST(r.fecha_inicio_rol AS DATE) AS fecha_inicio_rol,\r

    CAST(r.fecha_termino_rol AS DATE) AS fecha_termino_rol,\r

    CAST(\"Airtable VRIP\" AS STRING) AS fuente_origen,\r

    CAST(NULL AS TIMESTAMP) AS fecha_creacion,\r

    CAST(NULL AS TIMESTAMP) AS fecha_actualizacion,\r

    CAST(NULL AS TIMESTAMP) AS fecha_creacion_origen,\r

    CAST(NULL AS TIMESTAMP) AS fecha_actualizacion_origen\r

    FROM (SELECT *\r

    \         FROM (\r

    \                SELECT *,\r

    \                       RANK() OVER(PARTITION BY centro_estacion_rol, rut_rol ORDER BY fecha_actualizacion_silver) AS rn\r

    \                FROM silver_dev.rcer.roles_rcer\r

    \                )\r

    \        WHERE rn = 1\r

    \        ) r\r

    \     LEFT JOIN (\r

    \                SELECT *\r

    \                FROM (\r

    \                        SELECT *,\r

    \                                RANK() OVER(PARTITION BY id ORDER BY fecha_actualizacion_silver) AS rn\r

    \                        FROM silver_dev.rcer.centros_y_estaciones_regionales_uc\r

    \                        ) \r

    \                WHERE rn = 1\r

    \                ) cyeru ON r.centro_estacion_rol = cyeru.id\r

    WHERE r.rol_rcer in (\"Académico Miembro\", \"Director\") OR r.rol_rcer IS NULL\r

    ORDER BY \r

    CONCAT(id_estacion_regional, '-', rut_academico, '-', rol_academico)\r

    \  --Filtro para PA\r

    \  --WHERE r.rol_rcer IS NOT NULL"
checkpoint:
  mode: auto
input:
  - node: source_1
    input_port: data
    output_port: data
  - node: source_0
    input_port: data
    output_port: data

---
id: output_3
template: output
templateVersion: 4.0.0
name: gold_dev.academico.estaciones_regionales
position:
  x: 687.543484320802
  y: 116.97580465323685
description:
  text: Save data as a table named estaciones_regionales in gold_dev.academico schema by overwriting existing data, using fast CSV overwrite if applicable.
  hash: faf3ec14
previewCodeHash: 4ad937e3d91c1815
codegenHash: f501021499cad43f
updatedAt: 1792092230544
config:
  output_type: table
  catalog: gold_dev
  schema: academico
  table_name: estaciones_regionales
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_2
    input_port: data
    output_port: result
