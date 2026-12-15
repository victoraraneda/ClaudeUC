# Databricks notebook source
import datetime
from datetime import date, datetime
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# COMMAND ----------

dbutils.widgets.text(name='fec_ejecucion', defaultValue='', label='fecha de ejecucion')
txt_fec_ejecucion = dbutils.widgets.get(name='fec_ejecucion')

# COMMAND ----------

today = datetime.strptime(txt_fec_ejecucion, "%Y-%m-%d")
year = str(today.year)
month = str(today.month).zfill(2)
day = str(today.day).zfill(2)

# COMMAND ----------

stage_id = "002"
zone = "GOLD"
tbl = "CURSO"
gold_routhe = "dbfs:/mnt/lakehouse-gold/ORACLE/"
gold_tbl_name = "LK_{}".format(tbl)
log_routhe = "dbfs:/mnt/lakehouse-gold/log/"+gold_tbl_name
schema = "gold."
start_process = datetime.now()
start_process_time = start_process.strftime("%Y-%m-%d %H:%M:%S")

# COMMAND ----------

spark = SparkSession.builder \
    .master("local") \
    .appName("ESTUDIANTES_CURSO") \
    .config("spark.eventlog.enabled", "true") \
    .getOrCreate()

# COMMAND ----------

query_q = """
SELECT
    -1 AS ID_CURSO
    ,'SIN INFORMACION' AS COD_CURSO
    ,'SIN INFORMACION' AS NUMB_CURSO
    ,'SIN INFORMACION' AS NOMBRE_CURSO
    ,-1 AS SECCION_CURSO
    ,'SIN INFORMACION' AS TIPO_CURSO
    ,-1 AS CANT_CREDIT_CURSO
    ,-1 AS PERIODO_CURSO
    ,-1 AS CODIGO_CURSO
    ,-1 AS COD_UNIDAD_ACADEMICA_INTG
    ,-1 AS TOTAL_VACANTES_OFRECIDAS
    ,-1 AS TOTAL_VACANTES_OCUPADAS
    ,-1 AS TOTAL_VACANTES_DISPONIBLES
    ,-1 AS COD_UNIDAD_ACADEMICA_CURSO
    ,-1 as ID_FACULTAD
    ,'SIN INFORMACION' AS LISTA_CRUZADA
    ,'SIN INFORMACION' AS CATEGORIA_CURSO
UNION ALL
SELECT 
    ROW_NUMBER() OVER (ORDER BY ssb.SSBSECT_CRN, ssb.SSBSECT_TERM_CODE) AS ID_CURSO
    ,ssb.SSBSECT_SUBJ_CODE AS COD_CURSO
    ,ssb.SSBSECT_CRSE_NUMB AS NUMB_CURSO
    ,a.scbcrse_title as NOMBRE_CURSO
    ,INT(ssb.SSBSECT_SEQ_NUMB) AS SECCION_CURSO
    ,ssb.SSBSECT_SCHD_CODE AS TIPO_CURSO
    ,INT(ssb.SSBSECT_CREDIT_HRS) AS CANT_CREDIT_CURSO
    ,INT(ssb.SSBSECT_TERM_CODE) AS PERIODO_CURSO
    ,ssb.SSBSECT_CRN AS CODIGO_CURSO
    ,INT(ssb.SSBSECT_INTG_CDE) AS COD_UNIDAD_ACADEMICA_INTG
    ,INT(ssb.SSBSECT_MAX_ENRL) AS TOTAL_VACANTES_OFRECIDAS
    ,INT(ssb.SSBSECT_ENRL) AS TOTAL_VACANTES_OCUPADAS
    ,INT(ssb.SSBSECT_SEATS_AVAIL) AS TOTAL_VACANTES_DIPONIBLES
    ,INT(a.SCBCRSE_COLL_CODE) AS COD_UNIDAD_ACADEMICA_CURSO
    ,INT(b.COD_FACULTAD) AS ID_FACULTAD
    ,c.SSRXLST_XLST_GROUP AS LISTA_CRUZADA
    ,d.CATEGORIA_CURSO
FROM 
    silver.MST_CUR_SSBSECT ssb
LEFT JOIN 
    silver.MST_CUR_SCBCRSE a
    ON a.SCBCRSE_CRSE_NUMB = ssb.SSBSECT_CRSE_NUMB
    AND a.SCBCRSE_SUBJ_CODE = ssb.SSBSECT_SUBJ_CODE
LEFT JOIN 
    silver.MST_ARG_UNIDAD_ACADEMICA b
    ON b.COD_UNIDAD_ACADEMICA = a.SCBCRSE_COLL_CODE
LEFT JOIN 
    silver.MST_TRV_SSRXLST c
    ON ssb.SSBSECT_CRN = c.SSRXLST_CRN
    AND ssb.SSBSECT_TERM_CODE = c.SSRXLST_TERM_CODE
LEFT JOIN
    (
        SELECT
            a.SSRSCCD_TERM_CODE
            ,a.SSRSCCD_CRN
            ,CONCAT(CONCAT_WS(', ', COLLECT_LIST(CONCAT(a.SSRSCCD_SCCD_CODE, ' - ', b.STVSCCD_DESC)))) AS CATEGORIA_CURSO
        FROM
            silver.MST_TRV_SSRSCCD a
        LEFT JOIN
            silver.MST_TRV_STVSCCD b
            ON a.SSRSCCD_SCCD_CODE = b.STVSCCD_CODE
        GROUP BY
        a.SSRSCCD_TERM_CODE, a.SSRSCCD_CRN
    ) d
    ON ssb.SSBSECT_TERM_CODE = d.SSRSCCD_TERM_CODE
    AND ssb.SSBSECT_CRN = d.SSRSCCD_CRN
"""
d_table = spark.sql(query_q)

