# VDP - cubo_patentes_no_prioridad_pa  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: patentes
position:
  x: -129.20001220703125
  y: 111.9000015258789
previewCodeHash: d08f8efd2ee092a0
codegenHash: 134791cc9db215b1
updatedAt: 1793984933712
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
  x: 124.0062255859375
  y: 134.4093780517578
description:
  text: Select patent details filtering for non-priority and published entries.
  hash: 7d80a022
previewCodeHash: ea655e68bc2c5f8d
codegenHash: 93d0fe419523af76
updatedAt: 1793984952948
config:
  query: "SELECT\r

    p.rut_academico AS rut,\r

    p.id_patente AS identificador_unico,\r

    p.id_familia_patente AS ref_interna_familia,\r

    p.titulo_solicitud AS titulo_o_materia_de_la_solicitud,\r

    p.fecha_solicitud AS fecha_de_solicitud,\r

    p.pais_solicitud AS pais,\r

    p.numero_solicitud AS n_solicitud,\r

    p.estado_patentamiento AS estado_proceso_patentamiento,\r

    CASE WHEN p.estado_patentamiento = \"Concedida\" THEN try_cast(p.fecha_concesion AS STRING)\r

    ELSE \"NO APLICA\" END AS fecha_de_concesion,\r

    p.tipo_proteccion AS tipo_de_proteccion,\r

    p.genero_inventor_principal AS genero_investigador_principal,\r

    p.unidad_academica AS facultad_principal,\r

    replace(regexp_replace(array_join(p.unidades_academicas_secundarias, ','), '\\\\[|\\\\]|\\\"', ''), ',,', ',') AS facultades_instituciones_secundarias\r

    FROM gold_dev.academico.patentes p\r

    -- INNER JOIN silver_dev.dtd__patentes.patentes sil ON p.id_airtable = sil.id\r

    WHERE p.tipo_prioridad = \"No prioridad\" AND p.publicada = \"SI\" -- AND sil.contador_de_solicitudes = 1"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
