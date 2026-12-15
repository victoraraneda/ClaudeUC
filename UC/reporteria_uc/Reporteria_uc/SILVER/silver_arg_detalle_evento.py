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

tbl = "SORLFOS"
tbl_silver = "DETALLE_EVENTO"
raw_schema = "SATURN"
partition_field = "COD_PERIODO"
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

# Creacion tabla temporal
df.createOrReplaceTempView(tmp_tbl_name)

# COMMAND ----------

query_q = """
SELECT
    CAST(SORLFOS_TERM_CODE AS INT) AS COD_PERIODO
    ,CAST(SORLFOS_CSTS_CODE AS STRING) AS COD_SITUACION_ACADEMICA
    ,CAST(SORLFOS_CACT_CODE AS STRING) AS COD_ESTADO
    ,CAST(SORLFOS_MAJR_CODE AS STRING) AS COD_CARRERA
    ,CAST(SORLFOS_LCUR_SEQNO AS INT) AS COD_CURRICULUM
    ,CAST(SORLFOS_LFST_CODE AS STRING) AS FLAG_MAJOR
    ,CAST(SORLFOS_PIDM AS INT) AS ID_PERSONA
    ,CAST(SORLFOS_END_DATE AS TIMESTAMP) AS FCH_FIN
    ,CAST(SORLFOS_SEQNO AS INT) AS SORLFOS_SEQNO
    ,CAST(SORLFOS_PRIORITY_NO AS INT) AS SORLFOS_PRIORITY_NO
    ,CAST(SORLFOS_DATA_ORIGIN AS STRING) AS SORLFOS_DATA_ORIGIN
    ,CAST(SORLFOS_USER_ID AS STRING) AS SORLFOS_USER_ID
    ,CAST(SORLFOS_ACTIVITY_DATE AS TIMESTAMP) AS SORLFOS_ACTIVITY_DATE
    ,CAST(SORLFOS_TERM_CODE_CTLG AS INT) AS SORLFOS_TERM_CODE_CTLG
    ,CAST(SORLFOS_TERM_CODE_END AS INT) AS SORLFOS_TERM_CODE_END
    ,CAST(SORLFOS_DEPT_CODE AS STRING) AS SORLFOS_DEPT_CODE
    ,CAST(SORLFOS_MAJR_CODE_ATTACH AS STRING) AS SORLFOS_MAJR_CODE_ATTACH
    ,CAST(SORLFOS_LFOS_RULE AS INT) AS SORLFOS_LFOS_RULE
    ,CAST(SORLFOS_CONC_ATTACH_RULE AS INT) AS SORLFOS_CONC_ATTACH_RULE
    ,CAST(SORLFOS_START_DATE AS TIMESTAMP) AS SORLFOS_START_DATE
    ,CAST(SORLFOS_TMST_CODE AS STRING) AS SORLFOS_TMST_CODE
    ,CAST(SORLFOS_ROLLED_SEQNO AS INT) AS SORLFOS_ROLLED_SEQNO
    ,CAST(SORLFOS_USER_ID_UPDATE AS STRING) AS SORLFOS_USER_ID_UPDATE
    ,CAST(SORLFOS_ACTIVITY_DATE_UPDATE AS TIMESTAMP) AS SORLFOS_ACTIVITY_DATE_UPDATE
    ,CAST(SORLFOS_CURRENT_CDE AS STRING) AS SORLFOS_CURRENT_CDE
FROM
    {}
ORDER BY
    SORLFOS_LCUR_SEQNO
""".format(tmp_tbl_name)

# COMMAND ----------

#create table para primera ejecucion
spark.sql(f"""
CREATE TABLE IF NOT EXISTS
{schema+silver_tbl_name}
( COD_PERIODO INT
, COD_SITUACION_ACADEMICA STRING
, COD_ESTADO STRING
, COD_CARRERA STRING
, COD_CURRICULUM INT
, FLAG_MAJOR STRING
, ID_PERSONA INT
, FCH_FIN TIMESTAMP
, SORLFOS_SEQNO INT
, SORLFOS_PRIORITY_NO	INT
, SORLFOS_DATA_ORIGIN	STRING
, SORLFOS_USER_ID	STRING
, SORLFOS_ACTIVITY_DATE	TIMESTAMP
, SORLFOS_TERM_CODE_CTLG	INT
, SORLFOS_TERM_CODE_END	INT
, SORLFOS_DEPT_CODE	STRING
, SORLFOS_MAJR_CODE_ATTACH	STRING
, SORLFOS_LFOS_RULE	INT
, SORLFOS_CONC_ATTACH_RULE	INT
, SORLFOS_START_DATE	TIMESTAMP
, SORLFOS_TMST_CODE	STRING
, SORLFOS_ROLLED_SEQNO	INT
, SORLFOS_USER_ID_UPDATE	STRING
, SORLFOS_ACTIVITY_DATE_UPDATE	TIMESTAMP
, SORLFOS_CURRENT_CDE	STRING) 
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