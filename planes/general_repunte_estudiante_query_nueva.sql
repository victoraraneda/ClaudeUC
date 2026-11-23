WITH estudiantes_inscripcion AS (
SELECT
        current_situation.rut_estudiante AS rut,
        current_situation.dv_estudiante AS dv,
        current_situation.pidm,
        current_situation.plan_estudio,
        current_situation.id_programa_academico,
        current_situation.programa_academico,
        current_situation.periodo_admision,
        current_situation.id_tipo_admision,
        current_situation.tipo_admision,
        current_situation.plan_periodo,
        current_situation.fecha_cambio_situacion,
        current_situation.id_major,
        current_situation.major,
        current_situation.id_programa_antecede,
        current_situation.periodo_admision_programa_antecede,
        current_situation.creditos_requeridos,
        current_situation.periodo_catalogo_programa
FROM    (
        select
        academic_situation.*
        FROM    (
                SELECT
                    academic_situation.rut_estudiante,
                    academic_situation.plan_estudio,
                    MAX(academic_situation.periodo_academico) AS periodo_academico
                FROM estado_academico academic_situation
                GROUP BY academic_situation.rut_estudiante, academic_situation.plan_estudio
                ) study_plan_last_term
        JOIN estado_academico academic_situation
            ON study_plan_last_term.rut_estudiante = academic_situation.rut_estudiante
                AND study_plan_last_term.plan_estudio = academic_situation.plan_estudio
                AND study_plan_last_term.periodo_academico = academic_situation.periodo_academico
        ) current_situation
)
,
max_estado_academico AS (
SELECT *
FROM    (
                SELECT  *,
                        ROW_NUMBER() OVER (PARTITION BY pidm, periodo_admision, id_programa_academico ORDER BY periodo_academico DESC) AS rn
                FROM estado_academico
        )  
WHERE rn = 1
)
,
estudiante_general AS (
SELECT DISTINCT 
            
        COALESCE(per.rut_estudiante,cur.rut) AS rut,
        COALESCE(per.dv_estudiante,cur.dv) AS dv,
        COALESCE(per.pidm,cur.pidm) AS pidm,
        --cur.real_term_id AS periodo_academico_real,
        COALESCE(per.periodo_academico,cur.periodo_academico) AS periodo_academico,
        COALESCE(per.periodo_admision,cur.periodo_admision) AS periodo_admision,
        cur.id_tipo_admision,
        cur.tipo_admision,
        cur.id_major,
        cur.major,
        cur.id_curso,
        cur.creditos,
        cur.nrc,
        cur.numero_seccion,
        cur.id_tipo_registro_seccion,
        cur.tipo_registro_seccion,
        per.tot_credito_inscrip_periodo,
        per.tot_credito_aprobados,
        cur.representation AS calificacion_alfanumerica,
        cur.value AS calificacion,
        cur.cuenta_en_ppa,
        cur.creditos_transferidos,
        COALESCE(per.plan_estudio, cur.plan_estudio) AS plan_estudio,
        COALESCE(per.plan_periodo, cur.plan_periodo) AS plan_periodo,
        COALESCE(per.id_programa_academico,cur.id_programa_academico) AS id_programa_academico,
        COALESCE(per.id_estado_academico,mea.id_estado_academico) AS id_estado_academico,
        COALESCE(per.estado_academico,mea.estado_academico) AS estado_academico,
        per.fecha_cambio_situacion
FROM   estado_academico per
    FULL OUTER JOIN (SELECT DISTINCT 
                         est.rut,
                         est.dv,
                         est.pidm,
                         est.id_programa_academico,
                         est.periodo_admision,
                         est.id_tipo_admision,
                         est.tipo_admision,
                         est.id_major,
                         est.major,
                         est.plan_estudio,
                         est.plan_periodo,
                         est.periodo_academico,
                         est.id_curso,
                         est.creditos,
                         est.nrc,
                         est.nombre_curso,
                         est.numero_curso,
                         est.sigla_curso,
                         est.id_nivel_academico,
                         est.nivel_academico,
                         est.id_unidad_academica,
                         est.unidad_academica,
                         est.numero_seccion,
                         est.id_tipo_registro_seccion,
                         est.tipo_registro_seccion,
                         grad.representation,
                         grad.value,
                         est.cuenta_en_ppa,
                         est.creditos_transferidos
                     FROM  (
                            SELECT DISTINCT *
                            FROM (
                                    SELECT *
                                    FROM (
                                          SELECT 
                                                enr.rut
                                                , enr.dv
                                                , enr.pidm
                                                , enr.id_programa_academico
                                                , enr.periodo_admision
                                                , enr.id_tipo_admision
                                                , enr.tipo_admision
                                                , enr.id_major
                                                , enr.major
                                                , enr.plan_estudio
                                                , enr.plan_periodo
                                                , sec.periodo_academico
                                                , sec.id_curso
                                                , sec.numero_seccion
                                                , cou.creditos
                                                , reg.nrc
                                                , cou.nombre_curso
                                                , cou.numero_curso
                                                , cou.sigla_curso
                                                , cou.id_nivel_academico
                                                , cou.nivel_academico
                                                , cou.id_unidad_academica
                                                , cou.unidad_academica
                                                , reg.id_tipo_registro_seccion
                                                , reg.tipo_registro_seccion
                                                , reg.id_calificacion
                                                , 1 AS cuenta_en_ppa
                                                , 'sin creditos tranferidos' AS creditos_transferidos
                                          FROM  secciones_registradas reg
                                                INNER JOIN secciones sec
                                                ON  reg.id_curso = sec.id_curso
                                                AND reg.periodo_academico = sec.periodo_academico 
                                                AND reg.numero_seccion = sec.numero_seccion
                                                INNER JOIN cursos cou
                                                ON sec.id_curso = cou.id_curso
                                                INNER JOIN estudiantes_inscripcion enr
                                                ON reg.pidm = enr.pidm
                                                AND reg.periodo_admision = enr.periodo_admision
                                                AND reg.id_programa_academico = enr.id_programa_academico
                                         ) 
                                    UNION
                                    SELECT *
                                    FROM (
                                          SELECT
                                                enr.rut
                                                , enr.dv
                                                , enr.pidm
                                                , enr.id_programa_academico
                                                , enr.periodo_admision
                                                , enr.id_tipo_admision
                                                , enr.tipo_admision
                                                , enr.id_major
                                                , enr.major
                                                , enr.plan_estudio
                                                , enr.plan_periodo
                                                , cred.periodo_academico
                                                , sec.id_curso
                                                , sec.numero_seccion
                                                , cou.creditos
                                                , reg.nrc
                                                
                                                , cou.nombre_curso
                                                , cou.numero_curso
                                                , cou.sigla_curso
                                                , cou.id_nivel_academico
                                                , cou.nivel_academico
                                                , cou.id_unidad_academica
                                                , cou.unidad_academica
                                                , 'CI' as id_tipo_registro_seccion
                                                , 'Convalidación interna' as tipo_registro_seccion
                                                , reg.id_calificacion
                                                , cred.cuenta_en_ppa
                                                , 'creditos internos tranferidos' AS creditos_transferidos
                                          FROM  transferencias_internas cred
                                            INNER JOIN  secciones_registradas reg
                                                ON cred.rut_estudiante = reg.rut_estudiante
                                                AND cred.numero_seccion = reg.numero_seccion
                                                AND cred.nrc = reg.nrc
                                                AND cred.periodo_academico = reg.periodo_academico
                                            INNER JOIN secciones sec
                                                ON  reg.id_curso = sec.id_curso
                                                AND reg.periodo_academico = sec.periodo_academico 
                                                AND reg.numero_seccion = sec.numero_seccion
                                            INNER JOIN cursos cou
                                                ON sec.id_curso = cou.id_curso
                                            INNER JOIN estudiantes_inscripcion enr
                                                ON cred.pidm = enr.pidm
                                                AND cred.periodo_admision = enr.periodo_admision
                                                AND cred.id_programa_academico = enr.id_programa_academico
                                 )
                                    UNION
                                    SELECT *
                                    FROM (
                                            SELECT
                                                    enr.rut,
                                                    enr.dv,
                                                    enr.pidm,
                                                    enr.id_programa_academico,
                                                    enr.periodo_admision,
                                                    enr.id_tipo_admision,
                                                    enr.tipo_admision,
                                                    enr.id_major,
                                                    enr.major,
                                                    enr.plan_estudio,
                                                    enr.plan_periodo,
                                                    cre.periodo_academico,
                                                    cre.id_curso,
                                                    NULL as numero_seccion,
                                                    cou.creditos,
                                                    NULL AS nrc,
                                                    cou.nombre_curso,
                                                    cou.numero_curso,
                                                    cou.sigla_curso,
                                                    cou.id_nivel_academico,
                                                    cou.nivel_academico,
                                                    cou.id_unidad_academica,
                                                    cou.unidad_academica,
                                                    'CX' as id_tipo_registro_seccion,
                                                    'Convalidación externa' as tipo_registro_seccion,
                                                    cre.id_calificacion,
                                                    cre.cuenta_en_ppa,
                                                    'creditos externos tranferidos' as creditos_transferidos
                                            FROM transferencias_externas cre
                                                INNER JOIN cursos cou
                                                        ON   cre.id_curso = cou.id_curso
                                                INNER JOIN estudiantes_inscripcion enr
                                                        ON cre.pidm = enr.pidm
                                                        AND cre.periodo_admision = enr.periodo_admision
                                                        AND cre.id_programa_academico = enr.id_programa_academico
                                         )
                                 ) A
                            ) est
                         LEFT JOIN secciones sec
                               ON est.id_curso = sec.id_curso
                               AND est.periodo_academico = sec.periodo_academico 
                               AND est.numero_seccion = sec.numero_seccion
                         LEFT JOIN (
                                    SELECT *
                                    FROM (
                                          SELECT *
                                          FROM  (
                                                  SELECT
                                                  v AS grade_id,
                                                  v/10 AS value,
                                                  format_number(v/10, 1) as representation,
                                                  1 as is_numeric
                                                  FROM (
                                                        SELECT explode(split(concat_ws(',', transform(sequence(10,70), x -> cast(x as string))), ',')) AS v
                                                        ) b
                                                ) c
                                          UNION
                                          SELECT *
                                          from (
                                                values
                                                (105, 7.0,  'D', 0),
                                                (104, 5.0,  'A', 0),
                                                (103, 3.0,  'R', 0),
                                                (102, NULL, 'P', 0),
                                                (101, NULL, 'I', 0),
                                                (106, NULL, 'C', 0)
                                               )A
                                         ) all
                                    ) grad
                               ON   grad.grade_id = est.id_calificacion
                ) cur
        ON   cur.pidm = per.pidm
        AND  cur.id_programa_academico = per.id_programa_academico
        AND  cur.periodo_admision = per.periodo_admision
        AND  cur.periodo_academico  = per.periodo_academico
LEFT JOIN max_estado_academico mea
        ON cur.pidm = mea.pidm
        AND  cur.id_programa_academico = mea.id_programa_academico
        AND  cur.periodo_admision = mea.periodo_admision
)
SELECT DISTINCT
       gen.rut AS rut_estudiante,
       gen.dv AS dv_estudiante,
       gen.pidm,
       per.nombre_legal,
       per.nombres_estudiante AS nombres,
       per.primer_apellido,
       per.segundo_apellido,
       per.genero_estudiante AS sexo,
       substr(per.fecha_nacimiento_estudiante, 1, 19) AS fecha_nacimiento,
       per.id_estado_civil,
       per.estado_civil,
       per.email_uc,
       per.email_personal,
       per.fallecido,
       dir.calle_numerada,
       dir.numero,
       dir.departamento,
       dir.id_tipo_direccion,
       dir.codigo_postal,
       dir.id_comuna,
       dir.comuna,
       dir.ciudad,
       dir.id_region,
       dir.region,
       per.id_pais_origen,
       per.pais_origen,
       per.id_pais_direccion,
       per.pais_direccion,
       per.flg_fallecido,
       per.flg_estudiante,
       gen.id_programa_academico,
       pro.programa_academico,
       pro.id_nivel_academico as id_nivel_academico_programa,
       pro.nivel_academico as nivel_academico_programa,
       pro.id_unidad_academica as id_unidad_academica_programa,
       pro.unidad_academica as unidad_academica_programa,
       pro.id_grado_academico,
       pro.grado_academico,
       pro.id_carrera,
       pro.carrera,
       pro.cantidad_semestres,
       gen.plan_estudio,
       gen.plan_periodo,
       gen.periodo_admision,
       gen.id_tipo_admision,
       gen.tipo_admision,
       gen.id_major,
       gen.major,
       gen.periodo_academico,
       gen.id_curso AS sigla_curso,
       cur.nombre_curso,
       cur.numero_curso,
       cur.sigla_curso AS materia,
       cur.id_nivel_academico as id_nivel_academico_curso, 
       cur.nivel_academico as nivel_academico_curso,
       cur.id_unidad_academica as id_unidad_academica_curso,
       cur.unidad_academica as unidad_academica_curso,
       gen.creditos,
       gen.numero_seccion,
       gen.nrc,
       gen.id_tipo_registro_seccion,
       gen.tipo_registro_seccion,
       gen.tot_credito_inscrip_periodo,
       gen.tot_credito_aprobados,
       gen.calificacion_alfanumerica,
       gen.calificacion,
       gen.cuenta_en_ppa,
       gen.creditos_transferidos,
       gen.id_estado_academico,
       gen.estado_academico,
       COALESCE(md.flg_vigente,0) AS flg_vigente,
       gen.fecha_cambio_situacion,
       getdate() AS fecha_ultima_ejecucion
