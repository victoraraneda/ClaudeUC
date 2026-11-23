# Decretos  (Productos_Refinados)

id: source_a3f1b2c8
template: source
templateVersion: 2.0.0
name: decrees_requests
position:
  x: -1.1257035647279565
  y: -37.14821763602252
description:
  text: Load all data from the silver_dev.decretos.decrees_requests table.
  hash: 1721ed0e
previewCodeHash: ff8106adaa828eb7
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.decretos.decrees_requests
input: []

---
id: source_d7e4c9a1
template: source
templateVersion: 2.0.0
name: decrees_dn_current
position:
  x: -1.1257035647279565
  y: 147.2514071294559
description:
  text: Read all data from the specified table.
  hash: 7e1950c0
previewCodeHash: 96979258047db4de
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.decretos.decrees_dn_current
input: []

---
id: sql_b5c8e2f3
template: sql
templateVersion: 1.0.0
name: Decretos
position:
  x: 371.85741088180106
  y: 65.4971857410882
description:
  text: Retrieve distinct academic appointment records with current valid status and approval, combining requests and current data sources.
  hash: 8c642dd7
previewCodeHash: e1e48c1be741fe4c
codegenHash: 93d0fe419523af76
updatedAt: 1793140981745
previewMode: full
config:
  query: |-
    WITH decreto AS (
    SELECT
    DISTINCT
           r.codigo_decreto AS id_decreto,
           r.numero_decreto,
          LEFT(REPLACE(SPLIT(r.rut_empleado, '-')[0], '.', ''), LEN(REPLACE(SPLIT(r.rut_empleado, '-')[0], '.', '')) ) AS rut,
          CASE 
            WHEN r.rut_empleado_con_dv LIKE '%-%' THEN LOWER(SPLIT(r.rut_empleado_con_dv, '-')[1])
            WHEN r.rut_empleado_con_dv IS NOT NULL THEN LOWER(RIGHT(r.rut_empleado_con_dv, 1))
            ELSE NULL
          END AS dv,
           r.codigo_estado AS id_estado,
           r.nombre_estado,
           r.codigo_categoria as id_categoria_academica,
           r.nombre_categoria as categoria_academica,
           r.codigo_tipo_decreto AS id_tipo_decreto,
           r.nombre_tipo_decreto,
           r.codigo_tipo_planta_categoria AS id_planta_academica,
           INITCAP(r.nombre_tipo_planta_categoria) AS planta_academica,
           CASE
                WHEN r.tipo_interdisciplina LIKE '%doble N.%' THEN 'Doble nombramiento'
                WHEN r.tipo_interdisciplina LIKE '% AC%' THEN 'Nombramiento compartido'
                ELSE 'Nombramiento simple'
           END AS clase_nombramiento,
           r.codigo_unidad_academica AS id_unidad_academica,
           r.nombre_unidad_academica AS unidad_academica,
           CASE
               WHEN TRIM(r.tipo_interdisciplina)  like '%No%' THEN NULL
               ELSE r.tipo_interdisciplina
           END AS tipo_interdisciplina,
           case
             when r.tipo_interdisciplina= 'No' then Null 
             ELSE r.tipo_interdisciplina end as id_jerarquia_unidad_academica,
           CASE
                WHEN TRY_CAST(substring(TRIM(r.tipo_interdisciplina),3,3) AS INT) = 1 THEN 'Primaria'
                WHEN TRY_CAST(substring(TRIM(r.tipo_interdisciplina),3,3) AS INT) >= 2 THEN 'Secundaria'
                ELSE 'Primaria'
           END AS jerarquia_unidad_academica,
           INITCAP(r.estado_categoria) AS estado_categoria,
           r.codigo_nom_compartido AS id_nombramiento_compartido,
           r.codigo_tipo_nombramiento AS id_tipo_nombramiento,
           r.nombre_tipo_nombramiento AS tipo_nombramiento,
           r.estado_nom_compartido AS id_estado_nombramiento_compartido,
           CASE r.estado_nom_compartido
                WHEN 1 THEN 'Inicial'
                WHEN 2 THEN 'Usado'
                WHEN 3 THEN 'Expirado'
           END AS estado_nombramiento_compartido,
           IF(r.estado_tipo_nombramiento IS NULL, 'A','I') as id_estado_tipo_nombramiento,
           IF(r.estado_tipo_nombramiento IS NULL, 'Activo','Inactivo') as estado_tipo_nombramiento,
           r.fecha_inicio,
           r.fecha_fin,
           r.solicitud_descripcion_rechazo,
           r.solicitud_fecha_aprobado_firmado,
           r.solicitud_fecha_aprobado_nivel_i,
           r.solicitud_fecha_aprobado_nivel_ii,
           r.solicitud_fecha_aprobado_nivel_iii,
           r.solicitud_fecha_inicio,
           CASE
           WHEN TRY_CAST(r.fecha_fin AS DATE) > CURRENT_DATE() THEN "Vigente"
           ELSE "No vigente"
           END AS vigencia_por_fecha,
           CASE
           WHEN vigencia_por_fecha ="Vigente" THEN 1
           ELSE 0
           END AS id_vigencia_por_fecha,
           r.fecha_actualizacion_silver as fecha_actualizacion_silver,
           sha2(concat_ws('|',
          r.codigo_estado,
          r.codigo_categoria,
          r.codigo_tipo_planta_categoria,
          r.codigo_tipo_nombramiento,
          r.codigo_unidad_academica,
          r.estado_categoria,
          r.tipo_interdisciplina,
          r.codigo_nom_compartido,
          r.estado_nom_compartido,
          r.fecha_inicio,
          r.fecha_fin,
          r.solicitud_fecha_inicio,
          r.solicitud_fecha_aprobado_nivel_i,
          r.solicitud_fecha_aprobado_nivel_ii,
          r.solicitud_fecha_aprobado_nivel_iii,
          r.solicitud_fecha_aprobado_firmado
        ), 256) AS huella_registro
           
    FROM
        (
            SELECT *
            FROM    (
                    SELECT *, ROW_NUMBER() OVER(
                        PARTITION BY codigo_decreto, rut_empleado, codigo_unidad_academica
                        ORDER BY fecha_actualizacion_silver DESC,
                        CASE
                            WHEN estado_nom_compartido IS NULL OR estado_nom_compartido IN ('1', '2') THEN 0
                            ELSE 1 END,
                        codigo_nom_compartido DESC,
                        CAST(codigo_estado AS INT) DESC
                    ) AS rn
                    FROM (
                        SELECT
                            ano_decreto,
                            apellido_empleado,
                            codigo_categoria,
                            codigo_decreto,
                            codigo_estado,
                            codigo_nom_compartido,
                            codigo_tipo_decreto,
                            codigo_tipo_nombramiento,
                            codigo_tipo_planta_categoria,
                            codigo_unidad_academica,
                            descripcion_categoria,
                            descripcion_tipo_nombramiento,
                            estado_categoria,
                            estado_nom_compartido,
                            estado_tipo_nombramiento,
                            fecha_fin,
                            fecha_inicio,
                            glosa_decreto,
                            nombre_categoria,
                            nombre_completo_empleado,
                            nombre_empleado,
                            nombre_estado,
                            nombre_tipo_decreto,
                            nombre_tipo_nombramiento,
                            nombre_tipo_planta_categoria,
                            nombre_unidad_academica,
                            numero_decreto,
                            rut_empleado,
                            solicitud_descripcion_rechazo,
                            solicitud_fecha_aprobado_firmado,
                            solicitud_fecha_aprobado_nivel_i,
                            solicitud_fecha_aprobado_nivel_ii,
                            solicitud_fecha_aprobado_nivel_iii,
                            solicitud_fecha_inicio,
                            solicitud_migrado,
                            tipo_interdisciplina,
                            rut_empleado_con_dv,
                            fecha_creacion_silver,
                            fecha_actualizacion_silver
                        FROM decrees_requests
                        UNION ALL
                        SELECT
                            ano_decreto,
                            apellido_empleado,
                            codigo_categoria,
                            codigo_decreto,
                            codigo_estado,
                            codigo_nom_compartido,
                            codigo_tipo_decreto,
                            codigo_tipo_nombramiento,
                            codigo_tipo_planta_categoria,
                            codigo_unidad_academica,
                            descripcion_categoria,
                            descripcion_tipo_nombramiento,
                            estado_categoria,
                            estado_nom_compartido,
                            estado_tipo_nombramiento,
                            fecha_fin,
                            fecha_inicio,
                            glosa_decreto,
                            nombre_categoria,
                            nombre_completo_empleado,
                            nombre_empleado,
                            nombre_estado,
                            nombre_tipo_decreto,
                            nombre_tipo_nombramiento,
                            nombre_tipo_planta_categoria,
                            nombre_unidad_academica,
                            numero_decreto,
                            rut_empleado,
                            solicitud_descripcion_rechazo,
                            solicitud_fecha_aprobado_firmado,
                            solicitud_fecha_aprobado_nivel_i,
                            solicitud_fecha_aprobado_nivel_ii,
                            solicitud_fecha_aprobado_nivel_iii,
                            solicitud_fecha_inicio,
                            solicitud_migrado,
                            tipo_interdisciplina,
                            rut_empleado_con_dv,
                            fecha_creacion_silver,
                            fecha_actualizacion_silver
                        FROM decrees_dn_current
                    )
                    )
            WHERE rn = 1
        ) r


    )
     
    SELECT DISTINCT
           TRY_CAST(id_decreto AS BIGINT) AS id_decreto,
           huella_registro,
           TRY_CAST(numero_decreto AS INT) AS numero_decreto,
           TRY_CAST(rut AS BIGINT) AS rut_academico,
           CAST(dv AS STRING) AS dv_academico,
           TRY_CAST(id_estado AS INT) AS id_estado_nombramiento,
           CAST(nombre_estado AS STRING) AS estado_nombramiento,
           TRY_CAST(id_categoria_academica AS INT) AS id_categoria_academica,
           CAST(categoria_academica AS STRING) AS categoria_academica,
           TRY_CAST(id_planta_academica AS INT) AS id_planta_academica,
           CAST(planta_academica AS STRING) AS planta_academica,
           CAST(clase_nombramiento AS STRING) AS clase_nombramiento,
           TRY_CAST(id_tipo_nombramiento AS INT) AS id_tipo_nombramiento,
           CAST(tipo_nombramiento AS STRING) AS tipo_nombramiento,
           TRY_CAST(id_unidad_academica AS INT) AS id_unidad_academica,
           CAST(unidad_academica AS STRING) AS unidad_academica,
           CAST(id_jerarquia_unidad_academica AS STRING) AS id_jerarquia_unidad_academica,
           CAST(jerarquia_unidad_academica AS STRING) AS jerarquia_unidad_academica,
           CASE
            WHEN estado_categoria = '1' THEN "Vigente"
            ELSE "No vigente"
            END                                        AS estado_categoria,
            CAST(id_nombramiento_compartido AS STRING) AS id_nombramiento_compartido,
            TRY_CAST(id_estado_nombramiento_compartido AS INT) AS id_estado_nombramiento_compartido,
            CAST(estado_nombramiento_compartido AS STRING) AS estado_nombramiento_compartido,
            TRY_CAST(fecha_inicio AS DATE) AS fecha_inicio_decreto,
            TRY_CAST(fecha_fin AS DATE) AS fecha_fin_decreto,
            TRY_CAST(id_vigencia_por_fecha AS INT) AS id_vigencia_por_fecha,
            CAST(vigencia_por_fecha AS string) AS vigencia_por_fecha,
            TRY_CAST(solicitud_fecha_inicio AS DATE) AS solicitud_fecha_inicio,
            TRY_CAST(solicitud_fecha_aprobado_nivel_i AS DATE) AS solicitud_fecha_aprobado_nivel_i,
            TRY_CAST(solicitud_fecha_aprobado_nivel_ii AS DATE) AS solicitud_fecha_aprobado_nivel_ii,
            TRY_CAST(solicitud_fecha_aprobado_nivel_iii AS DATE) AS solicitud_fecha_aprobado_nivel_iii,
            TRY_CAST(solicitud_fecha_aprobado_firmado AS DATE) AS solicitud_fecha_aprobado_firmado,
            CAST("Sistema de Nombramientos Académicos" AS STRING) as fuente_origen,
            CAST(NULL AS TIMESTAMP) AS fecha_creacion_origen,
            CAST(NULL AS TIMESTAMP) AS fecha_actualizacion_origen,
            CAST(NULL AS TIMESTAMP) AS fecha_creacion,
            TRY_CAST(null AS TIMESTAMP) AS fecha_actualizacion
        FROM decreto
        WHERE TRY_CAST(id_estado AS INT) IN (6, 8)
        and (id_estado_nombramiento_compartido IS NULL OR id_estado_nombramiento_compartido IN ('1', '2'))
input:
  - node: source_a3f1b2c8
    input_port: data
    output_port: data
  - node: source_d7e4c9a1
    input_port: data
    output_port: data

---
id: output_3
template: output
templateVersion: 4.0.0
name: gold_dev.academico.Decretos
position:
  x: 630.8574108818011
  y: 198.49718574108817
description:
  text: Overwrite the table gold_dev.academico.Decretos with the input data using fast CSV overwrite.
  hash: b782fd3a
codegenHash: 3ffb65aedbea9b19
updatedAt: 1792424239099
previewMode: full
config:
  output_type: table
  catalog: gold_dev
  schema: academico
  table_name: Decretos
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_b5c8e2f3
    input_port: data
    output_port: result
