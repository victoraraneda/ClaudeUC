# estadias_investigacion  (Productos_Refinados)

id: source_0
template: source
templateVersion: 3.0.0
name: activity_instances
position:
  x: -272.4638992171559
  y: 304.35269252926076
description:
  text: Read data from a specified table in the catalog.
  hash: 1690ea00
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792441222629
config:
  table_source:
    tableName: silver_dev.portafolio.activity_instances
checkpoint:
  mode: auto
input: []

---
id: source_3
template: source
templateVersion: 3.0.0
name: activity_instance_field_values
position:
  x: -271.6995116265569
  y: 470.2531679520561
description:
  text: Read data from source table 'silver_dev.portafolio.activity_instance_field_values'.
  hash: 4ed9fe52
previewCodeHash: af8fc157db2023e1
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792441289462
config:
  table_source:
    tableName: silver_dev.portafolio.activity_instance_field_values
checkpoint:
  mode: auto
input: []

---
id: source_4
template: source
templateVersion: 3.0.0
name: choices
position:
  x: -273.54615090996015
  y: 645.6408598716729
description:
  text: Read data from a table named 'silver_dev.portafolio.choices'.
  hash: 851e4e33
previewCodeHash: de03d63dfee56463
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792441302924
config:
  table_source:
    tableName: silver_dev.portafolio.choices
checkpoint:
  mode: auto
input: []

---
id: source_5
template: source
templateVersion: 3.0.0
name: users
position:
  x: -265.8816135971224
  y: 119.98201981814574
description:
  text: Read data from the table silver_dev.portafolio.users.
  hash: 38f2c228
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792441307910
config:
  table_source:
    tableName: silver_dev.portafolio.users
checkpoint:
  mode: auto
input: []

---
id: source_6
template: source
templateVersion: 3.0.0
name: user_activity_rels
position:
  x: -266.4993281631623
  y: -61.17903231954592
description:
  text: Read data from the table 'silver_dev.portafolio.user_activity_rels'.
  hash: 54164d65
codegenHash: f836ccce6b5bf6bc
updatedAt: 1792441313751
previewMode: full
config:
  table_source:
    tableName: silver_dev.portafolio.user_activity_rels
checkpoint:
  mode: auto
input: []

---
id: sql_5
template: sql
templateVersion: 1.0.0
name: tabla_completa_estadias_investigacion
position:
  x: 236.73270807003763
  y: 311.2608443308956
description:
  text: Combine multiple data sources to create a deduplicated list of academic activities, including parsed institution and country details, funding info, and relevant timestamps.
  hash: ea61f41f
