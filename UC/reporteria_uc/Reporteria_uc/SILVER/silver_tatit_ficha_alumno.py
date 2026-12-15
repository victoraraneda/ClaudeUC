# Databricks notebook source
# DBTITLE 1,Importacion de clases necesarias
#las clases de fechas se utilizan principalmente para dar formato a la fecha de ejecucion y para los logs
from datetime import date, datetime
#las librerias de pySpark se utilizan en el proceso de lectura de raw y guardado de tablas delta
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# COMMAND ----------

# DBTITLE 1,Fecha de ejecucion
#se crea un widget para escribir la fecha de ejecucion ondemand y recivir el parametro para su ejecucion programada
dbutils.widgets.text(name='fec_ejecucion', defaultValue='', label='fecha de ejecucion')
txt_fec_ejecucion = dbutils.widgets.get(name='fec_ejecucion')

# COMMAND ----------

# DBTITLE 1,Formato de fecha de ejecucion
#se formatea la fecha de ejecucion obtenida y se separa para generar la ruta al archivo raw de la tabla a leer
today = datetime.strptime(txt_fec_ejecucion, "%Y-%m-%d")
year = str(today.year)
month = str(today.month).zfill(2)
day = str(today.day).zfill(2)

# COMMAND ----------

# DBTITLE 1,Declaracion de variables proceso de lectura y carga de tabla
# Variables principalmente para generar la ruta de lectura de raw y guardado de tabla delta, ademas de algunas declaraciones para logs
tbl = "FICHA_ALUMNO"
raw_schema = "REGACAD"
partition_field = "ANIO_FICHA"
file_routhe = "dbfs:/mnt/lakehouse-bronze/ORACLE/TASA_TITULACION/{}/{}/".format(raw_schema, tbl)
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

# DBTITLE 1,Instancia de pySpark
spark = SparkSession.builder \
    .master("local") \
    .appName("ADMISION") \
    .config("spark.eventlog.enabled", "true") \
    .getOrCreate()

# COMMAND ----------

# DBTITLE 1,Lectura RAW
# Instancia de DataFrame desde archivo csv
df = spark.read.load(file_location, format=file_type, sep=delimiter, inferSchema=infer_schema, header="true" )

# COMMAND ----------

# Creacion tabla temporal
df.createOrReplaceTempView(tmp_tbl_name)


# COMMAND ----------

