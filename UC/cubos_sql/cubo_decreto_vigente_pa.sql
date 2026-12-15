/****** Object:  View [dwi].[cubo_decreto_vigente_pa]    Script Date: 11-11-2025 16:51:03 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO



CREATE VIEW [dwi].[cubo_decreto_vigente_pa] AS (

SELECT d.rut, d.numero_decreto, 
       CASE  
	       WHEN ua.id_unidad_academica = 206 THEN 'Facultad de Agronomía y Sistemas Naturales'
		   ELSE ua.descripcion_unidad 
	   END AS unidad_academica
FROM dwi.ft_decreto d
LEFT JOIN dwi.dicc_unidad_academica ua
     ON   d.id_unidad_academica = ua.cus_uni_aca_id

WHERE d.fecha_fin >GETDATE() 


)
GO

