---
name: qa-producto-gold
description: Planifica, ejecuta y resume el QA de un producto de datos Gold en gold_dev siguiendo el formato de los notebooks de /Workspace/Productos_de_datos/QA Dev (checks QA-xx, scorecard por dimensión, reconciliación contra Silver). Úsala cuando el usuario pida "QA de <tabla>", "validar el producto" o cuando una tarea esté en estado QA DEV. Solo lee datos; entrega conteos y hallazgos, no filas.
---

# QA de un producto Gold

Los QA del equipo viven como notebooks `QA gold_dev.<esquema>.<tabla>` en
`/Workspace/Productos_de_datos/QA Dev/` (modelo: `QA gold_dev.academico.decretos`). Esta skill replica su estructura.
**No ejecutes nada que escriba**; consultas `SELECT` con el CLI (`-p DEFAULT`) y reporta agregados.

## Lecciones (leer antes y proponer después)
- **Antes de empezar:** lee [`LECCIONES.md`](LECCIONES.md); recoge errores que ya cometimos o falsos hallazgos que ya descartamos.
- **Al terminar:** si aprendiste algo nuevo y verificable, propónselo al usuario (regla, motivo con evidencia, fecha) y guárdalo
  **solo con su OK**. Sin datos personales. Detalle de las reglas en el propio archivo.

## Estructura del QA (como en los notebooks existentes)
1. **Portada**: tabla evaluada, tarea ClickUp y estado, clave primaria, última ejecución, **granularidad**
   (qué representa una fila), **qué SÍ entra** y **qué NO entra** (sale de la spec de la tarea).
2. **Checks**, numerados `QA-xx`:
   - Conteo total y esquema/tipos.
   - **Completitud**: campos obligatorios sin nulos (distinguir nulos esperados por diseño).
   - **Unicidad**: clave primaria (simple o compuesta) sin duplicados.
   - **Validez**: formato (RUT numérico, `dv ∈ {0-9,k}`), vocabularios controlados de cada campo categórico
     contra la spec (ojo con mayúsculas: p. ej. `PostDoctoral`), rangos de fechas (años absurdos, placeholders
     `2999-12-31`), valores fijos como `fuente_origen`.
   - **Consistencia**: relaciones entre columnas (`fecha_fin >= fecha_inicio`, vigencia vs fecha, id vs descripción).
   - **Integridad** de la huella del registro si el producto la trae.
   - **Reconciliación vs Silver**: desglose del paso Silver → Gold por cada filtro/dedup hasta dejar un residual
     explicado (< 0,1 % es tolerable). Lee los filtros del nodo SQL en `contexto/<carpeta>/<producto>.yaml.md`.
3. **Auxiliares**: nulos por columna, cardinalidad, duplicados.
4. **Hallazgos**: tabla con `#`, check, resultado y estado (✓ ok, ⚠️ revisar, ❌ falla, ℹ️ informativo).
5. **Score de calidad** por dimensión: Integridad, Precisión, Validez, Singularidad, Puntualidad. Los checks de fechas
   se topan en 75 si hay hallazgos; la frescura es 100 si la carga tiene menos de 5 días. Reutiliza la fórmula del
   notebook de referencia, no inventes otra.
6. **Hallazgos críticos** numerados, cada uno con la acción sugerida (validar con DDA, corregir en el pipeline).

## Norma de nombres que el QA debe verificar (CLAUDE.md)
- Esquema en singular, tablas en plural.
- RUT y DV con sufijo del dominio (`rut_estudiante`, `dv_academico`, `rut_funcionario`).
- Columnas de auditoría al final: `fuente_origen`, `fecha_creacion_origen`, `fecha_actualizacion_origen`,
  `fecha_creacion`, `fecha_actualizacion`.

## Cómo trabajar
1. Pide o localiza la tarea ClickUp (lectura) y extrae granularidad, reglas de entrada y vocabularios de la spec.
2. Si ya existe el notebook de QA del producto, **léelo y reutilízalo** (`databricks workspace export ... --format SOURCE`,
   sin outputs) en vez de reescribirlo. Si no, propone la lista de checks `QA-xx` antes de ejecutar y espera el OK.
3. Ejecuta los checks con `SELECT` agregados. Para producto nuevo vs legado usa la skill `contraste-tablas`.
4. Entrega: tabla de hallazgos, score por dimensión y hallazgos críticos. Los pendientes que no se resuelvan se
   registran en `planes/pendientes_e_incongruencias.md` (ítem `P-xx`).
5. Si el usuario quiere el QA como notebook, genera el código siguiendo la estructura de arriba y déjalo en un
   archivo local para que él lo suba o lo revise; no lo escribas en el workspace sin su OK.
