# Renombre del RUT · Tanda 1 (cambios exactos) — **APLICADA el 2026-11-16** (ver `bitacora.md` y P-08)

Fecha: 2026-11-11. Base: re-exportación de `Build` del mismo día (los notebooks de `estudiante` no cambiaron).
Parte de P-08 en `pendientes_e_incongruencias.md`. Nada de esto se ha editado ni ejecutado.

Alcance de la tanda 1: los productores de `estudiante` que construyen `rut` **desde silver** y que ninguna otra tabla del
esquema lee por `rut`. Solo cambia el **alias de salida**; no cambia ninguna fuente ni lógica.

## `Secciones`: el RUT es del docente → `rut_docente` (decidido 2026-11-11)
`gold_dev.estudiante.secciones.rut` **no es un estudiante**: el nodo hace `LEFT JOIN sirasgn … LEFT JOIN spriden ON
sirasgn.sirasgn_pidm = spriden.spriden_pidm`, es decir el RUT del **docente asignado a la sección** (la tabla no tiene
ninguna columna de estudiante). Se llamará **`rut_docente`**. No hay `dv` en esta tabla.
- Es una **excepción a la norma "sufijo del dominio"** (`rut_estudiante` en `estudiante`): el sufijo sigue el **rol de la
  persona** cuando no es la persona del producto. Conviene dejarlo escrito en `CLAUDE.md` (no se ha tocado).
- Si algún día se agrega el `dv` del docente, sería `dv_docente`.

## Cambios por notebook

### 1. `Build/Planes de Estudios - VDP` → nodo `Student study plan` (query, línea ~116)
```diff
-            substr(spriden.spriden_id,1, length(spriden.spriden_id)-1) as rut,
+            substr(spriden.spriden_id,1, length(spriden.spriden_id)-1) as rut_estudiante,
```
Salida: `gold_dev.estudiante.planes_estudios` (`rut` → `rut_estudiante`). Persona = estudiante (plan de estudios del alumno).
Lecturas dentro del esquema: `Estado Academico` y `Planes Periodicos` leen esta tabla y **no usan `rut`** de ella.

### 2. `Build/Graduaciones - VDP` → nodo de la consulta principal (línea ~148)
```diff
-      substr(distinct_graduated.spriden_id,1, length(distinct_graduated.spriden_id)-1) as rut,
+      substr(distinct_graduated.spriden_id,1, length(distinct_graduated.spriden_id)-1) as rut_estudiante,
```
Salida: `gold_dev.estudiante.graduaciones`. Persona = estudiante graduado. `Estado Academico` la lee y no usa `rut`.

### 3. `Build/Notas - VDP` → nodo de la consulta principal (línea ~106)
```diff
-    substr(COALESCE(spriden_1.spriden_id, spriden_2.spriden_id),1, length(COALESCE(spriden_1.spriden_id, spriden_2.spriden_id))-1) AS rut,
+    substr(COALESCE(spriden_1.spriden_id, spriden_2.spriden_id),1, length(COALESCE(spriden_1.spriden_id, spriden_2.spriden_id))-1) AS rut_estudiante,
```
Salida: `gold_dev.estudiante.notas`. Persona = estudiante (la nota es del alumno). Leen esta tabla `transferencias_internas` y
`Gold: estudiantes.secciones_registradas`; ninguno usa `notas.rut`.

### 4. `Build/Estudiantes en Intercambio - VDP` → nodo `construccion_tabla` (línea ~167)
```diff
-        student.rut AS rut,
+        student.rut AS rut_estudiante,
```
(`student.rut` es el alias interno de `person.rut_estudiante` en el `INNER JOIN` de las líneas ~205-233; no hace falta tocarlo.
Si se prefiere dejarlo limpio, cambiar también `SELECT DISTINCT person.rut_estudiante AS rut` → `… AS rut_estudiante`, el `ON
person.rut_estudiante = student.rut` → `student.rut_estudiante` y `student.rut AS rut_estudiante` → `student.rut_estudiante`.)
Salida: `gold_dev.estudiante.estudiantes_en_intercambio`. Nadie del esquema la lee por `rut`.

### 5. `Build/Secciones - VDP` → nodo de la consulta principal (línea ~755)
```diff
-       substr(spriden.spriden_id,1, length(spriden.spriden_id)-1) as rut,
+       substr(spriden.spriden_id,1, length(spriden.spriden_id)-1) as rut_docente,
```
Salida: `gold_dev.estudiante.secciones` (`rut` → `rut_docente`). Quienes la leen dentro del esquema (`transferencias_internas` y
`Gold: estudiantes.secciones_registradas`) **no usan `secciones.rut`** (verificado en su código). Pendiente: confirmar que
ninguna vista o notebook fuera de `estudiante` use `secciones.rut` (ver punto 2 de "Antes de ejecutar").

## Antes de ejecutar (para tu OK)
1. **Re-ejecutar el VDP escribe la tabla en `gold_dev`** (`write_mode: overwrite`). Es una escritura en dev, pero con **cambio
   de esquema**: Delta rechaza un `overwrite` con columnas distintas si no se permite cambiar el esquema. Probar primero con
   `planes_estudios` (la más pequeña). Si falla, la alternativa es borrar y recrear la tabla (DDL, requiere tu OK), o
   `ALTER TABLE … RENAME COLUMN`, que solo funciona si la tabla tiene column mapping (verificar con
   `SHOW TBLPROPERTIES gold_dev.estudiante.<tabla>`).
