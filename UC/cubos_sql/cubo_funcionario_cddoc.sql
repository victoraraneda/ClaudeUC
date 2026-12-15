/****** Object:  View [dwi].[cubo_funcionario_cddoc]    Script Date: 11-11-2025 16:56:54 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO



CREATE VIEW [dwi].[cubo_funcionario_cddoc] AS 

with funcionario as (
SELECT *
FROM dwi.ft_contrato_ano
WHERE id_clase_trabajador <> 'ACA' AND rut not in (SELECT rut
												   FROM   dwi.ft_decreto)
)
, contrato AS(
SELECT DISTINCT rut, max(numero_modificacion) max_cont
FROM funcionario
GROUP BY rut
)
, max_contrato AS(
SELECT DISTINCT con.rut, con.hora_de_trabajo, con.vigencia, con.inicio_contrato, con.fin_contrato, dce.estamento, con.termino_contrato, con.id_unidad_contractual, con.tipo_contrato, con.id_unidad_academica
FROM contrato trat
     INNER JOIN funcionario con
	       ON   trat.rut = con.rut
		   AND  trat.max_cont = con.numero_modificacion
	 LEFT JOIN dwi.dim_categoria_empleado dce
		     ON   con.id_clase_trabajador = dce.id_categoria_empleado
)   
, personas AS (
SELECT fp.rut,
       fp.nombres,
	   fp.apellido_paterno,
	   fp.apellido_materno,
	   ds.sexo_descripcion AS sexo,
	   fp.email_uc AS correo_uc
FROM dwi.ft_persona fp
     LEFT JOIN dwi.dim_sexo ds
	      ON   fp.id_sexo = ds.id_sexo
)
SELECT DISTINCT 
       per.rut,
	   per.nombres,
	   per.apellido_paterno,
	   per.apellido_materno,
	   mcon.id_unidad_contractual,
	   H.unidad_contractual AS unidad_contractual,
	   --dua.id_unidad_academica,
	   --dua.descripcion_unidad AS unidad_academica,
	   --dua.id_facultad,
	   --dua.facultad,
	   mcon.tipo_contrato,
	   CAST(CAST(mcon.hora_de_trabajo as float)/44 AS float) AS jrc,
	   per.sexo,
	   per.correo_uc,
	   mcon.estamento,
	   mcon.inicio_contrato,
	   mcon.termino_contrato,
	   mcon.fin_contrato
FROM personas per
     INNER JOIN max_contrato mcon
	      ON   per.rut = mcon.rut
	 LEFT JOIN dwi.dim_unidad_contractual H
	      ON   mcon.id_unidad_contractual = H.id_unidad_contractual
	 LEFT JOIN dwi.dim_unidad_academica dua
	      ON   mcon.id_unidad_academica = dua.id_unidad_academica

GO

