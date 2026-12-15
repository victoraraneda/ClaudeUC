/****** Object:  View [dwi].[cubo_academico_educacion]    Script Date: 11-11-2025 16:42:29 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

create view [dwi].[cubo_academico_educacion] as 
WITH persona AS (
SELECT fp.rut, 
       mp.dv,
       fp.nombres, 
	   fp.apellido_paterno,
	   fp.apellido_materno,
	   fp.email_uc,
	   fp.telefono,
	   fp.fecha_nacimiento,
	   ds.sexo_descripcion,
	   dn.nacionalidad
FROM dwi.ft_persona fp
     LEFT JOIN  dwi.mdiuc_persona mp
	      ON    fp.rut = mp.rut
     LEFT JOIN  dwi.dim_sexo ds
	      ON    fp.id_sexo = ds.id_sexo
	 LEFT JOIN  dwi.dim_nacionalidad dn
	      ON    fp.id_nacionalidad = dn.id_nacionalidad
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
SELECT DISTINCT 
       p.rut,
	   p.dv,
       p.nombres,
	   p.apellido_paterno,
	   p.apellido_materno,
	   --/////////////
	   dua.id_unidad_academica,
	   --///////////
	   dua.descripcion_unidad AS unida_academica,
	   dua.facultad,
	   p.email_uc,
	   mc.inicio_contrato,
	   mc.termino_contrato,
	   mc.fin_contrato,
	   mca.numero_decreto,
	   mca.categoria_academica,
	   mca.planta_academica,
	   mca.fecha_inicio 
FROM persona p
     INNER JOIN max_contrato mc
	       ON   p.rut = mc.rut
     INNER JOIN max_categ_academica mca
	       ON   p.rut = mca.rut
     LEFT JOIN  dwi.dim_unidad_academica dua
	       ON   mca.id_unidad_academica = dua.id_unidad_academica
where dua.id_unidad_academica = 16;


GO

