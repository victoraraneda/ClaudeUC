# Sincronización ClickUp → Unity Catalog (gold_dev)

Este proyecto llena la documentación de Unity Catalog (comentarios y tags) de
las tablas de `gold_dev`, y además deja una copia consultable de esa misma
información en `gold_dev.gobernanza.productos` y `gold_dev.gobernanza.columnas`,
usando como fuente de verdad las tareas "Producto base" de ClickUp.

Todo el diseño de abajo está construido y **probado contra datos reales** de
tu workspace de ClickUp (no contra un formato hipotético): se inspeccionó la
tarea `86b8u1d43` ("Diplomado en docencia universitaria UC", lista
*Productos base* del space *Gobierno de Datos v1*), y el parser
(`src/campos_parser.py`) se corrió contra su `markdown_description` real
(`tests/sample_task_86b8u1d43.md`), con aserciones automáticas
(`tests/test_campos_parser_real_sample.py`) que confirman que extrae
correctamente el nombre de tabla, la definición, los tags y las 18 columnas.

## 1. Tu pregunta: ¿matching por nombre después del build, o IDs desde el vamos?

Planteaste dos opciones:

- **A.** Proceso posterior a la creación del producto en Databricks, que
  busca la tarea en ClickUp por nombre para hacer el match.
- **B.** Proceso que recolecta las tareas de ClickUp con sus IDs, y va
  directo a la tarea por ID.

**B es estructuralmente mejor, y además tu propio template de ClickUp ya lo
hace posible sin trabajo adicional.** Buscar por nombre (opción A) tiene tres
problemas concretos en tu caso:

1. El nombre de la tarea ClickUp es el nombre de negocio del producto
   ("Diplomado en docencia universitaria UC"), no coincide con el nombre
   técnico de la tabla (`gold_dev.academico.diplomado_docencia_uc`). Habría
   que inventar una heurística de slugificación/fuzzy-matching, con todos los
   falsos positivos/negativos que eso implica (tildes, mayúsculas, nombres
   duplicados entre dominios, etc.).
2. Buscar por nombre obliga a listar/buscar en todo ClickUp cada vez
   (`clickup_search` o recorrer listas completas), que es más lento y más
   propenso a rate limits que ir directo a un `task_id` conocido.
3. Ya existe un identificador inequívoco: **el nombre técnico completo
   `gold_dev.<schema>.<tabla>` ya está escrito dentro de la propia tarea**,
   en la sección "🏷️ Identificación del producto" → "Nombre técnico (tabla
   Gold)". No hace falta inventar un custom field nuevo ni mantener una tabla
   de mapeo aparte: la tarea ES la fuente de verdad, y el parser simplemente
   la lee.

Por eso el diseño implementado es la variante más simple y más robusta de la
opción B: **nunca se busca nada por nombre**. El `task_id` llega siempre por
uno de estos dos caminos, ambos basados en ID:

- el payload del webhook de ClickUp (trae `task_id` directo), o
- un listado por `list_id` filtrado por `status` (la API de ClickUp devuelve
  los IDs, no hace falta interpretarlos).

## 2. Cuándo disparar la sincronización (y por qué es más que "después del build")

Se inspeccionaron los estados reales configurados en la lista *Productos
base* (`list_id 901414418086`):

```
intake → backlog → xplore slvr → spec gold → build → qa dev → doc → gobd gate → paso a prod → qa prod → complete
```

Esto es más rico que "antes/después del build": el pipeline ya modela
explícitamente un **gate de gobernanza** (`gobd gate`), posterior a `build` y
`qa dev` y a la etapa `doc` (Documentación). Ese es el punto correcto para
sincronizar — antes de eso la especificación puede seguir cambiando, y
sincronizar en cada guardado sería ruido.

Diseño **híbrido** (recomendado y el implementado):

1. **Webhook casi en tiempo real** (`jobs/webhook_receiver.py`): ClickUp
   notifica `taskStatusUpdated`; el receiver valida la firma, revisa si el
   nuevo status es `gobd gate`, y si es así dispara el Job de Databricks
   pasándole el `task_id`. Esto sincroniza el producto casi al instante de
   pasar el gate, sin esperar un batch nocturno.
