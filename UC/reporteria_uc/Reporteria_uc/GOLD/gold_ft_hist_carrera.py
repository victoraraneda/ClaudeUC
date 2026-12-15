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
tbl = "FT_HIST_CARRERA"
gold_tbl_name = "{}".format(tbl)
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
  hc.COD_UNIV
  ,hc.CLAVE_NACIONAL AS COD_CARRERA_DEMRE
  ,hc.ANIO_ADMIS
  ,hc.COD_PERIODO
  ,coalesce(hc.COD_CURRICULUM,-1) AS ID_CURRICULUM
  ,coalesce(cur.COD_CARRERA,-1) AS ID_CARRERA
  ,hc.COD_UNIV_ANT
  ,hc.COD_TIPO_SELEC
  ,hc.COD_UBIC_GEO
  ,hc.COD_AREA_DEL_SABER
  ,hc.COD_PERIODO_ANT
  ,hc.COD_SEDE
  ,hc.COD_TIPO_PRUEBA AS COD_TIPO_PRUEBA
  ,hc.COD_PRUEBA_ALTER
  ,hc.CLAVE_NACIONAL_ANT
  ,hc.ANIO_ADMIS_ANT
  ,hc.VIG AS VIGENCIA
  ,hc.POND_NOTA_ENSEN_MEDIA
  ,hc.POND_VERBAL_PAA
  ,hc.POND_MATEM_PAA
  ,hc.POND_HIST_PAA
  ,hc.POND_PCE_BIOLOGIA
  ,hc.POND_PCE_CSS
  ,hc.POND_PCE_FISICA
  ,hc.POND_PCE_QUIM
  ,hc.POND_PCE_MATEM
  ,hc.PTJE_MIN_POSTULACION
  ,hc.PTJE_MIN_POND_POSTULACION
  ,hc.POND_PSU_LENG_COMUNIC
  ,hc.POND_PSU_MATEM
  ,hc.POND_PSU_HIST_CSS
  ,hc.POND_PSU_CIENCIA
  ,hc.POND_PRUEBA_ESPECIAL_1
  ,hc.INDICADOR_PRUEBA_ESPECIAL_2
  ,hc.VAC_OFREC AS CANT_VAC_OFRECIDA
  ,hc.VAC_OCUP AS CANT_VAC_OCUPADA
  ,hc.POND_PTJE_PRE_SELEC
  ,hc.POND_RANKING
  ,hc.PROM_PAA_SELEC
  ,hc.MAX_PAA_SELEC
  ,hc.MIN_PAA_SELEC
  ,hc.FECHA_ACTUALIZ AS FCH_ACTUALIZACION
  ,hc.CANT_SELEC AS CANT_SELECCIONADOS
  ,hc.NOM_CARRERA AS DESC_CARRERA
  ,hc.PROM_PTJE_SELEC
  ,hc.MAX_PTJE_SELEC
  ,hc.MIN_PTJE_SELEC
  ,hc.MAX_PTJE_MATRIC
  ,hc.MIN_PTJE_MATRIC
  ,hc.VAC_SOBRECUPO AS CANT_VAC_SOBRECUPO
  ,hc.POSTULACION_EFECT AS CANT_POST_EFECTIVA
  ,hc.PTJE_CORTE_SUPERIOR
FROM
  silver.hist_carrera hc
LEFT JOIN
  silver.mst_trv_curriculum cur on cur.COD_CURRICULUM = hc.COD_CURRICULUM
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