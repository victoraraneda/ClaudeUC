SELECT *
FROM 


SELECT *
FROM ADMISION.SOLIC_INGR_PROVISORIA


select *
from ADMISION.VIA_ADMIS

SELECT *
FROM PUB.COMPILADO_UC


SELECT *
FROM MCP.MCP_CATALOGO
WHERE NOMBRE_OWNER = 'PUB'

SELECT *
FROM MCP.MCP_FECHA_PROCESO
WHERE ID_CATALOGO =
2397


SELECT *
FROM ADMISION.POSTUL

SELECT *
FROM ADMISION.PERSONA_ADMISION

SELECT *
FROM ADMISION.TIPO_ADMIS

SELECT *
FROM ADMISION.TIPO_SECRETARIA_ADMIS

--ADMISION
SELECT *
FROM ADMISION.VIA_ADMIS

SELECT *
FROM ADMISION.EQUI


SELECT *
FROM dwi.dim_estado_academico





SELECT ca.*, va.NOM_VIA_ADMIS
FROM ADMISION.CASO_ADMIS ca
LEFT JOIN ADMISION.VIA_ADMIS va
          on ca.COD_VIA_ADMIS = va.COD_VIA_ADMIS

		  SELECT distinct rut
		  FROM dwi.ft_curriculum_estudiante
		  where rut in (
SELECT DISTINCT *
FROM ADMISION.SOLIC_INGR
--union 
--SELECT DISTINCT RUT
--FROM ADMISION.SOLIC_INGR_PROVISORIA
UNION
SELECT 
FROM ADMISION.SOLIC_INGR_SIN_FOLIO
)

select top 10 *
FROM ADMISION.SOLIC_INGR_SIN_FOLIO

SELECT rut
FROM ADMISION.SOLIC_INGR_PROVISORIA

SELECT *
FROM ADMISION.SOLIC_INGR_SIN_FOLIO


SELECT *
FROM ADMISION.TIPO_OCUP_PPAL_ACTUAL

SELECT *
FROM ADMISION.ANTECED_ADMIS

select *
from ADMISION.VALIDACION_TRASPASO

SELECT DISTINCT RUT
FROM ADMISION.PERS_ADMIS
WHERE RUT IN (






SELECT *
FROM dwi.dim_programa_academico}


SELECT *
FROM PUB.COMPILADO_UC









SELECT *
FROM ADMISION.DET_CURRICULUM

SELECT *
FROM ADMISION.DET_CAMBIO_RUT

SELECT *
FROM ADMISION.DET_CURRICULUM


SELECT *
FROM dwi.ft_curriculum_estudiante
WHERE rut = 94000079

SELECT 

s.Name AS Esquema,
t.NAME AS Tabla,
p.rows AS NumeroDeFilas,
CAST(ROUND(((SUM(a.total_pages) * 8) / 1024.00), 2) AS NUMERIC(36, 2)) AS TotalEspacio_MB
--CAST(ROUND(((SUM(a.used_pages) * 8) / 1024.00), 2) AS NUMERIC(36, 2)) AS EspacioUtilizado_MB, 
--CAST(ROUND(((SUM(a.total_pages) - SUM(a.used_pages)) * 8) / 1024.00, 2) AS NUMERIC(36, 2)) AS EspacioNoUtilizado_MB
FROM
sys.tables t
INNER JOIN sys.indexes i ON t.OBJECT_ID = i.object_id
INNER JOIN sys.partitions p ON i.object_id = p.OBJECT_ID AND i.index_id = p.index_id
INNER JOIN sys.allocation_units a ON p.partition_id = a.container_id
LEFT OUTER JOIN sys.schemas s ON t.schema_id = s.schema_id
WHERE s.name = 'dwi'
	  AND t.name not like '%cubo%'
	  AND t.name not like '%vincula%'
	  AND t.name <> 'tra_unidad_academica'
	  AND t.name <> 'tra_categoria_planta_academica'
	  AND t.name <> 'stg_persona'
	  AND t.name <> 'stg_dim_nivel_educacional'
	  AND t.name <> 'lk_dia'
	  AND t.name <> 'ft_persona___'
	  AND t.name <> 'ft_persona_'
	  AND t.name <> 'ft_curso_academico'
	  AND t.name <> 'etl_monitoring'
	  AND t.name <> 'etl_monitoring'
	  AND t.name <> 'dim_cursos'
GROUP BY t.Name, s.Name, p.Rows
ORDER BY t.Name 









SELECT
      QUOTENAME(SCHEMA_NAME(sOBJ.schema_id)) + '.' + QUOTENAME(sOBJ.name) AS [TableName]
      , SUM(sPTN.Rows) AS [RowCount]
FROM 
      sys.objects AS sOBJ
      INNER JOIN sys.partitions AS sPTN
            ON sOBJ.object_id = sPTN.object_id
