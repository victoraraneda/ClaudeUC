# VDP - cubo_decreto_pa  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: decretos
position:
  x: -161.20001220703125
  y: 165.9000015258789
description:
  text: "Load data from a configured source: either a file, table, or managed cloud source, ensuring exactly one source is chosen and applying necessary transformations."
  hash: f6ef40ab
previewCodeHash: 1ed45fc9112651b3
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793626592561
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
  x: 102.0062255859375
  y: 161.4093780517578
description:
  text: Combine primary and secondary academic decrees with specific conditions and show their details, including linked secondary units or standalone secondary decrees.
  hash: 4082ebb2
previewCodeHash: 65bd177d6493120b
codegenHash: 93d0fe419523af76
updatedAt: 1793626631493
config:
  query: "WITH d AS (\r

    \  SELECT * FROM gold_dev.academico.decretos\r

    \  WHERE id_estado_nombramiento IN (6, 8)\r

    ),\r

    prim AS (SELECT * FROM d WHERE jerarquia_unidad_academica = 'Primaria'),\r

    sec AS (SELECT * FROM d WHERE jerarquia_unidad_academica = 'Secundaria'),\r

    pares AS (\r

    \  SELECT\r

    \    p.id_decreto AS id_decreto_primario,\r

    \    s.id_decreto AS id_decreto_secundario,\r

    \    s.unidad_academica AS unidad_secundaria\r

    \  FROM prim p\r

    \  JOIN sec s\r

    \    ON  p.rut_academico = s.rut_academico\r

    \    AND p.clase_nombramiento <> 'Nombramiento simple'\r

    \    AND p.id_unidad_academica <> s.id_unidad_academica\r

    \    AND (\r

    \          p.id_nombramiento_compartido = s.id_nombramiento_compartido\r

    \       OR (s.fecha_inicio_decreto <= p.fecha_fin_decreto AND s.fecha_fin_decreto >= p.fecha_inicio_decreto)\r

    \    )\r

    ),\r

    sec_por_decreto AS (\r

    \  SELECT\r

    \    id_decreto_primario AS id_decreto,\r

    \    concat_ws(', ', array_sort(collect_set(unidad_secundaria))) AS unidad_secundaria\r

    \  FROM pares\r

    \  GROUP BY id_decreto_primario\r

    )\r

    SELECT\r

    p.rut_academico AS rut,\r

    p.id_decreto AS numero_solicitud,\r

    p.numero_decreto AS numero_decreto,\r

    p.id_estado_nombramiento AS id_estado_solicitud_decreto,\r

    p.estado_nombramiento AS estado_solicitud_decreto,\r

    p.fecha_inicio_decreto AS fecha_inicio,\r

    p.fecha_fin_decreto AS fecha_fin,\r

    p.id_unidad_academica,\r

    p.unidad_academica AS unidad_principal,\r

    p.categoria_academica AS descripcion_categoria_academica,\r

    p.planta_academica,\r

    NULL AS antecedente_decreto,\r

    p.solicitud_fecha_aprobado_nivel_i AS fecha_evaluacion_nivel_1,\r

    p.solicitud_fecha_aprobado_nivel_ii AS fecha_evaluacion_nivel_2,\r

    p.solicitud_fecha_aprobado_nivel_iii AS fecha_evaluacion_nivel_3,\r

    sp.unidad_secundaria\r

    FROM prim p\r

    LEFT JOIN sec_por_decreto sp ON p.id_decreto = sp.id_decreto\r

    \r

    UNION ALL\r

    \r

    -- Secundarios sin primario vinculado\r

    SELECT\r

    s.rut_academico AS rut,\r

    s.id_decreto AS numero_solicitud,\r

    s.numero_decreto AS numero_decreto,\r

    s.id_estado_nombramiento AS id_estado_solicitud_decreto,\r

    s.estado_nombramiento AS estado_solicitud_decreto,\r

    s.fecha_inicio_decreto AS fecha_inicio,\r

    s.fecha_fin_decreto AS fecha_fin,\r

    NULL AS id_unidad_academica,\r

    NULL AS unidad_principal,\r

    s.categoria_academica AS descripcion_categoria_academica,\r

    s.planta_academica,\r

    NULL AS antecedente_decreto,\r

    s.solicitud_fecha_aprobado_nivel_i AS fecha_evaluacion_nivel_1,\r

    s.solicitud_fecha_aprobado_nivel_ii AS fecha_evaluacion_nivel_2,\r

    s.solicitud_fecha_aprobado_nivel_iii AS fecha_evaluacion_nivel_3,\r

    s.unidad_academica AS unidad_secundaria\r

    FROM sec s\r

    WHERE NOT EXISTS (SELECT 1 FROM pares pr WHERE pr.id_decreto_secundario = s.id_decreto)"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
