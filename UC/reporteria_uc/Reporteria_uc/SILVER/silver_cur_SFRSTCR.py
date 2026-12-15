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

tbl = "SFRSTCR"
tbl_silver = "SFRSTCR"
raw_schema = "SATURN"
partition_field = "SFRSTCR_TERM_CODE"
l_per = ''
file_routhe = "dbfs:/mnt/lakehouse-bronze/ORACLE/CURSO/{}/{}/".format(raw_schema, tbl)
sep_routhe = "/"
silver_routhe = "dbfs:/mnt/lakehouse-silver/ORACLE/"
silver_tbl_name = "MST_ARG_{}".format(tbl_silver)
raw_tbl_name = tbl
tmp_tbl_name = "RAW_{}".format(tbl)
extention = ".csv"
unserscore = "_"
file_location = file_routhe+year+sep_routhe+month+sep_routhe+raw_tbl_name+unserscore+year+unserscore+month+unserscore+day+extention
file_type = "csv"
infer_schema = "true"
delimiter = "|"
schema = "silver."
delta_tbl = silver_routhe+silver_tbl_name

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
    CAST(SFRSTCR_PIDM AS INT) AS ID_PERSONA
    ,CAST(SFRSTCR_CRN AS INT) AS SFRSTCR_CRN
    ,CAST(SFRSTCR_STSP_KEY_SEQUENCE AS INT) AS SFRSTCR_STSP_KEY_SEQUENCE
    ,CAST(SFRSTCR_TERM_CODE AS INT) AS SFRSTCR_TERM_CODE
    ,CAST(SFRSTCR_RSTS_CODE AS STRING) AS SFRSTCR_RSTS_CODE
    ,CAST(SFRSTCR_CLASS_SORT_KEY AS INT) AS SFRSTCR_CLASS_SORT_KEY
    ,CAST(SFRSTCR_REG_SEQ AS INT) AS SFRSTCR_REG_SEQ
    ,CAST(SFRSTCR_PTRM_CODE AS STRING) AS SFRSTCR_PTRM_CODE
    ,CAST(SFRSTCR_RSTS_DATE AS TIMESTAMP) AS SFRSTCR_RSTS_DATE
    ,CAST(SFRSTCR_ERROR_FLAG AS STRING) AS SFRSTCR_ERROR_FLAG
    ,CAST(SFRSTCR_MESSAGE AS STRING) AS SFRSTCR_MESSAGE
    ,CAST(SFRSTCR_BILL_HR AS DOUBLE) AS SFRSTCR_BILL_HR
    ,CAST(SFRSTCR_WAIV_HR AS DOUBLE) AS SFRSTCR_WAIV_HR
    ,CAST(SFRSTCR_CREDIT_HR AS DOUBLE) AS SFRSTCR_CREDIT_HR
    ,CAST(SFRSTCR_BILL_HR_HOLD AS DOUBLE) AS SFRSTCR_BILL_HR_HOLD
    ,CAST(SFRSTCR_CREDIT_HR_HOLD AS DOUBLE) AS SFRSTCR_CREDIT_HR_HOLD
    ,CAST(SFRSTCR_GMOD_CODE AS STRING) AS SFRSTCR_GMOD_CODE
    ,CAST(SFRSTCR_GRDE_CODE AS STRING) AS SFRSTCR_GRDE_CODE
    ,CAST(SFRSTCR_GRDE_CODE_MID AS STRING) AS SFRSTCR_GRDE_CODE_MID
    ,CAST(SFRSTCR_GRDE_DATE AS TIMESTAMP) AS SFRSTCR_GRDE_DATE
    ,CAST(SFRSTCR_DUPL_OVER AS STRING) AS SFRSTCR_DUPL_OVER
    ,CAST(SFRSTCR_LINK_OVER AS STRING) AS SFRSTCR_LINK_OVER
    ,CAST(SFRSTCR_CORQ_OVER AS STRING) AS SFRSTCR_CORQ_OVER
    ,CAST(SFRSTCR_PREQ_OVER AS STRING) AS SFRSTCR_PREQ_OVER
    ,CAST(SFRSTCR_TIME_OVER AS STRING) AS SFRSTCR_TIME_OVER
    ,CAST(SFRSTCR_CAPC_OVER AS STRING) AS SFRSTCR_CAPC_OVER
    ,CAST(SFRSTCR_LEVL_OVER AS STRING) AS SFRSTCR_LEVL_OVER
    ,CAST(SFRSTCR_COLL_OVER AS STRING) AS SFRSTCR_COLL_OVER
    ,CAST(SFRSTCR_MAJR_OVER AS STRING) AS SFRSTCR_MAJR_OVER
    ,CAST(SFRSTCR_CLAS_OVER AS STRING) AS SFRSTCR_CLAS_OVER
    ,CAST(SFRSTCR_APPR_OVER AS STRING) AS SFRSTCR_APPR_OVER
    ,CAST(SFRSTCR_APPR_RECEIVED_IND AS STRING) AS SFRSTCR_APPR_RECEIVED_IND
    ,CAST(SFRSTCR_ADD_DATE AS TIMESTAMP) AS SFRSTCR_ADD_DATE
    ,CAST(SFRSTCR_ACTIVITY_DATE AS TIMESTAMP) AS SFRSTCR_ACTIVITY_DATE
    ,CAST(SFRSTCR_LEVL_CODE AS STRING) AS SFRSTCR_LEVL_CODE
    ,CAST(SFRSTCR_CAMP_CODE AS INT) AS SFRSTCR_CAMP_CODE
    ,CAST(SFRSTCR_RESERVED_KEY AS STRING) AS SFRSTCR_RESERVED_KEY
    ,CAST(SFRSTCR_ATTEND_HR AS DOUBLE) AS SFRSTCR_ATTEND_HR
    ,CAST(SFRSTCR_REPT_OVER AS STRING) AS SFRSTCR_REPT_OVER
    ,CAST(SFRSTCR_RPTH_OVER AS STRING) AS SFRSTCR_RPTH_OVER
    ,CAST(SFRSTCR_TEST_OVER AS STRING) AS SFRSTCR_TEST_OVER
    ,CAST(SFRSTCR_CAMP_OVER AS STRING) AS SFRSTCR_CAMP_OVER
    ,CAST(SFRSTCR_USER AS STRING) AS SFRSTCR_USER
    ,CAST(SFRSTCR_DEGC_OVER AS STRING) AS SFRSTCR_DEGC_OVER
    ,CAST(SFRSTCR_PROG_OVER AS STRING) AS SFRSTCR_PROG_OVER
    ,CAST(SFRSTCR_LAST_ATTEND AS TIMESTAMP) AS SFRSTCR_LAST_ATTEND
    ,CAST(SFRSTCR_GCMT_CODE AS STRING) AS SFRSTCR_GCMT_CODE
    ,CAST(SFRSTCR_DATA_ORIGIN AS STRING) AS SFRSTCR_DATA_ORIGIN
    ,CAST(SFRSTCR_ASSESS_ACTIVITY_DATE AS TIMESTAMP) AS SFRSTCR_ASSESS_ACTIVITY_DATE
    ,CAST(SFRSTCR_DEPT_OVER AS STRING) AS SFRSTCR_DEPT_OVER
    ,CAST(SFRSTCR_ATTS_OVER AS STRING) AS SFRSTCR_ATTS_OVER
    ,CAST(SFRSTCR_CHRT_OVER AS STRING) AS SFRSTCR_CHRT_OVER
    ,CAST(SFRSTCR_RMSG_CDE AS STRING) AS SFRSTCR_RMSG_CDE
    ,CAST(SFRSTCR_WL_PRIORITY AS STRING) AS SFRSTCR_WL_PRIORITY
    ,CAST(SFRSTCR_WL_PRIORITY_ORIG AS STRING) AS SFRSTCR_WL_PRIORITY_ORIG
    ,CAST(SFRSTCR_GRDE_CODE_INCMP_FINAL AS STRING) AS SFRSTCR_GRDE_CODE_INCMP_FINAL
    ,CAST(SFRSTCR_INCOMPLETE_EXT_DATE AS STRING) AS SFRSTCR_INCOMPLETE_EXT_DATE
    ,CAST(SFRSTCR_MEXC_OVER AS STRING) AS SFRSTCR_MEXC_OVER
