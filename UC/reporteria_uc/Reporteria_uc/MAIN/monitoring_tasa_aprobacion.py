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
                    [ruta_silver+"silver_taap_alumno", "MST_TRV_ALUMNO"],
                    [ruta_silver+"silver_taap_continuidad_traspaso", "MST_ARG_CONTINUIDAD_TRASPASO"],
                    [ruta_silver+"silver_taap_ficha_alumno", "ADM_FICHA_ALUMNO"],
                    [ruta_silver+"silver_taap_GOBINTL", "MST_TRV_GOBINTL"],
                    [ruta_silver+"silver_taap_GOREMAL", "MST_TRV_GOREMAL"],
                    [ruta_silver+"silver_taap_atributo", "MST_ARG_ATRIBUTO"],
                    [ruta_silver+"silver_taap_facultad", "MST_ARG_FACULTAD"],
                    [ruta_silver+"silver_taap_periodo", "MST_ARG_PERIODO"],
                    [ruta_silver+"silver_taap_INSTITUCION", "MST_TRV_INSTITUCION"],
                    [ruta_silver+"silver_taap_INSTITUCION_EDUC_SUPERIOR", "MST_TRV_INSTITUCION_EDUC_SUPERIOR"],
                    [ruta_silver+"silver_taap_param", "MST_TRV_PARAM"],
                    [ruta_silver+"silver_taap_postulante", "ADM_POSTULANTE"],
                    [ruta_silver+"silver_taap_tmp_estado_alumno", "MST_ARG_TMP_ESTADO_ALUMNO"],
                    [ruta_silver+"silver_taap_evento", "MST_ARG_EVENTO"],
                    [ruta_silver+"silver_taap_SHRDGMR", "MST_ARG_SHRDGMR"],
                    [ruta_silver+"silver_taap_SHRTCKG", "MST_TRV_SHRTCKG"],
                    [ruta_silver+"silver_taap_SHRTCKL", "MST_TRV_SHRTCKL"],
                    [ruta_silver+"silver_taap_SMRPRLE", "MST_TRV_SMRPRLE"],
                    [ruta_silver+"silver_taap_curriculum", "MST_ARG_CURRICULUM"],
                    [ruta_silver+"silver_taap_detalle_evento", "MST_ARG_DETALLE_EVENTO"],
                    [ruta_silver+"silver_taap_persona", "MST_ARG_PERSONA"],
                    [ruta_silver+"silver_taap_SPRADDR", "MST_TRV_SPRADDR"],
                    [ruta_silver+"silver_taap_identidad", "MST_ARG_IDENTIDAD"],
                    [ruta_silver+"silver_taap_SPRTELE", "MST_TRV_SPRTELE"],
                    [ruta_silver+"silver_taap_SSBSECT", "MST_TRV_SSBSECT"],
                    [ruta_silver+"silver_taap_via_admision", "MST_ARG_VIA_ADMISION"],
                    [ruta_silver+"silver_taap_STVATYP", "MST_TRV_STVATYP"],
                    [ruta_silver+"silver_taap_tipo_grado", "MST_ARG_TIPO_GRADO"],
                    [ruta_silver+"silver_taap_STVCITZ", "MST_TRV_STVCITZ"],
                    [ruta_silver+"silver_taap_STVCNTY", "MST_TRV_STVCNTY"],
                    [ruta_silver+"silver_taap_unidad_academica", "MST_ARG_UNIDAD_ACADEMICA"],
                    [ruta_silver+"silver_taap_situacion_academica", "MST_ARG_SITUACION_ACADEMICA"],
                    [ruta_silver+"silver_taap_STVDEGS", "MST_TRV_STVDEGS"],
                    [ruta_silver+"silver_taap_carrera", "MST_ARG_CARRERA"],
                    [ruta_silver+"silver_taap_nivel", "MST_ARG_NIVEL"],
                    [ruta_silver+"silver_taap_STVMAJR", "MST_ARG_STVMAJR"],
                    [ruta_silver+"silver_taap_STVMRTL", "MST_TRV_STVMRTL"],
                    [ruta_silver+"silver_taap_STVNATN", "MST_TRV_STVNATN"],
                    [ruta_silver+"silver_taap_STVSTAT", "MST_TRV_STVSTAT"],
                    [ruta_silver+"silver_taap_STVTERM", "MST_TRV_STVTERM"],
                    [ruta_silver+"silver_taap_STVTOPS", "MST_TRV_STVTOPS"],
                    [ruta_silver+"silver_taap_EVALUACION_FICHA", "MST_TRV_EVALUACION_FICHA"],
                    [ruta_silver+"silver_taap_FICHA_ACADEM_REPORTES", "MST_TRV_FICHA_ACADEM_REPORTES"],
                    [ruta_silver+"silver_taap_FICHA_SOCIOECON", "MST_TRV_FICHA_SOCIOECON"],
                    [ruta_silver+"silver_taap_SCRSYLN", "MST_TRV_SCRSYLN"],
                    [ruta_silver+"silver_taap_SGRATHA", "MST_TRV_SGRATHA"],
                    [ruta_silver+"silver_taap_SGRSPRT", "MST_TRV_SGRSPRT"],
                    [ruta_silver+"silver_taap_SHRDGIH", "MST_TRV_SHRDGIH"],
                    [ruta_silver+"silver_taap_SHRGRDE", "MST_TRV_SHRGRDE"],
                    [ruta_silver+"silver_taap_SHRTRAM", "MST_TRV_SHRTRAM"],
                    [ruta_silver+"silver_taap_SHRTRCE", "MST_TRV_SHRTRCE"],
                    [ruta_silver+"silver_taap_SHRTRCR", "MST_TRV_SHRTRCR"],
                    [ruta_silver+"silver_taap_SHRTRIT", "MST_TRV_SHRTRIT"],
                    [ruta_silver+"silver_taap_SMBPGEN", "MST_TRV_SMBPGEN"],
                    [ruta_silver+"silver_taap_SORCRSS", "MST_TRV_SORCRSS"],
                    [ruta_silver+"silver_taap_SORTEST", "MST_TRV_SORTEST"],
                    [ruta_silver+"silver_taap_SPRHOLD", "MST_TRV_SPRHOLD"],
                    [ruta_silver+"silver_taap_STVCAMP", "MST_TRV_STVCAMP"],
                    [ruta_silver+"silver_taap_STVCRSS", "MST_TRV_STVCRSS"],
                    [ruta_silver+"silver_taap_STVELIG", "MST_TRV_STVELIG"],
                    [ruta_silver+"silver_taap_STVHLDD", "MST_TRV_STVHLDD"],
                    [ruta_silver+"silver_taap_STVHONR", "MST_TRV_STVHONR"]
                ]

# COMMAND ----------

for d_destino in l_notebook_tbl:
    notebook_run(d_destino[0], d_destino[1])