
WITH contratos_vigentes_sin_mod AS (


SELECT ft.rut, max(numero_modificacion) AS num_mod, max(fecha
FROM dwi.ft_contrato_ano ft
WHERE vigencia = 0
GROUP BY rut
)
, contratos_vigentes AS (
SELECT ft.*
FROM dwi.ft_contrato_ano ft
     INNER JOIN contratos_vigentes_sin_mod mo
	       ON   ft.rut = mo.rut
		   AND  ft.numero_modificacion = mo.num_mod
WHERE vigencia = 1 )

, docentes_vigentes AS (
SELECT *
FROM contratos_vigentes
WHERE rut IN 
(SELECT DISTINCT rut--, periodo
 FROM dwi.ft_curso)
 )
 , ultimo_decreto AS (
SELECT rut, MAX(fecha_inicio) AS max_fecha_inicio
FROM dwi.ft_decreto
WHERE id_estado_solicitud_decreto = 4
GROUP BY rut
)
, info_decreto AS (
SELECT ft.*
FROM dwi.ft_decreto ft
     INNER JOIN ultimo_decreto u
	       ON   ft.rut = u.rut
		   AND  ft.fecha_inicio = u.max_fecha_inicio
WHERE ft.fecha_fin > Dateadd(yy,-4,Getdate())
)

SELECT DISTINCT d.rut, d.inicio_contrato, d.fin_contrato, d.id_unidad_contractual, id.fecha_inicio, id.fecha_fin, id.id_unidad_academica, COALESCE(dua.descripcion_unidad, HU.name) unidad_academica_o_contractual
FROM docentes_vigentes d
     LEFT JOIN info_decreto id
	      ON   d.rut = id.rut
	 LEFT JOIN dwi.dim_unidad_academica dua
	      ON   id.id_unidad_academica = dua.id_unidad_academica
	 LEFT JOIN NORMALIZADO_PEOPLE_SOFT.HIRING_UNIT HU
	      ON   d.id_unidad_contractual = HU.hiring_unit_id
	 WHERE d.rut = 10033074


	 SELECT *
	 FROM dwi.ft_decreto
	 WHERE rut = 10005192

	 SELECT *
	 FROM dwi.dim_unidad_academica
	 where id_unidad_academica = 30

	 SELECT *
	 FROM NORMALIZADO_PEOPLE_SOFT.HIRING_UNIT
	 WHERE hiring_unit_id = '0571'

	 SELECT *
	 FROM dwi.ft_contrato_ano
	 WHERE rut = 25585365 
	 order by termino_contrato


	 SELECT *
	 FROM dwi.cubo_academico_saga

	 SELECT *
	 FROM dwi.cubo_estudiantes_agronomia


	SELECT *
	FROM dwi.cubo_lista_programas_agronomia
	 SELECT *
	 FROM dwi.mcp_catalogo_cubos
	 where comentario like '%portacadem%'


	 SELECT *
	 FROM 