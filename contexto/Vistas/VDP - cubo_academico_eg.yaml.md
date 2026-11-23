# VDP - cubo_academico_eg  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: decretos
position:
  x: 0
  y: 0
description:
  text: Load data from a specified table.
  hash: ff1d1af1
previewCodeHash: 909651d21cc9dff6
codegenHash: 134791cc9db215b1
updatedAt: 1793974806747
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
  x: 0
  y: 155
description:
  text: Load data from either a file path, a table, or a managed cloud service source with optional filtering and transformation, returning the data as a table.
  hash: fc785911
previewCodeHash: 670799441c8326d3
codegenHash: 134791cc9db215b1
updatedAt: 1793974822156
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
  x: 0
  y: 310
description:
  text: Load data from a specified table.
  hash: abe01640
previewCodeHash: c35a324e31628e35
codegenHash: 134791cc9db215b1
updatedAt: 1793974829877
config:
  table_source:
    tableName: gold_dev.funcionario.personas
checkpoint:
  mode: auto
input: []

---
id: source_3
template: source
templateVersion: 3.0.0
name: secciones_registradas
position:
  x: 0
  y: 465
description:
  text: Load data from a specified table.
  hash: f880563e
previewCodeHash: c441466fe5ab8932
codegenHash: 134791cc9db215b1
updatedAt: 1793974849205
config:
  table_source:
    tableName: gold_dev.estudiante.secciones_registradas
checkpoint:
  mode: auto
input: []

---
id: sql_4
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 300
  y: 232.5
description:
  text: Get the latest academic and contract info with faculty details and course programs for each academic staff.
  hash: d1e0c566
