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

# DBTITLE 1,Tipo de ejecucion
#se crea un widget para la carga ondemand de la tabla report de vig novig
dbutils.widgets.text(name='CARGA_TABLA_REPORTE', defaultValue='', label='carga tabla reporte')
txt_carga_tabla_reporte = dbutils.widgets.get(name='CARGA_TABLA_REPORTE')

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
tbl = "FT_ALUMNOS_VIG_NOVIG"
partition_field = "PERIODO_ACADEMICO"
gold_tbl_name = "{}".format(tbl)
gold_routhe = "dbfs:/mnt/lakehouse-gold/ORACLE/"
log_routhe = "dbfs:/mnt/lakehouse-gold/log/"+gold_tbl_name
schema = "gold."
start_process = datetime.now()
start_process_time = start_process.strftime("%Y-%m-%d %H:%M:%S")
carga_reporte = txt_carga_tabla_reporte.upper()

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
WITH 
PERIODOS AS(
  SELECT
    GTVSDAX_EXTERNAL_CODE PERIODO_VIGENTE
  FROM
    silver.mst_arg_periodo
  WHERE
    GTVSDAX_INTERNAL_CODE_GROUP='UC_PERIODO'
    AND  GTVSDAX_INTERNAL_CODE='PERACADVIG'
),TABLA_COMPLETA AS (
	SELECT 
		a.ID_PERSONA
		,a.COD_CURRICULUM
		,a.SEQ_PLAN
		,a.FLAG_TITULADO
		,a.PERIODO_ADMISION
		,a.COD_PROGRAMA
		,b.COD_SITUACION_ACADEMICA
		,b.SORLFOS_TMST_CODE
	FROM 
		silver.MST_ARG_CURRICULUM a
	INNER JOIN 
		silver.MST_ARG_DETALLE_EVENTO b
		ON a.ID_PERSONA = b.ID_PERSONA
		AND a.COD_CURRICULUM =  b.COD_CURRICULUM
		AND b.COD_SITUACION_ACADEMICA <> 'CHANGED'
		AND a.FLAG_TITULADO = 'LEARNER'
		AND LEFT(a.PERIODO_ADMISION,4) >= 1995
),tabla_cc AS (
SELECT *
FROM TABLA_COMPLETA 
WHERE SORLFOS_TMST_CODE = 'CC'
)
SELECT DISTINCT
  CAST(CURRENT_DATE() AS DATE) AS FCH_CARGA
  ,a.id_persona AS ID_PERSONA
  ,CASE
    WHEN
      c.COD_VIA_ADMISION = 'ST'
    THEN
      0
    ELSE
      CAST(NVL(c.COD_VIA_ADMISION, -1) AS INT)
  END AS ID_VIA_ADMISION
  ,CAST(NVL(d.COD_FACULTAD, -1) AS INT) AS ID_FACULTAD
  ,NVL(c.COD_PROGRAMA, -1) AS ID_PROGRAMA
  ,NVL(n.ID_CARRERA, -1) AS ID_CARRERA
  ,NVL(c.COD_UA, -1) AS ID_UNIDAD_ACADEMICA
  ,NVL(CAST(s.COD_CAMPUS AS INT), -1) AS ID_CAMPUS
  ,NVL(m.ID_TITULO_GRADO, -1) AS ID_TITULO_GRADO
  ,NVL(i.ID_NIVEL, -1) AS ID_NIVEL
  ,NVL(j.id_situacion_academica, -1) AS ID_SITUACION_ACADEMICA
  ,c.periodo_admision AS PERIODO_ADMISION
  ,c.PERIODO_CAMBIO AS FCH_CAMBIO_SITUACION
  ,b2.COD_SITUACION_ACADEMICA AS MARCA_TITULADO
  ,CASE
    WHEN
        j.COD_SITUACION_ACADEMICA IN ('ABANDONA','RENUNCIADO','NOVIGDECRETO','ELIMINADO','EGRESADO')--R1
    THEN
        'SIN INTERCAMBIO'
	WHEN
    --quitar cursos inscritos
		(a.cod_rate IN ('ARRES','DOGRA') AND C.COD_NIVEL IN ('PT','MG','DT'))
		OR (a.cod_rate = ('DOTIT') AND C.COD_NIVEL = ('PR'))
		OR (a.cod_rate IN ('IACAD','INVES','PASAN') OR a.cod_rate = ('REINT'))
	THEN
		CONCAT(a.cod_rate, ' - ', o.DESC_RATE)
	ELSE
	  	'SIN INTERCAMBIO'
  END AS INTERCAMBIO
  --,NVL(f.TOT_CREDITO_INSCRIP_PERIODO, 0) AS TOT_CREDITO_INSC_PERIODO
  ,CAST(NULL AS INT) AS TOT_CREDITO_INSC_PERIODO
  ,NVL(p.TOT_CURSOS_INSCRITOS_PERIODO, 0) AS TOT_CURSOS_INSC_PERIODO
  ,c.PERIODO_CATALOGO
