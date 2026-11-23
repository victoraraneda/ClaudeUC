# VDP - cubo_academico_sipa  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: decretos
position:
  x: 0
  y: 0
description:
  text: Read data from a table named 'gold_dev.academico.decretos'.
  hash: ff1d1af1
previewCodeHash: 909651d21cc9dff6
codegenHash: 134791cc9db215b1
updatedAt: 1793895255390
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
name: organization_areas
position:
  x: 0
  y: 155
description:
  text: Read data from a specified table.
  hash: dc2f8f4f
previewCodeHash: 616ffd38e7838242
codegenHash: 134791cc9db215b1
updatedAt: 1793895277135
config:
  table_source:
    tableName: silver_dev.buk.organization_areas
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: dicc_unidad_academica
position:
  x: 0
  y: 310
description:
  text: Read data from the specified table gold_dev.pcd.dicc_unidad_academica.
  hash: bbf3dac9
previewCodeHash: b9d0cf8f4806bb6d
codegenHash: 134791cc9db215b1
updatedAt: 1793895328763
config:
  table_source:
    tableName: gold_dev.pcd.dicc_unidad_academica
checkpoint:
  mode: auto
input: []

---
id: source_3
template: source
templateVersion: 3.0.0
name: dim_unidad_academica
position:
  x: 0
  y: 465
description:
  text: Read data from a specified table.
  hash: 490b456d
previewCodeHash: 5fc9fd907404a96d
codegenHash: 134791cc9db215b1
updatedAt: 1793895314881
config:
  table_source:
    tableName: gold_dev.pcd.dim_unidad_academica
checkpoint:
  mode: auto
input: []

---
id: source_4
template: source
templateVersion: 3.0.0
name: personas
position:
  x: 0
  y: 620
description:
  text: Read all data from the table gold_dev.funcionario.personas.
  hash: 1189a50c
previewCodeHash: 73550990e31acc01
codegenHash: 134791cc9db215b1
updatedAt: 1793895367679
config:
  table_source:
    tableName: gold_dev.funcionario.personas
checkpoint:
  mode: auto
input: []

---
id: source_5
template: source
templateVersion: 3.0.0
name: formaciones_academicas
position:
  x: 0
  y: 775
description:
  text: Load data from the specified table 'gold_dev.academico.formaciones_academicas' without filtering or transformations.
  hash: c9ed805e
previewCodeHash: 4efdc9cf590711aa
codegenHash: 134791cc9db215b1
updatedAt: 1793895382393
config:
  table_source:
    tableName: gold_dev.academico.formaciones_academicas
checkpoint:
  mode: auto
input: []

---
id: sql_6
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 271.6999816894531
  y: 310.50623321533203
description:
  text: Generate a detailed academic report combining decrees, organizational hierarchy, and individual data up to the current academic period.
  hash: fa819309
