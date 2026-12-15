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

tbl = "SORLCUR"
tbl_silver = "CURRICULUM"
raw_schema = "SATURN"
partition_field = "PERIODO_CAMBIO"
l_per = ''
file_routhe = "dbfs:/mnt/lakehouse-bronze/ORACLE/ALUMNOS_VIG_NOVIG/{}/{}/".format(raw_schema, tbl)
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

file_location

# COMMAND ----------

# Creacion tabla temporal
df.createOrReplaceTempView(tmp_tbl_name)

# COMMAND ----------

query_q = """
SELECT
    CAST(SORLCUR_TERM_CODE_ADMIT AS INT) AS PERIODO_ADMISION
    ,CAST(SORLCUR_ADMT_CODE AS STRING) AS COD_VIA_ADMISION
    ,CAST(SORLCUR_CAMP_CODE AS INT) AS COD_CAMPUS
    ,CAST(SORLCUR_PROGRAM AS INT) AS COD_PROGRAMA
    ,CAST(SORLCUR_LEVL_CODE AS STRING) AS COD_NIVEL
    ,CAST(SORLCUR_COLL_CODE AS INT) AS COD_UA
    ,CAST(SORLCUR_DEGC_CODE AS INT) AS COD_GRADO
    ,CAST(SORLCUR_TERM_CODE_CTLG AS INT) AS PERIODO_CATALOGO
    ,CAST(SORLCUR_PIDM AS INT) AS ID_PERSONA
    ,CAST(SORLCUR_SEQNO AS INT) AS COD_CURRICULUM
    ,CAST(SORLCUR_LMOD_CODE AS STRING) AS FLAG_TITULADO
    ,CAST(SORLCUR_TERM_CODE AS INT) AS PERIODO_CAMBIO
    ,CAST(SORLCUR_KEY_SEQNO AS INT) AS SEQ_PLAN
    ,CAST(SORLCUR_PRIORITY_NO AS INT) AS PRIORIDAD
    ,CAST(SORLCUR_TERM_CODE_END AS INT) AS SORLCUR_TERM_CODE_END
    ,CAST(SORLCUR_ROLL_IND AS STRING) AS SORLCUR_ROLL_IND
    ,CAST(SORLCUR_CACT_CODE AS STRING) AS SORLCUR_CACT_CODE
    ,CAST(SORLCUR_USER_ID AS STRING) AS SORLCUR_USER_ID
    ,CAST(SORLCUR_DATA_ORIGIN AS STRING) AS SORLCUR_DATA_ORIGIN
    ,CAST(SORLCUR_ACTIVITY_DATE AS TIMESTAMP) AS SORLCUR_ACTIVITY_DATE
    ,CAST(SORLCUR_TERM_CODE_MATRIC AS STRING) AS SORLCUR_TERM_CODE_MATRIC
    ,CAST(SORLCUR_START_DATE AS STRING) AS SORLCUR_START_DATE
    ,CAST(SORLCUR_END_DATE AS TIMESTAMP) AS SORLCUR_END_DATE
    ,CAST(SORLCUR_CURR_RULE AS INT) AS SORLCUR_CURR_RULE
    ,CAST(SORLCUR_ROLLED_SEQNO AS STRING) AS SORLCUR_ROLLED_SEQNO
    ,CAST(SORLCUR_STYP_CODE AS STRING) AS SORLCUR_STYP_CODE
    ,CAST(SORLCUR_RATE_CODE AS STRING) AS SORLCUR_RATE_CODE
    ,CAST(SORLCUR_LEAV_CODE AS STRING) AS SORLCUR_LEAV_CODE
    ,CAST(SORLCUR_LEAV_FROM_DATE AS STRING) AS SORLCUR_LEAV_FROM_DATE
    ,CAST(SORLCUR_LEAV_TO_DATE AS STRING) AS SORLCUR_LEAV_TO_DATE
    ,CAST(SORLCUR_EXP_GRAD_DATE AS STRING) AS SORLCUR_EXP_GRAD_DATE
    ,CAST(SORLCUR_TERM_CODE_GRAD AS STRING) AS SORLCUR_TERM_CODE_GRAD
    ,CAST(SORLCUR_ACYR_CODE AS STRING) AS SORLCUR_ACYR_CODE
    ,CAST(SORLCUR_SITE_CODE AS STRING) AS SORLCUR_SITE_CODE
    ,CAST(SORLCUR_APPL_SEQNO AS STRING) AS SORLCUR_APPL_SEQNO
    ,CAST(SORLCUR_APPL_KEY_SEQNO AS STRING) AS SORLCUR_APPL_KEY_SEQNO
    ,CAST(SORLCUR_USER_ID_UPDATE AS STRING) AS SORLCUR_USER_ID_UPDATE
    ,CAST(SORLCUR_ACTIVITY_DATE_UPDATE AS TIMESTAMP) AS SORLCUR_ACTIVITY_DATE_UPDATE
    ,CAST(SORLCUR_GAPP_SEQNO AS STRING) AS SORLCUR_GAPP_SEQNO
    ,CAST(SORLCUR_CURRENT_CDE AS STRING) AS SORLCUR_CURRENT_CDE
FROM
    {}
ORDER BY
    SORLCUR_PIDM
""".format(tmp_tbl_name)

