select distinct [dc.identifier.converisid]
from SIPA.export_sipa



select distinct [dc.identifier.doi] 
from SIPA.export_sipa

--23243


select distinct [dc.identifier.doi[]]]
from SIPA.export_sipa

--14710

select distinct [dc.identifier.eisbn]
from SIPA.export_sipa

--301

select distinct [dc.identifier.eisbn[]]]
from SIPA.export_sipa

--4



select distinct [dc.identifier.eissn]
from SIPA.export_sipa

--4717

select distinct [dc.identifier.eissn[]]]
from SIPA.export_sipa

--856

select distinct [dc.identifier.govdoc]
from SIPA.export_sipa

--54

select distinct [dc.identifier.govdoc[]]]
from SIPA.export_sipa

--146

select distinct [dc.identifier.isbn]
from SIPA.export_sipa

--4310

select distinct [dc.identifier.isbn[]]]
from SIPA.export_sipa

--39

select distinct [dc.identifier.pubmedid]
from SIPA.export_sipa

--11996

select distinct [dc.identifier.pubmedid[]]]
from SIPA.export_sipa

--21

select distinct [dc.identifier.scieloid[]]]
from SIPA.export_sipa

--70

select distinct [dc.identifier.scopusid]
from SIPA.export_sipa

--12730

select distinct [dc.identifier.scopusid[]]]
from SIPA.export_sipa

--1439

select distinct [dc.identifier.uri]
from SIPA.export_sipa

--100.784

select distinct [dc.identifier.uri[]]]
from SIPA.export_sipa

--14800

select distinct [dc.identifier.wosid]
from SIPA.export_sipa

--39597

select distinct [dc.identifier.wosid[]]]
from SIPA.export_sipa

--1414

total 101072


select distinct [dc.identifier.issn]
from SIPA.export_sipa

--9578

select distinct [dc.identifier.issn[]]]
from SIPA.export_sipa

--5753


select id, [sipa.validacionbiblio], [sipa.validacionbiblio[]]], [sipa.validacionsipa], [sipa.validacionsipa[]]]
from SIPA.export_sipa
where  [sipa.validacionsipa] is null and [sipa.validacionbiblio] is null and [sipa.validacionbiblio[]]]is null and [sipa.validacionsipa]is null and [sipa.validacionsipa[]]] is null 




select id, COUNT(id)
from(
select *
from(
SELECT id, [sipa.codpersvinculados], value as cod_pers 
FROM SIPA.export_sipa 
    CROSS APPLY STRING_SPLIT([sipa.codpersvinculados], '|')) a  
where cod_pers <> '') b
group by id
having COUNT(id)>10



select distinct [dc.format.extent]
from SIPA.export_sipa 


select *
from dwi.dicc_unidad_academica
/*---------------------------------------------personas----------------------------------------------*/
with SIPA AS
(
SELECT *
from SIPA.export_sipa sipa
)

, cod_cod_1 as(
select *
from(
SELECT id, [sipa.codpersvinculados], T.value as cod_pers_1, C.VALUE AS cod_pers_2
FROM SIPA
    OUTER APPLY STRING_SPLIT([sipa.codpersvinculados], '|')T
	OUTER APPLY STRING_SPLIT([sipa.codpersvinculados[]]], '|')C) a  
--where cod_pers_1 <> '' or cod_pers_2 <> ''
--where id = '137f8ec4-b42f-45d6-bb88-6ae966fb33b7'
)
, cod_cod as (
SELECT a.*, [dc.zcode.1], [dc.zcode.1[]]], [dc.zcode.2], [dc.zcode.2[]]], [dc.zcode.3], [dc.zcode.3[]]], [dc.zcode.4], [dc.zcode.4[]]], [dc.zcode.5], [dc.zcode.5[]]],
            [dc.zcode.6], [dc.zcode.6[]]], [dc.zcode.7], [dc.zcode.7[]]], [dc.zcode.8], [dc.zcode.8[]]], [dc.zcode.9], [dc.zcode.9[]]], [dc.zcode.10], [dc.zcode.10[]]]