# COMMAND ----------

entity_name = tbl
applicant_id = "ESTUDIANTES_CURSO" 
description = "Carga de tabla para modelo gold de estudiantes - curso"
business_domain = "Estudiantes_curso"
business_subdomain = "Estudiantes_curso"
business_usability = "Analisis and reporting"
business_engineer = [""]
business_owner = [""]
business_steward = [""]
business_origin_systems =  ["SATURN", "BANINST1", "BANNER_UC", "REGACAD", "GENERAL", "UC_BANNER", "ADMISION", "DASE", "GENERAL"]
business_sensitive_columns = [""]
step_stageId = stage_id
step_stage_zone = zone
step_stage_description = "Carga en capa "+zone+" de la tabla "+entity_name
step_extract_description = "Proceso de carga de tabla "+gold_tbl_name
step_extract_records = d_table.count()
step_extract_viewname = gold_tbl_name
step_extract_sourceFile = "N/A"
step_transform_description = step_extract_description
step_transform_query = query_q
step_load_description = step_extract_description
step_load_records = d_table.count()

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA  IF NOT EXISTS  gold

# COMMAND ----------

delta_tbl = gold_routhe+gold_tbl_name
d_table.write.format("delta").mode("overwrite").option("overwriteSchema", "true") \
    .option("path", delta_tbl).saveAsTable(schema+gold_tbl_name)

# COMMAND ----------

end_process = datetime.now()
end_process_time = end_process.strftime("%Y-%m-%d %H:%M:%S")
dtime = start_process - end_process
elapsed_seconds_time = str(int(dtime.total_seconds()))

# COMMAND ----------

step_load_destination_file = delta_tbl
step_load_destination_table = schema+gold_tbl_name

# COMMAND ----------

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

metadata.write.format("delta").mode("overwrite").option("path", log_routhe+"/metadata.delta").save()
lineage.write.format("delta").mode("overwrite").option("path", log_routhe+"/lineage.delta").save()