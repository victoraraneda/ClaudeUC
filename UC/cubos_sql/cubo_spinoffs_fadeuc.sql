/****** Object:  View [dwi].[cubo_spinoffs_fadeuc]    Script Date: 11-11-2025 17:01:45 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE VIEW [dwi].[cubo_spinoffs_fadeuc]
AS select b.a_constitucion,
'No existe la columna en DEV' as id,
b.nombre,
b.rut,
'No existe la columna en DEV' as tecnologia_asociada
from dwi.cubo_decreto_pa a 
inner join dwi.cubo_spinoffs_pa b on cast(a.rut as VARCHAR(255)) = b.rut
where YEAR(a.fecha_fin) >= 2018 and a.unidad_principal in ('Escuela de Arquitectura','Escuela de Diseño','Instituto de Estudios Urbanos y Territoriales');
GO

