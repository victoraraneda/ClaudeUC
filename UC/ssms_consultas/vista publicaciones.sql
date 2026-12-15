drop table dwi.dim_publicaciones
drop table dwi.dim_relacion_persona_publicaciones

SELECT TOP 10 *
FROM dwi.dim_publicaciones

CREATE VIEW [dwi].[cubo_publicaciones_vincula] AS
select distinct
       p.titulo,
       p.resumen AS abstract,
	   p.palabras_clave AS keywords,
	   r.rut,
	   fp.nombres,
	   fp.apellido_paterno,
	   fp.apellido_materno,
	   p.doi,
	   p.fecha_publicacion AS ano_publicacion,
	   p.fecha_ultima_actualizacion
from dwi.dim_publicaciones p
     left join dwi.dim_relacion_persona_publicaciones r
	      on   p.id = r.id
     left join dwi.ft_persona fp
	      on   r.rut = fp.rut

GO


with uwu as(
select distinct 
        COALESCE([dc.contributor.author], [dc.contributor.author[]]]) AS [dc.contributor.author],
        COALESCE([dc.contributor.editor], [dc.contributor.editor[]]]) AS [dc.contributor.editor],  
		CASE
		    WHEN [dc.contributor.illustrator[]]] IS NULL THEN NULL
			ELSE CONCAT('||',[dc.contributor.illustrator[]]]) 
	    END AS [dc.contributor.illustrator],
		CASE
		    WHEN [dc.contributor.advisor[]]] IS NULL THEN NULL
			ELSE CONCAT('||',[dc.contributor.advisor[]]]) 
	    END AS [dc.contributor.advisor]
		
FROM SIPA.EXPORT_SIPA
--WHERE [dc.contributor.illustrator[]]] IS NOT NULL
)

, uwu_2 as (
select  [dc.contributor.author],
        CASE
		    WHEN [dc.contributor.author] IS NOT NULL THEN CASE 
															  WHEN [dc.contributor.editor] IS NULL THEN NULL
															  ELSE CONCAT('||',[dc.contributor.editor])
														  END
	        ELSE [dc.contributor.editor]
	    END AS [dc.contributor.editor],
		[dc.contributor.illustrator],
		[dc.contributor.advisor]
from uwu
)


SELECT 
         --CASE
            --WHEN [dc.contributor.author] IS NOT NULL THEN 
			CONCAT([dc.contributor.author],[dc.contributor.editor],[dc.contributor.illustrator],[dc.contributor.advisor]) AS autor
			--ELSE CONCAT([dc.contributor.editor],[dc.contributor.illustrator],[dc.contributor.advisor])AS autor
FROM uwu_2



/****** Object:  View [dwi].[cubo_academico_sipa]    Script Date: 03-06-2022 11:28:57 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO



ALTER VIEW [dwi].[cubo_academico_sipa]
			as
			
with grado_academico as
(
select rut, MAX(case when ano_obtencion = 'No Informado' THEN NULL
                     ELSE ano_obtencion
				END) as max
from dwi.ft_grado_academico
group by rut
)
, grado_academico_max as(
select aca.*
from dwi.ft_grado_academico aca
inner join grado_academico ga
      on   aca.rut = ga.rut
	  and  aca.ano_obtencion = ga.max
)
, decreto as(
select distinct                    
                rut, id_categoria_academica_decreto, id_unidad_academica, 
                id_ano as ano_decreto, MONTH(fecha_inicio) AS mes_decreto,
				   CASE
						WHEN MONTH(fecha_inicio) < 7 THEN CONCAT(id_ano,'-1') 
						WHEN MONTH(fecha_inicio) >= 7 THEN CONCAT(id_ano,'-2')
				   END AS periodo_academico
from dwi.ft_decreto_ano 
)
, academico as (
select 
       da.rut,
	   mdi.dv,
       fp.nombres,
	   fp.apellido_paterno,
	   CASE 
	       WHEN TRIM(fp.apellido_materno) = '<sin_definir>' THEN 'No Informado'
		   ELSE fp.apellido_materno
	   END AS apellido_materno,
	   fp.fecha_nacimiento,
	   dp.cod_pers,
	   dcpa1.desc_categoria_academica as categoria_academica,
	   dn.nacionalidad,
	   gam.tipo_grado_academico,
	   du.id_unidad_academica,
	   du.descripcion_unidad as unidad_academica,
	   du.facultad,
	   fd.ano_decreto AS ano,
	   fd.periodo_academico,
	   fp.email_uc as correo_uc,
	   CASE 
	       WHEN TRIM(da.origen) = 'NORMALIZADO_PEOPLE_SOFT_DECREE' THEN 'PEOPLE_SOFT'
		   WHEN TRIM(da.origen) = 'PEOPLE_SOFT_PS_JOB' THEN 'PEOPLE_SOFT'
		   WHEN TRIM(da.origen) = 'PLA_PLANTA_ACADEMICA' THEN 'DDA'
		   WHEN TRIM(da.origen) = 'CORPORATIVO_EXCEP_ACADEMICO' THEN 'BANNER'
		   ELSE da.origen
	   END AS origen_de_datos
from dwi.dim_academico da
left join decreto fd
      on   fd.rut = da.rut
inner join dwi.ft_persona fp
      on   da.rut = fp.rut
left join dwi.dim_nacionalidad dn
      on   fp.id_nacionalidad = dn.id_nacionalidad
inner join dwi.dim_persona dp
      on   da.rut = dp.rut
inner join dwi.mdiuc_persona mdi
      on   da.rut = mdi.rut
left join dwi.dim_categoria_planta_academica dcpa1
      on  fd.id_categoria_academica_decreto = dcpa1.id_categoria_academica
left join dwi.dim_unidad_academica du
      on  fd.id_unidad_academica = du.id_unidad_academica
left join grado_academico_max gam
      on  da.rut = gam.rut
)

select distinct *
from academico

GO

