# Sentencia del consejo — documentación en Unity Catalog dentro del VDP: proceso + 2 casos (2026-11-23)

Modo: **completo parcial** (5 auditores + 2 revisores cruzados; el modo completo del skill pide 5 revisores). Material: `planes/auditorias/paquete_consejo_2026-11-23.md` (diseño, auditoría previa, código del bloque y del lector, evidencia de los dos casos; sin filas, RUT, nombres ni correos).
Casos: (1) `gold_dev.academico.estaciones_regionales` (Build), (2) `gold_dev.funcionario.personas` (Productos_Refinados). Todo verificado por el hilo principal con lecturas propias del código, de la spec (solo nombres de columna) y de metadatos (`gold_prod.information_schema`); nada de lo verificado usa filas.

## SENTENCIA
- **Desarrollo (`gold_dev`): APROBAR CON CAMBIOS.** El patrón funciona (crear y documentar en una corrida, 0 sentencias en la repetición). Los dos casos se mantienen en dev; no se revierten.
- **Producción: DETENER** hasta cumplir las condiciones B-1 a B-6 (abajo). Hallazgo nuevo del hilo principal: **`gold_prod.funcionario.personas` ya existe (42 columnas, sin `id_fondo_pension` ni `id_plan_salud`)**. Por tanto el VDP de Personas con el bloque, si se incluyera en el próximo commit, correría en modo prod con una spec "aprobada" que nadie firmó. `gold_prod.academico.estaciones_regionales` no existe aún.

