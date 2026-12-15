select top 100 *
from VRI.Proyectos


select top 100*
from VRI_CENTRO_PROYECTO.Proyectos

select distinct top 100 *
from VRI.[Áreas OCDE]

select top 100 *
from VRI.Disciplinas

select top 100 *
from VRI.Instrumentos

select top 100 *
from VRI.Concursos

SELECT top 100 *
from VRI.Centros

select top 100 *
from VRI.Organizaciones

select top 100 *
from VRI.Programas

select top 100 *
from VRI.Instrumentos

select top 100 *
from VRI.Proyectos

select distinct [DISCIPLINA OCDE] --top 100 *
from VRI.Proyectos

SELECT distinct */*CASE 
                                     WHEN b.[dc.type] IS NULL THEN b.[dc.type[]]]
									 ELSE b.[dc.type]
							     END tipo*/
from SIPA.EXPORT_SIPA b
where id not like '%Previous%' and id not like '%,Artículo%' and id not like '%. Resonancias%'
      and id not like '%Epl%' and id not like '%España:%'
	  and id not like '%Horizonte%' and id not like '%In: Transparencia%'
	  and id not like '%(en prensa).%' and id not like '%(Se trata de%'
	  and id not like '%Introduction for Scientists%' and id not like '%Keywords%'
	  and id not like '%Results: The results%' and id not like '%Sustainable%'
	  and id not like '%. Providence%' and id not like '%el Chile actual. Literatura Y Linguistica. 2018;(37):163-179."%'
	  and id not like '%Los autores de la muestra son el profesor ARQ UC%' and id not like '%This article%'
order by id desc

arte
Acciones de arte
artística
Creación artística
Crítica de exposición de arte
Crítica de grabación
Crítica de partitura musical
Dibujo
Fotografía
Exposición
Obra de danza
Obra de teatro
Organización músical
Presentación cinematográfica
Presentación de teatro
Presentación musical
Producción de artesanía
Producción musical
Proyecto de arte
Reseña
Taller de artesanía
Taller de pintura
Videograbación

select *
from SIPA.EXPORT_SIPA
order by id desc
where [dc.type] like '%126154||220257%'
or    [dc.type[]]] like '%126154||220257%'

select *
from dwi.dim_persona


select CASE 
                                     WHEN b.[dc.subject.dewey[]]] IS NULL THEN b.[dc.subject.dewey[es_ES]]]
									 ELSE b.[dc.subject.dewey[]]]
							     END tematica

	  , CASE 
                                     WHEN b.[dc.date.issued] IS NULL THEN b.[dc.date.issued[]]]
									 ELSE b.[dc.date.issued]
							     END fecha_publicacion
	  , CASE 
                                     WHEN b.[dc.type] IS NULL THEN b.[dc.type[]]]
									 ELSE b.[dc.type]
							     END tipo
	  , CASE 
                                     WHEN b.[sipa.index] IS NULL THEN b.[sipa.index[]]]
									 ELSE b.[sipa.index]
							     END indexacion
	  , CASE 
                                     WHEN b.[dc.identifier.doi] IS NULL THEN b.[dc.identifier.doi[]]]
									 ELSE b.[dc.identifier.doi]
							     END doi
	  , CASE 
                                     WHEN b.[dc.volumen] IS NULL THEN b.[dc.volumen[]]]
									 ELSE b.[dc.volumen]
							     END volumen
	  , CASE 
                                     WHEN b.[dc.pagina.inicio] IS NULL THEN b.[dc.pagina.inicio[]]]
									 ELSE b.[dc.pagina.inicio]
							     END pagina_inicio
	  , CASE 
                                     WHEN b.[dc.pagina.final] IS NULL THEN b.[dc.pagina.final[]]]
									 ELSE b.[dc.pagina.final]
							     END pagina_final
from SIPA.EXPORT_SIPA b




---------------------------------------------------------------------------------
select distinct  CASE 
                                     WHEN b.[dc.subject.dewey[]]] IS NULL THEN b.[dc.subject.dewey[es_ES]]]
									 ELSE b.[dc.subject.dewey[]]]
							     END tematica
from SIPA.EXPORT_SIPA b


---------------------------------------------------------------------------------

select distinct  	   CASE 
                                     WHEN b.[sipa.index] IS NULL THEN b.[sipa.index[]]]
									 ELSE b.[sipa.index]
							     END indexacion
from SIPA.EXPORT_SIPA b



---------------------------------------------------------------------------------
--listra transversal!!!!!!!!!! 17/16
--index y revista transversal!!!!!!
select distinct  	   CASE 
                                     WHEN b.[dc.type] IS NULL THEN b.[dc.type[]]]
									 ELSE b.[dc.type]
							     END tipo
from SIPA.EXPORT_SIPA b



---------------------------------------------------------------------------------

select distinct  	   CASE 
                                     WHEN b.[dc.identifier.doi] IS NULL THEN b.[dc.identifier.doi[]]]
									 ELSE b.[dc.identifier.doi]
							     END doi
from SIPA.EXPORT_SIPA b


select id, [dc.title], [dc.title[]]], [dc.subject.dewey],[dc.subject.dewey[]]], [dc.subject.dewey[es_ES]]]
from SIPA.EXPORT_SIPA
where [dc.subject.dewey[]]] is not null or [dc.subject.dewey] is not null or [dc.subject.dewey[es_ES]]] is not null



select distinct  	   CASE 
                                     WHEN b.[dc.revista] IS NULL THEN case when b.[dc.revista[]]] IS NULL THEN b.[dc.revista[es_ES]]]
									                                       ELSE b.[dc.revista[]]]
																		   end
									 ELSE b.[dc.revista]
							     END revista
from SIPA.EXPORT_SIPA b



--

select distinct CASE 
                                     WHEN b.[dc.language.iso] IS NULL THEN b.[dc.language.iso[]]]
									 ELSE b.[dc.language.iso]
							     END idioma

								 from SIPA.EXPORT_SIPA b


-------

select top 100 *
from dwi.cubo_academico_sipa