--   ,CASE
--     WHEN
--       f.curriculum_anterior in (70001,70101)
--     THEN
--       1
--     ELSE
--       0
--   END AS FLG_BACHILLER
      ,0 AS FLG_BACHILLER
--   ,CASE
--     WHEN
--       f.curriculum_anterior in (90001,90101,90201)
--     THEN
--       1
--     ELSE
--       0
--   END AS FLG_COLLEGE
  ,0 AS FLG_COLLEGE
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
--   ,CASE
--     WHEN
--       f.curriculum_anterior in (90001,90101,90201) AND r.ID_PERSONA IS NOT NULL
--     THEN
--       'T400'
--     WHEN
--       f.curriculum_anterior in (90001,90101,90201)
--     THEN
--       'T200'
--     ELSE
--       'N/A'
--   END AS TIPO_TRASPASO
  ,CAST(NULL AS STRING) AS TIPO_TRASPASO
--   ,f.CANT_PERIODO_REALIZADO AS CANT_PERIODOS_REALIZADOS --CAMBIAR
  ,CAST(NULL AS INT) AS CANT_PERIODOS_REALIZADOS
  ,CAST(NULL AS INT) AS CANT_PERIODOS_SUSPENDIDOS --CAMBIAR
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
--   ,CASE
--     WHEN
--       f.COD_SIT_CAUSA = 100 AND NVL(p.TOT_CURSOS_INSCRITOS_PERIODO, 0) > 0
--     THEN
--       1
--     WHEN
--       f.COD_SIT_CAUSA = 227 AND NVL(p.TOT_CURSOS_INSCRITOS_PERIODO, 0) = 0
--     THEN
--       1
--     ELSE
--       0
--   END AS R_BASE_DATO
  ,CAST(NULL AS INT) AS R_BASE_DATO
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
      AND CONCAT(ID_PERSONA, COD_PROGRAMA, PERIODO_ADMISION) NOT IN (
                                                                      SELECT DISTINCT 
                                                                      	CONCAT(TC.ID_PERSONA,TC.COD_PROGRAMA,TC.PERIODO_ADMISION)
                                                                      FROM 
                                                                      	TABLA_COMPLETA TC
                                                                      INNER JOIN 
                                                                      	tabla_cc CC
                                                                      	ON   TC.ID_PERSONA = CC.ID_PERSONA
                                                                      	and  TC.PERIODO_ADMISION = CC.PERIODO_ADMISION
                                                                      	AND  TC.SEQ_PLAN = CC.SEQ_PLAN
                                                                      	AND  TC.COD_PROGRAMA <> CC.COD_PROGRAMA
      )
  ) c
  ON c.ID_PERSONA = a.ID_PERSONA
