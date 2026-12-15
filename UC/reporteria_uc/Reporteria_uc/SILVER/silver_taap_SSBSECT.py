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

tbl = "SSBSECT"
tbl_silver = "SSBSECT"
raw_schema = "SATURN"
file_routhe = "dbfs:/mnt/lakehouse-bronze/ORACLE/TASA_APROBACION/{}/{}/".format(raw_schema, tbl)
sep_routhe = "/"
silver_routhe = "dbfs:/mnt/lakehouse-silver/ORACLE/"
silver_tbl_name = "MST_TRV_{}".format(tbl_silver)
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

query_q = """
SELECT
    SSBSECT_TERM_CODE
    ,SSBSECT_CRN
    ,SSBSECT_PTRM_CODE
    ,SSBSECT_SUBJ_CODE
    ,SSBSECT_CRSE_NUMB
    ,SSBSECT_SEQ_NUMB
    ,SSBSECT_SSTS_CODE
    ,SSBSECT_SCHD_CODE
    ,SSBSECT_CAMP_CODE
    ,SSBSECT_CRSE_TITLE
    ,SSBSECT_CREDIT_HRS
    ,SSBSECT_BILL_HRS
    ,SSBSECT_GMOD_CODE
    ,SSBSECT_SAPR_CODE
    ,SSBSECT_SESS_CODE
    ,SSBSECT_LINK_IDENT
    ,SSBSECT_PRNT_IND
    ,SSBSECT_GRADABLE_IND
    ,SSBSECT_TUIW_IND
    ,SSBSECT_REG_ONEUP
    ,SSBSECT_PRIOR_ENRL
    ,SSBSECT_PROJ_ENRL
    ,SSBSECT_MAX_ENRL
    ,SSBSECT_ENRL
    ,SSBSECT_SEATS_AVAIL
    ,SSBSECT_TOT_CREDIT_HRS
    ,SSBSECT_CENSUS_ENRL
    ,SSBSECT_CENSUS_ENRL_DATE
    ,SSBSECT_ACTIVITY_DATE
    ,SSBSECT_PTRM_START_DATE
    ,SSBSECT_PTRM_END_DATE
    ,SSBSECT_PTRM_WEEKS
    ,SSBSECT_RESERVED_IND
    ,SSBSECT_WAIT_CAPACITY
    ,SSBSECT_WAIT_COUNT
    ,SSBSECT_WAIT_AVAIL
    ,SSBSECT_LEC_HR
    ,SSBSECT_LAB_HR
    ,SSBSECT_OTH_HR
    ,SSBSECT_CONT_HR
    ,SSBSECT_ACCT_CODE
    ,SSBSECT_ACCL_CODE
    ,SSBSECT_CENSUS_2_DATE
    ,SSBSECT_ENRL_CUT_OFF_DATE
    ,SSBSECT_ACAD_CUT_OFF_DATE
    ,SSBSECT_DROP_CUT_OFF_DATE
    ,SSBSECT_CENSUS_2_ENRL
    ,SSBSECT_VOICE_AVAIL
    ,SSBSECT_CAPP_PREREQ_TEST_IND
    ,SSBSECT_GSCH_NAME
    ,SSBSECT_BEST_OF_COMP
    ,SSBSECT_SUBSET_OF_COMP
    ,SSBSECT_INSM_CODE
    ,SSBSECT_REG_FROM_DATE
    ,SSBSECT_REG_TO_DATE
    ,SSBSECT_LEARNER_REGSTART_FDATE
    ,SSBSECT_LEARNER_REGSTART_TDATE
    ,SSBSECT_DUNT_CODE
    ,SSBSECT_NUMBER_OF_UNITS
    ,SSBSECT_NUMBER_OF_EXTENSIONS
    ,SSBSECT_DATA_ORIGIN
    ,SSBSECT_USER_ID
    ,SSBSECT_INTG_CDE
    ,SSBSECT_PREREQ_CHK_METHOD_CDE
FROM
    {}
ORDER BY
    SSBSECT_TERM_CODE
""".format(tmp_tbl_name)

# COMMAND ----------


d_table = spark.sql(query_q)

# COMMAND ----------

#aqui se declaran de manera standar los campos necesarios para la generacion de los logs de metadata y lineage
stage_id = "001"
zone = "SILVER"
entity_name = tbl
applicant_id = "TASA_APROBACION"
description = "Carga de tabla para modelo silver de tasa aprobacion"
business_domain = "TASA_APROBACION"
business_subdomain = "TASA_APROBACION"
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