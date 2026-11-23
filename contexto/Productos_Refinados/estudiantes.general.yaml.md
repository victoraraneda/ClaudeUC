#  estudiantes.general  (Productos_Refinados)

id: source_1
template: source
templateVersion: 3.0.0
name: estado_academico
position:
  x: 806.5
  y: 525
description:
  text: Load data from the table gold_dev.estudiantes.estado_academico.
  hash: b29443ea
previewCodeHash: 45d366bf9d6460b5
codegenHash: d4320a4d29458ff7
updatedAt: 1793727804010
config:
  table_source:
    tableName: gold_dev.estudiantes.estado_academico
checkpoint:
  mode: auto
input: []

---
id: source_10
template: source
templateVersion: 3.0.0
name: govsdav
position:
  x: 806.5
  y: 1830
description:
  text: Read data from a specified table.
  hash: ca8bdd6e
previewCodeHash: 5e98b6ddee92ff92
codegenHash: d4320a4d29458ff7
updatedAt: 1793728744075
config:
  table_source:
    tableName: silver_dev.baninst1.govsdav
checkpoint:
  mode: auto
input: []

---
id: source_11
template: source
templateVersion: 3.0.0
name: master_data
position:
  x: 806.5
  y: 1975
description:
  text: Read data from a specified table.
  hash: 7d974e84
previewCodeHash: 02903301012497aa
codegenHash: d4320a4d29458ff7
updatedAt: 1793728805373
config:
  table_source:
    tableName: gold_dev.estudiantes.master_data
checkpoint:
  mode: auto
input: []

---
id: source_2
template: source
templateVersion: 3.0.0
name: secciones_registradas
position:
  x: 806.5
  y: 670
description:
  text: Load data from the table 'gold_dev.estudiantes.secciones_registradas'.
  hash: 47f40ee7
previewCodeHash: 33c12151c8c6cbe2
codegenHash: d4320a4d29458ff7
updatedAt: 1793727986175
config:
  table_source:
    tableName: gold_dev.estudiantes.secciones_registradas
checkpoint:
  mode: auto
input: []

---
id: source_3
template: source
templateVersion: 3.0.0
name: secciones
position:
  x: 806.5
  y: 815
description:
  text: Read data from a specified table.
  hash: 448d8c1f
previewCodeHash: 18a9fc0a61c15170
codegenHash: d4320a4d29458ff7
updatedAt: 1793728048003
config:
  table_source:
    tableName: gold_dev.estudiantes.secciones
checkpoint:
  mode: auto
input: []

---
id: source_4
template: source
templateVersion: 3.0.0
name: cursos
position:
  x: 806.5
  y: 960
description:
  text: Read data from a specified table.
  hash: a0c666a6
previewCodeHash: 744938245cd94667
codegenHash: d4320a4d29458ff7
updatedAt: 1793728114436
config:
  table_source:
    tableName: gold_dev.estudiantes.cursos
checkpoint:
  mode: auto
input: []

---
id: source_5
template: source
templateVersion: 3.0.0
name: transferencias_internas
position:
  x: 806.5
  y: 1105
description:
  text: Read data from the specified table.
  hash: 38a8de50
previewCodeHash: 209337f58aa5673e
codegenHash: d4320a4d29458ff7
updatedAt: 1793728269484
config:
  table_source:
    tableName: gold_dev.estudiantes.transferencias_internas
checkpoint:
  mode: auto
input: []

---
id: source_6
template: source
templateVersion: 3.0.0
name: transferencias_externas
position:
  x: 806.5
  y: 1250
previewCodeHash: 8a178bbc2aa3bed0
codegenHash: d4320a4d29458ff7
updatedAt: 1793728456255
config:
  table_source:
    tableName: gold_dev.estudiantes.transferencias_externas
checkpoint:
  mode: auto
input: []

---
id: source_7
template: source
templateVersion: 3.0.0
name: persona
position:
  x: 806.5
  y: 1395
description:
  text: Read data from a specified table.
  hash: 47524a5a
previewCodeHash: caa5dbc5dcca8ece
codegenHash: d4320a4d29458ff7
updatedAt: 1793728538280
config:
  table_source:
    tableName: gold_dev.estudiantes.persona
checkpoint:
  mode: auto
input: []

---
id: source_8
template: source
templateVersion: 3.0.0
name: programas_academicos
position:
  x: 806.5
  y: 1540
