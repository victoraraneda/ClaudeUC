SELECT distinct  [dc.description.uri], [dc.description.uri[]]]
FROM SIPA.EXPORT_SIPA

SELECT distinct [dc.subject], [dc.subject[]]]--, [dc.subject[es_ES]]]
FROM SIPA.EXPORT_SIPA

SELECT distinct [dc.date.available], [dc.date.available[]]]
FROM SIPA.EXPORT_SIPA

select *
from dwi.dim_publicaciones


SELECT distinct  CASE 
                     WHEN [dc.description.uri] IS NULL THEN [dc.description.uri[]]]
					 ELSE [dc.description.uri]
			     END AS uwu
FROM SIPA.EXPORT_SIPA



SELECT distinct  CASE 
                     WHEN [dc.subject] IS NULL THEN [dc.subject[]]]
					 ELSE [dc.subject]
			     END AS uwu
FROM SIPA.EXPORT_SIPA


SELECT distinct  CASE 
                     WHEN [dc.date.available] IS NULL THEN [dc.date.available[]]]
					 ELSE [dc.date.available]
			     END AS uwu
FROM SIPA.EXPORT_SIPA

SELECT *
FROM dwi.cubo_persona_vincula_
WHERE rut = 10862215