previewCodeHash: 19c15665f50826f3
codegenHash: 93d0fe419523af76
updatedAt: 1792683103273
config:
  query: "WITH base AS (\r

    \  SELECT\r

    \  CAST(ai.id AS BIGINT) AS activity_instance_id, -- as primary key\r

    \       --HUELLA DE REGISTRO\r

    \  sha2(concat_ws('|',\r

    \            CAST(c3.value AS STRING),\r

    \            CAST(c4.value AS STRING),\r

    \            CAST(fields.fecha_inicio_estadia AS STRING),\r

    \            CAST(fields.fecha_termino_estadia AS STRING),\r

    \            CAST(fields.fuente_financiamiento AS STRING),\r

    \            CAST(c.value AS STRING),\r

    \            CAST(c2.value AS STRING),\r

    \            CAST(fields.sub_area_ocde AS STRING),\r

    \            CAST(fields.area_impacto_ods AS STRING),\r

    \            CAST(fields.descripcion_estadia AS STRING)\r

    \        ), 256) as huella_registro,\r

    \    CAST(REPLACE(SPLIT(u.rut, '-')[0], '.', '') AS BIGINT) AS rut_academico,\r

    \    CAST(REPLACE(SPLIT(u.rut, '-')[1], '-', '') AS STRING) AS dv_academico,\r

    \    CAST(c3.value AS STRING) AS institucion_estadia,\r

    \    CAST(c4.value AS STRING) AS pais_institucion_estadia,\r

    \    CAST(fields.fuente_financiamiento AS STRING) AS fuente_financiamiento,\r

    \    --CAST(fields.id_institucion_financiamiento AS INT) AS id_institucion_financiamiento,\r

    \    CAST(c.value AS STRING)  AS institucion_financiamiento,\r

    \    CAST(c2.value AS STRING) AS pais_institucion_financiamiento, \r

    \    CAST(fields.sub_area_ocde AS STRING) AS sub_area_ocde,\r

    \    CAST(fields.area_impacto_ods AS STRING) AS area_impacto_ods,\r

    \    CAST(fields.fecha_inicio_estadia AS DATE) AS fecha_inicio_estadia,\r

    \    CAST(fields.fecha_termino_estadia AS DATE) AS fecha_termino_estadia,\r

    \    CAST(fields.descripcion_estadia AS STRING) AS descripcion_estadia,\r

    \  -- case\r

    \    CASE ai.ownership_status\r

    \    WHEN 0 THEN 'Sistema institucional'\r

    \    WHEN 1 THEN 'Académico'\r

    \    WHEN 2 THEN 'DEPRECADO'\r

    \    WHEN 3 THEN 'Gestor de datos'\r

    \    ELSE CAST(ai.ownership_status AS STRING) END AS ingresado_por,\r

    \    CAST(\"Portafolio Académico\" AS STRING) AS fuente_origen,\r

    \    CAST(ai.created_at AS TIMESTAMP) AS fecha_creacion_origen,\r

    \    CAST(ai.updated_at AS TIMESTAMP) AS fecha_actualizacion_origen,\r

    \    CAST(NULL AS TIMESTAMP) AS fecha_creacion, \r

    \    CAST(NULL AS TIMESTAMP) AS fecha_actualizacion \r

    \  FROM silver_dev.portafolio.activity_instances ai\r

    \  JOIN \r

    \  (SELECT * FROM \r

    \    (SELECT *, row_number() over(partition by activity_instance_id order by fecha_actualizacion_silver DESC) AS rn\r

    \                          from silver_dev.portafolio.user_activity_rels\r

    \                          ) as s\r

    \          where s.rn = 1\r

    \          ) ur\r

    \            ON ai.id = ur.activity_instance_id\r

    \  JOIN silver_dev.portafolio.users u  \r

    \  ON ur.user_id = u.id\r

    \  LEFT JOIN (\r

    \    SELECT\r

    \      activity_instance_id,\r

    \      MAX(CASE WHEN activity_field_id = 759 THEN value END) AS institucion_estadia,\r

    \      --MAX(CASE WHEN activity_field_id = 760 THEN value END) AS pais_estadia,\r

    \      MAX(CASE WHEN activity_field_id = 761 THEN value END) AS fuente_financiamiento,\r

    \      MAX(CASE WHEN activity_field_id = 762 THEN value END) AS id_institucion_financiamiento,\r

    \      MAX(CASE WHEN activity_field_id = 764 THEN value END) AS sub_area_ocde,\r

    \      MAX(CASE WHEN activity_field_id = 765 THEN value END) AS area_impacto_ods,\r

    \      MAX(CASE WHEN activity_field_id = 766 THEN value END) AS fecha_inicio_estadia,\r

    \      MAX(CASE WHEN activity_field_id = 767 THEN value END) AS fecha_termino_estadia,\r

    \      MAX(CASE WHEN activity_field_id = 935 THEN value END) AS descripcion_estadia\r

    \    FROM silver_dev.portafolio.activity_instance_field_values\r

    \    WHERE activity_field_id IN (759,761, 762, 764, 765, 766, 767, 935)\r

    \    GROUP BY activity_instance_id\r

    \  ) fields ON fields.activity_instance_id = ai.id\r

    \  LEFT JOIN silver_dev.portafolio.choices c\r

    \    ON fields.id_institucion_financiamiento = c.id\r

    \  LEFT JOIN silver_dev.portafolio.choices c2\r

    \    ON c.sub_choice_id = c2.id\r

    \  LEFT JOIN silver_dev.portafolio.choices c3\r

    \   ON c3.id = fields.institucion_estadia\r

    \  LEFT JOIN silver_dev.portafolio.choices c4\r

    \  on c4.id = c3.sub_choice_id\r

    \  WHERE ai.activity_template_id = 80\r

    \    AND  ai.is_local == 'false' \r

    ),\r

    dedup AS (\r

    \  SELECT * EXCEPT (rn)\r

    \  FROM (\r

    \    SELECT *, ROW_NUMBER() OVER (PARTITION BY activity_instance_id, rut_academico ORDER BY fecha_actualizacion_origen DESC) AS rn\r

    \    FROM base\r

    \  ) WHERE rn = 1\r

    )\r

    SELECT\r

    \  activity_instance_id,\r

    \  huella_registro,\r

    \  rut_academico,\r

    \  dv_academico,\r

    \r

    \ -- ── Instituciones parseadas: ARRAY<STRING> ───────────────────────────────\r

    \  -- Prioridad: NULL/vago → slash → y/e conector → coma_multi → coma_estruct → single\r

    \  CASE\r

    \    WHEN institucion_estadia IS NULL THEN NULL\r

    \r

    \    -- 1. Slash\r

    \    WHEN institucion_estadia LIKE '%/%'\r

    \      THEN FILTER(\r

    \             TRANSFORM(\r

    \               SPLIT(REGEXP_REPLACE(TRIM(institucion_estadia), '\\\\s*/\\\\s*', '|'), '\\\\|'),\r

    \               x -> RTRIM(', ', TRIM(x))\r

    \             ),\r

    \             x -> LENGTH(x) > 0\r

    \           )\r

    \r

    \    -- 2. y/e ante keyword de institución (case-insensitive)\r

    \    WHEN institucion_estadia RLIKE '(?i)\\\\s+(y|e)\\\\s+(la |el |las |los )?(Universidad|University|Universidade|Université|Universitat|Università|Universität|Institut|Instituto|Institute|Laboratorio|Archivo|Biblioteca|College|Museum|Museo|Centre|Centro|Foundation|Fondation|Fundaci.n|Academy|Academia|École|Ecole|Scuola|School)'\r

    \      THEN FILTER(\r

    \             TRANSFORM(\r

    \               SPLIT(institucion_estadia, '(?i)\\\\s+(?:y|e)\\\\s+(?=(?:la |el |las |los )?(?:Universidad|University|Universidade|Université|Universitat|Università|Universität|Institut|Instituto|Institute|Laboratorio|Archivo|Biblioteca|College|Museum|Museo|Centre|Centro|Foundation|Fondation|Fundaci.n|Academy|Academia|École|Ecole|Scuola|School))'),\r

    \               x -> RTRIM(', ', TRIM(x))\r

    \             ),\r

    \             x -> LENGTH(x) > 0\r

    \           )\r

    \r

    \    -- 3. Coma entre entidades del mismo tipo\r

    \    WHEN institucion_estadia RLIKE '(?i)(Archivo|Biblioteca).{1,200},\\\\s*(Archivo|Biblioteca)'\r

    \      OR institucion_estadia RLIKE '(?i)Laboratorio.{1,400},\\\\s*Laboratorio'\r

    \      OR institucion_estadia RLIKE '(?i)(Universidad|University).{1,300},\\\\s*(Universidad|University)'\r

    \      THEN FILTER(\r

    \             TRANSFORM(\r

    \               SPLIT(institucion_estadia, '(?i),\\\\s*(?=(?:Archivo|Biblioteca|Laboratorio|Universidad|University))'),\r

    \               x -> RTRIM(', ', TRIM(x))\r

    \             ),\r

    \             x -> LENGTH(x) > 0\r

    \           )\r

    \r

    \    -- 4. Coma estructural [Depto, Universidad] o sin separador → 1 institución\r

    \    ELSE ARRAY(RTRIM(', ', TRIM(institucion_estadia)))\r

    \  END AS institucion_estadia, \r

    \  \r

    \  -- ── País de estadía: ARRAY<STRING> ────────────────────────────────\r

    \  -- Prioridad: NULL/vago → guión → 'y' conector → coma estructural → single\r

    \  -- Nota: nombres de país con guión (ej. Timor-Leste) se dividirían\r

    \  --       incorrectamente; no se detectan en este dataset.\r

    \  CASE\r

    \    WHEN pais_institucion_estadia IS NULL THEN NULL\r

    \r

    \    -- 1. Guión (con o sin espacios): ESPAÑA-HUNGRIA, China - Hong kong\r

    \    WHEN pais_institucion_estadia LIKE '%-%'\r

    \      THEN FILTER(\r

    \             TRANSFORM(\r

    \               SPLIT(pais_institucion_estadia, '\\\\s*-\\\\s*'),\r

    \               x -> RTRIM(', ', TRIM(x))\r

    \             ),\r

    \             x -> LENGTH(x) > 0\r

    \           )\r

    \r

    \    -- 2. 'y' conector: Grecia y España, Italia y España\r

    \    WHEN pais_institucion_estadia RLIKE '(?i)\\\\s+y\\\\s+'\r

    \      THEN FILTER(\r

    \             TRANSFORM(\r

    \               SPLIT(pais_institucion_estadia, '(?i)\\\\s+y\\\\s+'),\r

    \               x -> RTRIM(', ', TRIM(x))\r

    \             ),\r

    \             x -> LENGTH(x) > 0\r

    \           )\r

    \    -- 3. Coma estructural (ciudad, país) o sin separador → 1 elemento\r

    \    ELSE ARRAY(RTRIM(', ', TRIM(pais_institucion_estadia)))\r

    \  END AS pais_institucion_estadia,\r

    \  fecha_inicio_estadia,\r

    \  fecha_termino_estadia,\r

    \  CASE\r

    \    WHEN fuente_financiamiento IS NULL\r

    \      THEN NULL\r

    \    ELSE ARRAY(TRIM(fuente_financiamiento))\r

    \  END AS fuente_financiamiento,\r

    \  -- ── Institución financiadora: id (ARRAY<INT>), nombre y país (ARRAY<STRING>) ──\r

    \  --CASE\r

    \   -- WHEN id_institucion_financiamiento IS NULL THEN NULL\r

    \  --  ELSE ARRAY(id_institucion_financiamiento)\r

    \ -- END AS id_institucion_financiamiento,\r

    \  CASE\r

    \    WHEN institucion_financiamiento IS NULL THEN NULL\r

    \    ELSE ARRAY(institucion_financiamiento)\r

    \  END AS institucion_financiamiento,\r

    \  CASE\r

    \    WHEN pais_institucion_financiamiento IS NULL THEN NULL\r

    \    ELSE ARRAY(pais_institucion_financiamiento)\r

    \  END AS pais_institucion_financiamiento,\r

    \  CASE\r

    \    WHEN sub_area_ocde IS NULL THEN NULL\r

    \    ELSE ARRAY(sub_area_ocde)\r

    \  END AS sub_area_ocde,\r

    \  CASE\r

    \    WHEN area_impacto_ods IS NULL THEN NULL\r

    \    ELSE ARRAY(area_impacto_ods)\r

    \  END AS area_impacto_ods,\r

    \  descripcion_estadia,\r

    \  ingresado_por,\r

    \  fuente_origen,\r

    \  fecha_creacion_origen,\r

    \  fecha_actualizacion_origen,\r

    \  fecha_creacion,\r

    \  fecha_actualizacion\r

    FROM dedup\r

    \r

    \r

    \r

    \r\n"
checkpoint:
  mode: auto
input:
  - node: source_6
    input_port: data
    output_port: data
  - node: source_5
    input_port: data
    output_port: data
  - node: source_0
    input_port: data
    output_port: data
  - node: source_4
    input_port: data
    output_port: data
  - node: source_3
    input_port: data
    output_port: data

---
id: output_6
template: output
templateVersion: 4.0.0
name: gold_dev.academico.estadias_investigacion
position:
  x: 607.11667545673
  y: 313.016454150167
description:
  text: Save data as or overwrite a table named estadias_investigacion in gold_dev.academico schema.
  hash: 4e3f7e61
previewCodeHash: 051d01474ca3396f
codegenHash: 3ffb65aedbea9b19
updatedAt: 1792525498110
config:
  output_type: table
  catalog: gold_dev
  schema: academico
  table_name: estadias_investigacion
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_5
    input_port: data
    output_port: result