description:
  text: Read data from the table 'gold_dev.estudiantes.programas_academicos'.
  hash: bc89ddb4
previewCodeHash: d6a7f2fd7716c15a
codegenHash: d4320a4d29458ff7
updatedAt: 1793728607572
config:
  table_source:
    tableName: gold_dev.estudiantes.programas_academicos
checkpoint:
  mode: auto
input: []

---
id: source_9
template: source
templateVersion: 3.0.0
name: estudiantes_en_intercambio
position:
  x: 806.5
  y: 1685
description:
  text: Read data from the specified table.
  hash: 8a467cfe
previewCodeHash: b302c3d132c1ae1c
codegenHash: d4320a4d29458ff7
updatedAt: 1793728663556
config:
  table_source:
    tableName: gold_dev.estudiantes.estudiantes_en_intercambio
checkpoint:
  mode: auto
input: []

---
id: sql_0
template: sql
templateVersion: 1.0.0
name: "Gold: estudiantes_general"
position:
  x: 1601.5
  y: 1130
description:
  text: Combine academic, enrollment, course, and personal data to create a detailed student profile with current status, course info, grades, and program details.
  hash: 36deed23
previewCodeHash: 31bd230a1d272d68
codegenHash: 93d0fe419523af76
updatedAt: 1794337044274
config:
  query: "WITH estudiantes_inscripcion AS (\r

    SELECT\r

    \        current_situation.rut,\r

    \        current_situation.dv,\r

    \        current_situation.pidm,\r

    \        current_situation.plan_estudio,\r

    \        current_situation.id_programa_academico,\r

    \        current_situation.programa_academico,\r

    \        current_situation.periodo_admision,\r

    \        current_situation.id_tipo_admision,\r

    \        current_situation.tipo_admision,\r

    \        current_situation.plan_periodo,\r

    \        current_situation.fecha_cambio_situacion,\r

    \        current_situation.id_major,\r

    \        current_situation.major,\r

    \        current_situation.id_programa_antecede,\r

    \        current_situation.periodo_admision_programa_antecede,\r

    \        current_situation.creditos_requeridos,\r

    \        current_situation.periodo_catalogo_programa\r

    FROM    (\r

    \        select\r

    \        academic_situation.*\r

    \        FROM    (\r

    \                SELECT\r

    \                    academic_situation.rut,\r

    \                    academic_situation.plan_estudio,\r

    \                    MAX(academic_situation.periodo_academico) AS periodo_academico\r

    \                FROM estado_academico academic_situation\r

    \                GROUP BY academic_situation.rut, academic_situation.plan_estudio\r

    \                ) study_plan_last_term\r

    \        JOIN estado_academico academic_situation\r

    \            ON study_plan_last_term.rut = academic_situation.rut\r

    \                AND study_plan_last_term.plan_estudio = academic_situation.plan_estudio\r

    \                AND study_plan_last_term.periodo_academico = academic_situation.periodo_academico\r

    \        ) current_situation\r

    )\r

    ,\r

    max_estado_academico AS (\r

    SELECT *\r

    FROM    (\r

    \                SELECT  *,\r

    \                        ROW_NUMBER() OVER (PARTITION BY pidm, periodo_admision, id_programa_academico ORDER BY periodo_academico DESC) AS rn\r

    \                FROM estado_academico\r

    \        )  \r

    WHERE rn = 1\r

    )\r

    ,\r

    estudiante_general AS (\r

    SELECT DISTINCT \r

    \            \r

    \        COALESCE(per.rut,cur.rut) AS rut,\r

    \        COALESCE(per.dv,cur.dv) AS dv,\r

    \        COALESCE(per.pidm,cur.pidm) AS pidm,\r

    \        --cur.real_term_id AS periodo_academico_real,\r

    \        COALESCE(per.periodo_academico,cur.periodo_academico) AS periodo_academico,\r

    \        COALESCE(per.periodo_admision,cur.periodo_admision) AS periodo_admision,\r

    \        cur.id_tipo_admision,\r

    \        cur.tipo_admision,\r

    \        cur.id_major,\r

    \        cur.major,\r

    \        cur.id_curso,\r

    \        cur.creditos,\r

    \        cur.nrc,\r

    \        cur.numero_seccion,\r

    \        cur.id_tipo_registro_seccion,\r

    \        cur.tipo_registro_seccion,\r

    \        per.tot_credito_inscrip_periodo,\r

    \        per.tot_credito_aprobados,\r

    \        cur.representation AS calificacion_alfanumerica,\r

    \        cur.value AS calificacion,\r

    \        cur.cuenta_en_ppa,\r

    \        cur.creditos_transferidos,\r

    \        COALESCE(per.plan_estudio, cur.plan_estudio) AS plan_estudio,\r

    \        COALESCE(per.plan_periodo, cur.plan_periodo) AS plan_periodo,\r

    \        COALESCE(per.id_programa_academico,cur.id_programa_academico) AS id_programa_academico,\r

    \        COALESCE(per.id_estado_academico,mea.id_estado_academico) AS id_estado_academico,\r

    \        COALESCE(per.estado_academico,mea.estado_academico) AS estado_academico,\r

    \        per.fecha_cambio_situacion\r

    FROM   estado_academico per\r

    \    FULL OUTER JOIN (SELECT DISTINCT \r

    \                         est.rut,\r

    \                         est.dv,\r

    \                         est.pidm,\r

    \                         est.id_programa_academico,\r

    \                         est.periodo_admision,\r

    \                         est.id_tipo_admision,\r

    \                         est.tipo_admision,\r

    \                         est.id_major,\r

    \                         est.major,\r

    \                         est.plan_estudio,\r

    \                         est.plan_periodo,\r

    \                         est.periodo_academico,\r

    \                         est.id_curso,\r

    \                         est.creditos,\r

    \                         est.nrc,\r

    \                         est.nombre_curso,\r

    \                         est.numero_curso,\r

    \                         est.sigla_curso,\r

    \                         est.id_nivel_academico,\r

    \                         est.nivel_academico,\r

    \                         est.id_unidad_academica,\r

    \                         est.unidad_academica,\r

    \                         est.numero_seccion,\r

    \                         est.id_tipo_registro_seccion,\r

    \                         est.tipo_registro_seccion,\r

    \                         grad.representation,\r

    \                         grad.value,\r

    \                         est.cuenta_en_ppa,\r

    \                         est.creditos_transferidos\r

    \                     FROM  (\r

    \                            SELECT DISTINCT *\r

    \                            FROM (\r

    \                                    SELECT *\r

    \                                    FROM (\r

    \                                          SELECT \r

    \                                                enr.rut\r

    \                                                , enr.dv\r

    \                                                , enr.pidm\r

    \                                                , enr.id_programa_academico\r

    \                                                , enr.periodo_admision\r

    \                                                , enr.id_tipo_admision\r

    \                                                , enr.tipo_admision\r

    \                                                , enr.id_major\r

    \                                                , enr.major\r

    \                                                , enr.plan_estudio\r

    \                                                , enr.plan_periodo\r

    \                                                , sec.periodo_academico\r

    \                                                , sec.id_curso\r

    \                                                , sec.numero_seccion\r

    \                                                , cou.creditos\r

    \                                                , reg.nrc\r

    \                                                , cou.nombre_curso\r

    \                                                , cou.numero_curso\r

    \                                                , cou.sigla_curso\r

    \                                                , cou.id_nivel_academico\r

    \                                                , cou.nivel_academico\r

    \                                                , cou.id_unidad_academica\r

    \                                                , cou.unidad_academica\r

    \                                                , reg.id_tipo_registro_seccion\r

    \                                                , reg.tipo_registro_seccion\r

    \                                                , reg.id_calificacion\r

    \                                                , 1 AS cuenta_en_ppa\r

    \                                                , 'sin creditos tranferidos' AS creditos_transferidos\r

    \                                          FROM  secciones_registradas reg\r

    \                                                INNER JOIN secciones sec\r

    \                                                ON  reg.id_curso = sec.id_curso\r

    \                                                AND reg.periodo_academico = sec.periodo_academico \r

    \                                                AND reg.numero_seccion = sec.numero_seccion\r

    \                                                INNER JOIN cursos cou\r

    \                                                ON sec.id_curso = cou.id_curso\r

    \                                                INNER JOIN estudiantes_inscripcion enr\r

    \                                                ON reg.pidm = enr.pidm\r

    \                                                AND reg.periodo_admision = enr.periodo_admision\r

    \                                                AND reg.id_programa_academico = enr.id_programa_academico\r

    \                                         ) \r

    \                                    UNION\r

    \                                    SELECT *\r

    \                                    FROM (\r

    \                                          SELECT\r

    \                                                enr.rut\r

    \                                                , enr.dv\r

    \                                                , enr.pidm\r

    \                                                , enr.id_programa_academico\r

    \                                                , enr.periodo_admision\r

    \                                                , enr.id_tipo_admision\r

    \                                                , enr.tipo_admision\r

    \                                                , enr.id_major\r

    \                                                , enr.major\r

    \                                                , enr.plan_estudio\r

    \                                                , enr.plan_periodo\r

    \                                                , cred.periodo_academico\r

    \                                                , sec.id_curso\r

    \                                                , sec.numero_seccion\r

    \                                                , cou.creditos\r

    \                                                , reg.nrc\r

    \                                                \r

    \                                                , cou.nombre_curso\r

    \                                                , cou.numero_curso\r

    \                                                , cou.sigla_curso\r

    \                                                , cou.id_nivel_academico\r

    \                                                , cou.nivel_academico\r

    \                                                , cou.id_unidad_academica\r

    \                                                , cou.unidad_academica\r

    \                                                , 'CI' as id_tipo_registro_seccion\r

    \                                                , 'Convalidación interna' as tipo_registro_seccion\r

    \                                                , reg.id_calificacion\r

    \                                                , cred.cuenta_en_ppa\r

    \                                                , 'creditos internos tranferidos' AS creditos_transferidos\r

    \                                          FROM  transferencias_internas cred\r

    \                                            INNER JOIN  secciones_registradas reg\r

    \                                                ON cred.rut = reg.rut\r

    \                                                AND cred.numero_seccion = reg.numero_seccion\r

    \                                                AND cred.nrc = reg.nrc\r

    \                                                AND cred.periodo_academico = reg.periodo_academico\r

    \                                            INNER JOIN secciones sec\r

    \                                                ON  reg.id_curso = sec.id_curso\r

    \                                                AND reg.periodo_academico = sec.periodo_academico \r

    \                                                AND reg.numero_seccion = sec.numero_seccion\r

    \                                            INNER JOIN cursos cou\r

    \                                                ON sec.id_curso = cou.id_curso\r

    \                                            INNER JOIN estudiantes_inscripcion enr\r

    \                                                ON cred.pidm = enr.pidm\r

    \                                                AND cred.periodo_admision = enr.periodo_admision\r

    \                                                AND cred.id_programa_academico = enr.id_programa_academico\r

    \                                 )\r

    \                                    UNION\r

    \                                    SELECT *\r

    \                                    FROM (\r

    \                                            SELECT\r

    \                                                    enr.rut,\r

    \                                                    enr.dv,\r

    \                                                    enr.pidm,\r

    \                                                    enr.id_programa_academico,\r

    \                                                    enr.periodo_admision,\r

    \                                                    enr.id_tipo_admision,\r

    \                                                    enr.tipo_admision,\r

    \                                                    enr.id_major,\r

    \                                                    enr.major,\r

    \                                                    enr.plan_estudio,\r

    \                                                    enr.plan_periodo,\r

    \                                                    cre.periodo_academico,\r

    \                                                    cre.id_curso,\r

    \                                                    NULL as numero_seccion,\r

    \                                                    cou.creditos,\r

    \                                                    NULL AS nrc,\r

    \                                                    cou.nombre_curso,\r

    \                                                    cou.numero_curso,\r

    \                                                    cou.sigla_curso,\r

    \                                                    cou.id_nivel_academico,\r

    \                                                    cou.nivel_academico,\r

    \                                                    cou.id_unidad_academica,\r

    \                                                    cou.unidad_academica,\r

    \                                                    'CX' as id_tipo_registro_seccion,\r

    \                                                    'Convalidación externa' as tipo_registro_seccion,\r

    \                                                    cre.id_calificacion,\r

    \                                                    cre.cuenta_en_ppa,\r

    \                                                    'creditos externos tranferidos' as creditos_transferidos\r

    \                                            FROM transferencias_externas cre\r

    \                                                INNER JOIN cursos cou\r

    \                                                        ON   cre.id_curso = cou.id_curso\r

    \                                                INNER JOIN estudiantes_inscripcion enr\r

    \                                                        ON cre.pidm = enr.pidm\r

    \                                                        AND cre.periodo_admision = enr.periodo_admision\r

    \                                                        AND cre.id_programa_academico = enr.id_programa_academico\r

    \                                         )\r

    \                                 ) A\r

    \                            ) est\r

    \                         LEFT JOIN secciones sec\r

    \                               ON est.id_curso = sec.id_curso\r

    \                               AND est.periodo_academico = sec.periodo_academico \r

    \                               AND est.numero_seccion = sec.numero_seccion\r

    \                         LEFT JOIN (\r

    \                                    SELECT *\r

    \                                    FROM (\r

    \                                          SELECT *\r

    \                                          FROM  (\r

    \                                                  SELECT\r

    \                                                  v AS grade_id,\r

    \                                                  v/10 AS value,\r

    \                                                  format_number(v/10, 1) as representation,\r

    \                                                  1 as is_numeric\r

    \                                                  FROM (\r

    \                                                        SELECT explode(split(concat_ws(',', transform(sequence(10,70), x -> cast(x as string))), ',')) AS v\r

    \                                                        ) b\r

    \                                                ) c\r

    \                                          UNION\r

    \                                          SELECT *\r

    \                                          from (\r

    \                                                values\r

    \                                                (105, 7.0,  'D', 0),\r

    \                                                (104, 5.0,  'A', 0),\r

    \                                                (103, 3.0,  'R', 0),\r

    \                                                (102, NULL, 'P', 0),\r

    \                                                (101, NULL, 'I', 0),\r

    \                                                (106, NULL, 'C', 0)\r

    \                                               )A\r

    \                                         ) all\r

    \                                    ) grad\r

    \                               ON   grad.grade_id = est.id_calificacion\r

    \                ) cur\r

    \        ON   cur.pidm = per.pidm\r

    \        AND  cur.id_programa_academico = per.id_programa_academico\r

    \        AND  cur.periodo_admision = per.periodo_admision\r

    \        AND  cur.periodo_academico  = per.periodo_academico\r

    LEFT JOIN max_estado_academico mea\r

    \        ON cur.pidm = mea.pidm\r

    \        AND  cur.id_programa_academico = mea.id_programa_academico\r

    \        AND  cur.periodo_admision = mea.periodo_admision\r

    )\r

    SELECT DISTINCT\r

    \       gen.rut,\r

    \       gen.dv,\r

    \       gen.pidm,\r

    \       per.nombre_legal,\r

    \       per.nombres,\r

    \       per.primer_apellido,\r

    \       per.segundo_apellido,\r

    \       per.sexo,\r

    \       per.fecha_nacimiento,\r

    \       per.id_estado_civil,\r

    \       per.estado_civil,\r

    \       per.email_uc,\r

    \       per.email_personal,\r

    \       per.fallecido,\r

    \       dir.calle_numerada,\r

    \       dir.numero,\r

    \       dir.departamento,\r

    \       dir.id_tipo_direccion,\r

    \       dir.codigo_postal,\r

    \       dir.id_comuna,\r

    \       dir.comuna,\r

    \       dir.ciudad,\r

    \       dir.id_region,\r

    \       dir.region,\r

    \       per.id_pais_origen,\r

    \       per.pais_origen,\r

    \       per.id_pais_direccion,\r

    \       per.pais_direccion,\r

    \       per.flg_fallecido,\r

    \       per.flg_estudiante,\r

    \       gen.id_programa_academico,\r

    \       pro.programa_academico,\r

    \       pro.id_nivel_academico as id_nivel_academico_programa,\r

    \       pro.nivel_academico as nivel_academico_programa,\r

    \       pro.id_unidad_academica as id_unidad_academica_programa,\r

    \       pro.unidad_academica as unidad_academica_programa,\r

    \       pro.id_grado_academico,\r

    \       pro.grado_academico,\r

    \       pro.id_carrera,\r

    \       pro.carrera,\r

    \       pro.cantidad_semestres,\r

    \       gen.plan_estudio,\r

    \       gen.plan_periodo,\r

    \       gen.periodo_admision,\r

    \       gen.id_tipo_admision,\r

    \       gen.tipo_admision,\r

    \       gen.id_major,\r

    \       gen.major,\r

    \       gen.periodo_academico,\r

    \       gen.id_curso AS sigla_curso,\r

    \       cur.nombre_curso,\r

    \       cur.numero_curso,\r

    \       cur.sigla_curso AS materia,\r

    \       cur.id_nivel_academico as id_nivel_academico_curso, \r

    \       cur.nivel_academico as nivel_academico_curso,\r

    \       cur.id_unidad_academica as id_unidad_academica_curso,\r

    \       cur.unidad_academica as unidad_academica_curso,\r

    \       gen.creditos,\r

    \       gen.numero_seccion,\r

    \       gen.nrc,\r

    \       gen.id_tipo_registro_seccion,\r

    \       gen.tipo_registro_seccion,\r

    \       gen.tot_credito_inscrip_periodo,\r

    \       gen.tot_credito_aprobados,\r

    \       gen.calificacion_alfanumerica,\r

    \       gen.calificacion,\r

    \       gen.cuenta_en_ppa,\r

    \       gen.creditos_transferidos,\r

    \       gen.id_estado_academico,\r

    \       gen.estado_academico,\r

    \       COALESCE(md.flg_vigente,0) AS flg_vigente,\r

    \       gen.fecha_cambio_situacion,\r

    \       getdate() AS fecha_ultima_ejecucion\r

    FROM estudiante_general gen\r

    LEFT JOIN persona per\r

    \     ON   gen.rut = per.rut\r

    \     AND  gen.dv = per.dv\r

    LEFT JOIN (\r

    \          SELECT *\r

    \          FROM persona\r

    \          ) dir\r

    \     ON   gen.rut = dir.rut\r

    \     AND  gen.dv = dir.dv\r

    LEFT JOIN programas_academicos pro\r

    \     ON   gen.id_programa_academico = pro.id_programa_academico\r

    LEFT JOIN estudiantes_en_intercambio inter\r

    \     ON   gen.pidm = inter.pidm\r

    \     AND  gen.periodo_academico = inter.periodo_academico\r

    LEFT JOIN cursos cur\r

    \     ON   gen.id_curso = cur.id_curso\r

    LEFT JOIN (\r

    \           SELECT DISTINCT a.*\r

    \                  FROM govsdav a\r

    \                        INNER JOIN (\r

    \                                    SELECT govsdav_pk_parenttab, MAX(last_updated) AS last_updated\r

    \                                    FROM govsdav\r

    \                                    WHERE GOVSDAV_TABLE_NAME = 'STVCSTS'\r

    \                                    AND GOVSDAV_ATTR_NAME = 'VIGENCIA'\r

    \                                    AND GOVSDAV_VALUE_AS_CHAR IN ('N','S')\r

    \                                    AND GOVSDAV_PK_PARENTTAB NOT IN ('CHANGED' ,'TERMPLANCOMUN')\r

    \r

    \                                    GROUP BY govsdav_pk_parenttab\r

    \                                    ) b\r

    \                              ON  a.govsdav_pk_parenttab = b.govsdav_pk_parenttab\r

    \                              AND a.last_updated = b.last_updated \r

    \                WHERE   a.GOVSDAV_TABLE_NAME = 'STVCSTS'\r

    \                        AND a.GOVSDAV_ATTR_NAME = 'VIGENCIA'\r

    \                        AND a.GOVSDAV_VALUE_AS_CHAR IN ('N','S')\r

    \                        AND a.GOVSDAV_PK_PARENTTAB NOT IN ('CHANGED' ,'TERMPLANCOMUN')\r

    \          ) govsdav\r

    \    ON gen.id_estado_academico = govsdav.govsdav_pk_parenttab\r

    LEFT JOIN master_data md\r

    \        ON      gen.rut = md.rut \r

    \        AND     gen.periodo_admision = md.periodo_admision\r

    \        AND     gen.id_programa_academico = md.id_programa"
checkpoint:
  mode: auto
input:
  - node: source_1
    input_port: data
    output_port: data
  - node: source_2
    input_port: data
    output_port: data
  - node: source_3
    input_port: data
    output_port: data
  - node: source_4
    input_port: data
    output_port: data
  - node: source_5
    input_port: data
    output_port: data
  - node: source_6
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

---
id: output_12
template: output
templateVersion: 4.0.0
name: gold_dev.estudiante.general
position:
  x: 1861.5
  y: 1130
description:
  text: Save or update data in a table with options for file or view outputs.
  hash: 95647c95
previewCodeHash: b77f60c311ddee5f
codegenHash: f501021499cad43f
updatedAt: 1794337981556
config:
  output_type: table
  catalog: gold_dev
  schema: estudiante
  table_name: general
  write_mode: overwrite
checkpoint:
  mode: auto
input:
  - node: sql_0
    input_port: data
    output_port: result
