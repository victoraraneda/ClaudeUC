/****** Object:  View [dwi].[cubo_contrato_ciencias_2030]    Script Date: 11-11-2025 16:47:30 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO




CREATE view [dwi].[cubo_contrato_ciencias_2030] as 
with academicos as (
select rut from dwi.ft_decreto dct
left join dwi.dicc_unidad_academica dua
     on   dct.id_unidad_academica = dua.cus_uni_aca_id
where dct.id_estado_solicitud_decreto = 4
and dua.id_unidad_academica in (3,23,2,8,12,11,6,10)
group by rut)
,maximo_contrato as (
select 
con.*
from
dwi.ft_contrato_ano con
join academicos aca 
on con.rut = aca.rut
)
select distinct
mco.rut,
case 
	when fca.vigencia = '1' then 'Vigente'
	else 'No vigente'
end as vigencia,
fca.inicio_contrato as fecha_inicio_contrato,
case
	when fca.fin_contrato IS NULL then 'Indefinido'
	else cast(fca.fin_contrato as varchar)
end as fecha_fin_contrato,
fca.termino_contrato,
cast(fca.hora_de_trabajo as float) as hora_de_trabajo
from dwi.ft_contrato_ano fca
join maximo_contrato  mco
on fca.rut = mco.rut
--and fca.numero_modificacion = mco.maxima_modificacion

GO

