# VDP - cubo_cursos_dictados_pa  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: cursos_uc
position:
  x: -190.20001220703125
  y: 107.9000015258789
description:
  text: Read data from a specified table.
  hash: 329a1916
previewCodeHash: 23d8e7c3d1551080
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793641228000
config:
  table_source:
    tableName: gold_dev.academico.cursos_uc
checkpoint:
  mode: auto
input: []

---
id: sql_1
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 85.0062255859375
  y: 107.40937805175781
description:
  text: Create or replace a view with selected course and academic data, including a unique course ID and academic period.
  hash: 43f08fcf
previewCodeHash: 08282af92108a839
codegenHash: 93d0fe419523af76
updatedAt: 1793641287709
config:
  query: "SELECT\r

    \  SUBSTRING(periodo_academico, 1, 4) AS ano,\r

    \  CONCAT(\r

    \    nrc,\r

    \    SUBSTRING(periodo_academico, 1, 4),\r

    \    CASE\r

    \      WHEN RIGHT(periodo_academico, 2) = '20' THEN 1\r

    \      WHEN RIGHT(periodo_academico, 2) = '22' THEN 2\r

    \      WHEN RIGHT(periodo_academico, 2) = '24' THEN 3\r

    \    END,\r

    \    rut_academico\r

    \  ) AS unic_id_curso,\r

    \  nrc,\r

    \  CASE\r

    \    WHEN RIGHT(periodo_academico, 2) = '20' THEN 1\r

    \    WHEN RIGHT(periodo_academico, 2) = '22' THEN 2\r

    \    WHEN RIGHT(periodo_academico, 2) = '24' THEN 3\r

    \  END AS periodo,\r

    \  huella_registro,\r

    \  categoria_participacion_academico,\r

    \  porcentaje_responsabilidad_academico,\r

    \  porcentaje_sesiones_academico,\r

    \  unidad_academica_impartidora,\r

    \  id_unidad_academica_impartidora,\r

    \  sigla_curso AS sigla,\r

    \  nombre_curso,\r

    \  seccion_curso AS seccion,\r

    \  vacantes_ocupadas,\r

    \  tipo_curso,\r

    \  creditos,\r

    \  rut_academico AS rut_docente,\r

    \  nivel_formativo AS nivel_academico\r

    FROM gold_dev.academico.cursos_uc"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