2. **Quién lee estas tablas fuera de los VDP de `estudiante`:** el linaje de 120 días muestra lecturas desde notebooks
   (`notas` 27, `secciones` 26, `planes_estudios` 20, `graduaciones` 9, `estudiantes_en_intercambio` 1) y algunas consultas del
   2026-11-11, **sin destino identificado**. Antes de aplicar, ubicar esos notebooks/consultas (ver el `entity_id` en
   `system.access.table_lineage`) y confirmar que ninguno lee la columna `rut` de estas tablas.
3. Los cubos del legado (`cubo_*`) leen `gold_dev.estudiantes.*` y no se ven afectados por esta tanda.

## Validación después de cada tabla (solo conteos y nombres)
```sql
-- 1) El nombre nuevo existe y el viejo no
SELECT column_name FROM system.information_schema.columns
WHERE table_catalog='gold_dev' AND table_schema='estudiante' AND table_name='<tabla>'
  AND column_name IN ('rut','rut_estudiante');          -- esperado: solo rut_estudiante

-- 2) El contenido no cambió: misma cantidad de filas y mismos RUT (comparar con la versión anterior de Delta)
DESCRIBE HISTORY gold_dev.estudiante.<tabla>;           -- anotar la versión previa (N-1)
SELECT
  (SELECT count(*) FROM gold_dev.estudiante.<tabla>)                          AS filas_nuevo,
  (SELECT count(*) FROM gold_dev.estudiante.<tabla> VERSION AS OF <N-1>)      AS filas_previo,
  (SELECT count(*) FROM (SELECT rut_estudiante FROM gold_dev.estudiante.<tabla>      -- en `secciones`: rut_docente
                         EXCEPT SELECT rut FROM gold_dev.estudiante.<tabla> VERSION AS OF <N-1>)) AS rut_solo_nuevo,
  (SELECT count(*) FROM (SELECT rut FROM gold_dev.estudiante.<tabla> VERSION AS OF <N-1>
                         EXCEPT SELECT rut_estudiante FROM gold_dev.estudiante.<tabla>)) AS rut_solo_previo;  -- idem
-- esperado: filas casi iguales (la fuente puede haber cambiado entre ejecuciones) y diferencias de RUT ≈ 0
```
(Los tipos no cambian: `rut_estudiante` sigue siendo STRING.)

## Orden dentro de la tanda
`planes_estudios` → `graduaciones` → `notas` → `estudiantes_en_intercambio` → `secciones` (`rut_docente`).
Tras cada una, correr la validación y recién entonces seguir. La tanda 2 (`planes_periodicos`) solo requiere **re-ejecutar** el
notebook, que ya trae `rut_estudiante`.

## Revisión previa a ejecutar (2026-11-16, solo lectura)
- **Estado:** las 5 tablas siguen con `rut` (dev); ningún notebook de `Build` de la tanda cambió su SQL desde el 11-11. Versiones Delta actuales:
  `planes_estudios` v5, `graduaciones` v1, `notas` v3 (corrida del 11-11 02:45), `estudiantes_en_intercambio` v0, `secciones` v0.
- **Column mapping:** las 5 tablas tienen `delta.columnMapping.mode = id`, así que `ALTER TABLE … RENAME COLUMN` es una alternativa (solo metadatos,
  sin reescribir datos). Se prefiere editar el VDP y re-ejecutarlo, porque deja el notebook y la tabla consistentes y es lo que ya funcionó en P-04.
- **Discrepancia de lectores (resuelta):** `transferencias_internas` y `Gold: estudiantes.secciones_registradas` **no usan `secciones.rut` ni `notas.rut` por
  nombre**. `transferencias_internas` hace `SELECT * FROM notas` en una subconsulta (por eso el linaje marca la lectura de `rut`), pero sus columnas de salida
  son explícitas; `secciones_registradas` usa columnas explícitas (`section.id_curso`, `numero_seccion`...). Renombrar no los rompe.
- **Usos de `rut` en los 9 notebooks relacionados (código actual):** los 5 productores solo definen su alias (`as rut`); `Planes Periodicos` ya dice `rut_estudiante`;
  `Estado Academico` lee `person.rut`/`person.dv` de `personas`, que ya no existen (**fallaría al re-ejecutarlo**, va en otra tanda); `Estudiantes en Intercambio`
  usa `person.rut_estudiante` internamente (ya correcto). Ninguno de los 9 lee `rut` de las 5 tablas de esta tanda.
- **5 ids del linaje sin resolver** (3120514110161092, 3740919695621456, 3740919695621443, 3740919695621424, 3740919695621450): no están en `Productos_de_datos`,
  `Migración`, `Shared` ni en tu carpeta (165 carpetas). Sus ids caen en el mismo rango que los VDP de `Build` y sus lecturas son del 10-15 y 11-03:
  **hipótesis** (no comprobada): son versiones anteriores de esos mismos VDP, reemplazadas al reimportarlos. Las carpetas de otros usuarios solo se ven en parte
  (la de koportuso tiene un Git folder `designer_data`).
- **Plan de ejecución por tabla (con OK):** respaldar el notebook → editar el alias (2 reemplazos: cabecera y código generado) → importar conservando el tipo
  `DESIGNER_FILE` → anotar la versión Delta N → re-ejecutar (job puntual serverless) → validar columnas, filas y RUT contra la versión N (viaje en el tiempo) →
  registrar. Se detiene ante cualquier diferencia no explicada.