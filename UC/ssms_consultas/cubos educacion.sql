
select *
from normalizado_banner.section
where schedule_type is not null

select *
from dwi.MCP_CATALOGO_CUBOS
where COMENTARIO like '%SAGA%' --FALTA CURSOS

select *
from dwi.MCP_CATALOGO_CUBOS
where COMENTARIO like '%CDDOC%' --CURSOS UNIDAD ACADEMICA FACULTAD



---------------------educacion persona 

with trab AS (
select distinct rut, a.id_clase_trabajador, b.estamento
from dwi.ft_contrato a
     left join dwi. dim_categoria_empleado b
	      on   a.id_clase_trabajador = b.id_categoria_empleado
--where vigencia = 1 --and id_clase_trabajador <> 'ACA'
)
, est AS (
select distinct rut, 'Estudiante' AS id_clase
FROM dwi.ft_estudiante f
     --left join dwi.dim_estado_academico d
	    --  on   f.id_estado_academico = d.id_estado_academico
--where d.regularidad = 1
)

, decreto AS (
select distinct rut, 'Académico' AS aca
from dwi.dim_academico

--select distinct rut, 'ACA' AS aca--, fecha_inicio, fecha_fin, fecha_evaluacion_nivel_1,fecha_evaluacion_nivel_2, fecha_evaluacion_nivel_3
--from dwi.ft_decreto d
--where fecha_fin > GETDATE() and fecha_evaluacion_nivel_3 is not null

)--and id_clase_trabajador <> 'ACA'
, doc AS (
SELECT rut, 'Docente' AS doc
FROM dwi.dim_docentes
)
, per AS (
select fp.*, t.estamento, e.id_clase, dec.aca, d.doc
    --          CASE 
    --             WHEN t.id_clase_trabajador IS NULL THEN e.id_clase
				-- ELSE t.id_clase_trabajador
			 --END AS clase,
from dwi.ft_persona fp
     left join trab t
	      on   fp.rut = t.rut
	 left join est e
	      on   fp.rut = e.rut
     left join decreto dec
	      on   fp.rut = dec.rut
	 left join doc d
	      on   fp.rut = d.rut
)
, ere AS (
SELECT distinct rut, COALESCE(aca, estamento, doc, id_clase) AS tipo
FROM per 

)

SELECT *
from ere
where tipo IS NOT NULL





---------------------------------------------------------------------------------------------------------------------------------------------
--estudiante
alter VIEW [dwi].[cubo_estudiantes_educacion] AS (
SELECT DISTINCT
       per.rut, 
       per1.dv, 
	   per.apellido_paterno, 
	   per.apellido_materno, 
	   per.nombres,
	   ds.sexo_descripcion AS sexo,
	   per.fecha_nacimiento,
	   per.email_personal,
	   per.email_uc,
	   dp.nom_pais AS pais,
	   dc.nombre_ciudad AS ciudad,
	   per.direccion
FROM dwi.ft_curriculum_estudiante est
     LEFT JOIN dwi.ft_persona per
	      ON   est.rut = per.rut    
	 LEFT JOIN dwi.mdiuc_persona per1
	      ON   est.rut = per1.rut
	 LEFT JOIN dwi.dim_sexo ds
	      ON   per.id_sexo = ds.id_sexo
	 LEFT JOIN dwi.dim_paises dp
	      ON   per.id_pais_origen = dp.id_pais
	 LEFT JOIN dwi.dim_ciudad dc
	      ON   per.id_ciudad = dc.id_ciudad
	 LEFT JOIN dwi.dim_programa_academico dpa
	      ON   est.id_programa_academico = dpa.id_programa_academico
WHERE dpa.id_unidad_academica in (16,34)
      AND per.id_vigencia = 1
)
--insert into [dwi].[MCP_CATALOGO_CUBOS](NOMBRE_OWNER,NOMBRE_TABLA,COMENTARIO,FLG_SA)
--values('dwi','cubo_publicaciones_vincula','Cubo de datos para VINCULA UC',0)

--select *
--from  [dwi].[MCP_CATALOGO_CUBOS]

--update [dwi].[MCP_CATALOGO_CUBOS]
--set
--   FLG_SA = 0
--where ID_CUBO in (11,12)

