/****** Object:  View [dwi].[cubo_decreto_saga]    Script Date: 11-11-2025 16:50:42 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO


CREATE VIEW [dwi].[cubo_decreto_saga] AS

SELECT DISTINCT 
       dc.rut, 
	   mp.dv,
	   CASE 
	       WHEN dp.nombres = 'No Informado' THEN NULL
	       ELSE dp.nombres
	   END AS nombres,
	   CASE 
	       WHEN dp.apellido_paterno = 'No Informado' THEN NULL
	       ELSE dp.apellido_paterno
	   END AS apellido_paterno,
	   CASE 
	       WHEN dp.apellido_materno = 'No Informado' THEN NULL
		   WHEN dp.apellido_materno = '<sin_definir>' THEN NULL
	       ELSE dp.apellido_materno
	   END AS apellido_materno,
       fecha_inicio,
	   fecha_fin,
	   fecha_evaluacion_nivel_1,
	   fecha_evaluacion_nivel_2,
	   fecha_evaluacion_nivel_3,
	   CASE 
	       WHEN  dua.id_unidad_academica = -1 THEN NULL
	       ELSE  dua.id_unidad_academica
	   END AS id_unidad_academica,
	   CASE 
	       WHEN dua.descripcion_unidad = 'No Informado' THEN NULL
	       ELSE dua.descripcion_unidad
	   END AS unidad_academica,
	   dcpa1.desc_categoria_academica AS categoria_academica,
	   CASE 
	       WHEN dcpa2.desc_planta_academica = 'No Informado' THEN NULL
	       ELSE dcpa2.desc_planta_academica
	   END AS desc_planta_academica,
	   nombre_estado_solicitud_decreto AS estado_solitud_decreto
FROM dwi.ft_decreto dc
LEFT JOIN dwi.mdiuc_persona mp
     ON   dc.rut= mp.rut
LEFT JOIN dwi.dim_persona dp
     ON   dc.rut = dp.rut 
LEFT JOIN dwi.dicc_unidad_academica dua
     ON   dc.id_unidad_academica = dua.cus_uni_aca_id
LEFT JOIN dwi.dim_categoria_planta_academica dcpa1
     ON   dc.id_categoria_academica_decreto = dcpa1.id_categoria_academica
LEFT JOIN dwi.dim_categoria_planta_academica dcpa2
     ON   dc.id_planta_academica = dcpa2.id_planta_academica
LEFT JOIN dwi.dim_estado_solicitud_decreto desd
     ON   dc.id_estado_solicitud_decreto = desd.id_estado_solicitud_decreto
WHERE dc.rut not in (1,10)
GO

