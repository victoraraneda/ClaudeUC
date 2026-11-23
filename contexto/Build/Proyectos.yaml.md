# Proyectos  (Build)

id: source_0
template: source
templateVersion: 3.0.0
name: consolidado
position:
  x: -179.8472900390625
  y: -72.38890075683594
description:
  text: "Load data from a specified source: a file, a table, or a managed cloud file, ensuring only one source type is selected and handling each accordingly."
  hash: 0c4ceed4
previewCodeHash: 5a88148d1073806d
codegenHash: d4320a4d29458ff7
updatedAt: 1792509438060
config:
  table_source:
    tableName: silver_dev.dinv__subinter__gesti_n_de_proyectos_internacionales.consolidado
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: roles
position:
  x: -179.8472900390625
  y: 72.61109924316406
description:
  text: Read data from a specified table.
  hash: 64e8b90c
codegenHash: d4320a4d29458ff7
updatedAt: 1792509458880
previewMode: full
config:
  table_source:
    tableName: silver_dev.dinv__subinter__gesti_n_de_proyectos_internacionales.roles
checkpoint:
  mode: auto
input: []

---
id: source_10
template: source
templateVersion: 3.0.0
name: organizaciones_nac
position:
  x: -179.8472900390625
  y: 1376.611099243164
description:
  text: Load data from a specified table.
  hash: a8136540
previewCodeHash: 44413babaf003890
codegenHash: d4320a4d29458ff7
updatedAt: 1792689636298
config:
  table_source:
    tableName: silver_dev.dinv__subnac__gestion.organizaciones
checkpoint:
  mode: auto
input: []

---
id: source_11
template: source
templateVersion: 3.0.0
name: adjudicados
position:
  x: -198.31375052955295
  y: 1655.3369662237808
description:
  text: Retrieve all data from the specified table silver_dev.dtd__proyectos.adjudicados.
  hash: c8bad500
previewCodeHash: f9a26d714c60e965
codegenHash: d4320a4d29458ff7
updatedAt: 1792509637259
config:
  table_source:
    tableName: silver_dev.dtd__proyectos.adjudicados
checkpoint:
  mode: auto
input: []

---
id: source_12
template: source
templateVersion: 3.0.0
name: investigadores_por_proyecto
position:
  x: -214.24085456722696
  y: 1833.9608525255371
description:
  text: Read data from a specified table source.
  hash: "34358652"
previewCodeHash: 67b69c8fa45551ca
codegenHash: d4320a4d29458ff7
updatedAt: 1792509664772
config:
  table_source:
    tableName: silver_dev.dtd__proyectos.investigadores_por_proyecto
checkpoint:
  mode: auto
input: []

---
id: source_13
template: source
templateVersion: 3.0.0
name: postulaciones_dtd
position:
  x: -222.41763601935793
  y: 1954.8569670357322
description:
  text: Read data from a specified table.
  hash: b5be051c
previewCodeHash: ddcdd4de3654b9c9
codegenHash: d4320a4d29458ff7
updatedAt: 1792693639109
config:
  table_source:
    tableName: silver_dev.dtd__proyectos.postulaciones
checkpoint:
  mode: auto
input: []

---
id: source_14_1
template: source
templateVersion: 3.0.0
name: organizaciones_dtd
position:
  x: -236.47699328412565
  y: 2097.415679129414
description:
  text: Read data from a specified table.
  hash: 10b5da8d
previewCodeHash: 8e1ee21934688225
codegenHash: d4320a4d29458ff7
updatedAt: 1792690224694
config:
  table_source:
    tableName: silver_dev.dtd__proyectos.organizaciones
checkpoint:
  mode: auto
input: []

---
id: source_15
template: source
templateVersion: 3.0.0
name: personas_dtd
position:
  x: -233.7073150577174
  y: 2217.6401839596983
description:
  text: Read data from a specified table.
  hash: 0651018e
previewCodeHash: 310c59619d78f10d
codegenHash: d4320a4d29458ff7
updatedAt: 1792690233221
config:
  table_source:
    tableName: silver_dev.dtd__proyectos.personas
checkpoint:
  mode: auto
input: []

---
id: source_18
template: source
templateVersion: 3.0.0
name: instrumento_nac
position:
  x: -203.92600294469537
  y: 1509.6552788309352
description:
  text: Read data from a specified table in the silver_dev schema.
  hash: 953df3df
previewCodeHash: 8d9b55ce3c529690
codegenHash: d4320a4d29458ff7
updatedAt: 1793641837104
config:
  table_source:
    tableName: silver_dev.dinv__subnac__gestion.instrumento
checkpoint:
  mode: auto
input: []

---
id: source_19
template: source
templateVersion: 3.0.0
name: instrumento_dtd
position:
  x: -237.24667151053384
  y: 2362.6401839596983
previewCodeHash: e9f3f4d24cbe1a36
codegenHash: d4320a4d29458ff7
updatedAt: 1793641890406
config:
  table_source:
    tableName: silver_dev.dtd__proyectos.instrumento
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: aux
position:
  x: -178.8472900390625
  y: 220.61109924316406
description:
  text: "Read data from a single configured source: a file, a table, or a managed cloud provider file, and output it as a data table."
  hash: 0d60f2a7
previewCodeHash: 9e6e6356e37965b5
codegenHash: d4320a4d29458ff7
updatedAt: 1792509476402
config:
  table_source:
    tableName: silver_dev.dinv__subinter__gesti_n_de_proyectos_internacionales.aux
checkpoint:
  mode: auto
input: []

---
id: source_3
template: source
templateVersion: 3.0.0
name: categorias
position:
  x: -178.8472900390625
  y: 360.8414210167558
description:
  text: Read data from a specified table.
  hash: 5c303540
previewCodeHash: 82d5dfa6b29974a9
codegenHash: d4320a4d29458ff7
updatedAt: 1792509507555
config:
  table_source:
    tableName: silver_dev.dinv__subinter__gesti_n_de_proyectos_internacionales.categorias
checkpoint:
  mode: auto
input: []

---
id: source_4
template: source
templateVersion: 3.0.0
name: instrumentos
position:
  x: -178.8472900390625
  y: 507.61109924316406
description:
  text: Load data from a specified table in the silver_dev schema.
  hash: 7df87b2f
