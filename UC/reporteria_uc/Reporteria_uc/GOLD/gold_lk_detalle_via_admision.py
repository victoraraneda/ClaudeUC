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
tbl = "DETALLE_VIA_ADMISION"
gold_tbl_name = "LK_{}".format(tbl)
gold_routhe = "dbfs:/mnt/lakehouse-gold/ORACLE/"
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
                            SELECT 
                                CAST(ID_DETALLE_VIA_ADMISION AS INT) AS ID_DETALLE_VIA_ADMISION
                                ,DESC_DETALLE_VIA_ADMISION 
                            FROM 
                                (
                                SELECT 
                                    -1 AS    ID_DETALLE_VIA_ADMISION
                                    ,'SIN_INFORMACION'  AS DESC_DETALLE_VIA_ADMISION
                                UNION ALL
                                SELECT 
                                    COD_PARAM AS ID_DETALLE_VIA_ADMISION
                                    ,NOM_PARAM AS DESC_DETALLE_VIA_ADMISION
                                FROM 
                                    silver.mst_trv_param
                                WHERE
                                    TIPO_PARAM = 158
                                )
                            ORDER BY
                                ID_DETALLE_VIA_ADMISION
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