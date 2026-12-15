# Databricks notebook source
# DBTITLE 1,Importacion de clases necesarias
#las clases de fechas se utilizan principalmente para dar formato a la fecha de ejecucion y para los logs
from datetime import date, datetime
#las librerias de pySpark se utilizan en el proceso de lectura de silver y guardado de tablas delta
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# COMMAND ----------

# DBTITLE 1,Fecha de ejecucion
#se crea un widget para escribir la fecha de ejecucion ondemand y recivir el parametro para su ejecucion programada
dbutils.widgets.text(name='fec_ejecucion', defaultValue='', label='fecha de ejecucion')
txt_fec_ejecucion = dbutils.widgets.get(name='fec_ejecucion')

# COMMAND ----------

# DBTITLE 1,Formato de fecha de ejecucion
#se formatea la fecha de ejecucion obtenida y se separa para generar los logs correspondientes
today = datetime.strptime(txt_fec_ejecucion, "%Y-%m-%d")
year = str(today.year)
month = str(today.month).zfill(2)
day = str(today.day).zfill(2)

# COMMAND ----------

# DBTITLE 1,Declaracion de variables proceso de lectura y carga de tabla
#variables principalmente para la lectura de tabla silver y carga de gold ademas de algunas declaraciones para logs
stage_id = "002"
zone = "GOLD"
tbl = "FT_TASA_RETENCION"
gold_tbl_name = "{}".format(tbl)
gold_routhe = "dbfs:/mnt/lakehouse-gold/ORACLE/"
log_routhe = "dbfs:/mnt/lakehouse-gold/log/"+gold_tbl_name
schema = "gold."
start_process = datetime.now()
start_process_time = start_process.strftime("%Y-%m-%d %H:%M:%S")

# COMMAND ----------

# DBTITLE 1,Instancia de pySpark
spark = SparkSession.builder \
    .master("local") \
    .appName("RETENCION") \
    .config("spark.eventlog.enabled", "true") \
    .getOrCreate()

# COMMAND ----------

