SELECT *
FROM dwi.dim_tipo_curso_pa

SELECT *
FROM dwi.dim_nivel_formativo_pa

CREATE VIEW [dwi].[dim_institucion_pa] AS

SELECT DISTINCT codigo_institucion, nombre_oficial_institucion
FROM VRAI.instituciones_vrai

select *
from dwi.MCP_CATALOGO_CUBOS
where COMENTARIO like '%portacadem%'

--LISTA INSTITUCIONES
SELECT DISTINCT codigo_institucion, nombre_oficial_institucion
FROM VRAI.instituciones_vrai

--LISTA_UNIDAD_ACADEMICA
CREATE VIEW [dwi].[dim_unidad_academica_pa] AS
SELECT id_unidad_academica, descripcion_unidad AS unidad_academica
FROM dwi.dim_unidad_academica
where tipo = 'Académica'

--LISTA_ESCUELA
CREATE VIEW [dwi].[dim_escuela_pa] AS
SELECT id_unidad_academica AS id_escuela, descripcion_unidad AS escuela
FROM dwi.dim_unidad_academica
where descripcion_unidad like '%Escuela%'

-------------------------------------------------------------------------------------------------------
--LISTA_DEPARTAMENTo
SELECT *
FROM dwi.dim_unidad_academica
where descripcion_unidad like '%Departamento%'
-------------------------------------------------------------------------------------------------------

--LISTA_UNIDAD_ADMINISTRATIVA
CREATE VIEW [dwi].[dim_unidad_administrativa_pa] AS
SELECT id_unidad_academica AS id_unidad_administrativa, descripcion_unidad AS unidad_administrativa
FROM dwi.dim_unidad_academica
where tipo = 'Administrativa'

--lista tipo curatoria
SELECT *
FROM dwi.dim_tipo_curatoria_seleccion_obra_pa

--lista actividad perfeccionamiento
SELECT *
FROM dwi.dim_tipo_actividad_perfeccionamiento_pa

--lista tipo arte viva
SELECT *
FROM dwi.dim_tipo_arte_viva_pa

--
SELECT *
FROM dwi._pa

INSERT INTO [dwi].[MCP_CATALOGO_CUBOS] (NOMBRE_OWNER, NOMBRE_TABLA, COMENTARIO, FLG_SA,FCH_CREACION)
values ('dwi','dim_institucion_pa','CUBO de datos para portacadem',1,GETDATE()),
 ('dwi','dim_unidad_academica_pa','CUBO de datos para portacadem',1,GETDATE()),
 ('dwi','dim_escuela_pa','CUBO de datos para portacadem',1,GETDATE()),
 ('dwi','dim_unidad_administrativa_pa','CUBO de datos para portacadem',1,GETDATE())

 UPDATE [dwi].[MCP_CATALOGO_CUBOS]
 set 
     FLG_SA = 1
 where COMENTARIO like '%portacadem%'



 SELECT *
 FROM 


select *
from dwi.MCP_CATALOGO_CUBOS
where COMENTARIO like '%EDUCACION%'

SELECT *
FROM dwi.dim_tipo_decreto


select *
from MCP.MCP_CATALOGO
where NOMBRE_OWNER = 'REPOUC'

select *
from MCP.MCP_FECHA_PROCESO
where ID_CATALOGO in (3043,
3044,
3045)


SELECT *
FROM MCP.MCP_LOG_PROCESO_BULK
WHERE ID_CATALOGO in (3043,
3044,
3045)



UPDATE MCP.MCP_FECHA_PROCESO
SET 
    FCH_PROX_ACTUALIZACION_ADL = '1900-01-01',
	FCH_PROX_ACTUALIZACION_STG = '1900-01-01'
WHERE ID_CATALOGO in (3043,
3044,
3045)

SELECT *
FROM REPOUC.[EXPORT_REPO_TO_SCHOLARS-creacionArtisticas]

SELECT term_id, COUNT(1)
FROM dwi.dt_tbl_vw_respuestas
where respuesta_texto is not null
group by term_id
2021-1 693
2021-2 
2022-1 

SELECT DISTINCT *
FROM dwi.dt_tbl_vw_respuestas


SELECT *
FROM dwi.dim_persona
where rut = 7

select *
from SATURN.SPRIDEN
where SPRIDEN_PIDM = 298597




SELECT *
FROM NORMALIZADO_BANNER.ACADEMIC_STATUS


SELECT *
FROM SATURN.SGBSTDN

sgbstdn_rate_code

WITH UWU as (
select rut, max(periodo_academico) as max_per
FROM dwi.ft_curriculum_estudiante
GROUP BY rut
)
select DISTINCT fce.rut, dpa.id_programa_academico, dpa.desc_programa_academico, dtga.tipo_grado_academico, fce.id_estado_academico
from UWU u
     INNER JOIN dwi.ft_curriculum_estudiante fce
	       ON   u.rut = fce.rut
		   AND  u.max_per = fce.periodo_academico
     LEFT JOIN dwi.dim_programa_academico dpa
	      ON   fce.id_programa_academico = dpa.id_programa_academico
	 LEFT JOIN dwi.dim_tipo_grado_academico dtga
	      ON   dpa.id_tipo_grado_academico = dtga.id_tipo_grado_academico

SELECT *
FROM dwi.ft_estudiante


SELECT *
FROM MCP.MCP_CATALOGO
WHERE NOMBRE_OWNER = 'REPOUC'

SELECT *
FROM MCP.MCP_FECHA_PROCESO
WHERE ID_CATALOGO IN (3043,
3044,
3045)

SELECT *
FROM REPOUC.[EXPORT_REPO_TO_SCHOLARS-creacionArtisticas]


SELECT distinct periodo_academico
FROM dwi.ft_curriculum_estudiante
order by periodo_academico

SELECT DISTINCT SIEP.*, DT.periodo_academico_sn_tmp_verano
FROM NORMALIZADO_BANNER.STUDENT_IN_EXCHANGE_PROGRAM SIEP
     LEFT JOIN dwi.dicc_tiempo DT
	      ON   SIEP.term_id = DT.periodo_academico_sn_tmp_verano_banner
		  WHERE rut in (53368,
57249,
57249)

SELECT *
FROM dwi.ft_curriculum_estudiante
where rut = 57249
order by periodo_academico

in (SELECT  * 
              FROM NORMALIZADO_BANNER.STUDENT_IN_EXCHANGE_PROGRAM)
WHERE rut 



18118257
SELECT *
FROM dwi.dt_tbl_vw_respuestas
where respuesta_texto like '%generaba espacios de confianza para poder explayarnos en el tema de forma personal como en el ámbito de aprendizaje.%'
	      ON   dpa.id_tipo_grado_academico = dtga.id_tipo_grado_academico
