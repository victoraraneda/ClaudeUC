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
tbl = "FT_TITULO_GRADO"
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
    .appName("SITAL") \
    .config("spark.eventlog.enabled", "true") \
    .getOrCreate()

# COMMAND ----------

# DBTITLE 1,Generacion df tabla delta
#generacion script sql para lectura de capa silver y generacion de tabla gold
query_q = f"""
SELECT DISTINCT
    vnv.ID_PERSONA
    ,vnv.ID_PROGRAMA
    ,vnv.ID_CARRERA
    ,vnv.ID_SITUACION_ACADEMICA
    ,vnv.FLG_TMP
    ,vnv.FLG_CCT
    ,vnv.RSA_COD_PROGRAMA_ANT
    ,vnv.ID_FACULTAD
    ,vnv.ID_UNIDAD_ACADEMICA
    ,COALESCE(intl.GOBINTL_NATN_CODE_LEGAL,-1) AS ID_PAIS_NACIMIENTO --ID_PAIS
    ,CAST(COALESCE(ddr.SPRADDR_STAT_CODE,-1) AS INT) AS ID_REGION
    ,COALESCE(cty.ID_CIUDAD,-1) as ID_CIUDAD
    ,CAST(COALESCE(ddr.SPRADDR_CNTY_CODE,-1) AS INT) as ID_COMUNA
    ,vnv.ID_TITULO_GRADO AS ID_TITULO
    ,CAST(vnv.ID_TIPO_TITULO AS INT) AS ID_TIPO_TITULO
    ,vnv.ID_ESTADO_TITULO
    ,COALESCE(intl.GOBINTL_NATN_CODE_BIRTH,-1) AS ID_PAIS_CIUDADANIA --ID_PAIS_ORIGEN
    ,vnv.ID_VIA_ADMISION_BANNER
    ,vnv.ID_NIVEL_PROGRAMA
    ,vnv.FCH_TITULACION
    ,vnv.FCH_CAMBIO_SITUACION_ACADEMICA
    ,vnv.FCH_REGISTRO
    ,vnv.PERIODO_ADMISION
    ,vnv.PERIODO_TITULACION
    ,CAST(vnv.ANIO_ADMISION AS INT) AS ANIO_ADMISION
    ,CAST(vnv.ANIO_TITULACION AS INT) AS ANIO_TITULACION
    ,vnv.CANT_PERIODOS_SUSPENDIDOS
    ,vnv.CANT_TIEMPO_TITULACION
    ,vnv.USUARIO
    ,vnv.SITUACION_LEARNER
    ,vnv.MARCA_TITULADO
    ,vnv.VOTO_DISTINCION
    ,CAST(vnv.NOTA_TITULACION AS FLOAT) AS NOTA_TITULACION
    ,CASE
        WHEN
            vnv.FLG_TMP = 1 OR vnv.FLG_CCT = 1
            THEN 0
        ELSE
            vnv.MARCA_ULTIMO_TITULO
    END AS MARCA_ULTIMO_TITULO
    ,vnv.MARCA_ULTIMO_TITULO AS MARCA_ULTIMO_TITULO_SF
    ,vnv.ID_PERSONA AS ID_CONTACTO
    ,COALESCE(aluficha.ID_DETALLE_VIA_ADMISION,-1) AS ID_DETALLE_VIA_ADMISION
    ,vnv.FCH_CARGA
    ,vnv.PERIODO_ACADEMICO
FROM
  (WITH 
  PERIODOS AS(
    SELECT
      GTVSDAX_EXTERNAL_CODE PERIODO_VIGENTE
    FROM
      silver.mst_arg_periodo
    WHERE
      GTVSDAX_INTERNAL_CODE_GROUP='UC_PERIODO'
      AND  GTVSDAX_INTERNAL_CODE='PERACADVIG'
  )
  SELECT DISTINCT
    CAST(CURRENT_DATE() AS DATE) AS FCH_CARGA
    ,a.id_persona AS ID_PERSONA
    ,cta.COD_PROGRAMA AS RSA_COD_PROGRAMA
    ,cta.COD_PROGRAMA_ANT AS RSA_COD_PROGRAMA_ANT
    ,NVL(cta2.FLG_TMP, 0) AS FLG_TMP
    ,NVL(cct.FLG_CCT, 0) AS FLG_CCT
    ,CASE
      WHEN
        c.COD_VIA_ADMISION = 'ST'
      THEN
        0
      ELSE
        CAST(NVL(c.COD_VIA_ADMISION, -1) AS INT)
    END AS ID_VIA_ADMISION_BANNER
    ,CASE
        WHEN cout.RowNum = 1
            THEN 1
        ELSE 0
    END AS MARCA_ULTIMO_TITULO
    ,letit.ID_ESTADO_TITULO
    ,cout.SHRDGMR_GRAD_DATE AS FCH_TITULACION
    ,b.FCH_FIN AS FCH_CAMBIO_SITUACION_ACADEMICA
    ,cout.SORLFOS_ACTIVITY_DATE AS FCH_REGISTRO
    ,CASE  
      WHEN CAST(RIGHT(LEFT(CAST(cout.SHRDGMR_GRAD_DATE as STRING), 7),2) AS INT) <= 7 
        THEN CAST(CONCAT(LEFT(cout.SHRDGMR_GRAD_DATE,4), '20') AS INT)
			WHEN CAST(RIGHT(LEFT(CAST(cout.SHRDGMR_GRAD_DATE as STRING), 7),2) AS INT) > 7 
        THEN CAST(CONCAT(LEFT(cout.SHRDGMR_GRAD_DATE,4), '22') AS INT)
    END AS PERIODO_TITULACION
    ,cout.ANIO_TITULACION AS ANIO_TITULACION
    ,CASE
        WHEN cout.COD_SITUACION_ACADEMICA <> 'TITULADO' THEN 0
        WHEN CAST(RIGHT(LEFT(CAST(cout.SHRDGMR_GRAD_DATE as STRING), 7),2) AS INT) <= 3 OR CAST(RIGHT(LEFT(CAST(cout.SHRDGMR_GRAD_DATE as STRING), 7),2) AS INT) = 8
            THEN ((CAST(LEFT(CAST(cout.SHRDGMR_GRAD_DATE as STRING), 4) AS INT) - CAST(LEFT(c.periodo_admision, 4) AS INT) )*2 
            + 0.5* (CAST(RIGHT(CASE  
      WHEN CAST(RIGHT(LEFT(CAST(cout.SHRDGMR_GRAD_DATE as STRING), 7),2) AS INT) <= 7 
        THEN CONCAT(LEFT(cout.SHRDGMR_GRAD_DATE,4), '20')
			WHEN CAST(RIGHT(LEFT(CAST(cout.SHRDGMR_GRAD_DATE as STRING), 7),2) AS INT) > 7 
        THEN CONCAT(LEFT(cout.SHRDGMR_GRAD_DATE,4), '22')
    END, 2) AS INT ) - CAST(RIGHT(c.periodo_admision, 2) AS INT))) -0
        ELSE
            ((CAST(LEFT(CAST(cout.SHRDGMR_GRAD_DATE as STRING), 4) AS INT) - CAST(LEFT(c.periodo_admision, 4) AS INT) )*2 
            + 0.5* (CAST(RIGHT(CASE  
      WHEN CAST(RIGHT(LEFT(CAST(cout.SHRDGMR_GRAD_DATE as STRING), 7),2) AS INT) <= 7 
        THEN CONCAT(LEFT(cout.SHRDGMR_GRAD_DATE,4), '20')
			WHEN CAST(RIGHT(LEFT(CAST(cout.SHRDGMR_GRAD_DATE as STRING), 7),2) AS INT) > 7 
        THEN CONCAT(LEFT(cout.SHRDGMR_GRAD_DATE,4), '22')
    END, 2) AS INT ) - CAST(RIGHT(c.periodo_admision, 2) AS INT))+1) -0
    END AS CANT_TIEMPO_TITULACION
    ,b.SORLFOS_USER_ID_UPDATE AS USUARIO
    ,b.COD_SITUACION_ACADEMICA AS SITUACION_LEARNER
    ,cout.VOTO_DISTINCION
    ,cout.NOTA_TITULACION
    ,CAST(NVL(d.COD_FACULTAD, -1) AS INT) AS ID_FACULTAD
    ,NVL(c.COD_PROGRAMA, -1) AS ID_PROGRAMA
    ,NVL(n.ID_CARRERA, -1) AS ID_CARRERA
    ,NVL(c.COD_UA, -1) AS ID_UNIDAD_ACADEMICA
    ,NVL(CAST(s.COD_CAMPUS AS INT), -1) AS ID_CAMPUS
    ,NVL(m.ID_TITULO_GRADO, -1) AS ID_TITULO_GRADO
    ,NVL(i.ID_NIVEL, -1) AS ID_NIVEL_PROGRAMA
    ,NVL(j.id_situacion_academica, -1) AS ID_SITUACION_ACADEMICA
    ,COALESCE(matp.COD_TIPO_GRADO,-1) AS ID_TIPO_TITULO
    ,c.periodo_admision AS PERIODO_ADMISION
    ,LEFT(c.periodo_admision, 4) AS ANIO_ADMISION
    ,c.PERIODO_CAMBIO AS FCH_CAMBIO_SITUACION
    ,cout.COD_SITUACION_ACADEMICA AS MARCA_TITULADO --> AQUI
    ,CASE
      WHEN
          j.COD_SITUACION_ACADEMICA IN ('ABANDONA','RENUNCIADO','NOVIGDECRETO','ELIMINADO','EGRESADO')--R1
      THEN
          'SIN INTERCAMBIO'
  	WHEN
  		(a.cod_rate IN ('ARRES','DOGRA') AND C.COD_NIVEL IN ('PT','MG','DT'))
  		OR (a.cod_rate = ('DOTIT') AND C.COD_NIVEL = ('PR'))
  		OR (a.cod_rate IN ('IACAD','INVES','PASAN') OR a.cod_rate = ('REINT'))
  	THEN
  		CONCAT(a.cod_rate, ' - ', o.DESC_RATE)
  	ELSE
  	  	'SIN INTERCAMBIO'
    END AS INTERCAMBIO
    ,NVL(p.TOT_CURSOS_INSCRITOS_PERIODO, 0) AS TOT_CURSOS_INSC_PERIODO
    ,c.PERIODO_CATALOGO
    ,CASE
      WHEN
        g.GTVSDAX_INTERNAL_CODE='PERACADVIG' AND GTVSDAX_INTERNAL_CODE_GROUP='UC_PERIODO'
      THEN
        'PERIODO_ACTUAL'
      WHEN
        g.GTVSDAX_INTERNAL_CODE='PERACADANT' AND GTVSDAX_INTERNAL_CODE_GROUP='UC_PERIODO'
      THEN 
        'PERIODO_ANTERIOR'
      WHEN
        g.GTVSDAX_INTERNAL_CODE='PERACADSIG' AND GTVSDAX_INTERNAL_CODE_GROUP='UC_PERIODO'
      THEN 
        'PERIODO_SIGUIENTE'
      ELSE 
        'OTROS_PERIODOS'
    END AS MARCA_PERIODO
    ,0 AS CANT_PERIODOS_SUSPENDIDOS
    ,CASE
      WHEN
        j.COD_SITUACION_ACADEMICA IN ('AVG','AVG2','AVT','VIGENTEGRESADO')
      THEN
        1
      WHEN
        j.COD_SITUACION_ACADEMICA = 'INPROGRESS' AND a.COD_RATE IN ('ARRES','IACAD','DOTIT','PASAN','INVES','DOGRA')
      THEN
        1
      WHEN
        j.COD_SITUACION_ACADEMICA = 'INPROGRESS' AND NVL(p.TOT_CURSOS_INSCRITOS_PERIODO, 0) > 0
      THEN
        1
      ELSE
        0
    END AS R_BANNER
    ,CASE
      WHEN
        NVL(c.COD_NIVEL, "##") = 'PR' AND j.COD_SITUACION_ACADEMICA = 'INPROGRESS' AND NVL(p.TOT_CURSOS_INSCRITOS_PERIODO, 0) > 0
      THEN
        1
      WHEN
        NVL(c.COD_NIVEL, "##") = 'PR' AND j.COD_SITUACION_ACADEMICA = 'INPROGRESS' AND NVL(p.TOT_CURSOS_INSCRITOS_PERIODO, 0) = 0
        AND NVL(a.cod_rate, "#####") IN ('ARRES','DOTIT','IACAD','INVES','PASAN','DOGRA')
      THEN
        1
      WHEN
        NVL(c.COD_NIVEL, "##") IN ('MG','DT','PT') AND j.COD_SITUACION_ACADEMICA IN ('AVG','AVG2','AVT','VIGENTEGRESADO')
      THEN
        1
      WHEN
        NVL(c.COD_NIVEL, "##") IN ('MG','DT','PT') AND j.COD_SITUACION_ACADEMICA = 'INPROGRESS' AND NVL(p.TOT_CURSOS_INSCRITOS_PERIODO, 0) > 0
      THEN
        1
      WHEN
        NVL(c.COD_NIVEL, "##") IN ('MG','DT','PT') AND j.COD_SITUACION_ACADEMICA = 'INPROGRESS' AND NVL(p.TOT_CURSOS_INSCRITOS_PERIODO, 0) = 0
        AND a.cod_rate IN ('ARRES','DOTIT','IACAD','INVES','PASAN','DOGRA')
      THEN
        1
      ELSE
        0
    END AS R_CRIT_HISTORICO
    ,CASE
      WHEN
        j.COD_SITUACION_ACADEMICA IN ('AVG','AVG2','AVT','VIGENTEGRESADO')
      THEN
        1
      WHEN
        j.COD_SITUACION_ACADEMICA = 'INPROGRESS' AND a.COD_RATE IN ('ARRES','IACAD','DOTIT','PASAN','INVES','DOGRA')
      THEN
        1
      WHEN
        j.COD_SITUACION_ACADEMICA = 'INPROGRESS' AND NVL(p.TOT_CURSOS_INSCRITOS_PERIODO, 0) > 0
      THEN
        1
      ELSE
        0
    END AS R_TIPO
    ,CASE
      WHEN
        c.periodo_admision <= 199520 AND per.FLG_FALLECIDO = 1
      THEN
        0
      WHEN
        b.DESC_ATRIBUTO = 'S'
      THEN
        1
      ELSE
        0
    END AS FLG_VIGENTE
    ,CAST(PERIODO.PERIODO_VIGENTE AS INT) AS PERIODO_ACADEMICO
  FROM
      (SELECT
         GTVSDAX_EXTERNAL_CODE PERIODO_VIGENTE
       FROM 
         silver.mst_arg_periodo 
       WHERE 
         GTVSDAX_INTERNAL_CODE_GROUP='UC_PERIODO' 
         AND  GTVSDAX_INTERNAL_CODE='PERACADVIG'
      ) AS PERIODO,
    (SELECT
        *
      FROM
        silver.mst_arg_evento evento
      WHERE
        evento.COD_PERIODO = (
          SELECT
            MAX(COD_PERIODO)
          FROM
            silver.mst_arg_evento ultimo_evento
            WHERE
              evento.ID_PERSONA = ultimo_evento.ID_PERSONA
            AND
              ultimo_evento.COD_PERIODO <= (SELECT PERIODO_VIGENTE FROM PERIODOS)
        )
      ) a
  INNER JOIN
    (
      SELECT
          *
      FROM
          silver.mst_arg_curriculum sc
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
    ) c
    ON c.ID_PERSONA = a.ID_PERSONA
  LEFt JOIN
    (
      SELECT
          *
      FROM
          silver.mst_arg_curriculum sc
      WHERE
          sc.FLAG_TITULADO = 'OUTCOME'
          AND sc.COD_CURRICULUM = (
              SELECT MAX(sc2.COD_CURRICULUM)
              FROM silver.mst_arg_curriculum sc2
              WHERE sc2.ID_PERSONA = sc.ID_PERSONA
              AND sc2.COD_PROGRAMA = sc.COD_PROGRAMA
              AND sc2.PERIODO_ADMISION = sc.PERIODO_ADMISION
              AND sc2.FLAG_TITULADO ='OUTCOME'
              AND sc2.PERIODO_CAMBIO = (
                  SELECT MAX(sc4.PERIODO_CAMBIO)
                  FROM silver.mst_arg_curriculum sc4
                  WHERE sc2.ID_PERSONA = sc4.ID_PERSONA
                  AND sc2.COD_PROGRAMA = sc4.COD_PROGRAMA
                  AND sc2.PERIODO_ADMISION = sc4.PERIODO_ADMISION
                  AND sc4.FLAG_TITULADO ='OUTCOME'
                  AND sc4.PERIODO_CAMBIO <= (SELECT PERIODO_VIGENTE FROM PERIODOS)
              )
          )
    ) c1
    ON c1.ID_PERSONA = a.ID_PERSONA
    AND c1.COD_PROGRAMA = c.COD_PROGRAMA
    AND c1.PERIODO_ADMISION = c.PERIODO_ADMISION
  LEFT JOIN
    (
        SELECT
            *
        FROM (
                SELECT
                    CASE
                        WHEN
                            cur.COD_NIVEL IN ('PT','MG','DT')
                            THEN ROW_NUMBER() OVER (PARTITION BY CUR.ID_PERSONA,CUR.COD_PROGRAMA, CUR.PERIODO_ADMISION
                            ORDER BY NVL(cct.FLG_CCT, 0) ASC, NVL(cta.FLG_TMP, 0) ASC, b.STVDEGS_NEXT_STATUS DESC, tto.PRIORIDAD ASC, tgo.PRIORIDAD DESC)
                        ELSE
                            ROW_NUMBER() OVER (PARTITION BY CUR.ID_PERSONA,CUR.COD_PROGRAMA, CUR.PERIODO_ADMISION 
                            ORDER BY NVL(cct.FLG_CCT, 0) ASC, NVL(cta.FLG_TMP, 0) ASC, b.STVDEGS_NEXT_STATUS DESC, tto.PRIORIDAD ASC, tgo.PRIORIDAD ASC)
                    END AS RowNum
                    ,cur.*
                    ,a.SHRDGMR_MAJR_CODE_1 AS COD_TITULO_GRADO
                    ,a.SHRDGMR_ACYR_CODE AS ANIO_TITULACION
                    ,a.SHRDGMR_GRAD_DATE
                    ,a.SHRDGMR_DEGS_CODE
                    ,FOS.COD_SITUACION_ACADEMICA
                    ,FOS.SORLFOS_ACTIVITY_DATE
                    ,vdc.VOTO_DISTINCION
                    ,ntc.NOTA_TITULACION
                FROM
                    silver.MST_ARG_CURRICULUM CUR
                JOIN 
                    silver.MST_ARG_DETALLE_EVENTO FOS
                    ON CUR.ID_PERSONA = FOS.ID_PERSONA
                    AND CUR.COD_CURRICULUM = FOS.COD_CURRICULUM
                    AND CUR.PERIODO_CAMBIO = FOS.COD_PERIODO
                    AND FOS.COD_SITUACION_ACADEMICA IN ('DIPLOMADO','TITULOINTERM','TITULADO')
                JOIN 
                    silver.MST_ARG_SHRDGMR a
                    ON a.SHRDGMR_PIDM = CUR.ID_PERSONA
                    AND a.SHRDGMR_SEQ_NO = CUR.SEQ_PLAN
                    AND a.SHRDGMR_PROGRAM = CUR.COD_PROGRAMA
                    AND a.SHRDGMR_DEGS_CODE in ('TD','DI','TI')
                JOIN 
                    silver.MST_TRV_STVDEGS b
                    ON a.shrdgmr_degs_code= b.STVDEGS_CODE
                LEFT JOIN
                    (
                        SELECT DISTINCT
                            b.STVHONR_DESC AS VOTO_DISTINCION
                            ,a.SHRDGIH_PIDM
                            ,a.SHRDGIH_DGMR_SEQ_NO
                        FROM  
                            silver.mst_trv_SHRDGIH a
                        INNER JOIN
                            silver.mst_trv_STVHONR b
                            ON a.SHRDGIH_HONR_CODE   = b.STVHONR_CODE
                        WHERE
                          b.STVHONR_EDI_EQUIV   = 'VD'
                    ) vdc
                    ON vdc.SHRDGIH_PIDM = a.SHRDGMR_PIDM
                    AND vdc.SHRDGIH_DGMR_SEQ_NO = a.SHRDGMR_SEQ_NO
                LEFT JOIN
                    (
                        SELECT DISTINCT
                            a.SHRDGIH_HONR_CODE AS NOTA_TITULACION
                            ,a.SHRDGIH_PIDM
                            ,a.SHRDGIH_DGMR_SEQ_NO
                        FROM  
                            silver.mst_trv_SHRDGIH a
                        INNER JOIN
                            silver.mst_trv_STVHONR b
                            ON a.SHRDGIH_HONR_CODE   = b.STVHONR_CODE
                        WHERE
                          b.STVHONR_EDI_EQUIV   = 'NT'
                    )ntc
                    ON ntc.SHRDGIH_PIDM = a.SHRDGMR_PIDM
                    AND ntc.SHRDGIH_DGMR_SEQ_NO = a.SHRDGMR_SEQ_NO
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
                LEFT JOIN
                    (
                        SELECT
                            1 AS FLG_CCT
                            ,c2.ID_PERSONA
                            ,c2.COD_VIA_ADMISION
                            ,c2.PERIODO_ADMISION
                            ,c2.COD_PROGRAMA
                            ,c2.COD_NIVEL
                            ,de2.COD_PERIODO
                            ,de2.COD_CURRICULUM
                            ,LPad(ct.curriculum_origen,6,'0') AS COD_PROGRAMA_2
                        FROM
                            silver.mst_arg_curriculum c2
                        INNER JOIN
                            silver.mst_arg_detalle_evento de2
                            ON c2.ID_PERSONA = de2.ID_PERSONA
                            AND c2.COD_CURRICULUM = de2.COD_CURRICULUM
                            AND c2.PERIODO_CAMBIO = de2.COD_PERIODO
                        LEFT JOIN
                            silver.mst_arg_tmp_estado_alumno ta
                            ON ta.COD_PROGRAMA = c2.COD_PROGRAMA
                            AND ta.ID_PERSONA = c2.ID_PERSONA
                        ,silver.mst_arg_continuidad_traspaso ct
                        WHERE
                            c2.FLAG_TITULADO = 'LEARNER'
                        AND
                            de2.FLAG_MAJOR = 'MAJOR'
                        AND 
                            ta.ID_PERSONA IS NOT NULL
                    ) cct
                    ON cct.ID_PERSONA = CUR.ID_PERSONA
                    AND cct.COD_VIA_ADMISION = CUR.COD_VIA_ADMISION
                    AND cct.PERIODO_ADMISION = CUR.PERIODO_ADMISION
                    AND cct.COD_PROGRAMA <> CUR.COD_PROGRAMA
                    AND cct.COD_NIVEL = CUR.COD_NIVEL
                    AND cct.COD_PERIODO = FOS.COD_PERIODO
                    AND cct.COD_CURRICULUM = FOS.COD_CURRICULUM
                    AND cct.COD_PROGRAMA_2 = CUR.COD_PROGRAMA
                LEFT JOIN
                    (SELECT DISTINCT
                          1 AS FLG_TMP
                          ,c2.ID_PERSONA
                          ,c2.PERIODO_ADMISION
                          ,LPad(ta.CURRICULUM_ANTERIOR,6,'0') AS COD_PROGRAMA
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
                          AND de2.FLAG_MAJOR = 'MAJOR'
                    )cta
                    ON cta.ID_PERSONA = CUR.ID_PERSONA
                    AND cta.COD_PROGRAMA = CUR.COD_PROGRAMA
                    AND cta.PERIODO_ADMISION = CUR.PERIODO_ADMISION
                where
                    --CUR.ID_PERSONA in('171180')
                    --AND
                    FLAG_TITULADO = 'OUTCOME' 
                    AND FOS.COD_SITUACION_ACADEMICA <> 'SOUGHT'
                    AND b.STVDEGS_NEXT_STATUS IS NOT null
            ) X
    ) cout
    ON cout.ID_PERSONA = c.ID_PERSONA
    AND cout.PERIODO_ADMISION = c.PERIODO_ADMISION
    AND cout.COD_PROGRAMA = c.COD_PROGRAMA
  LEFT JOIN
    (SELECT
      mde.*
      ,av.DESC_ATRIBUTO
    FROM
      silver.mst_arg_detalle_evento mde
    LEFT JOIN
      (SELECT
      PK_TABLA
      ,DESC_ATRIBUTO
    FROM
      silver.mst_arg_atributo
    WHERE
      NOM_TABLA = 'STVCSTS'
      AND NOM_ATRIBUTO = 'VIGENCIA'
      ) av
      ON mde.COD_SITUACION_ACADEMICA = av.PK_TABLA
      AND mde.COD_PERIODO <= (SELECT PERIODO_VIGENTE FROM PERIODOS)
    ) b
    ON b.ID_PERSONA = c.ID_PERSONA
    AND b.COD_CURRICULUM = c.COD_CURRICULUM
    AND b.FLAG_MAJOR = 'MAJOR'
  LEFT JOIN
    silver.mst_arg_unidad_academica d
    ON d.cod_unidad_academica = c.cod_ua
  LEFT JOIN
    silver.mst_arg_situacion_academica e
    ON b.cod_situacion_academica = e.cod_situacion_academica
  LEFT JOIN
    silver.mst_arg_periodo g
    ON b.cod_periodo = g.gtvsdax_external_code
    AND g.gtvsdax_internal_code_group='UC_PERIODO'
    AND g.GTVSDAX_INTERNAL_CODE IN ('PERACADANT', 'PERACADSIG', 'PERACADVIG')
  LEFT JOIN
    silver.mst_arg_continuidad_traspaso h
    ON h.CURRICULUM_ORIGEN = c.cod_curriculum
  LEFT JOIN
    gold.lk_trv_nivel i
    ON c.cod_nivel = i.cod_nivel
  LEFT JOIN
    gold.lk_trv_situacion_academica j
    ON b.cod_situacion_academica = j.cod_situacion_academica
  LEFT JOIN
    silver.mst_arg_persona k
    ON a.id_persona = k.id_persona
  LEFT JOIN
   gold.lk_trv_titulo_grado m
   ON cout.COD_TITULO_GRADO = m.COD_TITULO_GRADO
   AND k.SEXO = m.SEXO
  LEFT JOIN
    (
    SELECT 
      NOM_TABLA, 
      NOM_ATRIBUTO,
      PK_TABLA, 
      DESC_ATRIBUTO AS COD_CARRERA
    FROM 
      SILVER.MST_ARG_ATRIBUTO
    WHERE
      NOM_TABLA = "SMRPRLE"
      AND NOM_ATRIBUTO = 'STVDRES_CODE' 
    ) codcar
    ON codcar.PK_TABLA = c.COD_PROGRAMA
  LEFT JOIN
    gold.lk_trv_carrera n
    ON n.COD_CARRERA = codcar.COD_CARRERA
  LEFT JOIN
    silver.mst_arg_STVRATE o
    ON a.COD_RATE = o.COD_RATE
  LEFT JOIN
    (
      SELECT
      SUM(TOT_CURSOS_INSCRITOS_PERIODO) AS TOT_CURSOS_INSCRITOS_PERIODO
      ,ID_PERSONA
      ,SFRSTCR_STSP_KEY_SEQUENCE
      ,SFRSTCR_TERM_CODE
  FROM
    (
      SELECT
    	  COUNT(DISTINCT SFRSTCR_CRN) AS TOT_CURSOS_INSCRITOS_PERIODO
        ,ID_PERSONA
        ,SFRSTCR_STSP_KEY_SEQUENCE
    	  ,SFRSTCR_TERM_CODE
    	  ,SFRSTCR_RSTS_CODE
      FROM
    	  silver.mst_arg_SFRSTCR
      WHERE
        SFRSTCR_RSTS_CODE IN ("RW","RE")
      AND
        SFRSTCR_TERM_CODE = (SELECT PERIODO_VIGENTE FROM PERIODOS)
      GROUP BY
    	  ID_PERSONA
    	  ,SFRSTCR_STSP_KEY_SEQUENCE
    	  ,SFRSTCR_TERM_CODE
    	  ,SFRSTCR_RSTS_CODE
    )
  GROUP BY
    ID_PERSONA
    ,SFRSTCR_STSP_KEY_SEQUENCE
  	,SFRSTCR_TERM_CODE
    ) p
    ON a.ID_PERSONA = p.ID_PERSONA
    AND c.SEQ_PLAN = p.SFRSTCR_STSP_KEY_SEQUENCE
  LEFT JOIN
    GOLD.LK_PERSONA_BANNER per
    ON per.ID_PERSONA = a.ID_PERSONA
  LEFT JOIN
      (
      SELECT
          a.PK_TABLA AS COD_PROGRAMA
          ,b.DESC_ATRIBUTO AS COD_CAMPUS
      FROM
          (
              SELECT
                  * 
              FROM 
                  silver.mst_arg_atributo
              WHERE 
                  NOM_TABLA = "SMRPRLE"
                  AND NOM_ATRIBUTO = "STVDRES_CODE"
          ) a
      LEFT JOIN
          (
              SELECT
                  *
              FROM
                  silver.mst_arg_atributo
              WHERE
                  NOM_TABLA = "STVDRES"
                  AND NOM_ATRIBUTO = "COD_CAMPUS"
          ) b
      ON
          a.DESC_ATRIBUTO = b.PK_TABLA
      ) s
      ON s.COD_PROGRAMA = c.COD_PROGRAMA
    LEFT JOIN
        (
            SELECT
              NOM_TABLA,
              NOM_ATRIBUTO,
              PK_TABLA,
              DESC_ATRIBUTO 
            FROM
              SILVER.MST_ARG_ATRIBUTO
            WHERE
              NOM_TABLA = "STVMAJR"
              AND NOM_ATRIBUTO = 'TIPO_TITULO'
        )ttt
        ON ttt.PK_TABLA = cout.COD_TITULO_GRADO
    LEFT JOIN
        silver.MST_ARG_TIPO_GRADO matp
        ON matp.COD_TIPO_GRADO = CAST(ttt.DESC_ATRIBUTO AS INT)
    LEFT JOIN
        gold.lk_estado_titulacion letit
        ON letit.COD_ESTADO_TITULO = cout.SHRDGMR_DEGS_CODE
    LEFT JOIN
        (
            SELECT
                1 AS FLG_CCT
                ,c2.ID_PERSONA
                ,c2.COD_VIA_ADMISION
                ,c2.PERIODO_ADMISION
                ,c2.COD_PROGRAMA
                ,c2.COD_NIVEL
                ,de2.COD_PERIODO
                ,de2.COD_CURRICULUM
                ,CAST(LPad(ct.curriculum_origen,6,'0') AS INT) AS COD_PROGRAMA_2
            FROM
                silver.mst_arg_curriculum c2
            INNER JOIN
                silver.mst_arg_detalle_evento de2
                ON c2.ID_PERSONA = de2.ID_PERSONA
                AND c2.COD_CURRICULUM = de2.COD_CURRICULUM
                AND c2.PERIODO_CAMBIO = de2.COD_PERIODO
            LEFT JOIN
                silver.mst_arg_tmp_estado_alumno ta
                ON ta.COD_PROGRAMA = c2.COD_PROGRAMA
                AND ta.ID_PERSONA = c2.ID_PERSONA
            ,silver.mst_arg_continuidad_traspaso ct
            WHERE
                c2.FLAG_TITULADO = 'LEARNER'
            AND
                de2.FLAG_MAJOR = 'MAJOR'
            AND 
                ta.ID_PERSONA IS NOT NULL
        ) cct
            ON cct.ID_PERSONA = c.ID_PERSONA
            AND cct.COD_VIA_ADMISION = c.COD_VIA_ADMISION
            AND cct.PERIODO_ADMISION = c.PERIODO_ADMISION
            AND cct.COD_PROGRAMA <> c.COD_PROGRAMA
            AND cct.COD_NIVEL = c.COD_NIVEL
            AND cct.COD_PERIODO = b.COD_PERIODO
            AND cct.COD_CURRICULUM = b.COD_CURRICULUM
            AND cct.COD_PROGRAMA_2 = c.COD_PROGRAMA
        LEFT JOIN
            (SELECT DISTINCT
                  1 AS FLG_TMP
                  ,c2.ID_PERSONA
                  ,c2.PERIODO_ADMISION
                  ,ta.COD_PROGRAMA
                  ,CAST(LPad(ta.CURRICULUM_ANTERIOR,6,'0') AS INT) AS COD_PROGRAMA_ANT
            FROM
                  silver.mst_arg_tmp_estado_alumno ta
            INNER JOIN
                  silver.mst_arg_curriculum c2
                  ON ta.ID_PERSONA = c2.ID_PERSONA
                  AND ta.COD_CURRICULUM = c2.COD_CURRICULUM
                  AND ta.CURRICULUM_ANTERIOR IS NOT NULL
            INNER JOIN
                  silver.mst_arg_detalle_evento de2
                  ON ta.ID_PERSONA = de2.ID_PERSONA
                  AND ta.COD_CURRICULUM = de2.COD_CURRICULUM
                  AND de2.FLAG_MAJOR = 'MAJOR'
            )cta
            ON cta.ID_PERSONA = c.ID_PERSONA
            AND cta.COD_PROGRAMA = c.COD_PROGRAMA
            AND cta.PERIODO_ADMISION = c.PERIODO_ADMISION
          LEFT JOIN
            (SELECT DISTINCT
                  1 AS FLG_TMP
                  ,c2.ID_PERSONA
                  ,c2.PERIODO_ADMISION
                  ,ta.COD_PROGRAMA
                  ,CAST(LPad(ta.CURRICULUM_ANTERIOR,6,'0') AS INT) AS COD_PROGRAMA_ANT
            FROM
                  silver.mst_arg_tmp_estado_alumno ta
            INNER JOIN
                  silver.mst_arg_curriculum c2
                  ON ta.ID_PERSONA = c2.ID_PERSONA
                  AND ta.COD_CURRICULUM = c2.COD_CURRICULUM
                  AND ta.CURRICULUM_ANTERIOR IS NOT NULL
            INNER JOIN
                  silver.mst_arg_detalle_evento de2
                  ON ta.ID_PERSONA = de2.ID_PERSONA
                  AND ta.COD_CURRICULUM = de2.COD_CURRICULUM
                  AND de2.FLAG_MAJOR = 'MAJOR'
            )cta2
            ON cta2.ID_PERSONA = c.ID_PERSONA
            AND cta2.COD_PROGRAMA_ANT = c.COD_PROGRAMA
            AND cta2.PERIODO_ADMISION = c.PERIODO_ADMISION
) vnv
LEFT JOIN 
    silver.MST_TRV_GOBINTL intl 
    ON vnv.ID_PERSONA = intl.GOBINTL_PIDM
LEFT JOIN
    (
        SELECT 
            ROW_NUMBER() OVER(PARTITION BY SPRADDR_PIDM ORDER BY SPRADDR_SEQNO DESC) AS ROWNUM
            ,dr.*
        FROM 
            silver.MST_TRV_SPRADDR dr
    ) ddr
    ON vnv.ID_PERSONA = ddr.SPRADDR_PIDM 
    AND ddr.ROWNUM=1
LEFT JOIN 
    gold.LK_CIUDAD cty 
    ON UPPER(ddr.SPRADDR_CITY)= cty.DESC_CIUDAD
LEFT JOIN
    GOLD.LK_PERSONA_BANNER lpb
    ON vnv.ID_PERSONA = lpb.ID_PERSONA
LEFT JOIN
    (
        SELECT
            mta.rut
            ,afa.COD_FICHA_ALUMNO
            ,mta.COD_CURRICULUM
            ,afa.COD_NIVEL_EDUCACIONAL_PADRE
            ,afa.COD_NIVEL_EDUCACIONAL_MADRE
            ,afa.ID_COLEGIO
            ,mta.RUT AS RUT_AL
            ,CASE
                WHEN afa.COD_PERIODO_FICHA = 21
                    THEN 20
                ELSE afa.COD_PERIODO_FICHA
            END AS COD_PERIODO_FICHA_C
            ,fta.*
        FROM
            silver.MST_TRV_ALUMNO  mta
        LEFT JOIN
            silver.adm_ficha_alumno afa
            ON afa.COD_ALUMNO =mta.COD_ALUMNO
        LEFT JOIN
            gold.ft_admision fta
            ON fta.ID_FICHA_ALUMNO = afa.COD_FICHA_ALUMNO
    ) aluficha
    ON aluficha.RUT_AL = lpb.rut
    AND CONCAT(aluficha.ANIO_FICHA, aluficha.COD_PERIODO_FICHA_C) = vnv.PERIODO_ADMISION
    AND vnv.ID_CARRERA = aluficha.ID_CARRERA

                             """
