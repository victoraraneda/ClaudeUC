/****** Object:  View [dwi].[cubo_estudiantes_saga]    Script Date: 18-05-2023 14:34:55 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO





ALTER VIEW [dwi].[cubo_estudiantes_saga] as 
with uwu as (

select distinct  cur.id_inscripcion
               , cur.rut
               , cur.periodo_academico
			   , cur.id_estado_academico
			   , cur.periodo_academico_admision
			   , est.id_tipo_admision
			   , dta.tipo_admision
			   --, cur.id_curso
			   , cur.calificacion
			   --, cur.id_seccion
			   , cur.creditos
			   , cur.calificacion_alfanumerica
			   , cur.creditos_transferidos
			   , cur.desc_programa_academico
			   , cur.id_programa_academico
			   , cur.periodo_academico_real
			   , fc.id_curso
			   --, dc.id_normalizado_banner
			   --, fc.id_seccion_banner
			   , fc.numero_seccion
			   , fc.periodo
			   , fc.nrc
			   , dc.desc_curso
			   , fc.rut AS rut_docente
			   , dc.sigla
			   , dc.numero_curso
			   , prg_aca.id_unidad_academica
			   , grad.id_nivel_academico
			   , grad.desc_nivel_academico AS nivel_academico
			   , dua.descripcion_unidad AS unidad_academica
			   , dua.id_facultad
			   , dua.facultad
from dwi.ft_curriculum_estudiante cur
LEFT JOIN dwi.ft_estudiante est
     ON   cur.id_inscripcion = est.id_inscripcion
LEFT JOIN dwi.dim_tipo_admision dta
     ON   est.id_tipo_admision = dta.id_tipo_admision
LEFT JOIN dwi.ft_curso fc
     ON   cur.id_seccion = fc.id_seccion_banner
LEFT JOIN dwi.dim_curso dc
     ON   cur.id_curso = dc.id_normalizado_banner
LEFT JOIN dwi.dicc_programa_academico prg_aca
     ON   cur.id_programa_academico = prg_aca.id_programa_academico
left join dwi.dicc_tipo_grado_academico grad
	 on prg_aca.cod_tipo_grado_academico_banner = grad.cod_tipo_grado_academico_banner
LEFT JOIN dwi.dim_unidad_academica dua
	 ON   prg_aca.id_unidad_academica = dua.id_unidad_academica
LEFT JOIN dwi.dim_estado_academico dea
     ON   cur.id_estado_academico = dea.id_estado_academico

WHERE ((id_registro_inscripcion not in ('CE','DD','DS','DW','DX') OR id_registro_inscripcion IS NULL)  OR 
      (id_registro_inscripcion in ('CE','DD','DS','DW','DX') AND dea.regularidad = 0)) AND  prg_aca.id_tipo_grado_academico = 1 
and cur.rut = 17621871
--and cur.periodo_academico = 202321
) 
--, prog_aca as(
--	select distinct prg_aca.id_programa_academico, prg_aca.desc_programa_academico, prg_aca.id_unidad_academica, grad.cod_tipo_grado_academico_banner, grad.id_tipo_grado_academico, grad.id_nivel_academico--, nivel.desc_nivel_academico,
--	from dwi.dicc_programa_academico prg_aca
--	left join dwi.dicc_tipo_grado_academico grad
--	on prg_aca.cod_tipo_grado_academico_banner = grad.cod_tipo_grado_academico_banner
--	where prg_aca.id_tipo_grado_academico = 1
	--left join dwi.dim_nivel_academico nivel
	--on grad.id_nivel_academico = nivel.id_nivel_academico
--)
--, pais_nacimiento AS (

--SELECT dp.rut, STVNATN_NATION AS pais_origen
--	     FROM   SATURN.STVNATN SS
--		        LEFT JOIN GENERAL.GOBINTL GG
--				     ON   SS.STVNATN_CODE = GG.GOBINTL_NATN_CODE_BIRTH
--				LEFT JOIN dwi.dim_persona dp
--				     ON   GG.GOBINTL_PIDM = dp.spriden_pidm
--)

, personas AS (
SELECT per.rut, per.nombres,
                mdi.dv,
                per.apellido_paterno, 
				per.apellido_materno,
				per.fecha_nacimiento,
				ds.sexo_descripcion AS sexo,
				per.email_uc

FROM dwi.ft_persona per
LEFT JOIN dwi.mdiuc_persona mdi
     on   per.rut = mdi.rut
LEFT JOIN dwi.dim_persona dp
     ON   per.rut = dp.rut
LEFT JOIN dwi.dim_sexo ds
     ON   ds.id_sexo = per.id_sexo
)
--, ft_est as(
-- select distinct 
--        u.id_inscripcion,
--        est.rut,
--        est.periodo_academico_admision,
--		est.id_tipo_admision,
--		dta.tipo_admision,
--		u.periodo_academico,
--		u.periodo_academico_real,
--		u.id_programa_academico,
--		u.desc_programa_academico,
--		u.id_seccion,
--		u.id_curso,
--		dc.desc_curso,
--		u.calificacion,
--		u.calificacion_alfanumerica,
--		u.creditos,
--		u.creditos_transferidos,
--		u.id_estado_academico
--from    dwi.ft_estudiante est
--        inner join uwu u
--		     ON est.id_inscripcion = u.id_inscripcion
--	    left join dwi.dim_tipo_admision dta
--		     ON est.id_tipo_admision = dta.id_tipo_admision
--		left join dwi.dim_curso dc
--		     ON   u.id_curso = dc.id_normalizado_banner

--)
--, ft_curso AS (

--SELECT distinct fc.id_curso, dc.id_normalizado_banner, fc.id_seccion_banner, fc.numero_seccion, fc.periodo, fc.nrc, dc.desc_curso, dc.id_nivel_academico, fc.rut AS rut_docente, dc.sigla, dc.numero_curso, dc.id_unidad_academica, id_programa_academico
--FROM dwi.ft_curso fc
--     LEFT JOIN dwi.dim_curso dc
--	      ON   fc.id_curso = dc.id_curso
--WHERE fc.seccion_principal = 1
--		  --dc.id_nivel_academico in ('DT') AND
--)

--,curr_est_1 AS (
--select distinct 
--	   --u.id_seccion_banner,
--	   dtga.id_nivel_academico,
--	   u.numero_seccion,
--	   u.nrc, 
--	   u.rut_docente,
--	   u.sigla,
--	   u.numero_curso,
--	   u.id_tipo_grado_academico,
--	   dtga.desc_nivel_academico AS nivel_academico,
--	   dua.id_unidad_academica,
--	   dua.descripcion_unidad AS unidad_academica,
--	   dua.id_facultad,
--	   dua.facultad,
--        u.id_inscripcion,
--        est.rut,
--        est.periodo_academico_admision,
--		est.id_tipo_admision,
--		dta.tipo_admision,
--		u.periodo_academico,
--		u.periodo_academico_real,
--		u.id_programa_academico,
--		u.desc_programa_academico,
--		--u.id_seccion,
--		--u.id_curso,
--		u.desc_curso,
--		u.calificacion,
--		u.calificacion_alfanumerica,
--		u.creditos,
--		u.creditos_transferidos,
--		u.id_estado_academico
--from    dwi.ft_estudiante est
--        inner join uwu u
--		     ON est.id_inscripcion = u.id_inscripcion
--	    left join dwi.dim_tipo_admision dta
--		     ON est.id_tipo_admision = dta.id_tipo_admision
--	 INNER JOIN prog_aca paca
--	      ON   u.id_programa_academico = paca.id_programa_academico
--	 INNER JOIN dwi.dicc_tipo_grado_academico dtga
--	      ON   paca.id_tipo_grado_academico = dtga.id_tipo_grado_academico
--	 INNER JOIN dwi.dim_unidad_academica dua
--	      ON   paca.id_unidad_academica = dua.id_unidad_academica
	 
--)

, tete as (
select   
                est.rut, 
                per.dv,
                per.nombres,
                per.apellido_paterno, 
				per.apellido_materno,
				BP.birthdate AS fecha_nacimiento,
				per.sexo,
				BP.country_of_origin AS pais_nacimiento,
				per.email_uc,
				est.id_tipo_admision,
				est.tipo_admision,
				est.id_programa_academico AS id_programa,
			    est.desc_programa_academico AS programa,
				est.nivel_academico,
				CASE 
				     WHEN RIGHT(est.periodo_academico_admision,2) IS NULL THEN NULL
				     WHEN RIGHT(est.periodo_academico_admision,2) = 21 THEN CONCAT(LEFT(est.periodo_academico_admision,4),20)
					 ELSE CONCAT(LEFT(est.periodo_academico_admision,4),22)
				END AS periodo_admision,
				CASE 
				     WHEN periodo_academico_real IS NOT NULL THEN periodo_academico_real
					 ELSE CASE 
							 WHEN RIGHT(est.periodo_academico,2) IS NULL THEN NULL
							 WHEN RIGHT(est.periodo_academico,2) = 21 THEN CONCAT(LEFT(est.periodo_academico,4),20)
							 WHEN RIGHT(est.periodo_academico,2) = 22 THEN CONCAT(LEFT(est.periodo_academico,4),22)
					         ELSE NULL
						  END
				END AS periodo_academico,
				est.id_nivel_academico,
				est.sigla,
				est.numero_curso,
				est.nrc,
				est.desc_curso AS curso,
				est.creditos,
				est.creditos_transferidos,
				est.id_unidad_academica,
				est.unidad_academica,
				est.id_facultad,
				est.facultad,
				est.rut_docente,
				fp2.nombres AS nombres_docente,
				fp2.apellido_paterno AS apellido_paterno_docente,
				fp2.apellido_materno AS apellido_materno_docente,
				est.calificacion_alfanumerica,
				REPLACE(est.calificacion,',','.') AS calificacion,
				est.numero_seccion,
				est.id_estado_academico,
				dea.estado_academico
				
from uwu est
left join personas per
     on   est.rut = per.rut
LEFT JOIN NORMALIZADO_BANNER.PERSON BP
     on   est.rut = BP.rut
left join dwi.dim_estado_academico dea
     on   est.id_estado_academico = dea.id_estado_academico
left join personas fp2
     on   est.rut_docente = fp2.rut
)

select distinct *
from tete
GO

SELECT *
FROM MCP.MCP_CATALOGO
ORDER BY NOMBRE_SISTEMA

SELECT *
FROM BDGI.STG_CONTACTO

SELECT DISTINCT tipo
FROM dwi.dim_publicaciones
WHERE tipo not like '%En Una Historia%'

SELECT *
FROM dwi.dim_publicaciones
where tipo = 'Preprint' or 
tipo = 'Preprint (mar. 5, 2019)'


SELECT sp.*
FROM SATURN.SPRIDEN sp,
     SATURN.SGBSTDN SGBSTDN,
	 SATURN.SPBPERS,
	 SATURN.sorlfos sf,
	 SATURN.sorlcur sc
WHERE
              spriden_pidm          = SGBSTDN_PIDM
        AND   spriden_change_ind    is NULL
        AND   spriden_pidm          = SPBPERS_pidm
        AND   SGBSTDN_TERM_CODE_EFF = (
                                      Select max(ultimo_SGBSTDN.SGBSTDN_TERM_CODE_EFF)
                                      from SATURN.SGBSTDN ultimo_SGBSTDN
                                      WHERE SGBSTDN.SGBSTDN_pidm = ultimo_SGBSTDN.SGBSTDN_PIDM
                                      AND ultimo_SGBSTDN.SGBSTDN_TERM_CODE_EFF <= 202320
                                      )
	   AND   SGBSTDN_PIDM          =  SC.SORLCUR_PIDM
          and sf.sorlfos_pidm = sc.sorlcur_pidm
          AND sf.sorlfos_lcur_seqno = sc.sorlcur_seqno
          AND sf.sorlfos_lfst_code = 'MAJOR'
          AND sc.sorlcur_lmod_code = 'LEARNER'
          AND sc.sorlcur_seqno = (SELECT max(sc2.sorlcur_seqno)
                                  FROM   SATURN.sorlcur sc2
                                  WHERE  sc2.sorlcur_pidm = sc.sorlcur_pidm
                                    AND  sc2.sorlcur_program = sc.sorlcur_program
                                    AND  sc2.sorlcur_term_code_admit = sc.sorlcur_term_code_admit
                                    AND  sc2.sorlcur_lmod_code ='LEARNER'
                                    AND  sc2.sorlcur_term_code= (SELECT Max(sc4.sorlcur_term_code)
                                                                FROM SATURN.sorlcur sc4
                                                                WHERE  sc2.sorlcur_pidm= sc4.sorlcur_pidm
                                                                  AND  sc2.sorlcur_program = sc4.sorlcur_program
                                                                  AND  sc2.sorlcur_term_code_admit = sc4.sorlcur_term_code_admit
                                                                  AND  sc4.sorlcur_lmod_code ='LEARNER'
                                                                  AND  sc4.sorlcur_term_code  <= 202320
                                                                  ))
		   AND sf.sorlfos_seqno = (SELECT max(sf1.sorlfos_seqno)
                                  FROM   SATURN.sorlfos sf1
                                  WHERE  sf1.sorlfos_pidm = sc.sorlcur_pidm
                                    AND  sf1.sorlfos_lcur_seqno = sf.sorlfos_lcur_seqno
                                    AND  sf1.sorlfos_lfst_code = 'MAJOR'
                                    AND  sf1.sorlfos_term_code=(SELECT Max(sf4.sorlfos_term_code)
                                                                FROM SATURN.sorlfos sf4
                                                                WHERE  sf1.sorlfos_pidm = sf4.sorlfos_pidm
                                                                  AND  sf1.sorlfos_lcur_seqno = sf4.sorlfos_lcur_seqno
                                                                  AND  sf4.sorlfos_lfst_code = 'MAJOR'
                                                                  AND  sf4.sorlfos_term_code  <= 202320
                                                                ))

	AND    exists  (select stvcsts_code
                              from SATURN.stvcsts,GENERAL.govsdav
                              where govsdav_table_name='STVCSTS' and
                              govsdav_attr_name='VIGENCIA' and
                              govsdav_pk_parenttab=stvcsts_code and
                              GOVSDAV_VALUE='S' AND
                              stvcsts_code=sf.SORLFOS_CSTS_CODE)
	AND NOT EXISTS (SELECT 1
                            FROM 
                                  SATURN.SORLCUR ds,
                                  SATURN.sorlfos df

                                  WHERE
                                      ds.SORLCUR_PIDM   = sc.sorlcur_pidm
                                  AND   ds.SORLCUR_LMOD_CODE = 'LEARNER'
                                  AND   ds.SORLCUR_PIDM = df.sorlfos_pidm
                                  AND   ds.sorlcur_seqno = df.sorlfos_lcur_seqno
                                  AND   df.SORLFOS_LFST_CODE = 'MAJOR'
                                  AND   ds.sorlcur_admt_code = sc.sorlcur_admt_code
                                  AND   ds.sorlcur_term_code_admit = sc.sorlcur_term_code_admit
                                  AND   ds.sorlcur_term_code = df.sorlfos_term_code
                                  AND   ds.sorlcur_program <> sc.sorlcur_program
                                  AND   ds.sorlcur_levl_code=sc.sorlcur_levl_code
                                  AND   df.sorlfos_term_code >= sf.sorlfos_term_code
                                  AND   df.sorlfos_lcur_seqno > sf.sorlfos_lcur_seqno)

SELECT *
FROM NORMALIZADO_BANNER.ENROLLMENT
WHERE rut = 18521


SELECT *
FROM NORMALIZADO_BANNER.ENROLLMENT_BY_TERM
WHERE enrollment_id = 169806

SELECT DISTINCT stvcsts_code
FROM SATURN.STVCSTS


SELECT DISTINCT SORLFOS_CSTS_CODE
FROM SATURN.SORLFOS
WHERE SORLFOS_CSTS_CODE in (
select GOVSDAV_PK_PARENTTAB
from GENERAL.GOVSDAV
where GOVSDAV_TABLE_NAME ='STVCSTS' AND GOVSDAV_ATTR_NAME='VIGENCIA' AND GOVSDAV_VALUE = 'S' )



SELECT SORLFOS_CSTS_CODE
FROM SATURN.SORLFOS


SELECT 1
                            FROM 
                                  SATURN.SORLCUR ds,
                                  SATURN.sorlfos df,
								  SATURN.sorlfos sf,
								  SATURN.sorlcur sc

                                  WHERE
                                      ds.SORLCUR_PIDM   = sc.sorlcur_pidm
                                  AND   ds.SORLCUR_LMOD_CODE = 'LEARNER'
                                  AND   ds.SORLCUR_PIDM = df.sorlfos_pidm
                                  AND   ds.sorlcur_seqno = df.sorlfos_lcur_seqno
                                  AND   df.SORLFOS_LFST_CODE = 'MAJOR'
                                  AND   ds.sorlcur_admt_code = sc.sorlcur_admt_code
                                  AND   ds.sorlcur_term_code_admit = sc.sorlcur_term_code_admit
                                  AND   ds.sorlcur_term_code = df.sorlfos_term_code
                                  AND   ds.sorlcur_program <> sc.sorlcur_program
                                  AND   ds.sorlcur_levl_code=sc.sorlcur_levl_code
                                  AND   df.sorlfos_term_code >= sf.sorlfos_term_code
                                  AND   df.sorlfos_lcur_seqno > sf.sorlfos_lcur_seqno



								  SELECT *
								  FROM NORMALIZADO_BANNER.STUDENT_VALIDITY_TYPE



								  SELECT E.rut, EBT.term_id
								  FROM NORMALIZADO_BANNER.ENROLLMENT_BY_TERM EBT
								  LEFT JOIN NORMALIZADO_BANNER.ENROLLMENT E
								       ON   EBT.enrollment_id = E.enrollment_id
								  LEFT JOIN NORMALIZADO_BANNER.STUDENT_VALIDITY_TYPE SVT
								       ON   EBT.student_validity_type_id = SVT.student_validity_type_id
								  WHERE SVT.student_validity_type_id IN ('AN','AS') AND EXISTS (SELECT EBT2.enrollment_id, max(EBT2.term_id)
								                                                                FROM NORMALIZADO_BANNER.ENROLLMENT_BY_TERM EBT2
																								group by EBT2.enrollment_id)
								  