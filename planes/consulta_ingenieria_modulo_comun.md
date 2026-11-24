# Consulta a Ingeniería: dónde vive el código común de documentación UC en los VDP (documentación UC dentro de los VDP)

Borrador para enviar (no enviado). Fecha: 2026-11-24. Redactado a partir de la lectura del `README.md` y el `.gitlab-ci.yml` de `designer_data` (solo lectura).

## 1. Contexto en tres líneas
Cada VDP termina con un nodo python que, después de cargar la tabla, documenta en Unity Catalog (COMMENT de tabla y columnas + tags de gobierno) leyendo la ficha desde la tarea de ClickUp. Hoy ese código (~270 líneas + lector de ClickUp, versión 1.5) está **copiado dentro de cada VDP**. Con 2 productos en dev funciona; antes de extenderlo a los 35 PCD y a los demás productos queremos **una sola copia versionada** que los VDP importen, para que una corrección no obligue a editar y re-desplegar cada producto.

## 2. Cómo funciona hoy el despliegue (lo que entendimos; corríjannos si algo está mal)
- DEV: el VDP vive en un Git folder conectado a `git.uc.cl` (rama `dev`); el push dispara `deploy_designer_dev`, que **ejecuta el Job** de cada notebook cambiado como `git.pcd`.
- PROD: por tag sobre `main`, `deploy_designer_prod` **importa solo el notebook** (`import --format JUPYTER`), cambia `_dev`→`_prod` con `sed` (y verifica que no quede ningún `_dev`), hace upsert del Job (como `git.pcd`) y da ACL a `gobd_ingeniero_mdi_prod`.
- Los `.job.json` actuales no declaran `environment` ni `libraries` (serverless por defecto).
- Consecuencia: **un archivo `.py` común dentro del repo no llega a PROD**, porque CI solo importa los notebooks.

## 3. Opciones
| | Opción | Cómo llega a PROD | Pros | Contras / preguntas |
|---|---|---|---|---|
| A | `.py` común en el repo, importado con `sys.path` | Habría que extender CI para importarlo a PROD | Todo versionado en Git | Cambio en CI; ruta del Git folder ligada a un usuario en DEV; ¿visible para `git.pcd`? |
| B | `.py` en un Volume de UC por ambiente (p. ej. `/Volumes/gold_dev/gobernanza/codigo/` y `/Volumes/gold_prod/gobernanza/codigo/`) | Se publica al Volume, no con el notebook | El `sed` `_dev`→`_prod` ya convierte la ruta; independiente del Job | ¿Quién lo publica y con qué revisión? `git.pcd` necesita `READ VOLUME` |
| C | Paquete `.whl` instalado vía `environment`/`libraries` del Job | CI debe construir el paquete y modificar el `.job.json` | Versiones numeradas, lo más formal | Pipeline de build; hoy el CI "limpia" el `.job.json` |
| D | Notebook común con `%run` | Importar el notebook a PROD | Simple | No sabemos si un `.designer.ipynb` admite `%run`; menos robusto |

**Propuesta (a validar con ustedes):** *Git como fuente, Volume como copia de ejecución, CI como quien despliega.* El módulo vive en el repo (revisión por MR como todo lo demás) y un paso de CI lo publica al Volume del ambiente (`dev` en push, `prod` en tag). Los VDP lo importan desde el Volume y declaran la versión que esperan.

## 4. Preguntas concretas
1. ¿Prefieren A, B, C o D, o la propuesta de la sección 3? ¿Hay un lugar ya usado para código compartido?
2. ¿Puede CI publicar un archivo a un Volume (o importar un `.py` a PROD) como parte de `deploy_designer_*`?
3. ¿`git.pcd` puede leer ese Volume en `_prod`? ¿Y leer el secret scope del token de ClickUp (hoy `ddc-doc-clickup`/`clickup_token`, con un token personal temporal)?
4. ¿Cómo prefieren fijar la versión (constante en cada VDP, tag del módulo, nombre de archivo con versión)?
5. Al importar el módulo en un Job serverless, ¿qué ruta de import es la soportada?
6. Aviso: el bloque escribe `COMMENT` y tags; si falla **no** debe romper la carga (registra el estado y sigue). Con el módulo fuera del VDP, si no se encuentra, el VDP debe seguir cargando y dejar el aviso. ¿Les parece correcto?

## 5. Otros puntos que tocan a Ingeniería (condición de la revisión del 2026-11-23: token de cuenta de servicio y tabla de avisos de producción)
- Cuenta de servicio de ClickUp con alcance mínimo y cierre del token personal.
- Tabla de avisos `gold_prod.gobernanza.documentacion_avisos_v2` (DDL en `planes/ddl_documentacion_avisos_v2.sql`): creación, permisos (`GRANT` a Gobierno y a `git.pcd`) y retención. Propuesta de retención: 400 días (por validar con Gobierno).
- Ojo con el `sed` de CI: el bloque no debe llevar la cadena `_dev` fuera de las rutas que CI convierte (hoy: la tabla de avisos).

## 6. Lo que se pudo verificar (2026-11-24, solo lectura) y lo que no
- **CI:** los jobs de despliegue no están en `designer_data`: se incluyen desde `pcd_uc/platform` (`ci/elt_designer_visual/elt_designer_visual_ci.yml` y `cd/elt_designer_visual/deploy_elt_designer_visual.yml`), que el analista no puede leer. **No se pudo verificar** si CI puede publicar a un Volume; solo Ingeniería puede responderlo.
- **Volumes:** `gold_prod` **no tiene ningún Volume** hoy. `gold_dev` tiene 6 (entre ellos `gobernanza.exportaciones` y `gobernanza.documentacion`, ambos MANAGED, sin relación con este código). Habría que crear uno por ambiente (p. ej. `gobernanza.codigo`).
- **`git.pcd`:** existe como **usuario** `git.pcd@uc.cl` (activo, sin grupos visibles), no como cuenta de servicio. El analista **no tiene `READ METADATA`** sobre `gold_dev`/`gold_prod`, así que no puede ver sus permisos. En `gold_prod`, los permisos visibles a nivel catálogo son solo de lectura (`Lector_Produccion`, `[PROD]-DTFD_arquitecturaMDI`: `READ VOLUME`, `SELECT`, `USE`...); ninguno muestra `WRITE VOLUME` ni `MODIFY`, y `git.pcd` no aparece, por lo que sus privilegios vienen de otro grupo o del dueño de los objetos (**verificar**).
- **Qué se necesita de Ingeniería:** (a) crear el Volume por ambiente; (b) dar `WRITE VOLUME` a quien publica (la identidad de CI) y `READ VOLUME` a `git.pcd@uc.cl` (o a su grupo); (c) confirmar que el token de CI (`DATABRICKS_TOKEN_*`) puede escribir en el Volume.
