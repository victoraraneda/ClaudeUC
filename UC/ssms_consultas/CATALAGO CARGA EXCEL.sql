--revision de tablas cargadas en cargador de datos

-----------------------------------------------------------------------------------------------------------------------

--verificar existencia del schema 
select *
from sys.schemas
order by name

----------------------------------------------------------------------------------------------------------------------

/*
--crear schema para dev y prod
create schema --nombre schema
*/


--revision de tablas

select *
from MCP.MCP_CATALOGO
where ORIGEN_SISTEMA = 'FlatFile'

select *
from [MCP].[MCP_LOG_PROCESO_BULK]
------------------------------------------------------------------------------------------

--insertar tabla en mcp.catalogo
/*
insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'activ-grupal-cara', 'ACTIV_GRUPAL_CARA', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'activ-grupal-cdp', 'ACTIV_GRUPAL_CDP', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'activ-grupal-liderazgo', 'ACTIV_GRUPAL_LIDERAZGO', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'activ-individuales-programas', 'ACTIV_INDIVIDUALES_PROGRAMAS', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'asistentes-cara', 'ASISTENTES_CARA', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'asistentes-cdp', 'ASISTENTES_CDP', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'asistentes-liderazgo', 'ASISTENTES_LIDERAZGO', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'atenc-grupal', 'ATENC_GRUPAL', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'atenc-individual-dental', 'ATENC_INDIVIDUAL_DENTAL', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'atenc-individual-enfermeras', 'ATENC_INDIVIDUAL_ENFERMERAS', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'atenc-individual-psicologica', 'ATENC_INDIVIDUAL_PSICOLOGICA', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'intervenciones-comunitarias', 'INTERVENCIONES_COMUNITARIAS', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'proyectos-estudiantiles', 'PROYECTOS_ESTUDIANTILES', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'representacion-asistentes', 'REPRESENTACION_ASISTENTES', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'representacion-lideres', 'REPRESENTACION_LIDERES', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'rrss', 'RRSS', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'talleres-extraprogramaticos', 'TALLERES_EXTRAPROGRAMATICOS', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'talleres-general', 'TALLERES_GENERAL', '', 1, 1);

insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'talleres-participantes', 'TALLERES_PARTICIPANTES', '', 1, 1);
*/
--------------------------------------------------------------------------------------------


SELECT *
FROM [MCP].[MCP_CATALOGO] 
WHERE ORIGEN_SISTEMA= 'FlatFile'
AND NOMBRE_SISTEMA = 'CargadorExcel'
AND NOMBRE_OWNER = 'DAE'
ORDER BY ID_CATALOGO


insert into MCP.MCP_CATALOGO(ORIGEN_SISTEMA,NOMBRE_SISTEMA, NOMBRE_OWNER, NOMBRE_OWNER_HOM, NOMBRE_TABLA, NOMBRE_TABLA_HOM, DESC_TABLA, FLG_STAGE, FLG_ADL)
values('FlatFile', 'CargadorExcel', 'DAE', 'DAE', 'activ-grupal-cara', 'ACTIV_GRUPAL_CARA', '', 1, 1);

UPDATE MCP.MCP_FECHA_PROCESO
SET
      FCH_PROX_ACTUALIZACION_STG = '2023-02-28' --Fecha del día que hacemos la carga
	 ,FCH_PROX_ACTUALIZACION_ADL = '2023-02-28' --Fecha del día que hacemos la carga
WHERE ID_CATALOGO = 3055

select *
from MCP.MCP_FECHA_PROCESO
WHERE ID_CATALOGO = 2969 in (2985,
2986,
2987,
2988,
2989,
2990,
2991,
2992,
2993,
2994,
2995,
2996,
2997,
2998,
2999,
3000,
3001,
3002,
3003)

--Actualizar fecha de proceso de la tabla en dev y prod
UPDATE MCP.MCP_FECHA_PROCESO
SET
      FCH_PROX_ACTUALIZACION_STG = '2022-02-23' --Fecha del día que hacemos la carga
	 ,FCH_PROX_ACTUALIZACION_ADL = '2022-02-23' --Fecha del día que hacemos la carga
WHERE ID_CATALOGO in  (2969,
2983,
2984,
2985,
2986,
2987,
2988,
2989,
2990,
2991,
2992,
2993,
2994,
2995,
2996,
2997,
2998,
2999,
3000,
3001,
3002,
3003)  --id_catalogo de mcp_catalogo



