-- =====================================================================================
-- gold_dev.estudiante.transferencias_externas  ·  nodo `construccion_tabla` corregido
-- VDP: /Workspace/Productos_de_datos/Build/Transferencias Externas - VDP
-- Estado: BORRADOR, NO APLICADO. Es el SQL del nodo (sin los escapes \r del export).
-- Fuentes del nodo (nombres de los `source`): estados_academicos (gold_dev.estudiante.estados_academicos),
--   shrtrce / shrtrcr / shrtrit (silver_dev.saturn.*).
-- Origen: planes/pendientes_e_incongruencias.md, P-04.
--
-- CAMBIO 1 (corrige el faltante de 62.426 filas): el JOIN con `course` ahora compara por ENTERO.
--   Antes:  course.numero_curso = CAST(shrtrce.shrtrce_crse_numb AS STRING)      -- '45' no calza con '045'/'0045'
--   Ahora:  TRY_CAST(course.numero_curso AS INT) = shrtrce.shrtrce_crse_numb
--   Prueba (solo lectura, 2026-11-11): este mismo SQL, ejecutado como SELECT de conteo, devuelve 255.253 filas
--   (255.109 claves distintas, 62.523 estudiantes), contra 193.613 hoy. Legado: dev 255.532; prod 256.033 (quedan ~780 de diferencia).
--   Efecto conocido: 180 combinaciones sigla+entero existen en `cursos` con y sin relleno, y generan dos filas con distinto
--   `id_curso`. El legado de prod ya las tenía (5.029 casos). Ver DECISIÓN ABIERTA al final.
--
-- CAMBIO 2 (opcional, va en otra tanda): renombres de RUT. Marcados con `-- [RUT]`. NO aplicar junto con el cambio 1:
--   primero el cambio 1 y su validación; el renombre después, siguiendo el orden de P-08.
-- =====================================================================================

WITH estudiantes_inscripcion AS (
    SELECT
        current_situation.rut,                       -- [RUT] -> current_situation.rut_estudiante
        current_situation.dv,                        -- [RUT] -> current_situation.dv_estudiante
        current_situation.pidm,
        current_situation.plan_estudio,
        current_situation.id_programa_academico,
        current_situation.periodo_admision,
        current_situation.id_tipo_admision,
        current_situation.id_major,
        current_situation.id_programa_antecede,
        current_situation.periodo_admision_programa_antecede,
        current_situation.creditos_requeridos,
        current_situation.periodo_catalogo_programa
    FROM (
        SELECT academic_situation.*
        FROM (
            SELECT academic_situation.pidm,
                   academic_situation.plan_estudio,
                   MAX(academic_situation.periodo_academico) AS periodo_academico
            FROM estados_academicos academic_situation
            GROUP BY academic_situation.pidm, academic_situation.plan_estudio
        ) study_plan_last_term
        JOIN estados_academicos academic_situation
          ON  study_plan_last_term.pidm = academic_situation.pidm
          AND study_plan_last_term.plan_estudio = academic_situation.plan_estudio
          AND study_plan_last_term.periodo_academico = academic_situation.periodo_academico
    ) current_situation
)
SELECT DISTINCT
    CONCAT(course.sigla_curso, course.numero_curso) AS id_curso,
    course.sigla_curso,
    course.numero_curso,
    enrollment.rut,                                  -- [RUT] -> enrollment.rut_estudiante AS rut_estudiante
    enrollment.dv,                                   -- [RUT] -> enrollment.dv_estudiante  AS dv_estudiante
    enrollment.pidm,
    enrollment.periodo_admision,
    enrollment.id_programa_academico,
    shrtrce.shrtrce_term_code_eff AS periodo_academico,
    transferred.plan_estudio,
    grade.grade_id AS id_calificacion,
    CASE WHEN shrtrce.shrtrce_gmod_code = 'C' THEN 0 ELSE 1 END AS cuenta_en_ppa,
    getdate() AS ultima_ejecucion
