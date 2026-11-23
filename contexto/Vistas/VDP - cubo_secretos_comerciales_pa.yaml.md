# VDP - cubo_secretos_comerciales_pa  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: secretos_comerciales
position:
  x: -227.20001220703125
  y: 38.900001525878906
description:
  text: Read data from a table named 'gold_dev.academico.secretos_comerciales'.
  hash: cec19812
previewCodeHash: b52915815b1f91d4
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793734825433
config:
  table_source:
    tableName: gold_dev.academico.secretos_comerciales
checkpoint:
  mode: auto
input: []

---
id: sql_1
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 41.0062255859375
  y: 39.40937805175781
description:
  text: Select academic ID, internal secret reference, and signing date from secrets commercial table.
  hash: d025c2c9
previewCodeHash: be7a1aeb60c5cf7b
codegenHash: 93d0fe419523af76
updatedAt: 1793734842935
config:
  query: "SELECT \r

    rut_academico,\r

    referencia_interna_secreto,\r

    fecha_firma_secreto AS fecha\r

    FROM gold_dev.academico.secretos_comerciales"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
