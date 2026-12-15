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

tbl = "ALUMNO"
raw_schema = "UC_BANNER"
partition_field = "ANIO_ADMISION"
file_routhe = "dbfs:/mnt/lakehouse-bronze/ORACLE/TITULO_GRADO/{}/{}/".format(raw_schema, tbl)
sep_routhe = "/"
silver_routhe = "dbfs:/mnt/lakehouse-silver/ORACLE/"
silver_tbl_name = "MST_TRV_{}".format(tbl)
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

# DBTITLE 1,log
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
                                1900 AS ANIO_ADMISION
                                ,-1 AS COD_ALUMNO
                                ,-1 AS COD_CURRICULUM
                                ,-1 AS COD_NOM_VIA_ADMISION
                                ,-1 AS COD_DETALLE_VIA_ADMISION
                                ,-1 AS COD_PERS
                                ,-1 AS NRO_ALUMNO
                                ,-1 AS PRIORID_ACADEM
                                ,-1 AS PROM_PPA
                                ,-1 AS NOTA_TITUL
                                ,-1 AS RUT
                                ,-1 AS CANT_PERIODO_REALIZADO
                                ,-1 AS TOT_CREDITO_INSCRIP
                                ,-1 AS TOT_ASIGN_APROB
                                ,-1 AS TOT_ASIGN_INSCRIP
                                ,-1 AS COD_PARAM_107_PERIODO_ADMIS
                                ,-1 AS COD_PARAM_113_SIT_MATRIC
                                ,-1 AS TOT_CREDITO_CONVALID
                                ,-1 AS TOT_CREDITO_INSCRIP_PERIODO
                                ,-1 AS COD_PARAM_185_SIT_CAUSA
                                ,-1 AS CANT_PERIODO_SUSPEND
                                ,-1 AS COD_PARAM_112_SIT_BIBL
                                ,-1 AS TOT_CREDITO_APROB
                                ,-1 AS COD_PARAM_77_VIG
                                ,-1 AS COD_CAMPUS
                                ,-1 AS CURRICULUM_ANTECEDE
                                ,-1 AS COD_ALUMNO_ANTECEDE
                                ,-1 AS ANO_ARANCEL
                                ,-1 AS COD_PLAN
                                ,'SIN INFORMACION' AS NOM_ALUMNO
                                ,'SIN INFORMACION' AS COD_PARAM_114_NOTA_PEND
                                ,'SIN INFORMACION' AS TOT_CREDITO_NOTA_PEND
                                ,'SIN INFORMACION' AS NRO_BIBL
                                ,'SIN INFORMACION' AS COD_PARAM_115_AYUDANTE
                                ,'SIN INFORMACION' AS COD_PARAM_257_CICLO_TERM
                                ,'SIN INFORMACION' AS COD_PARAM_255_SANCION_ACADEM
                                ,'SIN INFORMACION' AS COD_PARAM_254_CREDITO_MENOS_30
                                ,'SIN INFORMACION' AS COD_PARAM_256_CREDEN_UNIV
                                ,'SIN INFORMACION' AS COD_PARAM_178_ETAPA_INSCRIP
                                ,'SIN INFORMACION' AS CANT_CERT_ASIGNACION_FAMILIA
                                ,'SIN INFORMACION' AS COD_PARAM_116_DEPOR
                                ,'SIN INFORMACION' AS TOT_CREDITO_MIN_APROB_PERIODO
                                ,'SIN INFORMACION' AS TOT_CREDITO_OFG_APROB_PERIODO
                                ,'SIN INFORMACION' AS TOT_CREDITO_OPT_APROB_PERIODO
                                ,'SIN INFORMACION' AS TOT_CREDITO_MIN_APROB
                                ,'SIN INFORMACION' AS TOT_CREDITO_OFG_APROB
                                ,'SIN INFORMACION' AS TOT_CREDITO_OPT_APROB
                                ,'SIN INFORMACION' AS PROM_ARITMETICO
                                ,'SIN INFORMACION' AS COD_PARAM_99_ORIENTACION
                                ,'SIN INFORMACION' AS ANO_REINCORP
                                ,'SIN INFORMACION' AS COD_CURRICULUM_TITUL
                                ,'SIN INFORMACION' AS COD_PARAM_107_PERIODO_REINCORP
                                ,'SIN INFORMACION' AS COD_PARAM_260_POSIBLE_ELIM
                                ,'SIN INFORMACION' AS COD_VOTO_DISTINC
                                ,'SIN INFORMACION' AS PRIORID_ACADEM_INSCRIP
                                ,'1900' AS FECHA_CAMBIO_SIT_CAUSA
                                ,'1900' AS FECHA_REG
                            union all
                            SELECT 
                                ANO_ADMIS                        AS ANIO_ADMISION
                                ,COD_ALUMNO                      AS COD_ALUMNO
                                ,COD_CURRICULUM                  AS COD_CURRICULUM
                                ,COD_PARAM_157_VIA_INGR          AS COD_NOM_VIA_ADMISION
                                ,COD_PARAM_158_VIA_INGR_ESPEC    AS COD_DETALLE_VIA_ADMISION
                                ,COD_PERS                        AS COD_PERS
                                ,NRO_ALUMNO                      AS NRO_ALUMNO
                                ,PRIORID_ACADEM
                                ,PROM_PPA
                                ,NOTA_TITUL
                                ,RUT
                                ,CANT_PERIODO_REALIZADO
                                ,TOT_CREDITO_INSCRIP
                                ,TOT_ASIGN_APROB
                                ,TOT_ASIGN_INSCRIP
                                ,COD_PARAM_107_PERIODO_ADMIS
                                ,COD_PARAM_113_SIT_MATRIC
                                ,TOT_CREDITO_CONVALID
                                ,TOT_CREDITO_INSCRIP_PERIODO
                                ,COD_PARAM_185_SIT_CAUSA
                                ,CANT_PERIODO_SUSPEND
                                ,COD_PARAM_112_SIT_BIBL
                                ,TOT_CREDITO_APROB
                                ,COD_PARAM_77_VIG
                                ,COD_CAMPUS
                                ,CURRICULUM_ANTECEDE
                                ,COD_ALUMNO_ANTECEDE
                                ,ANO_ARANCEL
                                ,COD_PLAN
                                ,NOM_ALUMNO
                                ,COD_PARAM_114_NOTA_PEND
                                ,TOT_CREDITO_NOTA_PEND
                                ,NRO_BIBL
                                ,COD_PARAM_115_AYUDANTE
                                ,COD_PARAM_257_CICLO_TERM
                                ,COD_PARAM_255_SANCION_ACADEM
                                ,COD_PARAM_254_CREDITO_MENOS_30
                                ,COD_PARAM_256_CREDEN_UNIV
                                ,COD_PARAM_178_ETAPA_INSCRIP
                                ,CANT_CERT_ASIGNACION_FAMILIA
                                ,COD_PARAM_116_DEPOR
                                ,TOT_CREDITO_MIN_APROB_PERIODO
                                ,TOT_CREDITO_OFG_APROB_PERIODO
                                ,TOT_CREDITO_OPT_APROB_PERIODO
                                ,TOT_CREDITO_MIN_APROB
                                ,TOT_CREDITO_OFG_APROB
                                ,TOT_CREDITO_OPT_APROB
                                ,PROM_ARITMETICO
                                ,COD_PARAM_99_ORIENTACION
                                ,ANO_REINCORP
                                ,COD_CURRICULUM_TITUL
                                ,COD_PARAM_107_PERIODO_REINCORP
                                ,COD_PARAM_260_POSIBLE_ELIM
                                ,COD_VOTO_DISTINC
                                ,PRIORID_ACADEM_INSCRIP
                                ,FECHA_CAMBIO_SIT_CAUSA
                                ,FECHA_REG
                            FROM 
                                {}
                            ORDER BY
                                COD_ALUMNO, COD_CURRICULUM
                             """.format(tmp_tbl_name))

# COMMAND ----------

# DBTITLE 1,log
query_q = """
                            SELECT 
                                1900 AS ANIO_ADMISION
                                ,-1 AS COD_ALUMNO
                                ,-1 AS COD_CURRICULUM
                                ,-1 AS COD_NOM_VIA_ADMISION
                                ,-1 AS COD_DETALLE_VIA_ADMISION
                                ,-1 AS COD_PERS
                                ,-1 AS NRO_ALUMNO
                                ,-1 AS PRIORID_ACADEM
                                ,-1 AS PROM_PPA
                                ,-1 AS NOTA_TITUL
                                ,-1 AS RUT
                                ,-1 AS CANT_PERIODO_REALIZADO
                                ,-1 AS TOT_CREDITO_INSCRIP
                                ,-1 AS TOT_ASIGN_APROB
                                ,-1 AS TOT_ASIGN_INSCRIP
                                ,-1 AS COD_PARAM_107_PERIODO_ADMIS
                                ,-1 AS COD_PARAM_113_SIT_MATRIC
                                ,-1 AS TOT_CREDITO_CONVALID
                                ,-1 AS TOT_CREDITO_INSCRIP_PERIODO
                                ,-1 AS COD_PARAM_185_SIT_CAUSA
                                ,-1 AS CANT_PERIODO_SUSPEND
                                ,-1 AS COD_PARAM_112_SIT_BIBL
                                ,-1 AS TOT_CREDITO_APROB
                                ,-1 AS COD_PARAM_77_VIG
                                ,-1 AS COD_CAMPUS
                                ,-1 AS CURRICULUM_ANTECEDE
                                ,-1 AS COD_ALUMNO_ANTECEDE
                                ,-1 AS ANO_ARANCEL
                                ,-1 AS COD_PLAN
                                ,'SIN INFORMACION' AS NOM_ALUMNO
                                ,'SIN INFORMACION' AS COD_PARAM_114_NOTA_PEND
                                ,'SIN INFORMACION' AS TOT_CREDITO_NOTA_PEND
                                ,'SIN INFORMACION' AS NRO_BIBL
                                ,'SIN INFORMACION' AS COD_PARAM_115_AYUDANTE
                                ,'SIN INFORMACION' AS COD_PARAM_257_CICLO_TERM
                                ,'SIN INFORMACION' AS COD_PARAM_255_SANCION_ACADEM
                                ,'SIN INFORMACION' AS COD_PARAM_254_CREDITO_MENOS_30
                                ,'SIN INFORMACION' AS COD_PARAM_256_CREDEN_UNIV
                                ,'SIN INFORMACION' AS COD_PARAM_178_ETAPA_INSCRIP
                                ,'SIN INFORMACION' AS CANT_CERT_ASIGNACION_FAMILIA
                                ,'SIN INFORMACION' AS COD_PARAM_116_DEPOR
                                ,'SIN INFORMACION' AS TOT_CREDITO_MIN_APROB_PERIODO
                                ,'SIN INFORMACION' AS TOT_CREDITO_OFG_APROB_PERIODO
                                ,'SIN INFORMACION' AS TOT_CREDITO_OPT_APROB_PERIODO
                                ,'SIN INFORMACION' AS TOT_CREDITO_MIN_APROB
                                ,'SIN INFORMACION' AS TOT_CREDITO_OFG_APROB
                                ,'SIN INFORMACION' AS TOT_CREDITO_OPT_APROB
                                ,'SIN INFORMACION' AS PROM_ARITMETICO
                                ,'SIN INFORMACION' AS COD_PARAM_99_ORIENTACION
                                ,'SIN INFORMACION' AS ANO_REINCORP
                                ,'SIN INFORMACION' AS COD_CURRICULUM_TITUL
                                ,'SIN INFORMACION' AS COD_PARAM_107_PERIODO_REINCORP
                                ,'SIN INFORMACION' AS COD_PARAM_260_POSIBLE_ELIM
                                ,'SIN INFORMACION' AS COD_VOTO_DISTINC
                                ,'SIN INFORMACION' AS PRIORID_ACADEM_INSCRIP
                                ,'1900' AS FECHA_CAMBIO_SIT_CAUSA
                                ,'1900' AS FECHA_REG
                            union all
                            SELECT 
                                ANO_ADMIS                        AS ANIO_ADMISION
                                ,COD_ALUMNO                      AS COD_ALUMNO
                                ,COD_CURRICULUM                  AS COD_CURRICULUM
                                ,COD_PARAM_157_VIA_INGR          AS COD_NOM_VIA_ADMISION
                                ,COD_PARAM_158_VIA_INGR_ESPEC    AS COD_DETALLE_VIA_ADMISION
                                ,COD_PERS                        AS COD_PERS
                                ,NRO_ALUMNO                      AS NRO_ALUMNO
                                ,PRIORID_ACADEM
                                ,PROM_PPA
                                ,NOTA_TITUL
                                ,RUT
                                ,CANT_PERIODO_REALIZADO
                                ,TOT_CREDITO_INSCRIP
                                ,TOT_ASIGN_APROB
                                ,TOT_ASIGN_INSCRIP
                                ,COD_PARAM_107_PERIODO_ADMIS
                                ,COD_PARAM_113_SIT_MATRIC
                                ,TOT_CREDITO_CONVALID
                                ,TOT_CREDITO_INSCRIP_PERIODO
                                ,COD_PARAM_185_SIT_CAUSA
                                ,CANT_PERIODO_SUSPEND
                                ,COD_PARAM_112_SIT_BIBL
                                ,TOT_CREDITO_APROB
                                ,COD_PARAM_77_VIG
                                ,COD_CAMPUS
                                ,CURRICULUM_ANTECEDE
                                ,COD_ALUMNO_ANTECEDE
                                ,ANO_ARANCEL
                                ,COD_PLAN
                                ,NOM_ALUMNO
                                ,COD_PARAM_114_NOTA_PEND
                                ,TOT_CREDITO_NOTA_PEND
                                ,NRO_BIBL
                                ,COD_PARAM_115_AYUDANTE
                                ,COD_PARAM_257_CICLO_TERM
                                ,COD_PARAM_255_SANCION_ACADEM
                                ,COD_PARAM_254_CREDITO_MENOS_30
                                ,COD_PARAM_256_CREDEN_UNIV
                                ,COD_PARAM_178_ETAPA_INSCRIP
                                ,CANT_CERT_ASIGNACION_FAMILIA
                                ,COD_PARAM_116_DEPOR
                                ,TOT_CREDITO_MIN_APROB_PERIODO
                                ,TOT_CREDITO_OFG_APROB_PERIODO
                                ,TOT_CREDITO_OPT_APROB_PERIODO
                                ,TOT_CREDITO_MIN_APROB
                                ,TOT_CREDITO_OFG_APROB
                                ,TOT_CREDITO_OPT_APROB
                                ,PROM_ARITMETICO
                                ,COD_PARAM_99_ORIENTACION
                                ,ANO_REINCORP
                                ,COD_CURRICULUM_TITUL
                                ,COD_PARAM_107_PERIODO_REINCORP
                                ,COD_PARAM_260_POSIBLE_ELIM
                                ,COD_VOTO_DISTINC
                                ,PRIORID_ACADEM_INSCRIP
                                ,FECHA_CAMBIO_SIT_CAUSA
                                ,FECHA_REG
                            FROM 
                                {}
                            ORDER BY
                                COD_ALUMNO, COD_CURRICULUM
                             """.format(tmp_tbl_name)

# COMMAND ----------

# DBTITLE 1,log
#aqui se declaran de manera standar los campos necesarios para la generacion de los logs de metadata y lineage
stage_id = "001"
zone = "SILVER"
entity_name = tbl
applicant_id = "SITUACION_ALUMNO"
description = "Carga de tabla para modelo silver de SITUACION_ALUMNO"
business_domain = "SITUACION_ALUMNO"
business_subdomain = "SITUACION_ALUMNO"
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
d_table.write.format("delta").partitionBy(partition_field).mode("overwrite").option("overwriteSchema", "true") \
    .option("path", delta_tbl).saveAsTable(schema+silver_tbl_name)

# COMMAND ----------

# DBTITLE 1,log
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