---
name: documentar-producto-uc
description: Documenta un producto Gold en Unity Catalog (COMMENT de tabla y columnas, tags de gobierno) a partir de la especificación de su tarea ClickUp y del objeto construido en gold_dev, siguiendo el Manual de Documentación UC v0.2 del DDC. Úsala cuando el usuario diga "documentar en UC", "llenar el Unity Catalog", "comentarios y tags de la tabla", cuando una tarea esté en la etapa doc o tenga el tag sin_doc. Genera CSV y SQL para revisión; no ejecuta DDL sin OK.
---

# Documentar un producto en Unity Catalog

Referencia: `referencia_manual_uc_v02.md` (en esta carpeta). Principio central del manual: **las definiciones se
construyen, no se redactan**. No inventes definiciones de productos Gold: salen de la especificación acordada en la
tarea ClickUp. Si algo falta, repórtalo como brecha; no lo rellenes con texto plausible.

## Estado real del entorno (verificado 2026-11-11, ver P-15 a P-17)
- **Decisiones de Victor (2026-11-11, ver P-15/P-17):** el registro del manual se guardará como tablas en
  **`gold_dev`** (`gold_dev.gobernanza.productos` y `.columnas`, append-only; DDL borrador en
  `planes/ddl_registro_documentacion.sql`, **aún no creadas**). Los CSV oficiales **los genera el Coordinador** de
  Gobierno de Datos. La carga al registro se hace con el producto terminado; para pruebas, desde la etapa `doc`.
  Nombres de tag oficiales: `data_steward_producto` y `data_steward_origen` (no los del manual). Los tags de
  vocabulario controlado deben pasar a **tags gobernados** (pendiente: P-17).
- El webhook de `clickup_databricks_sync` **no se usa y no se toca** (Victor avisa si hace falta). Tampoco se usan los
  notebooks `clickup_gobernanza` del workspace: este flujo es el único vigente.
- En tags solapados prevalecen los del manual: `sensibilidad_dato`, `data_owner`, `responsable_tecnico`. No uses
  `pii_clase`, `dueno_producto`, `custodio_tecnico` ni `responsable` (columna).
- Existe `gold_dev.gobernanza.productos_clickup` (índice de tareas, otro propósito).
- La documentación actual es casi nula (la mayoría de las tablas Gold y de sus columnas sin COMMENT; solo hay tags
  de prueba). Por eso el flujo de esta skill es **CSV → SQL revisado → aplicación en `gold_dev`**, y se acopla al
  registro cuando exista.

## Lecciones (leer antes y proponer después)
- **Antes del paso 1:** lee [`LECCIONES.md`](LECCIONES.md); recoge errores que ya cometimos al documentar.
- **Al terminar:** si aprendiste algo nuevo y verificable, propónselo al usuario (regla, motivo con evidencia, fecha) y guárdalo
  **solo con su OK**. Sin datos personales. Detalle de las reglas en el propio archivo.

## Flujo
1. **Identifica el producto**: tabla `gold_dev.<esquema>.<tabla>` y su tarea ClickUp (lista *Productos base*
   `901414418086`; el nombre técnico está en la tarea, se usa el `task_id`, no se busca por nombre). Lee la tarea
   (solo lectura) con las herramientas de ClickUp.
2. **Extrae la especificación** de la tarea (ver `clickup_databricks_sync/src/campos_parser.py`, ya probado con una tarea real):
   - **Nuevo (2026-11-17, decisión de Victor):** la tarea traerá `Subdominio` (aún no definido: por ahora su ausencia es solo ADVERTENCIA; será obligatorio al definirse; **en snake_case**;
     vocabulario **abierto** que crece, lista en `vocab_subdominio.txt`: investigacion, productividad_academica, docencia;
     alimenta los indicadores del plan estratégico) y `responsable_tecnico` debe ir **con el correo**, no el nombre (sacarlo del miembro asignado en ClickUp o
     pedirlo). `documentar.py` valida ambos (correo = ERROR; subdominio nuevo = ADVERTENCIA; variante de uno existente = ERROR).
   - **Estándar snake_case en TODOS los tags de vocabulario controlado** (decisión 2026-11-17): `clasificacion_producto` = `publico|interno|confidencial`; `sensibilidad_dato` = `normal|personal|sensible`; `origen_descripcion` = `especificacion|generada_por_ia|curada_manualmente`; `dominio` y `subdominio` en snake_case. Si un CSV trae `Público` o `Generada por IA`, `documentar.py` lo convierte y avisa. No aplica a correos, URL, fechas ni nombres de personas/áreas (`data_owner`, `data_steward_*`), salvo el valor reservado `Múltiples fuentes` de `data_steward_origen` que pasa a `multiples_fuentes` (exige `detalle_fuentes`).
   - Ficha: Objetivo del producto → `objetivo`; definición → `descripcion`; Granularidad → `granularidad`;
     Fuentes de datos (inputs) → `detalle_fuentes`; Data Owner, Data Steward, responsable técnico; clasificación
     de la tabla; enlace de la tarea → `tarea_origen`.
   - Columnas: tabla "Campos requeridos" (Campo, Tipo, Descripción, Regla) + "Llaves e identificadores".
   - Si la tarea no trae algo obligatorio, anótalo como brecha y pregunta; no lo inventes.