from cod_cod_1 a
     left join SIPA b
	 on a.id = b.id
)
, cod_pers as(

select *
from (select distinct id, case 
                              when cod_pers_1 is null then cod_pers_2
                              else cod_pers_1
				          end as cod_pers						  
from cod_cod ) a
where cod_pers <> ''
)
, cod_comp as(
SELECT a.*, case
              when cod_pers = [dc.zcode.1] OR cod_pers = [dc.zcode.1[]]] THEN 1
			  when cod_pers = [dc.zcode.2] OR cod_pers = [dc.zcode.2[]]] THEN 2
			  when cod_pers = [dc.zcode.3] OR cod_pers = [dc.zcode.3[]]] THEN 3
			  when cod_pers = [dc.zcode.4] OR cod_pers = [dc.zcode.4[]]] THEN 4
			  when cod_pers = [dc.zcode.5] OR cod_pers = [dc.zcode.5[]]] THEN 5
			  when cod_pers = [dc.zcode.6] OR cod_pers = [dc.zcode.6[]]] THEN 6
			  when cod_pers = [dc.zcode.7] OR cod_pers = [dc.zcode.7[]]] THEN 7
			  when cod_pers = [dc.zcode.8] OR cod_pers = [dc.zcode.8[]]] THEN 8
			  when cod_pers = [dc.zcode.9] OR cod_pers = [dc.zcode.9[]]] THEN 9
			  when cod_pers = [dc.zcode.10] OR cod_pers = [dc.zcode.10[]]] THEN 10
			  ELSE 11
		  END AS relv
FROM cod_pers a
     left join cod_cod b
	      on   a.id = b.id
)
--, sipa_sipa as (
select distinct a.id, a.cod_pers, a.relv
from cod_comp a
left join SIPA b
     on   a.id = b.id
)


--select *
--from SIPA.export_sipa
--where id not in (select id from cod_pers)
--publicaciones sin academicos uc
-----------------------------------------------------------------------------------------------------
--, uwu as (
select cp.*, sipa.[dc.identifier.UA[]]]
from sipa_sipa cp
left join SIPA.export_sipa sipa
on  cp.id = sipa.id
)
select *
from uwu
where [dc.identifier.UA[]]] is not null

--
select distinct [dc.date.issued], [dc.date.issued[]]]
from SIPA.export_sipa sipa
where [dc.contributor.other] is not null or [dc.contributor.other[]]] is not null
      and id not like '%Previous%' and id not like '%,Artículo%' and id not like '%. Resonancias%'
      and id not like '%Epl%' and id not like '%España:%'
	  and id not like '%Horizonte%' and id not like '%In: Transparencia%'
	  and id not like '%(en prensa).%' and id not like '%(Se trata de%'
	  and id not like '%Introduction for Scientists%' and id not like '%Keywords%'
	  and id not like '%Results: The results%' and id not like '%Sustainable%'
	  and id not like '%. Providence%'


--materia asociada
select distinct [dc.subject.dewey[]]], [dc.subject.dewey[es_ES]]], [dc.territorialidad]
from SIPA.export_sipa sipa
where [dc.contributor.other] is not null or [dc.contributor.other[]]] is not null
      and id not like '%Previous%' and id not like '%,Artículo%' and id not like '%. Resonancias%'
      and id not like '%Epl%' and id not like '%España:%'
	  and id not like '%Horizonte%' and id not like '%In: Transparencia%'
	  and id not like '%(en prensa).%' and id not like '%(Se trata de%'
	  and id not like '%Introduction for Scientists%' and id not like '%Keywords%'
	  and id not like '%Results: The results%' and id not like '%Sustainable%'
	  and id not like '%. Providence%'
--------------------------------------------------------------------------------------------------

WITH SIPA AS (
SELECT *
from SIPA.export_sipa sipa
--where id not like '%Previous%' and id not like '%,Artículo%' and id not like '%. Resonancias%'
--      and id not like '%Epl%' and id not like '%España:%'
--	  and id not like '%Horizonte%' and id not like '%In: Transparencia%'
--	  and id not like '%(en prensa).%' and id not like '%(Se trata de%'
--	  and id not like '%Introduction for Scientists%' and id not like '%Keywords%'
--	  and id not like '%Results: The results%' and id not like '%Sustainable%'
--	  and id not like '%. Providence%' and id not like '%el Chile actual. Literatura Y Linguistica. 2018;(37):163-179."%'
)