spark.sql(query_q).createOrReplaceTempView("sit_al")



# COMMAND ----------

# DBTITLE 1,Vista con subconjunto de casos sin curriculum anterior sin marca de titulos
spark.sql("""
        SELECT
            id_persona
            ,id_programa
            ,periodo_admision
            ,sum(MARCA_ULTIMO_TITULO) as sum_mul
        FROM
            sit_al
        WHERE 
            RSA_COD_PROGRAMA_ANT IS NULL
            GROUP BY id_persona ,id_programa ,periodo_admision
        HAVING SUM(MARCA_ULTIMO_TITULO) = 0
          """).createOrReplaceTempView("nor_sin_tit")

# COMMAND ----------

# DBTITLE 1,Vista con subconjunto de casos con curriculum anterior(traspasados) sin marca de titulos
spark.sql("""
        SELECT
            ID_PERSONA
            ,ID_PROGRAMA
            ,PERIODO_ADMISION
            ,RSA_COD_PROGRAMA_ANT
            ,sum(MARCA_ULTIMO_TITULO) as sum_mul
        FROM
            sit_al
        WHERE 
            WHERE RSA_COD_PROGRAMA_ANT IS NOT NULL
        GROUP BY ID_PERSONA ,ID_PROGRAMA ,PERIODO_ADMISION ,RSA_COD_PROGRAMA_ANT
        HAVING SUM(MARCA_ULTIMO_TITULO) = 0
          """).createOrReplaceTempView("fin_cont_sin_tit")