--select *
--from dwi.cubo_estudiantes_educacion
--where rut in (8546683,
--11479010,
--12630837,
--19840674)
--select *
----from dwi.MCP_CATALOGO_CUBOS

--select *
--from dwi.ft_persona
where rut = 8546683
-----------------------------------------------------------------------------------------------------------------------------------------------------------
--carreras

CREATE VIEW [dwi].[cubo_carrera_eduacacion] AS

with result AS (
select distinct 
       fce.id_inscripcion, 
       fce.id_estado_academico,
       fce.rut, 
	   fce.periodo_academico, 
	   fce.periodo_academico_admision, 
	   fce.calificacion, 
	   fce.creditos, 
	   fce.desc_programa_academico,
	   fce.cuenta_en_ppa,
	   dua.descripcion_unidad AS unidad_academica,
	   dtga.tipo_grado_academico
from dwi.ft_curriculum_estudiante  fce
     left join dwi.dim_programa_academico dpa
	      on   fce.id_programa_academico = dpa.id_programa_academico
	 inner join dwi.dim_tipo_grado_academico dtga
	       on   dpa.id_tipo_grado_academico = dtga.id_tipo_grado_academico
	 inner join dwi.dim_unidad_academica dua
	       on   dpa.id_unidad_academica = dua.id_unidad_academica
     --inner join dwi.dim_estado_academico dea
	    --   on   fce.id_estado_academico = dea.id_estado_academico
where dpa.id_unidad_academica in (16,34)
)
, carreras AS (
SELECT res.*, ft.id_tipo_admision
FROM result res
     inner join dwi.ft_estudiante ft
	      on   res.id_inscripcion = ft.id_inscripcion
)

, OWO AS
(
select *, case
                      when calificacion IS NULL THEN  0
					  ELSE calificacion
				  END AS calificacion_1,
				  case
                      when calificacion IS NULL THEN  NULL
					  ELSE creditos
				  END AS creditos_1,
				  case
                      when cuenta_en_ppa IS NULL THEN  1
					  ELSE cuenta_en_ppa
				  END AS cuenta_en_ppa_1
		from  carreras
)
, UWU AS
(
select id_inscripcion, rut, periodo_academico, ROUND(IIF(sum(creditos_1) = 0, 0, sum(calificacion_1 * creditos_1) / sum(creditos_1)), 2) AS PPS, IIF(SUM(creditos_1) = 0, NULL, SUM(creditos_1)) AS creditos, id_estado_academico
  from OWO
  where 1=1
  --and rut = 19288329
  and cuenta_en_ppa_1 = 1 
  --AND calificacion IS NOT NULL
  group by id_inscripcion, rut, periodo_academico, id_estado_academico
)
, uwu2 as(
select *, SUM(SUM(PPS)) OVER (partition by id_inscripcion ORDER BY id_inscripcion, periodo_academico) AS lewe ,
          SUM(SUM(PPS*creditos)) OVER (partition by id_inscripcion ORDER BY id_inscripcion, periodo_academico) AS acumulado, 
          SUM(SUM(creditos)) OVER (partition by id_inscripcion ORDER BY id_inscripcion, periodo_academico) AS creditos_acu
FROM UWU
GROUP BY id_inscripcion, rut, periodo_academico, PPS, creditos,id_estado_academico
)
, ppa AS (
select id_inscripcion, periodo_academico, ROUND(acumulado/creditos_acu,2) as ppa, id_estado_academico
from uwu2 d
)
, per_max AS (
select id_inscripcion, MAX(periodo_academico) AS periodo_academico
from ppa
group by id_inscripcion
)
, ppa_max AS (
select ppa.*
from per_max per
     inner join ppa ppa
	       on   per.id_inscripcion = ppa.id_inscripcion
		   and  per.periodo_academico = ppa.periodo_academico
	
)
SELECT DISTINCT
	 car.periodo_academico_admision, 
	 car.rut, 
	 m.id_estado_academico, 
	 car.unidad_academica, 
	 m.ppa, 
	 car.desc_programa_academico AS programa_academico, 
	 car.id_tipo_admision,
	 car.tipo_grado_academico
from ppa_max m
     INNER JOIN carreras car
	       on   m.id_inscripcion = car.id_inscripcion
GO