WHERE
      sOBJ.type = 'U'
      AND sOBJ.is_ms_shipped = 0x0
      AND index_id < 2 -- 0:Heap, 1:Clustered
	  AND SCHEMA_NAME(sOBJ.schema_id) = 'dwi'
	  AND sOBJ.name not like '%cubo%'
	  AND sOBJ.name not like '%vincula%'
	  AND sOBJ.name <> 'tra_unidad_academica'
	  AND sOBJ.name <> 'tra_categoria_planta_academica'
	  AND sOBJ.name <> 'stg_persona'
	  AND sOBJ.name <> 'stg_dim_nivel_educacional'
	  AND sOBJ.name <> 'lk_dia'
	  AND sOBJ.name <> 'ft_persona___'
	  AND sOBJ.name <> 'ft_persona_'
	  AND sOBJ.name <> 'ft_curso_academico'
	  AND sOBJ.name <> 'etl_monitoring'
	  AND sOBJ.name <> 'etl_monitoring'
	  AND sOBJ.name <> 'dim_cursos'
GROUP BY 
      sOBJ.schema_id
      , sOBJ.name
ORDER BY [TableName]
GO



SELECT *
FROM ADMISION.ANTECED_ADMIS

SELECT *
FROM ADMISION.PTJE_ADMISION

SELECT *
FROM ADMISION.PTJE_CORTE_DD


SELECT *
FROM ADMISION.PERS_ADMIS_OTROS_ANTECED


SELECT *
FROM ADMISION.PTJE_EFECT

SELECT *
FROM ADMISION.PTJE_NACIONAL

SELECT *
FROM ADMISION.PTJE_RECLUT










CREATE TABLE [dwi].[dim_red_social_pa] (id  nvarchar(max),
                                                               nombre nvarchar(max))

	
INSERT INTO [dwi].[dim_red_social_pa] (id, nombre)
VALUES
(1,'Facebook'),
(2,'Twitter'),
(3,'Instagram'),
(4,'Linkedin'),
(5,'Youtube'),
(6,'Vimeo'),
(7,'Pinterest'),
(8,'Snapchat')


SELECT *
FROM dwi.dim_tipo_curso_pa

SELECT *
FROM dwi.dim_nivel_formativo_pa

SELECT * 
FROM [dwi].[dim_obra_creacion_original_pa]

SELECT *
FROM [dwi].[dim_tipo_contrato_proyectos_id_pa]

SELECT * 
FROM [dwi].[dim_tipo_curatoria_seleccion_obra_pa]

SELECT *
FROM [dwi].[dim_tipo_actividad_perfeccionamiento_pa]

SELECT *
FROM [dwi].[dim_tipo_arte_viva_pa]

SELECT *
FROM [dwi].[dim_caracter_curatoria_seleccion_obra_pa]

SELECT *
FROM [dwi].[dim_fundaciones_uc_pa]

SELECT *
FROM [dwi].[dim_comisiones_asesora_pa]

SELECT *
FROM [dwi].[dim_tipo_miembro_pa]

SELECT *
FROM [dwi].[dim_comites_eticos_cientificos_pa]

SELECT *
FROM [dwi].[dim_pantente_tipo_pa]

SELECT *
FROM [dwi].[dim_pantente_estado_pa]

SELECT *
FROM [dwi].[dim_etnia_pa]

SELECT *
FROM [dwi].[dim_red_social_pa]

SELECT *
FROM dwi.dt_tbl_vw_respuestas

select *
from dwi.MCP_CATALOGO_CUBOS
where comentario like '%scholar%'

SELECT *
FROM REPOUC.[EXPORT_REPO_TO_SCHOLARS-creacionArtisticas]

SELECT *
FROM MCP.MCP_CATALOGO
WHERE NOMBRE_OWNER = 'REPOUC'

select *
from MCP.MCP_FECHA_PROCESO
where ID_CATALOGO = 3045


SELECT *
FROM MCP.MCP_LOG_PROCESO_BULK

ErrorCode=SqlOperationFailed,'Type=Microsoft.DataTransfer.Common.Shared.HybridDeliveryException,Message=A database operation failed with the following error: 'The identifier that starts with 'id?collection?dc.article.number[]?dc.concurso?dc.concurso[]?dc.contributor.advisor?dc.contributor.advisor[]?dc.contributor.autho' is too long. Maximum length is 128.',Source=,''Type=System.Data.SqlClient.SqlException,Message=The identifier that starts with 'id?collection?dc.article.number[]?dc.concurso?dc.concurso[]?dc.contributor.advisor?dc.contributor.advisor[]?dc.contributor.autho' is too long. Maximum length is 128.,Source=.Net SqlClient Data Provider,SqlErrorNumber=103,Class=15,ErrorCode=-2146232060,State=4,Errors=[{Class=15,Number=103,State=4,Message=The identifier that starts with 'id?collection?dc.article.number[]?dc.concurso?dc.concurso[]?dc.contributor.advisor?dc.contributor.advisor[]?dc.contributor.autho' is too long. Maximum length is 128.,},],'

SELECT *
FROM PUB.COMPILADO_UC

SELECT *
FROM dwi.MCP_CATALOGO_CUBOS


SELECT *
FROM dwi.dt_tbl_vw_respuestas
where term_id  = 202122 and respuesta_texto IS NOT NULL and rut_doc <> 1