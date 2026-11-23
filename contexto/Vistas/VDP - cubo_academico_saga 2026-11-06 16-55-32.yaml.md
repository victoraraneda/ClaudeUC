# VDP - cubo_academico_saga 2026-11-06 16-55-32  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: decretos
position:
  x: 50.79998779296875
  y: 97.9000015258789
description:
  text: Read data from the specified table gold_dev.academico.decretos.
  hash: ff1d1af1
previewCodeHash: 909651d21cc9dff6
codegenHash: 134791cc9db215b1
updatedAt: 1793984055057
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
name: formaciones_academicas
position:
  x: 50.79998779296875
  y: 242.9000015258789
description:
  text: Read data from a specified table.
  hash: 767dc3f7
previewCodeHash: 50114083fa5e8563
codegenHash: 134791cc9db215b1
updatedAt: 1793984065354
config:
  table_source:
    tableName: gold_dev.academico.formaciones_academicas
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: contratos
position:
  x: 50.79998779296875
  y: 387.9000015258789
description:
  text: Read data from the 'gold_dev.funcionario.contratos' table.
  hash: 99decd39
previewCodeHash: 08bc9c2a43556f66
codegenHash: 134791cc9db215b1
updatedAt: 1793984072239
config:
  table_source:
    tableName: gold_dev.funcionario.contratos
checkpoint:
  mode: auto
input: []

---
id: source_3
template: source
templateVersion: 3.0.0
name: personas
position:
  x: 50.79998779296875
  y: 532.9000015258789
description:
  text: Read data from the table gold_dev.funcionario.personas.
  hash: b6eb703f
previewCodeHash: afa2ef0b2c5db1d3
codegenHash: 134791cc9db215b1
updatedAt: 1793984079733
config:
  table_source:
    tableName: gold_dev.funcionario.personas
checkpoint:
  mode: auto
input: []

---
id: sql_4
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 430.79998779296875
  y: 269.9000015258789
description:
  text: Get detailed info on employees with active contracts who have taught courses, including personal, contract, academic decree, and academic degree data.
  hash: 009ea007
previewCodeHash: c7eaeb7d6041660a
codegenHash: 93d0fe419523af76
updatedAt: 1793984104503
config:
  query: "WITH max_contrato AS(\r

    \    SELECT\r

    \    *\r

    \    FROM gold_dev.funcionario.contratos\r

    \    -- Legacy: sin filtro de estamento\r

    \    QUALIFY ROW_NUMBER() OVER (PARTITION BY rut_funcionario ORDER BY \r

    \    es_contrato_principal DESC, fecha_inicio_contrato DESC) = 1\r

    ),\r

    max_decreto AS(\r

    \    SELECT\r

    \    *\r

    \    FROM gold_dev.academico.decretos\r

    \    QUALIFY ROW_NUMBER() OVER (PARTITION BY rut_academico ORDER BY \r

    \    vigencia_por_fecha DESC, jerarquia_unidad_academica ASC, fecha_inicio_decreto DESC, fecha_fin_decreto DESC, id_decreto DESC) = 1\r

    )\r

    -- Reglas legacy: universo = personas con contrato y con cursos dictados;\r

    -- decreto y formaciones por LEFT JOIN (todas las formaciones, 1 fila por formacion)\r

    SELECT DISTINCT\r

    p.rut_funcionario AS rut,\r

    p.dv_funcionario AS dv,\r

    p.nombres,\r

    p.primer_apellido AS apellido_paterno,\r

    p.segundo_apellido AS apellido_materno,\r

    p.fecha_nacimiento,\r

    p.email_uc,\r

    p.telefono_particular AS telefono,\r

    p.sexo,\r

    p.nacionalidad,\r

    rp.pais_espanol AS pais_origen,\r

    mc.estamento,\r

    mc.tipo_contrato,\r

    mc.jornada_laboral AS hora_de_trabajo,\r

    mc.fecha_inicio_contrato AS inicio_contrato,\r

    mc.fecha_termino_contrato_efectiva AS termino_contrato,\r

    mc.fecha_termino_contrato_firmada AS fin_contrato,\r

    d.id_unidad_academica,\r

    d.unidad_academica,\r

    d.fecha_inicio_decreto,\r

    d.fecha_fin_decreto,\r

    d.numero_decreto,\r

    d.categoria_academica,\r

    d.planta_academica,\r

    fa.subtipo_formacion AS tipo_grado_academico,\r

    fa.nombre_formacion AS nombre_grado_academico,\r

    fa.institucion AS institucion_grado,\r

    fa.pais_institucion AS pais_grado,\r

    fa.anio_obtencion AS ano_obtencion\r

    FROM gold_dev.funcionario.personas p\r

    INNER JOIN max_contrato mc\r

    ON p.rut_funcionario = mc.rut_funcionario\r

    LEFT JOIN gold_dev.gobernanza.ref_pais rp\r

    ON p.codigo_pais_nacimiento = rp.iso_alpha2\r

    LEFT JOIN max_decreto d\r

    ON p.rut_funcionario = d.rut_academico\r

    LEFT JOIN gold_dev.academico.formaciones_academicas fa\r

    ON p.rut_funcionario = fa.rut_academico\r

    -- Legacy INNER JOIN ft_curso: solo personas que han dictado algun curso\r

    WHERE EXISTS (\r

    \  SELECT 1 FROM gold_dev.academico.cursos c\r

    \  WHERE c.rut_academico = p.rut_funcionario\r

    )"
checkpoint:
  mode: auto
input:
  - node: source_3
    input_port: data
    output_port: data
  - node: source_2
    input_port: data
    output_port: data
  - node: source_1
    input_port: data
    output_port: data
  - node: source_0
    input_port: data
    output_port: data
