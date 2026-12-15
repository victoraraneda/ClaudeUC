/****** Object:  View [dwi].[cubo_grado_academico_uc_pa]    Script Date: 11-11-2025 16:59:25 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO


CREATE view [dwi].[cubo_grado_academico_uc_pa] as
WITH grado_academ_1 as
(
				select
					 cast(b.rut as varchar ) as rut
					,cu.nombres
					,cu.apellido_paterno
					,cu.apellido_materno
					,cu.email_uc
					,CASE
					     WHEN a.id_tipo_grado_academico = -1 THEN NULL
						 WHEN a.id_tipo_grado_academico = 3 THEN CASE
						                                             WHEN grado_academico LIKE '%Bachiller%' THEN 4
																	 ELSE 3
																 END
						 ELSE 6
				     END AS id_tipo_grado_academico
					,CASE
					     WHEN a.id_tipo_grado_academico = -1 THEN NULL
						 WHEN a.id_tipo_grado_academico = 3 THEN CASE
						                                             WHEN grado_academico LIKE '%Bachiller%' THEN 'Bachiller'
																	 ELSE 'Licenciatura'
																 END
						 WHEN a.id_tipo_grado_academico = 5 THEN 'Postítulo'
						 WHEN a.id_tipo_grado_academico = 6 THEN 'Título Profesional'
						 ELSE a.tipo_grado_academico
				     END AS tipo_grado_academico
					,CASE
					     WHEN a.area_especializacion = 'No Informado' THEN NULL
						 ELSE a.area_especializacion
				     END AS area_especializacion
					--,CASE
					--     WHEN b.area_investigacion = 'No Informado' THEN NULL
					--	 ELSE b.area_investigacion
				 --    END AS area_investigacion
					,CASE 
					     WHEN a.grado_academico IS NOT NULL THEN grado_academico
					     ELSE CASE
								  WHEN cu.id_sexo = 'F' THEN descriptor_femenino_grado
								  WHEN cu.id_sexo = 'M' THEN descriptor_masculino_grado
								  ELSE grado_academico
							  END
					 END grado_academico
					,a.ano_obtencion AS ano_obtenido
					,a.id_institucion
					,CASE
					     WHEN a.institucion_grado = 'No Informado' THEN NULL
						 ELSE a.institucion_grado
				     END AS institucion_grado
					 ,
					 dpa.nom_pais AS pais_institucion
				from
					dwi.ft_grado_academico a
				inner join
					dwi.dim_academico b
				on
					a.rut = b.rut
				inner join
				     dwi.ft_persona cu
				on
				    b.rut = cu.rut
				inner join
				    dwi.dim_persona dp
			    on
				    cu.rut = dp.rut
			    LEFT JOIN dwi.dim_paises dpa
				     ON   a.id_pais = dpa.id_pais
					 WHERE id_institucion = 313 AND id_tipo_grado_academico not in (5)
)
, grado_academ AS (
SELECT rut,
	   nombres,
	   apellido_paterno,
	   apellido_materno,
	   email_uc,
	   id_tipo_grado_academico,
	   tipo_grado_academico,
	   CASE
           WHEN grado_academico LIKE '%MenciÃ%'
		       THEN CASE 
		                WHEN grado_academico LIKE '%Con%' THEN SUBSTRING(grado_academico,0,CHARINDEX('Con',grado_academico)-1)
				     	ELSE SUBSTRING(grado_academico,0,CHARINDEX('MenciÃ³n',grado_academico)-1)
				    END
		   WHEN grado_academico LIKE '%Con Men%'  
		       THEN CASE 
		            WHEN grado_academico LIKE '%Con%' THEN SUBSTRING(grado_academico,0,CHARINDEX('Con',grado_academico)-1)
					ELSE SUBSTRING(grado_academico,0,CHARINDEX('MenciÃ³n',grado_academico)-1)
				END 
		   ELSE grado_academico
	   END AS grado_academico,
	   ano_obtenido,
	   id_institucion,
	   institucion_grado,
	   pais_institucion
FROM grado_academ_1
)
select distinct CONCAT(rut,id_tipo_grado_academico,institucion_grado)  COLLATE Latin1_General_100_CI_AI_SC_UTF8 AS id_grado_academico,
rut COLLATE Latin1_General_100_CI_AI_SC_UTF8 AS rut,
nombres COLLATE Latin1_General_100_CI_AI_SC_UTF8 AS nombres,
apellido_paterno COLLATE Latin1_General_100_CI_AI_SC_UTF8 AS apellido_paterno,
apellido_materno COLLATE Latin1_General_100_CI_AI_SC_UTF8 as apellido_materno,
email_uc COLLATE Latin1_General_100_CI_AI_SC_UTF8 AS email_uc,
CASE
    WHEN grado_academico = 'Bachiller En Filosofía' THEN 'Bachiller'
    WHEN grado_academico like 'Licenc%' and grado_academico not like '%Teolog%' THEN 'Licenciatura'
	ELSE tipo_grado_academico COLLATE Latin1_General_100_CI_AI_SC_UTF8
END AS tipo_grado_academico,
grado_academico COLLATE Latin1_General_100_CI_AI_SC_UTF8 AS nombre_grado_academico,
ano_obtenido,
institucion_grado COLLATE Latin1_General_100_CI_AI_SC_UTF8 AS institucion_grado,
pais_institucion COLLATE Latin1_General_100_CI_AI_SC_UTF8 AS pais_institucion
from grado_academ
WHERE rut  IS NOT NULL-- AND tipo_grado_academico <> 'No Informado'
and grado_academico not like 'Acad%'
GO

