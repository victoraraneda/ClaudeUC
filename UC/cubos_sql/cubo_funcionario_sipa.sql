/****** Object:  View [dwi].[cubo_funcionario_sipa]    Script Date: 11-11-2025 16:57:16 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

/****** Object:  View [dwi].[cubo_funcionario_sipa]    Script Date: 31-07-2025 9:39:10 ******/
--SET ANSI_NULLS ON
--GO

--SET QUOTED_IDENTIFIER ON

--GO






CREATE VIEW [dwi].[cubo_funcionario_sipa] AS

WITH contrato_funcionario AS
(
SELECT DISTINCT rut, id_periodo, id_nivel_educacional, id_unidad_academica, fin_contrato, termino_contrato
FROM dwi.ft_contrato_ano
WHERE id_clase_trabajador <> 'ACA' AND termino_contrato IS NULL

)
, contrato_funcionario_vig AS (

SELECT *
FROM contrato_funcionario
WHERE fin_contrato > GETDATE() or fin_contrato IS NULL
)

SELECT DISTINCT 
       dp.cod_pers,
       CASE 
	        WHEN RIGHT(fun.id_periodo,2) < 7 THEN CONCAT(LEFT(fun.id_periodo,4),'-',1)
			WHEN fun.id_periodo IS NULL THEN NULL
	        ELSE CONCAT(LEFT(fun.id_periodo,4),'-',2)
	   END AS periodo,
       LEFT(fun.id_periodo,4) as ano,
       fun.rut,
	   mdi.dv,
	   fp.nombres,
	   fp.apellido_paterno,
	   fp.apellido_materno,
	   nvl_educ_1.descripcion_nivel AS nivel_educacional,
	   fp.fecha_nacimiento,
	   dpa.nom_pais AS pais_origen,
	   CASE 
				    WHEN dna.nacionalidad = 'No Informada' THEN NULL
					ELSE dna.nacionalidad
       END AS nacionalidad,
	   duc.id_unidad_academica_buk AS id_unidad_academica,
	   duc.unidad_academica AS unidad_academica,
	   uni_aca.facultad,
	   fp.email_uc
	   
FROM    contrato_funcionario fun
		LEFT JOIN dwi.dim_persona dp
			 ON   fun.rut = dp.rut
		LEFT JOIN dwi.ft_persona fp
			 ON fun.rut = fp.rut
		LEFT JOIN dwi.mdiuc_persona mdi
			 ON fp.rut = mdi.rut
		LEFT JOIN dwi.dim_unidad_contractual duc
		     ON fun.id_unidad_academica = duc.id_unidad_contractual
		LEFT JOIN dwi.dicc_unidad_academica dicc_uni_aca
			 ON duc.id_unidad_academica_buk = dicc_uni_aca.id_unidad
		LEFT JOIN dwi.dim_unidad_academica uni_aca
		     on   dicc_uni_aca.id_unidad_academica = uni_aca.id_unidad_academica
		LEFT JOIN dwi.dicc_nivel_educacional nvl_educ
			 ON fun.id_nivel_educacional = nvl_educ.id_nivel_educacional
		LEFT JOIN dwi.dim_nivel_educacional nvl_educ_1
			 ON nvl_educ.id_nivel_educacional_people_soft = nvl_educ_1.id_nivel_educacional
	    LEFT JOIN dwi.dim_nacionalidad dna
		     ON fp.id_nacionalidad = dna.id_nacionalidad
	    LEFT JOIN dwi.dim_paises dpa
		     ON fp.id_pais_origen = dpa.id_pais
WHERE fp.rut IS NOT NULL
GO

