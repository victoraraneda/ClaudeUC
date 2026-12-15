
WITH OWO AS
(
select *, case
                      when calificacion IS NULL THEN  0
					  ELSE calificacion
				  END AS calificacion_1,
				  case
                      when calificacion IS NULL THEN  NULL
					  ELSE creditos
				  END AS creditos_1,
				  case
                      when cuenta_en_ppa IS NULL THEN  1
					  ELSE cuenta_en_ppa
				  END AS cuenta_en_ppa_1
		from  dwi.ft_curriculum_estudiante
)
, UWU AS
(
select id_inscripcion, periodo_academico, ROUND(IIF(sum(creditos_1) = 0, 0, sum(calificacion_1 * creditos_1) / sum(creditos_1)), 2) AS PPS, IIF(SUM(creditos_1) = 0, NULL, SUM(creditos_1)) AS creditos, id_estado_academico
  from OWO
  where 1=1
  --and rut = 19288329
  and cuenta_en_ppa_1 = 1 
  --AND calificacion IS NOT NULL
  group by id_inscripcion, periodo_academico, id_estado_academico
)
, uwu2 as(
select *, SUM(SUM(PPS)) OVER (partition by id_inscripcion ORDER BY id_inscripcion, periodo_academico) AS lewe ,
          SUM(SUM(PPS*creditos)) OVER (partition by id_inscripcion ORDER BY id_inscripcion, periodo_academico) AS acumulado, 
          SUM(SUM(creditos)) OVER (partition by id_inscripcion ORDER BY id_inscripcion, periodo_academico) AS creditos_acu
FROM UWU
GROUP BY id_inscripcion, periodo_academico, PPS, creditos,id_estado_academico
)
select id_inscripcion, periodo_academico, PPS, creditos , ROUND(acumulado/creditos_acu,2) as ppa, creditos_acu,id_estado_academico
from uwu2
ORDER BY id_inscripcion




