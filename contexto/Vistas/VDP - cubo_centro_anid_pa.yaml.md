# VDP - cubo_centro_anid_pa  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: centros_anid
position:
  x: 0
  y: 0
description:
  text: Read all data from the specified table.
  hash: 5fbfb9b6
previewCodeHash: 593fcb41b6fc48be
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793379314557
config:
  table_source:
    tableName: gold_dev.academico.centros_anid
checkpoint:
  mode: auto
input: []

---
id: sql_1
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 300
  y: 0
description:
  text: Select and rename columns from the academic centers data.
  hash: d904a038
previewCodeHash: 22f56e865727c5ed
codegenHash: 93d0fe419523af76
updatedAt: 1793379339419
config:
  query: "SELECT\r

    \  'DINV' AS base,\r

    \  rut_academico,\r

    \  dv_academico AS dv,\r

    \  nombre_centro_anid AS proyecto_titulo,\r

    \  rol_academico AS rol_del_academico_a,\r

    \  instrumento_centro AS instrumento,\r

    \  fecha_inicio_participacion AS fecha_inicio_rol,\r

    \  fecha_termino_participacion AS fecha_termino_rol,\r

    \  codigo_proyecto_centro AS folio,\r

    \  'ADJUDICADO' AS resultado_de_postulacion\r

    FROM gold_dev.academico.centros_anid"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