previewCodeHash: d4b07b52b9f849e4
codegenHash: 93d0fe419523af76
updatedAt: 1793974902779
config:
  query: "WITH\r

    organization_areas AS (\r

    \  SELECT *\r

    \  FROM silver_dev.buk.organization_areas\r

    \  QUALIFY ROW_NUMBER() OVER (PARTITION BY id ORDER BY last_updated DESC) = 1\r

    ),\r

    nivel_1 AS (\r

    \  SELECT id, name, id AS parent_area_id, name AS parent_area_name, 1 AS nivel\r

    \  FROM organization_areas WHERE parent_area_id = 1215\r

    ),\r

    nivel_2 AS (SELECT son.id, son.name, fat.parent_area_id, fat.parent_area_name, 2 AS nivel FROM organization_areas son INNER JOIN nivel_1 fat ON son.parent_area_id = fat.id),\r

    nivel_3 AS (SELECT son.id, son.name, fat.parent_area_id, fat.parent_area_name, 3 AS nivel FROM organization_areas son INNER JOIN nivel_2 fat ON son.parent_area_id = fat.id),\r

    nivel_4 AS (SELECT son.id, son.name, fat.parent_area_id, fat.parent_area_name, 4 AS nivel FROM organization_areas son INNER JOIN nivel_3 fat ON son.parent_area_id = fat.id),\r

    nivel_5 AS (SELECT son.id, son.name, fat.parent_area_id, fat.parent_area_name, 5 AS nivel FROM organization_areas son INNER JOIN nivel_4 fat ON son.parent_area_id = fat.id),\r

    nivel_6 AS (SELECT son.id, son.name, fat.parent_area_id, fat.parent_area_name, 6 AS nivel FROM organization_areas son INNER JOIN nivel_5 fat ON son.parent_area_id = fat.id),\r

    sl_organization_areas AS (\r

    \  SELECT * FROM nivel_1\r

    \  UNION ALL SELECT * FROM nivel_2\r

    \  UNION ALL SELECT * FROM nivel_3\r

    \  UNION ALL SELECT * FROM nivel_4\r

    \  UNION ALL SELECT * FROM nivel_5\r

    \  UNION ALL SELECT * FROM nivel_6\r

    ),\r

    unidad_facultad AS (\r

    \  SELECT\r

    \    u.id_unidad_academica,\r

    \    COALESCE(MAX_BY(buk.parent_area_name, buk.nivel), MAX(pcd.facultad), 'No Informado') AS facultad\r

    \  FROM (SELECT DISTINCT id_unidad_academica, unidad_academica FROM gold_dev.academico.decretos) u\r

    \  LEFT JOIN sl_organization_areas buk\r

    \    ON LOWER(TRIM(TRANSLATE(u.unidad_academica, 'ÁÉÍÓÚáéíóúÑñ', 'AEIOUaeiouNn')))\r

    \     = LOWER(TRIM(TRANSLATE(buk.name, 'ÁÉÍÓÚáéíóúÑñ', 'AEIOUaeiouNn')))\r

    \  LEFT JOIN gold_dev.pcd.dicc_unidad_academica dic ON u.id_unidad_academica = dic.cus_uni_aca_id\r

    \  LEFT JOIN gold_dev.pcd.dim_unidad_academica pcd ON dic.id_unidad_academica = pcd.id_unidad_academica\r

    \  GROUP BY u.id_unidad_academica\r

    ),\r

    max_contrato AS(\r

    \    SELECT\r

    \    *\r

    \    FROM gold_dev.funcionario.contratos\r

    \    WHERE id_estamento = \"ACA\"\r

    \    QUALIFY ROW_NUMBER() OVER (PARTITION BY rut_funcionario ORDER BY \r

    \    es_contrato_principal DESC, fecha_inicio_contrato DESC) = 1\r

    ),\r

    max_curso AS (\r

    \  SELECT rut_academico, MAX(periodo_academico) AS max_periodo\r

    \  FROM gold_dev.academico.cursos\r

    \  WHERE YEAR(ano) = YEAR(CURRENT_DATE())\r

    \  GROUP BY rut_academico\r

    ),\r

    cursos_principales AS (\r

    \  SELECT DISTINCT c.rut_academico, CAST(c.periodo_academico AS STRING) AS periodo_academico, CAST(c.nrc AS STRING) AS nrc\r

    \  FROM gold_dev.academico.cursos c\r

    \  INNER JOIN max_curso m\r

    \    ON c.rut_academico = m.rut_academico\r

    \   AND c.periodo_academico = m.max_periodo\r

    \  WHERE c.es_principal = true\r

    ),\r

    cursos_prg AS (\r

    \  SELECT DISTINCT CAST(sr.periodo_academico AS STRING) AS periodo_academico, CAST(sr.nrc AS STRING) AS nrc, pa.programa_academico\r

    \  FROM gold_dev.estudiante.secciones_registradas sr\r

    \  INNER JOIN gold_dev.estudiante.programas_academicos pa\r

    \    ON sr.id_programa_academico = pa.id_programa_academico\r

    ),\r

    base AS (\r

    SELECT\r

    \  d.rut_academico AS rut,\r

    \  d.dv_academico AS dv,\r

    \  p.nombres,\r

    \  p.primer_apellido AS apellido_paterno,\r

    \  p.segundo_apellido AS apellido_materno,\r

    \  d.unidad_academica,\r

    \  COALESCE(uf.facultad, 'No Informado') AS facultad,\r

    \  p.email_uc,\r

    \  mc.fecha_inicio_contrato AS inicio_contrato,\r

    \  mc.fecha_termino_contrato_efectiva AS termino_contrato,\r

    \  mc.fecha_termino_contrato_firmada AS fin_contrato,\r

    \  d.numero_decreto,\r

    \  d.categoria_academica,\r

    \  d.planta_academica,\r

    \  d.fecha_inicio_decreto AS fecha_inicio\r

    FROM gold_dev.academico.decretos d\r

    INNER JOIN gold_dev.funcionario.personas p\r

    ON d.rut_academico = p.rut_funcionario\r

    LEFT JOIN unidad_facultad uf\r

    ON d.id_unidad_academica = uf.id_unidad_academica\r

    INNER JOIN max_contrato mc\r

    ON d.rut_academico = mc.rut_funcionario\r

    QUALIFY ROW_NUMBER() OVER (\r

    \  PARTITION BY d.rut_academico\r

    \  ORDER BY\r

    \    d.id_vigencia_por_fecha DESC, \r

    \    d.jerarquia_unidad_academica ASC NULLS LAST,\r

    \    d.fecha_inicio_decreto DESC,\r

    \    d.fecha_fin_decreto DESC,\r

    \    d.id_decreto DESC\r

    ) = 1\r

    )\r

    SELECT DISTINCT\r

    \  b.*,\r

    \  cprg.programa_academico\r

    FROM base b\r

    INNER JOIN cursos_principales cp\r

    \  ON b.rut = cp.rut_academico\r

    INNER JOIN cursos_prg cprg\r

    \  ON cprg.periodo_academico = cp.periodo_academico\r

    \ AND cprg.nrc = cp.nrc\r\n"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
  - node: source_1
    input_port: data
    output_port: data
  - node: source_2
    input_port: data
    output_port: data
  - node: source_3
    input_port: data
    output_port: data
