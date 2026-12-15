CREATE VIEW [dwi].[cubo_persona_bdgi] AS (

				SELECT        
				              dp.dv,
							  p.rut,
							  dp.apellido_paterno, 
							  dp.apellido_materno, 
							  dp.nombres,
							  p.email_personal,
							  p.email_uc,
							  p.telefono,
							  ds.sexo_descripcion AS sexo,
							  p.fecha_nacimiento,
							  p.telefono,
							  p.email_uc,
							  dc.comuna,
							  dr.region,
							  dp1.nom_pais AS pais
FROM          dwi.ft_persona AS p 
              LEFT JOIN  dwi.mdiuc_persona as dp
			       on    p.rut = dp.rut
			  LEFT JOIN  dwi.dim_sexo ds
			       ON    p.id_sexo = ds.id_sexo
			  LEFT JOIN  dwi.dim_comuna dc
			       ON    p.id_comuna = dc.id_comuna
			  LEFT JOIN  dwi.dim_region dr
			       ON    p.id_region = dr.id_region
			  LEFT JOIN  dwi.dim_pais dp1
			       ON    p.id_pais_origen = dp1.id_pais
WHERE p.id_vigencia = 1
)
GO


CREATE VIEW [dwi].[cubo_estudios_escolares_bdgi] AS (

select distinct rut, 
                fe.fecha_graduacion,
                fe.id_institucion_educacion_media,
				diem.desc_institucion_educacion_media AS institucion_educacion_media,
				dc.comuna, 
				dr.region
from dwi.ft_estudiante fe
INNER JOIN dwi.dim_institucion_educacion_media diem
      ON   fe.id_institucion_educacion_media = diem.id_institucion_educacion_media
LEFT JOIN  dwi.dim_comuna dc
      ON   diem.id_comuna = dc.id_comuna
LEFT JOIN  dwi.dim_region dr
      ON   diem.id_region = dr.id_region
where fe.id_institucion_educacion_media <> 999901

)
GO
drop table dwi.ft_estudiante




select top 10 *
from dwi.dim_institucion_educacion_media
where id_institucion_educacion_media = 999901