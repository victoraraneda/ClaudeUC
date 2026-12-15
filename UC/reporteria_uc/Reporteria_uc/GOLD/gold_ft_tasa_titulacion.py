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
tbl = "FT_TASA_TITULACION"
partition_field = "PERIODO_ACADEMICO"
gold_tbl_name = "{}".format(tbl)
gold_routhe = "dbfs:/mnt/lakehouse-gold/ORACLE/"
log_routhe = "dbfs:/mnt/lakehouse-gold/log/"+gold_tbl_name
schema = "gold."
start_process = datetime.now()
start_process_time = start_process.strftime("%Y-%m-%d %H:%M:%S")

# COMMAND ----------

# DBTITLE 1,Instancia de pySpark
spark = SparkSession.builder \
    .master("local") \
    .appName("TITULACION") \
    .config("spark.eventlog.enabled", "true") \
    .getOrCreate()

# COMMAND ----------

# DBTITLE 1,Generacion df tabla delta
#generacion script sql para lectura de capa silver y generacion de tabla gold
query_q = f"""
SELECT
    alt.*
    ,ROW_NUMBER() OVER(PARTITION BY ID_PERSONA, ID_CARRERA, PERIODO_ADMISION
    ORDER BY COALESCE(osa.ORDEN_FINAL,99) asc, FCH_GRADO_ACADEMICO ASC) as ORDEN
FROM
    (
        WITH
        PERIODOS AS(
          SELECT
            GTVSDAX_EXTERNAL_CODE PERIODO_VIGENTE
          FROM
            silver.mst_arg_periodo
          WHERE
            GTVSDAX_INTERNAL_CODE_GROUP='UC_PERIODO'
            AND  GTVSDAX_INTERNAL_CODE='PERACADVIG'
        )
        ,CODCAR AS(
          SELECT 
            NOM_TABLA, 
            NOM_ATRIBUTO,
            PK_TABLA AS COD_PROGRAMA, 
            DESC_ATRIBUTO AS COD_CARRERA
          FROM 
            SILVER.MST_ARG_ATRIBUTO
          WHERE
            NOM_TABLA = "SMRPRLE"
            AND NOM_ATRIBUTO = 'STVDRES_CODE' 
        )
        SELECT
            CAST(lpb.ID_PERSONA AS INT) AS ID_PERSONA
            ,aluficha.RUT
            ,CAST(COALESCE(ddr.SPRADDR_CNTY_CODE,-1) AS INT) as ID_COMUNA_PR
            ,CAST(COALESCE(cole.COD_COMUNA,-1) AS INT) as ID_COMUNA_COL
            ,COALESCE(cty.ID_CIUDAD,-1) as ID_CIUDAD
            ,CAST(COALESCE(ddr.SPRADDR_STAT_CODE,-1) AS INT) AS ID_REGION_PR
            ,CAST(COALESCE(cole.COD_REGION,-1) AS INT) AS ID_REGION_COL
            ,COALESCE(intl.GOBINTL_NATN_CODE_LEGAL,-1) AS ID_PAIS
            ,COALESCE(INT(aluficha.COD_PREFERENCIA_POSTULACION),-1) AS ID_PREFERENCIA
            ,COALESCE(aluficha.ID_VIA_ADMISION,-1) AS ID_VIA_ADMISION
            ,COALESCE(aluficha.ID_DETALLE_VIA_ADMISION,-1) AS ID_DETALLE_VIA_ADMISION
            ,CAST((CASE
                WHEN tit.SHRDGMR_DEGS_CODE = 'TD' OR tit.SHRDGMR_DEGS_CODE = 'TI'
                    THEN lttg.ID_TITULO
                ELSE -1
            END) AS INT) AS ID_TITULO
            ,tit.SHRDGMR_DEGS_CODE
            ,tit.COD_TITULO_GRADO
            ,COALESCE(CUR.COD_UA,-1) AS ID_UNIDAD_ACADEMICA
            ,COALESCE(cur.ID_CARRERA,-1) AS ID_CARRERA
            ,CAST(COALESCE(ua.COD_FACULTAD,-1) AS INT) AS ID_FACULTAD
            ,COALESCE(CUR.COD_PROGRAMA,-1)AS ID_PROGRAMA
            ,COALESCE(niv.ID_NIVEL,-1) AS ID_NIVEL
            ,COALESCE(aluficha.COD_NIVEL_EDUCACIONAL_MADRE,-1) AS ID_NIVEL_EDUCACIONAL_MADRE
            ,COALESCE(aluficha.COD_NIVEL_EDUCACIONAL_PADRE,-1) AS ID_NIVEL_EDUCACIONAL_PADRE
            ,COALESCE(aluficha.COD_CON_QUIEN_VIVE,-1) AS ID_COHABITA_ALUMNO
            ,COALESCE(aluficha.ID_COLEGIO,-1) AS ID_COLEGIO
            ,COALESCE(cole.COD_REGIMEN_EDUCACIONAL,-1) AS ID_TIPO_COLEGIO
            ,COALESCE(lte.ID_TIPO_ESTABLECIMIENTO,-1) AS ID_TIPO_ESTABLECIMIENTO
            ,COALESCE(cole.COD_TIPO_FINANCIAMIENTO,-1) AS ID_TIPO_FINANCIAMIENTO
            ,COALESCE(intl.GOBINTL_NATN_CODE_BIRTH,-1) AS ID_PAIS_ORIGEN
            ,coalesce(aluficha.ID_CURRICULUM,-1) AS ID_CURRICULUM
            ,CAST((CASE
                WHEN titi.SHRDGMR_DEGS_CODE = 'TI'
                    THEN lttgi.ID_TITULO
                ELSE -1
            END) AS INT) AS ID_TITULO_GRADO_INTERMEDIO
            ,CASE
                WHEN cta2.FLG_TMP = 1
                    THEN 'TRASPASADO'
                WHEN tit.COD_SITUACION_ACADEMICA IN ('TITULADO', 'TITULOINTERM')
                    THEN tit.COD_SITUACION_ACADEMICA
                WHEN CUR.COD_PROGRAMA = cta3.COD_PROGRAMA
                    THEN 'TRASPASADO'
                ELSE detev.COD_SITUACION_ACADEMICA
            END AS SITUACION_ACADEMICA_ACTUAL
            ,CASE
                WHEN
                    detev.COD_SITUACION_ACADEMICA IN ('ABANDONA' ,'RENUNCIADO','NOVIGDECRETO','ELIMINADO','EGRESADO')
                    THEN
                        detev.FCH_FIN
                WHEN
                    detev.COD_SITUACION_ACADEMICA = "VIGENTEGRESADO"
                    THEN
                        vecs.FCH_FIN
                ELSE
                    detev.FCH_FIN
            END AS FECHA_CAMBIO_SITUACION
            ,aluficha.DESC_GEN_UNIVERSITARIA_FAMILIAR AS DESC_GEN_UNIV_FAMILIAR
            ,aluficha.DESC_PREFERENCIA_POSTULACION AS DESC_PREFERENCIA
            ,PERIODO_ACADEM.PERIODO_VIGENTE AS PERIODO_ACADEMICO
            ,tit.SHRDGMR_GRAD_DATE AS FCH_GRADO_ACADEMICO
            ,aluficha.ANIO_EGRESO_COLEGIO
            ,aluficha.DESC_ANIO_EGRESO_ENSENANZA_MEDIA
            ,CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) AS ANIO_ADMISION
            ,CAST(LEFT(CAST(CASE
                WHEN tit.COD_SITUACION_ACADEMICA IN ('TITULADO', 'TITULOINTERM')
                    THEN tit.SHRDGMR_GRAD_DATE
                ELSE null
            END as STRING), 4) AS INT) AS ANIO_TITULACION
            ,CAST(LEFT(CAST(CASE
                WHEN tit.COD_SITUACION_ACADEMICA IN ('TITULADO', 'TITULOINTERM') OR detev.COD_SITUACION_ACADEMICA = 'EGRESADO'
                    THEN vecs.FCH_FIN
                ELSE NULL
            END as STRING), 4) AS INT) AS ANIO_EGRESO
            ,cur.PERIODO_ADMISION
            ,0 AS CANT_PERIODOS_SUSPENDIDOS
            ,CAST(CASE
                WHEN
                    CAST(RIGHT(LEFT(CAST(vdcs.FCH_FIN as STRING), 7),2) AS INT) <= 3 OR CAST(RIGHT(LEFT(CAST(vdcs.FCH_FIN as STRING), 7),2) AS INT) = 8
                THEN
                        ((CAST(LEFT(CAST(CASE
                                    WHEN tit.COD_SITUACION_ACADEMICA = 'TITULADO' OR detev.COD_SITUACION_ACADEMICA = 'EGRESADO'
                                        THEN vecs.FCH_FIN
                                    ELSE NULL
                            END as STRING)
                    , 4)
                 AS INT)
                   -
                CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )
                *2)
                +   
               (0.5*(
                (CASE WHEN tit.COD_SITUACION_ACADEMICA in ( 'DIPLOMADO','TITULOINTERM','TITULADO')
                    THEN vdcs.FCH_FIN_PERIODO
                    ELSE vdcs.FCH_FIN_PERIODO
                    END)
                    - 
                (CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT)))) 

                ELSE    

                ((CAST(LEFT(CAST(CASE
                                    WHEN tit.COD_SITUACION_ACADEMICA = 'TITULADO' OR detev.COD_SITUACION_ACADEMICA = 'EGRESADO'
                                        THEN vecs.FCH_FIN
                                    ELSE NULL
                            END as STRING)
                    , 4)
                 AS INT)
                   -
                CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )
                *2)
                +   
               (0.5*(
                (CASE WHEN tit.COD_SITUACION_ACADEMICA in ( 'DIPLOMADO','TITULOINTERM','TITULADO')
                    THEN vdcs.FCH_FIN_PERIODO
                    ELSE vdcs.FCH_FIN_PERIODO
                    END)
                    - 
                (CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT)))+1)
            END AS INT) AS CANT_DURACION_EGRESO
            ,CASE
                WHEN tit.COD_SITUACION_ACADEMICA <> 'TITULADO' 
                    THEN 0
                WHEN CAST(RIGHT(LEFT(CAST(tit.SHRDGMR_GRAD_DATE as STRING), 7),2) AS INT) <= 3 OR CAST(RIGHT(LEFT(CAST(tit.SHRDGMR_GRAD_DATE as STRING), 7),2) AS INT) = 8
                    THEN
                        ((CAST(LEFT(CAST(tit.SHRDGMR_GRAD_DATE as STRING), 4) AS INT) - CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )*2 
                        + 0.5* (CAST(RIGHT(tit.PERIODO_CAMBIO, 2) AS INT ) - CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))) -0 --CANT_PERIODOS_SUSPENDIDOS
                ELSE
                    ((CAST(LEFT(CAST(tit.SHRDGMR_GRAD_DATE as STRING), 4) AS INT) - CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )*2 
                    + 0.5* (CAST(RIGHT(tit.PERIODO_CAMBIO, 2) AS INT ) - CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))+1) -0 --CANT_PERIODOS_SUSPENDIDOS
            END AS CANT_DURACION_TITULACION
            ,aluficha.PROM_LENGUAJE_MATEMATICAS
            ,aluficha.PRUEBA_PAA_HISTORIA
            ,aluficha.PRUEBA_PAA_MATEM
            ,aluficha.PRUEBA_PAA_VERBAL
            ,aluficha.PRUEBA_PCE_BIOLOGIA
            ,aluficha.PRUEBA_PCE_CSS
            ,aluficha.PRUEBA_PCE_FISICA
            ,aluficha.PRUEBA_PCE_MATEM
            ,aluficha.PRUEBA_PCE_QUIM
            ,aluficha.PRUEBA_PAES_CIENC
            ,aluficha.PRUEBA_PAES_CLEC
            ,aluficha.PRUEBA_PAES_HISCS
            ,aluficha.PRUEBA_PAES_MATM1
            ,aluficha.PRUEBA_PAES_MATM2
            ,aluficha.PRUEBA_PSU_LENG_COMUNIC
            ,aluficha.PRUEBA_PSU_MATEM
            ,aluficha.PRUEBA_PSU_HIST_CSS
            ,aluficha.PRUEBA_PSU_CIENCIA
            ,aluficha.PRUEBA_ESPECIAL
            ,aluficha.PTJE_NOTA_ENSEN_MEDIA
            ,aluficha.PTJE_POND_SELEC
            ,aluficha.PTJE_RANKING
            ,aluficha.PUESTO
            ,vnv.TOT_CURSOS_INSC_PERIODO
            ,vnv.INTERCAMBIO
            ,CASE
                WHEN titi.SHRDGMR_DEGS_CODE = 'TI'
                    THEN titi.SHRDGMR_GRAD_DATE
                else NULL
            END AS FCH_TITULO_INTERMEDIO
            ,((
                CASE
                WHEN tit.COD_SITUACION_ACADEMICA <> 'TITULADO' THEN 0
                ELSE
                    ((CAST(LEFT(CAST(tit.SHRDGMR_GRAD_DATE as STRING), 4) AS INT) - CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )*2 
                    + 0.5* (CAST(RIGHT(tit.PERIODO_CAMBIO, 2) AS INT ) - CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))+1) -0 --CANT_PERIODOS_SUSPENDIDOS
            END
            ) - (
                ltp.DURACION
            ) ) AS DURACION_EXTRA
            ,CASE   
                WHEN    ((
                        CASE
                            WHEN tit.COD_SITUACION_ACADEMICA <> 'TITULADO' 
                                THEN 0
                            ELSE
                                ((CAST(LEFT(CAST(tit.SHRDGMR_GRAD_DATE as STRING), 4) AS INT) - CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )*2 
                                + 0.5* (CAST(RIGHT(tit.PERIODO_CAMBIO, 2) AS INT ) - CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))+1) -0 --CANT_PERIODOS_SUSPENDIDOS
                        END
                        ) - (
                        ltp.DURACION
                    )) <= 0
                    THEN 'Igual a la Duración Oficial'
                WHEN    ((
                        CASE
                            WHEN tit.COD_SITUACION_ACADEMICA <> 'TITULADO' 
                                THEN 0
                            ELSE
                                ((CAST(LEFT(CAST(tit.SHRDGMR_GRAD_DATE as STRING), 4) AS INT) - CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )*2 
                                + 0.5* (CAST(RIGHT(tit.PERIODO_CAMBIO, 2) AS INT ) - CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))+1) -0 --CANT_PERIODOS_SUSPENDIDOS
                        END
                        ) - (
                        ltp.DURACION
                    )) = 1
                    THEN 'Duración Oficial + 1 Semestre'
                WHEN    ((
                        CASE
                            WHEN tit.COD_SITUACION_ACADEMICA <> 'TITULADO' 
                                THEN 0
                            ELSE
                                ((CAST(LEFT(CAST(tit.SHRDGMR_GRAD_DATE as STRING), 4) AS INT) - CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )*2 
                                + 0.5* (CAST(RIGHT(tit.PERIODO_CAMBIO, 2) AS INT ) - CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))+1) -0 --CANT_PERIODOS_SUSPENDIDOS
                        END
                        ) - (
                        ltp.DURACION
                    )) = 2
                    THEN 'Duración Oficial + 2 Semestres'
                WHEN    ((
                        CASE
                            WHEN tit.COD_SITUACION_ACADEMICA <> 'TITULADO' 
                                THEN 0
                            ELSE
                                ((CAST(LEFT(CAST(tit.SHRDGMR_GRAD_DATE as STRING), 4) AS INT) - CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )*2 
                                + 0.5* (CAST(RIGHT(tit.PERIODO_CAMBIO, 2) AS INT ) - CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))+1) -0 --CANT_PERIODOS_SUSPENDIDOS
                        END
                        ) - (
                        ltp.DURACION
                    )) = 3
                    THEN 'Duración Oficial + 3 Semestres'
                WHEN    ((
                        CASE
                            WHEN tit.COD_SITUACION_ACADEMICA <> 'TITULADO' 
                                THEN 0
                            ELSE
                                ((CAST(LEFT(CAST(tit.SHRDGMR_GRAD_DATE as STRING), 4) AS INT) - CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )*2 
                                + 0.5* (CAST(RIGHT(tit.PERIODO_CAMBIO, 2) AS INT ) - CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))+1) -0 --CANT_PERIODOS_SUSPENDIDOS
                        END
                        ) - (
                        ltp.DURACION
                    )) = 4
                    THEN 'Duración Oficial + 4 Semestres'
                WHEN    ((
                        CASE
                            WHEN tit.COD_SITUACION_ACADEMICA <> 'TITULADO' 
                                THEN 0
                            ELSE
                                ((CAST(LEFT(CAST(tit.SHRDGMR_GRAD_DATE as STRING), 4) AS INT) - CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )*2 
                                + 0.5* (CAST(RIGHT(tit.PERIODO_CAMBIO, 2) AS INT ) - CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))+1) -0 --CANT_PERIODOS_SUSPENDIDOS
                        END
                        ) - (
                        ltp.DURACION
                    )) = 5
                    THEN 'Duración Oficial + 5 Semestres'
                WHEN    ((
                        CASE
                            WHEN tit.COD_SITUACION_ACADEMICA <> 'TITULADO' 
                                THEN 0
                            ELSE
                                ((CAST(LEFT(CAST(tit.SHRDGMR_GRAD_DATE as STRING), 4) AS INT) - CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )*2 
                                + 0.5* (CAST(RIGHT(tit.PERIODO_CAMBIO, 2) AS INT ) - CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))+1) -0 --CANT_PERIODOS_SUSPENDIDOS
                        END
                        ) - (
                        ltp.DURACION
                    )) = 6
                    THEN 'Duración Oficial + 6 Semestres'
                WHEN    ((
                        CASE
                            WHEN tit.COD_SITUACION_ACADEMICA <> 'TITULADO' 
                                THEN 0
                            ELSE
                                ((CAST(LEFT(CAST(tit.SHRDGMR_GRAD_DATE as STRING), 4) AS INT) - CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )*2 
                                + 0.5* (CAST(RIGHT(tit.PERIODO_CAMBIO, 2) AS INT ) - CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))+1) -0 --CANT_PERIODOS_SUSPENDIDOS
                        END
                        ) - (
                        ltp.DURACION
                    )) >= 7
                    THEN 'Duración Oficial + 7 (o más) Semestres'
            END AS DESC_DURACION_TITULACION
            ,(
                ((CAST(LEFT(CAST(CASE
                                    WHEN tit.COD_SITUACION_ACADEMICA = 'TITULADO' OR detev.COD_SITUACION_ACADEMICA = 'EGRESADO'
                                        THEN detev.SORLFOS_ACTIVITY_DATE
                                    ELSE NULL
                            END as STRING)
                    , 4)
                 AS INT)
                   -
                CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )
                *2)
                +   
               (0.5*(
                (CASE WHEN tit.COD_SITUACION_ACADEMICA in ( 'DIPLOMADO','TITULOINTERM','TITULADO')
                    THEN CAST(RIGHT(tit.PERIODO_CAMBIO, 2) as INT) 
                    ELSE CAST(RIGHT(cur.PERIODO_CAMBIO, 2) AS INT)
                    END)
                    - 
                (CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))))
            ) - (
                ltp.DURACION
            ) AS DURACION_EXTRA_EGRESO
            ,CASE
                WHEN (
                                (
                            ((CAST(LEFT(CAST(CASE
                                                WHEN tit.COD_SITUACION_ACADEMICA = 'TITULADO' OR detev.COD_SITUACION_ACADEMICA = 'EGRESADO'
                                                    THEN detev.SORLFOS_ACTIVITY_DATE
                                                ELSE NULL
                                        END as STRING)
                                , 4)
                             AS INT)
                               -
                            CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )
                            *2)
                            +   
                           (0.5*(
                            (CASE WHEN tit.COD_SITUACION_ACADEMICA in ( 'DIPLOMADO','TITULOINTERM','TITULADO')
                                THEN CAST(RIGHT(tit.PERIODO_CAMBIO, 2) as INT) 
                                ELSE CAST(RIGHT(cur.PERIODO_CAMBIO, 2) AS INT)
                                END)
                                - 
                            (CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))))
                        ) - (
                            ltp.DURACION
                        )
                    ) >= 0
                    THEN 'Igual a la Duración Oficial'
                WHEN (
                                (
                            ((CAST(LEFT(CAST(CASE
                                                WHEN tit.COD_SITUACION_ACADEMICA = 'TITULADO' OR detev.COD_SITUACION_ACADEMICA = 'EGRESADO'
                                                    THEN detev.SORLFOS_ACTIVITY_DATE
                                                ELSE NULL
                                        END as STRING)
                                , 4)
                             AS INT)
                               -
                            CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )
                            *2)
                            +   
                           (0.5*(
                            (CASE WHEN tit.COD_SITUACION_ACADEMICA in ( 'DIPLOMADO','TITULOINTERM','TITULADO')
                                THEN CAST(RIGHT(tit.PERIODO_CAMBIO, 2) as INT) 
                                ELSE CAST(RIGHT(cur.PERIODO_CAMBIO, 2) AS INT)
                                END)
                                - 
                            (CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))))
                        ) - (
                            ltp.DURACION
                        )
                    ) = 1
                    THEN 'Duración Oficial + 1 Semestre'
                WHEN (
                                (
                            ((CAST(LEFT(CAST(CASE
                                                WHEN tit.COD_SITUACION_ACADEMICA = 'TITULADO' OR detev.COD_SITUACION_ACADEMICA = 'EGRESADO'
                                                    THEN detev.SORLFOS_ACTIVITY_DATE
                                                ELSE NULL
                                        END as STRING)
                                , 4)
                             AS INT)
                               -
                            CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )
                            *2)
                            +   
                           (0.5*(
                            (CASE WHEN tit.COD_SITUACION_ACADEMICA in ( 'DIPLOMADO','TITULOINTERM','TITULADO')
                                THEN CAST(RIGHT(tit.PERIODO_CAMBIO, 2) as INT) 
                                ELSE CAST(RIGHT(cur.PERIODO_CAMBIO, 2) AS INT)
                                END)
                                - 
                            (CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))))
                        ) - (
                            ltp.DURACION
                        )
                    ) = 2
                    THEN 'Duración Oficial + 2 Semestres'
                WHEN (
                                (
                            ((CAST(LEFT(CAST(CASE
                                                WHEN tit.COD_SITUACION_ACADEMICA = 'TITULADO' OR detev.COD_SITUACION_ACADEMICA = 'EGRESADO'
                                                    THEN detev.SORLFOS_ACTIVITY_DATE
                                                ELSE NULL
                                        END as STRING)
                                , 4)
                             AS INT)
                               -
                            CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )
                            *2)
                            +   
                           (0.5*(
                            (CASE WHEN tit.COD_SITUACION_ACADEMICA in ( 'DIPLOMADO','TITULOINTERM','TITULADO')
                                THEN CAST(RIGHT(tit.PERIODO_CAMBIO, 2) as INT) 
                                ELSE CAST(RIGHT(cur.PERIODO_CAMBIO, 2) AS INT)
                                END)
                                - 
                            (CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))))
                        ) - (
                            ltp.DURACION
                        )
                    ) = 3
                    THEN 'Duración Oficial + 3 Semestres'
                WHEN (
                                (
                            ((CAST(LEFT(CAST(CASE
                                                WHEN tit.COD_SITUACION_ACADEMICA = 'TITULADO' OR detev.COD_SITUACION_ACADEMICA = 'EGRESADO'
                                                    THEN detev.SORLFOS_ACTIVITY_DATE
                                                ELSE NULL
                                        END as STRING)
                                , 4)
                             AS INT)
                               -
                            CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )
                            *2)
                            +   
                           (0.5*(
                            (CASE WHEN tit.COD_SITUACION_ACADEMICA in ( 'DIPLOMADO','TITULOINTERM','TITULADO')
                                THEN CAST(RIGHT(tit.PERIODO_CAMBIO, 2) as INT) 
                                ELSE CAST(RIGHT(cur.PERIODO_CAMBIO, 2) AS INT)
                                END)
                                - 
                            (CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))))
                        ) - (
                            ltp.DURACION
                        )
                    ) = 4
                    THEN 'Duración Oficial + 4 Semestres'
                WHEN (
                                (
                            ((CAST(LEFT(CAST(CASE
                                                WHEN tit.COD_SITUACION_ACADEMICA = 'TITULADO' OR detev.COD_SITUACION_ACADEMICA = 'EGRESADO'
                                                    THEN detev.SORLFOS_ACTIVITY_DATE
                                                ELSE NULL
                                        END as STRING)
                                , 4)
                             AS INT)
                               -
                            CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )
                            *2)
                            +   
                           (0.5*(
                            (CASE WHEN tit.COD_SITUACION_ACADEMICA in ( 'DIPLOMADO','TITULOINTERM','TITULADO')
                                THEN CAST(RIGHT(tit.PERIODO_CAMBIO, 2) as INT) 
                                ELSE CAST(RIGHT(cur.PERIODO_CAMBIO, 2) AS INT)
                                END)
                                - 
                            (CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))))
                        ) - (
                            ltp.DURACION
                        )
                    ) = 5
                    THEN 'Duración Oficial + 5 Semestres'
                WHEN (
                                (
                            ((CAST(LEFT(CAST(CASE
                                                WHEN tit.COD_SITUACION_ACADEMICA = 'TITULADO' OR detev.COD_SITUACION_ACADEMICA = 'EGRESADO'
                                                    THEN detev.SORLFOS_ACTIVITY_DATE
                                                ELSE NULL
                                        END as STRING)
                                , 4)
                             AS INT)
                               -
                            CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )
                            *2)
                            +   
                           (0.5*(
                            (CASE WHEN tit.COD_SITUACION_ACADEMICA in ( 'DIPLOMADO','TITULOINTERM','TITULADO')
                                THEN CAST(RIGHT(tit.PERIODO_CAMBIO, 2) as INT) 
                                ELSE CAST(RIGHT(cur.PERIODO_CAMBIO, 2) AS INT)
                                END)
                                - 
                            (CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))))
                        ) - (
                            ltp.DURACION
                        )
                    ) = 6
                    THEN 'Duración Oficial + 6 Semestres'
                WHEN (
                                (
                            ((CAST(LEFT(CAST(CASE
                                                WHEN tit.COD_SITUACION_ACADEMICA = 'TITULADO' OR detev.COD_SITUACION_ACADEMICA = 'EGRESADO'
                                                    THEN detev.SORLFOS_ACTIVITY_DATE
                                                ELSE NULL
                                        END as STRING)
                                , 4)
                             AS INT)
                               -
                            CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )
                            *2)
                            +   
                           (0.5*(
                            (CASE WHEN tit.COD_SITUACION_ACADEMICA in ( 'DIPLOMADO','TITULOINTERM','TITULADO')
                                THEN CAST(RIGHT(tit.PERIODO_CAMBIO, 2) as INT) 
                                ELSE CAST(RIGHT(cur.PERIODO_CAMBIO, 2) AS INT)
                                END)
                                - 
                            (CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))))
                        ) - (
                            ltp.DURACION
                        )
                    ) >= 7
                    THEN 'Duración Oficial + 7 (o más) Semestres'
            END AS DESC_DURACION_EGRESO
            ,aluficha.TRAMO_PUNTAJE_PONDERADO AS TRAMO_PTJE
            ,(
                CASE
                    WHEN tit.COD_SITUACION_ACADEMICA <> 'TITULADO' THEN 0
                ELSE
                    ((CAST(LEFT(CAST(tit.SHRDGMR_GRAD_DATE as STRING), 4) AS INT) - CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )*2 
                    + 0.5* (CAST(RIGHT(tit.PERIODO_CAMBIO, 2) AS INT ) - CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))+1) -0 --CANT_PERIODOS_SUSPENDIDOS
                END
            ) / (
                ltp.DURACION
            ) AS REAL_OFICIAL
            ,(
                ((CAST(LEFT(CAST(CASE
                                    WHEN tit.COD_SITUACION_ACADEMICA = 'TITULADO' OR detev.COD_SITUACION_ACADEMICA = 'EGRESADO'
                                        THEN detev.SORLFOS_ACTIVITY_DATE
                                    ELSE NULL
                            END as STRING)
                    , 4)
                 AS INT)
                   -
                CAST(LEFT(cur.PERIODO_ADMISION, 4) AS INT) )
                *2)
                +   
                (0.5*(
                (CASE WHEN tit.COD_SITUACION_ACADEMICA in ( 'DIPLOMADO','TITULOINTERM','TITULADO')
                    THEN CAST(RIGHT(tit.PERIODO_CAMBIO, 2) as INT) 
                    ELSE CAST(RIGHT(cur.PERIODO_CAMBIO, 2) AS INT)
                    END)
                    - 
                (CAST(RIGHT(cur.PERIODO_ADMISION, 2) AS INT))))
            ) / (
                ltp.DURACION
            ) AS EGRESO_OFICIAL
            ,CAST(CURRENT_DATE() AS DATE) AS FCH_CARGA
        FROM
            (
                SELECT
                    GTVSDAX_EXTERNAL_CODE PERIODO_VIGENTE
                FROM
                    silver.mst_arg_periodo
                WHERE
                    GTVSDAX_INTERNAL_CODE_GROUP='UC_PERIODO'
                    AND  GTVSDAX_INTERNAL_CODE='PERACADVIG'
            ) PERIODO_ACADEM,
            (
                SELECT
                    mta.RUT
                    ,fta.ID_CARRERA
                    ,fta.ANIO_FICHA
                    ,CASE
                        WHEN afa.COD_PERIODO_FICHA = 21
                            THEN 20
                        ELSE afa.COD_PERIODO_FICHA
                    END AS COD_PERIODO_FICHA_C
                    ,fta.*
                FROM
                    silver.MST_TRV_ALUMNO  mta --datos de alumno de admision(ingreso a carrera)
                INNER JOIN
                    silver.adm_ficha_alumno afa --datos de inscripcion de ficha(solo info academica)
                    ON afa.COD_ALUMNO =mta.COD_ALUMNO
                LEFT JOIN
                    gold.ft_admision fta
                    ON fta.ID_FICHA_ALUMNO = afa.COD_FICHA_ALUMNO
                WHERE fta.ANIO_FICHA >= 2000
            ) aluficha
        INNER JOIN
            GOLD.LK_PERSONA_BANNER lpb --datos de persona
            ON aluficha.RUT = lpb.RUT
        INNER JOIN
            (
                SELECT
                    sc.*
                    ,n.ID_CARRERA
                FROM
                    silver.mst_arg_curriculum sc
                LEFT JOIN
                    (
                        SELECT 
                            NOM_TABLA,
                            NOM_ATRIBUTO,
                            PK_TABLA,
                            CAST(DESC_ATRIBUTO AS INT) AS COD_CARRERA
                        FROM
                            SILVER.MST_ARG_ATRIBUTO
                        WHERE
                            NOM_TABLA = "SMRPRLE"
                            AND NOM_ATRIBUTO = 'STVDRES_CODE' 
                    ) codcar
                    ON codcar.PK_TABLA = sc.COD_PROGRAMA
                LEFT JOIN
                    gold.lk_trv_carrera n
                    ON n.COD_CARRERA = codcar.COD_CARRERA
                WHERE
                    sc.FLAG_TITULADO = 'LEARNER'--R1
                    AND sc.COD_CURRICULUM = (
                        SELECT MAX(sc2.COD_CURRICULUM)
                        FROM silver.mst_arg_curriculum sc2
                        WHERE sc2.ID_PERSONA = sc.ID_PERSONA
                        AND sc2.COD_PROGRAMA = sc.COD_PROGRAMA
                        AND sc2.PERIODO_ADMISION = sc.PERIODO_ADMISION
                        AND sc2.FLAG_TITULADO ='LEARNER'
                        AND sc2.PERIODO_CAMBIO = (
                            SELECT MAX(sc4.PERIODO_CAMBIO)
                            FROM silver.mst_arg_curriculum sc4
                            WHERE sc2.ID_PERSONA = sc4.ID_PERSONA
                            AND sc2.COD_PROGRAMA = sc4.COD_PROGRAMA
                            AND sc2.PERIODO_ADMISION = sc4.PERIODO_ADMISION
                            AND sc4.FLAG_TITULADO ='LEARNER'
                            AND sc4.PERIODO_CAMBIO <= (SELECT PERIODO_VIGENTE FROM PERIODOS)
                        )
                    )
            ) cur
            ON cur.ID_PERSONA = lpb.ID_PERSONA
            AND cur.ID_CARRERA = aluficha.ID_CARRERA
            AND cur.PERIODO_ADMISION = CONCAT(aluficha.ANIO_FICHA, aluficha.COD_PERIODO_FICHA_C)
        LEFT JOIN
            (
                SELECT
                    *
                FROM
                    gold.FT_ALUMNOS_VIG_NOVIG
                WHERE
                    PERIODO_ACADEMICO = (
                        SELECT
                            GTVSDAX_EXTERNAL_CODE PERIODO_VIGENTE
                        FROM
                            silver.mst_arg_periodo
                        WHERE
                            GTVSDAX_INTERNAL_CODE_GROUP='UC_PERIODO'
                            AND  GTVSDAX_INTERNAL_CODE='PERACADVIG'
                    )
            ) vnv
            ON vnv.ID_PERSONA = cur.ID_PERSONA
            AND cur.PERIODO_ADMISION = vnv.PERIODO_ADMISION
            AND vnv.ID_CARRERA = cur.ID_CARRERA
        LEFT JOIN
            (
                SELECT
                    *
                FROM 
                    (
                        SELECT
                            CASE
                                WHEN
                                    cur.COD_NIVEL IN ('PT','MG','DT')
                                    THEN ROW_NUMBER() OVER (PARTITION BY CUR.ID_PERSONA,CUR.COD_PROGRAMA, CUR.PERIODO_ADMISION
                                    ORDER BY b.STVDEGS_NEXT_STATUS DESC, tto.PRIORIDAD ASC, tgo.PRIORIDAD DESC)
                                ELSE
                                    ROW_NUMBER() OVER (PARTITION BY CUR.ID_PERSONA,CUR.COD_PROGRAMA, CUR.PERIODO_ADMISION
                                    ORDER BY b.STVDEGS_NEXT_STATUS DESC, tto.PRIORIDAD ASC, tgo.PRIORIDAD ASC)
                            END AS RowNum
                            ,cur.*
                            ,a.SHRDGMR_MAJR_CODE_1 AS COD_TITULO_GRADO
                            ,a.SHRDGMR_ACYR_CODE AS ANIO_TITULACION
                            ,a.SHRDGMR_GRAD_DATE
                            ,a.SHRDGMR_DEGS_CODE
                            ,FOS.COD_SITUACION_ACADEMICA
                            ,cca.COD_CARRERA
                        FROM
                            hive_metastore.silver.mst_arg_curriculum CUR
                        JOIN
                            silver.mst_arg_detalle_evento FOS
                            ON CUR.ID_PERSONA = FOS.ID_PERSONA
                            AND CUR.COD_CURRICULUM = FOS.COD_CURRICULUM
                            AND CUR.PERIODO_CAMBIO = FOS.COD_PERIODO
                            AND FOS.COD_SITUACION_ACADEMICA IN ( 'DIPLOMADO','TITULOINTERM','TITULADO')
                        JOIN
                            silver.mst_arg_shrdgmr a
                            ON a.SHRDGMR_PIDM = CUR.ID_PERSONA
                            AND a.SHRDGMR_SEQ_NO = CUR.SEQ_PLAN
                            AND a.SHRDGMR_PROGRAM = CUR.COD_PROGRAMA
                            AND a.SHRDGMR_DEGS_CODE in ('TD','DI','TI')
                        JOIN
                            hive_metastore.silver.mst_trv_stvdegs b
                            ON a.shrdgmr_degs_code= b.STVDEGS_CODE
                        LEFT JOIN
                            CODCAR cca
                            ON cur.COD_PROGRAMA = cca.COD_PROGRAMA
                        LEFT JOIN
                            (
                                SELECT
                                    PK_TABLA AS COD_TITULO_GRADO
                                    ,DESC_ATRIBUTO AS PRIORIDAD
                                FROM
                                    silver.MST_ARG_ATRIBUTO
                                WHERE
                                   NOM_TABLA = 'STVMAJR'
                                   AND NOM_ATRIBUTO = 'TIPO_TITULO'
                            )tto
                            ON tto.COD_TITULO_GRADO = a.SHRDGMR_MAJR_CODE_1
                        LEFT JOIN
                            (
                                SELECT
                                    PK_TABLA AS COD_TITULO_GRADO
                                    ,DESC_ATRIBUTO AS PRIORIDAD
                                FROM
                                    silver.MST_ARG_ATRIBUTO
                                WHERE
                                   NOM_TABLA = 'STVMAJR'
                                   AND NOM_ATRIBUTO = 'TIPO_GRADO'
                            )tgo
                            ON tgo.COD_TITULO_GRADO = a.SHRDGMR_MAJR_CODE_1
                        where
                            FLAG_TITULADO = 'OUTCOME' AND
                            FOS.COD_SITUACION_ACADEMICA <> 'SOUGHT'
                            and b.STVDEGS_NEXT_STATUS IS NOT null
                    ) X
                WHERE X.RowNum = 1
            ) tit
            ON tit.ID_PERSONA = cur.ID_PERSONA
            AND tit.COD_PROGRAMA = cur.COD_PROGRAMA
            AND tit.PERIODO_ADMISION = cur.PERIODO_ADMISION
        LEFT JOIN
            (
                SELECT
                    *
                FROM 
                    (
                        SELECT
                            CASE
                                WHEN
                                    cur.COD_NIVEL IN ('PT','MG','DT')
                                    THEN ROW_NUMBER() OVER (PARTITION BY CUR.ID_PERSONA,CUR.cca.COD_CARRERA, CUR.PERIODO_ADMISION
                                    ORDER BY b.STVDEGS_NEXT_STATUS DESC, tto.PRIORIDAD ASC, tgo.PRIORIDAD DESC)
                                ELSE
                                    ROW_NUMBER() OVER (PARTITION BY CUR.ID_PERSONA,CUR.cca.COD_CARRERA, CUR.PERIODO_ADMISION 
                                    ORDER BY b.STVDEGS_NEXT_STATUS DESC, tto.PRIORIDAD ASC, tgo.PRIORIDAD ASC)
                            END AS RowNum
                            ,cur.*
                            ,a.SHRDGMR_MAJR_CODE_1 AS COD_TITULO_GRADO
                            ,a.SHRDGMR_ACYR_CODE AS ANIO_TITULACION
                            ,a.SHRDGMR_GRAD_DATE
                            ,a.SHRDGMR_DEGS_CODE
                            ,FOS.COD_SITUACION_ACADEMICA
                            ,cca.COD_CARRERA
                        FROM
                            hive_metastore.silver.mst_arg_curriculum CUR
                        JOIN 
                            silver.mst_arg_detalle_evento FOS
                            ON CUR.ID_PERSONA = FOS.ID_PERSONA
                            AND CUR.COD_CURRICULUM = FOS.COD_CURRICULUM
                            AND CUR.PERIODO_CAMBIO = FOS.COD_PERIODO
                            AND FOS.COD_SITUACION_ACADEMICA = 'TITULOINTERM'
                        JOIN
                            silver.mst_arg_shrdgmr a
                            ON a.SHRDGMR_PIDM = CUR.ID_PERSONA
                            AND a.SHRDGMR_SEQ_NO = CUR.SEQ_PLAN
                            AND a.SHRDGMR_PROGRAM = CUR.COD_PROGRAMA
                            AND a.SHRDGMR_DEGS_CODE = 'TI'
                        JOIN
                            hive_metastore.silver.mst_trv_stvdegs b
                            ON a.shrdgmr_degs_code= b.STVDEGS_CODE
                        LEFT JOIN
                            CODCAR cca
                            ON cur.COD_PROGRAMA = cca.COD_PROGRAMA
                        LEFT JOIN
                            (
                                SELECT
                                    PK_TABLA AS COD_TITULO_GRADO
                                    ,DESC_ATRIBUTO AS PRIORIDAD
                                FROM
                                    silver.MST_ARG_ATRIBUTO
                                WHERE
                                   NOM_TABLA = 'STVMAJR'
                                   AND NOM_ATRIBUTO = 'TIPO_TITULO'
                            )tto
                            ON tto.COD_TITULO_GRADO = a.SHRDGMR_MAJR_CODE_1
                        LEFT JOIN
                            (
                                SELECT
                                    PK_TABLA AS COD_TITULO_GRADO
                                    ,DESC_ATRIBUTO AS PRIORIDAD
                                FROM
                                    silver.MST_ARG_ATRIBUTO
                                WHERE
                                   NOM_TABLA = 'STVMAJR'
                                   AND NOM_ATRIBUTO = 'TIPO_GRADO'
                            )tgo
                            ON tgo.COD_TITULO_GRADO = a.SHRDGMR_MAJR_CODE_1
                        where
                            FLAG_TITULADO = 'OUTCOME' AND
                            FOS.COD_SITUACION_ACADEMICA <> 'SOUGHT'
                            and b.STVDEGS_NEXT_STATUS IS NOT null
                    ) X
                WHERE X.RowNum = 1
            ) titi
            ON titi.ID_PERSONA = cur.ID_PERSONA
            AND titi.COD_CARRERA = cur.ID_CARRERA
            AND titi.PERIODO_ADMISION = cur.PERIODO_ADMISION
        LEFT JOIN
            (
                SELECT DISTINCT
                   mde.*
                   ,av.DESC_ATRIBUTO
                FROM
                   silver.mst_arg_detalle_evento mde
                INNER JOIN
                   (
                    SELECT
                        PK_TABLA
                        ,DESC_ATRIBUTO
                    FROM
                        silver.mst_arg_atributo
                    WHERE
                        NOM_TABLA = 'STVCSTS'
                        AND NOM_ATRIBUTO = 'VIGENCIA'
                        AND DESC_ATRIBUTO IN ('N','S')
                        AND PK_TABLA NOT IN ('CHANGED' ,'TERMPLANCOMUN')
                   ) av
                   ON (mde.COD_SITUACION_ACADEMICA = av.PK_TABLA
                   AND mde.COD_PERIODO <= (SELECT PERIODO_VIGENTE FROM PERIODOS))
                   OR mde.COD_SITUACION_ACADEMICA = "TRASPASADO"
            ) detev
            ON detev.ID_PERSONA = cur.ID_PERSONA
            AND detev.COD_CURRICULUM = cur.COD_CURRICULUM
            AND detev.FLAG_MAJOR = 'MAJOR' --R1
        LEFT JOIN
            GOLD.LK_TRV_PROGRAMA ltp
            ON cur.COD_PROGRAMA = ltp.ID_PROGRAMA
        LEFT JOIN 
            silver.MST_TRV_GOBINTL intl 
            ON cur.ID_PERSONA = intl.GOBINTL_PIDM
        LEFT JOIN
            (
                SELECT 
                    ROW_NUMBER() OVER(PARTITION BY SPRADDR_PIDM ORDER BY SPRADDR_SEQNO DESC) AS ROWNUM
                    ,dr.*
                FROM 
                    silver.MST_TRV_SPRADDR dr
                WHERE
                    dr.SPRADDR_ATYP_CODE = 'DP'
            ) ddr
            ON cur.ID_PERSONA = ddr.SPRADDR_PIDM 
            AND ddr.ROWNUM=1
        LEFT JOIN 
            gold.LK_CIUDAD cty 
            ON UPPER(ddr.SPRADDR_CITY)= cty.DESC_CIUDAD
        LEFT JOIN 
            silver.MST_ARG_UNIDAD_ACADEMICA ua 
            ON cur.COD_UA =ua.COD_UNIDAD_ACADEMICA
        LEFT JOIN 
            silver.MST_ADM_COLEGIO cole 
            ON aluficha.ID_COLEGIO = cole.ID_COLEGIO
        LEFT JOIN 
            silver.MST_TRV_PARAM ramed 
            ON ramed.COD_PARAM = cole.COD_TIPO_EDUCACION 
            AND ramed.TIPO_PARAM = 1
        LEFT JOIN
            gold.LK_TIPO_ESTABLECIMIENTO lte
            ON ramed.COD_PARAM = lte.COD_TIPO_ESTABLECIMIENTO
        LEFT JOIN
            gold.lk_titulo lttg
            ON tit.COD_TITULO_GRADO = lttg.COD_TITULO
        LEFT JOIN
            gold.lk_titulo lttgi
            ON titi.COD_TITULO_GRADO = lttgi.COD_TITULO
        LEFT JOIN
            (
                SELECT
                    *
                FROM
                    (
                        SELECT
                            ROW_NUMBER() OVER(PARTITION BY a.ID_PERSONA,a.COD_PROGRAMA,a.PERIODO_ADMISION ORDER BY b.FCH_FIN ASC) AS ROWNUM
                            ,b.FCH_FIN
                            ,CASE
                                WHEN
                                    CAST(RIGHT(LEFT(CAST(b.FCH_FIN as STRING), 7),2) AS INT) <= 7
                                    THEN 20
                                ELSE
                                    22
                            END AS FCH_FIN_PERIODO
                            ,a.ID_PERSONA
                            ,a.COD_PROGRAMA
                            ,a.PERIODO_ADMISION
                            ,a.SEQ_PLAN
                        FROM
                              silver.MST_ARG_CURRICULUM a
                        INNER JOIN
                              silver.MST_ARG_DETALLE_EVENTO b
                              ON a.ID_PERSONA = b.ID_PERSONA
                              AND a.COD_CURRICULUM = b.COD_CURRICULUM
                              AND b.FLAG_MAJOR = 'MAJOR'
                              AND a.FLAG_TITULADO = 'LEARNER'
                              AND b.COD_SITUACION_ACADEMICA = 'EGRESADO'
                              AND b.COD_PERIODO <= (SELECT PERIODO_VIGENTE FROM PERIODOS)
                    )mfv
                WHERE 
              mfv.ROWNUM = 1
            ) vecs
            ON vecs.ID_PERSONA = cur.ID_PERSONA
            AND vecs.COD_PROGRAMA = cur.COD_PROGRAMA
            AND vecs.PERIODO_ADMISION = cur.PERIODO_ADMISION
        LEFT JOIN
            (
                SELECT
                      *
                FROM
                      (
                            SELECT
                                ROW_NUMBER() OVER(PARTITION BY a.ID_PERSONA,a.COD_PROGRAMA,a.PERIODO_ADMISION ORDER BY b.FCH_FIN DESC) AS ROWNUM
                                ,b.FCH_FIN
                                ,CASE
                                        WHEN
                                            CAST(RIGHT(LEFT(CAST(b.FCH_FIN as STRING), 7),2) AS INT) <= 7
                                            THEN 20
                                        ELSE
                                            22
                                    END AS FCH_FIN_PERIODO
                                  ,a.ID_PERSONA
                                  ,a.COD_PROGRAMA
                                  ,a.PERIODO_ADMISION
                                  ,a.SEQ_PLAN
                            FROM
                                  silver.MST_ARG_CURRICULUM a
                            INNER JOIN
                                  silver.MST_ARG_DETALLE_EVENTO b
                                  ON a.ID_PERSONA = b.ID_PERSONA
                                  AND a.COD_CURRICULUM = b.COD_CURRICULUM
                                  AND b.FLAG_MAJOR = 'MAJOR'
                                  AND a.FLAG_TITULADO = 'LEARNER'
                      )mfv
                WHERE 
                      mfv.ROWNUM = 1
            )vdcs
            ON vdcs.ID_PERSONA = cur.ID_PERSONA
            AND vdcs.COD_PROGRAMA = cur.COD_PROGRAMA
            AND vdcs.PERIODO_ADMISION = cur.PERIODO_ADMISION
        LEFT JOIN
            gold.LK_TRV_NIVEL niv
            ON cur.COD_NIVEL = niv.COD_NIVEL
        LEFT JOIN
            (SELECT
                  1 AS FLG_TMP
                  ,c2.ID_PERSONA
                  ,c2.PERIODO_ADMISION
                  ,LPad(ta.CURRICULUM_ANTERIOR,6,'0') AS COD_PROGRAMA
                  ,n.ID_CARRERA
            FROM
                  silver.mst_arg_tmp_estado_alumno ta
            INNER JOIN
                  silver.mst_arg_curriculum c2
                  ON ta.ID_PERSONA = c2.ID_PERSONA
                  AND ta.COD_CURRICULUM = c2.COD_CURRICULUM
            INNER JOIN
                  silver.mst_arg_detalle_evento de2
                  ON ta.ID_PERSONA = de2.ID_PERSONA
                  AND ta.COD_CURRICULUM = de2.COD_CURRICULUM
            LEFT JOIN
                    (
                        SELECT 
                            NOM_TABLA,
                            NOM_ATRIBUTO,
                            PK_TABLA,
                            CAST(DESC_ATRIBUTO AS INT) AS COD_CARRERA
                        FROM
                            SILVER.MST_ARG_ATRIBUTO
                        WHERE
                            NOM_TABLA = "SMRPRLE"
                            AND NOM_ATRIBUTO = 'STVDRES_CODE' 
                    ) codcar
                    ON codcar.PK_TABLA = c2.COD_PROGRAMA
                LEFT JOIN
                    gold.LK_TRV_CARRERA n
                    ON n.COD_CARRERA = codcar.COD_CARRERA
            WHERE
                ta.curriculum_anterior NOT IN (90001,90101,90201,70001,70101)
            )cta
            ON cta.ID_PERSONA = cur.ID_PERSONA
            AND cta.COD_PROGRAMA = cur.COD_PROGRAMA
            AND cta.PERIODO_ADMISION = cur.PERIODO_ADMISION
        LEFT JOIN
            (
                SELECT DISTINCT
                    1 AS FLG_TMP
                    ,c2.ID_PERSONA
                    ,c2.PERIODO_ADMISION
                    ,LPad(ta.CURRICULUM_ANTERIOR,6,'0') AS COD_PROGRAMA
                    ,ta.COD_PROGRAMA AS COD_PROGRAMA_ACTUAL
                    ,de2.COD_SITUACION_ACADEMICA
                    ,n.ID_CARRERA
                FROM
                    silver.mst_arg_tmp_estado_alumno ta
                INNER JOIN
                    silver.mst_arg_curriculum c2
                    ON ta.ID_PERSONA = c2.ID_PERSONA
                    AND ta.COD_CURRICULUM = c2.COD_CURRICULUM
                INNER JOIN
                    silver.mst_arg_detalle_evento de2
                    ON ta.ID_PERSONA = de2.ID_PERSONA
                    AND ta.COD_CURRICULUM = de2.COD_CURRICULUM
                LEFT JOIN
                    (
                        SELECT 
                            NOM_TABLA,
                            NOM_ATRIBUTO,
                            PK_TABLA,
                            CAST(DESC_ATRIBUTO AS INT) AS COD_CARRERA
                        FROM
                            SILVER.MST_ARG_ATRIBUTO
                        WHERE
                            NOM_TABLA = "SMRPRLE"
                            AND NOM_ATRIBUTO = 'STVDRES_CODE' 
                    ) codcar
                    ON codcar.PK_TABLA = c2.COD_PROGRAMA
                LEFT JOIN
                    gold.LK_TRV_CARRERA n
                    ON n.COD_CARRERA = codcar.COD_CARRERA
            )cta2
            ON cta.ID_PERSONA = cta2.ID_PERSONA
            AND cta.PERIODO_ADMISION = cta2.PERIODO_ADMISION
            AND cta.COD_PROGRAMA = cta2.COD_PROGRAMA_ACTUAL
            AND cta.ID_CARRERA <> cta2.ID_CARRERA
        LEFT JOIN
            (
                SELECT DISTINCT
                    1 AS FLG_TMP
                    ,c2.ID_PERSONA
                    ,c2.PERIODO_ADMISION
                    ,CAST(LPad(ta.CURRICULUM_ANTERIOR,6,'0') AS INT) AS COD_PROGRAMA
                    ,ta.COD_PROGRAMA AS COD_PROGRAMA_ACTUAL
                    ,de2.COD_SITUACION_ACADEMICA
                    ,n.ID_CARRERA
                FROM
                    silver.mst_arg_tmp_estado_alumno ta
                INNER JOIN
                    silver.mst_arg_curriculum c2
                    ON ta.ID_PERSONA = c2.ID_PERSONA
                    AND ta.COD_CURRICULUM = c2.COD_CURRICULUM
                INNER JOIN
                    silver.mst_arg_detalle_evento de2
                    ON ta.ID_PERSONA = de2.ID_PERSONA
                    AND ta.COD_CURRICULUM = de2.COD_CURRICULUM
                LEFT JOIN
                    (
                        SELECT 
                            NOM_TABLA,
                            NOM_ATRIBUTO,
                            PK_TABLA,
                            CAST(DESC_ATRIBUTO AS INT) AS COD_CARRERA
                        FROM
                            SILVER.MST_ARG_ATRIBUTO
                        WHERE
                            NOM_TABLA = "SMRPRLE"
                            AND NOM_ATRIBUTO = 'STVDRES_CODE' 
                    ) codcar
                    ON codcar.PK_TABLA = c2.COD_PROGRAMA
                LEFT JOIN
                    gold.LK_TRV_CARRERA n
                    ON n.COD_CARRERA = codcar.COD_CARRERA
                WHERE
                    ta.curriculum_anterior IN (90001,90101,90201)
            )cta3
            ON cta3.ID_PERSONA = cur.ID_PERSONA
            AND cta3.PERIODO_ADMISION = cur.PERIODO_ADMISION
            AND cta3.COD_PROGRAMA = cur.COD_PROGRAMA
        WHERE
            cta2.FLG_TMP = 1 OR
            cta.FLG_TMP IS NULL
    ) alt
LEFT JOIN
    gold.LK_ORDEN_SITUACION_ACADEMICA osa
    ON osa.COD_SITUACION_ACADEMICA = alt.SITUACION_ACADEMICA_ACTUAL
                             """
