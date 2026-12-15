/****** Object:  View [dwi].[cubo_derechos_autor_fadeuc]    Script Date: 11-11-2025 16:52:32 ******/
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

drop view dwi.cubo_decreto_fadeuc

CREATE VIEW dwi.cubo_decreto_fadeuc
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

drop view dwi.cubo_contrato_fadeuc

CREATE VIEW dwi.cubo_contrato_fadeuc
AS
SELECT 
        b.acuerdo_laboral,
        b.apellido_materno,
        b.apellido_paterno,
        b.campus, 
        b.cod_pers,
        b.estado, 
        b.estamento,
        b.fondo_pension,
        b.grado_trabajador,
        b.horas_de_trabajo,
        b.id_contrato,
        b.id_unidad_contractual,
        b.inicio_contrato, 
        b.nombres,
        b.numero_modificacion,
        b.plan_salud, 
        b.posicion_trabajo,
        b.rut,
        b.termino_contrato,
        b.tipo_contrato
    FROM dwi.cubo_decreto_pa a 
    INNER JOIN dwi.cubo_contrato_pa b 
        ON a.rut = b.rut
    WHERE YEAR(a.fecha_fin) >= 2018 
      AND a.unidad_principal IN ('Escuela de Arquitectura','Escuela de Diseño','Instituto de Estudios Urbanos y Territoriales')




drop view dwi.cubo_centro_anid_fadeuc

CREATE VIEW dwi.cubo_centro_anid_fadeuc
AS
select b.base,
b.rut_academico,
b.proyecto_titulo,
b.rol_del_academico_a,
b.instrumento,
b.fecha_inicio_rol,
b.fecha_termino_rol
from dwi.cubo_decreto_pa a 
inner join dwi.cubo_centro_anid_pa b on cast(a.rut as VARCHAR(255)) = b.rut_academico
where YEAR(a.fecha_fin) >= 2018 and a.unidad_principal in ('Escuela de Arquitectura','Escuela de Diseño','Instituto de Estudios Urbanos y Territoriales');



drop view dwi.cubo_acuerdos_transferencia_fadeuc

CREATE VIEW dwi.cubo_acuerdos_transferencia_fadeuc
AS
select b.rut,
b.id,
b.tecnologia,
b.fecha_contrato,
b.licenciatario
from dwi.cubo_decreto_pa a 
inner join dwi.cubo_acuerdos_transferencia_pa b on cast(a.rut as VARCHAR(255)) = b.rut
where YEAR(a.fecha_fin) >= 2018 and a.unidad_principal in ('Escuela de Arquitectura','Escuela de Diseño','Instituto de Estudios Urbanos y Territoriales');

*/


CREATE VIEW [dwi].[cubo_derechos_autor_fadeuc]
AS
select b.rut,
b.id_interno,
b.titulo_de_la_obra,
b.categoria,
b.n_registro,
b.fecha_de_registro
from dwi.cubo_decreto_pa a 
inner join dwi.cubo_derechos_autor_pa b on cast(a.rut as VARCHAR(255)) = b.rut
where YEAR(a.fecha_fin) >= 2018 and a.unidad_principal in ('Escuela de Arquitectura','Escuela de Diseño','Instituto de Estudios Urbanos y Territoriales');





































































GO

