/****** Object:  View [dwi].[cubo_grado_academico]    Script Date: 11-11-2025 16:58:32 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO



CREATE view [dwi].[cubo_grado_academico] as 
			
WITH grado_academ as
(

				select 
				    dp.cod_pers
					,cast(b.rut as varchar ) as rut
					,cu.nombres
					,cu.apellido_paterno
					,cu.apellido_materno
					,cu.email_uc
					,CASE 
					     WHEN a.tipo_grado_academico = 'No informado' OR a.tipo_grado_academico = 'No Informado' THEN NULL
						 ELSE a.tipo_grado_academico
				     END AS tipo_grado_academico
					,CASE 
					     WHEN a.area_especializacion = 'No Informado' THEN NULL
						 ELSE a.area_especializacion
				     END AS area_especializacion
					,CASE 
					     WHEN b.area_investigacion = 'No Informado' THEN NULL
						 ELSE b.area_investigacion
				     END AS area_investigacion
					,CASE 
					     WHEN a.grado_academico = 'No Informado' THEN NULL
						 ELSE a.grado_academico
				     END AS nombre_grado_academico
					,CASE 
					     WHEN a.ano_obtencion = 0 THEN NULL
						 ELSE a.ano_obtencion
				     END AS ano_obtenido
					,a.id_institucion
					,CASE 
					     WHEN a.institucion_grado = 'No Informado' THEN NULL
						 ELSE a.institucion_grado
				     END AS institucion_grado
				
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
)

select distinct     cod_pers
					,rut
					,nombres
				    ,apellido_paterno
				    ,apellido_materno
					,email_uc
					,tipo_grado_academico
					,COALESCE(area_especializacion,nombre_grado_academico) AS area_especializacion
					,area_investigacion
					,nombre_grado_academico
					,ano_obtenido
					,id_institucion
					,institucion_grado
from grado_academ
GO

