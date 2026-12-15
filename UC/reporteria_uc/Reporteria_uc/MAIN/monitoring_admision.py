# Databricks notebook source
import datetime
from datetime import date, datetime
from pyspark.sql import SparkSession

# COMMAND ----------

spark = SparkSession.builder \
    .master("local") \
    .appName("ADMISION") \
    .config("spark.eventlog.enabled", "true") \
    .getOrCreate()

# COMMAND ----------

dbutils.widgets.text(name='fec_ejecucion', defaultValue='', label='fecha de ejecucion')
txt_fec_ejecucion = dbutils.widgets.get(name='fec_ejecucion')

# COMMAND ----------

today = datetime.strptime(txt_fec_ejecucion, "%Y-%m-%d")
year = str(today.year)
month = str(today.month).zfill(2)
day = str(today.day).zfill(2)

# COMMAND ----------

ruta_silver = "../SILVER/"
ruta_gold = "../GOLD/"

# COMMAND ----------

def log_monitoring(notebook_destino, start_process_time, end_process_time, elapsed_seconds_time, error_message, tabla_destino):
    monitoring = spark.createDataFrame([( 
                                   notebook_destino, 
                                   start_process_time, 
                                   end_process_time, 
                                   elapsed_seconds_time, 
                                   error_message, 
                                   )],
                                        ["entity_name", 
                                         "start_process_time", 
                                         "end_process_time", 
                                         "elapsed_seconds_time", 
                                         "error_message", 
                                         ])
    monitoring.write.format("delta").mode("overwrite").option("path", "dbfs:/mnt/lakehouse-silver/log/"+tabla_destino+"/monitoring.delta").save()

# COMMAND ----------

def notebook_run (notebook_destino, tabla_destino):
    start_process = datetime.now()
    start_process_time = start_process.strftime("%Y-%m-%d %H:%M:%S")
    error_message = ""
    try:
        dbutils.notebook.run(notebook_destino, 3600, {"fec_ejecucion":txt_fec_ejecucion})
    except Exception as e:
        error_message = "Error al ejecutar con mensaje: "+ str(e)
        print("Error en: " + notebook_destino)
    end_process = datetime.now()
    end_process_time = end_process.strftime("%Y-%m-%d %H:%M:%S")
    dtime = start_process - end_process
    elapsed_seconds_time = str(int(dtime.total_seconds()))
    log_monitoring(notebook_destino, start_process_time, end_process_time, elapsed_seconds_time, error_message, tabla_destino)

# COMMAND ----------

l_notebook_tbl = [
                    [ruta_silver+"silver_colegio", "MST_ADM_COLEGIO"], 
                    [ruta_silver+"silver_alumno", "MST_TRV_ALUMNO"],
                    [ruta_silver+"silver_campus", "MST_TRV_CAMPUS"],
                    [ruta_silver+"silver_carrera", "MST_TRV_CARRERA"],
                    [ruta_silver+"silver_ciudad", "MST_TRV_GEO_CIUDAD"],
                    [ruta_silver+"silver_comuna", "MST_TRV_GEO_COMUNA"],
                    [ruta_silver+"silver_curriculum", "MST_TRV_CURRICULUM"],
                    [ruta_silver+"silver_etnia", "MST_TRV_ETNIA"],
                    [ruta_silver+"silver_facultad", "MST_TRV_FACULTAD"],
                    [ruta_silver+"silver_ficha_alumno", "ADM_FICHA_ALUMNO"],
                    [ruta_silver+"silver_hist_carrera", "HIST_CARRERA"],
                    [ruta_silver+"silver_pais", "MST_TRV_GEO_PAIS"],
                    [ruta_silver+"silver_param", "MST_TRV_PARAM"],
                    [ruta_silver+"silver_persona", "MST_TRV_PERSONA"],
                    [ruta_silver+"silver_region", "MST_TRV_GEO_REGION"],
                    [ruta_silver+"silver_solic_ingr", "ADM_SOLIC_INGR"],
                    [ruta_silver+"silver_unidad_academica", "MST_TRV_UNIDAD_ACADEMICA"],
                    [ruta_silver+"silver_postulante", "ADM_POSTULANTE"],
                    [ruta_gold+"gold_lk_campus", "LK_CAMPUS"],
                    [ruta_gold+"gold_lk_carrera", "LK_CARRERA"],
                    [ruta_gold+"gold_lk_colegio", "LK_COLEGIO"],
                    [ruta_gold+"gold_lk_curriculum", "LK_CURRICULUM"],
                    [ruta_gold+"gold_lk_facultad", "LK_FACULTAD"],
                    [ruta_gold+"gold_lk_persona", "LK_PERSONA"],
                    [ruta_gold+"gold_lk_via_admision", "LK_VIA_ADMISION"],
                    [ruta_gold+"gold_lk_detalle_via_admision", "LK_DETALLE_VIA_ADMISION"],
                    [ruta_gold+"gold_ft_postulante", "FT_POSTULANTE"],
                    [ruta_gold+"gold_ft_admision", "FT_ADMISION"],
                    [ruta_gold+"gold_ft_hist_carrera", "FT_HIST_CARRERA"],
                    [ruta_gold+"gold_ft_solic_ingr", "FT_SOLIC_INGR"]
                ]

# COMMAND ----------

for d_destino in l_notebook_tbl:
    notebook_run(d_destino[0], d_destino[1])