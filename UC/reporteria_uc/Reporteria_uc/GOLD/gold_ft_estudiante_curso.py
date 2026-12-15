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
tbl = "FT_ESTUDIANTE_CURSO"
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
    .appName("RETENCION") \
    .config("spark.eventlog.enabled", "true") \
    .getOrCreate()

# COMMAND ----------

# DBTITLE 1,Creación tablas temporales
t_table_SHRTCKN = spark.sql(f"""SELECT
        *
    FROM
        SILVER.MST_CUR_SHRTCKN
    WHERE
        LEFT(SHRTCKN_TERM_CODE,4) >= CAST(LEFT(CAST(CURRENT_DATE() AS DATE), 4) AS INT) -8""")
t_table_SHRTCKN.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable("gold.T_SHRTCKN")

t_table_SHRTCKG= spark.sql("""SELECT
        *
    FROM
        SILVER.MST_TRV_SHRTCKG
    WHERE
        LEFT(SHRTCKG_TERM_CODE,4) >= CAST(LEFT(CAST(CURRENT_DATE() AS DATE), 4) AS INT) -8""")
t_table_SHRTCKG.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable("gold.T_SHRTCKG")

t_table_SHRTCKL = spark.sql("""SELECT
        *
    FROM
        SILVER.MST_TRV_SHRTCKL
    WHERE
        LEFT(SHRTCKL_TERM_CODE,4) >= CAST(LEFT(CAST(CURRENT_DATE() AS DATE), 4) AS INT) -8""")

t_table_SHRTCKL.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable("gold.T_SHRTCKL") 

# COMMAND ----------