LEFT JOIN
  (
    SELECT
    *
     FROM (
    SELECT
    ROW_NUMBER() OVER (PARTITION BY CUR.ID_PERSONA, CUR.COD_PROGRAMA, CUR.PERIODO_ADMISION ORDER BY b.STVDEGS_NEXT_STATUS DESC) AS RowNum,
    cur.*,a.SHRDGMR_MAJR_CODE_1 AS COD_TITULO_GRADO
    from
    hive_metastore.silver.mst_arg_curriculum CUR
    join silver.mst_arg_detalle_evento FOS
    ON CUR.ID_PERSONA = FOS.ID_PERSONA
    AND CUR.COD_CURRICULUM = FOS.COD_CURRICULUM
    AND CUR.PERIODO_CAMBIO = FOS.COD_PERIODO
    AND FOS.COD_SITUACION_ACADEMICA IN ( 'DIPLOMADO','TITULOINTERM','TITULADO')
    join silver.mst_arg_shrdgmr a
    ON a.SHRDGMR_PIDM = CUR.ID_PERSONA
    AND a.SHRDGMR_SEQ_NO = CUR.SEQ_PLAN
    AND a.SHRDGMR_PROGRAM = CUR.COD_PROGRAMA
    AND a.SHRDGMR_DEGS_CODE in ('TD','DI','TI')
    join hive_metastore.silver.mst_trv_stvdegs b
    ON a.shrdgmr_degs_code= b.STVDEGS_CODE
    where
    FLAG_TITULADO = 'OUTCOME' AND
    FOS.COD_SITUACION_ACADEMICA <> 'SOUGHT'
    and b.STVDEGS_NEXT_STATUS IS NOT null
    ) X
    WHERE X.RowNum = 1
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
  INNER JOIN
    (SELECT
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
    ON mde.COD_SITUACION_ACADEMICA = av.PK_TABLA
    AND mde.COD_SITUACION_ACADEMICA <> 'SOUGHT'
  )b2
  ON b2.ID_PERSONA = cout.ID_PERSONA
  AND b2.COD_CURRICULUM = cout.COD_CURRICULUM
  AND b2.FLAG_MAJOR = 'MAJOR'
INNER JOIN
  (SELECT
    mde.*
    ,av.DESC_ATRIBUTO
  FROM
    silver.mst_arg_detalle_evento mde
  INNER JOIN
    (SELECT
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
    ON mde.COD_SITUACION_ACADEMICA = av.PK_TABLA
    AND mde.COD_PERIODO <= (SELECT PERIODO_VIGENTE FROM PERIODOS)
  ) b
  ON b.ID_PERSONA = c.ID_PERSONA
  AND b.COD_CURRICULUM = c.COD_CURRICULUM
  AND b.FLAG_MAJOR = 'MAJOR' --R1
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
INNER JOIN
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
      SFRSTCR_TERM_CODE = (SELECT PERIODO_VIGENTE FROM PERIODOS)--202322
    GROUP BY
  	  ID_PERSONA
  	  ,SFRSTCR_STSP_KEY_SEQUENCE
  	  ,SFRSTCR_TERM_CODE
  	  ,SFRSTCR_RSTS_CODE
  )
GROUP BY
  ID_PERSONA
  ,SFRSTCR_STSP_KEY_SEQUENCE
	,SFRSTCR_TERM_CODE) p
  ON a.ID_PERSONA = p.ID_PERSONA
  AND c.SEQ_PLAN = p.SFRSTCR_STSP_KEY_SEQUENCE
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
  ON cct.ID_PERSONA = c.ID_PERSONA
  AND cct.COD_VIA_ADMISION = c.COD_VIA_ADMISION
  AND cct.PERIODO_ADMISION = c.PERIODO_ADMISION
  AND cct.COD_PROGRAMA <> c.COD_PROGRAMA
  AND cct.COD_NIVEL = c.COD_NIVEL
  AND cct.COD_PERIODO = b.COD_PERIODO
  AND cct.COD_CURRICULUM = b.COD_CURRICULUM
  AND cct.COD_PROGRAMA_2 = c.COD_PROGRAMA
LEFT JOIN
  (SELECT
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
  )cta
  ON cta.ID_PERSONA = c.ID_PERSONA
  AND cta.COD_PROGRAMA = c.COD_PROGRAMA
  AND cta.PERIODO_ADMISION = c.PERIODO_ADMISION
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
WHERE
  cct.FLG_CCT IS NULL
