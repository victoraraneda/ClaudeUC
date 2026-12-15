--docente
with uwu as
(
select rut, MAX(inicio_contrato) as max, MAX(numero_modificacion) AS num_mod
from dwi.ft_contrato
group by rut
)
, contrato as (
SELECT con.*
FROM dwi.ft_contrato con
     inner join uwu u
	       on   con.rut = u.rut
where con.inicio_contrato = u.max
      AND con.numero_modificacion = u.num_mod
      AND con.termino_contrato IS NULL
	  AND con.fin_contrato >= GETDATE()
)

select distinct
       ddoc.rut, 
       fper.nombres, 
	   fper.apellido_paterno, 
	   fper.apellido_materno, 
	   duni.id_unidad_academica, 
	   duni.descripcion_unidad, 
	   duni.facultad,
	   fcon.tipo_contrato,
	   fcon.hora_de_trabajo,
	   --DATEDIFF(MONTH,fcon.inicio_contrato,GETDATE())/12 AS antiguedad, que estamos definiendo como antiguedad
	   dsex.sexo_descripcion AS sexo,
	   DATEDIFF(YEAR,fper.fecha_nacimiento,GETDATE()) AS edad,
	   --jornada de trabajo jce (jorn compl equivalente) n° hrs / 44 hrs
	   fper.email_uc
	  ---fcon.vigencia
from dwi.dim_docentes ddoc
     inner join dwi.ft_persona fper
	      on   ddoc.rut = fper.rut
	 left join dwi.dim_unidad_academica duni
	      on   ddoc.id_unidad_academica = duni.id_unidad_academica
	 inner join contrato fcon
	      on   ddoc.rut = fcon.rut
	 left join dwi.dim_sexo dsex
	      on   fper.id_sexo = dsex.id_sexo




-- alumnos por curso o por curso y seccion?? con que parametros? alumnos vigentes o regulares o todo tipo?? que es el modulo?, salas y nombres de carrera no gobernados aún


-- estudiantes //concepto de ayudantes no integrado aun

WITH  estudiantes_max AS (

SELECT DISTINCT rut, MAX(periodo_academico) AS max_periodo--, desc_programa_academico, id_estado_academico
FROM dwi.ft_curriculum_estudiante
GROUP BY rut
)


, est_vig AS (
SELECT est.*, dea.estado_academico
FROM dwi.ft_curriculum_estudiante est
     LEFT JOIN dwi.dim_estado_academico dea
	      ON   est.id_estado_academico = dea.id_estado_academico
WHERE dea.vigencia = 1

)
, estudiantes_fin AS (

SELECT est.rut, est.periodo_academico, est.id_programa_academico, est.desc_programa_academico, est.id_estado_academico, est.estado_academico, est.id_curso, est.creditos
FROM est_vig est 
     inner JOIN estudiantes_max max
	      ON   est.rut = max.rut
		  AND  est.periodo_academico = max.max_periodo
		  )

select est.rut, fper.nombres, fper.apellido_paterno, fper.apellido_materno ,duni.id_unidad_academica ,duni.descripcion_unidad, duni.facultad, est.desc_programa_academico --carrera
from estudiantes_fin est
     inner join dwi.ft_persona fper
	       on   est.rut = fper.rut
     left join dwi.dim_programa_academico dprog
	      on   est.id_programa_academico = dprog.id_programa_academico
	 left join dwi.dim_unidad_academica duni
	      on   dprog.id_unidad_academica = duni.id_unidad_academica




----------------------------------------------------------------------------
--CURSO


WITH  estudiantes_max AS (

SELECT DISTINCT rut, MAX(periodo_academico) AS max_periodo--, desc_programa_academico, id_estado_academico
FROM dwi.ft_curriculum_estudiante
GROUP BY rut
)

, est_vig AS (
SELECT est.*, dea.estado_academico
FROM dwi.ft_curriculum_estudiante est
     LEFT JOIN dwi.dim_estado_academico dea
	      ON   est.id_estado_academico = dea.id_estado_academico
WHERE dea.vigencia = 1

)
, estudiantes_fin AS (

SELECT est.rut, 
       LEFT(est.periodo_academico,4) AS ano, 
	   est.periodo_academico, 
	   est.id_programa_academico, 
	   est.desc_programa_academico, 
	   est.id_estado_academico, 
	   est.estado_academico, 
	   est.id_curso, 
	   est.creditos, 
	   est.id_seccion
FROM est_vig est 
     inner JOIN estudiantes_max max
	      ON   est.rut = max.rut
		  AND  est.periodo_academico = max.max_periodo
		  )
, ft_curso AS (
SELECT *
FROM dwi.ft_curso
WHERE rut <> 1
)
SELECT DISTINCT 
       est.rut,
       est.ano, 
       est.periodo_academico,
	   duni.id_unidad_academica,
	   duni.descripcion_unidad,
	   duni.facultad,
	   dcur.desc_curso,
	   dcur.sigla,
	   fcur.numero_seccion,
	   fcur.nrc,
	   est.creditos,
	   fcur.tipo_clase,
	   fcur.rut as rut_docente,
	   --modulo
	   fcur.id_sala,
	   fcur.id_campus
FROM estudiantes_fin est
     LEFT JOIN  ft_curso fcur
	      ON    est.id_seccion = fcur.id_seccion_banner
	 INNER JOIN  dwi.dim_curso dcur
	      ON    fcur.id_curso = dcur.id_curso
	 LEFT JOIN  dwi.dim_unidad_academica duni
	      ON    dcur.id_unidad_academica = duni.id_unidad_academica