# DBTITLE 1,Generacion df tabla delta
#generacion script sql para lectura de capa silver y generacion de tabla gold
query_q = f"""
SELECT
    tret.AGNO_PER_ADM AS PERIODO_ADMISION
    ,tret.ID_PERSONA
    ,lpb.DESC_SEXO AS SEXO
    ,coalesce(intl.GOBINTL_NATN_CODE_LEGAL,-1) AS ID_PAIS
    ,coalesce(INT(ddr.SPRADDR_STAT_CODE),-1) AS ID_REGION_PR --se agrega pr al nombre para diferenciar de campo nuevo region y comuna colegio
    ,coalesce(cole.COD_REGION, -1) AS ID_REGION_COL
    ,coalesce(cty.ID_CIUDAD,-1) as ID_CIUDAD
    ,coalesce(INT(ddr.SPRADDR_CNTY_CODE),-1) as ID_COMUNA_PR
    ,coalesce(cole.COD_COMUNA, -1) AS ID_COMUNA_COL
    ,coalesce(car.ID_CARRERA,-1) AS ID_CARRERA
    ,coalesce(INT(ua.COD_FACULTAD),-1) AS ID_FACULTAD
    ,CASE
        WHEN tret.PROGRAMA = 'NA'
            THEN -1
        ELSE
            coalesce(tret.PROGRAMA,-1)
    END AS ID_PROGRAMA
    ,coalesce(INT(tret.escuela),-1) AS ID_UNIDAD_ACADEMICA 
    ,coalesce(intl.GOBINTL_NATN_CODE_BIRTH, -1) AS ID_PAIS_ORIGEN
    ,coalesce(niv.ID_NIVEL,-1) AS ID_NIVEL 
    ,coalesce(sit.ID_SITUACION_ACADEMICA,-1) AS ID_SITUACION_ACADEMICA
    ,coalesce(INT(codard.COD_AREA_DISCIPLINARIA),-1) AS ID_AREA_DISCIPLINARIA
    ,coalesce(INT(aluficha.COD_PREFERENCIA_POSTULACION),-1) AS ID_PREFERENCIA
    ,coalesce(aluficha.COD_NOM_VIA_ADMISION,-1) AS ID_VIA_ADMISION
    ,coalesce(aluficha.COD_DETALLE_VIA_ADMISION,-1) AS ID_DETALLE_VIA_ADMISION
    ,coalesce(cole.COD_TIPO_FINANCIAMIENTO,-1) AS ID_TIPO_FINANCIAMIENTO
    ,coalesce(sing.COD_INSTITUCION_PREGRADO,-1) AS ID_INSTITUCION
    ,INT(tret.AGNO_ADM) AS ANIO_ADMISION
    ,CASE
        WHEN tret.SIT_CAUSA IN ('INPROGRESS','EGRESOINTERM','TITULOINTERM')
            THEN 1
        ELSE 0
    END AS FLG_RET_VIGENCIA
    ,CASE
        WHEN tret.SIT_CAUSA IN ('INPROGRESS', 'EGRESADO', 'SUSPESTUDIOS', 'AVT', 'EGRESOINTERM',
       'SUSPSALUD', 'VIGENTEGRESADO', 'SUSPFUERZMAYOR', 'ANULESTUDIOS',
       'SUSPSANCACADEM', 'SUSPDISCIPL', 'AVG', 'SUSPESTCOMPERMA')
            THEN 1
        ELSE 0
    END AS FLG_RET_ACADEMICA
    --,tret.NOM_SIT_CAUSA -- porque esta en el doc?
    ,0.0 AS PROM_PPA
    ,aluficha.PROM_PAA AS PROM_LENGUAJE_MATEMATICAS
    ,aluficha.PRUEBA_PAA_HISTORIA
    ,aluficha.PRUEBA_PAA_MATEM
    ,aluficha.PRUEBA_PAA_VERBAL
    ,aluficha.PRUEBA_PCE_BIOLOGIA
    ,aluficha.PRUEBA_PCE_CSS
    ,aluficha.PRUEBA_PCE_FISICA
    ,aluficha.PRUEBA_PCE_MATEM
    ,aluficha.PRUEBA_PCE_QUIM
    ,aluficha.PRUEBA_PAES_CIENC
    ,aluficha.PRUEBA_PAES_CLEC
    ,aluficha.PRUEBA_PAES_HISCS
    ,aluficha.PRUEBA_PAES_MATM1
    ,aluficha.PRUEBA_PAES_MATM2
    ,aluficha.PRUEBA_PSU_LENG_COMUNIC
    ,aluficha.PRUEBA_PSU_MATEM
    ,aluficha.PRUEBA_PSU_HIST_CSS
    ,aluficha.PRUEBA_PSU_CIENCIA
    ,aluficha.PRUEBA_ESPECIAL
    ,aluficha.PTJE_NOTA_ENSEN_MEDIA
    ,aluficha.PTJE_POND_SELEC
    ,aluficha.PTJE_RANKING
    ,aluficha.PUESTO
    ,tret.generacion AS DESC_GEN_UNIVERSITARIA_FAMILIAR
    ,tret.preferencia AS DESC_PREFERENCIA
    ,tret.egreso AS DESC_ANIO_EGRESO_ENSENANZA_MEDIA
    ,Case
    WHEN deped.NOM_PARAM = "" or deped.NOM_PARAM ="NO TIENE" or  deped.NOM_PARAM is null then "Sin Información"
    WHEN deped.NOM_PARAM in("CORPORACIÓN DE ADMINISTRACIÓN DELEGADA","CORPORACIÓN MUNICIPAL","MUNICIPAL","SERVICIO LOCAL DE EDUCACIÓN (SLE)","SUBVENCIONADO GRATUITO") then "Público (Mun + SLE)"
    WHEN deped.NOM_PARAM in("FINANCIAMIENTO COMPARTIDO","PARTICULAR SUBVENCIONADO") then "Particular Subvencionado"
    WHEN deped.NOM_PARAM in("PAGADO","PARTICULAR NO SUBVENCIONADO") then "Particular Pagado"
    ELSE "Sin Información"
    END AS DESC_DEPENDENCIA_EDUCACIONAL
    ,ramed.NOM_PARAM AS DESC_RAMA_EDUCACIONAL
    ,vig.R_BANNER
    ,vig.R_CRIT_HISTORICO
    ,vig.FLG_VIGENTE
    ,tret.PERIODO_ACADEMICO
    ,CAST(CURRENT_DATE() AS DATE) AS FCH_CARGA
FROM silver.mst_tasa_retencion tret
LEFT JOIN
    GOLD.LK_PERSONA_BANNER lpb --datos de persona
    ON tret.ID_PERSONA = lpb.ID_PERSONA
LEFT JOIN
    (
        SELECT
            afa.COD_FICHA_ALUMNO
            ,afa.ANIO_COLEGIO
            ,mta.COD_CURRICULUM
            ,mta.COD_NOM_VIA_ADMISION
            ,mta.COD_DETALLE_VIA_ADMISION
            ,CASE
                WHEN afa.COD_PERIODO_FICHA = 21
                    THEN 20
                ELSE afa.COD_PERIODO_FICHA
            END AS COD_PERIODO_FICHA_C
            ,afa.*
            ,fta.ID_CARRERA
            ,mta.RUT AS RUT_AL
        FROM
            silver.MST_TRV_ALUMNO  mta --datos de alumno de admision(ingreso a carrera)
        LEFT JOIN
            silver.adm_ficha_alumno afa --datos de inscripcion de ficha(solo info academica)
            ON afa.COD_ALUMNO =mta.COD_ALUMNO
        LEFT JOIN
            gold.ft_admision fta
            ON fta.ID_FICHA_ALUMNO = afa.COD_FICHA_ALUMNO
    ) aluficha
    ON aluficha.RUT_AL = lpb.rut
    AND CONCAT(aluficha.ANIO_FICHA, aluficha.COD_PERIODO_FICHA_C) = tret.AGNO_PER_ADM
    AND tret.COD_CARRERA = aluficha.ID_CARRERA
LEFT JOIN silver.mst_trv_gobintl intl on lpb.ID_PERSONA = intl.GOBINTL_PIDM
LEFT JOIN
    (
        select 
            ROW_NUMBER() OVER(PARTITION BY SPRADDR_PIDM ORDER BY SPRADDR_SEQNO DESC) AS ROWNUM
            ,dr.*
        from 
            silver.MST_TRV_SPRADDR dr
        WHERE
            dr.SPRADDR_ATYP_CODE = 'DP'
    ) ddr
    ON lpb.ID_PERSONA = ddr.SPRADDR_PIDM and ddr.ROWNUM=1
LEFT JOIN gold.lk_ciudad cty on  UPPER(ddr.SPRADDR_CITY)= cty.DESC_CIUDAD
LEFT JOIN silver.MST_ARG_UNIDAD_ACADEMICA ua ON tret.escuela =ua.COD_UNIDAD_ACADEMICA 
LEFT JOIN gold.lk_trv_carrera car on tret.COD_CARRERA = car.COD_CARRERA
LEFT JOIN 
    (
        SELECT
            NOM_TABLA,
            NOM_ATRIBUTO,
            PK_TABLA,
            DESC_ATRIBUTO AS COD_AREA_DISCIPLINARIA
        FROM
          silver.mst_arg_atributo
        WHERE
          nom_tabla = 'STVDRES'
          AND nom_atributo = 'AREA_SABER'
    ) codard
    on tret.COD_CARRERA = codard.PK_TABLA
left join silver.mst_adm_colegio cole on aluficha.ID_COLEGIO = cole.ID_COLEGIO AND aluficha.ANIO_COLEGIO = cole.ANIO_COLEGIO
LEFT JOIN  
    (
        SELECT DISTINCT
            RUT
            ,COD_CURRICULUM
            ,ANIO_ADMIS
            ,COD_PERIODO
            ,COD_INSTITUCION_PREGRADO
        FROM
            silver.adm_solic_ingr
    ) sing 
    ON lpb.RUT = sing.RUT
    and aluficha.COD_CURRICULUM = sing.COD_CURRICULUM
    and tret.AGNO_PER_ADM = CONCAT(sing.ANIO_ADMIS, sing.COD_PERIODO)
    left join gold.lk_trv_nivel niv on niv.COD_NIVEL = tret.NIVEL_CARRERA
    left join silver.mst_trv_param deped on deped.COD_PARAM = cole.COD_TIPO_FINANCIAMIENTO and deped.TIPO_PARAM = 3
    left join silver.mst_trv_param ramed on ramed.COD_PARAM = cole.COD_TIPO_EDUCACION and ramed.TIPO_PARAM = 1
    left join gold.lk_trv_situacion_academica sit  on tret.SIT_CAUSA = sit.COD_SITUACION_ACADEMICA
    left join 
    (select * from
        gold.FT_ALUMNOS_VIG_NOVIG
        where PERIODO_ACADEMICO=(SELECT
       GTVSDAX_EXTERNAL_CODE PERIODO_VIGENTE
     FROM
       silver.mst_arg_periodo
     WHERE
       GTVSDAX_INTERNAL_CODE_GROUP='UC_PERIODO'
       AND  GTVSDAX_INTERNAL_CODE='PERACADVIG')
        )
         vig on
    tret.ID_PERSONA = vig.ID_PERSONA and tret.PROGRAMA = vig.ID_PROGRAMA and tret.AGNO_PER_ADM = vig.PERIODO_ADMISION
                             """