AND
  cta.FLG_TMP IS NULL
AND
  (b.DESC_ATRIBUTO = 'S' OR (b.DESC_ATRIBUTO = 'N' AND c.periodo_admision >= 199520))
AND
  !(c.periodo_admision < 199520 AND per.FLG_FALLECIDO = 1)

                             """
spark.sql(query_q).createOrReplaceTempView("sem_vig_novig")

d_table = spark.sql("SELECT * FROM sem_vig_novig")

# COMMAND ----------

# DBTITLE 1,Se crea un df para la tabla de report en caso de requerirla

if carga_reporte == "SI":
    d_table_report = spark.sql(f"""SELECT *, CAST(LEFT(PERIODO_ACADEMICO,4) AS INT) AS ANIO_ACADEMICO FROM sem_vig_novig""")

# COMMAND ----------

# DBTITLE 1,Se crea una variable con el periodo a guardar, este es movil y depende del periodo vigente
rw_var = int(spark.sql("SELECT GTVSDAX_EXTERNAL_CODE FROM silver.mst_arg_periodo WHERE GTVSDAX_INTERNAL_CODE_GROUP='UC_PERIODO' AND GTVSDAX_INTERNAL_CODE='PERACADVIG'").collect()[0][0])

# COMMAND ----------

# DBTITLE 1,Se crea una variable con la particion a guardar de la tabla de report en caso de requerirse
if carga_reporte == "SI":
    rw_var_report = int(spark.sql("SELECT LEFT(GTVSDAX_EXTERNAL_CODE,4) FROM silver.mst_arg_periodo WHERE GTVSDAX_INTERNAL_CODE_GROUP='UC_PERIODO' AND GTVSDAX_INTERNAL_CODE='PERACADVIG'").collect()[0][0])

# COMMAND ----------

# DBTITLE 1,Creacion de esquema en catalogo DataBricks
# MAGIC %sql
# MAGIC CREATE SCHEMA  IF NOT EXISTS  gold

# COMMAND ----------

# DBTITLE 1,Guardado de tabla delta en ruta gold y registro en catalogo de DataBricks
delta_tbl = gold_routhe+gold_tbl_name
d_table.write.format("delta").partitionBy(partition_field).mode("overwrite").option("replaceWhere", f"{partition_field} = {rw_var}") \
.option("overwriteSchema", "true").option("mergeSchema", "true").option("path", delta_tbl).saveAsTable(schema+gold_tbl_name)
if carga_reporte == "SI":
    d_table_report.write.format("delta").partitionBy("ANIO_ACADEMICO").mode("overwrite").option("replaceWhere", f"ANIO_ACADEMICO = {rw_var_report}") \
    .option("overwriteSchema", "true").option("mergeSchema", "true").option("path", delta_tbl+"_REPORT").saveAsTable(schema+gold_tbl_name+"_REPORT")

# COMMAND ----------

# DBTITLE 1,Variables Logs
#aqui se declaran de manera standar los campos necesarios para la generacion de los logs de metadata y lineage
entity_name = tbl
applicant_id = "ALUMNOS_VIG_NOVIG_GOLD"
description = "Carga de tabla para modelo gold de alumnos vigentes no-vigentes"
business_domain = "Vigentes"
business_subdomain = "Vigentes"
business_usability = "Analisis and reporting"
business_engineer = [""]
business_owner = [""]
business_steward = [""]
business_origin_systems = ["SATURN", "GENERAL", "BANINST1", "BANNER_UC"]
business_sensitive_columns = [""]
step_stageId = stage_id
step_stage_zone = zone
step_stage_description = "Carga en capa "+zone+" de la tabla "+entity_name
step_extract_description = "Proceso de carga de tabla "+gold_tbl_name
step_extract_records = int(spark.sql("SELECT COUNT(1) FROM GOLD.FT_ALUMNOS_VIG_NOVIG").collect()[0][0])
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