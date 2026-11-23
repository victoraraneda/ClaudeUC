# Documentación del producto dentro del VDP (P-32)

Objetivo (decisión del usuario, 2026-11-23): **crear y documentar el producto en una sola tarea, dentro del VDP.** El último nodo python del VDP crea/actualiza la tabla
y luego la documenta en Unity Catalog (COMMENT de tabla y columnas + tags) en la misma ejecución. Diseño y auditoría: `planes/diseno_llenado_tags_en_vdp.md` y
`planes/auditorias/2026-11-23_proceso_llenado_tags_uc.md`.

## Piezas
| Archivo | Qué hace |
|---|---|
| `bloque_doc.py` | Bloque de código que se inserta en el nodo python final del VDP (patrón del equipo: nodo `fechas_gold`/`creacion_tabla`, justo antes de "Salida del nodo"). |
| `lector_clickup.py` | Lector de la tarea de ClickUp: `parsear_spec(markdown, miembros)` (lista blanca, sin fallback, sin inventar) y `leer_tarea(task_id, token)` (API en solo lectura). Se incrusta en el nodo. |
| `tests/` | `test_lector_clickup.py` + texto de la tarea de `estaciones_regionales`: 39 comprobaciones (reproduce la spec ya aprobada; casos negativos: tarea sin plantilla, responsable ambiguo, sin lista de miembros, sin columna de sensibilidad). |
| `generar_spec.py` | Genera `SPEC_APROBADA`: con `--desde-markdown` usa el mismo parser que el nodo (recomendado: la spec aprobada y la leída en vivo son comparables); con CSV solo para productos ya documentados a mano. |
| `tests/test_solo_documentar.py` | Prueba de la guardia solo-documentar sobre un nodo sintético: con `doc_solo=true` documenta sin tocar el DataFrame de entrada. |
| `tests/simulador_spark.py` | Simulador de `spark` y de la red de ClickUp, compartido por las pruebas. |
| `tests/test_bloque_doc.py` | Prueba del bloque con un `spark` simulado (idempotencia, fallo por sentencia, comprobación posterior real, error inicial con registro, freno de rebajas, valor previo y reversas). |
| `generar_spec_vivo.py` | Lee la tarea de ClickUp desde Databricks (job temporal, token en el secret scope) y genera `spec.json` con un resumen sin datos. Validada: reproduce la spec embebida de estaciones_regionales (mismo hash). |
| `actualizar_bloque.py` | Cambia la spec aprobada o la versión del bloque en un VDP que ya lo tiene (v1.4+); idempotente. |
| `agregar_bloque.py` | Inserta el bloque (más `DOC_ACTIVA = True`) en el nodo python de un `.designer.ipynb`; opcionalmente cambia la tabla destino (pruebas). No escribe en Databricks. |

## Qué hace el bloque (ajustes de la auditoría)
- Solo en carga real (`ESCRIBIR`): nunca en vista previa ni en `DRY_RUN`. Un error de documentación **no deshace ni rompe la carga**; se captura y se informa.
- **Dev:** documenta con lo leído de ClickUp (hoy: egreso de red + token; el lector de la tarea está pendiente) y, si no puede leer, con `SPEC_APROBADA` y avisa `SIN_LECTURA`.
  **Prod** (catálogo `*_prod`): aplica `SPEC_APROBADA` (viaja en el commit) y solo avisa `PENDIENTE_REAPROBACION` si la tarea cambió.
- No degrada ni inventa: lo faltante conserva el valor vigente; vocabulario/correo/snake_case inválidos no se aplican; textos con RUT o correo no se aplican;
  columnas con nombre sensible sin clasificar salen como aviso **CRITICO** (sin valor inventado).
- Estados (v1.1): `APLICADO`, `APLICADO_CON_BRECHAS`, `APLICADO_SIN_LECTURA`, `APLICADO_PARCIAL`, `PENDIENTE_REAPROBACION`, `ERROR_DOC` (y `lectura_clickup` aparte). Cada ejecución escribe una fila en la tabla de avisos del mismo ambiente.
- Idempotente: solo emite sentencias cuando algo difiere. La prueba válida es la 2.ª ejecución (0 sentencias); la variable `pendientes_tras_aplicar` NO es una comprobación válida (usa estado capturado antes de aplicar; hallazgo H2 del consejo 2026-11-23, por corregir).
- Sin código de simulación desde la v1.3 (H12): el modo sale solo del catálogo (`*_prod` = prod). Los casos de prod se prueban con `tests/test_bloque_doc.py` usando una tabla `gold_prod.*` simulada.
  y debería eliminarse al cerrar el piloto.