previewCodeHash: 26e73442ee85140e
codegenHash: d4320a4d29458ff7
updatedAt: 1792509519321
config:
  table_source:
    tableName: silver_dev.dinv__subinter__gesti_n_de_proyectos_internacionales.instrumentos
checkpoint:
  mode: auto
input: []

---
id: source_5
template: source
templateVersion: 3.0.0
name: organizaciones
position:
  x: -178.8472900390625
  y: 652.6110992431641
description:
  text: "Read data from a configured source: file, table, or managed cloud file, returning it as a table."
  hash: 38ab5a3c
previewCodeHash: 9bcab7d55583b803
codegenHash: d4320a4d29458ff7
updatedAt: 1792509534088
config:
  table_source:
    tableName: silver_dev.dinv__subinter__gesti_n_de_proyectos_internacionales.organizaciones
checkpoint:
  mode: auto
input: []

---
id: source_6
template: source
templateVersion: 3.0.0
name: personas
position:
  x: -178.8472900390625
  y: 796.6110992431641
description:
  text: Load data from a specified source, supporting files, tables, or managed cloud providers.
  hash: 8f36b97e
previewCodeHash: 4003bfede5201df1
codegenHash: d4320a4d29458ff7
updatedAt: 1792509550989
config:
  table_source:
    tableName: silver_dev.dinv__subinter__gesti_n_de_proyectos_internacionales.personas
checkpoint:
  mode: auto
input: []

---
id: source_7
template: source
templateVersion: 3.0.0
name: tipo_de_cambio
position:
  x: -178.8472900390625
  y: 942.6110992431641
description:
  text: Read data from a specified table.
  hash: e2cd4acc
previewCodeHash: 90787d5f24f6deae
codegenHash: d4320a4d29458ff7
updatedAt: 1792509566460
config:
  table_source:
    tableName: silver_dev.dinv__subinter__gesti_n_de_proyectos_internacionales.tipo_de_cambio
checkpoint:
  mode: auto
input: []

---
id: source_8
template: source
templateVersion: 3.0.0
name: postulaciones_proyectos
position:
  x: -196.8472900390625
  y: 1097.611099243164
description:
  text: Load data from a specified table in the silver_dev.dinv__subnac__gestion schema.
  hash: eaa282d3
previewCodeHash: bf988f3f36aff820
codegenHash: d4320a4d29458ff7
updatedAt: 1792509589593
config:
  table_source:
    tableName: silver_dev.dinv__subnac__gestion.postulaciones_proyectos
checkpoint:
  mode: auto
input: []

---
id: source_9
template: source
templateVersion: 3.0.0
name: roles_nac
position:
  x: -178.8472900390625
  y: 1232.611099243164
description:
  text: Read data from a specified table.
  hash: 33af58b3
previewCodeHash: 28b70933d93e1bea
codegenHash: d4320a4d29458ff7
updatedAt: 1792689528773
config:
  table_source:
    tableName: silver_dev.dinv__subnac__gestion.roles
checkpoint:
  mode: auto
input: []

---
id: sql_16
template: sql
templateVersion: 1.0.0
name: Proyectos
position:
  x: 382.0078416437669
  y: 1493.8997198827622
description:
  text: Combine and clean project data from various sources, selecting the most relevant record per project and academic role.
  hash: d403b9de
