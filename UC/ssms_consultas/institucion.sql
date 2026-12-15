--listas de fuentes con tablas con institucion

select top 10 *
from rai.institucion

select *
from saturn.stvsbgi

select top 10 *
from tablas_separadas.Institucion

select top 10 *
from histacademico.institucion_investig













with banner_nombre_1 as

(
select stvsbgi_desc, nombre_1
from saturn.stvsbgi banner

     left join tablas_separadas.Institucion ts
	 on   banner.stvsbgi_desc = nombre_1
where nombre_1 is not null

)

, banner_nombre_2 as (


select stvsbgi_desc, banner.nombre_1, nombre_2
from banner_nombre_1 banner
     left join tablas_separadas.Institucion ts
	 on  banner.stvsbgi_desc = nombre_2
where nombre_2 is not null
      or banner.nombre_1 is not null

)
, banner_nombre_3 as (

select stvsbgi_desc, banner.nombre_1, banner.nombre_2, nombre_3
from banner_nombre_2 banner
     left join tablas_separadas.Institucion ts
	 on  banner.stvsbgi_desc = nombre_3
where nombre_3 is not null
      or banner.nombre_2 is not null
      or banner.nombre_1 is not null

)

, banner_nombre_4 as (

select stvsbgi_desc, banner.nombre_1, banner.nombre_2, banner.nombre_3, nombre_4
from banner_nombre_3 banner
     left join tablas_separadas.Institucion ts
	 on  banner.stvsbgi_desc = nombre_4
where nombre_4 is not null
      or banner.nombre_3 is not null
      or banner.nombre_2 is not null
      or banner.nombre_1 is not null

)
, banner_nombre_5 as (

select stvsbgi_desc, banner.nombre_1, banner.nombre_2, banner.nombre_3, banner.nombre_4, nombre_5
from banner_nombre_4 banner
     left join tablas_separadas.Institucion ts
	 on  banner.stvsbgi_desc = nombre_5
where nombre_5 is not null
      or banner.nombre_4 is not null
      or banner.nombre_3 is not null
      or banner.nombre_2 is not null     
      or banner.nombre_1 is not null

)
, banner_nombre_6 as (

select stvsbgi_desc, banner.nombre_1, banner.nombre_2, banner.nombre_3, banner.nombre_4, banner.nombre_5, nombre_6
from banner_nombre_5 banner
     left join tablas_separadas.Institucion ts
	 on  banner.stvsbgi_desc = nombre_6
where nombre_6 is not null
      or banner.nombre_5 is not null
      or banner.nombre_4 is not null
      or banner.nombre_3 is not null
      or banner.nombre_2 is not null     
      or banner.nombre_1 is not null

)
--, banner_nombre_6 as (

select stvsbgi_desc, banner.nombre_1, banner.nombre_2, banner.nombre_3, banner.nombre_4, banner.nombre_5, banner.nombre_6, nombre_7
from banner_nombre_6 banner
     left join tablas_separadas.Institucion ts
	 on  banner.stvsbgi_desc = nombre_7
where nombre_7 is null
      or banner.nombre_6 is not null
      or banner.nombre_5 is not null
      or banner.nombre_4 is not null
      or banner.nombre_3 is not null
      or banner.nombre_2 is not null     
      or banner.nombre_1 is not null

