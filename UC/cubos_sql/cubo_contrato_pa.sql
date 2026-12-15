/****** Object:  View [dwi].[cubo_contrato_pa]    Script Date: 11-11-2025 16:48:17 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO


CREATE VIEW [dwi].[cubo_contrato_pa]
AS

SELECT DISTINCT
fc.rut,
dim_p.cod_pers,
DP.nombres,
DP.apellido_paterno,
DP.apellido_materno,
fc.id_contrato,
fc.numero_modificacion,
fc.tipo_contrato, 
--fc.vigencia,
fc.inicio_contrato,

                         COALESCE(fc.termino_contrato,fc.fin_contrato) AS termino_contrato,
			             fc.hora_de_trabajo AS horas_de_trabajo,
						 fc.grado_trabajado AS grado_trabajador,
						 pos.desc_posicion_trabajo AS posicion_trabajo,
			      	     fc.id_unidad_contractual,
						 cat.estamento,
						 est_emp.desc_estado AS estado,
						 ca1.desc_campus  AS campus,
						 COALESCE(acu.desc_acuerdo_laboral, 'No Informado')  AS acuerdo_laboral,
						 pen.fondo_pension,
						 sal.plan_salud
						 
FROM            dwi.ft_contrato_ano AS fc 
                INNER JOIN dwi.ft_persona AS DP 
				      ON fc.rut = DP.rut
                left join dwi.dim_persona dim_p
				     on   DP.rut = dim_p.rut
				left join dwi.dim_posicion_trabajo pos
				     on   fc.id_posicion_trabajo = pos.id_posicion_trabajo
			    left join dwi.dim_acuerdo_laboral acu
				     on   fc.id_convenio_laboral = acu.id_acuerdo_laboral
			    left join dwi.dim_estado_empleado est_emp
				     on   fc.id_estado_trabajador = est_emp.id_estado
			    left join dwi.dim_categoria_empleado cat
				     on   fc.id_clase_trabajador = cat.id_categoria_empleado
			    left join dwi.dim_fondo_pensiones pen
				     on   fc.id_afp = pen.id_fondo_pension
			    left join dwi.dim_plan_salud sal
				     on   fc.id_plan_salud = sal.id_plan_salud
				left join dwi.dicc_campus ca
				     on   fc.id_campus = ca.id_people_soft
				left join dwi.dim_campus ca1
				     on   ca.id_campus = ca1.id_campus
GO

