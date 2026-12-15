/****** Object:  View [dwi].[cubo_decreto_pa]    Script Date: 11-11-2025 16:50:25 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO







CREATE view [dwi].[cubo_decreto_pa] AS

WITH ft_decreto AS (

SELECT *, 
CASE
								    WHEN YEAR(cus.fecha_inicio) < 2008 THEN
									                                    CASE 
																		    WHEN cus.id_categoria_academica_decreto = 44 THEN 47
																			WHEN cus.id_categoria_academica_decreto IN (34,35) THEN 28 
																			WHEN cus.id_categoria_academica_decreto = 33 THEN 27 --cambiar planta a especial
																			WHEN cus.id_categoria_academica_decreto = 26 THEN 30
																			WHEN cus.id_categoria_academica_decreto = 25 THEN 29
																			WHEN cus.id_categoria_academica_decreto = 49 THEN 50
																			ELSE cus.id_categoria_academica_decreto
																		END
                                   ELSE cus.id_categoria_academica_decreto
END AS id_categoria_academica,
CASE
								    WHEN YEAR(cus.fecha_inicio) < 2008 THEN
									                                    CASE
																			WHEN cus.id_categoria_academica_decreto = 33 THEN 'E' 
																			ELSE cus.id_planta_academica
																		END
                                   ELSE cus.id_planta_academica
END AS id_planta_academica_1
FROM dwi.ft_decreto cus
)

			select DISTINCT
			     
				 de.rut
				,de.numero_solicitud
				,de.numero_decreto
				,de.id_estado_solicitud_decreto
				,ed.nombre_estado_solicitud_decreto AS estado_solicitud_decreto
				,de.fecha_inicio
				,de.fecha_fin
				,de.id_unidad_academica
				,ua.descripcion_unidad AS unidad_principal
				,ca.desc_categoria_academica AS descripcion_categoria_decreto
				,ca1.desc_planta_academica AS planta_academica
				,aa.descripcion_antecedente_decreto AS antecedente_decreto
				,de.fecha_evaluacion_nivel_1
				,de.fecha_evaluacion_nivel_2
				,de.fecha_evaluacion_nivel_3
				,ac.unidad_academica_acuerdo AS unidad_secundaria
			from
				ft_decreto de

			left join (SELECT acu.*, uni.descripcion_unidad AS unidad_academica_acuerdo
			           FROM dwi.ft_acuerdo acu
					        LEFT JOIN dwi.dicc_unidad_academica uni
							     ON   acu.id_unidad_academica_acuerdo = uni.cus_uni_aca_id
					   WHERE unidad_principal = 0 and id_acuerdo IS NOT NULL) ac
			on  de.numero_decreto = ac.nro_decreto
			and de.numero_solicitud = ac.nro_solicitud
			left join
				dwi.dicc_unidad_academica ua
			on
				de.id_unidad_academica = ua.cus_uni_aca_id
			left join
				dwi.dim_categoria_planta_academica ca
			on
				ca.id_categoria_academica = de.id_categoria_academica
			left join
				dwi.dim_categoria_planta_academica ca1
			on
				de.id_planta_academica_1 = ca1.id_planta_academica
			left join
				dwi.dim_antecedente_academico_decreto aa
			on
				de.id_antecedente_academico_decreto = aa.id_antecedente_academico_decreto
			left join
				dwi.dim_estado_solicitud_decreto ed
			on
				ed.id_estado_solicitud_decreto = de.id_estado_solicitud_decreto

WHERE de.id_estado_solicitud_decreto = 4 --and ac.unidad_principal = 0
GO