spark.sql(query_q).createOrReplaceTempView("tasa_ret")

d_table = spark.sql("SELECT * FROM tasa_ret")

# COMMAND ----------

# DBTITLE 1,Creacion de esquema en catalogo DataBricks
# MAGIC %sql
# MAGIC CREATE SCHEMA  IF NOT EXISTS  gold

# COMMAND ----------

# DBTITLE 1,Guardado de tabla delta en ruta gold y registro en catalogo de DataBricks
delta_tbl = gold_routhe+gold_tbl_name
d_table.write.format("delta").mode("overwrite").option("overwriteSchema", "true").option("path", delta_tbl).saveAsTable(schema+gold_tbl_name)

# COMMAND ----------

# DBTITLE 1,Variables Logs
#aqui se declaran de manera standar los campos necesarios para la generacion de los logs de metadata y lineage
entity_name = tbl
applicant_id = "TASA_RETENCION_GOLD"
description = "Carga de tabla para modelo gold de TASA_RETENCION"
business_domain = "TASA_RETENCION"
business_subdomain = "TASA_RETENCION"
business_usability = "Analisis and reporting"
business_engineer = [""]
business_owner = [""]
business_steward = [""]
business_origin_systems =["SATURN", "BANINST1", "BANNER_UC", "REGACAD", "GENERAL", "UC_BANNER", "ADMISION", "DASE", "GENERAL"]
business_sensitive_columns = [""]
step_stageId = stage_id
step_stage_zone = zone
step_stage_description = "Carga en capa "+zone+" de la tabla "+entity_name
step_extract_description = "Proceso de carga de tabla "+gold_tbl_name
step_extract_records = int(spark.sql("SELECT COUNT(1) FROM GOLD.FT_TASA_RETENCION").collect()[0][0])
step_extract_viewname = gold_tbl_name
step_extract_sourceFile = "N/A"
step_transform_description = step_extract_description
step_transform_query = query_q
step_load_description = step_extract_description
step_load_records = step_extract_records