spark.sql(query_q).createOrReplaceTempView("tasa_tit")

d_table = spark.sql("SELECT * FROM tasa_tit WHERE ORDEN = 1")

# COMMAND ----------

# DBTITLE 1,Se crea una variable con el periodo a guardar, este es movil y depende del periodo vigente
rw_var = int(spark.sql("SELECT GTVSDAX_EXTERNAL_CODE FROM silver.mst_arg_periodo WHERE GTVSDAX_INTERNAL_CODE_GROUP='UC_PERIODO' AND GTVSDAX_INTERNAL_CODE='PERACADVIG'").collect()[0][0])

# COMMAND ----------

# DBTITLE 1,Creacion de esquema en catalogo DataBricks
# MAGIC %sql
# MAGIC CREATE SCHEMA  IF NOT EXISTS  gold

# COMMAND ----------

# DBTITLE 1,Guardado de tabla delta en ruta gold y registro en catalogo de DataBricks
delta_tbl = gold_routhe+gold_tbl_name
d_table.write.format("delta").partitionBy(partition_field).mode("overwrite").option("replaceWhere", f"{partition_field} = {rw_var}") \
.option("overwriteSchema", "true").option("mergeSchema", "true").option("path", delta_tbl).saveAsTable(schema+gold_tbl_name)

