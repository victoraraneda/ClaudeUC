-- =====================================================================================================
-- estudiantes_vigentes_matematicas  ·  VERSIÓN CON gold_dev.estudiante.programas_academicos  (BORRADOR, NO APLICADO)
-- Origen: /Workspace/Users/victor.araneda@uc.cl/sqlassets/resources/sql/estudiantes_vigentes_matematicas.sql (sin cambios al 2026-11-12)
-- Qué cambia: las columnas de programa ya no salen de `general` sino de `programas_academicos`, cruzada por id_programa_academico
--   (llave única, 1:1): programa_academico, id_unidad_academica_programa, unidad_academica_programa, nivel_academico_programa
--   (vía `ea`, el plan más reciente) e id_carrera, carrera (vía `g`, el registro del curso). Se conservan nombres, orden y tipos
--   de las 41 columnas de salida (verificado con DESCRIBE QUERY).
-- Para PROD: cambiar `gold_dev.estudiante.programas_academicos` por `gold_prod.estudiante.programas_academicos` cuando esa tabla
--   exista en prod (hoy solo existe `gold_prod.estudiantes.programas_academicos`, el legado) y mantener las demás tablas como están.
-- Prueba (solo conteos, 2026-11-12): dev 268.540 filas; prod 252.993 filas, 0 diferencias en prod. Ver P-22.
-- =====================================================================================================
WITH estudiante_actual AS (
    SELECT
        rut,
        tipo_admision,
        id_programa_academico,
        programa_academico,
        id_unidad_academica_programa,
        unidad_academica_programa,
        nivel_academico_programa,
        plan_periodo,
        plan_estudio,
        SUM(CASE WHEN calificacion >= 4.0 THEN creditos ELSE 0 END)
            OVER (PARTITION BY rut, plan_estudio, nivel_academico_programa)
            AS creditos_aprobados,
        SUM(creditos)
            OVER (PARTITION BY rut, plan_estudio, nivel_academico_programa)
            AS creditos_acumulados
    FROM gold_dev.estudiantes.general
    QUALIFY RANK() OVER (PARTITION BY rut ORDER BY plan_estudio DESC) = 1
),

estudiantes_estado AS (
    SELECT
        rut,
        estado_academico
    FROM gold_dev.estudiantes.general
    QUALIFY
        ROW_NUMBER() OVER (PARTITION BY rut ORDER BY periodo_academico DESC) = 1
),

estudiantes_matematicas AS (
    SELECT
        g.*,
        m.fch_cambio_situacion,
        m.flg_vigente
    FROM gold_dev.estudiantes.general AS g
    INNER JOIN gold_dev.estudiantes.master_data AS m
        ON g.rut = m.rut
    WHERE
        (
            g.id_unidad_academica_curso = 6
            OR g.sigla_curso IN ('VRA1323', 'VRA4000')
        )
        AND g.id_tipo_registro_seccion IN ('RW', 'RQ', 'RE', 'RS')
        AND m.flg_vigente = 1
)

SELECT DISTINCT
    g.primer_apellido AS apellido_paterno,
    g.segundo_apellido AS apellido_materno,
    g.nombres,
    g.rut,
    g.dv,
    g.email_uc,
    g.sexo AS genero,
    g.fecha_nacimiento,
    g.pais_origen,
    g.region,
    g.ciudad,
    g.comuna,
    g.calle_numerada,
    g.numero,
    g.departamento,
    ea.tipo_admision,
    ea.id_programa_academico,
    pa_ea.programa_academico,
    pa_ea.id_unidad_academica AS id_unidad_academica_programa,
    pa_ea.unidad_academica AS unidad_academica_programa,
    pa_ea.nivel_academico AS nivel_academico_programa,
    ea.plan_periodo,
    ea.plan_estudio,
    ee.estado_academico,
    g.fch_cambio_situacion AS fecha_cambio_situacion,
    g.id_unidad_academica_curso,
    g.unidad_academica_curso,
    g.nombre_curso,
    pa_g.id_carrera,
    pa_g.carrera,
    g.nivel_academico_curso,
    g.periodo_academico,
    g.numero_curso,
    g.sigla_curso,
    g.materia,
    g.numero_seccion,
    g.nrc,
    g.creditos,
    g.calificacion,
    ea.creditos_aprobados,
    ea.creditos_acumulados
FROM estudiantes_matematicas AS g
LEFT JOIN estudiante_actual AS ea
    ON g.rut = ea.rut
LEFT JOIN estudiantes_estado AS ee
    ON g.rut = ee.rut
LEFT JOIN gold_dev.estudiante.programas_academicos AS pa_ea
    ON pa_ea.id_programa_academico = ea.id_programa_academico
LEFT JOIN gold_dev.estudiante.programas_academicos AS pa_g
    ON pa_g.id_programa_academico = g.id_programa_academico
