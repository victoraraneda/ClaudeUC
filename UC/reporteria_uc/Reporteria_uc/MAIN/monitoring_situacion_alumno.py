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
                    [ruta_silver+"silver_sital_continuidad_traspaso", "MST_ARG_CONTINUIDAD_TRASPASO"],
                    [ruta_silver+"silver_sital_GOBINTL", "MST_TRV_GOBINTL"],
                    [ruta_silver+"silver_sital_atributo", "MST_ARG_ATRIBUTO"],
                    [ruta_silver+"silver_sital_periodo", "MST_ARG_PERIODO"],
                    [ruta_silver+"silver_sital_tmp_estado_alumno", "MST_ARG_TMP_ESTADO_ALUMNO"],
                    [ruta_silver+"silver_sital_evento", "MST_ARG_EVENTO"],
                    [ruta_silver+"silver_sital_SHRDGMR", "MST_ARG_SHRDGMR"],
                    [ruta_silver+"silver_sital_curriculum", "MST_ARG_CURRICULUM"],
                    [ruta_silver+"silver_sital_detalle_evento", "MST_ARG_DETALLE_EVENTO"],
                    [ruta_silver+"silver_sital_persona", "MST_ARG_PERSONA"],
                    [ruta_silver+"silver_sital_SPRADDR", "MST_TRV_SPRADDR"],
                    [ruta_silver+"silver_sital_tipo_grado", "MST_ARG_TIPO_GRADO"],
                    [ruta_silver+"silver_sital_unidad_academica", "MST_ARG_UNIDAD_ACADEMICA"],
                    [ruta_silver+"silver_sital_situacion_academica", "MST_ARG_SITUACION_ACADEMICA"],
                    [ruta_silver+"silver_sital_STVDEGS", "MST_TRV_STVDEGS"],
                    [ruta_silver+"silver_sital_nivel", "MST_ARG_NIVEL"],
                    [ruta_silver+"silver_sital_SHRDGIH", "MST_TRV_SHRDGIH"],
                    [ruta_silver+"silver_sital_STVRATE", "MST_TRV_STVRATE"],
                    [ruta_silver+"silver_sital_SFRSTCR", "MST_TRV_SFRSTCR"],
                    [ruta_silver+"silver_sital_STVHONR", "MST_TRV_STVHONR"],
                    [ruta_silver+"silver_sital_param", "MST_TRV_PARAM"],
                    [ruta_silver+"silver_sital_facultad", "MST_ARG_FACULTAD"],
                    [ruta_gold+"gold_lk_trv_nivel", "LK_TRV_NIVEL"],
                    [ruta_gold+"gold_lk_trv_situacion_academica", "LK_TRV_SITUACION_ACADEMICA"],
                    [ruta_gold+"gold_lk_trv_titulo_grado", "LK_TRV_TITULO_GRADO"],
                    [ruta_gold+"gold_lk_trv_carrera", "LK_TRV_CARRERA"],
                    [ruta_gold+"gold_lk_estado_titulacion", "LK_TRV_ESTADO_TITULACION"],
                    [ruta_gold+"gold_lk_via_admision", "LK_VIA_ADMISION"],
                    [ruta_gold+"gold_lk_trv_facultad", "LK_TRV_FACULTAD"],
                    [ruta_gold+"gold_lk_ciudad", "LK_CIUDAD"],
                    [ruta_gold+"gold_lk_comuna", "LK_COMUNA"],
                    [ruta_gold+"gold_lk_contacto", "LK_CONTACTO"],
                    [ruta_gold+"gold_lk_pais", "LK_PAIS"],
                    [ruta_gold+"gold_lk_persona_banner", "LK_PERSONA_BANNER"],
                    [ruta_gold+"gold_lk_region", "LK_REGION"],
                    [ruta_gold+"gold_lk_tipo_titulo", "LK_TIPO_TITULO"],
                    [ruta_gold+"gold_lk_titulo", "LK_TITULO"],
                    [ruta_gold+"gold_lk_trv_programa", "LK_TRV_PROGRAMA"],
                    [ruta_gold+"gold_lk_trv_unidad_academica", "LK_TRV_UNIDAD_ACADEMICA"],
                    [ruta_gold+"gold_lk_via_admision_banner", "LK_VIA_ADMISION_BANNER"],
                    [ruta_gold+"gold_lk_detalle_via_admision", "LK_DETALLE_VIA_ADMISION"],
                    [ruta_gold+"gold_ft_situacion_alumno", "FT_SITUACION_ALUMNO"]
                ]

# COMMAND ----------

for d_destino in l_notebook_tbl:
    notebook_run(d_destino[0], d_destino[1])