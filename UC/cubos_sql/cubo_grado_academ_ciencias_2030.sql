/****** Object:  View [dwi].[cubo_grado_academ_ciencias_2030]    Script Date: 11-11-2025 16:57:48 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO


CREATE VIEW [dwi].[cubo_grado_academ_ciencias_2030] AS 
WITH grado_academ_no_uc AS (
    SELECT 
        CAST(b.rut AS VARCHAR) AS rut,
        cu.nombres,
        cu.apellido_paterno,
        cu.apellido_materno,
        cu.email_uc,
        CASE
            WHEN a.id_tipo_grado_academico = -1 THEN NULL
            WHEN a.id_tipo_grado_academico = 3 THEN 'Licenciatura'
            WHEN a.id_tipo_grado_academico = 5 THEN 'Postítulo'
            WHEN a.id_tipo_grado_academico = 6 THEN 'Título Profesional'
            ELSE a.tipo_grado_academico
        END AS tipo_grado_academico,
        CASE
            WHEN a.area_especializacion = 'No Informado' THEN NULL
            ELSE REPLACE(a.area_especializacion, ';', '')
        END AS area_especializacion,
        CASE
            WHEN a.id_tipo_grado_academico = 4 THEN 
                CASE
                    WHEN a.area_especializacion IS NULL AND a.grado_academico IS NOT NULL THEN a.grado_academico
                    WHEN a.tipo_grado_academico = a.grado_academico AND a.area_especializacion IS NOT NULL THEN a.area_especializacion
                    WHEN a.tipo_grado_academico != a.grado_academico AND a.grado_academico IS NOT NULL THEN a.grado_academico
                    WHEN a.grado_academico IS NULL AND a.area_especializacion IS NOT NULL THEN a.area_especializacion
                    WHEN a.grado_academico IS NULL AND a.area_especializacion IS NULL THEN a.tipo_grado_academico
                END
            WHEN a.id_tipo_grado_academico = 1 THEN 
                CASE
                    WHEN a.tipo_grado_academico = a.grado_academico THEN REPLACE(a.area_especializacion, ';', '')
                    WHEN a.grado_academico = 'Filosofía' AND a.area_especializacion IS NULL THEN a.grado_academico
                    WHEN a.grado_academico = 'Filosofía' AND a.area_especializacion IS NOT NULL THEN REPLACE(a.area_especializacion, ';', '')
                    WHEN a.grado_academico IS NULL AND a.area_especializacion IS NOT NULL THEN REPLACE(a.area_especializacion, ';', '')
                    WHEN a.grado_academico IS NULL AND a.area_especializacion IS NULL THEN a.tipo_grado_academico
                    ELSE a.grado_academico
                END
            WHEN a.id_tipo_grado_academico = 3 THEN 
                CASE
                    WHEN a.grado_academico IS NULL AND a.area_especializacion IS NULL THEN a.tipo_grado_academico
                    WHEN a.grado_academico IS NULL OR a.grado_academico = 'No Informado' AND a.area_especializacion IS NOT NULL THEN a.area_especializacion
                    WHEN a.tipo_grado_academico != a.grado_academico AND a.grado_academico IS NOT NULL THEN a.grado_academico
                    WHEN a.tipo_grado_academico = a.grado_academico AND a.area_especializacion IS NOT NULL THEN a.area_especializacion
                END
            WHEN a.id_tipo_grado_academico = 2 THEN 
                CASE
                    WHEN a.tipo_grado_academico = a.grado_academico THEN a.area_especializacion
                    WHEN a.area_especializacion = '+' AND a.grado_academico IS NULL THEN a.tipo_grado_academico
                    WHEN a.grado_academico IS NULL AND a.area_especializacion IS NOT NULL AND a.area_especializacion != '+' THEN a.area_especializacion
                    WHEN a.tipo_grado_academico != a.grado_academico AND a.grado_academico IS NOT NULL THEN a.grado_academico
                    WHEN a.grado_academico IS NULL AND a.area_especializacion IS NULL THEN a.tipo_grado_academico
                END
            WHEN a.id_tipo_grado_academico = 6 THEN 
                CASE
                    WHEN a.grado_academico IS NOT NULL THEN a.grado_academico
                    ELSE a.area_especializacion
                END
        END AS nombre_grado_academico,
        a.ano_obtencion AS ano_obtenido,
        CASE
            WHEN a.institucion_grado = 'No Informado' THEN NULL
            ELSE a.institucion_grado
        END AS institucion_grado,
        dpa.nom_pais AS pais_institucion
    FROM 
        dwi.ft_grado_academico a
    INNER JOIN 
        dwi.dim_academico b ON a.rut = b.rut
    INNER JOIN 
        dwi.ft_persona cu ON b.rut = cu.rut
    INNER JOIN 
        dwi.dim_persona dp ON cu.rut = dp.rut
    LEFT JOIN 
        dwi.dim_paises dpa ON a.id_pais = dpa.id_pais
    WHERE 
        id_institucion <> 313 AND id_tipo_grado_academico NOT IN (5)
),
grado_academ_uc_1 AS (
    SELECT 
        CAST(b.rut AS VARCHAR) AS rut,
        cu.nombres,
        cu.apellido_paterno,
        cu.apellido_materno,
        cu.email_uc,
        CASE
            WHEN a.id_tipo_grado_academico = -1 THEN NULL
            WHEN a.id_tipo_grado_academico = 3 THEN 
                CASE 
                    WHEN grado_academico LIKE '%Bachiller%' THEN 4
                    ELSE 3
                END
            ELSE 6
        END AS id_tipo_grado_academico,
        CASE
            WHEN a.id_tipo_grado_academico = -1 THEN NULL
            WHEN a.id_tipo_grado_academico = 3 THEN 
                CASE 
                    WHEN grado_academico LIKE '%Bachiller%' THEN 'Bachiller'
                    ELSE 'Licenciatura'
                END
            WHEN a.id_tipo_grado_academico = 5 THEN 'Postítulo'
            WHEN a.id_tipo_grado_academico = 6 THEN 'Título Profesional'
            ELSE a.tipo_grado_academico
        END AS tipo_grado_academico,
        CASE
            WHEN a.area_especializacion = 'No Informado' THEN NULL
            ELSE a.area_especializacion
        END AS area_especializacion,
        CASE
            WHEN a.grado_academico IS NOT NULL THEN grado_academico
            ELSE 
                CASE
                    WHEN cu.id_sexo = 'F' THEN descriptor_femenino_grado
                    WHEN cu.id_sexo = 'M' THEN descriptor_masculino_grado
                    ELSE grado_academico
                END
        END AS grado_academico,
        a.ano_obtencion AS ano_obtenido,
        a.id_institucion,
        CASE
            WHEN a.institucion_grado = 'No Informado' THEN NULL
            ELSE a.institucion_grado
        END AS institucion_grado,
        dpa.nom_pais AS pais_institucion
    FROM 
        dwi.ft_grado_academico a
    INNER JOIN 
        dwi.dim_academico b ON a.rut = b.rut
    INNER JOIN 
        dwi.ft_persona cu ON b.rut = cu.rut
    INNER JOIN 
        dwi.dim_persona dp ON cu.rut = dp.rut
    LEFT JOIN 
        dwi.dim_paises dpa ON a.id_pais = dpa.id_pais
    WHERE 
        id_institucion = 313 AND id_tipo_grado_academico NOT IN (5)
), 
grado_academ_uc_2 AS (
    SELECT 
        rut,
        nombres,
        apellido_paterno,
        apellido_materno,
        email_uc,
        id_tipo_grado_academico,
        tipo_grado_academico,
        CASE
            WHEN grado_academico LIKE '%MenciÃ%' THEN 
                CASE
                    WHEN grado_academico LIKE '%Con%' THEN SUBSTRING(grado_academico, 0, CHARINDEX('Con', grado_academico) - 1)
                    ELSE SUBSTRING(grado_academico, 0, CHARINDEX('MenciÃ³n', grado_academico) - 1)
                END
            WHEN grado_academico LIKE '%Con Men%' THEN 
                CASE
                    WHEN grado_academico LIKE '%Con%' THEN SUBSTRING(grado_academico, 0, CHARINDEX('Con', grado_academico) - 1)
                    ELSE SUBSTRING(grado_academico, 0, CHARINDEX('MenciÃ³n', grado_academico) - 1)
                END
            ELSE grado_academico
        END AS grado_academico,
		area_especializacion,
        ano_obtenido,
        id_institucion,
        institucion_grado,
        pais_institucion
    FROM grado_academ_uc_1
),
grado_uc as (
SELECT DISTINCT 
    rut,
    nombres,
    apellido_paterno,
    apellido_materno,
    email_uc,
    CASE
        WHEN grado_academico = 'Bachiller En Filosofía' THEN 'Bachiller'
        WHEN grado_academico LIKE 'Licenc%' AND grado_academico NOT LIKE '%Teolog%' THEN 'Licenciatura'
        ELSE tipo_grado_academico
    END AS tipo_grado_academico,
	area_especializacion,
    grado_academico AS nombre_grado_academico,
    ano_obtenido,
    institucion_grado,
    pais_institucion
FROM grado_academ_uc_2
WHERE 
    rut IS NOT NULL
    AND grado_academico NOT LIKE 'Acad%'),
academicos as (
select rut from dwi.ft_decreto dct
LEFT JOIN dwi.dicc_unidad_academica ua
     ON   dct.id_unidad_academica = ua.cus_uni_aca_id
where dct.id_estado_solicitud_decreto = 4
and ua.id_unidad_academica in (1,8,19,20,27,31,32,37,258)
group by rut)
SELECT DISTINCT 
gac.*
FROM 
academicos aca
join 
grado_academ_no_uc gac
on aca.rut = gac.rut
WHERE 
    tipo_grado_academico IS NOT NULL
union 
SELECT DISTINCT 
guc.*
FROM 
academicos aca
join 
grado_uc guc
on aca.rut = guc.rut;



GO

