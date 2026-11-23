# VDP - cubo_academico_cddoc  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: decretos
position:
  x: -40.20001220703125
  y: 113.9000015258789
description:
  text: Read all data from the table 'gold_dev.academico.decretos'.
  hash: ebb2d987
previewCodeHash: 722a1e4417800a13
codegenHash: d4320a4d29458ff7
updatedAt: 1794238935730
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
name: contratos
position:
  x: -40.20001220703125
  y: 258.9000015258789
description:
  text: Load all data from the specified table gold_dev.funcionario.contratos.
  hash: 7707cf8d
previewCodeHash: 1f483ed40d160312
codegenHash: d4320a4d29458ff7
updatedAt: 1794238948858
config:
  table_source:
    tableName: gold_dev.funcionario.contratos
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: personas
position:
  x: -40.20001220703125
  y: 403.9000015258789
description:
  text: Read data from the 'gold_dev.funcionario.personas' table.
  hash: 1de5df2a
previewCodeHash: 1055e108c1e1cade
codegenHash: d4320a4d29458ff7
updatedAt: 1794238957908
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
  x: 223.0999755859375
  y: 255.3000030517578
description:
  text: Select all data from the personas table.
  hash: 63acb9e5
previewCodeHash: 4c62b4ac6c88e9e5
codegenHash: 93d0fe419523af76
updatedAt: 1794238982777
config:
  query: "WITH max_contrato AS (\r

    \    SELECT\r

    \    * FROM gold_dev.funcionario.contratos\r

    \    WHERE id_estamento = \"ACA\" -- Legacy: filtro ACA dentro de max_contrato\r

    \    QUALIFY ROW_NUMBER() OVER(PARTITION BY rut_funcionario ORDER BY es_contrato_principal DESC, fecha_inicio_contrato DESC, fecha_termino_contrato_firmada DESC, fecha_termino_contrato_efectiva DESC) = 1\r

    ),\r

    ultimo_decreto AS (\r

    \    SELECT\r

    \    * FROM gold_dev.academico.decretos\r

    \    QUALIFY ROW_NUMBER() OVER(PARTITION BY rut_academico ORDER BY id_vigencia_por_fecha DESC, jerarquia_unidad_academica ASC, fecha_inicio_decreto DESC, fecha_fin_decreto DESC) = 1\r

    ),\r

    -- Legacy: FULL OUTER JOIN contratos ACA + decretos (se asume decretos = id_estado_solicitud_decreto = 4)\r

    ruts AS (\r

    \    SELECT rut_funcionario AS rut FROM max_contrato\r

    \    UNION\r

    \    SELECT rut_academico AS rut FROM ultimo_decreto\r

    )\r

    SELECT \r

    r.rut,\r

    upper(COALESCE(ud.dv_academico, p.dv_funcionario)) AS dv_academico,\r

    p.nombres,\r

    p.primer_apellido AS apellido_paterno,\r

    p.segundo_apellido AS apellido_materno,\r

    COALESCE(ud.id_unidad_academica, -1) AS id_unidad_academica,\r

    COALESCE(ud.unidad_academica, 'No informado') AS unidad_academica,\r

    COALESCE(mc.id_unidad_contractual, -1) AS id_unidad_contractual,\r

    COALESCE(mc.unidad_contractual, 'No informado') AS unidad_contractual,\r

    CASE\r

    \    WHEN id_unidad_academica IN (1, 4) THEN 'F_13'\r

    \    WHEN id_unidad_academica IN (2, 3) THEN 'F_11'\r

    \    WHEN id_unidad_academica IN (5, 41, 42) THEN 'F_5'\r

    \    WHEN id_unidad_academica = 6 THEN 'F_15'\r

    \    WHEN id_unidad_academica IN (9, 18, 19, 26, 23, 24, 25) THEN 'F_20'\r

    \    when id_unidad_academica IN (8, 10) THEN 'F_17'\r

    \    WHEN id_unidad_academica = 11 THEN 'F_1'\r

    \    WHEN id_unidad_academica = 12 THEN 'F_4'\r

    \    WHEN id_unidad_academica IN (13, 14, 15, 16, 31) THEN 'F_16'\r

    \    WHEN id_unidad_academica = 17 THEN 'F_8'\r

    \    WHEN id_unidad_academica = 20 THEN 'F_9'\r

    \    WHEN id_unidad_academica = 21 THEN 'F_19'\r

    \    WHEN id_unidad_academica IN (27, 28) THEN 'F_7'\r

    \    WHEN id_unidad_academica IN (29, 30, 91, 92) THEN 'F_6'\r

    \    WHEN id_unidad_academica IN (33, 34, 70) THEN 'F_3'\r

    \    WHEN id_unidad_academica = 38 THEN 'F_18'\r

    \    WHEN id_unidad_academica IN (45, 56, 57) THEN 'F_12'\r

    \    WHEN id_unidad_academica IN (51, 67) THEN 'F_10'\r

    \    WHEN id_unidad_academica = 53 THEN 'F_21'\r

    \    WHEN id_unidad_academica IN (59, 94, 95) THEN 'F_2'\r

    \    WHEN id_unidad_academica = 64 THEN 'F_14'\r

    \    ELSE '-1'\r

    \  END AS id_facultad,\r

    CASE\r

    \    WHEN id_unidad_academica IN (1, 4) THEN 'Facultad de Ingeniería'\r

    \    WHEN id_unidad_academica IN (2, 3) THEN 'Facultad de Física'\r

    \    WHEN id_unidad_academica IN (5, 41, 42) THEN 'Facultad de Economía y Administración'\r

    \    WHEN id_unidad_academica = 6 THEN 'Facultad de Matemáticas'\r

    \    WHEN id_unidad_academica IN (9, 18, 19, 23, 24, 25, 26) THEN 'Interdisciplinarias'\r

    \    WHEN id_unidad_academica IN (8, 10) THEN 'Facultad de Química y de Farmacia'\r

    \    WHEN id_unidad_academica = 11 THEN 'Facultad de Agronomía y Sistemas Naturales'\r

    \    WHEN id_unidad_academica = 12 THEN 'Facultad de Ciencias Biológicas'\r

    \    WHEN id_unidad_academica IN (13, 14, 15, 16, 31) THEN 'Facultad de Medicina'\r

    \    WHEN id_unidad_academica = 17 THEN 'Facultad de Derecho'\r

    \    WHEN id_unidad_academica = 20 THEN 'Facultad de Educación'\r

    \    WHEN id_unidad_academica = 21 THEN 'Sede Villarica'\r

    \    WHEN id_unidad_academica IN (27, 28) THEN 'Facultad de Comunicaciones'\r

    \    WHEN id_unidad_academica IN (29, 30, 91, 92) THEN 'Facultad de Ciencias Sociales'\r

    \    WHEN id_unidad_academica IN (33, 34, 70) THEN 'Facultad de Artes'\r

    \    WHEN id_unidad_academica = 38 THEN 'Facultad de Teología'\r

    \    WHEN id_unidad_academica IN (45, 56, 57) THEN 'Facultad de Historia, Geografía y Ciencia Política'\r

    \    WHEN id_unidad_academica IN (51, 67) THEN 'Facultad de Filosofía'\r

    \    WHEN id_unidad_academica = 53 THEN 'Vicerrectoría Académica'\r

    \    WHEN id_unidad_academica IN (59, 94, 95) THEN 'Facultad de Arquitectura, Diseño y Estudios Urbanos'\r

    \    WHEN id_unidad_academica = 64 THEN 'Facultad de Letras'\r

    \    ELSE 'No informado'\r

    \    END AS facultad,\r

    mc.tipo_contrato,\r

    mc.jornada_laboral/44 AS jrc,\r

    p.sexo,\r

    p.email_uc,\r

    mc.estamento,\r

    mc.fecha_inicio_contrato AS fecha_inicio,\r

    mc.fecha_termino_contrato_firmada AS fin_contrato,\r

    mc.fecha_termino_contrato_efectiva AS termino_contrato,\r

    ud.categoria_academica,\r

    ud.planta_academica\r

    FROM ruts r\r

    INNER JOIN gold_dev.funcionario.personas p ON -- excluye ruts que no estan en personas\r

    r.rut = p.rut_funcionario\r

    LEFT JOIN ultimo_decreto ud ON\r

    r.rut = ud.rut_academico\r

    LEFT JOIN max_contrato mc ON\r

    r.rut = mc.rut_funcionario"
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