FROM estudiante_general gen
LEFT JOIN persona per
     ON   gen.rut = per.rut_estudiante
     AND  gen.dv = per.dv_estudiante
LEFT JOIN (
          SELECT *
          FROM persona
          ) dir
     ON   gen.rut = dir.rut_estudiante
     AND  gen.dv = dir.dv_estudiante
LEFT JOIN programas_academicos pro
     ON   gen.id_programa_academico = pro.id_programa_academico
LEFT JOIN estudiantes_en_intercambio inter
     ON   gen.pidm = inter.pidm
     AND  gen.periodo_academico = inter.periodo_academico
LEFT JOIN cursos cur
     ON   gen.id_curso = cur.id_curso
LEFT JOIN (
           SELECT DISTINCT a.*
                  FROM govsdav a
                        INNER JOIN (
                                    SELECT govsdav_pk_parenttab, MAX(last_updated) AS last_updated
                                    FROM govsdav
                                    WHERE GOVSDAV_TABLE_NAME = 'STVCSTS'
                                    AND GOVSDAV_ATTR_NAME = 'VIGENCIA'
                                    AND GOVSDAV_VALUE_AS_CHAR IN ('N','S')
                                    AND GOVSDAV_PK_PARENTTAB NOT IN ('CHANGED' ,'TERMPLANCOMUN')

                                    GROUP BY govsdav_pk_parenttab
                                    ) b
                              ON  a.govsdav_pk_parenttab = b.govsdav_pk_parenttab
                              AND a.last_updated = b.last_updated 
                WHERE   a.GOVSDAV_TABLE_NAME = 'STVCSTS'
                        AND a.GOVSDAV_ATTR_NAME = 'VIGENCIA'
                        AND a.GOVSDAV_VALUE_AS_CHAR IN ('N','S')
                        AND a.GOVSDAV_PK_PARENTTAB NOT IN ('CHANGED' ,'TERMPLANCOMUN')
          ) govsdav
    ON gen.id_estado_academico = govsdav.govsdav_pk_parenttab
LEFT JOIN master_data md
        ON      gen.rut = md.rut_estudiante 
        AND     gen.periodo_admision = md.periodo_admision
        AND     gen.id_programa_academico = md.id_programa