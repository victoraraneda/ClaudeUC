/****** Object:  View [dwi].[cubo_decreto_acceso_academico_pa]    Script Date: 11-11-2025 16:49:20 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

create view [dwi].[cubo_decreto_acceso_academico_pa] as
with primaria as (
select 
rut,
numero_decreto,
fecha_inicio,
fecha_fin,
unidad_principal as unidad
from dwi.cubo_decreto_pa
where 
numero_decreto is not null),
secundaria as (
select 
sec.rut,
sec.numero_decreto,
sec.fecha_inicio,
sec.fecha_fin,
unidad_secundaria as unidad
from dwi.cubo_decreto_pa sec
where unidad_secundaria is not null
and numero_decreto is not null)
select * from primaria
union 
select * from secundaria


GO

