# Databricks notebook source
import datetime
from datetime import date, datetime
import logging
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

tbl = "CARRERA"
raw_schema = "UC_BANNER"
partition_field = "COD_TIPO_CARRERA"
file_routhe = "dbfs:/mnt/lakehouse-bronze/ORACLE/ADMISION/{}/{}/".format(raw_schema, tbl)
sep_routhe = "/"
silver_routhe = "dbfs:/mnt/lakehouse-silver/ORACLE/"
silver_tbl_name = "mst_trv_{}".format(tbl)
raw_tbl_name = tbl
tmp_tbl_name = "RAW_{}".format(tbl)
extention = ".csv"
unserscore = "_"
file_location = file_routhe+year+sep_routhe+month+sep_routhe+raw_tbl_name+unserscore+year+unserscore+month+unserscore+day+extention
file_type = "csv"
infer_schema = "true"
delimiter = "|"
schema = "silver."

# COMMAND ----------

log_routhe = "dbfs:/mnt/lakehouse-silver/log/"+silver_tbl_name
start_process = datetime.now()
start_process_time = start_process.strftime("%Y-%m-%d %H:%M:%S")

# COMMAND ----------

spark = SparkSession.builder \
    .master("local") \
    .appName("ADMISION") \
    .config("spark.eventlog.enabled", "true") \
    .getOrCreate()

# COMMAND ----------

# Instancia de DataFrame desde archivo csv
df = spark.read.load(file_location, format=file_type, sep=delimiter, inferSchema=infer_schema, header="true" )

# COMMAND ----------

# Creacion tabla temporal
df.createOrReplaceTempView(tmp_tbl_name)

# COMMAND ----------


d_table = spark.sql(""" 
                            SELECT * FROM (                           
                            SELECT 
                                -1 AS COD_CARRERA
                                ,'SIN INFORMACION' AS NOM_CARRERA
                                ,-1    AS FLAG_VIGENCIA
                                ,-1  AS COD_TIPO_CARRERA
                                ,'S/I'   AS DESC_CARRERA_ABREV
                                ,-1  AS COD_CAMPUS
                                ,-1   AS COD_UNIDAD_ACADEM
                                ,-1 AS COD_NIVEL_CARRERA
                                ,'SIN INFORMACION'  AS NOM_CARRERA_INGLES
                            UNION ALL
                            SELECT 
                                COD_CARRERA AS COD_CARRERA
                                ,NOM_CARRERA AS NOM_CARRERA
                                ,COD_PARAM_77_VIG    AS FLAG_VIGENCIA
                                ,COD_PARAM_161_TIPO_CARRERA  AS COD_TIPO_CARRERA
                                ,NOM_CARRERA_ABREV   AS DESC_CARRERA_ABREV
                                ,COD_CAMPUS  AS COD_CAMPUS
                                ,COD_UNIDAD_ACADEM   AS COD_UNIDAD_ACADEM
                                ,COD_PARAM_366_NIVEL_CARRERA AS COD_NIVEL_CARRERA
                                ,NOM_CARRERA_INGLES  AS NOM_CARRERA_INGLES
                            FROM 
                                {} ) X
                            ORDER BY
                                COD_CARRERA, COD_UNIDAD_ACADEM, COD_CAMPUS
                             """.format(tmp_tbl_name))

# COMMAND ----------

query_q = """ 
                            SELECT * FROM (                           
                            SELECT 
                                -1 AS COD_CARRERA
                                ,'SIN INFORMACION' AS NOM_CARRERA
                                ,-1    AS FLAG_VIGENCIA
                                ,-1  AS COD_TIPO_CARRERA
                                ,'S/I'   AS DESC_CARRERA_ABREV
                                ,-1  AS COD_CAMPUS
                                ,-1   AS COD_UNIDAD_ACADEM
                                ,-1 AS COD_NIVEL_CARRERA
                                ,'SIN INFORMACION'  AS NOM_CARRERA_INGLES
                            UNION ALL
                            SELECT 
                                COD_CARRERA AS COD_CARRERA
                                ,NOM_CARRERA AS NOM_CARRERA
                                ,COD_PARAM_77_VIG    AS FLAG_VIGENCIA
                                ,COD_PARAM_161_TIPO_CARRERA  AS COD_TIPO_CARRERA
                                ,NOM_CARRERA_ABREV   AS DESC_CARRERA_ABREV
                                ,COD_CAMPUS  AS COD_CAMPUS
                                ,COD_UNIDAD_ACADEM   AS COD_UNIDAD_ACADEM
                                ,COD_PARAM_366_NIVEL_CARRERA AS COD_NIVEL_CARRERA
                                ,NOM_CARRERA_INGLES  AS NOM_CARRERA_INGLES
                            FROM 
                                {} ) X
                            ORDER BY
                                COD_CARRERA, COD_UNIDAD_ACADEM, COD_CAMPUS
                             """.format(tmp_tbl_name)

# COMMAND ----------

#aqui se declaran de manera standar los campos necesarios para la generacion de los logs de metadata y lineage
stage_id = "001"
zone = "SILVER"
entity_name = tbl
applicant_id = "ADMISION_SILVER"
description = "Carga de tabla para modelo silver de admision"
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
step_extract_description = "Archivo de capa raw"
step_extract_records = df.count()
step_extract_viewname = tbl
step_extract_sourceFile = file_location
step_transform_description = "Proceso de carga de tabla "+silver_tbl_name
step_transform_query = query_q
step_load_description = step_transform_description
step_load_records = d_table.count()

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA  IF NOT EXISTS  silver

# COMMAND ----------

delta_tbl = silver_routhe+silver_tbl_name
d_table.write.format("delta").partitionBy(partition_field).mode("overwrite").option("overwriteSchema", "true") \
    .option("path", delta_tbl).saveAsTable(schema+silver_tbl_name)

# COMMAND ----------

#principalmente variables de termino de ejecucion
end_process = datetime.now()
end_process_time = end_process.strftime("%Y-%m-%d %H:%M:%S")
dtime = start_process - end_process
elapsed_seconds_time = str(int(dtime.total_seconds()))
step_load_destination_file = delta_tbl
step_load_destination_table = schema+silver_tbl_name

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