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
tbl = "COLEGIO"
gold_routhe = "dbfs:/mnt/lakehouse-gold/ORACLE/"
gold_tbl_name = "LK_{}".format(tbl)
log_routhe = "dbfs:/mnt/lakehouse-gold/log/"+gold_tbl_name
schema = "gold."
start_process = datetime.now()
start_process_time = start_process.strftime("%Y-%m-%d %H:%M:%S")

# COMMAND ----------

spark = SparkSession.builder \
    .master("local") \
    .appName("ADMISION") \
    .config("spark.eventlog.enabled", "true") \
    .getOrCreate()

# COMMAND ----------

query_q = """
select
  col.ID_COLEGIO
  ,col.COD_COLEGIO
  ,col.ANIO_COLEGIO
  ,col.DESC_COLEGIO
  ,coalesce(col.COD_TIPO_EDUCACION,-1) AS COD_TIPO_EDUCACION
  ,coalesce(tiped.NOM_PARAM,'SIN INFORMACION') AS DESC_TIPO_EDUCACION
  ,coalesce(col.COD_REGIMEN_EDUCACIONAL,-1) AS COD_REGIMEN_EDUCACIONAL
  ,coalesce(regi.NOM_PARAM,'SIN INFORMACION') AS DESC_REGIMEN_EDUCACIONAL
  ,coalesce(col.COD_TIPO_FINANCIAMIENTO) AS COD_TIPO_FINANCIAMIENTO
  ,coalesce(tifi.NOM_PARAM,'SIN INFORMACION') AS DESC_TIPO_FINANCIAMIENTO
  ,col.COD_ROL_BASE_DATO
  ,coalesce(col.COD_COMUNA,-1) COD_COMUNA
  ,coalesce(comu.DESC_COMUNA,'SIN INFORMACION') AS DESC_COMUNA
  ,coalesce(col.COD_CIUDAD,-1) COD_CIUDAD
  ,coalesce(ciu.DESC_CIUDAD,-1) AS DESC_CIUDAD
  ,coalesce(col.COD_REGION,-1) COD_REGION
  ,coalesce(reg.DESC_REGION,'SIN INFORMACION') AS DESC_REGION
  ,coalesce(reg.COD_PAIS,-1) COD_PAIS
  ,coalesce(pai.DESC_PAIS,'SIN INFORMACION') DESC_PAIS
FROM 
  silver.mst_adm_colegio col
LEFT JOIN
  silver.mst_trv_param tiped on col.COD_TIPO_EDUCACION = tiped.COD_PARAM and tiped.TIPO_PARAM = 1
LEFT JOIN
  silver.mst_trv_param regi on col.COD_REGIMEN_EDUCACIONAL = regi.COD_PARAM and regi.TIPO_PARAM = 6
LEFT JOIN
  silver.mst_trv_param tifi on col.COD_TIPO_FINANCIAMIENTO = tifi.COD_PARAM and tifi.TIPO_PARAM = 3
LEFT JOIN
  silver.mst_trv_geo_comuna comu on col.COD_COMUNA = comu.COD_COMUNA
LEFT JOIN
  silver.mst_trv_geo_ciudad ciu on col.COD_CIUDAD = ciu.COD_CIUDAD
LEFT JOIN
  silver.mst_trv_geo_region reg on col.COD_REGION = reg.COD_REGION
LEFt JOIN
  silver.mst_trv_geo_pais pai on reg.COD_PAIS = pai.COD_PAIS
                             """
d_table = spark.sql(query_q)

# COMMAND ----------

entity_name = tbl
applicant_id = "ADMISION_GOLD"
description = "Carga de tabla para modelo gold de admision"
business_domain = "Admision"
business_subdomain = "Admision"
business_usability = "Analisis and reporting"
business_engineer = [""]
business_owner = [""]
business_steward = [""]
business_origin_systems = ["ADMISION", "CORPORATIVO", "REGACAD", "UC_BANNER"]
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