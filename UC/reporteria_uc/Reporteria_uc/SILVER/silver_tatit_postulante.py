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

tbl = "POSTUL"
raw_schema = "ADMISION"
partition_field = "ANIO_ADMIS"
file_routhe = "dbfs:/mnt/lakehouse-bronze/ORACLE/TASA_TITULACION/{}/{}/".format(raw_schema, tbl)
sep_routhe = "/"
silver_routhe = "dbfs:/mnt/lakehouse-silver/ORACLE/"
silver_tbl_name = "ADM_{}ANTE".format(tbl)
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


d_table = spark.sql("""
                            SELECT 
                                NRO_DOCTO AS NRO_DOCTO
                                ,ANO_ADMIS AS ANIO_ADMIS
                                ,COD_TIPO_IDN AS COD_TIPO_IDN
                                ,DIG_DOCTO AS DIG_DOCTO
                                ,RUT AS RUT
                                ,DIG_VERIF AS DIG_VERIF
                                ,coalesce(CAST(COD_COMUNA AS INT),-1) AS COD_COMUNA
                                ,coalesce(CAST(COD_CIUDAD AS INT),-1) AS COD_CIUDAD
                                ,coalesce(COD_PAIS,-1) AS COD_PAIS
                                ,PTJE_NOTA_ENSEN_MEDIA AS PTJE_NOTA_ENSEN_MEDIA
                                ,PROM_PAA AS PROM_PAA
                                ,ANO_EGRESO_COLEGIO AS ANIO_EGRESO_COLEGIO
                                ,PROM_NOTA_ENSEN_MEDIA AS PROM_NOTA_ENSEN_MEDIA
                                ,coalesce(COD_COLEGIO,-1 ) AS COD_COLEGIO
                                ,coalesce(COD_REGION,-1) AS COD_REGION
                                ,coalesce(CAST(COD_TIPO_SIT_EGRESO_EDUC AS INT), -1) AS COD_TIPO_SIT_EGRESO_EDUC
                                ,coalesce(CAST(RINDE_PRUEBA_OBLIGATORIO AS INT), -1) AS RINDE_PRUEBA_OBLIGATORIO
                                ,coalesce(CAST(FOLIO_TARJETA_IDN AS INT), -1) AS FOLIO_TARJETA_IDN
                                ,BECA_EXCELENCIA_ACADEM AS BECA_EXCELENCIA_ACADEM
                                ,MODULO_CIENCIA AS MODULO_CIENCIA
                                ,PACE AS PACE
                                ,coalesce(CAST(COD_ENSEN AS INT), -1) AS COD_ENSEN
                                ,HABILITA_PEDAG AS HABILITA_PEDAG
                                ,coalesce(COD_ETNIA,-1) AS COD_ETNIA
                                ,OCUP AS OCUP
                                ,DISCAPACIDAD AS DISCAPACIDAD
                                ,COD_TIPO_DISCAPACIDAD AS COD_TIPO_DISCAPACIDAD
                                ,COD_DEPEND_ECONOM AS COD_DEPEND_ECONOM
                                ,PERCENTIL_NOTA AS PERCENTIL_NOTA
                                ,PUBLICA_PTJE_NACIONAL AS PUBLICA_PTJE_NACIONAL
                                ,OTRA_ETNIA AS OTRA_ETNIA
                                ,PORC_SUP_NOTAS AS PORC_SUP_NOTAS
                                ,PERCENTIL_50 AS PERCENTIL_50
                                ,PERCENTIL_60 AS PERCENTIL_60
                                ,COD_TIPO_RENDICION_PROCESO_ANT AS COD_TIPO_RENDICION_PROCESO_ANT
                                ,COD_TIPO_RENDICION_PROCESO_ACTUAL AS COD_TIPO_RENDICION_PROCESO_ACTUAL
                                ,ACEPT_CONTACTO_DEMRE
                                ,ACTIV_AGRUPACION_DEPORTIVA
                                ,ACTIV_AGRUPACION_POLITICA
                                ,ACTIV_AGRUPACION_RELIGIOSA
                                ,ACTIV_NINGUN
                                ,ACTIV_TRAB_NO_REMUN
                                ,ACTIV_VOLUNTARIADO
                                ,ANO_LLEGA_CHILE
                                ,APELLIDO_MATERNO
                                ,APELLIDO_PATERNO
                                ,BLOCK
                                ,CALLE
                                ,CANT_GRUPO_FAMILIA
                                ,CANT_HH_TRAB
                                ,CANT_PERS_ESTUDIO
                                ,CANT_TRAB_FAMILIA
                                ,CARRERA_EDUC_SUPERIOR
                                ,CELULAR
                                ,coalesce(COD_ACTIV_JEFE_FAMILIA,-1) AS COD_ACTIV_JEFE_FAMILIA 
                                ,coalesce(COD_AREA,-1) AS COD_AREA 
                                ,coalesce(COD_EMBARAZO_ADOLESCENTE,-1) AS COD_EMBARAZO_ADOLESCENTE 
                                ,coalesce(COD_ESTADO_CIVIL,-1) AS COD_ESTADO_CIVIL 
                                ,coalesce(COD_INSCRITO_PROCESO,-1) AS COD_INSCRITO_PROCESO 
                                ,coalesce(COD_INSTITUCION_EDUC_SUPERIOR,-1) AS COD_INSTITUCION_EDUC_SUPERIOR 
                                ,coalesce(COD_NIVEL_EDUC_MADRE,-1) AS COD_NIVEL_EDUC_MADRE 
                                ,coalesce(COD_NIVEL_EDUC_PADRE,-1) AS COD_NIVEL_EDUC_PADRE 
                                ,coalesce(COD_PAIS_NACIONALIDAD,-1) AS COD_PAIS_NACIONALIDAD 
                                ,coalesce(COD_POSTAL,-1) AS COD_POSTAL 
                                ,coalesce(COD_RANGO_INGRESO_BRUTO_FAM,-1) AS COD_RANGO_INGRESO_BRUTO_FAM 
                                ,coalesce(COD_SEDE_RENDICION,-1) AS COD_SEDE_RENDICION 
                                ,coalesce(COD_SIT_GRAL_POSTUL,-1) AS COD_SIT_GRAL_POSTUL 
                                ,coalesce(COD_TIENE_HIJO,-1) AS COD_TIENE_HIJO 
                                ,coalesce(COD_TIPO_FINANC_ESTUDIO,-1) AS COD_TIPO_FINANC_ESTUDIO 
                                ,coalesce(COD_TIPO_HORARIO_TRAB,-1) AS COD_TIPO_HORARIO_TRAB 
                                ,coalesce(COD_TIPO_JEFE_FAMILIA,-1) AS COD_TIPO_JEFE_FAMILIA 
                                ,coalesce(COD_TIPO_OCUP_PPAL_ACTUAL_M,-1) AS COD_TIPO_OCUP_PPAL_ACTUAL_M 
                                ,coalesce(COD_TIPO_OCUP_PPAL_ACTUAL_P,-1) AS COD_TIPO_OCUP_PPAL_ACTUAL_P 
                                ,coalesce(COD_TIPO_ORGANIZ_TRAB,-1) AS COD_TIPO_ORGANIZ_TRAB 
                                ,coalesce(COD_TIPO_RAMA_ACTIV_ECONOM_M,-1) AS COD_TIPO_RAMA_ACTIV_ECONOM_M 
                                ,coalesce(COD_TIPO_RAMA_ACTIV_ECONOM_P,-1) AS COD_TIPO_RAMA_ACTIV_ECONOM_P 
                                ,coalesce(COD_TIPO_RENDICION_PTU,-1) AS COD_TIPO_RENDICION_PTU 
                                ,coalesce(COD_TIPO_SIT_OCUP,-1) AS COD_TIPO_SIT_OCUP 
                                ,coalesce(COD_TIPO_TRAB_REMUN,-1) AS COD_TIPO_TRAB_REMUN 
                                ,coalesce(COD_VIVE_CON,-1) AS COD_VIVE_CON 
                                ,coalesce(COD_VIVE_CON_HIJO,-1) AS COD_VIVE_CON_HIJO 
                                ,coalesce(COD_VIVEN_PADRES,-1) AS COD_VIVEN_PADRES 
                                ,COINCIDE_GENERO
                                ,COMP_NIVEL_EDUC_MADRE
                                ,COMP_NIVEL_EDUC_PADRE
                                ,DECLARACION
                                ,DEPTO
                                ,DESCRIP_OTRO_TIPO_CREDITO
                                ,DIG_VERIF_MADRE
                                ,DIG_VERIF_PADRE
                                ,DIRECCION_INTERNET
                                ,DOMINIO_LENG_INDIGENA
                                ,ESTUDIO_INSTITUCION_SUPERIOR
                                ,FECHA_NACIM
                                ,NINGUN_PREPARACION
                                ,NOM
                                ,NOM_SOCIAL
                                ,NRO
                                ,NRO_HIJO
                                ,OTRO_JEFE_FAMILIA
                                ,POSTULACION_BECA
                                ,POSTULACION_CAE
                                ,POSTULACION_CREDITO_SOLIDARIO
                                ,POSTULACION_GRATUI
                                ,POSTULACION_NINGUN_FINANC
                                ,POSTULACION_OTRO_TIPO_CREDITO
                                ,PREFIJO_CELULAR
                                ,PREPARACION_COLEGIO
                                ,PREPARACION_ESTUDIO_PERSONAL
                                ,PREPARACION_PREU_GRATUITO
                                ,PREPARACION_PREU_PAGADO
                                ,PREPARACION_PROFE_PARTICULAR
                                ,PREPARACION_SITIO_DEMRE
                                ,PTJE_ADMIS
                                ,PUBLICA_NOM_SOCIAL
                                ,PUBLICA_PTJE_COLEGIO
                                ,RECIB_ADECUACION_COLEGIO
                                ,RUT_MADRE
                                ,RUT_PADRE
                                ,SEXO
                                ,SOLIC_ADECUACION
                                ,TELEFONO
                                ,TEXT_ADECUACION
                                ,TIPO_INSTITUCION
                                ,TITUL_CARRERA_EDUC_SUPERIOR
                                ,VILLA
                                ,ZONA
                            FROM 
                                {}
                            WHERE
                                ANO_ADMIS >= 2000
                            ORDER BY
                                RUT, NRO_DOCTO
                             """.format(tmp_tbl_name))