# COMMAND ----------

#Cruce entre vistas que nos entrega continuidad del traspaso respecto al programa sin marca de titulo en el programa traspasado ni programa origen
spark.sql("""
        SELECT
            1 as FLG_CNT_SSDG
            ,a.ID_PERSONA
            ,a.ID_PROGRAMA
            ,a.PERIODO_ADMISION
        FROM
            nor_sin_tit a
        INNER JOIN
            fin_cont_sin_tit b
            ON a.ID_PERSONA = b.ID_PERSONA
            AND a.PERIODO_ADMISION = b.PERIODO_ADMISION
            AND a.ID_PROGRAMA = b.RSA_COD_PROGRAMA_ANT
          """).createOrReplaceTempView("fin_cont_sin_tit")

# COMMAND ----------

# DBTITLE 1,Cruce entre traspasados sin titulos y tabla final
spark.sql("""
SELECT DISTINCT
    a.ID_PERSONA
    ,a.ID_PROGRAMA
    ,a.ID_CARRERA
    ,a.ID_SITUACION_ACADEMICA
    ,a.FLG_TMP
    ,a.FLG_CCT
    ,a.RSA_COD_PROGRAMA_ANT
    ,a.ID_FACULTAD
    ,a.ID_UNIDAD_ACADEMICA
    ,a.ID_PAIS_NACIMIENTO
    ,a.ID_REGION
    ,a.ID_CIUDAD
    ,a.ID_COMUNA
    ,a.ID_TITULO
    ,a.ID_TIPO_TITULO
    ,a.ID_ESTADO_TITULO
    ,a.ID_PAIS_CIUDADANIA
    ,a.ID_VIA_ADMISION_BANNER
    ,a.ID_NIVEL_PROGRAMA
    ,a.FCH_TITULACION
    ,a.FCH_CAMBIO_SITUACION_ACADEMICA
    ,a.FCH_REGISTRO
    ,a.PERIODO_ADMISION
    ,a.PERIODO_TITULACION
    ,a.ANIO_ADMISION
    ,a.ANIO_TITULACION
    ,a.CANT_PERIODOS_SUSPENDIDOS
    ,a.CANT_TIEMPO_TITULACION
    ,a.USUARIO
    ,a.SITUACION_LEARNER
    ,a.MARCA_TITULADO
    ,a.VOTO_DISTINCION
    ,a.NOTA_TITULACION
    ,CASE
        WHEN 
            COALESCE(b.FLG_CNT_SSDG, 0) = 1
            THEN a.MARCA_ULTIMO_TITULO_SF
        ELSE
            a.MARCA_ULTIMO_TITULO
    END AS MARCA_ULTIMO_TITULO --MARCA INCORPORADA PARA TRASPASADOS SIN TITULO EN PROGRAMA FINAL
    ,a.MARCA_ULTIMO_TITULO_SF
    ,a.ID_CONTACTO
    ,a.ID_DETALLE_VIA_ADMISION
    ,a.FCH_CARGA
    ,a.PERIODO_ACADEMICO
FROM
    sit_al a
LEFT JOIN
    fin_cont_sin_tit b
    ON a.ID_PERSONA = b.ID_PERSONA
    AND a.PERIODO_ADMISION = b.PERIODO_ADMISION
    AND a.ID_PROGRAMA = b.ID_PROGRAMA
WHERE
    a.MARCA_TITULADO IN ('TITULADO', 'TITULOINTERM','DIPLOMADO')
    OR
    a.SITUACION_LEARNER in ('EGRESADO', 'VIGENTEGRESADO')
          """).createOrReplaceTempView("sit_al_fin")

# COMMAND ----------

d_table = spark.sql("SELECT * FROM sit_al_fin")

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
applicant_id = "SITUACION_ALUMNO"
description = "Carga de tabla para modelo gold de SITUACION_ALUMNO"
business_domain = "SITUACION_ALUMNO"
business_subdomain = "SITUACION_ALUMNO"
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
step_extract_records = int(spark.sql("SELECT COUNT(1) FROM GOLD.FT_SITUACION_ALUMNO").collect()[0][0])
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