FROM (
    SELECT shrtrce_1.*
    FROM shrtrce shrtrce_1
    INNER JOIN (
        SELECT shrtrce_pidm, shrtrce_trit_seq_no, shrtrce_tram_seq_no, shrtrce_seq_no, shrtrce_trcr_seq_no,
               MAX(last_updated) AS last_updated
        FROM shrtrce
        GROUP BY shrtrce_pidm, shrtrce_trit_seq_no, shrtrce_tram_seq_no, shrtrce_seq_no, shrtrce_trcr_seq_no
    ) shrtrce_2
      ON  shrtrce_1.shrtrce_pidm = shrtrce_2.shrtrce_pidm
      AND shrtrce_1.shrtrce_trit_seq_no = shrtrce_2.shrtrce_trit_seq_no
      AND shrtrce_1.shrtrce_tram_seq_no = shrtrce_2.shrtrce_tram_seq_no
      AND shrtrce_1.shrtrce_seq_no = shrtrce_2.shrtrce_seq_no
      AND shrtrce_1.shrtrce_trcr_seq_no = shrtrce_2.shrtrce_trcr_seq_no
      AND shrtrce_1.last_updated = shrtrce_2.last_updated
) shrtrce
JOIN (
    SELECT
        shrtrcr.shrtrcr_pidm,
        shrtrcr.shrtrcr_seq_no,
        shrtrcr.shrtrcr_trit_seq_no,
        shrtrcr.shrtrcr_tram_seq_no,
        shrtrce.shrtrce_seq_no,
        EXPLODE(SPLIT(shrtrcr.shrtrcr_tcrse_title, ',')) AS plan_estudio,
        CASE WHEN shrtrce.shrtrce_grde_code = 'C' THEN 'C'
             ELSE REPLACE(shrtrce.shrtrce_grde_code, 'C', '') END AS grade
    FROM (
        SELECT shrtrcr_1.*
        FROM shrtrcr shrtrcr_1
        INNER JOIN (
            SELECT shrtrcr_pidm, shrtrcr_trit_seq_no, shrtrcr_tram_seq_no, shrtrcr_seq_no,
                   MAX(last_updated) AS last_updated
            FROM shrtrcr
            GROUP BY shrtrcr_pidm, shrtrcr_trit_seq_no, shrtrcr_tram_seq_no, shrtrcr_seq_no
        ) shrtrcr_2
          ON  shrtrcr_1.shrtrcr_pidm = shrtrcr_2.shrtrcr_pidm
          AND shrtrcr_1.shrtrcr_trit_seq_no = shrtrcr_2.shrtrcr_trit_seq_no
          AND shrtrcr_1.shrtrcr_tram_seq_no = shrtrcr_2.shrtrcr_tram_seq_no
          AND shrtrcr_1.shrtrcr_seq_no = shrtrcr_2.shrtrcr_seq_no
          AND shrtrcr_1.last_updated = shrtrcr_2.last_updated
    ) shrtrcr
    JOIN (
        SELECT shrtrce_1.*
        FROM shrtrce shrtrce_1
        INNER JOIN (
            SELECT shrtrce_pidm, shrtrce_trit_seq_no, shrtrce_tram_seq_no, shrtrce_seq_no, shrtrce_trcr_seq_no,
                   MAX(last_updated) AS last_updated
            FROM shrtrce
            GROUP BY shrtrce_pidm, shrtrce_trit_seq_no, shrtrce_tram_seq_no, shrtrce_seq_no, shrtrce_trcr_seq_no
        ) shrtrce_2
          ON  shrtrce_1.shrtrce_pidm = shrtrce_2.shrtrce_pidm
          AND shrtrce_1.shrtrce_trit_seq_no = shrtrce_2.shrtrce_trit_seq_no
          AND shrtrce_1.shrtrce_tram_seq_no = shrtrce_2.shrtrce_tram_seq_no
          AND shrtrce_1.shrtrce_seq_no = shrtrce_2.shrtrce_seq_no
          AND shrtrce_1.shrtrce_trcr_seq_no = shrtrce_2.shrtrce_trcr_seq_no
          AND shrtrce_1.last_updated = shrtrce_2.last_updated
    ) shrtrce
      ON  shrtrce.shrtrce_pidm = shrtrcr.shrtrcr_pidm
      AND shrtrce.shrtrce_trcr_seq_no = shrtrcr.shrtrcr_seq_no
      AND shrtrce.shrtrce_trit_seq_no = shrtrcr.shrtrcr_trit_seq_no
      AND shrtrce.shrtrce_tram_seq_no = shrtrcr.shrtrcr_tram_seq_no
) transferred
  ON  shrtrce.shrtrce_pidm = transferred.shrtrcr_pidm
  AND shrtrce.shrtrce_trcr_seq_no = transferred.shrtrcr_seq_no
  AND shrtrce.shrtrce_seq_no = transferred.shrtrce_seq_no
  AND shrtrce.shrtrce_trit_seq_no = transferred.shrtrcr_trit_seq_no
  AND shrtrce.shrtrce_tram_seq_no = transferred.shrtrcr_tram_seq_no