# COMMAND ----------

query_q = """
                            SELECT 
                                NRO_DOCTO AS NRO_DOCTO
                                ,ANO_ADMIS AS ANIO_ADMIS
                                ,COD_TIPO_IDN AS COD_TIPO_IDN
                                ,DIG_DOCTO AS DIG_DOCTO
                                ,RUT AS RUT
                                ,DIG_VERIF AS DIG_VERIF
                                ,coalesce(CAST(COD_COMUNA AS INT),-1) AS COD_COMUNA
                                ,coalesce(CAST(COD_CIUDAD AS INT),-1) AS COD_CIUDAD
                                ,coalesce(COD_PAIS,-1) AS COD_PAIS
                                ,PTJE_NOTA_ENSEN_MEDIA AS PTJE_NOTA_ENSEN_MEDIA
                                ,PROM_PAA AS PROM_PAA
                                ,ANO_EGRESO_COLEGIO AS ANIO_EGRESO_COLEGIO
                                ,PROM_NOTA_ENSEN_MEDIA AS PROM_NOTA_ENSEN_MEDIA
                                ,coalesce(COD_COLEGIO,-1 ) AS COD_COLEGIO
                                ,coalesce(COD_REGION,-1) AS COD_REGION
                                ,coalesce(CAST(COD_TIPO_SIT_EGRESO_EDUC AS INT), -1) AS COD_TIPO_SIT_EGRESO_EDUC
                                ,coalesce(CAST(RINDE_PRUEBA_OBLIGATORIO AS INT), -1) AS RINDE_PRUEBA_OBLIGATORIO
                                ,coalesce(CAST(FOLIO_TARJETA_IDN AS INT), -1) AS FOLIO_TARJETA_IDN
                                ,BECA_EXCELENCIA_ACADEM AS BECA_EXCELENCIA_ACADEM
                                ,MODULO_CIENCIA AS MODULO_CIENCIA
                                ,PACE AS PACE
                                ,coalesce(CAST(COD_ENSEN AS INT), -1) AS COD_ENSEN
                                ,HABILITA_PEDAG AS HABILITA_PEDAG
                                ,coalesce(COD_ETNIA,-1) AS COD_ETNIA
                                ,OCUP AS OCUP
                                ,DISCAPACIDAD AS DISCAPACIDAD
                                ,COD_TIPO_DISCAPACIDAD AS COD_TIPO_DISCAPACIDAD
                                ,COD_DEPEND_ECONOM AS COD_DEPEND_ECONOM
                                ,PERCENTIL_NOTA AS PERCENTIL_NOTA
                                ,PUBLICA_PTJE_NACIONAL AS PUBLICA_PTJE_NACIONAL
                                ,OTRA_ETNIA AS OTRA_ETNIA
                                ,PORC_SUP_NOTAS AS PORC_SUP_NOTAS
                                ,PERCENTIL_50 AS PERCENTIL_50
                                ,PERCENTIL_60 AS PERCENTIL_60
                                ,COD_TIPO_RENDICION_PROCESO_ANT AS COD_TIPO_RENDICION_PROCESO_ANT
                                ,COD_TIPO_RENDICION_PROCESO_ACTUAL AS COD_TIPO_RENDICION_PROCESO_ACTUAL
                                ,ACEPT_CONTACTO_DEMRE
                                ,ACTIV_AGRUPACION_DEPORTIVA
                                ,ACTIV_AGRUPACION_POLITICA
                                ,ACTIV_AGRUPACION_RELIGIOSA
                                ,ACTIV_NINGUN
                                ,ACTIV_TRAB_NO_REMUN
                                ,ACTIV_VOLUNTARIADO
                                ,ANO_LLEGA_CHILE
                                ,APELLIDO_MATERNO
                                ,APELLIDO_PATERNO
                                ,BLOCK
                                ,CALLE
                                ,CANT_GRUPO_FAMILIA
                                ,CANT_HH_TRAB
                                ,CANT_PERS_ESTUDIO
                                ,CANT_TRAB_FAMILIA
                                ,CARRERA_EDUC_SUPERIOR
                                ,CELULAR
                                ,coalesce(COD_ACTIV_JEFE_FAMILIA,-1) AS COD_ACTIV_JEFE_FAMILIA 
                                ,coalesce(COD_AREA,-1) AS COD_AREA 
                                ,coalesce(COD_EMBARAZO_ADOLESCENTE,-1) AS COD_EMBARAZO_ADOLESCENTE 
                                ,coalesce(COD_ESTADO_CIVIL,-1) AS COD_ESTADO_CIVIL 
                                ,coalesce(COD_INSCRITO_PROCESO,-1) AS COD_INSCRITO_PROCESO 
                                ,coalesce(COD_INSTITUCION_EDUC_SUPERIOR,-1) AS COD_INSTITUCION_EDUC_SUPERIOR 
                                ,coalesce(COD_NIVEL_EDUC_MADRE,-1) AS COD_NIVEL_EDUC_MADRE 
                                ,coalesce(COD_NIVEL_EDUC_PADRE,-1) AS COD_NIVEL_EDUC_PADRE 
                                ,coalesce(COD_PAIS_NACIONALIDAD,-1) AS COD_PAIS_NACIONALIDAD 
                                ,coalesce(COD_POSTAL,-1) AS COD_POSTAL 
                                ,coalesce(COD_RANGO_INGRESO_BRUTO_FAM,-1) AS COD_RANGO_INGRESO_BRUTO_FAM 
                                ,coalesce(COD_SEDE_RENDICION,-1) AS COD_SEDE_RENDICION 
                                ,coalesce(COD_SIT_GRAL_POSTUL,-1) AS COD_SIT_GRAL_POSTUL 
                                ,coalesce(COD_TIENE_HIJO,-1) AS COD_TIENE_HIJO 
                                ,coalesce(COD_TIPO_FINANC_ESTUDIO,-1) AS COD_TIPO_FINANC_ESTUDIO 
                                ,coalesce(COD_TIPO_HORARIO_TRAB,-1) AS COD_TIPO_HORARIO_TRAB 
                                ,coalesce(COD_TIPO_JEFE_FAMILIA,-1) AS COD_TIPO_JEFE_FAMILIA 
                                ,coalesce(COD_TIPO_OCUP_PPAL_ACTUAL_M,-1) AS COD_TIPO_OCUP_PPAL_ACTUAL_M 
                                ,coalesce(COD_TIPO_OCUP_PPAL_ACTUAL_P,-1) AS COD_TIPO_OCUP_PPAL_ACTUAL_P 
                                ,coalesce(COD_TIPO_ORGANIZ_TRAB,-1) AS COD_TIPO_ORGANIZ_TRAB 
                                ,coalesce(COD_TIPO_RAMA_ACTIV_ECONOM_M,-1) AS COD_TIPO_RAMA_ACTIV_ECONOM_M 
                                ,coalesce(COD_TIPO_RAMA_ACTIV_ECONOM_P,-1) AS COD_TIPO_RAMA_ACTIV_ECONOM_P 
                                ,coalesce(COD_TIPO_RENDICION_PTU,-1) AS COD_TIPO_RENDICION_PTU 
                                ,coalesce(COD_TIPO_SIT_OCUP,-1) AS COD_TIPO_SIT_OCUP 
                                ,coalesce(COD_TIPO_TRAB_REMUN,-1) AS COD_TIPO_TRAB_REMUN 
                                ,coalesce(COD_VIVE_CON,-1) AS COD_VIVE_CON 
                                ,coalesce(COD_VIVE_CON_HIJO,-1) AS COD_VIVE_CON_HIJO 
                                ,coalesce(COD_VIVEN_PADRES,-1) AS COD_VIVEN_PADRES 
                                ,COINCIDE_GENERO
                                ,COMP_NIVEL_EDUC_MADRE
                                ,COMP_NIVEL_EDUC_PADRE
                                ,DECLARACION
                                ,DEPTO
                                ,DESCRIP_OTRO_TIPO_CREDITO
                                ,DIG_VERIF_MADRE
                                ,DIG_VERIF_PADRE
                                ,DIRECCION_INTERNET
                                ,DOMINIO_LENG_INDIGENA
                                ,ESTUDIO_INSTITUCION_SUPERIOR
                                ,FECHA_NACIM
                                ,NINGUN_PREPARACION
                                ,NOM
                                ,NOM_SOCIAL
                                ,NRO
                                ,NRO_HIJO
                                ,OTRO_JEFE_FAMILIA
                                ,POSTULACION_BECA
                                ,POSTULACION_CAE
                                ,POSTULACION_CREDITO_SOLIDARIO
                                ,POSTULACION_GRATUI
                                ,POSTULACION_NINGUN_FINANC
                                ,POSTULACION_OTRO_TIPO_CREDITO
                                ,PREFIJO_CELULAR
                                ,PREPARACION_COLEGIO
                                ,PREPARACION_ESTUDIO_PERSONAL
                                ,PREPARACION_PREU_GRATUITO
                                ,PREPARACION_PREU_PAGADO
                                ,PREPARACION_PROFE_PARTICULAR
                                ,PREPARACION_SITIO_DEMRE
                                ,PTJE_ADMIS
                                ,PUBLICA_NOM_SOCIAL
                                ,PUBLICA_PTJE_COLEGIO
                                ,RECIB_ADECUACION_COLEGIO
                                ,RUT_MADRE
                                ,RUT_PADRE
                                ,SEXO
                                ,SOLIC_ADECUACION
                                ,TELEFONO
                                ,TEXT_ADECUACION
                                ,TIPO_INSTITUCION
                                ,TITUL_CARRERA_EDUC_SUPERIOR
                                ,VILLA
                                ,ZONA
                            FROM 
                                {}
                            WHERE
                                ANO_ADMIS >= 2000
                            ORDER BY
                                RUT, NRO_DOCTO
                             """.format(tmp_tbl_name)

# COMMAND ----------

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
step_load_records = d_table.count()

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA  IF NOT EXISTS  silver

# COMMAND ----------

delta_tbl = silver_routhe+silver_tbl_name
d_table.write.format("delta").partitionBy(partition_field).mode("overwrite").option("overwriteSchema", "true") \
    .option("path", delta_tbl).saveAsTable(schema+silver_tbl_name)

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