# VDP - cubo_patentes_prioridad_ciencias_2030  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: patentes
position:
  x: -91.20001220703125
  y: 154.9000015258789
description:
  text: Load data from a specified table source.
  hash: e6eb22ec
previewCodeHash: d08f8efd2ee092a0
codegenHash: 134791cc9db215b1
updatedAt: 1793900464071
config:
  table_source:
    tableName: gold_dev.academico.patentes
checkpoint:
  mode: auto
input: []

---
id: sql_1
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 194.0062255859375
  y: 150.4093780517578
description:
  text: Select patent data with filters on priority, publication status, and specific academic units, including transformed faculty and patent information.
  hash: 9146e7cd
previewCodeHash: 2092b11ef164c474
codegenHash: 93d0fe419523af76
updatedAt: 1793900483709
config:
  query: "SELECT\r

    CONCAT(p.rut_academico, p.id_patente) AS id_pa,\r

    p.rut_academico AS rut,\r

    p.id_patente AS identificador_unico,\r

    p.id_familia_patente AS ref_interna_familia,\r

    p.titulo_solicitud AS titulo_o_materia_de_la_solicitud,\r

    p.fecha_solicitud AS fecha_de_solicitud,\r

    p.pais_solicitud AS pais,\r

    p.numero_solicitud AS n_solicitud,\r

    p.estado_patentamiento AS estado_procesamiento_patentamiento,\r

    CASE WHEN p.estado_patentamiento = \"Concedida\" THEN try_cast(p.fecha_concesion AS STRING)\r

    ELSE \"NO APLICA\" END AS fecha_de_concesion,\r

    p.tipo_proteccion AS tipo_de_proteccion,\r

    p.genero_inventor_principal AS genero_investigador_principal,\r

    p.unidad_academica AS facultad_principal,\r

    replace(regexp_replace(array_join(p.unidades_academicas_secundarias, ','), '\\\\[|\\\\]|\\\"', ''), ',,', ',') AS facultades_instituciones_secundarias\r

    FROM gold_dev.academico.patentes p\r

    -- INNER JOIN silver_dev.dtd__patentes.patentes sil ON p.id_airtable = sil.id\r

    WHERE p.tipo_prioridad = \"Prioridad\" AND p.publicada = \"SI\" AND p.unidad_academica IN (\"Agronomía y Sistemas Naturales\", \"Ciencias Biológicas\", \"Física\", \"Astrofísica\", \"Matemáticas\", \"Química y Farmacia\", \"Ingeniería Matemática y Computacional\")"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
