/****** Object:  View [dwi].[cubo_estudiantes_agronomia]    Script Date: 11-11-2025 16:55:13 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO


CREATE VIEW [dwi].[cubo_estudiantes_agronomia] as
with max_agro as(
select distinct
ft.rut,
mp.nombres,
mp.apellido_paterno,
mp.apellido_materno,
mp.email_uc,
ft.periodo_academico,
ft.id_programa_academico,
ft.desc_programa_academico,
dea.estado_academico,
ft.id_estado_academico,
LEFT(ft.periodo_academico_admision,
        4) AS ano_admision,
        LEFT(ft.periodo_academico,
        4) AS ano_termino,
ROW_NUMBER() OVER (PARTITION BY ft.rut ORDER BY ft.periodo_academico DESC) AS rn
from dwi.ft_curriculum_estudiante ft
join dwi.dicc_programa_academico dprog
on ft.id_programa_academico = dprog.id_programa_academico
join dwi.dim_unidad_academica dua
on dua.id_unidad_academica = dprog.id_unidad_academica
join dwi.ft_persona mp
on mp.rut = ft.rut
JOIN dwi.dim_estado_academico dea
     ON   ft.id_estado_academico = dea.id_estado_academico
where dua.id_facultad = 'F_1' and ft.rut is not null)
select 
mxa.rut,
mxa.nombres,
mxa.apellido_paterno,
mxa.apellido_materno,
mxa.email_uc,
mxa.id_programa_academico,
mxa.desc_programa_academico programa,
mxa.ano_admision,
mxa.ano_termino,
mxa.estado_academico,
CASE
	when mxa.id_estado_academico in (
	'EGRESADO',
	'AVG',
	'AVG2',
	'TERMPLANCOMUN',
	'AVT',
	'VIGENTEGRESADO') then 'Egresado'
	when mxa.id_estado_academico in (
	'INPROGRESS',
	'SUSPESTUDIOS',
	'SUSPSALUD',
	'SUSPFUERZMAYOR',
	'SUSPESTCOMPERMA') then 'Estudiante'
	when mxa.id_estado_academico in (
	'RENUNCIADO',
	'ABANDONA',
	'ELIMINADO',
	'ANULESTUDIOS',
	'NOVIGDECRETO',
	'SUSPDISCIPL',
	'NOVIGCOMPERMA',
	'RENUNCIACOMPERM',
	'SUSPSANCACADEM') then 'No ingresa'
	when  mxa.id_estado_academico = 'TITULADO' then 'Titulado'
	else mxa.estado_academico
END estado_reqlut
from max_agro mxa
WHERE mxa.rn = 1;
GO

