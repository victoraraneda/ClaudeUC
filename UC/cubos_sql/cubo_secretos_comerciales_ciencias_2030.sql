/****** Object:  View [dwi].[cubo_secretos_comerciales_ciencias_2030]    Script Date: 11-11-2025 17:00:10 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO




CREATE VIEW [dwi].[cubo_secretos_comerciales_ciencias_2030] AS (
SELECT *
FROM airtable.pa_secretos_comerciales
WHERE rut_academico in (SELECT rut
FROM dwi.ft_decreto
join dwi.dicc_unidad_academica dua1
on ft_decreto.id_unidad_academica = dua1.cus_uni_aca_id
left join dwi.dim_unidad_academica dua
on dua1.id_unidad_academica = dua.id_unidad_academica
WHERE fecha_fin >GETDATE() AND (dua.id_unidad_academica in (31,32,27,8,1,37) or id_facultad = 'F_11'))
)
GO

