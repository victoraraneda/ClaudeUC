# VDP - cubo_derechos_autor_pa  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: derechos_autor
position:
  x: -135.20001220703125
  y: 43.900001525878906
description:
  text: Load data from a configured file, table, or managed cloud source.
  hash: 07088f03
previewCodeHash: 84026ae97bb4730e
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793377936024
config:
  table_source:
    tableName: gold_dev.academico.derechos_autor
checkpoint:
  mode: auto
input: []

---
id: sql_1
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 141.0062255859375
  y: 44.40937805175781
description:
  text: Select specific columns and rename them from the derechos_autor data.
  hash: 2f2b2f80
codegenHash: 93d0fe419523af76
updatedAt: 1793377982364
config:
  query: "SELECT\r

    \  rut_academico AS rut,\r

    \  id_interno_derecho_autor AS id_interno,\r

    \  titulo_obra AS titulo_de_la_obra,\r

    \  categoria_producto_protegido AS categoria,\r

    \  numero_registro_derecho_autor AS n_registro,\r

    \  fecha_registro_derecho_autor AS fecha_de_registro,\r

    \  unidad_principal AS facultad_principal,\r

    \  unidades_instituciones_secundarias AS facultades_instituciones_secundarias\r

    FROM derechos_autor"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
