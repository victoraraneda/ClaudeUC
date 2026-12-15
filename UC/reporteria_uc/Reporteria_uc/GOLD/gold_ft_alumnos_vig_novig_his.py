# Databricks notebook source
# DBTITLE 1,Importacion de clases necesarias
#las clases de fechas se utilizan principalmente para dar formato a la fecha de ejecucion y para los logs
from datetime import date, datetime
#las librerias de pySpark se utilizan en el proceso de lectura de silver y guardado de tablas delta
from pyspark.sql import SparkSession
from pyspark.sql.functions import col


# COMMAND ----------

# DBTITLE 1,Fecha de ejecucion
#se crea un widget para escribir la fecha de ejecucion ondemand y recivir el parametro para su ejecucion programada
dbutils.widgets.text(name='fec_ejecucion', defaultValue='', label='fecha de ejecucion')
txt_fec_ejecucion = dbutils.widgets.get(name='fec_ejecucion')

# COMMAND ----------

# DBTITLE 1,Formato de fecha de ejecucion
#se formatea la fecha de ejecucion obtenida y se separa para generar los logs correspondientes
today = datetime.strptime(txt_fec_ejecucion, "%Y-%m-%d")
year = str(today.year)
month = str(today.month).zfill(2)
day = str(today.day).zfill(2)

# COMMAND ----------

# DBTITLE 1,Declaracion de variables proceso de lectura y carga de tabla
#variables principalmente para la lectura de tabla silver y carga de gold ademas de algunas declaraciones para logs
stage_id = "002"
zone = "GOLD"
tbl = "FT_ALUMNOS_VIG_NOVIG_REPORT"
# tbl = "FT_ALUMNOS_VIG_NOVIG"
partition_field = "PERIODO_ACADEMICO"
gold_tbl_name = "{}".format(tbl)
gold_routhe = "dbfs:/mnt/lakehouse-gold/ORACLE/"
log_routhe = "dbfs:/mnt/lakehouse-gold/log/"+gold_tbl_name
schema = "gold."
start_process = datetime.now()
start_process_time = start_process.strftime("%Y-%m-%d %H:%M:%S")

# COMMAND ----------

raw = "ft_als_vig_novig" ## cambiar si corresponde
file_routhe = "dbfs:/mnt/lakehouse-bronze/SHAREPOINT/VIGNOVIG/CSV/"#.format(raw) ##cambiar
sep_routhe = "/" 
raw_tbl_name = tbl
tmp_tbl_name = "RAW_{}".format(tbl)
extention = ".csv" ##cambiar si corresponde
unserscore = "_"
file_location = file_routhe+year+sep_routhe+month+sep_routhe+raw+unserscore+year+unserscore+month+unserscore+day+extention ##cambiar si corresponde
file_type = "csv" ##cambiar si corresponde
infer_schema = "true"
delimiter = ";" ##cambiar si corresponde
df = spark.read.load(file_location, format=file_type, sep=delimiter, inferSchema=infer_schema, header="true" )
df.createOrReplaceTempView(tmp_tbl_name)

# COMMAND ----------

# DBTITLE 1,Instancia de pySpark
spark = SparkSession.builder \
    .master("local") \
    .appName("ADMISION") \
    .config("spark.eventlog.enabled", "true") \
    .getOrCreate()

# COMMAND ----------

