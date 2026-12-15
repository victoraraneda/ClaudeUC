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

tbl = "TASA_RETENCION"
raw_pr = "HIST_ESTUDIANTES_PRE" ## cambiar si corresponde
raw_post = "HIST_ESTUDIANTES_POST" ## cambiar si corresponde
partition_field = "PERIODO_ACADEMICO" ## asumiendo
file_routhe_pr = "dbfs:/mnt/lakehouse-bronze/SHAREPOINT/TASA_RETENCION/CSV/{}/".format(raw_pr) ##cambiar
file_routhe_post = "dbfs:/mnt/lakehouse-bronze/SHAREPOINT/TASA_RETENCION/CSV/{}/".format(raw_post)
sep_routhe = "/" 
silver_routhe = "dbfs:/mnt/lakehouse-silver/ORACLE/"
silver_tbl_name = "MST_{}".format(tbl) ##cambiar si corresponde
raw_tbl_name = tbl
tmp_tbl_name_pr = "RAW_PR_{}".format(tbl)
tmp_tbl_name_post = "RAW_POST_{}".format(tbl)
extention = ".csv" ##cambiar si corresponde
unserscore = "_"
file_location_pr = file_routhe_pr+year+sep_routhe+month+sep_routhe+raw_pr+unserscore+year+unserscore+month+unserscore+day+extention ##cambiar si corresponde
file_location_post = file_routhe_post+year+sep_routhe+month+sep_routhe+raw_post+unserscore+year+unserscore+month+unserscore+day+extention ##cambiar si corresponde
file_type = "csv" ##cambiar si corresponde
infer_schema = "true"
delimiter = "\t" ##cambiar si corresponde
schema = "silver."

# COMMAND ----------

# DBTITLE 1,log
log_routhe = "dbfs:/mnt/lakehouse-silver/log/"+silver_tbl_name
start_process = datetime.now()
start_process_time = start_process.strftime("%Y-%m-%d %H:%M:%S")

# COMMAND ----------

spark = SparkSession.builder \
    .master("local") \
    .appName("TASA_RETENCION") \
    .config("spark.eventlog.enabled", "true") \
    .getOrCreate()

# COMMAND ----------

# Instancia de DataFrame desde archivo csv
df_pr = spark.read.load(file_location_pr, format=file_type, sep=delimiter, inferSchema=infer_schema, header="true" )
df_post = spark.read.load(file_location_post, format=file_type, sep=delimiter, inferSchema=infer_schema, header="true" )

# COMMAND ----------

# Creacion tabla temporal
df_pr.createOrReplaceTempView(tmp_tbl_name_pr)
df_post.createOrReplaceTempView(tmp_tbl_name_post)

# COMMAND ----------


d_table = spark.sql("""
                            SELECT 
                            PIDM AS ID_PERSONA
                            --,SEXO
                            ,AGNO_PER_ACAD AS PERIODO_ACADEMICO
                            ,AGNO_ACAD AS ANIO_ACADEMICO
                            ,COD_CARRERA
                            ,NOM_CARRERA_ABREV
                            ,SIT_CAUSA
                            ,NOM_SIT_CAUSA
                            ,AGNO_PER_ADM
                            ,AGNO_ADM
                            ,NIVEL_CARRERA
                            ,RUT
                            ,DV
                            ,NOMBRE
                            ,APELLIDO_PATERNO
                            ,APELLIDO_MATERNO
                            ,cod_pais_origen
                            ,cod_pais_nacionalidad
                            ,nom_pais_nac
                            --,cod_param
                            --,nom_param
                            --,cod_param.1 AS cod_param_1
                            --,nom_param.1 AS nom_param_1
                            ,ptje_pond_selec
                            ,ptje_nota_ensen_media
                            ,prueba_psu_leng_comunic
                            ,prueba_psu_matem
                            ,prueba_psu_hist_css
                            ,prueba_psu_ciencia
                            ,ptje_ranking
                            ,egreso
                            ,dependencia
                            ,region
                            ,generacion
                            ,preferencia
                            ,top10
                            ,percentil
                            ,cod_comuna
                            ,nom_comuna
                            ,Facultad
                            ,Escuela
                            --,Área.Disciplinaria.Carrera
                            ,NOM_PROGRAMA
                            ,NOM_Escuela
                            ,PROGRAMA

                            FROM 
                                {}                            
                            union all
                            SELECT 
                            PIDM AS ID_PERSONA
                            --,SEXO
                            ,AGNO_PER_ACAD AS PERIODO_ACADEMICO
                            ,AGNO_ACAD AS ANIO_ACADEMICO
                            ,COD_CARRERA
                            ,NOM_CARRERA_ABREV
                            ,SIT_CAUSA
                            ,NOM_SIT_CAUSA
                            ,AGNO_PER_ADM
                            ,AGNO_ADM
                            ,NIVEL_CARRERA
                            ,RUT
                            ,DV
                            ,NOMBRE
                            ,APELLIDO_PATERNO
                            ,APELLIDO_MATERNO
                            ,cod_pais_origen
                            ,cod_pais_nacionalidad
                            ,nom_pais_nac
                            --,cod_param...13 AS cod_param
                            --,nom_param...14 AS nom_param
                            --,cod_param...15 AS cod_param_1
                            --,nom_param...16 AS nom_param_1
                            ,ptje_pond_selec
                            ,ptje_nota_ensen_media
                            ,prueba_psu_leng_comunic
                            ,prueba_psu_matem
                            ,prueba_psu_hist_css
                            ,prueba_psu_ciencia
                            ,ptje_rk2 AS ptje_ranking
                            ,null AS egreso --
                            ,null AS dependencia -- 
                            ,nom_region_abrev AS region
                            ,null AS generacion -- 
                            ,null AS preferencia --
                            ,null AS top10 --
                            ,null AS percentil -- 
                            ,cod_comuna
                            ,nom_comuna
                            ,Facultad
                            ,Escuela
                            --,Área.Disciplinaria.Carrera
                            ,NOM_PROGRAMA
                            ,NOM_Escuela
                            ,PROGRAMA

                            FROM 
                                {}
                            ORDER BY
                                ID_PERSONA
                             """.format(tmp_tbl_name_pr,tmp_tbl_name_post))

# COMMAND ----------

# DBTITLE 1,log
query_q = """          -- Agregar dps de validar

                             """#.format(tmp_tbl_name)

# COMMAND ----------

# DBTITLE 1,log
#aqui se declaran de manera standar los campos necesarios para la generacion de los logs de metadata y lineage
stage_id = "001"
zone = "SILVER"
entity_name = tbl
applicant_id = "TASA_RETENCION_SILVER"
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
step_extract_records = df_pr.count() + df_post.count()
step_extract_viewname = tbl
step_extract_sourceFile = file_location_pr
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