2. **Reconciliación nocturna** (mismo Job, sin `task_ids` → modo batch): red
   de seguridad para los casos que un webhook no cubre — entrega fallida,
   receiver caído un momento, o alguien corrige la especificación en
   ClickUp *después* de que la tarea ya pasó el gate (ej. una tarea en
   `paso a prod` o `complete` cuya descripción se edita). El batch reprocesa
   todo lo que esté en `gobd gate` o posterior y se haya actualizado en la
   ventana de `lookback_days` (usa un watermark en `_sync_control`, así que
   no reprocesa todo el tablero cada noche).

¿Por qué no solo uno de los dos? Solo-webhook no tiene red de seguridad si
falla una entrega; solo-batch tiene latencia de hasta 24h y hace polling
constante a la API de ClickUp aunque no haya cambios. El híbrido es el
patrón estándar para este tipo de integración evento→sistema-de-registro.

## 3. Qué se extrae de cada tarea, y de dónde exactamente

El parser (`src/campos_parser.py`) lee `markdown_description` (pidiéndolo con
`include_markdown_description=true` a la API de ClickUp) y extrae:

| Campo destino | Origen en la tarea ClickUp |
| --- | --- |
| `productos.nombre_tabla` | Tabla "🏷️ Identificación del producto", fila "Nombre técnico (tabla Gold)" → se toma el patrón `gold_dev.<schema>.<tabla>` |
| `productos.definicion` | Párrafo bajo "🎯 Objetivo del producto" |
| `productos.tags` | Línea "Tag de clasificación en la tabla: ..." (sección "📖 Documentación requerida en Unity Catalog") |
| `columnas.nombre_columna` / `definicion` | Tabla "**Campos requeridos (mínimo esperado)**" (columnas `Campo` / `Tipo` / `Descripción` / `Regla de negocio o transformación`), fusionada con la tabla "**Llaves e identificadores**" |
| `columnas.tags` | `pk` automático si la columna aparece en "Llaves e identificadores"; si la tarea no especifica una clasificación propia por columna, se aplica como *fallback* el tag de clasificación de la tabla completa (ver limitación abajo) |

Si una tarea todavía no tiene el nombre técnico `gold_dev.…` (porque no ha
llegado a la etapa `spec gold`, o usa la plantilla antigua que vimos en
`GOBD UC > Productos base`, sin tabla de Campos), el parser devuelve
`producto=None` **en vez de adivinar** — el job registra esto en
`gold_dev.gobernanza._sync_errors` como `sin_nombre_tabla` y sigue con las
demás tareas, sin bloquear la corrida completa.

### Limitación conocida y sugerencia de mejora al template

Tu plantilla actual pide "Tags de clasificación por columna: público, interno
o confidencial **según corresponda**" como instrucción en texto libre, pero
la tabla de Campos no tiene una columna dedicada para completarlo por fila.
Por eso el parser aplica el tag de la tabla completa a todas las columnas
como valor por defecto (documentado, no inventado). Si quieres tags por
columna realmente distintos entre sí, la mejora de una sola línea al
template es agregar una columna `Clasificación` a la tabla "Campos
requeridos (mínimo esperado)":

```
| Campo | Tipo | Descripción | Regla de negocio / transformación | Clasificación |
```

El parser ya está escrito para detectar esa columna automáticamente
(busca cualquier encabezado que contenga "clasificaci" o "tag") si en algún
momento la agregan — no requiere cambios de código, solo el ajuste de la
plantilla en ClickUp.

## 4. Qué se escribe, y en qué orden

Por cada tarea procesada (`jobs/sync_clickup_gobernanza.py` + `src/uc_writer.py`):

1. `MERGE INTO gold_dev.gobernanza.productos` (upsert por `nombre_tabla`).
2. `MERGE INTO gold_dev.gobernanza.columnas` (upsert por `nombre_tabla` +
   `nombre_columna`), con `DELETE` de columnas que ya no aparecen en la tarea
   (evita basura huérfana si se renombra o elimina una columna en ClickUp).
3. Si la tabla física `gold_dev.<schema>.<tabla>` **ya existe** (se verifica
   con `spark.catalog.tableExists`, no se asume): `COMMENT ON TABLE`,
   `COMMENT ON COLUMN` por cada columna, y `ALTER TABLE ... SET TAGS(...)` /
   `ALTER TABLE ... ALTER COLUMN ... SET TAGS(...)` con los governed tags de
   Unity Catalog. Si la tabla NO existe aún (ej. la tarea está en `gobd gate`
   pero el build real se hizo después), se guarda igual la especificación en
   las tablas de gobernanza y se deja un registro `table_not_found` en
   `_sync_errors` — no es un fallo, es informativo, y la próxima
   reconciliación lo reintentará.
