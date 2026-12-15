/****** Object:  View [dwi].[cubo_estudiantes_cddoc]    Script Date: 11-11-2025 16:55:39 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO


CREATE VIEW [dwi].[cubo_estudiantes_cddoc] as 

with owo as
(

	 select rut, periodo_academico_admision, id_programa_academico, max(periodo_academico) as periodo_academico
	 from dwi.ft_curriculum_estudiante
	 WHERE rut IS NOT NULL
	 group by rut, periodo_academico_admision, id_programa_academico
)

, uwu as (
select distinct  o.rut, o.periodo_academico_admision, o.id_programa_academico, o.periodo_academico, id_estado_academico
from dwi.ft_curriculum_estudiante cur
     inner join owo o
	 on cur.rut = o.rut
	 and cur.periodo_academico_admision = o.periodo_academico_admision
	 and cur.id_programa_academico = o.id_programa_academico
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
SELECT DISTINCT TOP (100) PERCENT
        rut,
        periodo_academico_admision,
		id_programa_academico
FROM    dwi.ft_estudiante
ORDER BY rut ASC

)
, tete as(
select  DISTINCT
                est.rut, 
                mdi.dv,
                per.nombres,
                per.apellido_paterno, 
				per.apellido_materno,
				uni_aca.id_unidad_academica,
				uni_aca.descripcion_unidad AS unidad_academica, 
				uni_aca.id_facultad,
				uni_aca.facultad, 
			    prg_aca.desc_programa_academico AS programa, 
				ds.sexo_descripcion AS sexo,
				per.email_uc,
				dea.estado_academico
				
				
				
				

from ft_est est
inner join uwu cur
     on   est.rut = cur.rut
	 and  est.periodo_academico_admision = cur.periodo_academico_admision
	 and  est.id_programa_academico = cur.id_programa_academico
left join dwi.ft_persona per
     on   est.rut = per.rut
LEFT join dwi.mdiuc_persona mdi
     on   per.rut = mdi.rut
LEFT JOIN dwi.dim_persona dp
     ON   per.rut = dp.rut
left join prog_aca prg_aca
     on   est.id_programa_academico = prg_aca.id_programa_academico
left join dwi.dim_unidad_academica uni_aca
     on   prg_aca.id_unidad_academica = uni_aca.id_unidad_academica
left join dwi.dim_tipo_grado_academico grad
     on   prg_aca.id_tipo_grado_academico = grad.id_tipo_grado_academico
left join dwi.dim_nacionalidad nac
     on   per.id_nacionalidad = nac.id_nacionalidad
left join dwi.dim_estado_academico dea
     on   cur.id_estado_academico = dea.id_estado_academico
left join dwi.dim_sexo ds
     on   ds.id_sexo = per.id_sexo
)

select TOP (99.99999999999999) PERCENT *
from tete
ORDER BY rut, programa ASC
GO