FROM
    {}
ORDER BY
    SFRSTCR_PIDM
""".format(tmp_tbl_name)

# COMMAND ----------

#create table para primera ejecucion
spark.sql(f"""
CREATE TABLE IF NOT EXISTS 
{schema+silver_tbl_name}
( ID_PERSONA INT
,SFRSTCR_CRN INT
,SFRSTCR_STSP_KEY_SEQUENCE INT
,SFRSTCR_TERM_CODE INT
,SFRSTCR_RSTS_CODE STRING
,SFRSTCR_CLASS_SORT_KEY INT
,SFRSTCR_REG_SEQ INT
,SFRSTCR_PTRM_CODE STRING
,SFRSTCR_RSTS_DATE TIMESTAMP
,SFRSTCR_ERROR_FLAG STRING
,SFRSTCR_MESSAGE STRING
,SFRSTCR_BILL_HR DOUBLE
,SFRSTCR_WAIV_HR DOUBLE
,SFRSTCR_CREDIT_HR DOUBLE
,SFRSTCR_BILL_HR_HOLD DOUBLE
,SFRSTCR_CREDIT_HR_HOLD DOUBLE
,SFRSTCR_GMOD_CODE STRING
,SFRSTCR_GRDE_CODE STRING
,SFRSTCR_GRDE_CODE_MID STRING
,SFRSTCR_GRDE_DATE TIMESTAMP
,SFRSTCR_DUPL_OVER STRING
,SFRSTCR_LINK_OVER STRING
,SFRSTCR_CORQ_OVER STRING
,SFRSTCR_PREQ_OVER STRING
,SFRSTCR_TIME_OVER STRING
,SFRSTCR_CAPC_OVER STRING
,SFRSTCR_LEVL_OVER STRING
,SFRSTCR_COLL_OVER STRING
,SFRSTCR_MAJR_OVER STRING
,SFRSTCR_CLAS_OVER STRING
,SFRSTCR_APPR_OVER STRING
,SFRSTCR_APPR_RECEIVED_IND STRING
,SFRSTCR_ADD_DATE TIMESTAMP
,SFRSTCR_ACTIVITY_DATE TIMESTAMP
,SFRSTCR_LEVL_CODE STRING
,SFRSTCR_CAMP_CODE INT
,SFRSTCR_RESERVED_KEY STRING
,SFRSTCR_ATTEND_HR DOUBLE
,SFRSTCR_REPT_OVER STRING
,SFRSTCR_RPTH_OVER STRING
,SFRSTCR_TEST_OVER STRING
,SFRSTCR_CAMP_OVER STRING
,SFRSTCR_USER STRING
,SFRSTCR_DEGC_OVER STRING
,SFRSTCR_PROG_OVER STRING
,SFRSTCR_LAST_ATTEND TIMESTAMP
,SFRSTCR_GCMT_CODE STRING
,SFRSTCR_DATA_ORIGIN STRING
,SFRSTCR_ASSESS_ACTIVITY_DATE TIMESTAMP
,SFRSTCR_DEPT_OVER STRING
,SFRSTCR_ATTS_OVER STRING
,SFRSTCR_CHRT_OVER STRING
,SFRSTCR_RMSG_CDE STRING
,SFRSTCR_WL_PRIORITY STRING
,SFRSTCR_WL_PRIORITY_ORIG STRING
,SFRSTCR_GRDE_CODE_INCMP_FINAL STRING
,SFRSTCR_INCOMPLETE_EXT_DATE STRING
,SFRSTCR_MEXC_OVER STRING) 
USING delta PARTITIONED BY ({partition_field})
LOCATION '{delta_tbl}' 
TBLPROPERTIES ( 'delta.minReaderVersion' = '1', 'delta.minWriterVersion' = '2') 
""")

# COMMAND ----------

# obtengo los periodos a updatear en la tabla final
l_per_over = spark.sql(f"""
SELECT DISTINCT
    a.{partition_field}
