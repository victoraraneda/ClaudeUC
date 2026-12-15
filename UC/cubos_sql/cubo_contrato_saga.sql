/****** Object:  View [dwi].[cubo_contrato_saga]    Script Date: 11-11-2025 16:48:42 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO







CREATE VIEW [dwi].[cubo_contrato_saga] AS

WITH ft_contrato AS (
SELECT DISTINCT
       fc.rut,
	   fc.tipo_contrato,
	   fc.hora_de_trabajo,
	   fc.inicio_contrato,
	   fc.fin_contrato,
	   fc.termino_contrato,
	   fc.id_unidad_contractual,
	   fc.id_posicion_trabajo,
	   fc.id_clase_trabajador
FROM dwi.ft_contrato_ano fc
)
SELECT
       fc.rut, 
       mp.dv,
	   dp.nombres,
	   dp.apellido_paterno,
	   CASE 
	       WHEN dp.apellido_materno = 'No Informado' THEN NULL
		   ELSE dp.apellido_materno
	   END AS apellido_materno,
       fc.tipo_contrato,
	   fc.hora_de_trabajo,
	   fc.inicio_contrato,
	   fc.fin_contrato,
	   fc.termino_contrato,
	   dpt.desc_posicion_trabajo AS posicion_trabajo,
	   fc.id_unidad_contractual,
	   hu.unidad_contractual AS unidad_contractual,
	   fc.id_clase_trabajador
FROM ft_contrato fc
LEFT JOIN dwi.mdiuc_persona mp
     ON   fc.rut= mp.rut
LEFT JOIN dwi.dim_persona dp
     ON   fc.rut = dp.rut 
LEFT JOIN dwi.dim_posicion_trabajo dpt
     ON   fc.id_posicion_trabajo = dpt.id_posicion_trabajo
LEFT JOIN dwi.dim_unidad_contractual hu
     ON   fc.id_unidad_contractual = hu.id_unidad_contractual
WHERE fc.rut not in (1,10)

GO

