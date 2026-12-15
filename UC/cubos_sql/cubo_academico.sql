/****** Object:  View [dwi].[cubo_academico]    Script Date: 11-11-2025 16:40:11 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE VIEW [dwi].[cubo_academico] AS
WITH GradosOrdenados AS (
    SELECT 
        p.rut AS "rut",
        p.cod_pers AS "cod_pers",
        d.descripcion_categoria_decreto AS "categoria_decreto",
        d.unidad_principal AS "unidad_academica",
        d.unidad_secundaria AS "unidad_secundaria",
        'Sin informacion' AS "linea_de_investigación",
        c.horas_de_trabajo AS "horas_de_contrato",
        p.pais_origen AS "nacionalidad",
        g.tipo_grado_academico AS "grado_mas_alto",
        p.sexo,
        d.planta_academica AS "tipo_planta_academica",
        p.fecha_nacimiento AS "fecha_de_nacimiento",
        DENSE_RANK() OVER (PARTITION BY p.rut ORDER BY g.tipo_grado_academico) AS grado_ranking 
    FROM 
        dwi.cubo_persona_pa AS p
    JOIN 
        dwi.cubo_contrato_pa AS c ON p.rut = c.rut
    JOIN 
        dwi.cubo_decreto_pa AS d ON d.rut = c.rut
    LEFT JOIN 
        dwi.ft_grado_academico g ON g.rut = d.rut
    WHERE fecha_fin > GETDATE() and c.termino_contrato > GETDATE()
),
FiltradoDuplicados AS (
    SELECT 
        rut,
        cod_pers,
        categoria_decreto,
        unidad_academica,
        unidad_secundaria,
        linea_de_investigación,
        horas_de_contrato,
        nacionalidad,
        grado_mas_alto,
        sexo,
        tipo_planta_academica,
        fecha_de_nacimiento,
        grado_ranking,
        ROW_NUMBER() OVER (PARTITION BY 
            rut, cod_pers, categoria_decreto, unidad_academica, unidad_secundaria, 
            linea_de_investigación, horas_de_contrato, nacionalidad, grado_mas_alto, 
            sexo, tipo_planta_academica, fecha_de_nacimiento, grado_ranking
        ORDER BY rut) AS row_num
    FROM GradosOrdenados
)
SELECT 
    rut,
    cod_pers,
    categoria_decreto,
    unidad_academica,
    unidad_secundaria,
    linea_de_investigación,
    horas_de_contrato,
    nacionalidad,
    grado_mas_alto,
    sexo,
    tipo_planta_academica,
    fecha_de_nacimiento
FROM FiltradoDuplicados
WHERE grado_ranking = 1 AND row_num = 1;
GO

