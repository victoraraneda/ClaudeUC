# VDP - academico_ciencias_2030_sin_grado  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: decretos
position:
  x: 66.79998779296875
  y: 140.9000015258789
description:
  text: Read data from a specified table.
  hash: ff1d1af1
previewCodeHash: 909651d21cc9dff6
codegenHash: 134791cc9db215b1
updatedAt: 1793892070320
config:
  table_source:
    tableName: gold_dev.academico.decretos
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: contratos
position:
  x: 66.79998779296875
  y: 285.9000015258789
description:
  text: Read data from the 'gold_dev.funcionario.contratos' table.
  hash: fc785911
previewCodeHash: 670799441c8326d3
codegenHash: 134791cc9db215b1
updatedAt: 1793892078835
config:
  table_source:
    tableName: gold_dev.funcionario.contratos
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: personas
position:
  x: 66.79998779296875
  y: 430.9000015258789
description:
  text: Load data from a table named 'gold_dev.funcionario.personas'.
  hash: abe01640
previewCodeHash: c35a324e31628e35
codegenHash: 134791cc9db215b1
updatedAt: 1793892085834
config:
  table_source:
    tableName: gold_dev.funcionario.personas
checkpoint:
  mode: auto
input: []

---
id: sql_3
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 406.0999755859375
  y: 301.3000030517578
description:
  text: Combine academic decree data with personal and contract information, showing the most recent main contract details for selected academic units.
  hash: 48767ede
previewCodeHash: d307343de2a8dbf1
codegenHash: 93d0fe419523af76
updatedAt: 1793892132204
config:
  query: "WITH contrato_ultimo AS (\r

    \  SELECT *\r

    \  FROM contratos\r

    \  QUALIFY ROW_NUMBER() OVER (\r

    \    PARTITION BY rut_funcionario\r

    \    ORDER BY es_contrato_principal DESC NULLS LAST, fecha_inicio_contrato DESC NULLS LAST\r

    \  ) = 1\r

    )\r

    SELECT \r

    d.rut_academico AS rut,\r

    d.dv_academico AS dv,\r

    p.nombres AS nombres,\r

    p.primer_apellido AS apellido_paterno,\r

    p.segundo_apellido AS apellido_materno,\r

    p.fecha_nacimiento,\r

    p.email_uc,\r

    p.telefono_particular AS telefono,\r

    p.sexo,\r

    c.estamento,\r

    c.tipo_contrato,\r

    c.jornada_laboral AS horas_de_trabajo,\r

    c.fecha_inicio_contrato AS inicio_contrato,\r

    c.fecha_termino_contrato_efectiva AS termino_contrato,\r

    c.fecha_termino_contrato_firmada AS fin_contrato,\r

    d.id_unidad_academica,\r

    d.unidad_academica,\r

    d.fecha_inicio_decreto,\r

    d.fecha_fin_decreto,\r

    CASE WHEN d.id_vigencia_por_fecha = 1 THEN true ELSE false END AS vigencia_decreto,\r

    d.numero_decreto AS numero_decreto,\r

    d.categoria_academica,\r

    d.planta_academica\r

    FROM decretos d \r

    INNER JOIN personas p ON\r

    d.rut_academico = p.rut_funcionario\r

    INNER JOIN contrato_ultimo c ON \r

    d.rut_academico = c.rut_funcionario\r

    -- Solo RUTs con al menos un decreto vigente\r

    --WHERE d.rut_academico IN (\r

    --  SELECT rut_academico\r

    --  FROM gold_dev.academico.decretos\r

    --  WHERE id_vigencia_por_fecha = 1 -- 'Vigente'\r

    --)\r

    WHERE d.id_unidad_academica IN (11, 12, 2, 3, 6, 8, 10, 23)"
checkpoint:
  mode: auto
input:
  - node: source_2
    input_port: data
    output_port: data
  - node: source_1
    input_port: data
    output_port: data
  - node: source_0
    input_port: data
    output_port: data