# DBTITLE 1,Generacion df tabla delta
#se crea proceso en sql para la lectura y formato de tabla en capa silver
ficha_alumno = spark.sql("""
                            SELECT 
                                COALESCE(b.ID_COLEGIO,-1)             AS ID_COLEGIO
                                ,a.COD_COLEGIO                      AS COD_COLEGIO
                                ,a.ANO_COLEGIO                      AS ANIO_COLEGIO
                                ,a.ANO_EGRESO_COLEGIO               AS ANIO_EGRESO_COLEGIO
                                ,a.ANO_FICHA                        AS ANIO_FICHA
                                ,a.COD_ALUMNO                       AS COD_ALUMNO
                                ,a.COD_FICHA_ALUMNO                 AS COD_FICHA_ALUMNO
                                ,a.COD_PARAM_107_PERIODO_FICHA      AS COD_PERIODO_FICHA
                                ,a.COD_PARAM_153_NIVEL_EDUC_MADRE   AS COD_NIVEL_EDUCACIONAL_MADRE
                                ,a.COD_PARAM_153_NIVEL_EDUC_PADRE   AS COD_NIVEL_EDUCACIONAL_PADRE
                                ,a.COD_PARAM_16_TIPO_PREF           AS COD_PREFERENCIA_POSTULACION
                                ,a.COD_PARAM_171_CON_QUIEN_VIVE     AS COD_CON_QUIEN_VIVE
                                ,a.PROM_PAA                         AS PROM_PAA
                                ,a.PRUEBA_ESPECIAL                  AS PRUEBA_ESPECIAL
                                ,a.PRUEBA_PAA_HIST                  AS PRUEBA_PAA_HISTORIA
                                ,a.PRUEBA_PAA_MATEM                 AS PRUEBA_PAA_MATEM
                                ,a.PRUEBA_PAA_VERBAL                AS PRUEBA_PAA_VERBAL
                                ,a.PRUEBA_PAES_CIENC                AS PRUEBA_PAES_CIENC
                                ,a.PRUEBA_PAES_CLEC                 AS PRUEBA_PAES_CLEC
                                ,a.PRUEBA_PAES_HISCS                AS PRUEBA_PAES_HISCS
                                ,a.PRUEBA_PAES_MATM1                AS PRUEBA_PAES_MATM1
                                ,a.PRUEBA_PAES_MATM2                AS PRUEBA_PAES_MATM2
                                ,a.PRUEBA_PCE_BIOLOGIA              AS PRUEBA_PCE_BIOLOGIA
                                ,a.PRUEBA_PCE_CSS                   AS PRUEBA_PCE_CSS
                                ,a.PRUEBA_PCE_FISICA                AS PRUEBA_PCE_FISICA
                                ,a.PRUEBA_PCE_MATEM                 AS PRUEBA_PCE_MATEM
                                ,a.PRUEBA_PCE_QUIM                  AS PRUEBA_PCE_QUIM
                                ,a.PRUEBA_PSU_CIENCIA               AS PRUEBA_PSU_CIENCIA
                                ,a.PRUEBA_PSU_HIST_CSS              AS PRUEBA_PSU_HIST_CSS
                                ,a.PRUEBA_PSU_LENG_COMUNIC          AS PRUEBA_PSU_LENG_COMUNIC
                                ,a.PRUEBA_PSU_MATEM                 AS PRUEBA_PSU_MATEM
                                ,a.PTJE_NOTA_ENSEN_MEDIA            AS PTJE_NOTA_ENSEN_MEDIA
                                ,a.PTJE_POND_SELEC                  AS PTJE_POND_SELEC
                                ,a.PTJE_RANKING                     AS PTJE_RANKING
                                ,a.PUESTO                           AS PUESTO
                                ,a.RUT                              AS RUT
                                ,a.COD_PARAM_170_VIVEN_PADRES
                                ,a.NOM_FICHA_ALUMNO
                                ,a.PTJE_INGRESO
                            FROM 
                                {} a
                            LEFT JOIN
                                silver.mst_adm_colegio b
                            ON
                                a.COD_COLEGIO = b.COD_COLEGIO
                            AND
                                a.ANO_COLEGIO = B.ANIO_COLEGIO
                            WHERE
                                ANO_FICHA >= 2000
                            ORDER BY
                                COD_ALUMNO, COD_COLEGIO, ANO_COLEGIO
                             """.format(tmp_tbl_name))

# COMMAND ----------

