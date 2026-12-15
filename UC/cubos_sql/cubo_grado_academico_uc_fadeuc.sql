/****** Object:  View [dwi].[cubo_grado_academico_uc_fadeuc]    Script Date: 11-11-2025 16:59:07 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE VIEW [dwi].[cubo_grado_academico_uc_fadeuc]
AS
select distinct
b.rut,
b.nombres,
b.apellido_paterno,
b.apellido_materno,
b.email_uc,
b.tipo_grado_academico,
--b.area_especializacion,
b.nombre_grado_academico,
b.ano_obtenido,
b.institucion_grado,
b.pais_institucion
from dwi.cubo_decreto_pa a 
inner join dwi.cubo_grado_academico_uc_pa b on a.rut COLLATE SQL_Latin1_General_CP1_CS_AS = b.rut
where YEAR(a.fecha_fin) >= 2018 and a.unidad_principal in ('Escuela de Arquitectura','Escuela de Diseño','Instituto de Estudios Urbanos y Territoriales');

GO