# COMMAND ----------

#create table para primera ejecucion
spark.sql(f"""
CREATE TABLE IF NOT EXISTS
{schema+silver_tbl_name}
( PERIODO_ADMISION INT
, COD_VIA_ADMISION STRING
, COD_CAMPUS INT
, COD_PROGRAMA INT
, COD_NIVEL STRING
, COD_UA INT
, COD_GRADO INT
, PERIODO_CATALOGO INT
, ID_PERSONA INT
, COD_CURRICULUM INT
, FLAG_TITULADO STRING
, PERIODO_CAMBIO INT
, SEQ_PLAN INT
, PRIORIDAD INT
, SORLCUR_TERM_CODE_END INT
, SORLCUR_ROLL_IND STRING
, SORLCUR_CACT_CODE STRING
, SORLCUR_USER_ID STRING
, SORLCUR_DATA_ORIGIN STRING
, SORLCUR_ACTIVITY_DATE TIMESTAMP
, SORLCUR_TERM_CODE_MATRIC STRING
, SORLCUR_START_DATE STRING
, SORLCUR_END_DATE TIMESTAMP
, SORLCUR_CURR_RULE INT
, SORLCUR_ROLLED_SEQNO STRING
, SORLCUR_STYP_CODE STRING
, SORLCUR_RATE_CODE STRING
, SORLCUR_LEAV_CODE STRING
, SORLCUR_LEAV_FROM_DATE STRING
, SORLCUR_LEAV_TO_DATE STRING
, SORLCUR_EXP_GRAD_DATE STRING
, SORLCUR_TERM_CODE_GRAD STRING
, SORLCUR_ACYR_CODE STRING
, SORLCUR_SITE_CODE STRING
, SORLCUR_APPL_SEQNO STRING
, SORLCUR_APPL_KEY_SEQNO STRING
, SORLCUR_USER_ID_UPDATE STRING
, SORLCUR_ACTIVITY_DATE_UPDATE TIMESTAMP
, SORLCUR_GAPP_SEQNO STRING
, SORLCUR_CURRENT_CDE STRING)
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
applicant_id = "ALUMNOS_REGULARES_SILVER"
description = "Carga de tabla para modelo silver de alumnos regulares"
business_domain = "Alumnos_regulares"
business_subdomain = "Alumnos_regulares"
business_usability = "Analisis and reporting"
business_engineer = [""]
business_owner = [""]
business_steward = [""]
business_origin_systems = ["SATURN", "BANINST1", "BANNER_UC"]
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
    d_table_insert.write.format("delta").partitionBy(partition_field).mode("append").option("overwriteSchema", "true").option("mergeSchema", "true")\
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