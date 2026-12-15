/****** Object:  View [dwi].[cubo_academico_saga]    Script Date: 11-11-2025 16:44:01 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO


CREATE VIEW [dwi].[cubo_academico_saga] AS

WITH persona AS (
SELECT fp.rut, 
       dp.dv,
       fp.nombres, 
	   fp.apellido_paterno,
	   fp.apellido_materno,
	   fp.email_uc,
	   fp.telefono,
	   fp.fecha_nacimiento,
	   ds.sexo_descripcion,
	   dn.nacionalidad
FROM dwi.ft_persona fp
     LEFT JOIN  dwi.mdiuc_persona dp
	      ON    fp.rut = dp.rut
     LEFT JOIN  dwi.dim_sexo ds
	      ON    fp.id_sexo = ds.id_sexo
	 LEFT JOIN  dwi.dim_nacionalidad dn
	      ON    fp.id_nacionalidad = dn.id_nacionalidad
WHERE fp.id_vigencia = 1
)

, contrato AS
(
SELECT DISTINCT rut, max(inicio_contrato) max_cont
FROM dwi.ft_contrato_ano
GROUP BY rut
)
, max_contrato AS(
SELECT DISTINCT con.rut, con.hora_de_trabajo, con.vigencia, con.inicio_contrato, con.fin_contrato, dce.estamento, con.termino_contrato, con.tipo_contrato
FROM contrato trat
     INNER JOIN dwi.ft_contrato_ano con
	       ON   trat.rut = con.rut
		   AND  trat.max_cont = con.inicio_contrato
	 LEFT JOIN dwi.dim_categoria_empleado dce
		     ON   con.id_clase_trabajador = dce.id_categoria_empleado
WHERE dce.id_categoria_empleado = 'ACA'
)     
, decreto AS (
SELECT *
FROM dwi.ft_decreto
WHERE id_estado_solicitud_decreto = 4

)
,categ_academica AS(
SELECT DISTINCT rut, MAX(fecha_inicio) AS max_fecha_decreto
FROM decreto
GROUP BY rut
)
, max_categ_academica AS(
SELECT DISTINCT decr.rut, 
                cat1.desc_categoria_academica AS categoria_academica, 
				cat2.desc_planta_academica AS planta_academica, 
				dua.id_unidad_academica,
				dua.descripcion_unidad AS unidad_academica, 
				dua.id_facultad,
				dua.facultad,
				decr.fecha_inicio,
				decr.fecha_fin,
				decr.numero_decreto
FROM categ_academica cat
     INNER JOIN decreto decr
	       ON   cat.rut = decr.rut
		   AND  cat.max_fecha_decreto = decr.fecha_inicio
	 LEFT JOIN  dwi.dim_categoria_planta_academica cat1
	      ON    decr.id_categoria_academica_decreto = cat1.id_categoria_academica
	 LEFT JOIN  dwi.dim_categoria_planta_academica cat2
	      ON    decr.id_planta_academica = cat2.id_planta_academica
	 LEFT JOIN  dwi.dim_unidad_academica dua
	      ON    decr.id_unidad_academica = dua.id_unidad_academica
)
, grado as (
select rut, CASE
                WHEN id_tipo_grado_academico = -1 THEN NULL
				ELSE id_tipo_grado_academico
			END AS id_form,
			ano_obtencion
from dwi.ft_grado_academico
)
, grado_aca_min as (
select rut, min(id_form) as min_id--, MAX(ano_obtencion) as max_ano
FROM grado
GROUP BY rut
)

, grado_aca_ano as (
select ga.rut, min_id, ft.ano_obtencion--, MAX(ano_obtencion) as max_ano
FROM grado_aca_min ga
     INNER JOIN dwi.ft_grado_academico ft
	       ON   ga.rut = ft.rut
		   AND  ga.min_id = ft.id_tipo_grado_academico
)
, grado_aca AS (
select rut, min_id, MAX(ano_obtencion) as max_ano
FROM grado_aca_ano
GROUP BY rut, min_id
)
, grado_academico_max as (
SELECT fga.*
from grado_aca u
     inner join dwi.ft_grado_academico fga
	       on   u.rut = fga.rut
           and  u.min_id = fga.id_tipo_grado_academico
		   and  u.max_ano = fga.ano_obtencion
)

, grado_rep as (
SELECT *, ROW_NUMBER() OVER (partition by rut ORDER BY rut) AS orden
from grado_academico_max
)
, grado_aca_max AS (
select rut, max(orden) as ord
FROM grado_rep
group by rut
)
,grado_academico AS (
select rep.*
from grado_aca_max maxi
     INNER JOIN grado_rep rep
	       ON   maxi.rut = rep.rut
		   AND  maxi.ord = rep.orden
)
, max_curso AS (
SELECT rut, max(periodo) AS max_periodo
FROM dwi.ft_curso
GROUP BY rut
)
, ft_curso AS (
SELECT cur.*
FROM dwi.ft_curso cur
     INNER JOIN max_curso mc
	       ON   cur.rut = mc.rut
		   AND  cur.periodo = mc.max_periodo
)
, cursos_prg AS (
SELECT DISTINCT dc.id_curso, periodo_academico, fce.id_programa_academico
FROM dwi.ft_curriculum_estudiante fce
     LEFT JOIN dwi.dim_curso dc
	       ON  fce.id_curso = dc.id_normalizado_banner
)
, tete AS (
SELECT  
       per.rut,
	   per.dv,
       per.nombres,
	   per.apellido_paterno,
	   per.apellido_materno,
	   per.fecha_nacimiento,
	   per.email_uc,
	   per.telefono,
	   per.sexo_descripcion AS sexo,
	   per.nacionalidad,
	   con.estamento,
	   con.tipo_contrato,
	   con.hora_de_trabajo,
	   con.inicio_contrato,
	   con.termino_contrato,
	   con.fin_contrato,
	   categ.id_unidad_academica,
	   categ.unidad_academica,
	   categ.facultad,
	   categ.id_facultad,
	   categ.fecha_inicio AS fecha_inicio_decreto,
	   categ.fecha_fin AS fecha_fin_decreto,
	   categ.numero_decreto,
	   categ.categoria_academica,
	   categ.planta_academica,
	   gaca.tipo_grado_academico,
	   gaca.nombre_grado_academico,
	   gaca.institucion_grado,
	   gaca.ano_obtencion,
	   dpa.id_programa_academico,
	   dpa.desc_programa_academico AS programa_academico
FROM persona per
     INNER JOIN max_contrato con
	       ON   per.rut = con.rut
	 INNER JOIN max_categ_academica categ
	       ON   per.rut = categ.rut
	 INNER JOIN grado_academico gaca
	       ON   per.rut = gaca.rut
	 INNER JOIN  ft_curso fc
	       ON   per.rut = fc.rut
	 INNER JOIN cursos_prg cprg
	       ON   fc.id_curso = cprg.id_curso
	       AND  fc.periodo = cprg.periodo_academico
	 INNER JOIN dwi.dim_curso dc
	       ON   fc.id_curso = dc.id_curso
	 INNER JOIN dwi.dim_programa_academico dpa
	       ON   cprg.id_programa_academico = dpa.id_programa_academico
	 INNER JOIN dwi.dim_unidad_academica dua
	       ON   dpa.id_unidad_academica = dua.id_unidad_academica
WHERE dpa.id_tipo_grado_academico = 1

)

select distinct *
from tete

GO

