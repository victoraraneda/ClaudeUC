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

tbl = "SGBSTDN"
tbl_silver = "EVENTO"
raw_schema = "SATURN"
partition_field = "COD_PERIODO"
l_per = ''
file_routhe = "dbfs:/mnt/lakehouse-bronze/ORACLE/TITULO_GRADO/{}/{}/".format(raw_schema, tbl)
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
    SGBSTDN_PIDM AS ID_PERSONA
    ,CAST(SGBSTDN_TERM_CODE_EFF AS STRING) AS COD_PERIODO
    ,CAST(SGBSTDN_STST_CODE AS STRING) AS VIGENCIA
    ,CAST(SGBSTDN_RATE_CODE AS STRING) AS COD_RATE
    ,CAST(SGBSTDN_LEVL_CODE AS STRING) AS SGBSTDN_LEVL_CODE
    ,CAST(SGBSTDN_STYP_CODE AS STRING) AS SGBSTDN_STYP_CODE
    ,CAST(SGBSTDN_TERM_CODE_MATRIC AS STRING) AS SGBSTDN_TERM_CODE_MATRIC
    ,CAST(SGBSTDN_TERM_CODE_ADMIT AS STRING) AS SGBSTDN_TERM_CODE_ADMIT
    ,CAST(SGBSTDN_EXP_GRAD_DATE AS STRING) AS SGBSTDN_EXP_GRAD_DATE
    ,CAST(SGBSTDN_CAMP_CODE AS STRING) AS SGBSTDN_CAMP_CODE
    ,CAST(SGBSTDN_FULL_PART_IND AS STRING) AS SGBSTDN_FULL_PART_IND
    ,CAST(SGBSTDN_SESS_CODE AS STRING) AS SGBSTDN_SESS_CODE
    ,CAST(SGBSTDN_RESD_CODE AS STRING) AS SGBSTDN_RESD_CODE
    ,CAST(SGBSTDN_COLL_CODE_1 AS STRING) AS SGBSTDN_COLL_CODE_1
    ,CAST(SGBSTDN_DEGC_CODE_1 AS STRING) AS SGBSTDN_DEGC_CODE_1
    ,CAST(SGBSTDN_MAJR_CODE_1 AS STRING) AS SGBSTDN_MAJR_CODE_1
    ,CAST(SGBSTDN_MAJR_CODE_MINR_1 AS STRING) AS SGBSTDN_MAJR_CODE_MINR_1
    ,CAST(SGBSTDN_MAJR_CODE_MINR_1_2 AS STRING) AS SGBSTDN_MAJR_CODE_MINR_1_2
    ,CAST(SGBSTDN_MAJR_CODE_CONC_1 AS STRING) AS SGBSTDN_MAJR_CODE_CONC_1
    ,CAST(SGBSTDN_MAJR_CODE_CONC_1_2 AS STRING) AS SGBSTDN_MAJR_CODE_CONC_1_2
    ,CAST(SGBSTDN_MAJR_CODE_CONC_1_3 AS STRING) AS SGBSTDN_MAJR_CODE_CONC_1_3
    ,CAST(SGBSTDN_COLL_CODE_2 AS STRING) AS SGBSTDN_COLL_CODE_2
    ,CAST(SGBSTDN_DEGC_CODE_2 AS STRING) AS SGBSTDN_DEGC_CODE_2
    ,CAST(SGBSTDN_MAJR_CODE_2 AS STRING) AS SGBSTDN_MAJR_CODE_2
    ,CAST(SGBSTDN_MAJR_CODE_MINR_2 AS STRING) AS SGBSTDN_MAJR_CODE_MINR_2
    ,CAST(SGBSTDN_MAJR_CODE_MINR_2_2 AS STRING) AS SGBSTDN_MAJR_CODE_MINR_2_2
    ,CAST(SGBSTDN_MAJR_CODE_CONC_2 AS STRING) AS SGBSTDN_MAJR_CODE_CONC_2
    ,CAST(SGBSTDN_MAJR_CODE_CONC_2_2 AS STRING) AS SGBSTDN_MAJR_CODE_CONC_2_2
    ,CAST(SGBSTDN_MAJR_CODE_CONC_2_3 AS STRING) AS SGBSTDN_MAJR_CODE_CONC_2_3
    ,CAST(SGBSTDN_ORSN_CODE AS STRING) AS SGBSTDN_ORSN_CODE
    ,CAST(SGBSTDN_PRAC_CODE AS STRING) AS SGBSTDN_PRAC_CODE
    ,CAST(SGBSTDN_ADVR_PIDM AS STRING) AS SGBSTDN_ADVR_PIDM
    ,CAST(SGBSTDN_GRAD_CREDIT_APPR_IND AS STRING) AS SGBSTDN_GRAD_CREDIT_APPR_IND
    ,CAST(SGBSTDN_CAPL_CODE AS STRING) AS SGBSTDN_CAPL_CODE
    ,CAST(SGBSTDN_LEAV_CODE AS STRING) AS SGBSTDN_LEAV_CODE
    ,CAST(SGBSTDN_LEAV_FROM_DATE AS STRING) AS SGBSTDN_LEAV_FROM_DATE
    ,CAST(SGBSTDN_LEAV_TO_DATE AS STRING) AS SGBSTDN_LEAV_TO_DATE
    ,CAST(SGBSTDN_ASTD_CODE AS STRING) AS SGBSTDN_ASTD_CODE
    ,CAST(SGBSTDN_TERM_CODE_ASTD AS STRING) AS SGBSTDN_TERM_CODE_ASTD
    ,SGBSTDN_ACTIVITY_DATE
    ,CAST(SGBSTDN_MAJR_CODE_1_2 AS STRING) AS SGBSTDN_MAJR_CODE_1_2
    ,CAST(SGBSTDN_MAJR_CODE_2_2 AS STRING) AS SGBSTDN_MAJR_CODE_2_2
    ,CAST(SGBSTDN_EDLV_CODE AS STRING) AS SGBSTDN_EDLV_CODE
    ,CAST(SGBSTDN_INCM_CODE AS STRING) AS SGBSTDN_INCM_CODE
    ,CAST(SGBSTDN_ADMT_CODE AS STRING) AS SGBSTDN_ADMT_CODE
    ,CAST(SGBSTDN_EMEX_CODE AS STRING) AS SGBSTDN_EMEX_CODE
    ,CAST(SGBSTDN_APRN_CODE AS STRING) AS SGBSTDN_APRN_CODE
    ,CAST(SGBSTDN_TRCN_CODE AS STRING) AS SGBSTDN_TRCN_CODE
    ,CAST(SGBSTDN_GAIN_CODE AS STRING) AS SGBSTDN_GAIN_CODE
    ,CAST(SGBSTDN_VOED_CODE AS STRING) AS SGBSTDN_VOED_CODE
    ,CAST(SGBSTDN_BLCK_CODE AS STRING) AS SGBSTDN_BLCK_CODE
    ,CAST(SGBSTDN_TERM_CODE_GRAD AS STRING) AS SGBSTDN_TERM_CODE_GRAD
    ,CAST(SGBSTDN_ACYR_CODE AS STRING) AS SGBSTDN_ACYR_CODE
    ,CAST(SGBSTDN_DEPT_CODE AS STRING) AS SGBSTDN_DEPT_CODE
    ,CAST(SGBSTDN_SITE_CODE AS STRING) AS SGBSTDN_SITE_CODE
    ,CAST(SGBSTDN_DEPT_CODE_2 AS STRING) AS SGBSTDN_DEPT_CODE_2
    ,CAST(SGBSTDN_EGOL_CODE AS STRING) AS SGBSTDN_EGOL_CODE
    ,CAST(SGBSTDN_DEGC_CODE_DUAL AS STRING) AS SGBSTDN_DEGC_CODE_DUAL
    ,CAST(SGBSTDN_LEVL_CODE_DUAL AS STRING) AS SGBSTDN_LEVL_CODE_DUAL
    ,CAST(SGBSTDN_DEPT_CODE_DUAL AS STRING) AS SGBSTDN_DEPT_CODE_DUAL
    ,CAST(SGBSTDN_COLL_CODE_DUAL AS STRING) AS SGBSTDN_COLL_CODE_DUAL
    ,CAST(SGBSTDN_MAJR_CODE_DUAL AS STRING) AS SGBSTDN_MAJR_CODE_DUAL
    ,CAST(SGBSTDN_BSKL_CODE AS STRING) AS SGBSTDN_BSKL_CODE
    ,CAST(SGBSTDN_PRIM_ROLL_IND AS STRING) AS SGBSTDN_PRIM_ROLL_IND
    ,CAST(SGBSTDN_PROGRAM_1 AS STRING) AS SGBSTDN_PROGRAM_1
    ,CAST(SGBSTDN_TERM_CODE_CTLG_1 AS STRING) AS SGBSTDN_TERM_CODE_CTLG_1
    ,CAST(SGBSTDN_DEPT_CODE_1_2 AS STRING) AS SGBSTDN_DEPT_CODE_1_2
    ,CAST(SGBSTDN_MAJR_CODE_CONC_121 AS STRING) AS SGBSTDN_MAJR_CODE_CONC_121
    ,CAST(SGBSTDN_MAJR_CODE_CONC_122 AS STRING) AS SGBSTDN_MAJR_CODE_CONC_122
    ,CAST(SGBSTDN_MAJR_CODE_CONC_123 AS STRING) AS SGBSTDN_MAJR_CODE_CONC_123
    ,CAST(SGBSTDN_SECD_ROLL_IND AS STRING) AS SGBSTDN_SECD_ROLL_IND
    ,CAST(SGBSTDN_TERM_CODE_ADMIT_2 AS STRING) AS SGBSTDN_TERM_CODE_ADMIT_2
    ,CAST(SGBSTDN_ADMT_CODE_2 AS STRING) AS SGBSTDN_ADMT_CODE_2
    ,CAST(SGBSTDN_PROGRAM_2 AS STRING) AS SGBSTDN_PROGRAM_2
    ,CAST(SGBSTDN_TERM_CODE_CTLG_2 AS STRING) AS SGBSTDN_TERM_CODE_CTLG_2
    ,CAST(SGBSTDN_LEVL_CODE_2 AS STRING) AS SGBSTDN_LEVL_CODE_2
    ,CAST(SGBSTDN_CAMP_CODE_2 AS STRING) AS SGBSTDN_CAMP_CODE_2
    ,CAST(SGBSTDN_DEPT_CODE_2_2 AS STRING) AS SGBSTDN_DEPT_CODE_2_2
    ,CAST(SGBSTDN_MAJR_CODE_CONC_221 AS STRING) AS SGBSTDN_MAJR_CODE_CONC_221
    ,CAST(SGBSTDN_MAJR_CODE_CONC_222 AS STRING) AS SGBSTDN_MAJR_CODE_CONC_222
    ,CAST(SGBSTDN_MAJR_CODE_CONC_223 AS STRING) AS SGBSTDN_MAJR_CODE_CONC_223
    ,CAST(SGBSTDN_CURR_RULE_1 AS STRING) AS SGBSTDN_CURR_RULE_1
    ,CAST(SGBSTDN_CMJR_RULE_1_1 AS STRING) AS SGBSTDN_CMJR_RULE_1_1
    ,CAST(SGBSTDN_CCON_RULE_11_1 AS STRING) AS SGBSTDN_CCON_RULE_11_1
    ,CAST(SGBSTDN_CCON_RULE_11_2 AS STRING) AS SGBSTDN_CCON_RULE_11_2
    ,CAST(SGBSTDN_CCON_RULE_11_3 AS STRING) AS SGBSTDN_CCON_RULE_11_3
    ,CAST(SGBSTDN_CMJR_RULE_1_2 AS STRING) AS SGBSTDN_CMJR_RULE_1_2
    ,CAST(SGBSTDN_CCON_RULE_12_1 AS STRING) AS SGBSTDN_CCON_RULE_12_1
    ,CAST(SGBSTDN_CCON_RULE_12_2 AS STRING) AS SGBSTDN_CCON_RULE_12_2
    ,CAST(SGBSTDN_CCON_RULE_12_3 AS STRING) AS SGBSTDN_CCON_RULE_12_3
    ,CAST(SGBSTDN_CMNR_RULE_1_1 AS STRING) AS SGBSTDN_CMNR_RULE_1_1
    ,CAST(SGBSTDN_CMNR_RULE_1_2 AS STRING) AS SGBSTDN_CMNR_RULE_1_2
    ,CAST(SGBSTDN_CURR_RULE_2 AS STRING) AS SGBSTDN_CURR_RULE_2
    ,CAST(SGBSTDN_CMJR_RULE_2_1 AS STRING) AS SGBSTDN_CMJR_RULE_2_1
    ,CAST(SGBSTDN_CCON_RULE_21_1 AS STRING) AS SGBSTDN_CCON_RULE_21_1
    ,CAST(SGBSTDN_CCON_RULE_21_2 AS STRING) AS SGBSTDN_CCON_RULE_21_2
    ,CAST(SGBSTDN_CCON_RULE_21_3 AS STRING) AS SGBSTDN_CCON_RULE_21_3
    ,CAST(SGBSTDN_CMJR_RULE_2_2 AS STRING) AS SGBSTDN_CMJR_RULE_2_2
    ,CAST(SGBSTDN_CCON_RULE_22_1 AS STRING) AS SGBSTDN_CCON_RULE_22_1
    ,CAST(SGBSTDN_CCON_RULE_22_2 AS STRING) AS SGBSTDN_CCON_RULE_22_2
    ,CAST(SGBSTDN_CCON_RULE_22_3 AS STRING) AS SGBSTDN_CCON_RULE_22_3
    ,CAST(SGBSTDN_CMNR_RULE_2_1 AS STRING) AS SGBSTDN_CMNR_RULE_2_1
    ,CAST(SGBSTDN_CMNR_RULE_2_2 AS STRING) AS SGBSTDN_CMNR_RULE_2_2
    ,CAST(SGBSTDN_PREV_CODE AS STRING) AS SGBSTDN_PREV_CODE
    ,CAST(SGBSTDN_TERM_CODE_PREV AS STRING) AS SGBSTDN_TERM_CODE_PREV
    ,CAST(SGBSTDN_CAST_CODE AS STRING) AS SGBSTDN_CAST_CODE
    ,CAST(SGBSTDN_TERM_CODE_CAST AS STRING) AS SGBSTDN_TERM_CODE_CAST
    ,CAST(SGBSTDN_DATA_ORIGIN AS STRING) AS SGBSTDN_DATA_ORIGIN
    ,CAST(SGBSTDN_USER_ID AS STRING) AS SGBSTDN_USER_ID
    ,CAST(SGBSTDN_SCPC_CODE AS STRING) AS SGBSTDN_SCPC_CODE
