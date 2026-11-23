# VDP - cubo_derechos_obtentor_pa  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: derechos_obtentor
position:
  x: -115.20001220703125
  y: 145.9000015258789
previewCodeHash: 014318d748da1233
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793735411624
config:
  table_source:
    tableName: gold_dev.academico.derechos_obtentor
checkpoint:
  mode: auto
input: []

---
id: sql_1
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 160.0062255859375
  y: 153.4093780517578
description:
  text: Select specific academic and registration details from the derechos_obtentor dataset.
  hash: 233f3da1
previewCodeHash: df39d2cd0686e008
codegenHash: 93d0fe419523af76
updatedAt: 1793735444713
config:
  query: "SELECT\r

    \  rut_academico AS rut,\r

    \  id_interno AS referencia_interna,\r

    \  nombre_comun_especie_variedad AS especie_de_la_variedad_nombre_comun,\r

    \  nombre_variedad_vegetal AS nombre_variedad,\r

    \  estado_tramite AS estado_proceso_registro,\r

    \  fecha_inscripcion_tramite AS fecha_de_registro,\r

    \  numero_inscripcion_tramite AS n_de_registro,\r

    \  pais_tramite AS pais,\r

    \  unidad_academica AS facultad_principal,\r

    \  unidades_secundarias AS departamentos_u_otras_facultades\r

    FROM gold_dev.academico.derechos_obtentor"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
