WITH NIV_MAX AS (
SELECT rut, MAX(fecha_nivel_educacional) as max_fecha
FROM dwi.ft_nivel_educacional
GROUP BY rut
)
, MAX_NIV_EDUC AS (
SELECT ft.*
FROM   dwi.ft_nivel_educacional ft
       INNER JOIN NIV_MAX nm
	        ON   ft.rut = nm.rut
		    AND  ft.fecha_nivel_educacional = nm.max_fecha
)

SELECT DISTINCT 
       con.id_periodo AS periodo,
       LEFT(con.id_periodo,4) AS ano,
       dp.cod_pers, 
       per.rut,
	   mdi.dv,
	   per.fecha_nacimiento,
	   per.nombres,
	   per.apellido_paterno,
	   per.apellido_materno,
	   dn.descripcion_nivel AS nivel_educacional,
	   nac.nacionalidad,
	   --unidad_academica,
	   --facultad,
	   per.email_uc as correo_uc
FROM dwi.ft_contrato_ano con 
LEFT JOIN dwi.ft_persona per
on   con.rut = per.rut
LEFT JOIN dwi.dim_persona dp
on   per.rut = dp.rut
LEFT JOIN dwi.mdiuc_persona mdi
on   per.rut = mdi.rut
LEFT JOIN MAX_NIV_EDUC fn
on   per.rut = fn.rut
LEFT JOIN dwi.dim_nivel_educacional dn
on   fn.id_nivel_educacional = dn.id_nivel_educacional
LEFT JOIN dwi.dim_nacionalidad nac
on   per.id_nacionalidad = nac.id_nacionalidad
where con.id_clase_trabajador <> 'ACA'
and con.id_periodo <= YEAR(GETDATE())*100+MONTH(GETDATE())

