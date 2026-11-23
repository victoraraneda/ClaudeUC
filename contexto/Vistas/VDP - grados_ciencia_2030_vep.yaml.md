# VDP - grados_ciencia_2030_vep  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: formaciones_academicas
position:
  x: 50.79998779296875
  y: 106.9000015258789
description:
  text: Load data from a configured source, which can be a file, table, or managed cloud provider, into a data table.
  hash: 7823da43
previewCodeHash: b28500ccf93e0436
codegenHash: 134791cc9db215b1
updatedAt: 1793902215090
config:
  table_source:
    tableName: gold_dev.academico.formaciones_academicas
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: decretos
position:
  x: 50.79998779296875
  y: 251.9000015258789
description:
  text: Read data from the gold_dev.academico.decretos table.
  hash: a01a1ea3
previewCodeHash: 98dede8857043333
codegenHash: 134791cc9db215b1
updatedAt: 1793902222497
config:
  table_source:
    tableName: gold_dev.academico.decretos
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: personas
position:
  x: 50.79998779296875
  y: 396.9000015258789
description:
  text: Load data from the 'gold_dev.funcionario.personas' table.
  hash: abe01640
previewCodeHash: c35a324e31628e35
codegenHash: 134791cc9db215b1
updatedAt: 1793902230368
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
  x: 377.0999755859375
  y: 267.3000030517578
description:
  text: Get distinct academic records joined with personal info, filtered by decree units and specific academic formation conditions, excluding certain university names and formation types.
  hash: 7a3f27d7
previewCodeHash: 409c77702af8b765
codegenHash: 93d0fe419523af76
updatedAt: 1793902321850
config:
  query: "SELECT DISTINCT\r

    fa.rut_academico AS rut,\r

    p.nombres,\r

    p.primer_apellido AS apellido_paterno,\r

    p.segundo_apellido AS apellido_materno,\r

    p.email_uc,\r

    fa.subtipo_formacion AS tipo_grado_academico,\r

    NULL AS area_especializacion,\r

    fa.nombre_formacion AS nombre_grado_academico,\r

    fa.anio_obtencion AS ano_obtenido,\r

    fa.institucion AS institucion_grado,\r

    fa.pais_institucion\r

    FROM formaciones_academicas fa\r

    INNER JOIN personas p ON\r

    fa.rut_academico = p.rut_funcionario\r

    WHERE\r

    \  EXISTS (\r

    \    SELECT 1 FROM decretos d\r

    \    WHERE d.rut_academico = fa.rut_academico\r

    \      AND d.id_unidad_academica IN (11, 12, 2, 3, 6, 8, 10, 23)\r

    \  )\r

    \  AND fa.id_tipo_formacion <> 3\r

    \  AND fa.id_tipo_formacion IS NOT NULL\r

    \  AND fa.subtipo_formacion IS NOT NULL\r

    \  AND NOT (\r

    \    fa.institucion ILIKE '%Pontificia Universidad Cat_lica de Chile%'\r

    \    AND fa.nombre_formacion LIKE 'Acad%'\r

    \  )"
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
