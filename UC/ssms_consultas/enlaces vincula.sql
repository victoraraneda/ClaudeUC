SELECT * FROM [VRI_DTD_PROYECTOS].[Adjudicados]
SELECT * FROM [VRI_DTD_PROYECTOS].[Convocatorias]
SELECT * FROM [VRI_DTD_PROYECTOS].[Organizaciones]

SELECT * FROM [VRI_DTD_PROYECTOS].[Postulaciones]


SELECT DISTINCT REPLACE(Estamento,'Académico(a)','Academico' ) FROM [VRI_DTD_PROYECTOS].[Personas]

'Funcionario(a) VRI', 'Academico'




select distinct SUBSTRING(Estamento,3,LEN(Estamento)-4)
FROM [VRI_DTD_PROYECTOS].[Personas]

SELECT DISTINCT CASE
                    WHEN Estamento LIKE '%,%' THEN SUBSTRING(Estamento,2,LEN(Estamento)-2)
					REPLACE(Estamento,'Académico(a)','Academico' ) FROM [VRI_DTD_PROYECTOS].[Personas]



select distinct [dc.information.autoruc],[dc.information.autoruc[]]]
from SIPA.EXPORT_SIPA


select top 10 *
from dwi.cubo_academico

select top 10 *
from dwi.cubo_academico_sipa