------------------------------------------------------------------------------------------------------------------------------------------------------

--antecedentes academicos/colegio
SELECT DISTINCT rut, inst.desc_institucion_educacion_media, dt.desc_tipo_finaciamiento, dc.comuna
FROM dwi.ft_estudiante est
     inner join dwi.dim_institucion_educacion_media inst
	      on   est.id_institucion_educacion_media = inst.id_institucion_educacion_media
	 inner join dwi.dim_comuna dc
	       on   inst.id_comuna = dc.id_comuna
	 INNER JOIN dwi.dim_tipo_financiamiento_institucion_media dt
	       on   inst.tipo_financiamiento = dt.id_tipo_financiamiento
	 inner join dwi.dim_programa_academico dpa
	       on   est.id_programa_academico = dpa.id_programa_academico
WHERE dpa.id_unidad_academica in (16,34) AND est.id_institucion_educacion_media is not null

---------------------------------------------------------------------------------------------------------------------


--cursos

select DISTINCT dc.desc_curso, dc.creditos, du.descripcion_unidad
from dwi.dim_curso dc
	 left join dwi.dim_unidad_academica du
	      on   dc.id_unidad_academica = du.id_unidad_academica
where dc.id_unidad_academica in (16,34)


--SELECT * FROM NORMALIZADO_PEOPLE_SOFT.RETIREE
--select distinct tipo_financiamiento
--from dwi.dim_institucion_educacion_media



-----------------------------------------------------------------------------------------------------------------------------------------------------------

--carga_academica

with cur AS (

select distinct 
       fce.id_inscripcion, 
       fce.id_estado_academico,
       fce.rut, 
	   fce.periodo_academico, 
	   fce.periodo_academico_admision, 
	   fce.calificacion, 
	   fce.id_seccion,
	   fce.creditos, 
	   fce.desc_programa_academico,
	   fce.cuenta_en_ppa,
	   dpa.id_unidad_academica
from dwi.ft_curriculum_estudiante  fce
     left join dwi.dim_programa_academico dpa
	      on   fce.id_programa_academico = dpa.id_programa_academico
where dpa.id_unidad_academica in (16,34)
)


, OWO AS
(
select *, case
                      when calificacion IS NULL THEN  0
					  ELSE calificacion
				  END AS calificacion_1,
				  case
                      when calificacion IS NULL THEN  NULL
					  ELSE creditos
				  END AS creditos_1,
				  case
                      when cuenta_en_ppa IS NULL THEN  1
					  ELSE cuenta_en_ppa
				  END AS cuenta_en_ppa_1
		from  cur
)
, UWU AS
(
select id_inscripcion, rut, periodo_academico, ROUND(IIF(sum(creditos_1) = 0, 0, sum(calificacion_1 * creditos_1) / sum(creditos_1)), 2) AS PPS, IIF(SUM(creditos_1) = 0, NULL, SUM(creditos_1)) AS creditos, id_estado_academico
  from OWO
  where 1=1
  --and rut = 19288329
  and cuenta_en_ppa_1 = 1 
  --AND calificacion IS NOT NULL
  group by id_inscripcion, rut, periodo_academico, id_estado_academico

)
, per_max AS (
select id_inscripcion, periodo_academico, PPS, id_estado_academico
from UWU d
)
, tete AS
(
select c.rut,
       pm.periodo_academico,
	   LEFT(fc.id_curso,3) AS materia,
	   RIGHT(fc.id_curso,4) AS numero_curso,
	   fc.numero_seccion,
	   dc.desc_curso AS nombre_curso,
	   dc.creditos,
	   c.calificacion,
	   pm.PPS
from per_max pm
     inner join cur c
	       on   pm.id_inscripcion = c.id_inscripcion
		   and  pm.periodo_academico = c.periodo_academico
	 inner join dwi.ft_curso fc
	       on   c.id_seccion = fc.id_seccion_banner
	 inner join dwi.dim_curso dc
	       on   fc.id_curso = dc.id_curso
)
select distinct *
from tete

--programacion_academica 