SELECT 
	  a.id
	  , CASE 
                                     WHEN b.[dc.title] IS NULL THEN COALESCE(b.[dc.title[]]], b.[dc.title[es_ES]]])
									 ELSE b.[dc.title]
							     END titulo
	  , CASE 
                                     WHEN b.[dc.title.alternative] IS NULL THEN COALESCE(b.[dc.title.alternative[]]], b.[dc.title.alternative[es_ES]]])
									 ELSE b.[dc.title.alternative]
							     END titulo_alternativo
	  , CASE 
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
                                     WHEN b.[dc.territorialidad] IS NULL THEN b.[dc.territorialidad[]]]
									 ELSE b.[dc.territorialidad]
							     END territorialidad
	  --, CASE 
   --                                  WHEN b.[dc.language.iso] IS NULL THEN b.[dc.language.iso[]]]
			--						 ELSE b.[dc.language.iso]
			--				     END idioma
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
from SIPA a
     LEFT JOIN SIPA.export_sipa b
	      ON   a.id = b.id

-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------



where sipa.[dc.identifier.UA[]]] in (
select distinct sipa.[dc.identifier.UA[]]]
from SIPA.export_sipa sipa
where sipa.[dc.identifier.UA[]]] is not null)

WITH SIPA AS (
SELECT *
from SIPA.export_sipa sipa
where id not like '%Previous%' and id not like '%,Artículo%' and id not like '%. Resonancias%'
      and id not like '%Epl%' and id not like '%España:%'
	  and id not like '%Horizonte%' and id not like '%In: Transparencia%'
	  and id not like '%(en prensa).%' and id not like '%(Se trata de%'
	  and id not like '%Introduction for Scientists%' and id not like '%Keywords%'
	  and id not like '%Results: The results%' and id not like '%Sustainable%'
	  and id not like '%. Providence%'
)

--select distinct [dc.relation.isformatof], [dc.relation.isformatof[]]]--, [sipa.otra.index], [sipa.otra.index[]]]
--from SIPA



--select distinct [dc.relation.ispartof], [dc.relation.ispartof[]]]--, [sipa.otra.index], [sipa.otra.index[]]]
--from SIPA





--idioma 
select distinct [dc.language.iso], [dc.language.iso[]]]
--, [sipa.otra.index], [sipa.otra.index[]]]
from SIPA.export_sipa



--indexacion
select distinct [sipa.index], [sipa.index[]]]
--, [sipa.otra.index], [sipa.otra.index[]]]
from SIPA.export_sipa


--doi
select distinct [dc.identifier.doi], [dc.identifier.doi[]]]
from SIPA.export_sipa

--titulo_alternativo
select distinct [dc.title.alternative], [dc.title.alternative[]]], [dc.title.alternative[es_ES]]]
from SIPA.export_sipa

--volumen
select distinct [dc.volumen], [dc.volumen[]]]
from SIPA.export_sipa

--pagina inicio
select distinct [dc.pagina.inicio], [dc.pagina.inicio[]]]
from SIPA.export_sipa


--pagina final
select distinct [dc.pagina.final], [dc.pagina.final[]]]
from SIPA.export_sipa

select distinct cod_idiom_people, nombre_idioma
from dwi.dicc_idioma

select distinct [dc.language.iso], [dc.language.iso[]]]
--, [sipa.otra.index], [sipa.otra.index[]]]
from SIPA.export_sipa

SELECT *
FROM dwi.dicc_idioma

with idiom as
(
SELECT DISTINCT CASE 
                                     WHEN b.[dc.language.iso] IS NULL THEN b.[dc.language.iso[]]]
									 ELSE b.[dc.language.iso]
							     END idioma
FROM SIPA.export_sipa b
)
select *
from idiom
order by idioma


SELECT *
from dwi.dim_publicaciones