# DBTITLE 1,Generacion df tabla delta
#generacion script sql para lectura de capa silver y generacion de tabla gold
query_q = f"""
    SELECT
    CAST(CAST(CURRENT_DATE() AS DATE) AS STRING) AS FCH_CARGA
    ,v.ID_PERSONA AS ID_PERSONA
    ,v.ID_VIA_ADMISION AS ID_VIA_ADMISION
    ,v. ID_FACULTAD AS ID_FACULTAD
    ,v.cod_curr AS ID_PROGRAMA
    ,v.cod_carr AS ID_CARRERA
    ,v.COD_UA AS ID_UNIDAD_ACADEMICA
    ,v.COD_CAMPUS AS ID_CAMPUS 
    ,INT(v.ID_TITULO_GRADO) AS ID_TITULO_GRADO -- 
    ,v.ID_NIVEL AS ID_NIVEL
    ,v.ID_SITUACION_ACADEMICA AS ID_SITUACION_ACADEMICA
    ,v.`Periodo Admisi�n` AS PERIODO_ADMISION
    --,v.`Fecha Cambio Situaci�n` AS FCH_CAMBIO_SITUACION 
    ,CASE 
    WHEN SUBSTRING_INDEX(v.`Fecha Cambio Situaci�n`, '-', 2) in (1,2,3,4,5,6,7)
    THEN INT(CONCAT(SUBSTRING_INDEX(v.`Fecha Cambio Situaci�n`, '-', 3),'20'))
    WHEN SUBSTRING_INDEX(v.`Fecha Cambio Situaci�n`, '-', 2) in (8,9,10,11,12)
    THEN INT(CONCAT(SUBSTRING_INDEX(v.`Fecha Cambio Situaci�n`, '-', 3),'22'))
    END AS FCH_CAMBIO_SITUACION 
    ,v.`T�tulo Grado` AS MARCA_TITULADO
    ,v.Intercambio AS INTERCAMBIO
    ,CAST(v.`Tot Cur Insc Per Actual` AS LONG) AS TOT_CURSOS_INSC_PERIODO
    ,v.`Periodo Cat�logo` AS PERIODO_CATALOGO
    ,v.MARCA_PERIODO AS MARCA_PERIODO -- 
    ,v.`Cantidad Periodos Suspendidos` AS CANT_PERIODOS_SUSPENDIDOS
    ,CAST(v.R_BANNER AS INT) AS R_BANNER
    ,CAST(v.R_CRIT_HISTORICO AS INT) AS R_CRIT_HISTORICO
    ,INT(v.R_TIPO) AS R_TIPO  --
    ,v.FLG_VIGENTE AS FLG_VIGENTE
    ,NULL AS TOT_CREDITO_INSC_PERIODO
    ,v.FLG_BACHILLER AS FLG_BACHILLER
    ,v.FLG_COLLEGE AS FLG_COLLEGE
    ,v.`Tipo Traspaso College` AS TIPO_TRASPASO
    ,NULL AS CANT_PERIODOS_REALIZADOS
    ,NULL AS R_BASE_DATO
    ,INT(CONCAT({year},'20')) AS PERIODO_ACADEMICO

    FROM {tmp_tbl_name} v


                             """
spark.sql(query_q).createOrReplaceTempView("sem_vig_novig")


# COMMAND ----------

# DBTITLE 1,Tabla report
d_table_report = spark.sql(f"""SELECT *, CAST(LEFT(PERIODO_ACADEMICO,4) AS INT) AS ANIO_ACADEMICO FROM sem_vig_novig""")

# COMMAND ----------

# DBTITLE 1,tabla normal
# d_table = spark.sql("SELECT * FROM sem_vig_novig")

# COMMAND ----------

# DBTITLE 1,Se crea una variable con el periodo a guardar, este es movil y depende del periodo vigente
# rw_var = int(spark.sql("SELECT DISTINCT PERIODO_ACADEMICO FROM sem_vig_novig").collect()[0][0])

# COMMAND ----------

# DBTITLE 1,Tabla report
rw_var_report = int(spark.sql("SELECT DISTINCT LEFT(PERIODO_ACADEMICO, 4) FROM sem_vig_novig").collect()[0][0])

# COMMAND ----------

# DBTITLE 1,Guardado de tabla delta en ruta gold y registro en catalogo de DataBricks
# delta_tbl = gold_routhe+gold_tbl_name
# d_table.write.format("delta").partitionBy(partition_field).mode("overwrite").option("replaceWhere", f"{partition_field} = {rw_var}") \
# .option("overwriteSchema", "true").option("mergeSchema", "true").option("path", delta_tbl).saveAsTable(schema+gold_tbl_name)


# COMMAND ----------

# DBTITLE 1,Guardado tabla report
delta_tbl = gold_routhe+gold_tbl_name
d_table_report.write.format("delta").partitionBy("ANIO_ACADEMICO").mode("overwrite").option("replaceWhere", f"ANIO_ACADEMICO = {rw_var_report}") \
.option("overwriteSchema", "true").option("mergeSchema", "true").option("path", delta_tbl).saveAsTable(schema+gold_tbl_name)