## Uso
```bash
python -I generar_spec.py --desde-markdown <tarea.md> [--miembros miembros.json] --task-url <url> --salida spec.json   # recomendado
# o, para productos ya documentados desde CSV:
python -I generar_spec.py --productos <productos.csv> --columnas <columnas.csv> --objeto <tabla> --salida spec.json
python -I agregar_bloque.py --vdp "<VDP>.designer.ipynb" --salida "<VDP con doc>.designer.ipynb" --spec spec.json --task-id <id ClickUp>
```
Luego importar el notebook (`databricks workspace import ... --format JUPYTER --overwrite`) y ejecutar el VDP.

## Estado (2026-11-23)
- Piloto en `gold_dev` hecho y limpiado (ver `planes/diseno_llenado_tags_en_vdp.md`, sección 12). Lector de ClickUp escrito e integrado en el bloque (`DOC_SIMULACION = False` por defecto); parser probado offline.
- La **lectura en vivo** aún no se probó de punta a punta: falta el token (cuenta de servicio) en un secret scope (`clickup`/`token`) y una ejecución en dev que lo use.
## Pendiente
Token de ClickUp, módulo común versionado con Ingeniería en vez de código en cada nodo, tabla de avisos `<catalogo>.gobernanza.documentacion_avisos` por ambiente, `subdominio`, aplicar a un producto real, y flujo para aprobar (generar `SPEC_APROBADA` al aprobar Gobierno).

## Aplicado (2026-11-23)
VDP real `Build/estaciones_regionales` en dev: documenta su tabla en la misma ejecución (ver `planes/diseno_llenado_tags_en_vdp.md`, sección 15). Nota técnica: el código incrustado no puede contener triples comillas dobles; `agregar_bloque.py` convierte las del lector a triples comillas simples y valida la celda completa.

## Segundo producto (2026-11-23)
`funcionario.personas` (nodo `fechas_gold_tabla_final`): aplicado y verificado en dev; el lector acepta también la plantilla con "Clasificación del dato" y "Tipo de origen".

## Consejo 2026-11-23
Sentencia: dev aprobar con cambios; **prod detener** hasta B-1…B-6 (ver `planes/auditorias/2026-11-23_consejo_documentacion_en_vdp_dos_casos.md`). `gold_prod.funcionario.personas` ya existe: no llevar el VDP con bloque a un commit de prod sin firma de Gobierno.

## v1.1 (2026-11-23)
Corrige H2/H8/H9 del consejo. Reaplicada en dev a estaciones_regionales y personas (2026-11-23).

## v1.2 (2026-11-23)
- **H3 freno de rebajas:** una clasificación no baja por una edición de la tarea; solo si la spec aprobada embebida ya trae el valor menor. Aviso `REBAJA_BLOQUEADA`.
- **H5 valor previo:** tabla `<catalogo>.gobernanza.documentacion_previo` (fecha_hora, tabla, objeto, columna, elemento, valor_previo, valor_nuevo, rollback_sql). Para revertir una corrida se ejecutan las `rollback_sql` de esa `fecha_hora`.
- Desplegado en dev (2026-11-23): v1.2 en estaciones_regionales y personas. `documentacion_previo` se crea en la primera corrida que tenga cambios; H3 y H5 probados en vivo con una copia vacía en gold_dev (2026-11-23; objetos de prueba ya borrados).

## v1.3 (2026-11-23)
H12: retirado el código de simulación (`DOC_SIMULACION`, widget `doc_caso`, casos simulados, `--simulacion`). Probado con `spark` simulado (25 comprobaciones). VDP v1.3 de personas y estaciones_regionales generados y validados; desplegada en dev en estaciones_regionales y personas (2026-11-23).

## v1.4 — modo solo-documentar (2026-11-23, H6)
Parámetro de ejecución `doc_solo=true` (job o widget): el nodo final documenta la tabla que ya existe y termina SIN cargar datos; los nodos anteriores son perezosos y no se ejecutan. `agregar_bloque.py` ahora inserta las definiciones + la guardia antes de la marca de Entrada y la llamada antes de la marca de Salida (el nodo necesita ambas marcas). Sin el parámetro el comportamiento no cambia. Probado con un nodo sintético y en vivo en dev (2026-11-23): con `doc_solo=true` no se agregó ninguna versión Delta a la tabla; desplegado en estaciones_regionales y personas.

## Manual
`documentacion/manual_documentacion_en_vdp.html`: manual instructivo con diagramas, pasos para producto nuevo y antiguo, lectura de resultados, solo-documentar, cambios de versión, rollback, frenos, producción y problemas frecuentes.