3. **Contrasta con el objeto real** (lectura de `information_schema`): columnas declaradas que no existen (error) y
   columnas del objeto sin declarar (advertencia). Cuidado con la norma de nombres vigente
   (`rut_estudiante`, `dv_academico`, etc.): la spec puede usar el nombre antiguo.
4. **Obtén los dos CSV.** Los oficiales los genera el Coordinador: si ya existen, úsalos y solo valídalos contra la
   spec y el objeto. Si aún no existen, arma un **borrador no oficial** y dilo explícitamente. Encabezados exactos en
   el docstring de `documentar.py` (usa `data_steward_producto`/`data_steward_origen`); guárdalos en
   `documentacion/<esquema>.<tabla>/productos.csv` y `columnas.csv`.
   - `origen_descripcion = 'Especificación'` cuando el texto viene de la tarea; `Curada manualmente` si el
     usuario lo corrige; **`Generada por IA` solo para Silver/Bronze, no para Gold**.
   - `sensibilidad_dato` por columna: Normal / Personal / Sensible. Un RUT es dato personal (`Personal` como mínimo);
     si la spec no clasifica por columna, **pregunta al usuario o al Data Owner**: aplicar el tag de toda la tabla
     a todas las columnas (fallback del proyecto previo) pierde información; si se hace, deja constancia.
   - `clasificacion_producto`: Público / Interno / Confidencial. Clasifica la **tabla** y se toma de la spec.
     Es independiente de `sensibilidad_dato`, que clasifica cada **dato**: una tabla `Interno` puede tener
     columnas `Personal` (p. ej. `rut_academico`). **No las cruces ni "corrijas" una con la otra.**
5. **Valida y genera SQL** (solo lectura; no ejecuta DDL):
   ```bash
   python -I .claude/skills/documentar-producto-uc/documentar.py --productos productos.csv --columnas columnas.csv \
          --catalogo gold_dev --salida documentacion/<esquema>.<tabla>/aplicar.sql
   ```
   Verifica vocabularios, campos obligatorios, columnas declaradas vs reales y la condición de escritura (solo
   emite `COMMENT`/`SET TAGS` cuando el valor está vacío o difiere). Rechaza catálogos `_prod`.
6. **Muestra al usuario** el reporte (cobertura, brechas, advertencias) y el SQL. **Espera su OK** antes de ejecutar
   (CLAUDE.md: DDL solo con confirmación y solo en `gold_dev`). Para ejecutar: `databricks api post
   /api/2.0/sql/statements -p DEFAULT --json @archivo.json` con el cuerpo en archivo. Requiere `APPLY TAG` para los tags.
7. **Verifica después**: vuelve a correr el script; debe emitir 0 sentencias (idempotencia). Cierra el ciclo con un
   resumen de cobertura (% de columnas con definición) y los pendientes.
8. **Registra** las brechas y dudas en `planes/pendientes_e_incongruencias.md` (ítems `P-xx`).

## Reglas
- Solo `gold_dev`. El paso a `gold_prod` lo hace el service principal / Ingeniería, no tú.
- Sin filas de datos en el chat. Para describir columnas usa nombre, tipo y la spec; no valores de muestra.
- Regla de retorno del manual: si el cambio toca granularidad, llave primaria, vocabulario o clasificación, avisa:
  vuelve a Spec Gold y requiere re-aprobación.
- Si el registro (`gold_dev.gobernanza.productos`/`columnas`) ya existe, carga ahí los CSV (append-only, solo filas
  nuevas o modificadas) en vez de aplicar directo, y usa la función `aplicar` del repositorio `/gobernanza/`.
  Cargar al registro solo con el producto terminado (en pruebas, desde la etapa `doc`).
- Si un tag cambia de nombre o formato, el script emite `UNSET` de los tags antiguos; muéstralo antes de ejecutar.
- Para tablas en `pcd` y legado no VDP: fuera de alcance salvo petición expresa.