# DBTITLE 1,Generacion df tabla delta
#generacion script sql para lectura de capa silver y generacion de tabla gold
query_q = f"""
SELECT DISTINCT
    c.ID_PERSONA
    ,lkc.ID_CURSO
    ,f.COD_PROGRAMA AS ID_PROGRAMA
    ,lsa.ID_SITUACION_ACADEMICA
    ,CONCAT(th.STVSCHD_CODE, ' - ', th.STVSCHD_DESC) AS TIPO_HORARIO
    ,lp.ID_PLAN
    ,ddr.SPRADDR_STAT_CODE AS ID_REGION
    ,car.ID_CARRERA
    ,fa.COD_CURRICULUM AS ID_CURRICULUM
    ,NVL(f.COD_UA, -1) AS ID_UNIDAD_ACADEMICA
    ,CASE
        WHEN
          f.COD_VIA_ADMISION = 'ST'
        THEN
          0
        ELSE
          CAST(NVL(f.COD_VIA_ADMISION, -1) AS INT)
    END AS ID_VIA_ADMISION
    ,COALESCE(cole.COD_TIPO_FINANCIAMIENTO, -1) AS ID_TIPO_FINANCIAMIENTO
    ,maua.COD_FACULTAD AS ID_FACULTAD_CURSO
    ,ltnp.ID_NIVEL AS ID_NIVEL_PROGRAMA
    ,ltnc.ID_NIVEL AS ID_NIVEL_CURSO
    ,prof.ID_PROFESOR AS ID_PROFESOR_PRINCIPAL
    ,CAST(COALESCE(cole.COD_COMUNA,-1) AS INT) as ID_COMUNA_COL
    ,CAST(COALESCE(cole.COD_REGION,-1) AS INT) AS ID_REGION_COL
    ,mcsi.SIRASGN_PERCENT_RESPONSE AS PORCENTAJE_RESPONSABILIDAD
    ,f.PERIODO_ADMISION
    ,LEFT(f.PERIODO_ADMISION, 4) AS ANIO_ADMISION
    ,CASE
        WHEN nvl(b.NOTA_FINAL, 0) >= 4 OR b.NOTA_FINAL IN ('A','D','C')
            THEN 'APROBADO'
        ELSE
            'REPROBADO'
    END AS ESTADO_APROBACION --no tenemos info
    ,CASE
        WHEN CONVALIDA.SHRTCKN_PIDM IS NULL
            THEN 'NO'
        ELSE 'SI'
    END AS FLG_CONVALIDA
    ,b.NOTA_FINAL AS NOTA_FINAL
    ,b.SHRTCKG_CREDIT_HOURS AS CANT_CREDITOS
    ,Case 
        WHEN deped.NOM_PARAM = '' or deped.NOM_PARAM ='NO TIENE' or  deped.NOM_PARAM is NULL 
            THEN 'Sin Información'
        WHEN deped.NOM_PARAM in('CORPORACIÓN DE ADMINISTRACIÓN DELEGADA','CORPORACIÓN MUNICIPAL','MUNICIPAL','SERVICIO LOCAL DE EDUCACIÓN (SLE)','SUBVENCIONADO GRATUITO') 
            THEN 'Público (Mun + SLE)'
        WHEN deped.NOM_PARAM in('FINANCIAMIENTO COMPARTIDO','PARTICULAR SUBVENCIONADO') 
            THEN 'Particular Subvencionado'
        WHEN deped.NOM_PARAM in('PAGADO','PARTICULAR NO SUBVENCIONADO') 
            THEN 'Particular Pagado'
        ELSE 'Sin Información' 
    END AS DESC_DEPENDENCIA_EDUCACIONAL
    ,COALESCE(ramed.NOM_PARAM, "Sin Información") AS DESC_RAMA_EDUCACIONAL
    ,CASE
        WHEN fa.COD_NIVEL_EDUCACIONAL_MADRE IN(8,9,21) or fa.COD_NIVEL_EDUCACIONAL_PADRE in(8,9,21)  
            THEN 'No Primera Generación' 
        WHEN fa.COD_NIVEL_EDUCACIONAL_MADRE = 0 and fa.COD_NIVEL_EDUCACIONAL_PADRE = 0 
            THEN 'Sin Información' 
        WHEN fa.COD_NIVEL_EDUCACIONAL_MADRE is null and fa.COD_NIVEL_EDUCACIONAL_PADRE is null 
            THEN 'Sin Información' 
        ELSE 'Primera Generación' 
    END AS DESC_GEN_UNIV_FAMILIAR
    ,'NULL' AS TIPO_UNIDAD_CURSO
    ,fa.PROM_PAA
    ,PERIODOS.PERIODO_VIGENTE AS PERIODO_ACADEMICO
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
    ) PERIODOS
    ,(
        SELECT
            *
        FROM
            gold.T_SHRTCKN
    ) a
INNER JOIN
    SILVER.MST_ARG_IDENTIDAD c
ON
    c.ID_PERSONA = a.SHRTCKN_PIDM
    AND c.IND_CAMBIO_RUT IS NULL
INNER JOIN
    (
        SELECT
            CASE (SubStr(SHRTCKG_GRDE_CODE_FINAL, LENGTH(SHRTCKG_GRDE_CODE_FINAL),1))
        WHEN 'E'
            THEN  SubStr(SHRTCKG_GRDE_CODE_FINAL, 1,LENGTH(SHRTCKG_GRDE_CODE_FINAL)-1)
        WHEN 'C'
            THEN  SubStr(SHRTCKG_GRDE_CODE_FINAL, 1,LENGTH(SHRTCKG_GRDE_CODE_FINAL)-1)
        ELSE  SHRTCKG_GRDE_CODE_FINAL
        END AS NOTA_FINAL
        ,*
    FROM
        gold.T_SHRTCKG 
    )b
ON
    c.ID_PERSONA = b.SHRTCKG_PIDM
    AND a.SHRTCKN_TERM_CODE         = b.SHRTCKG_TERM_CODE
    AND a.SHRTCKN_SEQ_NO            = b.SHRTCKG_TCKN_SEQ_NO
INNER JOIN
    SILVER.MST_ARG_UNIDAD_ACADEMICA d
ON
     a.SHRTCKN_COLL_CODE = d.COD_UNIDAD_ACADEMICA
INNER JOIN
    gold.T_SHRTCKL e
ON
        c.ID_PERSONA              = e.SHRTCKL_PIDM
        AND a.SHRTCKN_TERM_CODE         = e.SHRTCKL_TERM_CODE
        AND a.SHRTCKN_SEQ_NO            = e.SHRTCKL_TCKN_SEQ_NO
INNER JOIN
    SILVER.MST_ARG_CURRICULUM f
ON
    c.ID_PERSONA = f.ID_PERSONA
    AND f.FLAG_TITULADO = 'LEARNER'
    AND a.shrtckn_stsp_key_sequence = f.SEQ_PLAN
    AND a.shrtckn_term_code >= f.PERIODO_CAMBIO
    AND a.shrtckn_term_code < Nvl(f.SORLCUR_TERM_CODE_END,400020)
    AND e.shrtckl_levl_code = f.COD_NIVEL

INNER JOIN
    SILVER.MST_ARG_DETALLE_EVENTO g
ON
    c.ID_PERSONA = g.ID_PERSONA
    AND g.COD_CURRICULUM = f.COD_CURRICULUM
    AND g.COD_PERIODO = f.PERIODO_CAMBIO
    AND g.FLAG_MAJOR = 'MAJOR'
    AND g.COD_SITUACION_ACADEMICA <> 'CHANGED'

INNER JOIN
    SILVER.MST_CUR_SCBCRSE h
ON
    h.scbcrse_subj_code = a.shrtckn_subj_code
    AND h.scbcrse_crse_numb = a.shrtckn_crse_numb
LEFT JOIN
    GOLD.LK_PERSONA_BANNER lpb
ON
    lpb.ID_PERSONA = c.ID_PERSONA
/*
LEFT JOIN
    SILVER.ADM_FICHA_ALUMNO fa
ON
    fa.RUT = lpb.RUT
LEFT JOIN
    silver.MST_TRV_ALUMNO alu
ON 
    fa.COD_ALUMNO = alu.COD_ALUMNO
*/
LEFT JOIN
    GOLD.LK_CURSO lkc
ON
    lkc.COD_CURSO = h.scbcrse_subj_code
    AND lkc.NUMB_CURSO = h.scbcrse_crse_numb
    AND lkc.PERIODO_CURSO = a.shrtckn_term_code--SE AGREGO
    AND lkc.CODIGO_CURSO = a.shrtckn_crn
LEFT JOIN
    GOLD.LK_TRV_SITUACION_ACADEMICA lsa
ON
    lsa.COD_SITUACION_ACADEMICA = g.COD_SITUACION_ACADEMICA

LEFT JOIN
    silver.MST_CUR_STVSCHD th
ON
    th.STVSCHD_CODE = a.SHRTCKN_SCHD_CODE

LEFT JOIN
    gold.LK_PLAN lp
ON
    lp.PLAN = f.COD_CURRICULUM
    AND lp.PERIODO_PLAN = f.PERIODO_ADMISION
    --AND lp.PERIODO_PLAN = a.SHRTCKN_TERM_CODE--HAY QUE CAMBIAR POR PERIODO ADMISION
LEFT JOIN
    (
        SELECT
            ROW_NUMBER() OVER(PARTITION BY SPRADDR_PIDM ORDER BY SPRADDR_SEQNO DESC) AS ROWNUM
            ,*
        FROM
            silver.MST_TRV_SPRADDR
        WHERE
            SPRADDR_ATYP_CODE = 'DP'
    ) ddr
ON
    ddr.SPRADDR_PIDM = c.ID_PERSONA
    AND ddr.ROWNUM = 1 
LEFT JOIN
    ( 
        SELECT 
            NOM_TABLA
            ,NOM_ATRIBUTO
            ,PK_TABLA
            ,DESC_ATRIBUTO AS COD_CARRERA
        FROM 
            SILVER.MST_ARG_ATRIBUTO
        WHERE 
            NOM_TABLA = 'SMRPRLE' AND NOM_ATRIBUTO = 'STVDRES_CODE'
    ) codcar
ON 
    codcar.PK_TABLA = f.COD_PROGRAMA
LEFT JOIN 
    gold.lk_trv_carrera car
ON 
    car.COD_CARRERA = codcar.COD_CARRERA
LEFT JOIN
    (
        SELECT
            mta.COD_CURRICULUM
            ,mta.COD_NOM_VIA_ADMISION
            ,mta.COD_DETALLE_VIA_ADMISION
            ,CASE
                WHEN afa.COD_PERIODO_FICHA = 21
                    THEN 20
                ELSE afa.COD_PERIODO_FICHA
            END AS COD_PERIODO_FICHA_C
            ,mta.RUT AS RUT_AL
            ,fta.ID_CARRERA
            ,afa.*
        FROM
            silver.MST_TRV_ALUMNO  mta --datos de alumno de admision(ingreso a carrera)
        LEFT JOIN
            silver.adm_ficha_alumno afa --datos de inscripcion de ficha(solo info academica)
            ON afa.COD_ALUMNO =mta.COD_ALUMNO
        LEFT JOIN
            gold.ft_admision fta
            ON fta.ID_FICHA_ALUMNO = afa.COD_FICHA_ALUMNO
    ) fa
    ON fa.RUT_AL = lpb.rut
    AND CONCAT(fa.ANIO_FICHA, fa.COD_PERIODO_FICHA_C) = f.PERIODO_ADMISION
    AND car.COD_CARRERA = fa.ID_CARRERA
LEFT JOIN
    silver.mst_adm_colegio cole 
ON
    fa.ID_COLEGIO = cole.ID_COLEGIO and fa.ANIO_COLEGIO = cole.ANIO_COLEGIO
LEFT JOIN
    silver.mst_arg_unidad_academica maua
ON
    h.SCBCRSE_COLL_CODE = maua.COD_UNIDAD_ACADEMICA
LEFT JOIN
  gold.lk_trv_nivel ltnp
ON 
    f.cod_nivel = ltnp.cod_nivel
LEFT JOIN
    gold.lk_trv_nivel ltnc
ON
    h.SCBCRSE_CIPC_CODE = ltnc.cod_nivel
LEFT JOIN
    silver.MST_CUR_SIRASGN mcsi
ON
    --mcsi.SIRASGN_PIDM = c.ID_PERSONA
    --AND 
    mcsi.SIRASGN_CRN = a.SHRTCKN_CRN
    AND mcsi.SIRASGN_TERM_CODE = a.SHRTCKN_TERM_CODE
    AND mcsi.SIRASGN_PRIMARY_IND = 'Y'
LEFT JOIN
    (
        SELECT distinct
            a1.SHRTCKN_PIDM
            ,a1.SHRTCKN_SUBJ_CODE
            ,a1.SHRTCKN_CRSE_NUMB
            ,a1.SHRTCKN_CRN
            ,a1.SHRTCKN_TERM_CODE
        FROM  
            gold.T_SHRTCKN a1
        INNER JOIN
        gold.T_SHRTCKG b1
        ON
            a1.SHRTCKN_PIDM = b1.SHRTCKG_PIDM
            AND a1.SHRTCKN_TERM_CODE = b1.SHRTCKG_TERM_CODE
            AND a1.SHRTCKN_SEQ_NO = b1.SHRTCKG_TCKN_SEQ_NO
            AND b1.SHRTCKG_GCHG_CODE = 'CI'
        INNER JOIN
            gold.T_SHRTCKL c1
        ON
            a1.SHRTCKN_SEQ_NO           = c1.SHRTCKL_TCKN_SEQ_NO
            AND b1.SHRTCKG_PIDM             = c1.SHRTCKL_PIDM
            AND b1.SHRTCKG_TCKN_SEQ_NO      = c1.SHRTCKL_TCKN_SEQ_NO
            AND b1.SHRTCKG_TERM_CODE        = c1.SHRTCKL_TERM_CODE
            AND c1.SHRTCKL_PRIMARY_LEVL_IND = 'Y'
    ) CONVALIDA
ON
    CONVALIDA.SHRTCKN_PIDM = a.SHRTCKN_PIDM
    AND CONVALIDA.SHRTCKN_SUBJ_CODE = a.SHRTCKN_SUBJ_CODE
    AND CONVALIDA.SHRTCKN_CRSE_NUMB = a.SHRTCKN_CRSE_NUMB
    AND CONVALIDA.SHRTCKN_CRN = a.SHRTCKN_CRN
    AND CONVALIDA.SHRTCKN_TERM_CODE = a.SHRTCKN_TERM_CODE
LEFT JOIN
    silver.MST_TRV_PARAM deped 
ON
    deped.COD_PARAM = cole.COD_TIPO_FINANCIAMIENTO
    AND deped.TIPO_PARAM = 3
LEFT JOIN
    silver.MST_TRV_PARAM ramed
ON
    ramed.COD_PARAM = cole.COD_TIPO_EDUCACION
    AND ramed.TIPO_PARAM = 1
LEFT JOIN
    gold.LK_PROFESOR prof
    ON prof.PIDM_PROFESOR = mcsi.SIRASGN_PIDM
WHERE
   b.shrtckg_seq_no = (
                        SELECT
                            Max(shrtckg_seq_no)
                        FROM
                            gold.T_SHRTCKG
                        WHERE 
                            SHRTCKG_pidm = c.ID_PERSONA
                            AND a.SHRTCKN_TERM_CODE = SHRTCKG_term_code
                            AND a.SHRTCKN_SEQ_NO    = shrtckg_tckn_seq_no
                        )                 

    UNION ALL                  
SELECT DISTINCT
    e.ID_PERSONA
    ,lkc.ID_CURSO
    ,slc2.COD_PROGRAMA AS ID_PROGRAMA
    ,lsa.ID_SITUACION_ACADEMICA
    ,CONCAT(th.STVSCHD_CODE, ' - ', th.STVSCHD_DESC) AS TIPO_HORARIO
    ,lp.ID_PLAN
    ,ddr.SPRADDR_STAT_CODE AS ID_REGION
    ,car.ID_CARRERA
    ,slc2.COD_CURRICULUM AS ID_CURRICULUM
    ,NVL(slc2.COD_UA, -1) AS ID_UNIDAD_ACADEMICA
    ,CASE
        WHEN
          slc2.COD_VIA_ADMISION = 'ST'
        THEN
          0
        ELSE
          CAST(NVL(slc2.COD_VIA_ADMISION, -1) AS INT)
    END AS ID_VIA_ADMISION
    ,cole.COD_TIPO_FINANCIAMIENTO AS ID_TIPO_FINANCIAMIENTO
    ,maua.COD_FACULTAD AS ID_FACULTAD_CURSO
    ,ltnp.ID_NIVEL AS ID_NIVEL_PROGRAMA
    ,ltnc.ID_NIVEL AS ID_NIVEL_CURSO
    ,prof.ID_PROFESOR AS ID_PROFESOR_PRINCIPAL
    ,CAST(COALESCE(cole.COD_COMUNA,-1) AS INT) as ID_COMUNA_COL
    ,CAST(COALESCE(cole.COD_REGION,-1) AS INT) AS ID_REGION_COL
    ,mcsi.SIRASGN_PERCENT_RESPONSE AS PORCENTAJE_RESPONSABILIDAD
    ,slc2.PERIODO_ADMISION
    ,LEFT(slc2.PERIODO_ADMISION, 4) AS ANIO_ADMISION
    ,'PENDIENTE' AS ESTADO_APROBACION
    ,CASE
        WHEN CONVALIDA.SHRTCKN_PIDM IS NULL
            THEN 'NO'
        ELSE 'SI'
    END AS FLG_CONVALIDA
    ,a.SFRSTCR_GRDE_CODE AS NOTA_FINAL
    ,b.SSBSECT_CREDIT_HRS AS CANT_CREDITOS
    ,Case 
        WHEN deped.NOM_PARAM = '' or deped.NOM_PARAM ='NO TIENE' or  deped.NOM_PARAM is null 
            THEN 'Sin Información'
        WHEN deped.NOM_PARAM in('CORPORACIÓN DE ADMINISTRACIÓN DELEGADA','CORPORACIÓN MUNICIPAL','MUNICIPAL','SERVICIO LOCAL DE EDUCACIÓN (SLE)','SUBVENCIONADO GRATUITO') 
            THEN 'Público (Mun + SLE)'
        WHEN deped.NOM_PARAM in('FINANCIAMIENTO COMPARTIDO','PARTICULAR SUBVENCIONADO') 
            THEN 'Particular Subvencionado'
        WHEN deped.NOM_PARAM in('PAGADO','PARTICULAR NO SUBVENCIONADO') 
            THEN 'Particular Pagado'
        ELSE 'Sin Información' 
    END AS DESC_DEPENDENCIA_EDUCACIONAL
    ,ramed.NOM_PARAM AS DESC_RAMA_EDUCACIONAL
    ,CASE
        WHEN fa.COD_NIVEL_EDUCACIONAL_MADRE IN(8,9,21) or fa.COD_NIVEL_EDUCACIONAL_PADRE in(8,9,21)
            THEN 'No Primera Generación'
        WHEN fa.COD_NIVEL_EDUCACIONAL_MADRE = 0 and fa.COD_NIVEL_EDUCACIONAL_PADRE = 0 
            THEN 'Sin Información' 
        WHEN fa.COD_NIVEL_EDUCACIONAL_MADRE is null and fa.COD_NIVEL_EDUCACIONAL_PADRE is null 
            THEN 'Sin Información'
        ELSE 'Primera Generación'
    END AS DESC_GEN_UNIV_FAMILIAR
    ,'null' AS TIPO_UNIDAD_CURSO
    ,fa.PROM_PAA
    ,PERIODOS.PERIODO_VIGENTE AS PERIODO_ACADEMICO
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
    ) PERIODOS
    ,(
        SELECT
            *
        FROM
            SILVER.MST_ARG_SFRSTCR
     ) a
INNER JOIN
    SILVER.MST_ARG_STVRSTS ex
ON
    ex.STVRSTS_INCL_SECT_ENRL = 'Y'
    AND ex.STVRSTS_CODE = a.SFRSTCR_RSTS_CODE
    AND ex.STVRSTS_CODE IS NOT NULL
INNER JOIN
    SILVER.MST_TRV_SSBSECT b
ON
    a.SFRSTCR_TERM_CODE = b.SSBSECT_TERM_CODE
    AND a.SFRSTCR_CRN = b.SSBSECT_CRN
INNER JOIN
    SILVER.MST_CUR_SCBCRSE c
ON
    c.SCBCRSE_SUBJ_CODE = b.SSBSECT_SUBJ_CODE
    AND c.SCBCRSE_CRSE_NUMB = b.SSBSECT_CRSE_NUMB
INNER JOIN
    SILVER.MST_ARG_CURRICULUM slc2
ON
    a.ID_PERSONA = slc2.ID_PERSONA
    AND slc2.FLAG_TITULADO = 'LEARNER'
    AND a.sfrstcr_stsp_key_sequence = slc2.SEQ_PLAN
    AND a.sfrstcr_term_code >= slc2.PERIODO_CAMBIO
    AND a.sfrstcr_term_code < Nvl(slc2.SORLCUR_TERM_CODE_END,400020)
INNER JOIN
    SILVER.MST_ARG_DETALLE_EVENTO d
ON
    a.ID_PERSONA = d.ID_PERSONA
    AND d.COD_CURRICULUM = slc2.COD_CURRICULUM
    AND d.COD_PERIODO = slc2.PERIODO_CAMBIO
    AND d.FLAG_MAJOR = 'MAJOR'
    AND d.COD_SITUACION_ACADEMICA <> 'CHANGED'
INNER JOIN
    SILVER.MST_ARG_IDENTIDAD e
ON
    e.ID_PERSONA = a.ID_PERSONA
    AND e.IND_CAMBIO_RUT IS NULL
LEFT JOIN
    GOLD.LK_PERSONA_BANNER lpb
ON
    lpb.ID_PERSONA = slc2.ID_PERSONA
LEFT JOIN
    GOLD.LK_CURSO lkc
ON
    lkc.COD_CURSO = c.SCBCRSE_SUBJ_CODE
    AND lkc.NUMB_CURSO = c.SCBCRSE_CRSE_NUMB
    AND lkc.PERIODO_CURSO = a.SFRSTCR_TERM_CODE--SE AGREGO
    AND lkc.CODIGO_CURSO = a.SFRSTCR_CRN
LEFT JOIN
    GOLD.LK_TRV_SITUACION_ACADEMICA lsa
ON
    lsa.COD_SITUACION_ACADEMICA = d.COD_SITUACION_ACADEMICA
LEFT JOIN
    silver.MST_CUR_STVSCHD th
ON
    th.STVSCHD_CODE = b.SSBSECT_SCHD_CODE
LEFT JOIN
    gold.LK_PLAN lp
ON
    lp.PLAN = slc2.COD_CURRICULUM
    AND lp.PERIODO_PLAN = slc2.PERIODO_ADMISION
LEFT JOIN
    (
        SELECT
            ROW_NUMBER() OVER(PARTITION BY SPRADDR_PIDM ORDER BY SPRADDR_SEQNO DESC) AS ROWNUM
            ,*
        FROM
            silver.MST_TRV_SPRADDR
        WHERE
            SPRADDR_ATYP_CODE = 'DP'
    ) ddr
ON
    ddr.SPRADDR_PIDM = e.ID_PERSONA
    AND ddr.ROWNUM = 1
LEFT JOIN
    ( 
        SELECT 
            NOM_TABLA
            ,NOM_ATRIBUTO
            ,PK_TABLA
            ,DESC_ATRIBUTO AS COD_CARRERA
        FROM
            SILVER.MST_ARG_ATRIBUTO
        WHERE
            NOM_TABLA = 'SMRPRLE' AND NOM_ATRIBUTO = 'STVDRES_CODE'
    ) codcar
ON
    codcar.PK_TABLA = slc2.COD_PROGRAMA
LEFT JOIN
    gold.lk_trv_carrera car
ON 
    car.COD_CARRERA = codcar.COD_CARRERA
LEFT JOIN
    (
        SELECT
            mta.COD_CURRICULUM
            ,mta.COD_NOM_VIA_ADMISION
            ,mta.COD_DETALLE_VIA_ADMISION
            ,CASE
                WHEN afa.COD_PERIODO_FICHA = 21
                    THEN 20
                ELSE afa.COD_PERIODO_FICHA
            END AS COD_PERIODO_FICHA_C
            ,mta.RUT AS RUT_AL
            ,fta.ID_CARRERA
            ,afa.*
        FROM
            silver.MST_TRV_ALUMNO  mta --datos de alumno de admision(ingreso a carrera)
        LEFT JOIN
            silver.adm_ficha_alumno afa --datos de inscripcion de ficha(solo info academica)
            ON afa.COD_ALUMNO =mta.COD_ALUMNO
          LEFT JOIN
            gold.ft_admision fta
            ON fta.ID_FICHA_ALUMNO = afa.COD_FICHA_ALUMNO
    ) fa
    ON fa.RUT_AL = lpb.rut
    AND CONCAT(fa.ANIO_FICHA, fa.COD_PERIODO_FICHA_C) = slc2.PERIODO_ADMISION
    AND car.COD_CARRERA = fa.ID_CARRERA
LEFT JOIN
    silver.mst_adm_colegio cole 
ON
    fa.ID_COLEGIO = cole.ID_COLEGIO and fa.ANIO_COLEGIO = cole.ANIO_COLEGIO
LEFT JOIN
    silver.mst_arg_unidad_academica maua
ON
    c.SCBCRSE_COLL_CODE = maua.COD_UNIDAD_ACADEMICA
LEFT JOIN
  gold.lk_trv_nivel ltnp
ON 
    slc2.cod_nivel = ltnp.cod_nivel
LEFT JOIN
    gold.lk_trv_nivel ltnc
ON
    c.SCBCRSE_CIPC_CODE = ltnc.cod_nivel
LEFT JOIN
    silver.MST_CUR_SIRASGN mcsi
ON
    --mcsi.SIRASGN_PIDM = e.ID_PERSONA
    --AND 
    mcsi.SIRASGN_CRN = a.SFRSTCR_CRN
    AND mcsi.SIRASGN_TERM_CODE = a.SFRSTCR_TERM_CODE
    AND mcsi.SIRASGN_PRIMARY_IND = 'Y'
LEFT JOIN
    (
        SELECT distinct
            a1.SHRTCKN_PIDM
            ,a1.SHRTCKN_SUBJ_CODE
            ,a1.SHRTCKN_CRSE_NUMB
            ,a1.SHRTCKN_CRN
            ,a1.SHRTCKN_TERM_CODE--se agrego
        FROM  
            gold.T_SHRTCKN a1
        INNER JOIN
        SILVER.MST_TRV_SHRTCKG b1
        ON
            a1.SHRTCKN_PIDM = b1.SHRTCKG_PIDM
            AND a1.SHRTCKN_TERM_CODE = b1.SHRTCKG_TERM_CODE
            AND a1.SHRTCKN_SEQ_NO = b1.SHRTCKG_TCKN_SEQ_NO
            AND b1.SHRTCKG_GCHG_CODE = 'CI'
        INNER JOIN
            gold.T_SHRTCKL c1
        ON
            a1.SHRTCKN_SEQ_NO           = c1.SHRTCKL_TCKN_SEQ_NO
            AND b1.SHRTCKG_PIDM             = c1.SHRTCKL_PIDM
            AND b1.SHRTCKG_TCKN_SEQ_NO      = c1.SHRTCKL_TCKN_SEQ_NO
            AND b1.SHRTCKG_TERM_CODE        = c1.SHRTCKL_TERM_CODE
            AND c1.SHRTCKL_PRIMARY_LEVL_IND = 'Y'
    ) CONVALIDA
ON
    CONVALIDA.SHRTCKN_PIDM = a.ID_PERSONA
    AND CONVALIDA.SHRTCKN_SUBJ_CODE = b.SSBSECT_SUBJ_CODE
    AND CONVALIDA.SHRTCKN_CRSE_NUMB = b.SSBSECT_CRSE_NUMB
    AND CONVALIDA.SHRTCKN_CRN = a.SFRSTCR_CRN
    AND CONVALIDA.SHRTCKN_TERM_CODE = a.SFRSTCR_TERM_CODE--se agrego
LEFT JOIN
    silver.MST_TRV_PARAM deped 
ON
    deped.COD_PARAM = cole.COD_TIPO_FINANCIAMIENTO
    AND deped.TIPO_PARAM = 3
LEFT JOIN
    silver.MST_TRV_PARAM ramed
ON
    ramed.COD_PARAM = cole.COD_TIPO_EDUCACION
    AND ramed.TIPO_PARAM = 1
LEFT JOIN
    gold.LK_PROFESOR prof
    ON prof.PIDM_PROFESOR = mcsi.SIRASGN_PIDM
WHERE
    (
        a.sfrstcr_grde_code IN ('P', 'I')
        OR a.SFRSTCR_GRDE_CODE IS NULL
        OR a.SFRSTCR_GRDE_DATE IS NULL
    )
                             """
spark.sql(query_q).createOrReplaceTempView("tasa_ret")

d_table = spark.sql("SELECT * FROM tasa_ret")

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
applicant_id = "ALUMNO_CURSO_GOLD"
description = "Carga de tabla para modelo gold de ALUMNO_CURSO"
business_domain = "ALUMNO_CURSO"
business_subdomain = "ALUMNO_CURSO"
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
step_extract_records = int(spark.sql("SELECT COUNT(1) FROM GOLD.FT_ESTUDIANTE_CURSO").collect()[0][0])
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