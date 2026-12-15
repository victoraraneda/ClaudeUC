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

tbl = "SOLIC_INGR"
raw_schema = "ADMISION"
file_routhe = "dbfs:/mnt/lakehouse-bronze/ORACLE/TASA_RETENCION/{}/{}/".format(raw_schema, tbl)
sep_routhe = "/"
silver_routhe = "dbfs:/mnt/lakehouse-silver/ORACLE/"
silver_tbl_name = "ADM_{}".format(tbl)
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
                                COD_SOLIC_INGR AS COD_SOLIC_INGR
                                ,RUT AS RUT
                                ,COD_INSTITUCION_PREGRADO AS COD_INSTITUCION_PREGRADO
                                ,COD_CURRICULUM_PREGRADO AS COD_CURRICULUM_PREGRADO
                                ,COD_INSTITUCION_POSTGRADO AS COD_INSTITUCION_POSTGRADO
                                ,CARRERA_ORIGEN AS CARRERA_ORIGEN
                                ,CAST(COD_TIPO_POSTUL AS INT) AS COD_TIPO_POSTUL
                                ,COD_CURRICULUM AS COD_CURRICULUM
                                ,COD_VIA_ADMIS AS COD_VIA_ADMIS
                                ,COD_PERIODO AS COD_PERIODO
                                ,ANO_ADMIS AS ANIO_ADMIS
                                ,COD_ESTADO_POSTULACION AS COD_ESTADO_POSTULACION
                                ,COD_CASO_ADMIS
                                ,COD_SIT_ORIGEN_PREGRADO
                                ,COD_REGIMEN_PREGRADO
                                ,COD_USUARIO
                                ,FECHA_CAMBIO_ESTADO
                                ,PRIORID_DPTE
                                ,COD_PAQ_FIJO
                                ,NRO_BIBL
                                ,NRO_ALUMNO
                                ,PTJE_POND_SELEC
                                ,NRO_ALUMNO_PREGRADO
                                ,CANT_SEMESTRE_PREGRADO
                                ,CANT_SEMESTRE_POSTGRADO
                                ,FECHA_INFOR_MATRIC
                                ,FECHA_RECEP_MATRIC
                                ,PROM_PRESENTACION
                                ,FECHA_ACTUALIZ
                                ,COD_ESTADO_POSTULACION_ANT
                                ,ESTADO_DOCTO_MATRIC
                                ,ESTADO_DOCTO_CREDEN
                                ,PTJE_SELEC
                                ,FOLIO_SOLIC_INGR
                                ,COD_PAGO_POSTULACION
                                ,FECHA_VALID_CREDEN_BIBL
                                ,INFOR_MATRIC
                                ,CARTA_NO_PRESELEC
                                ,CARTA_ACEPT_PRESELEC
                                ,CARTA_ACEPT_CTA
                                ,CARTA_RECHAZO_CTA
                                ,FECHA_REG
                                ,ESTADO_DOCTO_CERT
                                ,COD_USUARIO_CAMBIO_ESTADO
                                ,PRIORID
                                ,OBS_AUTORIZ
                                ,COD_SOLIC_INGR_PROVISORIA
                                ,ENVIO_EMAIL_BEA
                                ,FECHA_TERMINO
                                ,PUESTO
                                ,PTJE_PACE
                            FROM 
                                {}
                            WHERE COD_SOLIC_INGR IS NOT NULL
                            ORDER BY
                                RUT, COD_CURRICULUM
                             """.format(tmp_tbl_name))

# COMMAND ----------

query_q = """
                            SELECT 
                                COD_SOLIC_INGR AS COD_SOLIC_INGR
                                ,RUT AS RUT
                                ,COD_INSTITUCION_PREGRADO AS COD_INSTITUCION_PREGRADO
                                ,COD_CURRICULUM_PREGRADO AS COD_CURRICULUM_PREGRADO
                                ,COD_INSTITUCION_POSTGRADO AS COD_INSTITUCION_POSTGRADO
                                ,CARRERA_ORIGEN AS CARRERA_ORIGEN
                                ,CAST(COD_TIPO_POSTUL AS INT) AS COD_TIPO_POSTUL
                                ,COD_CURRICULUM AS COD_CURRICULUM
                                ,COD_VIA_ADMIS AS COD_VIA_ADMIS
                                ,COD_PERIODO AS COD_PERIODO
                                ,ANO_ADMIS AS ANIO_ADMIS
                                ,COD_ESTADO_POSTULACION AS COD_ESTADO_POSTULACION
                                ,COD_CASO_ADMIS
                                ,COD_SIT_ORIGEN_PREGRADO
                                ,COD_REGIMEN_PREGRADO
                                ,COD_USUARIO
                                ,FECHA_CAMBIO_ESTADO
                                ,PRIORID_DPTE
                                ,COD_PAQ_FIJO
                                ,NRO_BIBL
                                ,NRO_ALUMNO
                                ,PTJE_POND_SELEC
                                ,NRO_ALUMNO_PREGRADO
                                ,CANT_SEMESTRE_PREGRADO
                                ,CANT_SEMESTRE_POSTGRADO
                                ,FECHA_INFOR_MATRIC
                                ,FECHA_RECEP_MATRIC
                                ,PROM_PRESENTACION
                                ,FECHA_ACTUALIZ
                                ,COD_ESTADO_POSTULACION_ANT
                                ,ESTADO_DOCTO_MATRIC
                                ,ESTADO_DOCTO_CREDEN
                                ,PTJE_SELEC
                                ,FOLIO_SOLIC_INGR
                                ,COD_PAGO_POSTULACION
                                ,FECHA_VALID_CREDEN_BIBL
                                ,INFOR_MATRIC
                                ,CARTA_NO_PRESELEC
                                ,CARTA_ACEPT_PRESELEC
                                ,CARTA_ACEPT_CTA
                                ,CARTA_RECHAZO_CTA
                                ,FECHA_REG
                                ,ESTADO_DOCTO_CERT
                                ,COD_USUARIO_CAMBIO_ESTADO
                                ,PRIORID
                                ,OBS_AUTORIZ
                                ,COD_SOLIC_INGR_PROVISORIA
                                ,ENVIO_EMAIL_BEA
                                ,FECHA_TERMINO
                                ,PUESTO
                                ,PTJE_PACE
                            FROM 
                                {}
                            WHERE COD_SOLIC_INGR IS NOT NULL
                            ORDER BY
                                RUT, COD_CURRICULUM
                             """.format(tmp_tbl_name)

# COMMAND ----------

#aqui se declaran de manera standar los campos necesarios para la generacion de los logs de metadata y lineage
stage_id = "001"
zone = "SILVER"
entity_name = tbl
applicant_id = "TASA_RETENCION"
description = "Carga de tabla para modelo silver de tasa retencion"
business_domain = "TASA_RETENCION"
business_subdomain = "TASA_RETENCION"
business_usability = "Analisis and reporting"
business_engineer = [""]
business_owner = [""]
business_steward = [""]
business_origin_systems = ["SATURN", "BANINST1", "BANNER_UC", "REGACAD", "GENERAL", "UC_BANNER", "ADMISION", "DASE", "GENERAL"]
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