with programacion_academica AS (
select distinct
       fp.rut,
       mp.dv,
       fp.nombres,
	   fp.apellido_paterno,
	   fp.apellido_materno,
	   fp.email_uc,
	   --fc.is_principal AS principal,
	   CASE
	       WHEN RIGHT(periodo,2) = 21 THEN CONCAT(LEFT(periodo,4),'-',1) 
		   WHEN RIGHT(periodo,2) = 22 THEN CONCAT(LEFT(periodo,4),'-',2) 
		   WHEN RIGHT(periodo,2) = 23 THEN CONCAT(LEFT(periodo,4),'-',2)
		   ELSE NULL
	   END AS periodo,
	   --unidad_academica,
	   fc.nrc,
	   LEFT(dc.id_curso,3) AS materia, 
	   RIGHT(dc.id_curso,4) AS numero_curso, 
	   numero_seccion,
	   dc.desc_curso AS nombre_curso,
	   dc.creditos,
	   dca.desc_campus AS campus,
	   fc.metodo_educacional,
	   fc.metodo_calificacion,
	   fc.is_droppable AS retirable,
	   fc.vacantes_ofrecidas

from dwi.ft_curso fc
     INNER JOIN dwi.ft_curriculum_estudiante fce
	       ON   fc.id_seccion_banner = fce.id_seccion
     INNER JOIN dwi.dim_curso dc
	       ON   fc.id_curso = dc.id_curso
	 INNER JOIN dwi.ft_persona fp
	       ON   fc.rut = fp.rut
	 INNER JOIN dwi.mdiuc_persona mp
	       ON   fc.rut = mp.rut
	 INNER JOIN dwi.dim_docentes dd
	       ON   fc.rut = dd.rut
	 LEFT JOIN dwi.dicc_campus dca
	       ON   fc.id_campus = dca.id_banner
WHERE fc.rut <> 1 AND dd.id_unidad_academica in (16,34)
)

select distinct *
from programacion_academica 

-----------------------------------------------------------------------
--programa_academico

select distinct dua.descripcion_unidad AS unidad_academica, dpa.desc_programa_academico AS programa_academico
from dwi.dim_programa_academico dpa
     inner join dwi.dim_unidad_academica dua
	      on   dpa.id_unidad_academica = dua.id_unidad_academica


---------------------------------------------------------------------------
--unidad academica


select distinct descripcion_unidad AS unidad_academica, facultad
from  dwi.dim_unidad_academica

CREATE VIEW [dwi].[cubo_unidad_facultad_cddoc] AS (
 select distinct desc_programa_academico AS programa_academico, dua.descripcion_unidad AS unidad_academica, dua.facultad
 from dwi.dim_programa_academico dpa
 INNER JOIN dwi.dim_unidad_academica dua
       ON   dpa.id_unidad_academica = dua.id_unidad_academica
 where id_programa_academico in (SELECT DISTINCT id_programa_academico
                                 FROM dwi.ft_curriculum_estudiante)
)

select *
from dwi.dim_programa_academico
where desc_programa_academico like '%Antropología-%'

select *
from (
select id_programa_academico, max(periodo_academico) as uwu
from dwi.ft_curriculum_estudiante

group by id_programa_academico) sd
where id_programa_academico in (910401,
910199,
910101)
--920199,
--920401,
--920101)

select *
from dwi.dim_programa_academico
where id_programa_academico in (920101,
920199,
920401)

select distinct id_programa_academico, periodo_academico
from dwi.ft_curriculum_estudiante
where id_programa_academico = 910400   in (910400,
920400)
group by id_programa_academico



select *
from dwi.

INSERT INTO [dwi].[MCP_CATALOGO_CUBOS](NOMBRE_OWNER, NOMBRE_TABLA,COMENTARIO,FLG_SA)
VALUES ('dwi','

','CUBO de datos para CDDOC',1)
select *
from dwi.MCP_CATALOGO_CUBOS



select *
from dwi.MCP_CATALOGO_CUBOS


select *
from dwi.cubo_persona_vincula

select *
from dwi.persona_vincula


select *
from [dwi].[MCP_CATALOGO_CUBOS]

insert into [dwi].[MCP_CATALOGO_CUBOS](NOMBRE_OWNER,NOMBRE_TABLA,COMENTARIO,FLG_SA)
values ('dwi','cubo_carrera_educacion','CUBO de datos para EDUCACION',1)


select top 100 *
from dwi.Cubo_Contrato