4. `MERGE INTO gold_dev.gobernanza._sync_control` con el watermark
   (`date_updated` de la tarea) para la próxima reconciliación incremental.

Todo con `MERGE`/`ALTER ... SET`, nunca `INSERT` ciego: reprocesar la misma
tarea dos veces (webhook + reconciliación de la misma noche, por ejemplo) es
seguro y no duplica ni ensucia nada.

## 5. Seguridad

- El token de ClickUp vive en un secret scope de Databricks
  (`scope=clickup, key=api_token`), nunca hardcodeado en el notebook ni en el
  repo. `src/clickup_client.py` lo lee con `dbutils.secrets.get`.
- El webhook receiver valida la firma HMAC-SHA256 (`X-Signature`) contra el
  `secret` que ClickUp entrega al crear el webhook, antes de confiar en
  nada del payload.
- El receiver usa un token de Databricks separado (idealmente de un service
  principal, no tu PAT personal) con permiso únicamente para correr ese Job
  puntual — así, si se filtra la URL del webhook, el radio de daño es
  "puede disparar esta sincronización", no "tiene tus credenciales de
  Databricks".
- Aplicar `COMMENT`/`SET TAGS` sobre `gold_dev` requiere que la identidad que
  corre el Job tenga privilegio `MODIFY`/`APPLY TAG` en esas tablas — no
  hace falta ser admin del catálogo completo.

## 6. Puesta en marcha

### 6.1 Requisitos previos
- Un token de API de ClickUp (`Settings → Apps` en ClickUp) con acceso al
  workspace.
- Un secret scope de Databricks:
  ```bash
  databricks secrets create-scope clickup
  databricks secrets put-secret clickup api_token   # pega el token cuando lo pida
  ```
- Un lugar donde correr `jobs/webhook_receiver.py` con salida a internet
  (Azure Function, AWS Lambda, o cualquier runtime HTTP liviano que tengas
  disponible). Si no quieres desplegar nada todavía, puedes omitir el
  webhook por completo y quedarte solo con la reconciliación nocturna del
  bundle (más simple, con latencia de hasta 24h) — el diseño lo permite sin
  cambios.

### 6.2 Desplegar el Job de Databricks
```bash
cd clickup_databricks_sync
databricks bundle deploy -t dev
databricks bundle run clickup_gobernanza_sync -t dev   # prueba manual, modo reconciliación
databricks bundle summary -t dev                        # copiar el job_id real
```
Antes del primer `deploy`, correr una vez `sql/01_ddl_gobernanza.sql` en un
SQL Warehouse o notebook para crear el esquema y las tablas.

### 6.3 Desplegar el webhook receiver
Sube `jobs/webhook_receiver.py` a tu proveedor (Lambda: usa `lambda_handler`;
Azure Functions: usa `azure_main`), y configura sus variables de entorno:
`CLICKUP_WEBHOOK_SECRET`, `DATABRICKS_HOST`, `DATABRICKS_TOKEN`,
`DATABRICKS_JOB_ID` (el que copiaste en el paso anterior).

### 6.4 Registrar el webhook en ClickUp
```bash
export CLICKUP_API_TOKEN=pk_xxx
python3 jobs/setup_webhook.py --list-id 901414418086 \
    --endpoint https://<tu-receiver-desplegado>/clickup-webhook
```
Repetir para `--list-id 901408157795` si migras esa lista al template nuevo,
o usar `--space-id` para cubrir un space completo de una vez.

## 7. Alcance y supuestos explícitos

- Se cubren las dos listas *Productos base* detectadas
  (`901414418086` en *Gobierno de Datos v1*, `901408157795` en *GOBD UC*).
  La segunda usa todavía la plantilla antigua (sin tabla de Campos ni nombre
  técnico gold_dev) — esas tareas se registran como `sin_nombre_tabla` y se
  omiten hasta que se migren a la plantilla nueva; no bloquean la
  sincronización del resto.
- `nombre_tabla` se resuelve siempre a `gold_dev.<schema>.<tabla>`
  (explícitamente el ambiente `gold_dev`, no `gold_prod`), aunque la celda
  del template mencione ambos.
- Los governed tags de Unity Catalog (`SET TAGS`) requieren tenerlos
  habilitados en el workspace; si tu Databricks aún no los soporta, corre
  el job con `enable_uc_tags=false` — la sincronización sigue funcionando
  igual hacia las tablas de gobernanza, solo se omite el `ALTER ... SET
  TAGS` nativo.