# COMMAND ----------

# DBTITLE 1,Variables Logs
#aqui se declaran de manera standar los campos necesarios para la generacion de los logs de metadata y lineage
entity_name = tbl
applicant_id = "TASA_TITULACION_GOLD"
description = "Carga de tabla para modelo gold de TASA_TITULACION"
business_domain = "TASA_TITULACION"
business_subdomain = "TASA_TITULACION"
business_usability = "Analisis and reporting"
business_engineer = [""]
business_owner = [""]
business_steward = [""]
business_origin_systems =["SATURN", "BANINST1", "BANNER_UC", "REGACAD", "GENERAL", "UC_BANNER", "ADMISION", "DASE", "GENERAL"]
business_sensitive_columns = [""]
step_stageId = stage_id
step_stage_zone = zone
step_stage_description = "Carga en capa "+zone+" de la tabla "+entity_name
step_extract_description = "Proceso de carga de tabla "+gold_tbl_name
step_extract_records = int(spark.sql("SELECT COUNT(1) FROM GOLD.FT_TASA_TITULACION").collect()[0][0])
step_extract_viewname = gold_tbl_name
step_extract_sourceFile = "N/A"
step_transform_description = step_extract_description
step_transform_query = query_q
step_load_description = step_extract_description
step_load_records = step_extract_records

# COMMAND ----------

# DBTITLE 1,Variables de log
#principalmente variables de termino de ejecucion
end_process = datetime.now()
end_process_time = end_process.strftime("%Y-%m-%d %H:%M:%S")
dtime = start_process - end_process
elapsed_seconds_time = str(int(dtime.total_seconds()))

# COMMAND ----------

step_load_destination_file = delta_tbl
step_load_destination_table = schema+gold_tbl_name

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