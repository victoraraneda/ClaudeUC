WITH  estudiantes_max AS (

SELECT DISTINCT rut, MAX(periodo_academico) AS max_periodo--, desc_programa_academico, id_estado_academico
FROM dwi.ft_curriculum_estudiante
GROUP BY rut
)

, estudiantes_fin AS (

SELECT est.rut, est.periodo_academico, id_programa_academico, desc_programa_academico, id_estado_academico
FROM dwi.ft_curriculum_estudiante est 
     inner JOIN estudiantes_max max
	      ON   est.rut = max.rut
		  AND  est.periodo_academico = max.max_periodo

)

, est_pa AS (

SELECT est.rut, LEFT(est.periodo_academico,4) AS ano, est.id_programa_academico, est.desc_programa_academico, est.id_estado_academico, dc.id_tipo_grado_academico
FROM estudiantes_fin est
     LEFT JOIN dwi.dim_programa_academico dc
	      ON   est.id_programa_academico = dc.id_programa_academico
WHERE id_estado_academico in (
'ANULESTUDIOS',
'AVG',
'AVG2',
'AVT',
'EGRESADO',
'INPROGRESS',
'SUSPDISCIPL',
'SUSPESTCOMPERMA',
'SUSPESTUDIOS',
'SUSPFUERZMAYOR',
'SUSPSALUD',
'SUSPSANCACADEM',
'VIGENTEGRESADO'
)
AND LEFT(periodo_academico,4)>=2021
)

SELECT est.rut,
       est.ano,
	   est.id_programa_academico,
	   est.desc_programa_academico,
	   est.id_tipo_grado_academico,
	   dt.tipo_grado_academico,
	   sex.sexo_descripcion AS sexo,
	   DATEDIFF(year,fp.fecha_nacimiento,GETDATE()) AS edad,
	   est.id_estado_academico
FROM est_pa est
     INNER JOIN dwi.ft_persona fp
	      ON   est.rut = fp.rut
	 LEFT JOIN dwi.dim_sexo sex
	      ON   fp.id_sexo = sex.id_sexo
	 LEFT JOIN dwi.dim_tipo_grado_academico dt
	      ON   est.id_tipo_grado_academico = dt.id_tipo_grado_academico
WHERE DATEDIFF(year,fp.fecha_nacimiento,GETDATE()) > 18

SELECT COUNT(rut) AS est_por_pa, desc_programa_academico
FROM est_pa
GROUP BY desc_programa_academico




