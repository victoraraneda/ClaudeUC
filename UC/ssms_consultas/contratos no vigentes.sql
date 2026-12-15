
WITH contratos_vigentes_sin_mod AS (

SELECT ft.rut, max(numero_modificacion) AS num_mod, max(ft.inicio_contrato) AS max_inicio
FROM dwi.ft_contrato_ano ft
WHERE vigencia = 1 
GROUP BY rut
)
, contratos_vigentes AS (
SELECT ft.*
FROM dwi.ft_contrato_ano ft
     INNER JOIN contratos_vigentes_sin_mod mo
	       ON   ft.rut = mo.rut
		   AND  ft.numero_modificacion = mo.num_mod
		   AND  ft.inicio_contrato = mo.max_inicio
WHERE vigencia = 1  )
, docentes_vigentes AS (
SELECT *
FROM contratos_vigentes
WHERE rut IN 
(SELECT DISTINCT rut--, periodo
 FROM dwi.ft_curso)
 )
 , ultimo_decreto AS (
SELECT rut, MAX(fecha_inicio) AS max_fecha_inicio
FROM dwi.ft_decreto
WHERE id_estado_solicitud_decreto = 4
GROUP BY rut
)
, info_decreto AS (
SELECT ft.*
FROM dwi.ft_decreto ft
     INNER JOIN ultimo_decreto u
	       ON   ft.rut = u.rut
		   AND  ft.fecha_inicio = u.max_fecha_inicio
WHERE ft.fecha_fin > Dateadd(yy,-4,Getdate())
)

SELECT DISTINCT d.rut, d.inicio_contrato, d.fin_contrato, d.termino_contrato,d.id_unidad_contractual, id.fecha_inicio, id.fecha_fin, id.id_unidad_academica, COALESCE(dua.descripcion_unidad, HU.name) unidad_academica_o_contractual
FROM docentes_vigentes d
     LEFT JOIN info_decreto id
	      ON   d.rut = id.rut
	 LEFT JOIN dwi.dim_unidad_academica dua
	      ON   id.id_unidad_academica = dua.id_unidad_academica
	 LEFT JOIN NORMALIZADO_PEOPLE_SOFT.HIRING_UNIT HU
	      ON   d.id_unidad_contractual = HU.hiring_unit_id



WITH contratos_vigentes_sin_mod AS (

SELECT ft.rut, max(numero_modificacion) AS num_mod, max(ft.inicio_contrato) AS max_inicio
FROM dwi.ft_contrato_ano ft
WHERE rut in (10366263,
12235232,
12486637,
14119787,
14131519,
15357654,
18168127,
18408184,
18464906,
19079439,
19540246,
19891244,
19959568,
25110407,
9908307,
9980861)
GROUP BY rut
)
SELECT DISTINCT ft.id_contrato, ft.numero_modificacion, ft.rut, ft.vigencia, inicio_contrato, fin_contrato, termino_contrato,
                tipo_contrato, id_nivel_educacional, id_posicion_trabajo, inicio_posicion_trabajo,
                grado_trabajado, inicio_grado_trabajador,id_centro_costo, inicio_centro_de_costos, id_campus, supervisor_rut, id_convenio_laboral,
				hora_de_trabajo, id_clase_trabajador, id_unidad_contractual, id_sindicato
FROM dwi.ft_contrato_ano ft
     INNER JOIN contratos_vigentes_sin_mod mo
	       ON   ft.rut = mo.rut
		   AND  ft.numero_modificacion = mo.num_mod
		   AND  ft.inicio_contrato = mo.max_inicio

	




SELECT
   c.course_id as course_id,
   c.*,
   program.SCRSYLO_LEARNING_OBJECTIVES as program
FROM
   [NORMALIZADO_BANNER].[COURSE] AS c
   LEFT OUTER JOIN [SATURN].[SCRSYLO] AS program ON (
       program.SCRSYLO_SUBJ_CODE = c.subject
       AND program.SCRSYLO_CRSE_NUMB = c.course_number
       and program.SCRSYLO_TERM_CODE_EFF = c.effective_since_term_id
   )
WHERE
   c.course_id in (
       SELECT
           course_id
       FROM
           [NORMALIZADO_BANNER].[SECTION] AS section
       where
           section.[term_id] >= 201520
       UNION
       SELECT
           s.course_id
       FROM
           NORMALIZADO_BANNER.COURSE s
       WHERE
           s.effective_since_term_id >= 201520
   )
ORDER BY
   effective_since_term_id DESC