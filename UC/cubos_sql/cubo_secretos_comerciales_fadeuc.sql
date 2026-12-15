/****** Object:  View [dwi].[cubo_secretos_comerciales_fadeuc]    Script Date: 11-11-2025 17:00:37 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE VIEW [dwi].[cubo_secretos_comerciales_fadeuc]
AS select b.fecha,
b.referencia_interna,
b.rut_academico
from dwi.cubo_decreto_pa a 
inner join dwi.cubo_secretos_comerciales_pa b on cast(a.rut as VARCHAR(255)) = b.rut_academico
where YEAR(a.fecha_fin) >= 2018 and a.unidad_principal in ('Escuela de Arquitectura','Escuela de Diseño','Instituto de Estudios Urbanos y Territoriales');
GO

