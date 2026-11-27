-- Verificación de autores en silver_dev.dtd__patentes.registros_ddaa (2026-11-27)
-- Todas las consultas son SELECT (solo lectura) y están pensadas para correrlas TÚ en Databricks SQL:
-- las listas con nombres o RUT no deben pasar por el chat. Las cifras de arriba salieron de estas mismas definiciones.
--
-- Qué es cada grupo (verificado): todas son listas JSON de ids de silver_dev.dtd__patentes.personas (ids "rec…").
--   Grupo 1 = autor_principal (siempre 1 id) + autor_a_2 … autor_a_18.   Grupo 2 = autores_internos.
-- Persona UC (definición usada): existe en `personas`, tiene RUT y NO es "solo Persona Externa".

-- ============================================================================================
-- BASE común (pégala delante de cada consulta de abajo)
-- ============================================================================================
WITH r AS (SELECT * FROM silver_dev.dtd__patentes.registros_ddaa),
g1raw AS (
  SELECT id AS reg, id_interno,
         stack(18, 'autor_principal', autor_principal, 'autor_a_2', autor_a_2, 'autor_a_3', autor_a_3, 'autor_a_4', autor_a_4,
                   'autor_a_5', autor_a_5, 'autor_a_6', autor_a_6, 'autor_a_7', autor_a_7, 'autor_a_8', autor_a_8,
                   'autor_a_9', autor_a_9, 'autor_a_10', autor_a_10, 'autor_a_11', autor_a_11, 'autor_a_12', autor_a_12,
                   'autor_a_13', autor_a_13, 'autor_a_14', autor_a_14, 'autor_a_15', autor_a_15, 'autor_a_16', autor_a_16,
                   'autor_a_17', autor_a_17, 'autor_a_18', autor_a_18) AS (col, val)
  FROM r),
g1 AS (SELECT reg, id_interno, col, e AS pid FROM g1raw LATERAL VIEW explode(from_json(val, 'ARRAY<STRING>')) t AS e WHERE val IS NOT NULL),
g2 AS (SELECT id AS reg, id_interno, 'autores_internos' AS col, e AS pid FROM r LATERAL VIEW explode(from_json(autores_internos, 'ARRAY<STRING>')) t AS e WHERE autores_internos IS NOT NULL),
pg1 AS (SELECT DISTINCT reg, id_interno, pid FROM g1),
pg2 AS (SELECT DISTINCT reg, id_interno, pid FROM g2),
pp  AS (SELECT id, rut, nombres, apellidos, estamento FROM silver_dev.dtd__patentes.personas)

-- ============================================================================================
-- 1) CUÁLES del Grupo 1 no son personas UC (179 personas, 299 pares registro-persona)
--    clase: no existe en personas / solo Persona Externa.  Trae nombre, RUT y en cuántos registros aparece.
-- ============================================================================================
SELECT CASE WHEN p.id IS NULL THEN 'no existe en personas' ELSE 'solo Persona Externa' END AS motivo,
       a.pid AS persona_id, p.nombres, p.apellidos, p.rut,
       count(DISTINCT a.reg) AS registros
FROM pg1 a LEFT JOIN pp p ON p.id = a.pid
WHERE p.id IS NULL OR p.estamento = '["Persona Externa"]'
GROUP BY 1, 2, 3, 4, 5
ORDER BY motivo, registros DESC;

-- ============================================================================================
-- 2) Duplicados dentro del Grupo 1 (4 pares en 2 registros: la misma persona en dos columnas autor_a_k)
-- ============================================================================================
SELECT reg, id_interno, pid AS persona_id, count(*) AS veces, concat_ws(', ', collect_list(col)) AS columnas
FROM g1 GROUP BY reg, id_interno, pid HAVING count(*) > 1;

-- ============================================================================================
-- 3) Personas que están en un grupo y no en el otro (solo ids; une con `pp` si quieres nombres)
--    3a: solo Grupo 1 (847 pares)   3b: solo Grupo 2 (127 pares)
-- ============================================================================================
SELECT 'solo Grupo 1' AS donde, a.reg, a.id_interno, a.pid AS persona_id FROM pg1 a LEFT ANTI JOIN pg2 b USING (reg, pid)
UNION ALL
SELECT 'solo Grupo 2', a.reg, a.id_interno, a.pid FROM pg2 a LEFT ANTI JOIN pg1 b USING (reg, pid);

-- ============================================================================================
-- 4) autor_principal que NO está en autores_internos del mismo registro (131 de 569)
-- ============================================================================================
SELECT a.reg, a.id_interno, a.pid AS persona_id
FROM (SELECT DISTINCT reg, id_interno, pid FROM g1 WHERE col = 'autor_principal') a
LEFT ANTI JOIN pg2 b USING (reg, pid);

-- ============================================================================================
-- 5) REGLA PROPUESTA para el producto academico.derechos_autor (NO aplicada a ningún VDP)
--    Una fila por (registro, RUT) sobre la UNIÓN de Grupo 1 y Grupo 2. Personas incluidas:
--      - con RUT y estamento UC claro (académico, estudiante, funcionario...), estén en el grupo que estén; y
--      - con RUT y estamento vacío o "Sin información" (zona gris) SOLO si ya están en autores_internos (decisión del usuario, 2026-11-27).
--    Nunca entran las personas "solo Persona Externa" ni las que no existen en `personas` o no tienen RUT.
--    Reemplaza el JOIN `ARRAY_CONTAINS(FROM_JSON(r.autores_internos...), p.id)` del nodo `derechos_autor`.
-- ============================================================================================
-- (reutiliza las CTE g1raw, g1, g2, pg1, pg2, pp de la BASE; en el VDP los orígenes se llaman `registros_ddaa` y `personas`)
, autores AS (
    SELECT reg, pid, max(en_g2) AS en_g2
    FROM (SELECT reg, pid, 0 AS en_g2 FROM pg1 UNION ALL SELECT reg, pid, 1 AS en_g2 FROM pg2)
    GROUP BY reg, pid)
SELECT DISTINCT
    CONCAT(r.id_interno, '-', REPLACE(SPLIT(p.rut, '-')[0], '.', '')) AS llave_derecho_autor,
    CAST(r.id_interno AS STRING) AS id_interno_derecho_autor,
    CAST(REPLACE(SPLIT(p.rut, '-')[0], '.', '') AS BIGINT) AS rut_academico,
    CAST(REPLACE(SPLIT(p.rut, '-')[1], '.', '') AS STRING) AS dv_academico
FROM r
JOIN autores a ON a.reg = r.id
JOIN pp p ON p.id = a.pid
WHERE p.rut IS NOT NULL
  AND (p.estamento IS NULL OR p.estamento <> '["Persona Externa"]')
  AND ((p.estamento IS NOT NULL AND p.estamento NOT LIKE '%Sin Informaci%') OR a.en_g2 = 1);
