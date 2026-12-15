/****** Object:  View [dwi].[cubo_decreto_fadeuc]    Script Date: 11-11-2025 16:50:04 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO




/*
drop view dwi.cubo_publicaciones_fadeuc

CREATE VIEW dwi.cubo_publicaciones_fadeuc
AS
select b.rut, b.orcid, b.editorial, b.area_conocimiento, b.titulo, b.tipo_publicacion,b.tematica_dewey, b.ano_publicaicon,b.idioma,b.indexacion,
b.revista, b.doi, b.resumen, b.volumen, b.pagina_inicio, b.pagina_final, b.enlace
from dwi.cubo_decreto_pa a 
inner join dwi.cubo_publicaciones_pa b on a.rut = b.rut
where YEAR(a.fecha_fin) >= 2018 and a.unidad_principal in ('Escuela de Arquitectura','Escuela de Diseño','Instituto de Estudios Urbanos y Territoriales');
*/


CREATE VIEW [dwi].[cubo_decreto_fadeuc]
AS
select rut,numero_solicitud,
numero_decreto,
estado_solicitud_decreto,
fecha_inicio,
fecha_fin,
unidad_principal,
descripcion_categoria_decreto,
planta_academica,
antecedente_decreto,
fecha_evaluacion_nivel_1,
fecha_evaluacion_nivel_2,
fecha_evaluacion_nivel_3,
unidad_secundaria
from dwi.cubo_decreto_pa
where YEAR(fecha_fin) >= 2018 and unidad_principal in ('Escuela de Arquitectura','Escuela de Diseño','Instituto de Estudios Urbanos y Territoriales');


















































































GO