# COMMAND ----------

# DBTITLE 1,Variables de log
#principalmente variables de termino de ejecucion
end_process = datetime.now()
end_process_time = end_process.strftime("%Y-%m-%d %H:%M:%S")
dtime = start_process - end_process
elapsed_seconds_time = str(int(dtime.total_seconds()))

# COMMAND ----------

step_load_destination_file = delta_tbl
step_load_destination_table = schema+gold_tbl_name

# COMMAND ----------

# DBTITLE 1,Creacion de estructura de logs
metadata = spark.createDataFrame([( 
                                   applicant_id, 
                                   description, 
                                   entity_name, 
                                   start_process_time, 
                                   end_process_time, 
                                   "snapshot", 
                                   "snapshot", 
                                   business_domain, 
                                   business_subdomain, 
                                   business_usability, 
                                   business_engineer, 
                                   business_owner, 
                                   business_steward, 
                                   business_origin_systems, 
                                   business_sensitive_columns)],
                                        ["applicant_id", 
                                         "description", 
                                         "entity_name", 
                                         "start_process_time", 
                                         "end_process_time", 
                                         "frecuency", 
                                         "ingestion_type", 
                                         "business_domain", 
                                         "business_subdomain", 
                                         "business_usability", 
                                         "business_engineer", 
                                         "business_owner", 
                                         "business_steward", 
                                         "business_origin_systems", 
                                         "business_sensitive_columns"])

lineage = spark.createDataFrame([( 
                                  entity_name, 
                                  start_process_time, 
                                  end_process_time, 
                                  step_stageId, 
                                  step_stage_zone, 
                                  step_stage_description, 
                                  step_extract_description, 
                                  step_extract_records, 
                                  step_extract_viewname, 
                                  step_extract_sourceFile, 
                                  step_transform_description, 
                                  step_transform_query, 
                                  step_load_description, 
                                  step_load_records, 
                                  step_load_destination_file, 
                                  step_load_destination_table)],
                                    ["entity_name", 
                                     "start_process_time", 
                                     "end_process_time", 
                                     "step_stageId", 
                                     "step_stage_zone", 
                                     "step_stage_description", 
                                     "step_extract_description", 
                                     "step_extract_records", 
                                     "step_extract_viewname", 
                                     "step_extract_sourceFile", 
                                     "step_transform_description", 
                                     "step_transform_query", 
                                     "step_load_description", 
                                     "step_load_records", 
                                     "step_load_destination_file", 
                                     "step_load_destination_table"])

# COMMAND ----------

# DBTITLE 1,Guardado de logs
metadata.write.format("delta").mode("overwrite").option("path", log_routhe+"/metadata.delta").save()
lineage.write.format("delta").mode("overwrite").option("path", log_routhe+"/lineage.delta").save()