previewCodeHash: 76c3d8394a4e8c0b
codegenHash: 93d0fe419523af76
updatedAt: 1794336621821
previewMode: full
config:
  query: "WITH \r

    \r

    ua_exp AS (\r

    \    SELECT c.id, t.pos, t.ua_id\r

    \    FROM consolidado c\r

    \    LATERAL VIEW posexplode(from_json(c.unidad_academica_de_patrocinio, 'array<string>')) t AS pos, ua_id\r

    ),\r

    ua AS (\r

    \    SELECT e.id,\r

    \           CAST(array_distinct(transform(array_sort(collect_list(\r

    \               CASE WHEN o.id IS NOT NULL THEN named_struct('pos', e.pos, 'nombre', o.nombre) END\r

    \           )), x -> x.nombre)) AS ARRAY<STRING>) AS unidad_academica_patrocinante\r

    \    FROM ua_exp e\r

    \    LEFT JOIN organizaciones o\r

    \        ON e.ua_id = o.id\r

    \    GROUP BY e.id\r

    ),\r

    ocde_exp AS (\r

    \    SELECT c.id, 'area' AS nivel, t.pos, t.cat_id\r

    \    FROM consolidado c\r

    \    LATERAL VIEW posexplode(from_json(c.area_de_conocimiento_ocde, 'array<string>')) t AS pos, cat_id\r

    \    \r

    \    UNION ALL\r

    \    \r

    \    SELECT c.id, 'subarea' AS nivel, t.pos, t.cat_id\r

    \    FROM consolidado c\r

    \    LATERAL VIEW posexplode(from_json(c.subarea_de_conocimiento_ocde, 'array<string>')) t AS pos, cat_id\r

    \    \r

    \    UNION ALL\r

    \    \r

    \    SELECT c.id, 'ods' AS nivel, t.pos, t.cat_id\r

    \    FROM consolidado c\r

    \    LATERAL VIEW posexplode(from_json(c.area_de_impacto_ods, 'array<string>')) t AS pos, cat_id\r

    ),\r

    ocde_nom AS (\r

    \    SELECT e.id, e.nivel, e.pos,\r

    \           REGEXP_REPLACE(TRIM(ca.nombre_esp), '^-\\\\s*', '') AS base\r

    \    FROM ocde_exp e\r

    \    INNER JOIN categorias ca\r

    \        ON e.cat_id = ca.id\r

    ),\r

    ocde_norm AS (\r

    \    SELECT id, nivel, pos, base,\r

    \           regexp_replace(CONCAT(\r

    \               REGEXP_EXTRACT(base, '^([0-9.]+\\\\s*)', 1),\r

    \               UPPER(SUBSTR(REGEXP_REPLACE(base, '^[0-9.]+\\\\s*', ''), 1, 1)),\r

    \               LOWER(SUBSTR(REGEXP_REPLACE(base, '^[0-9.]+\\\\s*', ''), 2))\r

    \           ), '^Sin información$', 'Sin informacion') AS nombre\r

    \    FROM ocde_nom\r

    ),\r

    ocde AS (\r

    \    SELECT id,\r

    \           CAST(array_distinct(transform(array_sort(collect_list(\r

    \               CASE\r

    \                   WHEN nivel = 'area' AND base NOT RLIKE '^[0-9]+\\\\.[0-9]'\r

    \                   THEN named_struct('pos', pos, 'nombre', nombre)\r

    \               END\r

    \           )), x -> x.nombre)) AS ARRAY<STRING>) AS area_conocimiento_ocde,\r

    \           CAST(array_distinct(transform(array_sort(collect_list(\r

    \               CASE\r

    \                   WHEN nivel = 'subarea' AND (base RLIKE '^[0-9]+\\\\.[0-9]' OR base NOT RLIKE '^[0-9]')\r

    \                   THEN named_struct('pos', pos, 'nombre', nombre)\r

    \               END\r

    \           )), x -> x.nombre)) AS ARRAY<STRING>) AS subarea_conocimiento_ocde,\r

    \           CAST(array_distinct(transform(array_sort(collect_list(\r

    \               CASE\r

    \                   WHEN nivel = 'ods'\r

    \                    AND base NOT RLIKE '(?i)^[0-9.]+\\\\s*(Ciencias Naturales|Ingeniería y Tecnología|Ciencias Médicas y de la Salud|Ciencias Agrícolas|Ciencias Sociales|Humanidades)\\\\s*$'\r

    \                   THEN named_struct('pos', pos, 'nombre', nombre)\r

    \               END\r

    \           )), x -> x.nombre)) AS ARRAY<STRING>) AS area_impacto_ods\r

    \    FROM ocde_norm\r

    \    GROUP BY id\r

    ),\r

    tc AS (\r

    \    SELECT x.pid, t.acronimo, t.tipo_de_cambio_a_clp_formato AS tasa\r

    \    FROM tipo_de_cambio t\r

    \    LATERAL VIEW explode(from_json(t.consolidado, 'array<string>')) x AS pid\r

    ),\r

    proyecto_internacional AS (\r

    \    SELECT DISTINCT\r

    \        CAST(c.id AS STRING) AS id_proyecto_origen,\r

    \        TRY_CAST(REPLACE(SPLIT(p.rut, '-')[0], '.', '') AS BIGINT) AS rut_academico,\r

    \        CAST(LOWER(get(SPLIT(p.rut, '-'), 1)) AS STRING) AS dv_academico,\r

    \        INITCAP(CAST(rc.rol_proyecto AS STRING)) AS rol_academico,\r

    \        cast(c.titulo_del_proyecto as string) as titulo_proyecto,\r

    \        Case\r

    \            WHEN a.tipo = 'Estado' THEN\r

    \            CONCAT(\r

    \                UPPER(SUBSTR(CAST(a.name AS STRING), 1, 1)),\r

    \                LOWER(SUBSTR(CAST(a.name AS STRING), 2)) \r

    \            )                        END    AS estado_proyecto,\r

    \        \r

    \        CASE\r

    \            WHEN ar.tipo ='Resultado' THEN \r

    \                CONCAT(\r

    \                UPPER(SUBSTR(CAST(ar.name AS STRING), 1, 1)),\r

    \                LOWER(SUBSTR(CAST(ar.name AS STRING), 2)) \r

    \            )                       END     AS resultado_postulacion,\r

    \            CAST(NULL AS STRING) AS resultado_postulacion_detalle,\r

    \        cast(c.resumen_del_proyecto as string) AS resumen_proyecto,\r

    \        CAST (c.palabras_clave_del_proyecto as string) AS palabras_clave_proyecto,\r

    \        CAST(\r

    \            CASE \r

    \            WHEN UPPER(TRIM(c.fuente_financiamiento)) IN ('INTERNA', 'EXTERNA NACIONAL', 'EXTERNA INTERNACIONAL') \r

    \                THEN 'Investigación' END\r

    \            AS STRING) AS tipo_proyecto,\r

    \        CASE UPPER(TRIM(c.fuente_financiamiento)) \r

    \        WHEN 'INTERNA' THEN 'Interno' \r

    \        WHEN 'EXTERNA NACIONAL' THEN 'Nacional' \r

    \        WHEN 'EXTERNA INTERNACIONAL' THEN 'Internacional' \r

    \        END AS tipo_financiamiento,\r

    \        CAST(o.nombre as string) as agencia_financiamiento,\r

    \        CAST(i.nombre_completo as string ) as instrumento,\r

    \        Cast(c.anio_convocatoria as int) AS anio_convocatoria,\r

    \        Cast(c.anio_postulacion as int) as anio_postulacion,\r

    \        cast(c.anio_adjudicacion as int) as anio_adjudicacion,\r

    \        cast(c.plazo_de_ejecucion as int) as plazo_ejecucion,\r

    \        CAST(c.monto_total_pecuniario_aprobado_del_proyecto_en_clp AS BIGINT) AS monto_total_aprobado_proyecto,\r

    \        CAST(CASE\r

    \                WHEN tc.tasa > 1\r

    \                    AND c.monto_pecuniario_total_promedio_anual > 0\r

    \                    AND c.monto_pecuniario_total_promedio_anual <= c.monto_total_pecuniario_aprobado_del_proyecto_en_original * 1.5\r

    \                    AND c.monto_pecuniario_total_promedio_anual < c.monto_total_pecuniario_aprobado_del_proyecto_en_clp * 0.005\r

    \                    THEN ROUND(c.monto_pecuniario_total_promedio_anual * tc.tasa)\r

    \                ELSE c.monto_pecuniario_total_promedio_anual\r

    \                END AS BIGINT) AS monto_promedio_anual_aprobado,\r

    \        CAST(CASE\r

    \                WHEN tc.tasa > 1\r

    \                    AND c.monto_total_para_la_uc_pecuniario_aprobado_del_proyecto_en_ > 0\r

    \                    AND c.monto_total_para_la_uc_pecuniario_aprobado_del_proyecto_en_ <= c.monto_total_pecuniario_aprobado_del_proyecto_en_original * 1.5\r

    \                    AND c.monto_total_para_la_uc_pecuniario_aprobado_del_proyecto_en_ < c.monto_total_pecuniario_aprobado_del_proyecto_en_clp * 0.005\r

    \                    THEN ROUND(c.monto_total_para_la_uc_pecuniario_aprobado_del_proyecto_en_ * tc.tasa)\r

    \                ELSE c.monto_total_para_la_uc_pecuniario_aprobado_del_proyecto_en_\r

    \                END AS BIGINT) AS monto_total_uc_aprobado,\r

    \        CAST(CASE\r

    \                WHEN tc.tasa > 1\r

    \                    AND c.monto_aprobado_pecuniario_del_subsidio > 0\r

    \                    AND c.monto_aprobado_pecuniario_del_subsidio <= c.monto_total_pecuniario_aprobado_del_proyecto_en_original * 1.5\r

    \                    AND c.monto_aprobado_pecuniario_del_subsidio < c.monto_total_pecuniario_aprobado_del_proyecto_en_clp * 0.005\r

    \                    THEN ROUND(c.monto_aprobado_pecuniario_del_subsidio * tc.tasa)\r

    \                ELSE c.monto_aprobado_pecuniario_del_subsidio\r

    \                END AS BIGINT) AS monto_aprobado_subsidio,\r

    \        CAST(c.monto_pecuniario_aprobado_de_otros_aportantes_en_clp AS BIGINT) AS monto_aprobado_otros_aportantes,\r

    \        CASE\r

    \            WHEN tc.acronimo IS NOT NULL THEN tc.acronimo\r

    \            WHEN c.fuente_financiamiento IN ('Interna', 'Externa Nacional') THEN 'CLP'\r

    \        END AS moneda_original,\r

    \        cast(c.fecha_de_inicio_proyecto as date) as fecha_inicio_proyecto,\r

    \        cast(c.fecha_de_termino_original_proyecto as date) as fecha_termino_proyecto,\r

    \        cast(rc.fecha_inicio_rol as date) as fecha_inicio_rol,\r

    \        cast(rc.fecha_termino_rol as date) as fecha_termino_rol,\r

    \        CASE \r

    \            WHEN size(ocde.area_conocimiento_ocde) = 0 THEN NULL \r

    \        ELSE ocde.area_conocimiento_ocde END AS area_conocimiento_ocde,\r

    \        CASE \r

    \            WHEN size(ocde.subarea_conocimiento_ocde) = 0 THEN NULL \r

    \        ELSE ocde.subarea_conocimiento_ocde END AS subarea_conocimiento_ocde,\r

    \         CASE\r

    \            WHEN size(ocde.area_impacto_ods) = 0 THEN NULL\r

    \        ELSE ocde.area_impacto_ods END AS area_impacto_ods,\r

    \        CASE\r

    \            WHEN size(ua.unidad_academica_patrocinante) = 0 THEN NULL\r

    \        ELSE ua.unidad_academica_patrocinante END AS unidad_academica_patrocinante,\r

    \        CAST(CASE\r

    \            WHEN c.proyecto_interdisciplina='No' OR c.proyecto_interdisciplina= 'NO' THEN 'No'\r

    \            WHEN c.proyecto_interdisciplina='Sí' OR  c.proyecto_interdisciplina= 'SI' THEN 'Sí'\r

    \            WHEN c.proyecto_interdisciplina= 'SIN INFORMACION' THEN 'Sin información'\r

    \            END AS STRING) AS proyecto_interdisciplinario,\r

    \        \r

    \         'dinv_subinter' as fuente_origen,\r

    \         'DINV'AS equipo_gestion,\r

    \         CAST(NULL AS timestamp) AS fecha_creacion,\r

    \         CAST(NULL AS timestamp) AS fecha_actualizacion,\r

    \         CAST(NULL AS timestamp) AS fecha_creacion_origen,\r

    \         CAST(NULL AS timestamp) AS fecha_actualizacion_origen\r

    \    FROM consolidado c\r

    \        INNER JOIN personas p\r

    \            ON from_json(c.ir_nombre_completo, 'array<string>')[0] = p.id\r

    \    \r

    \        LEFT JOIN roles rc\r

    \            ON array_contains(from_json(c.roles_2, 'array<string>'), rc.id)\r

    \            AND\r

    \             rc.rut_rol = p.rut\r

    \        LEFT JOIN aux a\r

    \            ON from_json(c.estado_del_proyecto, 'array<string>')[0] = a.id\r

    \        LEFT JOIN aux ar\r

    \            ON from_json(c.resultado_de_postulacion, 'array<string>')[0] = ar.id\r

    \        LEFT JOIN instrumentos i\r

    \            ON from_json(c.instrumento, 'array<string>')[0] = i.id\r

    \        LEFT JOIN organizaciones o\r

    \            ON from_json(c.institucion_que_financia, 'array<string>')[0] = o.id\r

    \        \r

    \        LEFT JOIN ocde \r

    \            ON c.id = ocde.id\r

    \        LEFT JOIN ua\r

    \            ON c.id = ua.id\r

    \        LEFT JOIN tc\r

    \            ON c.id = tc.pid\r

    \    WHERE p.rut IS NOT NULL\r

    \  -- 1. Estructura válida: acepta formato con puntos (12.345.678-K) o limpio (12345678-K)\r

    \  AND p.rut RLIKE '^([0-9]{1,2}(\\\\.[0-9]{3}){2}|[0-9]{7,8})-[0-9kK]$'\r

    \  -- 2. Asegura que el parseo numérico sea correcto\r

    \  AND TRY_CAST(REPLACE(SPLIT(p.rut, '-')[0], '.', '') AS BIGINT) IS NOT NULL\r

    \  -- 3. Descarta RUTs irrisorios o de prueba (menores a 1.000.000)\r

    \  AND TRY_CAST(REPLACE(SPLIT(p.rut, '-')[0], '.', '') AS BIGINT) >= 1000000\r

    \r

    ),\r

    nac_ua_exp AS (\r

    \    SELECT pp.id, t.pos, t.ua_id\r

    \    FROM postulaciones_proyectos pp\r

    \    LATERAL VIEW posexplode(from_json(pp.unidad_academica_de_patrocinio, 'array<string>')) t AS pos, ua_id\r

    ),\r

    nac_ua AS (\r

    \    SELECT e.id,\r

    \           CAST(array_distinct(transform(array_sort(collect_list(\r

    \               CASE WHEN onac.id IS NOT NULL THEN named_struct('pos', e.pos, 'nombre', onac.nombre) END\r

    \           )), x -> x.nombre)) AS ARRAY<STRING>) AS unidad_academica_patrocinante\r

    \    FROM nac_ua_exp e\r

    \    LEFT JOIN organizaciones_nac onac\r

    \        ON e.ua_id = onac.id\r

    \    GROUP BY e.id\r

    ),\r

    nac_cat AS (\r

    \    SELECT pp.id,\r

    \        transform(transform(from_json(pp.proyecto_area_ocde, 'array<string>'),\r

    \            x -> CONCAT(REGEXP_EXTRACT(TRIM(x), '^([0-9.]+\\\\s*)', 1),\r

    \                        UPPER(SUBSTR(REGEXP_REPLACE(TRIM(x), '^[0-9.]+\\\\s*', ''), 1, 1)),\r

    \                        LOWER(SUBSTR(REGEXP_REPLACE(TRIM(x), '^[0-9.]+\\\\s*', ''), 2)))),\r

    \            x -> CASE WHEN x = 'Sin información' THEN 'Sin informacion' ELSE x END) AS area_conocimiento_ocde,\r

    \        transform(transform(from_json(pp.proyecto_disciplina_ocde, 'array<string>'),\r

    \            x -> CONCAT(REGEXP_EXTRACT(TRIM(x), '^([0-9.]+\\\\s*)', 1),\r

    \                        UPPER(SUBSTR(REGEXP_REPLACE(TRIM(x), '^[0-9.]+\\\\s*', ''), 1, 1)),\r

    \                        LOWER(SUBSTR(REGEXP_REPLACE(TRIM(x), '^[0-9.]+\\\\s*', ''), 2)))),\r

    \            x -> CASE WHEN x = 'Sin información' THEN 'Sin informacion' ELSE x END) AS subarea_conocimiento_ocde,\r

    \        transform(transform(from_json(pp.proyecto_ods, 'array<string>'),\r

    \            x -> CONCAT(REGEXP_EXTRACT(TRIM(x), '^([0-9.]+\\\\s*)', 1),\r

    \                        UPPER(SUBSTR(REGEXP_REPLACE(TRIM(x), '^[0-9.]+\\\\s*', ''), 1, 1)),\r

    \                        LOWER(SUBSTR(REGEXP_REPLACE(TRIM(x), '^[0-9.]+\\\\s*', ''), 2)))),\r

    \            x -> CASE WHEN x = 'Sin información' THEN 'Sin informacion' ELSE x END) AS area_impacto_ods\r

    \    FROM postulaciones_proyectos pp\r

    ),\r

    proyecto_nacional AS (\r

    \    SELECT DISTINCT\r

    \        CAST(pp.id AS STRING) AS id_proyecto_origen,\r

    \        TRY_CAST(REPLACE(SPLIT(get(from_json(r.pa_rut, 'array<string>'), 0), '-')[0], '.', '') AS BIGINT) AS rut_academico,\r

    \        CAST(LOWER(get(SPLIT(get(from_json(r.pa_rut, 'array<string>'), 0), '-'), 1)) AS STRING) AS dv_academico,\r

    \        INITCAP(CAST(r.rol_investigador AS STRING)) AS rol_academico,\r

    \        CAST(pp.proyecto_titulo AS STRING) AS titulo_proyecto,\r

    \        regexp_replace(CONCAT(UPPER(SUBSTR(pp.pa_estado_del_proyecto, 1, 1)), LOWER(SUBSTR(pp.pa_estado_del_proyecto, 2))), '^Termino anticipado$', 'Término anticipado') AS estado_proyecto,\r

    \        regexp_replace(CONCAT(UPPER(SUBSTR(pp.pa_resultado_de_postulacion, 1, 1)), LOWER(SUBSTR(pp.pa_resultado_de_postulacion, 2))), '^En evaluacion$', 'En evaluación') AS resultado_postulacion,\r

    \        CONCAT(UPPER(SUBSTR(pp.resultado_postulacion, 1, 1)), LOWER(SUBSTR(pp.resultado_postulacion, 2))) AS resultado_postulacion_detalle,\r

    \        CAST(pp.proyecto_abstract AS STRING) AS resumen_proyecto,\r

    \        CAST(pp.proyecto_palabras_claves AS STRING) AS palabras_clave_proyecto,\r

    \        CAST( CASE \r

    \                WHEN UPPER(TRIM(pp.instrumento)) IN (\r

    \                    'CIENCIA PUBLICA- PRODUCTOS',\r

    \                    'CIENCIA PUBLICA- ESPACIOS',\r

    \                    'CIENCIA PUBLICA- P COMUNITARIOS',\r

    \                    'CIENCIA PUBLICA- DISTRIBUCION',\r

    \                    'EXPLORA',\r

    \                    'EXPLORA SALUD MENTAL',\r

    \                    'PAR EXPLORA'\r

    \                                             ) THEN 'Divulgación'\r

    \                WHEN UPPER(TRIM(pp.fuente_financiamiento)) IN ('INTERNO', 'EXTERNO') \r

    \                THEN 'Investigación'\r

    \                END AS STRING) AS tipo_proyecto,\r

    \         CASE UPPER(TRIM(pp.fuente_financiamiento)) \r

    \         WHEN 'INTERNO' THEN 'Interno' \r

    \         WHEN 'EXTERNO' THEN 'Nacional'\r

    \          END AS tipo_financiamiento,\r

    \        CAST(pp.agencia AS STRING) AS agencia_financiamiento,\r

    \        CAST(i_nac.instrumento AS STRING) AS instrumento,\r

    \        CAST(pp.anio_convocatoria AS INT) AS anio_convocatoria,\r

    \        CAST(pp.anio_postulacion AS INT) AS anio_postulacion,\r

    \        CAST(pp.anio_adjudicacion AS INT) AS anio_adjudicacion,\r

    \        TRY_CAST(pp.pa_plazo_de_ejecucion AS INT) AS plazo_ejecucion,\r

    \        CAST(pp.monto_total_pecuniario_aprobado AS BIGINT) AS monto_total_aprobado_proyecto,\r

    \        CAST(pp.monto_total_pecuniario_promedio_anual_aprobado AS BIGINT) AS monto_promedio_anual_aprobado,\r

    \        CAST(pp.monto_total_uc_pecuniario_aprobado AS BIGINT) AS monto_total_uc_aprobado,\r

    \        CAST(pp.monto_aprobado_pecuniario_del_subsidio AS BIGINT) AS monto_aprobado_subsidio,\r

    \        CAST(pp.monto_aprobado_pecuniario_otros_aportantes AS BIGINT) AS monto_aprobado_otros_aportantes,\r

    \        'CLP' AS moneda_original,\r

    \        CAST(pp.fecha_inicio_proyecto AS DATE) AS fecha_inicio_proyecto,\r

    \        CAST(pp.fecha_original_de_termino_proyecto AS DATE) AS fecha_termino_proyecto,\r

    \        CAST(r.fecha_inicio_rol AS DATE) AS fecha_inicio_rol,\r

    \        CAST(r.fecha_termino_rol AS DATE) AS fecha_termino_rol,\r

    \        CASE WHEN size(nc.area_conocimiento_ocde) = 0 THEN NULL ELSE nc.area_conocimiento_ocde END AS area_conocimiento_ocde,\r

    \        CASE WHEN size(nc.subarea_conocimiento_ocde) = 0 THEN NULL ELSE nc.subarea_conocimiento_ocde END AS subarea_conocimiento_ocde,\r

    \        CASE WHEN size(nc.area_impacto_ods) = 0 THEN NULL ELSE nc.area_impacto_ods END AS area_impacto_ods,\r

    \        CASE WHEN size(nu.unidad_academica_patrocinante) = 0 THEN NULL ELSE nu.unidad_academica_patrocinante END AS unidad_academica_patrocinante,\r

    \        CAST(CASE\r

    \            WHEN pp.proyecto_interdisciplinario = 'NO' THEN 'No'\r

    \            WHEN pp.proyecto_interdisciplinario = 'SI' THEN 'Sí'\r

    \            WHEN pp.proyecto_interdisciplinario = 'SIN INFORMACION' THEN 'Sin información'\r

    \        END AS STRING) AS proyecto_interdisciplinario,\r

    \        'dinv_subnac' AS fuente_origen,\r

    \        'DINV' AS equipo_gestion,\r

    \        CAST(NULL AS TIMESTAMP) AS fecha_creacion,\r

    \        CAST(NULL AS TIMESTAMP) AS fecha_actualizacion,\r

    \        CAST(NULL AS TIMESTAMP) AS fecha_creacion_origen,\r

    \        CAST(NULL AS TIMESTAMP) AS fecha_actualizacion_origen\r

    \    FROM postulaciones_proyectos pp\r

    \    LEFT JOIN roles_nac r\r

    \    ON array_contains(from_json(r.postulacion_proyecto_asociado, 'array<string>'), pp.id)\r

    \        \r

    \    LEFT JOIN nac_cat nc\r

    \        ON pp.id = nc.id\r

    \    LEFT JOIN nac_ua nu\r

    \        ON pp.id = nu.id\r

    \    LEFT JOIN instrumento_nac i_nac\r

    \        ON get(from_json(pp.instrumentos, 'array<string>'), 0) = i_nac.id\r

    \    WHERE get(from_json(r.pa_rut, 'array<string>'), 0) IS NOT NULL\r

    \  -- 1. Estructura válida (con/sin puntos, guion y DV)\r

    \        AND get(from_json(r.pa_rut, 'array<string>'), 0) RLIKE '^([0-9]{1,2}(\\\\.[0-9]{3}){2}|[0-9]{7,8})-[0-9kK]$'\r

    \  -- 2. Asegura que el casteo a BIGINT no devuelva NULL\r

    \        AND TRY_CAST(REPLACE(SPLIT(get(from_json(r.pa_rut, 'array<string>'), 0), '-')[0], '.', '') AS BIGINT) IS NOT NULL\r

    \  -- 3. Descarta RUTs de prueba o ficticios (< 1.000.000)\r

    \        AND TRY_CAST(REPLACE(SPLIT(get(from_json(r.pa_rut, 'array<string>'), 0), '-')[0], '.', '') AS BIGINT) >= 1000000\r

    ),proyectos_desarrollo AS (\r

    \    SELECT DISTINCT\r

    \        CAST(ad.id AS STRING) AS id_proyecto_origen,\r

    \        TRY_CAST(REPLACE(SPLIT(ip.rut_investigador_uc, '-')[0], '.', '') AS BIGINT) AS rut_academico,\r

    \        CAST(LOWER(get(SPLIT(ip.rut_investigador_uc, '-'), 1)) AS STRING) AS dv_academico,\r

    \        INITCAP(CAST(ip.rol AS STRING)) AS rol_academico,\r

    \        CAST(ad.titulo_del_proyecto AS STRING) AS titulo_proyecto,\r

    \        regexp_replace(CONCAT(UPPER(SUBSTR(ad.estado_del_proyecto, 1, 1)), LOWER(SUBSTR(ad.estado_del_proyecto, 2))), '^Termino anticipado$', 'Término anticipado') AS estado_proyecto,\r

    \        CONCAT(UPPER(SUBSTR(pd.resultado_de_postulacion, 1, 1)), LOWER(SUBSTR(pd.resultado_de_postulacion, 2))) AS resultado_postulacion,\r

    \        CAST(NULL AS STRING) AS resultado_postulacion_detalle,\r

    \        CAST(ad.resumen_del_proyecto AS STRING) AS resumen_proyecto,\r

    \        CAST(ad.palabras_clave_del_proyecto AS STRING) AS palabras_clave_proyecto,\r

    \        CAST(ad.tipo_de_proyecto AS STRING) AS tipo_proyecto,\r

    \        CASE\r

    \         UPPER(TRIM(pd.fuente_financiamiento)) \r

    \         WHEN 'INTERNA' THEN 'Interno' \r

    \         WHEN 'EXTERNA NACIONAL' THEN 'Nacional' \r

    \         WHEN 'EXTERNA INTERNACIONAL' THEN 'Internacional' \r

    \         END AS tipo_financiamiento,\r

    \        CAST(get(from_json(ad.institucion_que_financia, 'array<string>'), 0) AS STRING) AS agencia_financiamiento,\r

    \        CAST(ad.instrumento AS STRING) AS instrumento,\r

    \        CAST(ad.anio_convocatoria AS INT) AS anio_convocatoria,\r

    \        CAST(TRY_CAST(ad.anio_de_postulacion AS DOUBLE) AS INT) AS anio_postulacion,\r

    \        CAST(TRY_CAST(ad.anio_de_adjudicacion AS DOUBLE) AS INT) AS anio_adjudicacion,\r

    \        TRY_CAST(ad.plazo_de_ejecucion AS INT) AS plazo_ejecucion,\r

    \        CAST(ad.monto_total_pecuniario_aprobado_del_proyecto AS BIGINT) AS monto_total_aprobado_proyecto,\r

    \        CAST(ad.monto_total_pecuniario_promedio_anual_aprobado_del_proyecto AS BIGINT) AS monto_promedio_anual_aprobado,\r

    \        CAST(ad.monto_total_uc_pecuniario_aprobado_del_proyecto AS BIGINT) AS monto_total_uc_aprobado,\r

    \        CAST(ad.monto_aprobado_pecuniario_del_subsidio AS BIGINT) AS monto_aprobado_subsidio,\r

    \        CAST(ad.monto_aprobado_pecuniario_de_otros_aportantes AS BIGINT) AS monto_aprobado_otros_aportantes,\r

    \        'CLP' AS moneda_original,\r

    \        TRY_CAST(ad.fecha_de_inicio AS DATE) AS fecha_inicio_proyecto,\r

    \        TRY_CAST(ad.fecha_de_termino AS DATE) AS fecha_termino_proyecto,\r

    \        TRY_CAST(ip.fecha_de_inicio_rol AS DATE) AS fecha_inicio_rol,\r

    \        TRY_CAST(ip.fecha_de_termino_rol AS DATE) AS fecha_termino_rol,\r

    \        CASE WHEN REGEXP_EXTRACT(TRIM(ad.area_de_conocimiento_ocde), '^0*([0-9]+)', 1) <> '' THEN\r

    \            array(CONCAT(REGEXP_EXTRACT(TRIM(ad.area_de_conocimiento_ocde), '^0*([0-9]+)', 1), '. ',\r

    \                         UPPER(SUBSTR(REGEXP_REPLACE(TRIM(ad.area_de_conocimiento_ocde), '^[0-9.]+\\\\s*', ''), 1, 1)),\r

    \                         LOWER(SUBSTR(REGEXP_REPLACE(TRIM(ad.area_de_conocimiento_ocde), '^[0-9.]+\\\\s*', ''), 2))))\r

    \        WHEN TRIM(ad.area_de_conocimiento_ocde) <> '' THEN\r

    \            array(regexp_replace(CONCAT(UPPER(SUBSTR(TRIM(ad.area_de_conocimiento_ocde), 1, 1)), LOWER(SUBSTR(TRIM(ad.area_de_conocimiento_ocde), 2))), '^Sin información$', 'Sin informacion'))\r

    \        END AS area_conocimiento_ocde,\r

    \        CASE WHEN TRIM(ad.sub_area_de_conocimiento_ocde) <> '' THEN\r

    \            array(regexp_replace(CONCAT(REGEXP_EXTRACT(TRIM(ad.sub_area_de_conocimiento_ocde), '^([0-9.]+\\\\s*)', 1),\r

    \                         UPPER(SUBSTR(REGEXP_REPLACE(TRIM(ad.sub_area_de_conocimiento_ocde), '^[0-9.]+\\\\s*', ''), 1, 1)),\r

    \                         LOWER(SUBSTR(REGEXP_REPLACE(TRIM(ad.sub_area_de_conocimiento_ocde), '^[0-9.]+\\\\s*', ''), 2))), '^Sin información$', 'Sin informacion'))\r

    \        END AS subarea_conocimiento_ocde,\r

    \        CASE WHEN TRIM(ad.area_de_impacto_ods) <> '' THEN\r

    \            array(regexp_replace(CONCAT(UPPER(SUBSTR(TRIM(ad.area_de_impacto_ods), 1, 1)), LOWER(SUBSTR(TRIM(ad.area_de_impacto_ods), 2))), '^Sin información$', 'Sin informacion'))\r

    \        END AS area_impacto_ods,\r

    \        CASE WHEN od.nombre IS NOT NULL THEN array(od.nombre) END AS unidad_academica_patrocinante,\r

    \        CAST(NULL AS STRING) AS proyecto_interdisciplinario,\r

    \        'dtd' AS fuente_origen,\r

    \        'DTD' AS equipo_gestion,\r

    \        CAST(NULL AS TIMESTAMP) AS fecha_creacion,\r

    \        CAST(NULL AS TIMESTAMP) AS fecha_actualizacion,\r

    \        CAST(NULL AS TIMESTAMP) AS fecha_creacion_origen,\r

    \        CAST(NULL AS TIMESTAMP) AS fecha_actualizacion_origen\r

    \    FROM adjudicados ad\r

    \    LEFT JOIN investigadores_por_proyecto ip\r

    \        ON ip.codigo_proyecto = ad.id\r

    \        \r

    \    LEFT JOIN postulaciones_dtd pd\r

    \        ON get(from_json(ad.postulaciones, 'array<string>'), 0) = pd.id\r

    \    LEFT JOIN organizaciones_dtd od\r

    \        ON pd.unidad_academica_de_patrocinio = od.id\r

    \   \r

    \    WHERE COALESCE(ad.tipo_de_proyecto, '') <> 'Proyecto Estudiante'\r

    \        AND ip.rut_investigador_uc IS NOT NULL\r

    \        AND ip.rut_investigador_uc RLIKE '^([0-9]{1,2}(\\\\.[0-9]{3}){2}|[0-9]{7,8})-[0-9kK]$'\r

    \        AND TRY_CAST(REPLACE(SPLIT(ip.rut_investigador_uc, '-')[0], '.', '') AS BIGINT) IS NOT NULL\r

    \        AND TRY_CAST(REPLACE(SPLIT(ip.rut_investigador_uc, '-')[0], '.', '') AS BIGINT) >= 1000000\r

    ),combinado AS (\r

    SELECT * FROM proyecto_internacional\r

    UNION ALL\r

    SELECT * FROM proyecto_nacional\r

    UNION ALL\r

    SELECT * FROM proyectos_desarrollo\r

    ),\r

    pk AS (\r

    \    SELECT *, ROW_NUMBER() OVER(\r

    \        PARTITION BY id_proyecto_origen, rut_academico, rol_academico\r

    \        ORDER BY\r

    \            fecha_inicio_rol DESC NULLS LAST,\r

    \            fecha_termino_rol DESC NULLS LAST,\r

    \            resultado_postulacion_detalle DESC NULLS LAST,\r

    \            unidad_academica_patrocinante IS NULL ASC\r

    \    ) AS rn_pk\r

    \    FROM combinado\r

    \    WHERE rut_academico IS NOT NULL\r

    \      AND dv_academico RLIKE '^[0-9k]$'\r

    \      \r

    )\r

    \r

    SELECT\r

    id_proyecto_origen,\r

    sha2(concat_ws('|',\r

    \    COALESCE(rol_academico, ''),\r

    \    COALESCE(titulo_proyecto, ''),\r

    \    COALESCE(estado_proyecto, ''),\r

    \    COALESCE(resultado_postulacion, ''),\r

    \    COALESCE(resultado_postulacion_detalle, ''),\r

    \    COALESCE(palabras_clave_proyecto, ''),\r

    \    COALESCE(tipo_proyecto, ''),\r

    \    COALESCE(tipo_financiamiento, ''),\r

    \    COALESCE(agencia_financiamiento, ''),\r

    \    COALESCE(instrumento, ''),\r

    \    COALESCE(CAST(anio_convocatoria AS STRING), ''),\r

    \    COALESCE(CAST(anio_postulacion AS STRING), ''),\r

    \    COALESCE(CAST(anio_adjudicacion AS STRING), ''),\r

    \    COALESCE(CAST(plazo_ejecucion AS STRING), ''),\r

    \    COALESCE(CAST(monto_total_aprobado_proyecto AS STRING), ''),\r

    \    COALESCE(CAST(monto_promedio_anual_aprobado AS STRING), ''),\r

    \    COALESCE(CAST(monto_total_uc_aprobado AS STRING), ''),\r

    \    COALESCE(CAST(monto_aprobado_subsidio AS STRING), ''),\r

    \    COALESCE(CAST(monto_aprobado_otros_aportantes AS STRING), ''),\r

    \    COALESCE(CAST(fecha_inicio_proyecto AS STRING), ''),\r

    \    COALESCE(CAST(fecha_termino_proyecto AS STRING), ''),\r

    \    COALESCE(CAST(fecha_inicio_rol AS STRING), ''),\r

    \    COALESCE(CAST(fecha_termino_rol AS STRING), ''),\r

    \    COALESCE(array_join(area_conocimiento_ocde, ';'), ''),\r

    \    COALESCE(array_join(subarea_conocimiento_ocde, ';'), ''),\r

    \    COALESCE(array_join(area_impacto_ods, ';'), ''),\r

    \    COALESCE(array_join(unidad_academica_patrocinante, ';'), ''),\r

    \    COALESCE(proyecto_interdisciplinario, '')\r

    ), 256) AS huella_registro,\r

    rut_academico,\r

    dv_academico,\r

    rol_academico,\r

    titulo_proyecto,\r

    estado_proyecto,\r

    resultado_postulacion,\r

    resultado_postulacion_detalle,\r

    resumen_proyecto,\r

    palabras_clave_proyecto,\r

    tipo_proyecto,\r

    tipo_financiamiento,\r

    agencia_financiamiento,\r

    instrumento,\r

    anio_convocatoria,\r

    anio_postulacion,\r

    anio_adjudicacion,\r

    plazo_ejecucion,\r

    monto_total_aprobado_proyecto,\r

    monto_promedio_anual_aprobado,\r

    monto_total_uc_aprobado,\r

    monto_aprobado_subsidio,\r

    monto_aprobado_otros_aportantes,\r

    fecha_inicio_proyecto,\r

    fecha_termino_proyecto,\r

    fecha_inicio_rol,\r

    fecha_termino_rol,\r

    area_conocimiento_ocde,\r

    subarea_conocimiento_ocde,\r

    area_impacto_ods,\r

    unidad_academica_patrocinante,\r

    proyecto_interdisciplinario,\r

    fuente_origen,\r

    equipo_gestion,\r

    fecha_creacion,\r

    fecha_actualizacion,   \r

    fecha_creacion_origen,\r

    fecha_actualizacion_origen\r

    FROM pk WHERE rn_pk = 1  \r\n"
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
  - node: source_6
    input_port: data
    output_port: data
  - node: source_4
    input_port: data
    output_port: data
  - node: source_5
    input_port: data
    output_port: data
  - node: source_3
    input_port: data
    output_port: data
  - node: source_7
    input_port: data
    output_port: data
  - node: source_8
    input_port: data
    output_port: data
  - node: source_9
    input_port: data
    output_port: data
  - node: source_10
    input_port: data
    output_port: data
  - node: source_11
    input_port: data
    output_port: data
  - node: source_12
    input_port: data
    output_port: data
  - node: source_13
    input_port: data
    output_port: data
  - node: source_14_1
    input_port: data
    output_port: data
  - node: source_15
    input_port: data
    output_port: data
  - node: source_18
    input_port: data
    output_port: data
  - node: source_19
    input_port: data
    output_port: data

---
id: output_17
template: output
templateVersion: 4.0.0
name: gold_dev.academico.proyectos
position:
  x: 656.1938523938559
  y: 1438.0199507481698
description:
  text: Write data to a table in the specified catalog and schema with overwrite mode, using fast CSV optimization if applicable.
  hash: 17dfef45
codegenHash: f501021499cad43f
updatedAt: 1792768236306
previewMode: full
config:
  output_type: table
  catalog: gold_dev
  schema: academico
  table_name: proyectos
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_16
    input_port: data
    output_port: result
