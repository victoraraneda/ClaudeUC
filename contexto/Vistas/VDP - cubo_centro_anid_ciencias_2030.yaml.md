# VDP - cubo_centro_anid_ciencias_2030  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: centros_anid
position:
  x: 764
  y: 366
description:
  text: Load data from a specified table.
  hash: 7f5a7d9b
previewCodeHash: 3f5d336d89a6c857
codegenHash: d4320a4d29458ff7
updatedAt: 1794255344302
config:
  table_source:
    tableName: gold_dev.academico.centros_anid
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
  text: Read data from the 'gold_dev.academico.decretos' table.
  hash: ad7bc363
previewCodeHash: 8a0fd9bd1ba60e31
codegenHash: d4320a4d29458ff7
updatedAt: 1794255350206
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
  x: 1062
  y: 428
description:
  text: Keep all columns and rows from decretos.
  hash: 77f025cc
previewCodeHash: ecad83a529c42647
codegenHash: 93d0fe419523af76
updatedAt: 1794255374850
config:
  query: "SELECT\r

    'DINV' AS base,\r

    ca.rut_academico,\r

    ca.dv_academico AS dv,\r

    ca.nombre_centro_anid AS proyecto_titulo,\r

    ca.rol_academico AS rol_del_academico_a,\r

    ca.instrumento_centro AS instrumento,\r

    ca.fecha_inicio_participacion AS fecha_inicio_rol,\r

    ca.fecha_termino_participacion AS fecha_termino_rol,\r

    ca.codigo_proyecto_centro AS folio,\r

    \"ADJUDICADO\" AS resultado_de_postulacion\r

    FROM gold_dev.academico.centros_anid ca\r

    WHERE ca.rut_academico IN (\r

    \    SELECT d.rut_academico\r

    \    FROM gold_dev.academico.decretos d\r

    \    WHERE d.fecha_fin_decreto > GETDATE() AND d.id_unidad_academica IN (11, 12, 2, 3, 6, 8, 10, 23)\r

    )"
checkpoint:
  mode: auto
input:
  - node: source_1
    input_port: data
    output_port: data
  - node: source_0
    input_port: data
    output_port: data