## 1. Hallazgos confirmados (verificados con lectura propia)
| # | Severidad | Hallazgo | Evidencia |
|---|---|---|---|
| H1 | Alto (bloqueante para prod) | **Aprobación tautológica:** `SPEC_APROBADA` se genera de la misma lectura que se compara; `hash_leida == hash_aprobada` no prueba nada. En dev es lo diseñado (se lee en vivo); en prod significa que se aplicaría lo que el analista leyó, sin firma de Gobierno. | Diseño §11/§15; caso 2 (hash `4ed3765a…` generado y aplicado el mismo día). Los 5 auditores lo vieron. |
| H2 | Alto | **La comprobación `pendientes_tras_aplicar` es inválida:** `sentencias()` usa `reales`, `com_act`, `tags_act`, `ctags` capturados *antes* de aplicar; al reevaluar da la misma lista. La prueba real de idempotencia fue la 2.ª ejecución (0 sentencias). | `bloque_doc.py` líneas 106-127 (captura) vs 177-180 (reevaluación). Solo el hilo principal lo confirmó leyendo el código. |
| H3 | Alto | **Degradación de sensibilidad sin freno:** en dev `spec = live or SPEC_APROBADA` y se escribe `sensibilidad_dato` sin comparar con el valor vigente: quien edite la tarea puede bajar `sensible` → `normal` y se aplica en la siguiente corrida. | `bloque_doc.py` líneas 76-83, 135-138. (Revisor 2 lo subió de calibración.) |
| H4 | Alto (antes de escalar) | **Código duplicado en cada VDP, sin versión:** una corrección exige reinsertar el bloque en N productos (36 PCD + Gold) y no hay forma de detectar bloques desactualizados. | Informe del caso 1 (`SyntaxError` inicial por triples comillas), `agregar_bloque.py`. |
| H5 | Alto | **Sin rollback:** las sentencias pisan COMMENT/tags y no se guarda el valor anterior. | La tabla de avisos solo guarda el conteo de sentencias y los avisos. |
| H6 | Alto | **Documentar obliga a re-ejecutar el VDP completo** (acople datos/documentación). En el caso 1 el MERGE normal borró 3 filas (122→119) y reordenó las fechas; la falla real fue **informarlo tarde** y con una afirmación inexacta ("mismos datos"). En el caso 2 los conteos no cambiaron (26.158). | Informe caso 1 y caso 2. |
| H7 | Alto | **Token personal con permisos completos** vivo (el bloque solo hace GET, pero el secreto sirve para escribir/borrar en ClickUp). Calibrado a *alto*, no crítico: es temporal y tiene cierre obligatorio (el usuario pidió no cerrarlo todavía). Scope huérfano `ddc-documentacion-uc` sigue sin borrar. | Bitácora, `planes/guia_token_clickup.md`. |
| H8 | Medio | **`estado_tarea` se lee pero no condiciona nada** (solo se registra); y **`SIN_LECTURA` no cambia el estado**: queda `APLICADO` aunque no se haya leído ClickUp (solo la columna `lectura_clickup` lo dice). | `bloque_doc.py` líneas 56-66, 169, 178-179. |
| H9 | Medio | **Un fallo a mitad de la lista de sentencias deja documentación parcial y sin fila en la tabla de avisos** (los `spark.sql(s)` no tienen `try` individual; la excepción sale antes de escribir el registro). Además los nombres de tabla/columna van sin comillas invertidas. | Líneas 175-176 y 182-186. |
| H10 | Medio | **La heurística `SENS` solo avisa cuando falta la clasificación**, no cuando es incoherente con el nombre (p. ej. `rut_funcionario` clasificado `normal`) y no cubre `celular`, `comuna`, etc. Los textos de `data_owner`/`data_steward_*` no pasan por el escáner de PII (solo 4 campos). El escáner solo detecta RUT con guion y correos. | Líneas 22, 42-48, 102, 146-156. **Verificado en la spec de Personas (solo nombres):** 0 columnas de nombre sensible clasificadas `normal` — hoy no hay incoherencia, pero nada la detectaría. |
| H11 | Medio | **`_correo` adivina:** con una única coincidencia por palabras contenidas escribe ese correo como tag. En la plantilla 2 el correo viene explícito (mailto), pero la función sigue aceptando nombres parciales. | `lector_clickup.py` líneas 61-74. |
| H12 | Medio | **Código de simulación residual** (`DOC_SIMULACION=False` por defecto, pero el código muerto toca `rol_academico`/`vigencia_rol`, columnas de un producto dentro de un bloque genérico). Debe salir antes de promover. | `bloque_doc.py` líneas 28-33, 76-90. |
| H13 | Medio | **Caso 1:** el COMMENT de la tabla cambió al texto del parser (granularidad con "—", `Fuentes` compuesto por regla) respecto del texto aprobado a mano; se aplicó con la tarea en estado `doc` (antes de `gobd gate`) y sin revisión de Gobierno. | Diseño §13-§15. |
| H14 | Medio | **Caso 2:** `id_fondo_pension` e `id_plan_salud` están en la tarea y no en la tabla (ni en `gold_prod`). `APLICADO_CON_BRECHAS` no distingue tarea desactualizada de tabla incompleta. | Spec viva, `information_schema` (0 filas en dev y prod). |
| H15 | Medio | **Caso 2:** columnas `normal` en una tabla de funcionarios que conviene que Gobierno revise: `id_buk` (identificador del empleado), `huella_registro` (huella del registro, derivada de datos personales), `fecha_ingreso_universidad`, `id_vigencia_funcionario`, `vigencia_funcionario`. Las 3 `sensible` son de sindicato (coherente con datos sensibles de la Ley 21.719). **Verificar** con Gobierno, no cambiar solos. | Spec viva (solo nombres). |
| H16 | Medio | **Tabla de avisos solo en `gold_dev`**, creada con `CREATE TABLE IF NOT EXISTS` desde el propio job (en prod exige permisos de creación); sin política de retención; los avisos llevan nombres de columna. | `bloque_doc.py` líneas 169-186. |
| H17 | Bajo | Aviso de egreso HTTP en cada corrida; tests solo offline y de caso feliz (sin ClickUp caído en job real, token vencido, plantilla distinta); vocabularios hardcodeados en el bloque; `agregar_bloque.py` solo probado con 2 patrones de nodo (el nodo antiguo sin marca y el nodo `output` estándar no están implementados). | Diseño, README. |

## 2. Discrepancias
- **Severidad de H1:** 5 auditores = *crítico*; el revisor 1 lo baja a *alto* porque en dev leer en vivo es lo diseñado y prod está bloqueado por el cierre. **Decisión del hilo principal:** *alto en dev, bloqueante en prod* (y más crítico ahora que `personas` ya está en prod).
- **Severidad del token (H7):** auditor de Privacidad = *crítico*; revisor 2 = *alto*. Se adopta *alto* (solo GET, temporal, con plan de cierre) con la advertencia de que debe cerrarse antes de cualquier uso fuera del piloto.
- **Heurística SENS:** el revisor 1 sugiere subirla; el hilo principal la deja en *medio* porque en los dos casos reales no hay incoherencias (verificado), pero el diseño no la detectaría.
- **Borrado de 3 filas (H6):** un auditor lo ve crítico; lo causa el MERGE normal del VDP, no la documentación. Se calibra *alto* por el acople y por informarlo tarde.

