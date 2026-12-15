/****** Object:  View [dwi].[cubo_decreto_ciencias_2030]    Script Date: 11-11-2025 16:49:41 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO



CREATE view [dwi].[cubo_decreto_ciencias_2030] as 
WITH ft_decreto AS (
    SELECT cus.*,
           CASE  WHEN YEAR(cus.fecha_inicio) < 2008 THEN
                 CASE                  
					 WHEN id_categoria_academica_decreto = 201 THEN 72            
					 WHEN id_categoria_academica_decreto = 35 THEN 32     
					 WHEN id_categoria_academica_decreto = 70 THEN 31            
					 WHEN id_categoria_academica_decreto = 211 THEN 215            
					 WHEN id_categoria_academica_decreto = 209 THEN 218            
					 WHEN id_categoria_academica_decreto = 212 THEN 71            
					 ELSE id_categoria_academica_decreto                 
			     END
            ELSE id_categoria_academica_decreto        
	    END AS id_categoria_academica,        
		CASE            
		    WHEN YEAR(fecha_inicio) < 2008 THEN               
			     CASE 
				      WHEN id_categoria_academica_decreto = 201 THEN 'A'
					  WHEN id_categoria_academica_decreto = 35  THEN 'O'
					  WHEN id_categoria_academica_decreto = 70  THEN 'O'
					  WHEN id_categoria_academica_decreto = 211 THEN 'A'
					  WHEN id_categoria_academica_decreto = 209 THEN 'A'
					  WHEN id_categoria_academica_decreto = 212 THEN 'A'
				      WHEN id_categoria_academica_decreto = 33  THEN 'E'                   
					  ELSE id_planta_academica                
				 END            
			ELSE id_planta_academica        
		END AS id_planta_academica_1    
    FROM dwi.ft_decreto cus
	LEFT JOIN dwi.dicc_unidad_academica dic
	     ON   cus.id_unidad_academica = dic.cus_uni_aca_id
	where dic.id_unidad_academica in (1,8,19,20,27,31,32,37,258)
)
SELECT DISTINCT
       de.rut,
       de.numero_solicitud,
       de.numero_decreto,
       ed.nombre_estado_solicitud_decreto AS estado_solicitud_decreto,
       de.fecha_inicio,
       de.fecha_fin,
       ua.descripcion_unidad AS unidad_principal,
       ca.desc_categoria_academica AS descripcion_categoria_decreto,
       ca1.desc_planta_academica AS planta_academica,
       aa.descripcion_antecedente_decreto AS antecedente_decreto,
       de.fecha_evaluacion_nivel_1,
       de.fecha_evaluacion_nivel_2,
       de.fecha_evaluacion_nivel_3,
       ac.unidad_academica_acuerdo AS unidad_secundaria
FROM ft_decreto de
LEFT JOIN (
    SELECT acu.*, uni.descripcion_unidad AS unidad_academica_acuerdo
    FROM dwi.ft_acuerdo acu
    LEFT JOIN dwi.dim_unidad_academica uni ON acu.id_unidad_academica_acuerdo = uni.id_unidad_academica
    WHERE unidad_principal = 0
) ac ON de.numero_decreto = ac.nro_decreto AND de.numero_solicitud = ac.nro_solicitud
LEFT JOIN dwi.dicc_unidad_academica ua ON de.id_unidad_academica = ua.id_unidad_academica
LEFT JOIN dwi.dim_categoria_planta_academica ca ON ca.id_categoria_academica = de.id_categoria_academica
LEFT JOIN dwi.dim_categoria_planta_academica ca1 ON de.id_planta_academica_1 = ca1.id_planta_academica
LEFT JOIN dwi.dim_antecedente_academico_decreto aa ON de.id_antecedente_academico_decreto = aa.id_antecedente_academico_decreto
LEFT JOIN dwi.dim_estado_solicitud_decreto ed ON ed.id_estado_solicitud_decreto = de.id_estado_solicitud_decreto
WHERE de.id_estado_solicitud_decreto = 4
GO