FROM
    (SELECT DISTINCT {partition_field} FROM ({query_q})) a
LEFT JOIN
    (SELECT DISTINCT {partition_field} FROM {schema+silver_tbl_name}) b
ON
    a.{partition_field} = b.{partition_field}
WHERE
    b.{partition_field} IS NOT NULL
ORDER BY a.{partition_field}
                       """)
for i, per in enumerate(l_per_over.collect()):
    if i == 0:
        l_per = str(per[0])
    else :
        l_per = l_per + ',' + str(per[0])

# COMMAND ----------

# obtengo los datos de periodos a updatear en la tabla final
if len(l_per) > 0:
    d_table_update = spark.sql(f"""
    SELECT 
        a.*
    FROM
        ({query_q}) a
    WHERE
        a.{partition_field} IN ({l_per})
    ORDER BY a.{partition_field}
                           """)

# COMMAND ----------

#obtengo los datos a insertar en la tabla
if len(l_per) > 0:
    d_table_insert = spark.sql(f"""
    SELECT 
        a.*
    FROM
        ({query_q}) a
    WHERE
        a.{partition_field} NOT IN ({l_per})
    ORDER BY a.{partition_field}
                           """)
else:
    d_table_insert = spark.sql(f"""
    SELECT 
        a.*
    FROM
        ({query_q}) a
    ORDER BY a.{partition_field}
                           """)

# COMMAND ----------

#aqui se declaran de manera standar los campos necesarios para la generacion de los logs de metadata y lineage
stage_id = "001"
zone = "SILVER"
entity_name = tbl
applicant_id = "ESTUDIANTES_CURSO"
description = "Carga de tabla para modelo silver de estudiantes - curso"
business_domain = "Estudiantes_curso"
business_subdomain = "Estudiantes_curso"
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
step_load_records = 0
if d_table_insert.count() > 0:
    step_load_records = step_load_records + d_table_insert.count()
if len(l_per) > 0:
    step_load_records = step_load_records + d_table_update.count()

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA  IF NOT EXISTS  silver

# COMMAND ----------


if d_table_insert.count() > 0:
    d_table_insert.write.format("delta").partitionBy(partition_field).mode("append").option("overwriteSchema", "true").option("mergeSchema", "true") \
    .option("path", delta_tbl).saveAsTable(schema+silver_tbl_name)
if len(l_per) > 0:
    d_table_update.write.format("delta").partitionBy(partition_field).mode("overwrite").option("mergeSchema", "true")\
    .option("path", delta_tbl).option("replaceWhere", f"{partition_field} in ({l_per})").saveAsTable(schema+silver_tbl_name)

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