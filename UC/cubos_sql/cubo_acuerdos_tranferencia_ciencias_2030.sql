/****** Object:  View [dwi].[cubo_acuerdos_transferencia_ciencias_2030]    Script Date: 11-11-2025 16:45:40 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE VIEW [dwi].[cubo_acuerdos_transferencia_ciencias_2030] AS (

SELECT *
FROM airtable.pa_acuerdos_transferencia
WHERE rut in (SELECT rut
FROM dwi.ft_decreto F
LEFT JOIN dwi.dicc_unidad_academica D
     ON   F.id_unidad_academica =D.cus_uni_aca_id
	 WHERE fecha_fin >GETDATE() AND D.id_unidad_academica in (31,32,27,8,1,37))
)
GO

