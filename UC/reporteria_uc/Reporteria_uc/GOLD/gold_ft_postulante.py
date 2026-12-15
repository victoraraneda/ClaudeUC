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
tbl = "FT_POSTULANTE"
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
pos.NRO_DOCTO AS NUM_DOCUMENTO
,pos.DIG_DOCTO
,coalesce(per.COD_PERSONA,-1) AS ID_PERSONA
,coalesce(col.ID_COLEGIO,-1) AS ID_COLEGIO
,pos.ANIO_ADMIS
,CAST(pos.ANIO_EGRESO_COLEGIO AS INT) AS ANIO_EGRESO_COLEGIO
,pos.RUT
,pos.DIG_VERIF
,pos.COD_TIPO_IDN
,pos.COD_REGION
,pos.COD_TIPO_SIT_EGRESO_EDUC
,pos.COD_COMUNA
,pos.COD_CIUDAD
,pos.COD_PAIS
,pos.COD_TIPO_RENDICION_PROCESO_ANT
,pos.COD_TIPO_RENDICION_PROCESO_ACTUAL
,pos.COD_TIPO_DISCAPACIDAD
,pos.COD_DEPEND_ECONOM
,pos.COD_ENSEN
,pos.COD_ETNIA
,gcom.DESC_COMUNA
,gciu.DESC_CIUDAD
,gpa.DESC_PAIS
,greg.DESC_REGION
,pos.PTJE_NOTA_ENSEN_MEDIA
,pos.PROM_PAA AS PROM_LENGUAJE_MATEMATICAS
,pos.PROM_NOTA_ENSEN_MEDIA
,pos.RINDE_PRUEBA_OBLIGATORIO
,pos.FOLIO_TARJETA_IDN
,pos.BECA_EXCELENCIA_ACADEM
,pos.MODULO_CIENCIA
,pos.PACE
,pos.HABILITA_PEDAG
,pos.OCUP AS OCUPACION
,pos.DISCAPACIDAD
,pos.PERCENTIL_NOTA
,pos.PUBLICA_PTJE_NACIONAL
,pos.OTRA_ETNIA
,CAST(pos.PORC_SUP_NOTAS AS FLOAT) AS PORC_SUP_NOTAS
,pos.PERCENTIL_50
,pos.PERCENTIL_60
FROM 
  silver.adm_postulante pos
LEFT JOIN
  ( SELECT
    ROW_NUMBER() OVER(PARTITION BY a.COD_COLEGIO ORDER BY a.ANIO_COLEGIO DESC) AS rownum,
    a.COD_COLEGIO,
    a.ID_COLEGIO
    FROM
    silver.mst_adm_colegio a) col ON pos.COD_COLEGIO = col.COD_COLEGIO AND col.rownum = 1
LEFT JOIN
  silver.mst_trv_persona per on pos.rut = per.RUT
LEFT JOIN
  silver.mst_trv_geo_comuna gcom on gcom.cod_comuna = pos.COD_COMUNA
LEFT JOIN
  silver.mst_trv_geo_ciudad gciu on gciu.cod_ciudad =pos.COD_CIUDAD
LEFT JOIN
  silver.mst_trv_geo_pais gpa on gpa.cod_pais = pos.COD_PAIS
LEFT JOIN
  silver.mst_trv_geo_region greg on greg.cod_region = pos.COD_REGION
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