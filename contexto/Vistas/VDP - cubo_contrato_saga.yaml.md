# VDP - cubo_contrato_saga  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: personas
position:
  x: 764
  y: 366
description:
  text: Load data from the specified table 'gold_dev.funcionario.personas'.
  hash: 6a6ff8f8
previewCodeHash: 644668baafaf4f35
codegenHash: d4320a4d29458ff7
updatedAt: 1794244941204
config:
  table_source:
    tableName: gold_dev.funcionario.personas
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: contratos
position:
  x: 764
  y: 511
description:
  text: Load data from a specified table.
  hash: 7707cf8d
previewCodeHash: 1f483ed40d160312
codegenHash: d4320a4d29458ff7
updatedAt: 1794244946901
config:
  table_source:
    tableName: gold_dev.funcionario.contratos
checkpoint:
  mode: auto
input: []

---
id: sql_2
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 1061.8255910824894
  y: 437.4111795034008
description:
  text: Show all data from contratos.
  hash: 5bf0ed66
previewCodeHash: 2ff3dc4b3eb5c370
codegenHash: 93d0fe419523af76
updatedAt: 1794244963682
config:
  query: "SELECT\r

    c.rut_funcionario AS rut,\r

    c.dv_funcionario AS dv,\r

    p.nombres,\r

    p.primer_apellido AS apellido_paterno,\r

    p.segundo_apellido AS apellido_materno,\r

    c.tipo_contrato,\r

    c.jornada_laboral AS hora_de_trabajo,\r

    c.fecha_inicio_contrato,\r

    c.fecha_termino_contrato_firmada AS fin_contrato,\r

    c.fecha_termino_contrato_efectiva AS termino_contrato,\r

    c.posicion_trabajo,\r

    c.id_unidad_contractual,\r

    c.unidad_contractual,\r

    c.id_estamento AS id_clase_trabajador\r

    FROM gold_dev.funcionario.contratos c\r

    LEFT JOIN gold_dev.funcionario.personas p\r

    ON c.rut_funcionario = p.rut_funcionario\r

    WHERE c.rut_funcionario NOT IN (1, 10)"
checkpoint:
  mode: auto
input:
  - node: source_1
    input_port: data
    output_port: data
  - node: source_0
    input_port: data
    output_port: data
