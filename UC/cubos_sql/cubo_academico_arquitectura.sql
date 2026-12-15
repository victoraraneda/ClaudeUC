/****** Object:  View [dwi].[cubo_academico_arquitectura]    Script Date: 11-11-2025 16:41:23 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE view [dwi].[cubo_academico_arquitectura] as
WITH CTE_academicos_nacional AS (
    SELECT 
        b.rut,
        c.nombres,
        c.apellido_paterno,
        c.apellido_materno,
        b.fecha_nacimiento,
        c.email_uc,
        b.telefono,
        b.sexo,
        cc.estamento,
        cc.tipo_contrato,
        cc.horas_de_trabajo,
        cc.inicio_contrato,
        cc.termino_contrato,
        c.id_unidad_academica,
        c.descripcion_unidad AS unidad_academica,
        a.fecha_inicio AS fecha_inicio_decreto,
        a.fecha_fin AS fecha_fin_decreto,
        a.numero_decreto,
        CASE 
            WHEN a.fecha_fin > GETDATE() THEN 'True'
            ELSE 'False'
        END AS vigencia_decreto,
        a.descripcion_categoria_decreto AS categoria_academica,
        a.planta_academica,
        ROW_NUMBER() OVER (
            PARTITION BY b.rut
            ORDER BY a.fecha_fin DESC
        ) AS row_num
    FROM dwi.cubo_proyectos_nacionales_arquitectura pna
    JOIN dwi.cubo_persona_pa b ON pna.rut = b.rut
    JOIN dwi.cubo_academico_ c ON b.cod_pers = c.cod_pers
    JOIN dwi.cubo_contrato_pa cc ON cc.cod_pers = c.cod_pers
    JOIN dwi.cubo_decreto_pa a ON a.rut = b.rut
    WHERE c.id_unidad_academica != 2 
      AND a.unidad_principal != 'Escuela de Arquitectura'
      AND YEAR(a.fecha_fin) >= 2011 
      AND YEAR(cc.termino_contrato) >= 2011
),
CTE_academicos_internos AS (
    SELECT 
        b.rut,
        c.nombres,
        c.apellido_paterno,
        c.apellido_materno,
        b.fecha_nacimiento,
        c.email_uc,
        b.telefono,
        b.sexo,
        cc.estamento,
        cc.tipo_contrato,
        cc.horas_de_trabajo,
        cc.inicio_contrato,
        cc.termino_contrato,
        c.id_unidad_academica,
        c.descripcion_unidad AS unidad_academica,
        a.fecha_inicio AS fecha_inicio_decreto,
        a.fecha_fin AS fecha_fin_decreto,
        a.numero_decreto,
        CASE 
            WHEN a.fecha_fin > GETDATE() THEN 'True'
            ELSE 'False'
        END AS vigencia_decreto,
        a.descripcion_categoria_decreto AS categoria_academica,
        a.planta_academica,
        ROW_NUMBER() OVER (
            PARTITION BY b.rut
            ORDER BY a.fecha_fin DESC
        ) AS row_num
    FROM dwi.cubo_proyectos_internos_arquitectura pna
    JOIN dwi.cubo_persona_pa b ON pna.rut = b.rut
    JOIN dwi.cubo_academico_ c ON b.cod_pers = c.cod_pers
    JOIN dwi.cubo_contrato_pa cc ON cc.cod_pers = c.cod_pers
    JOIN dwi.cubo_decreto_pa a ON a.rut = b.rut
    WHERE c.id_unidad_academica != 2 
      AND a.unidad_principal != 'Escuela de Arquitectura'
      AND YEAR(a.fecha_fin) >= 2011 
      AND YEAR(cc.termino_contrato) >= 2011
	  and a.unidad_principal = c.descripcion_unidad
),
CTE_academicos_internacional AS (
    SELECT 
        b.rut,
        c.nombres,
        c.apellido_paterno,
        c.apellido_materno,
        b.fecha_nacimiento,
        c.email_uc,
        b.telefono,
        b.sexo,
        cc.estamento,
        cc.tipo_contrato,
        cc.horas_de_trabajo,
        cc.inicio_contrato,
        cc.termino_contrato,
        c.id_unidad_academica,
        c.descripcion_unidad AS unidad_academica,
        a.fecha_inicio AS fecha_inicio_decreto,
        a.fecha_fin AS fecha_fin_decreto,
        a.numero_decreto,
        CASE 
            WHEN a.fecha_fin > GETDATE() THEN 'True'
            ELSE 'False'
        END AS vigencia_decreto,
        a.descripcion_categoria_decreto AS categoria_academica,
        a.planta_academica,
        ROW_NUMBER() OVER (
            PARTITION BY b.rut
            ORDER BY a.fecha_fin DESC
        ) AS row_num
    FROM dwi.cubo_proyectos_internacionales_arquitectura pna
    JOIN dwi.cubo_persona_pa b ON pna.rut = b.rut
    JOIN dwi.cubo_academico_ c ON b.cod_pers = c.cod_pers
    JOIN dwi.cubo_contrato_pa cc ON cc.cod_pers = c.cod_pers
    JOIN dwi.cubo_decreto_pa a ON a.rut = b.rut
    WHERE c.id_unidad_academica != 2 
      AND a.unidad_principal != 'Escuela de Arquitectura'
      AND YEAR(a.fecha_fin) >= 2011 
      AND YEAR(cc.termino_contrato) >= 2011
	  and a.unidad_principal = c.descripcion_unidad
),CTE_preprocesado_decreto AS (
    SELECT 
        rut,
        YEAR(fecha_inicio) AS fecha_inicio_year,
        YEAR(fecha_fin) AS fecha_fin_year,
        fecha_inicio,
        fecha_fin,
        numero_decreto,
        descripcion_categoria_decreto,
        planta_academica,
        unidad_principal
    FROM dwi.cubo_decreto_pa
),
CTE_publicaciones_filtradas AS (
    SELECT DISTINCT 
        rut_vinculado,
        TRY_CAST(LEFT("dc.date.issued", 4) AS INT) AS issued_year
    FROM dwi.cubo_publicaciones_arquitectura
    WHERE LEFT("dc.date.issued", 4) LIKE '[0-9][0-9][0-9][0-9]'
),
CTE_publicaciones_arquitectura AS (
    SELECT 
        b.rut,
        c.nombres,
        c.apellido_paterno,
        c.apellido_materno,
        b.fecha_nacimiento,
        c.email_uc,
        b.telefono,
        b.sexo,
        cc.estamento,
        cc.tipo_contrato,
        cc.horas_de_trabajo,
        cc.inicio_contrato,
        cc.termino_contrato,
        c.id_unidad_academica,
        c.descripcion_unidad AS unidad_academica,
        d.fecha_inicio AS fecha_inicio_decreto,
        d.fecha_fin AS fecha_fin_decreto,
        d.numero_decreto,
        CASE 
            WHEN d.fecha_fin > GETDATE() THEN 'True'
            ELSE 'False'
        END AS vigencia_decreto,
        d.descripcion_categoria_decreto AS categoria_academica,
        d.planta_academica,
        ROW_NUMBER() OVER (
            PARTITION BY b.rut
            ORDER BY 
                CASE 
                    WHEN p.issued_year BETWEEN d.fecha_inicio_year AND d.fecha_fin_year THEN 1
                    ELSE 2
                END, -- Prioridad por fechas
                d.fecha_fin DESC -- Fecha más reciente
        ) AS row_num
    FROM CTE_publicaciones_filtradas p
    JOIN dwi.cubo_persona_pa b ON p.rut_vinculado = b.rut
    JOIN dwi.cubo_academico_ c ON b.cod_pers = c.cod_pers
    JOIN dwi.cubo_contrato_pa cc ON cc.cod_pers = c.cod_pers
    JOIN CTE_preprocesado_decreto d ON d.rut = b.rut
    WHERE 
        (
            -- Validación basada solo en fechas
            p.issued_year BETWEEN d.fecha_inicio_year AND d.fecha_fin_year
            OR
            (d.fecha_fin_year >= 2011 AND YEAR(cc.termino_contrato) >= 2011)
        )
       -- AND d.unidad_principal != 'Escuela de Arquitectura'
        AND d.unidad_principal = c.descripcion_unidad
),
ContratoReciente AS (
    SELECT 
        cod_pers,
        estamento,
        tipo_contrato,
        horas_de_trabajo,
        inicio_contrato,
        termino_contrato,
        ROW_NUMBER() OVER (PARTITION BY cod_pers ORDER BY termino_contrato DESC) AS rn
    FROM 
        dwi.cubo_contrato_pa
) SELECT DISTINCT
    a.rut,
    b.nombres,
    b.apellido_paterno,
    b.apellido_materno,
    c.fecha_nacimiento,
    b.email_uc,
    c.telefono,
    c.sexo,
    cr.estamento,
    cr.tipo_contrato,
    cr.horas_de_trabajo,
    cr.inicio_contrato,
    cr.termino_contrato,
    b.id_unidad_academica,
    a.unidad_principal AS unidad_academica,
    a.fecha_inicio AS fecha_inicio_decreto,
    a.fecha_fin AS fecha_fin_decreto,
    a.numero_decreto,
    CASE 
        WHEN a.fecha_fin > GETDATE() THEN 'True'
        ELSE 'False'
    END AS vigencia_decreto,
    a.descripcion_categoria_decreto AS categoria_academica,
    a.planta_academica
FROM 
    dwi.cubo_decreto_pa a 
INNER JOIN 
    dwi.cubo_persona_pa c ON a.rut = c.rut
INNER JOIN 
    dwi.cubo_academico_ b ON c.cod_pers = b.cod_pers
INNER JOIN 
    ContratoReciente cr ON cr.cod_pers = b.cod_pers AND cr.rn = 1
WHERE 
    YEAR(a.fecha_fin) >= 2011 
    AND YEAR(cr.termino_contrato) >= 2011
    AND a.unidad_principal IN ('Escuela de Arquitectura') 
    AND b.id_unidad_academica = 2

UNION

SELECT 
    rut,
    nombres,
    apellido_paterno,
    apellido_materno,
    fecha_nacimiento,
    email_uc,
    telefono,
    sexo,
    estamento,
    tipo_contrato,
    horas_de_trabajo,
    inicio_contrato,
    termino_contrato,
    id_unidad_academica,
    unidad_academica,
    fecha_inicio_decreto,
    fecha_fin_decreto,
    numero_decreto,
    vigencia_decreto,
    categoria_academica,
    planta_academica
FROM CTE_academicos_nacional
WHERE row_num = 1

UNION

SELECT 
    rut,
    nombres,
    apellido_paterno,
    apellido_materno,
    fecha_nacimiento,
    email_uc,
    telefono,
    sexo,
    estamento,
    tipo_contrato,
    horas_de_trabajo,
    inicio_contrato,
    termino_contrato,
    id_unidad_academica,
    unidad_academica,
    fecha_inicio_decreto,
    fecha_fin_decreto,
    numero_decreto,
    vigencia_decreto,
    categoria_academica,
    planta_academica
FROM CTE_academicos_internos
WHERE row_num = 1

UNION

SELECT 
    rut,
    nombres,
    apellido_paterno,
    apellido_materno,
    fecha_nacimiento,
    email_uc,
    telefono,
    sexo,
    estamento,
    tipo_contrato,
    horas_de_trabajo,
    inicio_contrato,
    termino_contrato,
    id_unidad_academica,
    unidad_academica,
    fecha_inicio_decreto,
    fecha_fin_decreto,
    numero_decreto,
    vigencia_decreto,
    categoria_academica,
    planta_academica
FROM CTE_academicos_internacional
WHERE row_num = 1

union -- union de publicaciones arquitectura

SELECT
    rut,
    nombres,
    apellido_paterno,
    apellido_materno,
    fecha_nacimiento,
    email_uc,
    telefono,
    sexo,
    estamento,
    tipo_contrato,
    horas_de_trabajo,
    inicio_contrato,
    termino_contrato,
    id_unidad_academica,
    unidad_academica,
    fecha_inicio_decreto,
    fecha_fin_decreto,
    numero_decreto,
    vigencia_decreto,
    categoria_academica,
    planta_academica
FROM CTE_publicaciones_arquitectura
WHERE row_num = 1;
GO