previewCodeHash: 0603f67adb8bf38b
codegenHash: 93d0fe419523af76
updatedAt: 1793895428278
config:
  query: "WITH\r

    -- Periodo actual (igual que la vista SQL Server: ene-feb cuentan como 2do semestre del ano anterior)\r

    periodo_actual AS (\r

    \  SELECT CONCAT(\r

    \    YEAR(ADD_MONTHS(CURRENT_DATE(), -2)), '-',\r

    \    CASE WHEN MONTH(CURRENT_DATE()) BETWEEN 3 AND 7 THEN 1 ELSE 2 END\r

    \  ) AS periodo\r

    ),\r

    -- Fecha fin real: fin del decreto acotada a hoy\r

    decretos_fin AS (\r

    \  SELECT *,\r

    \    LEAST(COALESCE(fecha_fin_decreto, CURRENT_DATE()), CURRENT_DATE()) AS fecha_fin_real\r

    \  FROM decretos\r

    ),\r

    -- Un candidato por semestre (n par = S1 desde 1-mar, n impar = S2 desde 1-ago)\r

    decretos_n AS (\r

    \  SELECT *,\r

    \    EXPLODE(SEQUENCE(0, GREATEST(0, (YEAR(fecha_fin_real) - YEAR(fecha_inicio_decreto)) * 2 + 1))) AS n\r

    \  FROM decretos_fin\r

    ),\r

    decretos_semestre AS (\r

    \  SELECT *,\r

    \    MAKE_DATE(YEAR(fecha_inicio_decreto) + DIV(n, 2), CASE WHEN n % 2 = 0 THEN 3 ELSE 8 END, 1) AS inicio_semestre,\r

    \    CASE WHEN n % 2 = 0 THEN 1 ELSE 2 END AS periodo_id\r

    \  FROM decretos_n\r

    ),\r

    -- Solo semestres que se traslapan con el decreto [inicio_semestre, inicio_semestre + 5 meses)\r

    d AS (\r

    \  SELECT *,\r

    \    YEAR(inicio_semestre) AS ano,\r

    \    CONCAT(YEAR(inicio_semestre), '-', periodo_id) AS periodo_academico\r

    \  FROM decretos_semestre\r

    \  WHERE inicio_semestre <= fecha_fin_real\r

    \    AND fecha_inicio_decreto < ADD_MONTHS(inicio_semestre, 5)\r

    ),\r

    -- Jerarquia BUK: cada area bajo 'Unidad Academica' (1215) hereda su facultad (nivel 1)\r

    organization_areas AS (\r

    \  SELECT *\r

    \  FROM organization_areas\r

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

    -- Los id de decretos no son id BUK: se une por nombre normalizado (sin tildes, minusculas).\r

    -- Si el nombre aparece en varios niveles se toma el mas profundo (ej. Construccion Civil -> Facultad de Ingenieria).\r

    -- Unidades sin match en BUK (sedes, College, etc.) usan la facultad del diccionario pcd.\r

    unidad_facultad AS (\r

    \  SELECT\r

    \    u.id_unidad_academica,\r

    \    COALESCE(MAX_BY(buk.parent_area_name, buk.nivel), MAX(pcd.facultad), 'No Informado') AS facultad\r

    \  FROM (SELECT DISTINCT id_unidad_academica, unidad_academica FROM gold_dev.academico.decretos) u\r

    \  LEFT JOIN sl_organization_areas buk\r

    \    ON LOWER(TRIM(TRANSLATE(u.unidad_academica, 'ÁÉÍÓÚáéíóúÑñ', 'AEIOUaeiouNn')))\r

    \     = LOWER(TRIM(TRANSLATE(buk.name, 'ÁÉÍÓÚáéíóúÑñ', 'AEIOUaeiouNn')))\r

    \  LEFT JOIN dicc_unidad_academica dic ON u.id_unidad_academica = dic.cus_uni_aca_id\r

    \  LEFT JOIN dim_unidad_academica pcd ON dic.id_unidad_academica = pcd.id_unidad_academica\r

    \  GROUP BY u.id_unidad_academica\r

    ),\r

    -- Deduplicacion por rut + periodo + unidad/categoria (doble nombramiento = 1 fila por unidad)\r

    d_unidad AS (\r

    \  SELECT\r

    \    rut_academico, ano, periodo_academico,\r

    \    d.id_unidad_academica,\r

    \    COALESCE(categoria_academica, 'No Informado') AS cat,\r

    \    COALESCE(unidad_academica, 'No Informado') AS uni,\r

    \    COALESCE(jerarquia_unidad_academica, 'No Informado') AS jer,\r

    \    COALESCE(uf.facultad, 'No Informado') AS fac,\r

    \    MAX(dv_academico) AS dv_academico,\r

    \    MIN(fecha_inicio_decreto) AS fecha_inicio_decreto,\r

    \    MAX(fuente_origen) AS fuente_origen\r

    \  FROM d\r

    \  LEFT JOIN unidad_facultad uf ON d.id_unidad_academica = uf.id_unidad_academica\r

    \  GROUP BY ALL\r

    ),\r

    -- 1 fila por rut + periodo; listas alineadas por posicion, ordenadas por id_unidad y categoria\r

    d_periodo AS (\r

    \  SELECT\r

    \    rut_academico, ano, periodo_academico,\r

    \    MAX(dv_academico) AS dv_academico,\r

    \    MIN(fecha_inicio_decreto) AS fecha_inicio_decreto,\r

    \    ARRAY_SORT(COLLECT_LIST(STRUCT(id_unidad_academica AS id, cat, uni, jer, fac))) AS u,\r

    \    ARRAY_JOIN(ARRAY_SORT(COLLECT_SET(fuente_origen)), ' || ') AS fuente_origen\r

    \  FROM d_unidad\r

    \  GROUP BY ALL\r

    )\r

    SELECT\r

    d.rut_academico AS rut,\r

    d.dv_academico AS dv,\r

    p.nombres,\r

    p.primer_apellido AS apellido_paterno,\r

    p.segundo_apellido AS apellido_materno,\r

    p.sexo,\r

    p.fecha_nacimiento,\r

    -- cod_pers falta\r

    d.fecha_inicio_decreto AS fecha_inicio,\r

    ARRAY_JOIN(TRANSFORM(d.u, x -> x.cat), ' || ') AS categoria_academica,\r

    p.nacionalidad,\r

    COALESCE(fa.subtipo_formacion, \"No Informado\") AS tipo_formacion,\r

    ARRAY_JOIN(TRANSFORM(d.u, x -> COALESCE(CAST(x.id AS STRING), 'No Informado')), ' || ') AS id_unidades_academicas,\r

    ARRAY_JOIN(TRANSFORM(d.u, x -> x.uni), ' || ') AS unidades_academicas,\r

    ARRAY_JOIN(TRANSFORM(d.u, x -> x.fac), ' || ') AS facultades,\r

    d.ano,\r

    d.periodo_academico,\r

    p.email_uc AS correo_uc,\r

    d.fuente_origen AS origen_de_datos\r

    FROM d_periodo d\r

    -- INNER JOIN como en la vista SQL Server: solo academicos presentes en personas con email UC (o sin email)\r

    INNER JOIN (\r

    \  SELECT *\r

    \  FROM personas\r

    ) p\r

    ON d.rut_academico = p.rut_funcionario\r

    -- Formacion mas alta por academico (1 fila por rut): grado mas alto, luego especialidad mas alta, luego la mas reciente\r

    LEFT JOIN (\r

    \  SELECT rut_academico, subtipo_formacion\r

    \  FROM formaciones_academicas\r

    \  QUALIFY ROW_NUMBER() OVER (\r

    \    PARTITION BY rut_academico\r

    \    ORDER BY es_grado_mas_alto DESC NULLS LAST, es_especialidad_mas_alta DESC NULLS LAST, anio_obtencion DESC NULLS LAST\r

    \  ) = 1\r

    ) fa\r

    ON d.rut_academico = fa.rut_academico\r

    WHERE d.periodo_academico <= (SELECT periodo FROM periodo_actual)"
checkpoint:
  mode: auto
input:
  - node: source_5
    input_port: data
    output_port: data
  - node: source_3
    input_port: data
    output_port: data
  - node: source_4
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
