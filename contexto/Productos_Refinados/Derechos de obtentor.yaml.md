# Derechos de obtentor  (Productos_Refinados)

id: source_a3f1b8c2
template: source
templateVersion: 2.0.0
name: variedades_vegetales_uc
position:
  x: 0
  y: 0
description:
  text: Select all data from the specified table silver_dev.dtd__patentes.variedades_vegetales_uc.
  hash: aa0a425f
previewCodeHash: 907e1ab5c6e5afe6
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.dtd__patentes.variedades_vegetales_uc
input: []

---
id: source_d7e4c9a1
template: source
templateVersion: 2.0.0
name: personas
position:
  x: 0
  y: 145
description:
  text: Retrieve all data from the personas table.
  hash: 47cd00a3
previewCodeHash: 15fc9cc3f6943e27
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.dtd__patentes.personas
input: []

---
id: sql_b2c8e5f3
template: sql
templateVersion: 1.0.0
name: derechos_obtentor
position:
  x: 260
  y: 70
description:
  text: Create a unique ID by combining internal reference and personal ID, join two tables to enrich data, and select distinct columns related to plant variety registrations with source and status information.
  hash: 1c4fe203
previewCodeHash: 74ae0d208f1fe8c9
codegenHash: 93d0fe419523af76
updatedAt: 1793197724619
previewMode: full
config:
  query: |
    WITH base AS (
        SELECT DISTINCT
            CONCAT(ve.referencia_interna, '-', REPLACE(SPLIT(p.rut, '-')[0], '.', '')) AS id_unico,
            CAST(ve.referencia_interna AS STRING) AS id_interno,
            CAST(REPLACE(SPLIT(p.rut, '-')[0], '.', '') AS BIGINT) AS rut_academico,
            CAST(REPLACE(SPLIT(p.rut, '-')[1], '.', '') AS STRING) AS dv_academico,
            CAST( ve.facultad_principal AS STRING) AS unidad_academica,
            cast(ve.departamento_u_otras_facultades AS STRING ) AS unidades_secundarias,  
            CAST(ve.anio_de_presentacion AS INTEGER) AS anio_presentacion_tramite,
            CAST(ve.pais AS STRING) AS pais_tramite,
            CAST(ve.estado_proceso_registro AS STRING) AS estado_tramite,
            CAST(
                CASE
                    WHEN ve.estado_proceso_registro = 'Concedida' THEN 'Vigente'
                    ELSE 'No vigente'
                END AS STRING
            ) AS vigencia_derecho,
            CAST(ve.fecha_de_inscripcion AS DATE) AS fecha_inscripcion_tramite,
            CAST(ve.n_de_inscripcion AS STRING) AS numero_inscripcion_tramite,
            CAST(ve.nombre_variedad AS STRING) AS nombre_variedad_vegetal,
            CAST(ve.especie_de_la_variedad_nombre_comun AS STRING) AS nombre_comun_especie_variedad,
            sha2(concat_ws('|',
                ve.anio_de_presentacion,
                ve.pais,
                ve.estado_proceso_registro,
                ve.fecha_de_inscripcion,
                ve.n_de_inscripcion,
                ve.nombre_variedad,
                ve.especie_de_la_variedad_nombre_comun
            ), 256) AS huella_registro,
            'Airtable VRIP' AS fuente_origen,
            CAST(NULL AS TIMESTAMP) AS fecha_creacion,
            CAST(NULL AS TIMESTAMP) AS fecha_actualizacion,
            CAST(NULL AS TIMESTAMP) AS fecha_creacion_origen,
            CAST(NULL AS TIMESTAMP) AS fecha_actualizacion_origen
        FROM (
            SELECT ve.*,
                obtentor_id
            FROM variedades_vegetales_uc ve
                LATERAL VIEW EXPLODE(
                    from_json(ve.obtentores_agrupados_link, 'ARRAY<STRING>')
                ) exp AS obtentor_id
        ) ve
            JOIN personas p
            ON ve.obtentor_id = p.id
    )
    SELECT
        id_interno,
        
        huella_registro,
        rut_academico,
        dv_academico,
        unidad_academica,
        unidades_secundarias, 
        anio_presentacion_tramite,
        pais_tramite,
        estado_tramite,
        vigencia_derecho,
        fecha_inscripcion_tramite,
        numero_inscripcion_tramite,
        nombre_variedad_vegetal,
        nombre_comun_especie_variedad,
        
        fuente_origen,
        fecha_creacion,
        fecha_actualizacion,
        fecha_creacion_origen,
        fecha_actualizacion_origen
    FROM base
input:
  - node: source_a3f1b8c2
    input_port: data
    output_port: data
  - node: source_d7e4c9a1
    input_port: data
    output_port: data

---
id: output_3
template: output
templateVersion: 4.0.0
name: gold_dev.academico.derechos_obtentor
position:
  x: 538.3203125
  y: 71.140625
description:
  text: Overwrite the table derechos_obtentor in the gold_dev.security_prueba catalog and schema with new data.
  hash: "18488399"
codegenHash: 8cd4a21ee417df79
previewMode: "1000"
config:
  output_type: table
  catalog: gold_dev
  schema: academico
  table_name: derechos_obtentor
  write_mode: overwrite
input:
  - node: sql_b2c8e5f3
    input_port: data
    output_port: result