query_q = """
                            SELECT 
                                COALESCE(b.ID_COLEGIO,-1)             AS ID_COLEGIO
                                ,a.COD_COLEGIO                      AS COD_COLEGIO
                                ,a.ANO_COLEGIO                      AS ANIO_COLEGIO
                                ,a.ANO_EGRESO_COLEGIO               AS ANIO_EGRESO_COLEGIO
                                ,a.ANO_FICHA                        AS ANIO_FICHA
                                ,a.COD_ALUMNO                       AS COD_ALUMNO
                                ,a.COD_FICHA_ALUMNO                 AS COD_FICHA_ALUMNO
                                ,a.COD_PARAM_107_PERIODO_FICHA      AS COD_PERIODO_FICHA
                                ,a.COD_PARAM_153_NIVEL_EDUC_MADRE   AS COD_NIVEL_EDUCACIONAL_MADRE
                                ,a.COD_PARAM_153_NIVEL_EDUC_PADRE   AS COD_NIVEL_EDUCACIONAL_PADRE
                                ,a.COD_PARAM_16_TIPO_PREF           AS COD_PREFERENCIA_POSTULACION
                                ,a.COD_PARAM_171_CON_QUIEN_VIVE     AS COD_CON_QUIEN_VIVE
                                ,a.PROM_PAA                         AS PROM_PAA
                                ,a.PRUEBA_ESPECIAL                  AS PRUEBA_ESPECIAL
                                ,a.PRUEBA_PAA_HIST                  AS PRUEBA_PAA_HISTORIA
                                ,a.PRUEBA_PAA_MATEM                 AS PRUEBA_PAA_MATEM
                                ,a.PRUEBA_PAA_VERBAL                AS PRUEBA_PAA_VERBAL
                                ,a.PRUEBA_PAES_CIENC                AS PRUEBA_PAES_CIENC
                                ,a.PRUEBA_PAES_CLEC                 AS PRUEBA_PAES_CLEC
                                ,a.PRUEBA_PAES_HISCS                AS PRUEBA_PAES_HISCS
                                ,a.PRUEBA_PAES_MATM1                AS PRUEBA_PAES_MATM1
                                ,a.PRUEBA_PAES_MATM2                AS PRUEBA_PAES_MATM2
                                ,a.PRUEBA_PCE_BIOLOGIA              AS PRUEBA_PCE_BIOLOGIA
                                ,a.PRUEBA_PCE_CSS                   AS PRUEBA_PCE_CSS
                                ,a.PRUEBA_PCE_FISICA                AS PRUEBA_PCE_FISICA
                                ,a.PRUEBA_PCE_MATEM                 AS PRUEBA_PCE_MATEM
                                ,a.PRUEBA_PCE_QUIM                  AS PRUEBA_PCE_QUIM
                                ,a.PRUEBA_PSU_CIENCIA               AS PRUEBA_PSU_CIENCIA
                                ,a.PRUEBA_PSU_HIST_CSS              AS PRUEBA_PSU_HIST_CSS
                                ,a.PRUEBA_PSU_LENG_COMUNIC          AS PRUEBA_PSU_LENG_COMUNIC
                                ,a.PRUEBA_PSU_MATEM                 AS PRUEBA_PSU_MATEM
                                ,a.PTJE_NOTA_ENSEN_MEDIA            AS PTJE_NOTA_ENSEN_MEDIA
                                ,a.PTJE_POND_SELEC                  AS PTJE_POND_SELEC
                                ,a.PTJE_RANKING                     AS PTJE_RANKING
                                ,a.PUESTO                           AS PUESTO
                                ,a.RUT                              AS RUT
                                ,a.COD_PARAM_170_VIVEN_PADRES
                                ,a.NOM_FICHA_ALUMNO
                                ,a.PTJE_INGRESO
                            FROM 
                                {} a
                            LEFT JOIN
                                silver.adm_colegio b
                            ON
                                a.COD_COLEGIO = b.COD_COLEGIO
                            AND
                                a.ANO_COLEGIO = B.ANIO_COLEGIO
                            WHERE
                                ANO_FICHA >= 2000
                            ORDER BY
                                COD_ALUMNO, COD_COLEGIO, ANO_COLEGIO
                             """.format(tmp_tbl_name)

# COMMAND ----------

# DBTITLE 1,Variables logs
#aqui se declaran de manera standar los campos necesarios para la generacion de los logs de metadata y lineage
stage_id = "001"
zone = "SILVER"
entity_name = tbl
applicant_id = "TASA_TITULACION"
description = "Carga de tabla para modelo silver de tasa titulacion"
business_domain = "TASA_TITULACION"
business_subdomain = "TASA_TITULACION"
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
step_load_records = ficha_alumno.count()

# COMMAND ----------

# DBTITLE 1,Creacion de esquema en catalogo DataBricks
# MAGIC %sql
# MAGIC CREATE SCHEMA  IF NOT EXISTS  silver

# COMMAND ----------

# DBTITLE 1,Guardado de tabla delta en ruta silver y registro en catalogo de DataBricks
delta_tbl = silver_routhe+silver_tbl_name
ficha_alumno.write.format("delta").partitionBy(partition_field).mode("overwrite").option("overwriteSchema", "true") \
    .option("path", delta_tbl).saveAsTable(schema+silver_tbl_name)

# COMMAND ----------

# DBTITLE 1,Variables de log
#principalmente variables de termino de ejecucion
end_process = datetime.now()
end_process_time = end_process.strftime("%Y-%m-%d %H:%M:%S")
dtime = start_process - end_process
elapsed_seconds_time = str(int(dtime.total_seconds()))
step_load_destination_file = delta_tbl
step_load_destination_table = schema+silver_tbl_name

# COMMAND ----------

# DBTITLE 1,Creacion de estructura de logs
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

# DBTITLE 1,Guardado de logs
metadata.write.format("delta").mode("overwrite").option("path", log_routhe+"/metadata.delta").save()
lineage.write.format("delta").mode("overwrite").option("path", log_routhe+"/lineage.delta").save()