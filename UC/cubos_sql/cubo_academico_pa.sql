/****** Object:  View [dwi].[cubo_academico_pa]    Script Date: 11-11-2025 16:43:31 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE VIEW [dwi].[cubo_academico_pa] AS 


				SELECT        
				              p.rut,
							  dp.apellido_paterno, 
							  dp.apellido_materno, 
							  dp.nombres, 
							  p.fecha_nacimiento AS fecha_nacimiento, 
							  p.fecha_defuncion AS fecha_defuncion, 
							  p.email_uc, 
							  p.telefono, 
							  ISNULL(S.sexo_descripcion, N'No informado') AS sexo,
							  ISNULL(ec.estado_civil, N'No informado') AS estado_civil, 
							  ISNULL(ps.plan_salud, N'No informado') AS plan_salud, 
							  ISNULL(fp.fondo_pension, N'No informado') AS fondo_pension, 
							  'No informado' AS nro_hijos, 
							  ISNULL(re.region, N'No informado') AS region, 
							  ISNULL(co.comuna, N'No informado') AS comuna, 
							  ISNULL(ci.nombre_ciudad, N'No informado') AS ciudad, 
							  ISNULL(p.direccion, N'No informado') AS direccion
FROM          dwi.ft_persona AS p 
              LEFT JOIN  dwi.dim_persona as dp
			       on    p.rut = dp.rut
			  LEFT OUTER JOIN
                         dwi.dim_sexo AS S ON p.id_sexo = S.id_sexo LEFT OUTER JOIN
                         dwi.dim_estado_civil AS ec ON p.id_estado_civil = ec.id_estado_civil LEFT OUTER JOIN
                         dwi.dim_plan_salud AS ps ON p.id_plan_salud = ps.id_plan_salud LEFT OUTER JOIN
                         dwi.dim_fondo_pensiones AS fp ON p.id_fondo_pensiones = fp.id_fondo_pension LEFT OUTER JOIN
                         dwi.dim_region AS re ON p.id_region = re.id_region LEFT OUTER JOIN
                         dwi.dim_comuna AS co ON p.id_comuna = co.id_comuna LEFT OUTER JOIN
                         dwi.dim_ciudad AS ci ON p.id_ciudad = ci.id_ciudad
WHERE         p.rut in (SELECT DISTINCT rut
						FROM (
						SELECT DISTINCT rut
						FROM dwi.ft_decreto
						WHERE id_estado_solicitud_decreto = 4 AND YEAR(fecha_fin)>= YEAR(GETDATE())-4
						UNION
						SELECT DISTINCT rut 
						FROM dwi.dim_academico
						WHERE origen = 'PLA_PLANTA_ACADEMICA') a)
GO