JOIN (
    SELECT shrtrit_1.*
    FROM shrtrit shrtrit_1
    INNER JOIN (
        SELECT shrtrit_pidm, shrtrit_seq_no, MAX(last_updated) AS last_updated
        FROM shrtrit
        GROUP BY shrtrit_pidm, shrtrit_seq_no
    ) shrtrit_2
      ON  shrtrit_1.shrtrit_pidm = shrtrit_2.shrtrit_pidm
      AND shrtrit_1.shrtrit_seq_no = shrtrit_2.shrtrit_seq_no
      AND shrtrit_1.last_updated = shrtrit_2.last_updated
) shrtrit
  ON  shrtrce.shrtrce_trit_seq_no = shrtrit.shrtrit_seq_no
  AND shrtrit.shrtrit_pidm = shrtrce.shrtrce_pidm
JOIN gold_dev.estudiante.personas person
  ON person.pidm = shrtrce.shrtrce_pidm
JOIN gold_dev.estudiante.cursos course
  ON  course.sigla_curso = shrtrce.shrtrce_subj_code
  -- CAMBIO 1: comparar por entero (antes: course.numero_curso = CAST(shrtrce.shrtrce_crse_numb AS STRING))
  AND TRY_CAST(course.numero_curso AS INT) = shrtrce.shrtrce_crse_numb
JOIN (
    SELECT *
    FROM (
        SELECT *
        FROM (
            SELECT v AS grade_id, v/10 AS value, FORMAT_NUMBER(v/10, 1) AS representation, 1 AS is_numeric
            FROM (SELECT EXPLODE(SPLIT(CONCAT_WS(',', TRANSFORM(SEQUENCE(10,70), x -> CAST(x AS STRING))), ',')) AS v) b
        ) c
        UNION
        SELECT *
        FROM (VALUES
            (105, 7.0,  'D', 0),
            (104, 5.0,  'A', 0),
            (103, 3.0,  'R', 0),
            (102, NULL, 'P', 0),
            (101, NULL, 'I', 0),
            (106, NULL, 'C', 0)
        ) A
    ) `all`
) grade
  ON transferred.grade = grade.representation
JOIN estudiantes_inscripcion enrollment
  ON  person.pidm = enrollment.pidm
  AND RIGHT(transferred.plan_estudio, LENGTH(transferred.plan_estudio) - CHARINDEX('-', transferred.plan_estudio)) = enrollment.plan_estudio;

-- =====================================================================================
-- DECISIÓN ABIERTA (verificar con el equipo): filas con dos `id_curso` para el mismo curso
--   Hay 180 (sigla, número entero) que existen en `cursos` con y sin relleno ('45' y '045'). Con el cruce por entero cada
--   transferencia de esos cursos sale dos veces con distinto `id_curso`. El legado de prod ya se comportaba así (5.029 casos).
--   Opciones: (a) dejarlo igual que el legado; (b) deduplicar quedándose con un `id_curso` (¿el más largo? ¿el que está en
--   `secciones`?); (c) corregir `cursos` para que no tenga el mismo curso con dos formatos. No se decide aquí.
--
-- VALIDACIÓN POSTERIOR (solo conteos): re-ejecutar el VDP y correr la skill `contraste-tablas` contra
--   gold_prod.estudiantes.transferencias_externas (clave: pidm + id_curso + periodo_academico + plan_estudio + id_calificacion).
--   Esperado: del orden de 255.000 filas y "solo en legado" cercano a 0. Antes: 62.426 solo en legado.
--
-- NOTA DE ESQUEMA: este cambio no altera columnas, así que el `overwrite` del nodo de salida no cambia de esquema.
-- =====================================================================================
