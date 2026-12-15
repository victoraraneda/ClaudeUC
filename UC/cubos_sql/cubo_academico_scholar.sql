/****** Object:  View [dwi].[cubo_academico_scholar]    Script Date: 11-11-2025 16:44:31 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO


CREATE view [dwi].[cubo_academico_scholar]
			as
			(

select distinct                       
                              per.apellido_paterno, 
							  per.apellido_materno, 
							  per.nombres, 
                              dp.cod_pers,
							  per.email_uc, 
							  dm_doc.id_unidad_academica,
							  dm_uni.descripcion_unidad,							 
							  CASE
										  WHEN LOWER(gr.tipo_grado_academico) = 'no informado'  THEN NULL
										  ELSE gr.tipo_grado_academico
							  END AS nombre_tipo_grado_academico
							 ,CASE
										  WHEN gr.nombre_grado_academico = 'No Informado' THEN NULL
										  ELSE gr.nombre_grado_academico
							  END AS nombre_grado_academico
							 ,gr.ano_obtencion as ano_obtenido
							 /*,CASE
										  WHEN gr.institucion_grado = 'No Informado' THEN NULL
										  ELSE id_institucion
							  END AS id_institucion*/
							 ,CASE
										  WHEN gr.institucion_grado = 'No Informado' THEN NULL
										  ELSE gr.institucion_grado
							  END AS institucion_grado,
							  aca.origen
from            dwi.dim_academico aca
				inner join dwi.ft_persona per
					 on   aca.rut = per.rut
				left join dwi.dim_persona dp
					 on   per.rut = dp.rut
				left join dwi.dim_docentes dm_doc
				     on   aca.rut = dm_doc.rut
				left join dwi.dicc_unidad_academica dm_uni
				     on   dm_doc.id_unidad_academica = dm_uni.id_unidad_academica
				left join dwi.ft_grado_academico gr
					 on   aca.rut = gr.rut
where per.id_vigencia = 1
			    
			)
GO

