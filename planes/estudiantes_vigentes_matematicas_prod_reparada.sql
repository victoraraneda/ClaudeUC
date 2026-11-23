-- =====================================================================================================
-- estudiantes_vigentes_matematicas  ·  REPARACIÓN para PROD tras el cambio de esquema  (BORRADOR, NO APLICADO)
-- Problema (2026-11-12): en PROD el esquema `gold_prod.estudiantes` ya no existe (ahora es `gold_prod.estudiante`, mismas tablas con
--   los nombres antiguos: general, master_data, persona, ...). La vista `gold_prod.views.estudiantes_vigentes_matematicas` apunta al
--   esquema viejo y falla con UC_DEPENDENCY_DOES_NOT_EXIST.
-- Cambio: solo el nombre del esquema (gold_prod.estudiantes.* -> gold_prod.estudiante.*). Misma lógica y mismas 41 columnas.
-- Prueba (solo SELECT, 2026-11-12): 252.993 filas (las mismas de antes), 0 carrera NULL, 0 programas sin match.
-- Lo debe aplicar Ingeniería (escritura en PROD). Ver P-24 en planes/pendientes_e_incongruencias.md.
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
    FROM gold_prod.estudiante.general
    QUALIFY RANK() OVER (PARTITION BY rut ORDER BY plan_estudio DESC) = 1
),

estudiantes_estado AS (
    SELECT
        rut,
        estado_academico
    FROM gold_prod.estudiante.general
    QUALIFY
        ROW_NUMBER() OVER (PARTITION BY rut ORDER BY periodo_academico DESC) = 1
),

estudiantes_matematicas AS (
    SELECT
        g.*,
        m.fch_cambio_situacion,
        m.flg_vigente
    FROM gold_prod.estudiante.general AS g
    INNER JOIN gold_prod.estudiante.master_data AS m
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
    g.id_carrera,
    g.carrera,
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
