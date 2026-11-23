# VDP - cubo_decreto_saga  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: decretos
position:
  x: 764
  y: 366
description:
  text: Read data from the table gold_dev.academico.decretos.
  hash: ebb2d987
previewCodeHash: 722a1e4417800a13
codegenHash: d4320a4d29458ff7
updatedAt: 1794252444401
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
name: personas
position:
  x: 764
  y: 511
description:
  text: Read data from a specified table.
  hash: 4cac6eaa
previewCodeHash: f16e3af27303c12b
codegenHash: d4320a4d29458ff7
updatedAt: 1794252449271
config:
  table_source:
    tableName: gold_dev.funcionario.personas
checkpoint:
  mode: auto
input: []

---
id: sql_2
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 1073.2999877929688
  y: 428.4000015258789
description:
  text: Retrieve all data from personas.
  hash: 9a859b7b
previewCodeHash: c9151e9acdacaf4f
codegenHash: 93d0fe419523af76
updatedAt: 1794252480555
config:
  query: "SELECT\r

    d.rut_academico AS rut,\r

    d.dv_academico AS dv,\r

    p.nombres,\r

    p.primer_apellido AS apellido_paterno,\r

    p.segundo_apellido AS apellido_materno,\r

    d.fecha_inicio_decreto AS fecha_inicio,\r

    d.fecha_fin_decreto AS fecha_fin,\r

    d.solicitud_fecha_aprobado_nivel_i AS fecha_evaluacion_nivel_i,\r

    d.solicitud_fecha_aprobado_nivel_ii AS fecha_evaluacion_nivel_ii,\r

    d.solicitud_fecha_aprobado_nivel_iii AS fecha_evaluacion_nivel_iii,\r

    d.id_unidad_academica,\r

    d.unidad_academica,\r

    d.categoria_academica,\r

    d.planta_academica AS desc_planta_academica,\r

    d.estado_nombramiento AS estado_solicitud_decreto\r

    FROM gold_dev.academico.decretos d\r

    LEFT JOIN gold_dev.funcionario.personas p\r

    ON d.rut_academico = p.rut_funcionario"
checkpoint:
  mode: auto
input:
  - node: source_1
    input_port: data
    output_port: data
  - node: source_0
    input_port: data
    output_port: data
