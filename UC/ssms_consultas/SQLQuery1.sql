with not_id as 
(
select distinct *
from (
SELECT id, [dc.information.autoruc] , a.value as value_1, a.ordinal as ordinal_1
FROM SIPA.EXPORT_SIPA  
cross apply STRING_SPLIT([dc.information.autoruc], '|',1) a

--where ordinal % 3 = 0 or ordinal % 4 = 0
) b
where value_1 <> ''

--where value_1 like '%S/I%'-- or value like '%||%' 

)

--, orcid_u as (
select distinct *
from (
SELECT id, [dc.information.autoruc] , value as value_2, ordinal as ordinal_2, ordinal_1
FROM (SELECT * FROM not_id WHERE value_1 not like '%S/I%' ) a
cross apply STRING_SPLIT(value_1, ';',1)
where ordinal % 3 = 0 or ordinal % 4 = 0
) a
--where value_2 not like '%S/I%'
order by id, ordinal_1

)

--,orcid_yes as (

select distinct *
from orcid_u
cross apply STRING_SPLIT(value_1, '|',1)
--where ordinal % 3 = 0 or ordinal % 4 = 0) a
order by id

)

,orcid as (

select *
FROM orcid_yes
WHERE ordinal_1 = 3 and value_1 like '%0-%'

)

, cod_pers as (

select *, trim(value) as value_2, ordinal as ordinal_2
FROM (
select *
from orcid_yes
where ordinal_1 % 4 = 0) A
cross apply STRING_SPLIT(value_1, '|',1)
WHERE value not like '%a%' AND
      value not like '%A%' AND 
	  value not like '%e%' AND 
      value not like '%E%' AND
	  value not like '%i%' AND 
      value not like '%I%' AND 
	  value not like '%o%' AND 
      value not like '%O%' AND 
	  value not like '%u%' AND 
      value not like '%U%' AND 
	  value not like '%-%'
)

select *
from cod_pers
where ordinal_2 not like '%2%'
order by id