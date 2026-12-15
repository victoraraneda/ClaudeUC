/****** Object:  View [dwi].[cubo_derechos_obtentor_fadeuc]    Script Date: 11-11-2025 16:54:05 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE VIEW [dwi].[cubo_derechos_obtentor_fadeuc]
AS
select b.rut,
b.referencia_interna,
b.especie_de_la_variedad_nombre_comun,
b.nombre_variedad,
b.estado_proceso_registro,
b.fecha_de_registro,
b.n_de_registro,
b.pais
from dwi.cubo_decreto_pa a 
inner join dwi.cubo_derechos_obtentor_pa b on cast(a.rut as VARCHAR(255)) = b.rut
where YEAR(a.fecha_fin) >= 2018 and a.unidad_principal in ('Escuela de Arquitectura','Escuela de Diseño','Instituto de Estudios Urbanos y Territoriales');
GO

