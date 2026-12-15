

with planta_academica as (
select distinct cast(rut as int) as rut
from(
select distinct SUBSTRING(RUT_DV,0,LEN(RUT_DV)-1) as rut, RUT_DV
from PLA.PLANTA_ACADEMICA
where RUT_DV not like '%E%' and RUT_DV not like '%Y%' and RUT_DV not like '%F%') a

)

, cub_aca as (

select distinct aca.cod_pers, p.rut
from dwi.cubo_academico aca
left join dwi.dim_persona p
     on   aca.cod_pers = p.cod_pers

)


, comb as (

select distinct sip.rut
from cub_aca sip
inner join planta_academica pla
      on   sip.rut = pla.rut

)

select dp.cod_pers
from comb c
     left join dwi.dim_persona dp
	      on   c.rut = dp.rut






select distinct [dc.information.autoruc],[dc.information.autoruc[]]]
from SIPA.EXPORT_SIPA
where [dc.information.autoruc] like '%-%' or
      [dc.information.autoruc[]]] like '%-%'

with not_id as 
(

select distinct id
from (
SELECT id, [dc.information.autoruc] , value as value_1, ordinal as ordinal_1
FROM SIPA.EXPORT_SIPA  
cross apply STRING_SPLIT([dc.information.autoruc], ';',1)
where ordinal % 3 = 0 or ordinal % 4 = 0) a
where value_1 like '%S/I%'-- or value like '%||%' 

)

, orcid_yes as (
select distinct *
from (
SELECT id, [dc.information.autoruc] , value as value_1, ordinal as ordinal_1
FROM (SELECT * FROM SIPA.EXPORT_SIPA  where id not in (Select id FROM not_id)) a
cross apply STRING_SPLIT([dc.information.autoruc], ';',1)
where ordinal % 3 = 0 or ordinal % 4 = 0) a
--where value like '%0-%'

)

,orcid as (

select *
FROM orcid_yes
WHERE ordinal_1 = 3 and value_1 like '%0-%'

)

select *, value as value_2, ordinal as ordinal_2
FROM (
select *
from orcid_yes
where ordinal_1 % 4 = 0) A
cross apply STRING_SPLIT(value_1, '|',1)

select [dc.information.autoruc]
from SIPA.EXPORT_SIPA
where id = '5ee07af5-3166-4e1d-8bee-44034e9cd586'