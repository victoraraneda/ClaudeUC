# VDP - cubo_grado_academ_ciencias_2030  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: formaciones_academicas
position:
  x: 764
  y: 366
description:
  text: Read data from the table gold_dev.academico.formaciones_academicas.
  hash: e8e9716d
previewCodeHash: 5b1ac9aaef5d4e86
codegenHash: d4320a4d29458ff7
updatedAt: 1794321386811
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
  x: 764
  y: 511
description:
  text: Read all data from the specified table.
  hash: ad7bc363
previewCodeHash: 8a0fd9bd1ba60e31
codegenHash: d4320a4d29458ff7
updatedAt: 1794321395960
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
  x: 764
  y: 656
description:
  text: Read data from a table named gold_dev.funcionario.personas.
  hash: 1de5df2a
previewCodeHash: 1055e108c1e1cade
codegenHash: d4320a4d29458ff7
updatedAt: 1794321401215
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
  x: 1111.2905322131232
  y: 522.2783336309601
description:
  text: Keep academic records joined with persons and decrees, filtering by specific academic units and excluding certain degree types.
  hash: 9b4373b7
previewCodeHash: 700835a904e9c09b
codegenHash: 93d0fe419523af76
updatedAt: 1794321429891
config:
  query: "SELECT\r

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

    FROM gold_dev.academico.formaciones_academicas fa\r

    INNER JOIN gold_dev.funcionario.personas p ON\r

    fa.rut_academico = p.rut_funcionario\r

    INNER JOIN gold_dev.academico.decretos d ON\r

    fa.rut_academico = d.rut_academico\r

    WHERE d.id_unidad_academica IN (11, 12, 2, 3, 6, 8, 10, 23)\r

    AND fa.nombre_formacion NOT LIKE \"Acad%\"\r

    AND fa.id_subtipo_formacion <> 3"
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
