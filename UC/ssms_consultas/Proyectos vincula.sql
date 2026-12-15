
---/////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

SELECT *
FROM VRI_DINV_SUBNAC_GESTION.[Centros de Excelencia]
order by id_airtable desc



--//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

WITH adjudicados AS (

SELECT *
FROM VRI_DTD_PROYECTOS.Adjudicados
WHERE id_airtable not like '%True%' and
 id_airtable not like'%DOS%' and
 id_airtable not like'%EL%' and
 id_airtable not like'%El%' and
 id_airtable not like'%Charla%' and
 id_airtable not like'%En%' and
 id_airtable not like'%Etapa%' and
 id_airtable not like'%IMPACTO%' and
 id_airtable not like'%La%' and
 id_airtable not like'%LOS%' and
 id_airtable not like'%Para%' and
 id_airtable not like'%Por%' 

 )
 , adjudicados_1 AS (
SELECT id_airtable AS id_proyecto,-- si uwu 
       [Año adjudicación] AS ano_adjudicacion,
	   [Código Agencia] AS codigo_agencia,
	   [Título Proyecto ] AS titulo_proyecto,-- si uwu 
	   [Facultad  1 ] AS facultad_1,
	   [Unidad Académica UC/ Centro UC] AS unidad_academica_uc_centro_uc,
	   [Género Director] AS genero_director,
	   [Apellido Nombre Director Alterno] AS apellido_nombre_director_alterno,
	   [RUT Director Alterno] AS rut_director_alterno,
	   [N° Certificado Etica UC] AS nro_certificado_etica_uc,
	   [Área DTD] AS area_dtd,
	   [NABS classification] AS nabs_classification,
	   [FOS classification] AS fos_classification,
	   [FOS classification Sub categoria] AS fos_classification_sub_categoria,
	   [Duración inicial] AS duracion_inicial,
	   [Extensión de duración] AS extension_de_duracion,
	   [Duración Final] AS duracion_final,
	   Estado AS estado,
	   [Subsidio Adjudicado UC] AS subsidio_adjudicado_uc,
	   [Aporte
del fondo para UC
(desarrollador)] AS aporte_del_fondo_para_uc_desarrollador,
       [Aporte
del fondo para UC
(codesarrollador)] AS aporte_del_fondo_para_uc_codesarrollador,
       [Subsidio adjudicado  otros] AS subsidio_adjudicado_otros,
	   [Aportes no incrementales de asociados a UC] AS aportes_no_incrementales_de_asociados_a_uc,
	   [Aportes incrementales de terceros a otro desarrollador ] AS aportes_incrementales_de_terceros_a_otro_desarrollador,
	   [Aportes no incrementales de terceros a otro desarrollador ] AS aportes_no_incrementales_de_terceros_a_otro_desarrollador,
	   [2014 Subsidio recibido] AS monto_subsidio_recibido_2014,
	   [2015 Subsidio recibido] AS monto_subsidio_recibido_2015,
	   [2016 Subsidio recibido] AS monto_subsidio_recibido_2016,
	   [2017 Subsidio recibido] AS monto_subsidio_recibido_2017,
	   [2022 Subsidio recibido] AS monto_subsidio_recibido_2022,
	   [Monto Subsidio recibido total] AS monto_subsidio_recibido_total,
	   [ 2020] AS '2020',
	   [Fecha Adjudicacion] AS fecha_adjudicacion,
	   CASE WHEN [Desarrollador (LINK)] IS NULL THEN NULL
	        ELSE SUBSTRING([Desarrollador (LINK)], 2,LEN([Desarrollador (LINK)])-2) 
	   END AS desarrollador_link, -- enlazar con tabla
	   [Postulación Año ] AS postulacion_ano,
	   CASE WHEN Postulaciones IS NULL THEN NULL
	        ELSE SUBSTRING(Postulaciones, 2,LEN(Postulaciones)-2) 
	   END AS postulaciones, -- enlazar con tabla
	   [Aporte incremental otros desarrolladores] AS aporte_incremental_otros_desarrolladores,
	   [Aporte No Incremental otros desarrolladores] AS aporte_no_incremental_otros_desarrolladores,
	   [Aporte incremental de asociados a la UC] AS aporte_incremental_de_asociados_uc,
	   [Aporte Incremental UC] AS aporter_incremental_uc,
	   [Aporte No Incremental UC] AS aporter_no_incremental_uc,
	   CASE WHEN [RUT Director/a o Investigador/a UC - Persona] IS NULL THEN NULL
	        ELSE SUBSTRING([RUT Director/a o Investigador/a UC - Persona], 2,LEN([RUT Director/a o Investigador/a UC - Persona])-2) 
	   END AS rut_director_o_ivestigador_uc_persona, --enlazar con tabla
	   CASE WHEN [Coordinador/a SD PROYECTOS] IS NULL THEN NULL
	        ELSE SUBSTRING([Coordinador/a SD PROYECTOS], 2,LEN([Coordinador/a SD PROYECTOS])-2) 
	   END AS coordinador_sd_proyectos,--enlazar con tabla,
       [Fecha de Inicio Proyecto] AS fecha_de_inicio_proyectos,
       [Fecha de Término] AS fecha_de_termino,
       [Fecha envío informe final ] AS fecha_envio_informe_final,
       [Tipo de Proyecto] AS tipo_de_proyectos,
       [2020 Subsidio recibido] AS subsidio_recibido_2020,
       [ID Proyecto] AS id_proyecto,
	   CASE WHEN [Programa (from Postulaciones)] IS NULL THEN NULL
	        ELSE SUBSTRING([Programa (from Postulaciones)], 2,LEN([Programa (from Postulaciones)])-2) 
	   END AS programa_from_postulaciones,--limpiar ['']
	   CASE WHEN [Agencia (from Postulaciones)] IS NULL THEN NULL
	        ELSE SUBSTRING([Agencia (from Postulaciones)], 2,LEN([Agencia (from Postulaciones)])-2) 
	   END AS agencia_from_postulaciones,--limpiar ['']
	   CASE WHEN [Duración del proyecto (Meses) (from Postulaciones)] IS NULL THEN NULL
	        ELSE SUBSTRING([Duración del proyecto (Meses) (from Postulaciones)], 2,LEN([Duración del proyecto (Meses) (from Postulaciones)])-2) 
	   END AS duracion_del_proyecto_meses_from_postulaciones,--limpiar ['']
	   CASE WHEN [Coordinador SDT-Alianza (from Postulaciones)] IS NULL THEN NULL
	        ELSE SUBSTRING([Coordinador SDT-Alianza (from Postulaciones)], 2,LEN([Coordinador SDT-Alianza (from Postulaciones)])-2) 
	   END AS coordinador_sdt_alianza_from_postulaciones,--limpiar ['']
	   CASE WHEN [Rol UC (from Postulaciones)] IS NULL THEN NULL
	        ELSE SUBSTRING([Rol UC (from Postulaciones)], 2,LEN([Rol UC (from Postulaciones)])-2) 
	   END AS rol_uc_from_postulaciones,--limpiar ['']
	   CASE WHEN [Tipo Fondo  (from Postulaciones)] IS NULL THEN NULL
	        ELSE SUBSTRING([Tipo Fondo  (from Postulaciones)], 2,LEN([Tipo Fondo  (from Postulaciones)])-2) 
	   END AS tipo_fondo_from_postulaciones,--limpiar ['']
       [TOTAL SUBSIDIO ADJUDICADO ] AS total_subsidio_adjudicado,
       [TOTAL APORTE UC ] AS total_aporte_uc,
       [TOTAL APORTES TODOS LOS DESARROLLADORES] AS total_aportes_todos_los_desarrolladores,
       [TOTAL APORTE TERCEROS A LA UC ] AS total_aporte_terceros_a_la_uc,
       [TOTAL APORTE DE TERCEROS ] AS total_aporte_de_terceros,
       [TOTAL PROYECTO ] AS total_proyecto,
	   CASE WHEN [Unidad Académica Principal UC (link) (from Postulaciones)] IS NULL THEN NULL
	        ELSE SUBSTRING([Unidad Académica Principal UC (link) (from Postulaciones)], 2,LEN([Unidad Académica Principal UC (link) (from Postulaciones)])-2) 
	   END AS unidad_academica_principal_uc_link_from_postulaciones,--enlazar con tabla
       CASE WHEN [Facultad (from Unidad asociada) (from RUT Director/a o Investigador/a UC - Persona)] IS NULL THEN NULL
	        ELSE SUBSTRING([Facultad (from Unidad asociada) (from RUT Director/a o Investigador/a UC - Persona)], 2,LEN([Facultad (from Unidad asociada) (from RUT Director/a o Investigador/a UC - Persona)])-2) 
	   END AS facultad_from_unidad_asociada_from_rut_director_o_investigador_uc_persona, --enlazar con tabla,
       CASE WHEN [Línea (from Postulaciones)] IS NULL THEN NULL
	        ELSE SUBSTRING([Línea (from Postulaciones)], 2,LEN([Línea (from Postulaciones)])-2) 
	   END AS linea_from_postulaciones,--limpiar ['']
       [año termino] AS ano_termino,
       [año inicio ] AS ano_inicio,
       [Días para fecha de termino] AS dias_para_fecha_de_termino,
	   CASE WHEN [Email (from Coordinador/a SDT (LINK))] IS NULL THEN NULL
	        ELSE SUBSTRING([Email (from Coordinador/a SDT (LINK))], 2,LEN([Email (from Coordinador/a SDT (LINK))])-2) 
	   END AS email_from_coordinador_sdt_link,--limpiar ['']
       [Meses desde la fecha de inicio] AS meses_desde_la_fecha_de_inicio,
       [Recordatorio acuerdo comercial 5 meses antes de que cierre proyecto] AS recordatorio_acuerdo_comercial_5_meses_antes_de_que_cierre_proyecto,
	   CASE WHEN [Nombre completo (from RUT Director/a o Investigador/a UC - Persona)] IS NULL THEN NULL
	        ELSE SUBSTRING([Nombre completo (from RUT Director/a o Investigador/a UC - Persona)], 2,LEN([Nombre completo (from RUT Director/a o Investigador/a UC - Persona)])-2) 
	   END AS nombre_completo_from_rut_director_o_investigador_uc_persona,--limpiar ['']
       [Meses antes de la fecha de termino] AS meses_antes_de_la_fecha_de_termino,
       [Last Modified] AS last_modified,
       [ 2021] AS '2021',
       [ 2022] AS '2022',
	   CASE WHEN [Interesadas (LINK) ] IS NULL THEN NULL
	        ELSE SUBSTRING([Interesadas (LINK) ], 2,LEN([Interesadas (LINK) ])-2) 
	   END AS interesadas_link,--enlazar con tabla,
	   CASE WHEN [Coordinador de Transferencia] IS NULL THEN NULL
	        ELSE SUBSTRING([Coordinador de Transferencia], 2,LEN([Coordinador de Transferencia])-2) 
	   END AS coordinador_de_transferencia,--enlazar con tabla
       [2021 Subsidio recibido] AS subsidio_recibido_2021,
       [primer sem 2021] AS primer_sem_2021,
       [Abstract] AS abstract, -- si uwu 
       [Check carga especial dtd abstract] AS chech_carga_especial_dtd_abstract,
       [Alianza de I+D] AS alianza_de_i_plus_d,
       [Apellido Nombre Director] AS apellido_nombre_director,
	   
       [2023 Subsidio recibido] AS monto_subsidio_recibido_2023,
       [ 2011] AS '2011',
       [ 2012] AS '2012',
       [ 2013] AS '2013',
       [ 2014] AS '2014',
	   CASE WHEN [Codesarrollador (LINK)] IS NULL THEN NULL
	        ELSE SUBSTRING([Codesarrollador (LINK)], 2,LEN([Codesarrollador (LINK)])-2) 
	   END AS codesarrollador_link,--enlazar con tabla,
       [comentarios ] AS comentarios,
       [ 2009] AS '2009',
       [ 2019] AS '2019',
       [ 2015] AS '2015',
       [ 2016] AS '2016',
       [ 2017] AS '2017',
       [ 2018] AS '2018',
	   CASE WHEN [Mandante (LINK)] IS NULL THEN NULL
	        ELSE SUBSTRING([Mandante (LINK)], 2,LEN([Mandante (LINK)])-2) 
	   END AS mandante_link, --enlazar con tabla,
       [2019 Subsidio Recibido] AS subsidio_recibido_2019,
       [ 2010] AS '2010',
       [2018 Subsidio recibido] AS subsisio_recibido_2018,
       [Facultad  2] AS facultad_2,
       [ 2007] AS '2007',
       [ 2008] AS '2008',
       [ 2023] AS '2023',
       [Recordatorio enviado] AS recordatorio_enviado,
       [Tipo de recordatorio] AS tipo_de_recordatorio,
       [Fecha de envío recordatorio] AS fecha_de_envio_recordatorio,
       [ 2024] AS '2024',
       [ 2025] AS '2025',
       [ 2006] AS '2006',
       [2004] AS '2004',
       [ 2005] AS '2005',
       CASE WHEN [RUT Director/a Alterno - Persona] IS NULL THEN NULL
	        ELSE SUBSTRING([RUT Director/a Alterno - Persona], 2,LEN([RUT Director/a Alterno - Persona])-2) 
	   END AS rut_director_alterno_persona,--enlazar con tabla
       [ 2026] AS '2026',
       [ 2027] AS '2027',
       [ 2028] AS '2028' 
FROM adjudicados

)

SELECT *
FROM adjudicados_1
--select *
--from VRI_DTD_PROYECTOS.Adjudicados


select *
from 