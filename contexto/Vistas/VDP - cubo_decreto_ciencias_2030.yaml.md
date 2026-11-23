# VDP - cubo_decreto_ciencias_2030  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: decretos
position:
  x: 101.39996337890625
  y: 112.9000015258789
description:
  text: Retrieve the full content of the 'gold_dev.academico.decretos' table.
  hash: ebb2d987
previewCodeHash: 722a1e4417800a13
codegenHash: d4320a4d29458ff7
updatedAt: 1794323693235
config:
  table_source:
    tableName: gold_dev.academico.decretos
checkpoint:
  mode: auto
input: []

---
id: sql_1
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 361.39996337890625
  y: 112.9000015258789
description:
  text: Get primary academic units with related information and including secondary units if available.
  hash: 9b482035
previewCodeHash: c048357f97e27de4
codegenHash: 93d0fe419523af76
updatedAt: 1794323726752
config:
  query: "WITH unidad_secundaria AS (\r

    \    SELECT rut_academico,\r

    \    unidad_academica\r

    \    FROM gold_dev.academico.decretos\r

    \    WHERE jerarquia_unidad_academica = \"Secundaria\"\r

    )\r

    SELECT\r

    d.rut_academico AS rut,\r

    d.id_decreto AS numero_solicitud,\r

    d.numero_decreto,\r

    d.estado_nombramiento,\r

    d.fecha_inicio_decreto AS fecha_inicio,\r

    d.fecha_fin_decreto AS fecha_fin,\r

    d.unidad_academica AS unidad_principal,\r

    d.categoria_academica AS descripcion_categoria_decreto,\r

    d.planta_academica,\r

    NULL AS antecedente_decreto,\r

    d.solicitud_fecha_aprobado_nivel_i AS fecha_evalucion_nivel_1,\r

    d.solicitud_fecha_aprobado_nivel_ii AS fecha_evalucion_nivel_2,\r

    d.solicitud_fecha_aprobado_nivel_iii AS fecha_evalucion_nivel_3,\r

    u.unidad_academica AS unidad_secundaria\r

    FROM gold_dev.academico.decretos d\r

    LEFT JOIN unidad_secundaria u ON d.rut_academico = u.rut_academico\r

    WHERE d.jerarquia_unidad_academica = \"Primaria\" AND d.id_unidad_academica IN (11, 12, 2, 3, 6, 8, 10, 23)"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