FROM
    {}
ORDER BY
    SGBSTDN_PIDM
""".format(tmp_tbl_name)

# COMMAND ----------

#create table para primera ejecucion
spark.sql(f"""
CREATE TABLE IF NOT EXISTS 
{schema+silver_tbl_name}
( ID_PERSONA INT
,COD_PERIODO STRING
,VIGENCIA STRING
,COD_RATE STRING
,SGBSTDN_LEVL_CODE STRING
,SGBSTDN_STYP_CODE STRING
,SGBSTDN_TERM_CODE_MATRIC STRING
,SGBSTDN_TERM_CODE_ADMIT STRING
,SGBSTDN_EXP_GRAD_DATE STRING
,SGBSTDN_CAMP_CODE STRING
,SGBSTDN_FULL_PART_IND STRING
,SGBSTDN_SESS_CODE STRING
,SGBSTDN_RESD_CODE STRING
,SGBSTDN_COLL_CODE_1 STRING
,SGBSTDN_DEGC_CODE_1 STRING
,SGBSTDN_MAJR_CODE_1 STRING
,SGBSTDN_MAJR_CODE_MINR_1 STRING
,SGBSTDN_MAJR_CODE_MINR_1_2 STRING
,SGBSTDN_MAJR_CODE_CONC_1 STRING
,SGBSTDN_MAJR_CODE_CONC_1_2 STRING
,SGBSTDN_MAJR_CODE_CONC_1_3 STRING
,SGBSTDN_COLL_CODE_2 STRING
,SGBSTDN_DEGC_CODE_2 STRING
,SGBSTDN_MAJR_CODE_2 STRING
,SGBSTDN_MAJR_CODE_MINR_2 STRING
,SGBSTDN_MAJR_CODE_MINR_2_2 STRING
,SGBSTDN_MAJR_CODE_CONC_2 STRING
,SGBSTDN_MAJR_CODE_CONC_2_2 STRING
,SGBSTDN_MAJR_CODE_CONC_2_3 STRING
,SGBSTDN_ORSN_CODE STRING
,SGBSTDN_PRAC_CODE STRING
,SGBSTDN_ADVR_PIDM STRING
,SGBSTDN_GRAD_CREDIT_APPR_IND STRING
,SGBSTDN_CAPL_CODE STRING
,SGBSTDN_LEAV_CODE STRING
,SGBSTDN_LEAV_FROM_DATE STRING
,SGBSTDN_LEAV_TO_DATE STRING
,SGBSTDN_ASTD_CODE STRING
,SGBSTDN_TERM_CODE_ASTD STRING
,SGBSTDN_ACTIVITY_DATE Timestamp
,SGBSTDN_MAJR_CODE_1_2 STRING
,SGBSTDN_MAJR_CODE_2_2 STRING
,SGBSTDN_EDLV_CODE STRING
,SGBSTDN_INCM_CODE STRING
,SGBSTDN_ADMT_CODE STRING
,SGBSTDN_EMEX_CODE STRING
,SGBSTDN_APRN_CODE STRING
,SGBSTDN_TRCN_CODE STRING
,SGBSTDN_GAIN_CODE STRING
,SGBSTDN_VOED_CODE STRING
,SGBSTDN_BLCK_CODE STRING
,SGBSTDN_TERM_CODE_GRAD STRING
,SGBSTDN_ACYR_CODE STRING
,SGBSTDN_DEPT_CODE STRING
,SGBSTDN_SITE_CODE STRING
,SGBSTDN_DEPT_CODE_2 STRING
,SGBSTDN_EGOL_CODE STRING
,SGBSTDN_DEGC_CODE_DUAL STRING
,SGBSTDN_LEVL_CODE_DUAL STRING
,SGBSTDN_DEPT_CODE_DUAL STRING
,SGBSTDN_COLL_CODE_DUAL STRING
,SGBSTDN_MAJR_CODE_DUAL STRING
,SGBSTDN_BSKL_CODE STRING
,SGBSTDN_PRIM_ROLL_IND STRING
,SGBSTDN_PROGRAM_1 STRING
,SGBSTDN_TERM_CODE_CTLG_1 STRING
,SGBSTDN_DEPT_CODE_1_2 STRING
,SGBSTDN_MAJR_CODE_CONC_121 STRING
,SGBSTDN_MAJR_CODE_CONC_122 STRING
,SGBSTDN_MAJR_CODE_CONC_123 STRING
,SGBSTDN_SECD_ROLL_IND STRING
,SGBSTDN_TERM_CODE_ADMIT_2 STRING
,SGBSTDN_ADMT_CODE_2 STRING
,SGBSTDN_PROGRAM_2 STRING
,SGBSTDN_TERM_CODE_CTLG_2 STRING
,SGBSTDN_LEVL_CODE_2 STRING
,SGBSTDN_CAMP_CODE_2 STRING
,SGBSTDN_DEPT_CODE_2_2 STRING
,SGBSTDN_MAJR_CODE_CONC_221 STRING
,SGBSTDN_MAJR_CODE_CONC_222 STRING
,SGBSTDN_MAJR_CODE_CONC_223 STRING
,SGBSTDN_CURR_RULE_1 STRING
,SGBSTDN_CMJR_RULE_1_1 STRING
,SGBSTDN_CCON_RULE_11_1 STRING
,SGBSTDN_CCON_RULE_11_2 STRING
,SGBSTDN_CCON_RULE_11_3 STRING
,SGBSTDN_CMJR_RULE_1_2 STRING
,SGBSTDN_CCON_RULE_12_1 STRING
,SGBSTDN_CCON_RULE_12_2 STRING
,SGBSTDN_CCON_RULE_12_3 STRING
,SGBSTDN_CMNR_RULE_1_1 STRING
,SGBSTDN_CMNR_RULE_1_2 STRING
,SGBSTDN_CURR_RULE_2 STRING
,SGBSTDN_CMJR_RULE_2_1 STRING
,SGBSTDN_CCON_RULE_21_1 STRING
,SGBSTDN_CCON_RULE_21_2 STRING
,SGBSTDN_CCON_RULE_21_3 STRING
,SGBSTDN_CMJR_RULE_2_2 STRING
,SGBSTDN_CCON_RULE_22_1 STRING
,SGBSTDN_CCON_RULE_22_2 STRING
,SGBSTDN_CCON_RULE_22_3 STRING
,SGBSTDN_CMNR_RULE_2_1 STRING
,SGBSTDN_CMNR_RULE_2_2 STRING
,SGBSTDN_PREV_CODE STRING
,SGBSTDN_TERM_CODE_PREV STRING
,SGBSTDN_CAST_CODE STRING
,SGBSTDN_TERM_CODE_CAST STRING
,SGBSTDN_DATA_ORIGIN STRING
,SGBSTDN_USER_ID STRING
,SGBSTDN_SCPC_CODE STRING)
USING delta PARTITIONED BY ({partition_field})
LOCATION '{delta_tbl}' TBLPROPERTIES ( 'delta.minReaderVersion' = '1', 'delta.minWriterVersion' = '2')   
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