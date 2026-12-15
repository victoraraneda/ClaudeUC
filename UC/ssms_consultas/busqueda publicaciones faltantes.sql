
select *
from dwi.dim_publicaciones

select *
from dwi.dim_relacion_persona_publicaciones

select *
from dwi.cubo_publicaciones_vincula
where ano_publicacion in (2020,2021,2022)


select *
from dwi.dim_persona
where apellido_materno like '%Hoces%'

select fe.*, dpa.desc_programa_academico 
from dwi.ft_estudiante fe
left join dwi.dim_programa_academico dpa
     on   fe.id_programa_academico = dpa.id_programa_academico

where rut = 15317249