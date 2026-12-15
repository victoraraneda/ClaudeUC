

with owo as
(

	 select id_inscripcion, max(periodo_academico) as periodo_academico
	 from dwi.ft_curriculum_estudiante
	 group by id_inscripcion
)

, uwu as (
select distinct  o.id_inscripcion, o.periodo_academico, id_estado_academico
from dwi.ft_curriculum_estudiante cur
     right join owo o
	 on cur.id_inscripcion = o.id_inscripcion
	 and cur.periodo_academico = o.periodo_academico
) 
, prog_aca as(
	select distinct prg_aca.id_programa_academico, prg_aca.desc_programa_academico, prg_aca.id_unidad_academica, grad.cod_tipo_grado_academico_banner, grad.id_tipo_grado_academico, grad.id_nivel_academico--, nivel.desc_nivel_academico
	from dwi.dicc_programa_academico prg_aca
	left join dwi.dicc_tipo_grado_academico grad
	on prg_aca.cod_tipo_grado_academico_banner = grad.cod_tipo_grado_academico_banner
	--left join dwi.dim_nivel_academico nivel
	--on grad.id_nivel_academico = nivel.id_nivel_academico
)
, ft_est as
(
 select distinct 
        id_inscripcion,
        rut,
        periodo_academico_admision,
		id_programa_academico
from    dwi.ft_estudiante

)
--, tete as(
select  est.id_inscripcion ,est.rut, 
                per.nombres,
                per.apellido_paterno, 
				per.apellido_materno, 
				est.periodo_academico_admision,
				est.id_programa_academico,
				prg_aca.id_tipo_grado_academico,
				--prg_aca.desc_nivel_academico,
				per.email_uc, 
				uni_aca.descripcion_unidad, 
				uni_aca.facultad, 
				prg_aca.desc_programa_academico, 
				grad.tipo_grado_academico,
				cur.periodo_academico,
				cur.id_estado_academico
from ft_est est
inner join uwu cur
     on   est.id_inscripcion = cur.id_inscripcion
left join dwi.ft_persona per
     on   est.rut = per.rut
left join prog_aca prg_aca
     on   est.id_programa_academico = prg_aca.id_programa_academico
left join dwi.dim_unidad_academica uni_aca
     on   prg_aca.id_unidad_academica = uni_aca.id_unidad_academica
left join dwi.dim_tipo_grado_academico grad
     on   prg_aca.id_tipo_grado_academico = grad.id_tipo_grado_academico
	 
	 