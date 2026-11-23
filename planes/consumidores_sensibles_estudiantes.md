# Consumidores sensibles de `estudiantes` (legado) y qué hacer al migrarlos

Guardado el 2026-11-11 para tenerlos presentes cuando se haga el cambio. Fuente: lineage de Unity Catalog
(últimos 120 días) y el SQL real de la vista en `sqlassets`. Los datos de `gold_prod` se usan solo como
referencia para saber qué hay y cómo se consume.

## 1. Vista `estudiantes_vigentes_matematicas`

**Por qué es sensible**
- Es una de las 2 vistas que ya tienen paso a producción (las demás aún no se han pedido). SQL en
  `/Workspace/Users/victor.araneda@uc.cl/sqlassets/resources/sql/estudiantes_vigentes_matematicas.sql`.
- En `gold_prod.views` la consumen: un **dashboard (DASHBOARD_V3)**, unas **210 ejecuciones de queries SQL**
  y un **job** en los últimos 120 días. Cambiar su salida afecta a personas, no solo a tablas.
- Expone datos personales de estudiantes (RUT, nombre, email, dirección, fecha de nacimiento).

**De qué lee**
- `gold_dev.estudiantes.general` y `gold_dev.estudiantes.master_data` (la versión de dev apunta a dev).

**Impacto del cambio de esquema (verificado con los metadatos)**
- `master_data`: **sin diferencias** de columnas entre `estudiantes` y `estudiante`.
- `general`: la única diferencia de nombre es `FLG_VIGENTE` → `flg_vigente`, que **no rompe** nada porque
  Databricks no distingue mayúsculas en nombres de columna. El otro cambio es de tipo: `creditos` pasa de
  STRING a DOUBLE.
- Por lo tanto basta cambiar `gold_dev.estudiantes.general` → `gold_dev.estudiante.general` y
  `gold_dev.estudiantes.master_data` → `gold_dev.estudiante.master_data` (2 referencias, 3 usos de `general`).
- **Efecto visible para el dashboard/queries:** la columna de salida `creditos` cambiaría de STRING a DOUBLE.
  Los acumulados (`creditos_aprobados`, `creditos_acumulados`) no cambian de tipo (son `SUM`).

**Impacto de la norma `rut_estudiante` (definida 2026-11-11)**
- Hoy `estudiante.general` y `estudiante.master_data` siguen con `rut` (y `dv` en `general`). Cuando pasen a
  `rut_estudiante` / `dv_estudiante`, esta vista **sí se rompe**: usa `rut` en `PARTITION BY`, en el
  `JOIN g.rut = m.rut` y en el `SELECT` (`g.rut`, `g.dv`).
- Entonces el cambio de la vista no son solo 2 referencias de esquema: hay que renombrar `rut` y `dv` en todos los
  usos. Para no cambiar la salida del dashboard, usar alias: `g.rut_estudiante AS rut`, `g.dv_estudiante AS dv`.
- Ver `pendientes_e_incongruencias.md` P-08.

**Indicaciones antes de tocarla**
1. Hacerlo **al final** del orden de migración, cuando `estudiante.general` y `estudiante.master_data` estén
   validadas.
2. Antes de repuntar, correr la vista con ambos orígenes y comparar con `EXCEPT` en ambos sentidos y conteos
   (sin traer filas al chat). Aceptar solo diferencias explicadas por frescura de datos.
3. Si se quiere evitar el cambio de tipo, castear `CAST(g.creditos AS STRING) AS creditos` en la vista.
4. Avisar a los dueños del dashboard y de las queries antes del paso a prod (cambio de tipo en `creditos`).
5. Pedir el paso a prod por el flujo normal (rama `dev`, commit detallado) y dejar copia del SQL anterior.

## 2. Cadena de jobs `estudiantes.*` (referencia)
- En prod corre a diario (121 ejecuciones en 120 días). `general` depende de casi todas las demás tablas;
  `estado_academico` depende de `persona`, `plan_de_estudios`, `plan_periodico`, `graduacion` y
  `periodos_academicos`.
- **Indicación:** mientras la migración no termine, no modificar ni renombrar tablas del esquema legado que
  alimenten esta cadena. Los cambios van en `estudiante` (nuevo) y se repuntan los productores al final.

## 3. Pendiente de revisar al final (acordado)
Consumidores en dev: `gobernanza.filtro_estudiante`, `comunidad.personas_fuente` (último evento 2026-10-13),
`security_prueba.estudiantes`, `bronze_dev.poc_test_oficial.estudiantes_persona` y las vistas `cubo_*` del
legado (`cubo_alumno_curso_nota_saga`, `cubo_cursos_cddoc`, `cubo_persona_pa`, `cubo_persona_ciencias_2030`,
`cubo_personas_ciencias_2030`, `cubo_cursos_dictados_*`).