## 3. Descartados (para que se vea qué se rechazó)
- "`sentencias` guarda el texto de las sentencias en la tabla de avisos" (Privacidad E5): **falso**; guarda el conteo (`INT`). El error estaba en la sección F del paquete, escrita por el hilo principal; queda corregido aquí.
- "El modo prod corre sin `DRY_RUN`" (Operación): **falso**; el bloque corre solo con `ESCRIBIR and DOC_ACTIVA`. Sigue siendo cierto que no hay rollback (H5).
- "`origen_descripcion` es un dato inventado" (Fidelidad): **descartado como defecto**; es procedencia y "especificacion" es literalmente cierto. Se deja como bajo (documentar que es fijo).
- "`origen_descripcion` no se asigna" (Gobierno): efecto del truncamiento de la lectura del paquete.
- "Con el token vencido, prod queda sin documentar" (Operación): **falso**; en prod se aplica `SPEC_APROBADA` igual; solo se pierde la detección de cambios.
- "El job termina SUCCESS aunque falle la documentación" (Contrato): **no es hallazgo**; es decisión vigente del usuario ("solo avisar").
- Las "36 copias" y los casos no probados son extrapolaciones razonables, no hechos probados.

## 4. Condiciones para producción (B-1 a B-6)
- **B-1** Aprobación real: `SPEC_APROBADA` se genera **en el momento en que Gobierno firma** y su hash queda registrado fuera de ClickUp (registro `gold_*.gobernanza.productos` + el commit). Hasta entonces el bloque **no** viaja a prod.
- **B-2** Corregir H2 (releer estado tras aplicar), H8 (estado `SIN_LECTURA`; condicionar por `estado_tarea`) y H9 (`try` por sentencia, registro siempre, comillas invertidas).
- **B-3** Freno a las rebajas de sensibilidad (H3) y guardar el valor anterior para poder revertir (H5).
- **B-4** Retirar el código de simulación (H12) y fijar `DOC_BLOQUE_VERSION` dentro de cada VDP; decidir con Ingeniería el módulo común (H4).
- **B-5** Token de cuenta de servicio con alcance mínimo y cierre del token personal (H7); tabla de avisos de prod con permisos y retención (H16).
- **B-6** Modo "solo documentar" (o diff previo de conteos/esquema) para no re-ejecutar la carga solo por documentar (H6).

## 5. Reparos, sugerencias y advertencias
- **Reparos:** la afirmación "idempotente verificado por 0 pendientes" (README/diseño) es inexacta: la prueba válida es la 2.ª ejecución. El informe del caso 1 se entregó tarde y con una frase inexacta; en adelante se informa **antes** de re-ejecutar qué cambia en datos (conteos, filas por MERGE, orden de columnas).
- **Sugerencias:** tabla de diferencias "tarea vs aplicado" tras cada corrida; validar `sensibilidad_dato` contra el nombre de la columna (aviso si coincide `SENS` y está `normal`); `_correo` solo con correo explícito o nombre completo exacto; pasar `data_owner`/`data_steward_*` por el escáner; pruebas negativas del parser (plantilla nueva, `Fuentes` vacío) y de un job con ClickUp caído; cuidar que el parser no desplace columnas con celdas que contienen `|`.
- **Advertencias:** (1) `personas` ya está en prod: no incluir el VDP con bloque en un commit de prod sin B-1. (2) Los dos casos son *happy path*: no extrapolar a los 35 PCD ni a otros productos sin las pruebas negativas. (3) Mismo modelo en todos los agentes: este informe es insumo, no sustituye la revisión del Coordinador de Gobierno.

## 6. Decisiones que son de otra persona
- **Coordinador de Gobierno:** firma de la spec (B-1); `subdominio`; revisión de los COMMENT del caso 1 (H13) y de las columnas `normal` de Personas (H15); vocabulario ordenado de sensibilidad para el freno de rebajas.
- **Ingeniería:** módulo común y versionado del bloque; ejecución por service principal; tabla de avisos y permisos en prod; cuenta de servicio de ClickUp; qué contiene hoy el VDP de `personas` en prod.
- **Data Owner / Coordinador del producto:** `id_fondo_pension` e `id_plan_salud` (¿se agregan al producto o se quitan de la tarea?).
- **Victor:** cuándo cerrar el token temporal (pidió mantenerlo por ahora); A2 (aviso reforzado vs valor provisional).
