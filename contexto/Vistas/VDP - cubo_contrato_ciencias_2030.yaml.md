# VDP - cubo_contrato_ciencias_2030  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: contratos
position:
  x: 764
  y: 366
description:
  text: Read data from a specified table.
  hash: 99c2e528
previewCodeHash: 529720a9656e68a8
codegenHash: d4320a4d29458ff7
updatedAt: 1794339609267
config:
  table_source:
    tableName: gold_dev.funcionario.contratos
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: decretos
position:
  x: 764
  y: 511
description:
  text: Read data from the table gold_dev.academico.decretos.
  hash: ad7bc363
previewCodeHash: 8a0fd9bd1ba60e31
codegenHash: d4320a4d29458ff7
updatedAt: 1794339613652
config:
  table_source:
    tableName: gold_dev.academico.decretos
checkpoint:
  mode: auto
input: []

---
id: sql_2
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 1037
  y: 427
description:
  text: Get distinct contract and decree details for employees in specific academic units.
  hash: 737c8543
previewCodeHash: 4ad73ba2cde3876e
codegenHash: 93d0fe419523af76
updatedAt: 1794339628994
config:
  query: "SELECT DISTINCT\r

    c.rut_funcionario AS rut,\r

    c.vigencia_contrato AS vigencia,\r

    c.fecha_inicio_contrato AS fecha_inicio_contrato,\r

    CASE WHEN c.fecha_termino_contrato_firmada IS NULL THEN 'Indefinido' ELSE CAST(c.fecha_termino_contrato_firmada AS STRING) END AS fecha_fin_contrato,\r

    c.fecha_termino_contrato_efectiva AS termino_contrato,\r

    CAST(c.jornada_laboral AS FLOAT) AS hora_de_trabajo\r

    FROM gold_dev.funcionario.contratos c\r

    INNER JOIN gold_dev.academico.decretos d\r

    ON c.rut_funcionario = d.rut_academico\r

    WHERE d.id_unidad_academica IN (11, 12, 2, 3, 6, 8, 10, 23)"
checkpoint:
  mode: auto
input:
  - node: source_1
    input_port: data
    output_port: data
  - node: source_0
    input_port: data
    output_port: data
