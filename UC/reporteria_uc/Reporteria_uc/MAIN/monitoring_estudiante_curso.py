# Databricks notebook source
import datetime
from datetime import date, datetime
from pyspark.sql import SparkSession

# COMMAND ----------

spark = SparkSession.builder \
    .master("local") \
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
                    [ruta_silver+"silver_cur_alumno", "MST_TRV_ALUMNO"],
                    [ruta_silver+"silver_cur_ficha_alumno", "ADM_FICHA_ALUMNO"],
                    [ruta_silver+"silver_cur_atributo", "MST_ARG_ATRIBUTO"],
                    [ruta_silver+"silver_cur_periodo", "MST_ARG_PERIODO"],
                    [ruta_silver+"silver_cur_param", "MST_TRV_PARAM"],
                    [ruta_silver+"silver_cur_SCBCRSE", "MST_CUR_SCBCRSE"],
                    [ruta_silver+"silver_cur_SFRSTCR", "MST_ARG_SFRSTCR"],
                    [ruta_silver+"silver_cur_SHRTCKG", "MST_TRV_SHRTCKG"],
                    [ruta_silver+"silver_cur_SHRTCKL", "MST_TRV_SHRTCKL"],
                    [ruta_silver+"silver_cur_SHRTCKN", "MST_CUR_SHRTCKN"],
                    [ruta_silver+"silver_cur_SIRASGN", "MST_CUR_SIRASGN"],
                    [ruta_silver+"silver_cur_curriculum", "MST_ARG_CURRICULUM"],
                    [ruta_silver+"silver_cur_detalle_evento", "MST_ARG_DETALLE_EVENTO"],
                    [ruta_silver+"silver_cur_persona", "MST_ARG_PERSONA"],
                    [ruta_silver+"silver_cur_SPRADDR", "MST_TRV_SPRADDR"],
                    [ruta_silver+"silver_cur_identidad", "MST_ARG_IDENTIDAD"],
                    [ruta_silver+"silver_cur_SSBSECT", "MST_TRV_SSBSECT"],
                    [ruta_silver+"silver_cur_SSRXLST", "MST_TRV_SSRXLST"],
                    [ruta_silver+"silver_cur_unidad_academica", "MST_ARG_UNIDAD_ACADEMICA"],
                    [ruta_silver+"silver_cur_nivel", "MST_ARG_NIVEL"],
                    [ruta_silver+"silver_cur_STVRSTS", "MST_ARG_STVRSTS"],
                    [ruta_silver+"silver_cur_STVSCHD", "MST_CUR_STVSCHD"],
                    [ruta_silver+"silver_cur_STVSCCD", "MST_TRV_STVSCCD"],
                    [ruta_silver+"silver_cur_SSRSCCD", "MST_TRV_SSRSCCD"],
                    [ruta_silver+"silver_cur_colegio", "MST_ADM_COLEGIO"],
                    [ruta_silver+"silver_cur_tipo_unidad_academica", "MST_TRV_TIPO_UNIDAD_ACADEMICA"],
                    [ruta_gold+"gold_lk_persona_banner", "LK_PERSONA_BANNER"],
                    [ruta_gold+"gold_lk_trv_nivel", "LK_TRV_NIVEL"],
                    [ruta_gold+"gold_lk_trv_unidad_academica", "LK_TRV_UNIDAD_ACADEMICA"],
                    [ruta_gold+"gold_lk_curso", "LK_CURSO"],
                    [ruta_gold+"gold_lk_trv_situacion_academica", "LK_TRV_SITUACION_ACADEMICA"],
                    [ruta_gold+"gold_lk_plan", "LK_PLAN"],
                    [ruta_gold+"gold_lk_trv_carrera", "LK_TRV_CARRERA"],
                    [ruta_gold+"gold_ft_estudiante_curso", "FT_ESTUDIANTE_CURSO"]
                ]

# COMMAND ----------

for d_destino in l_notebook_tbl:
    notebook_run(d_destino[0], d_destino[1])