# Derechos_autor  (Productos_Refinados)

id: source_c4a2e7b1
template: source
templateVersion: 2.0.0
name: registros_ddaa
position:
  x: 15
  y: -48.87501907348633
description:
  text: Read all data from a specific table.
  hash: 46379f6e
previewCodeHash: 841f27819c39a61e
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.dtd__patentes.registros_ddaa
input: []

---
id: source_f8d3b6a9
template: source
templateVersion: 2.0.0
name: personas
position:
  x: 0
  y: 145
description:
  text: Read all data from the specified table.
  hash: 42a123a5
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.dtd__patentes.personas
input: []

---
id: sql_e1a7c3d5
template: sql
templateVersion: 1.0.0
name: derechos_autor
position:
  x: 260
  y: 70
description:
  text: Create a combined view of internal authors and their protected works with detailed info and unique identifiers.
  hash: 7164533c
previewCodeHash: 8a718c968540a754
codegenHash: 93d0fe419523af76
previewMode: "1000"
config:
  query: |
    WITH base AS (
        SELECT DISTINCT
            CONCAT(r.id_interno, '-', REPLACE(SPLIT(p.rut, '-')[0], '.', '')) AS llave_derecho_autor,
            CAST(r.id_interno AS STRING) AS id_interno_derecho_autor,
            CAST(REPLACE(SPLIT(p.rut, '-')[0], '.', '') AS BIGINT) AS rut_academico,
            CAST(REPLACE(SPLIT(p.rut, '-')[1], '.', '') AS STRING) AS dv_academico,
            cast(r.n_registro as string) as numero_registro_derecho_autor,
            CONCAT(UPPER(LEFT(r.categoria, 1)), LOWER(SUBSTRING(r.categoria, 2))) AS categoria_producto_protegido,
            CONCAT(UPPER(LEFT(r.titulo_de_la_obra, 1)), LOWER(SUBSTRING(r.titulo_de_la_obra, 2))) AS titulo_obra,
            CAST(r.facultad_principal AS STRING) AS unidad_principal,
            CAST(r.facultades_instituciones_secundarias AS STRING) AS unidades_instituciones_secundarias,
            CAST(r.fecha_de_registro AS DATE) AS fecha_registro_derecho_autor,
            CAST(NULL AS TIMESTAMP) AS fecha_creacion,
            CAST(NULL AS TIMESTAMP) AS fecha_actualizacion,
            CAST(NULL AS TIMESTAMP) AS fecha_creacion_origen,
            CAST(NULL AS TIMESTAMP) AS fecha_actualizacion_origen,
            'Airtable VRIP' AS fuente_origen,
            sha2(concat_ws('|',r.n_registro,r.categoria,r.titulo_de_la_obra,r.facultad_principal,
            r.facultades_instituciones_secundarias,CAST(r.fecha_de_registro AS STRING) ),256) as huella_registro
        FROM registros_ddaa r
            INNER JOIN personas p
            ON ARRAY_CONTAINS(FROM_JSON(r.autores_internos, 'ARRAY<STRING>'), p.id)
    )
    SELECT
        id_interno_derecho_autor,
        huella_registro,
        rut_academico,
        dv_academico,
        numero_registro_derecho_autor,
        categoria_producto_protegido,
        titulo_obra,
        unidad_principal,
        unidades_instituciones_secundarias,
        fecha_registro_derecho_autor,
        fecha_creacion,
        fecha_actualizacion,
        fecha_creacion_origen,
        fecha_actualizacion_origen,
        fuente_origen
    FROM base
input:
  - node: source_c4a2e7b1
    input_port: data
    output_port: data
  - node: source_f8d3b6a9
    input_port: data
    output_port: data

---
id: output_3
template: output
templateVersion: 4.0.0
name: gold_dev.academico.derechos_autor
position:
  x: 520
  y: 70
description:
  text: Overwrite a table named derechos_autor in gold_dev.academico with new data.
  hash: 03fbdaed
previewCodeHash: 7720cdd22468716f
codegenHash: 8cd4a21ee417df79
previewMode: full
config:
  output_type: table
  catalog: gold_dev
  schema: academico
  table_name: derechos_autor
  write_mode: overwrite
input:
  - node: sql_e1a7c3d5
    input_port: data
    output_port: result
