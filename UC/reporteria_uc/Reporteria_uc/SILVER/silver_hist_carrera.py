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

tbl = "HIST_CARRERA"
raw_schema = "ADMISION"
file_routhe = "dbfs:/mnt/lakehouse-bronze/ORACLE/ADMISION/{}/{}/".format(raw_schema, tbl)
sep_routhe = "/"
silver_routhe = "dbfs:/mnt/lakehouse-silver/ORACLE/"
silver_tbl_name = "{}".format(tbl)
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
                            SELECT 
                                COD_UNIV AS COD_UNIV
                                ,CLAVE_NACIONAL AS CLAVE_NACIONAL
                                ,ANO_ADMIS AS ANIO_ADMIS
                                ,COD_PERIODO AS COD_PERIODO
                                ,COD_TIPO_SELEC AS COD_TIPO_SELEC
                                ,COD_UBIC_GEO AS COD_UBIC_GEO
                                ,COD_AREA_DEL_SABER AS COD_AREA_DEL_SABER
                                ,NOM_CARRERA AS NOM_CARRERA
                                ,COD_SEDE AS COD_SEDE
                                ,VIG AS VIG
                                ,COD_CURRICULUM AS COD_CURRICULUM
                                ,POND_NOTA_ENSEN_MEDIA AS POND_NOTA_ENSEN_MEDIA
                                ,POND_VERBAL_PAA AS POND_VERBAL_PAA
                                ,POND_MATEM_PAA AS POND_MATEM_PAA
                                ,POND_HIST_PAA AS POND_HIST_PAA
                                ,POND_PCE_BIOLOGIA AS POND_PCE_BIOLOGIA
                                ,POND_PCE_CSS AS POND_PCE_CSS
                                ,POND_PCE_FISICA AS POND_PCE_FISICA
                                ,POND_PCE_QUIM AS POND_PCE_QUIM
                                ,POND_PCE_MATEM AS POND_PCE_MATEM
                                ,PTJE_MIN_POSTULACION AS PTJE_MIN_POSTULACION
                                ,VAC_OFREC AS VAC_OFREC
                                ,VAC_OCUP AS VAC_OCUP
                                ,PROM_PTJE_SELEC AS PROM_PTJE_SELEC
                                ,MAX_PTJE_SELEC AS MAX_PTJE_SELEC
                                ,MIN_PTJE_SELEC AS MIN_PTJE_SELEC
                                ,PROM_PAA_SELEC AS PROM_PAA_SELEC
                                ,MAX_PAA_SELEC AS MAX_PAA_SELEC
                                ,MIN_PAA_SELEC AS MIN_PAA_SELEC
                                ,MAX_PTJE_MATRIC AS MAX_PTJE_MATRIC
                                ,MIN_PTJE_MATRIC AS MIN_PTJE_MATRIC
                                ,VAC_SOBRECUPO AS VAC_SOBRECUPO
                                ,POND_PRUEBA_ESPECIAL_1 AS POND_PRUEBA_ESPECIAL_1
                                ,INDICADOR_PRUEBA_ESPECIAL_2 AS INDICADOR_PRUEBA_ESPECIAL_2
                                ,POND_PTJE_PRE_SELEC AS POND_PTJE_PRE_SELEC
                                ,FECHA_ACTUALIZ AS FECHA_ACTUALIZ
                                ,COD_PRUEBA_ALTER AS COD_PRUEBA_ALTER
                                ,POSTULACION_EFECT AS POSTULACION_EFECT
                                ,CANT_SELEC AS CANT_SELEC
                                ,COD_PARAM_305_TIPO_PRUEBA AS COD_TIPO_PRUEBA
                                ,PTJE_CORTE_SUPERIOR AS PTJE_CORTE_SUPERIOR
                                ,POND_PSU_LENG_COMUNIC AS POND_PSU_LENG_COMUNIC
                                ,POND_PSU_MATEM AS POND_PSU_MATEM
                                ,POND_PSU_HIST_CSS AS POND_PSU_HIST_CSS
                                ,POND_PSU_CIENCIA AS POND_PSU_CIENCIA
                                ,PTJE_MIN_POND_POSTULACION AS PTJE_MIN_POND_POSTULACION
                                ,COD_UNIV_ANT AS COD_UNIV_ANT
                                ,CLAVE_NACIONAL_ANT AS CLAVE_NACIONAL_ANT
                                ,ANO_ADMIS_ANT AS ANIO_ADMIS_ANT
                                ,COD_PERIODO_ANT AS COD_PERIODO_ANT
                                ,POND_RANKING AS POND_RANKING
                            FROM 
                                {}
                            ORDER BY
                                COD_UNIV,CLAVE_NACIONAL,ANO_ADMIS
                             """.format(tmp_tbl_name))

# COMMAND ----------

query_q = """
                            SELECT 
                                COD_UNIV AS COD_UNIV
                                ,CLAVE_NACIONAL AS CLAVE_NACIONAL
                                ,ANO_ADMIS AS ANIO_ADMIS
                                ,COD_PERIODO AS COD_PERIODO
                                ,COD_TIPO_SELEC AS COD_TIPO_SELEC
                                ,COD_UBIC_GEO AS COD_UBIC_GEO
                                ,COD_AREA_DEL_SABER AS COD_AREA_DEL_SABER
                                ,NOM_CARRERA AS NOM_CARRERA
                                ,COD_SEDE AS COD_SEDE
                                ,VIG AS VIG
                                ,COD_CURRICULUM AS COD_CURRICULUM
                                ,POND_NOTA_ENSEN_MEDIA AS POND_NOTA_ENSEN_MEDIA
                                ,POND_VERBAL_PAA AS POND_VERBAL_PAA
                                ,POND_MATEM_PAA AS POND_MATEM_PAA
                                ,POND_HIST_PAA AS POND_HIST_PAA
                                ,POND_PCE_BIOLOGIA AS POND_PCE_BIOLOGIA
                                ,POND_PCE_CSS AS POND_PCE_CSS
                                ,POND_PCE_FISICA AS POND_PCE_FISICA
                                ,POND_PCE_QUIM AS POND_PCE_QUIM
                                ,POND_PCE_MATEM AS POND_PCE_MATEM
                                ,PTJE_MIN_POSTULACION AS PTJE_MIN_POSTULACION
                                ,VAC_OFREC AS VAC_OFREC
                                ,VAC_OCUP AS VAC_OCUP
                                ,PROM_PTJE_SELEC AS PROM_PTJE_SELEC
                                ,MAX_PTJE_SELEC AS MAX_PTJE_SELEC
                                ,MIN_PTJE_SELEC AS MIN_PTJE_SELEC
                                ,PROM_PAA_SELEC AS PROM_PAA_SELEC
                                ,MAX_PAA_SELEC AS MAX_PAA_SELEC
                                ,MIN_PAA_SELEC AS MIN_PAA_SELEC
                                ,MAX_PTJE_MATRIC AS MAX_PTJE_MATRIC
                                ,MIN_PTJE_MATRIC AS MIN_PTJE_MATRIC
                                ,VAC_SOBRECUPO AS VAC_SOBRECUPO
                                ,POND_PRUEBA_ESPECIAL_1 AS POND_PRUEBA_ESPECIAL_1
                                ,INDICADOR_PRUEBA_ESPECIAL_2 AS INDICADOR_PRUEBA_ESPECIAL_2
                                ,POND_PTJE_PRE_SELEC AS POND_PTJE_PRE_SELEC
                                ,FECHA_ACTUALIZ AS FECHA_ACTUALIZ
                                ,COD_PRUEBA_ALTER AS COD_PRUEBA_ALTER
                                ,POSTULACION_EFECT AS POSTULACION_EFECT
                                ,CANT_SELEC AS CANT_SELEC
                                ,COD_PARAM_305_TIPO_PRUEBA AS COD_TIPO_PRUEBA
                                ,PTJE_CORTE_SUPERIOR AS PTJE_CORTE_SUPERIOR
                                ,POND_PSU_LENG_COMUNIC AS POND_PSU_LENG_COMUNIC
                                ,POND_PSU_MATEM AS POND_PSU_MATEM
                                ,POND_PSU_HIST_CSS AS POND_PSU_HIST_CSS
                                ,POND_PSU_CIENCIA AS POND_PSU_CIENCIA
                                ,PTJE_MIN_POND_POSTULACION AS PTJE_MIN_POND_POSTULACION
                                ,COD_UNIV_ANT AS COD_UNIV_ANT
                                ,CLAVE_NACIONAL_ANT AS CLAVE_NACIONAL_ANT
                                ,ANO_ADMIS_ANT AS ANIO_ADMIS_ANT
                                ,COD_PERIODO_ANT AS COD_PERIODO_ANT
                                ,POND_RANKING AS POND_RANKING
                            FROM 
                                {}
                            ORDER BY
                                COD_UNIV,CLAVE_NACIONAL,ANO_ADMIS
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
d_table.write.format("delta").mode("overwrite").option("overwriteSchema", "true") \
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