/****** Object:  View [dwi].[cubo_academico_cddoc]    Script Date: 11-11-2025 16:42:01 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO






CREATE VIEW [dwi].[cubo_academico_cddoc] AS

WITH max_contrato AS
(
SELECT DISTINCT c.rut, c.id_contrato, c.tipo_contrato, c.hora_de_trabajo, c.vigencia, c.inicio_contrato, c.fin_contrato, c.termino_contrato, c.id_clase_trabajador, c.id_unidad_academica, c.id_unidad_contractual
FROM dwi.ft_contrato_ano c
INNER JOIN (
			SELECT ft_a.rut, max(numero_modificacion) AS num_mod
			FROM dwi.ft_contrato_ano ft_a
            GROUP BY ft_a.rut
			) b
	  ON    c.rut = b.rut
	  AND   c.numero_modificacion = b.num_mod

)      
, contrato_persona AS(
SELECT DISTINCT con.rut, con.tipo_contrato, con.hora_de_trabajo, con.vigencia, con.inicio_contrato, con.fin_contrato, con.termino_contrato, con.id_clase_trabajador, con.id_unidad_academica, con.id_unidad_contractual
FROM max_contrato con
--WHERE con.rut in (SELECT rut FROM dwi.ft_curso)
)
, categ_academica AS
(
SELECT rut, MAX(fecha_inicio) AS max_fecha_decreto
FROM dwi.ft_decreto
WHERE id_estado_solicitud_decreto = 4
GROUP BY rut

)
, max_categ_academica AS(
SELECT decr.rut, decr.id_categoria_academica_decreto, decr.id_planta_academica, ua.id_unidad_academica
FROM categ_academica cat
     INNER JOIN dwi.ft_decreto decr
	       ON   cat.rut = decr.rut
		   AND  cat.max_fecha_decreto = decr.fecha_inicio
	 LEFT JOIN dwi.dicc_unidad_academica ua
	       ON  decr.id_unidad_academica = ua.cus_uni_aca_id
WHERE id_estado_solicitud_decreto = 4
)
, ruts AS (
SELECT  DISTINCT COALESCE(fun.rut,mca.rut) AS rut
FROM    contrato_persona fun
        FULL OUTER JOIN max_categ_academica mca
		      ON   fun.rut = mca.rut
)
, academicos AS (
SELECT  DISTINCT
       
       r.rut,
	   mdi.dv,
	   fp.nombres,
	   fp.apellido_paterno,
	   fp.apellido_materno,
	   CASE
	       WHEN mca.id_unidad_academica IS NOT NULL THEN mca.id_unidad_academica
		   ELSE CASE
		            WHEN fun.id_unidad_contractual IN ('0348','0267','0045','0269','0175','0120') THEN 57
					WHEN fun.id_unidad_contractual IN ('0586','0230') THEN 84
					WHEN fun.id_unidad_contractual = '0881' THEN 34
					WHEN fun.id_unidad_contractual = '0176' THEN 304
					WHEN fun.id_unidad_contractual = '0381' THEN 14
					WHEN fun.id_unidad_contractual = '0312' THEN 2
					WHEN fun.id_unidad_contractual = '0711' THEN 24
					WHEN fun.id_unidad_contractual = '0571' THEN 16
					WHEN fun.id_unidad_contractual = '0301' THEN 1
					WHEN fun.id_unidad_contractual = '0501' THEN 966
					ELSE -1
				END
		END AS id_unidad_academica,
	   fun.id_unidad_contractual,
	   --duni.id_unidad_academica,
	   --duni.descripcion_unidad AS unidad_academica,
	   --duni.id_facultad,
	   --duni.facultad,
	   --programa_academico,
	   fun.tipo_contrato,
	   CAST(CAST(fun.hora_de_trabajo AS float)/44 AS float) AS jrc,
	   dse.sexo_descripcion AS sexo,
	   fp.email_uc,
	   dce.estamento,
	   fun.inicio_contrato AS fecha_inicio,
	   fun.fin_contrato AS fin_contrato,
	   fun.termino_contrato AS fecha_termino,
	   dcpa1.desc_categoria_academica AS categoria_academica,
	   dcpa2.desc_planta_academica AS planta_academica
 
FROM    ruts r
        LEFT JOIN contrato_persona fun
              ON  r.rut = fun.rut
        LEFT JOIN max_categ_academica mca
		      ON   r.rut = mca.rut
		INNER JOIN dwi.dim_persona dp
			 ON   r.rut = dp.rut
		LEFT JOIN dwi.ft_persona fp
			 ON r.rut = fp.rut
		LEFT JOIN dwi.mdiuc_persona mdi
			 ON r.rut = mdi.rut
	    LEFT JOIN dwi.dim_sexo dse
		     ON fp.id_sexo = dse.id_sexo
		LEFT JOIN dwi.dim_categoria_planta_academica dcpa1
		     ON   mca.id_categoria_academica_decreto = dcpa1.id_categoria_academica
	    LEFT JOIN dwi.dim_categoria_planta_academica dcpa2
		     ON   mca.id_planta_academica = dcpa2.id_planta_academica
	    LEFT JOIN dwi.dim_categoria_empleado dce
		     ON   fun.id_clase_trabajador = dce.id_categoria_empleado
--WHERE r.rut = 15033203

)
SELECT DISTINCT 
       aca.rut,
	   aca.dv,
	   aca.nombres,
	   aca.apellido_paterno,
	   aca.apellido_materno,
	   CASE 
	       WHEN descripcion_unidad IS NULL THEN -1
		   ELSE aca.id_unidad_academica
	   END AS id_unidad_academica, 
	   COALESCE(duni.descripcion_unidad,'No Informado')  AS unidad_academica,
	   COALESCE(aca.id_unidad_contractual,-1) AS id_unidad_contractual,
	   COALESCE(duni1.unidad_contractual,'No Informado') AS unidad_contractual,
	   COALESCE(duni.id_facultad, '-1') AS id_facultad,
	   COALESCE(duni.facultad, 'No Informado') AS facultad,
	   aca.tipo_contrato,
	   REPLACE(aca.jrc,'.',',') AS jrc,
	   aca.sexo,
	   aca.email_uc,
	   aca.estamento,
	   aca.fecha_inicio,
	   aca.fin_contrato,
	   aca.fecha_termino,
	   aca.categoria_academica,
	   aca.planta_academica
FROM academicos aca
LEFT JOIN dwi.dim_unidad_contractual duni1
     ON   duni1.id_unidad_contractual = aca.id_unidad_contractual
	 LEFT JOIN dwi.dim_unidad_academica duni
	 ON   aca.id_unidad_academica = duni.id_unidad_academica 
--LEFT JOIN NORMALIZADO_PEOPLE_SOFT.HIRING_UNIT hu
--     ON   aca.id_unidad_contractual = hu.hiring_unit_id



GO

