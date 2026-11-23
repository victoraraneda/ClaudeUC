-- PARCHE TANDA 5 (NO APLICADO en sqlassets). Generado 2026-11-16.
-- Vista: estudiantes_vigentes_matematicas. Cambia las referencias a general/master_data:
-- rut -> rut_estudiante, dv -> dv_estudiante (los alias de salida rut/dv se conservan).
-- Verificado: sobre los mismos datos da el mismo resultado que la version original (268.540 filas, 37.729 RUT, hash identico).
-- Hasta aplicarlo, la version actual de sqlassets falla con g.rut no resuelto.
WITH estudiante_actual AS (
    SELECT
        rut_estudiante AS rut,
        tipo_admision,
        id_programa_academico,
        programa_academico,
        id_unidad_academica_programa,
        unidad_academica_programa,
        nivel_academico_programa,
        plan_periodo,
        plan_estudio,
        SUM(CASE WHEN calificacion >= 4.0 THEN creditos ELSE 0 END)
            OVER (PARTITION BY rut_estudiante, plan_estudio, nivel_academico_programa)
            AS creditos_aprobados,
        SUM(creditos)
            OVER (PARTITION BY rut_estudiante, plan_estudio, nivel_academico_programa)
            AS creditos_acumulados
    FROM gold_dev.estudiante.general
    QUALIFY RANK() OVER (PARTITION BY rut_estudiante ORDER BY plan_estudio DESC) = 1
),

estudiantes_estado AS (
    SELECT
        rut_estudiante AS rut,
        estado_academico
    FROM gold_dev.estudiante.general
    QUALIFY
        ROW_NUMBER() OVER (PARTITION BY rut_estudiante ORDER BY periodo_academico DESC) = 1
),

estudiantes_matematicas AS (
    SELECT
        g.*,
        m.fch_cambio_situacion,
        m.flg_vigente
    FROM gold_dev.estudiante.general AS g
    INNER JOIN gold_dev.estudiante.master_data AS m
        ON g.rut_estudiante = m.rut_estudiante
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
    g.rut_estudiante AS rut,
    g.dv_estudiante AS dv,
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
    ea.programa_academico,
    ea.id_unidad_academica_programa,
    ea.unidad_academica_programa,
    ea.nivel_academico_programa,
    ea.plan_periodo,
    ea.plan_estudio,
    ee.estado_academico,
    g.fch_cambio_situacion AS fecha_cambio_situacion,
    g.id_unidad_academica_curso,
    g.unidad_academica_curso,
    g.nombre_curso,
    pg.id_carrera,
    pg.carrera,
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
LEFT JOIN gold_dev.estudiante.programas_academicos pg
    ON g.id_programa_academico = pg.id_programa_academico
LEFT JOIN estudiante_actual AS ea
    ON g.rut_estudiante = ea.rut
LEFT JOIN estudiantes_estado AS ee
    ON g.rut_estudiante = ee.rut
