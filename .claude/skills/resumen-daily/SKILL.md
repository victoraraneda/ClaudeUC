---
name: resumen-daily
description: Arma desde ClickUp el resumen de la daily en cuatro líneas fijas (Avances, Bloqueos, Riesgos de plazo, Para el Coordinador) siguiendo las tareas asignadas a cinco personas del equipo, de lunes a viernes, y chequea los cinco casos que se escalan al Coordinador. Úsala cuando el usuario diga "resumen de la daily", "prepara la daily", "qué le levanto al Coordinador" o al cerrar la retro. Solo lee ClickUp; no comenta ni mueve tareas.
---

# Resumen de la daily

Formato del traspaso al Analista Senior (2026-11-18): el Coordinador no asiste a la daily y recibe este resumen, **siempre en las mismas cuatro líneas**.
Solo **lee** ClickUp. No crees, muevas ni comentes tareas sin confirmación (regla del proyecto). Sin datos personales en el texto.

## Lecciones (leer antes y proponer después)
- **Antes de empezar:** lee [`LECCIONES.md`](LECCIONES.md).
- **Al terminar:** si aprendiste algo nuevo y verificable, propónselo al usuario y guárdalo **solo con su OK**.

## A quién se sigue (definido por el usuario, 2026-11-26)
Las tareas **asignadas** a estas cinco personas, buscadas **por id de usuario**, nunca por nombre (hay nombres parecidos):

| Persona | Id de ClickUp | Ojo con (otra persona distinta) |
|---|---|---|
| Victor Araneda (Victor Manuel Araneda Sepulveda) | 66631872 | |
| Ignacio Marín (Ignacio Marín Rojas) | 106338563 | otros "Ignacio": Juan Ignacio Pino, Enrique Ignacio Acosta, Benjamin Ignacio Vergara, Fabian Ignacio Salazar |
| Karina Oportus (Karina Oportus Ortega) | 106338564 | Karina Castro (82417982) |
| Belén Zelada (Belén Zelada Alzamora) | 106338562 | |
| Patricio Alarcón (Patricio Alarcón Cozano) | 106338565 | Patricio Elías (124236779), María Paz Alarcón Kuschel (48913959) |

Si el usuario agrega o cambia personas, resuélvelas con `clickup_get_workspace_members` y **avísale si no encuentras a alguien o si un nombre coincide con más de un usuario**; no adivines.
Las consultas se hacen sobre todo el espacio de trabajo (sin `list_ids`) con `assignees` = esos ids.

## Días: de lunes a viernes
- La daily es de lunes a viernes. Todo cálculo de días usa **solo lunes a viernes**: no cuentan sábado ni domingo. Feriados: no se consideran; avisa si cae uno en el período (**verificar**).
- "Desde la última daily" = desde el **día hábil anterior** a las 00:00 (el lunes, desde el viernes).
- Horizonte de riesgo: hoy más **3 días hábiles** (umbral confirmado por el usuario). Una tarea que vence el sábado o domingo se trata como del viernes anterior.
- Si se ejecuta un sábado o domingo, avísalo y usa el viernes como "hoy".
- Las fechas de vencimiento de ClickUp son a las 00:00 de Chile.

## Parámetros
- **Estados cerrados** (cuentan como avance): `complete`, `entregada`, `completada` y `completadas` (el plural existe en *Necesidades de datos*). Deja que ClickUp decida qué está cerrado con `include_closed`; el estado `entregada` es cerrado en Vistas pero **abierto** en algunas listas antiguas.
- **Listas del orden anterior: vigentes (confirmado por el usuario, 2026-11-26).** Entran en todas las consultas como cualquier otra lista. Hay nombres repetidos con las listas actuales, así que **identifícalas siempre por id**: Migración PCD `901408694563`, *Productos base* antigua `901408157795`, Hotfix y correcciones `901408157805`, Hotfixs y correcciones `901406402976`, Rectificaciones `901406402974`, *Revisiones* antigua `901410919477`. Cuando muestres una tarea de una lista con nombre repetido, indica la lista con su id o describe de cuál se trata.
- **Tarea estancada:** abierta y sin actualizar hace más de **60 días** (`date_updated`; **verificar** el umbral con el usuario). No entra en las cuatro líneas: se informa como conteo por persona en las observaciones, para decidir si se retoma, se cierra o se archiva.
- **Bloqueo:** tarea abierta con la etiqueta `bloqueada` o en estado `bloqueada`. El estado `inconsistencia` de Vistas: **verificar** si cuenta como bloqueo.
- **Escalamientos:** no hay etiquetas en ClickUp para escalar (decisión del usuario, 2026-11-26: el Coordinador es el administrador del espacio). Se manejan en el registro interno [`metodologia/escalamientos.md`](../../../metodologia/escalamientos.md); el usuario levanta los casos personalmente con el Coordinador. **No crees etiquetas ni comentes en ClickUp para escalar.**

## Pasos
1. **Fecha y hora**: llama a `clickup_get_user` y usa su `current_time` (no el reloj propio). Calcula el día hábil anterior y el horizonte con las reglas de arriba.
1b. **Continuidad con la daily anterior** (agregado el 2026-12-01 a pedido del usuario). Lee la daily guardada más reciente de **fecha anterior a hoy** en `planes/dailys/AAAA-MM-DD.md` (ordena por nombre) y extrae lo que quedó abierto: riesgos de plazo, bloqueos, pendientes de respuesta, casos para el Coordinador, preguntas para Victor y las inconsistencias de etapa. Al armar la entrega compara con lo de hoy y marca cada punto como **sigue igual** (con cuántos días hábiles lleva), **resuelto** (ya no aparece o cambió de estado) o **nuevo**. Los puntos que no se pueden resolver desde ClickUp (preguntas para Victor, casos a levantar) pasan como **«por confirmar»**: no los des por resueltos ni los repitas sin avisar que ya estaban. Si no hay daily anterior guardada, dilo: ese día es la línea base. El archivo con la daily de hoy lo guarda quien ejecuta la skill (la tarea programada o tú) en `planes/dailys/`.
2. **Avances**: `clickup_filter_tasks` con `assignees` (los 5 ids), `date_closed_from` = día hábil anterior y `fields` mínimos (`status`, `list`, `assignees`).
   Resume **por persona** con conteos y nombra las 3 a 5 tareas más relevantes. Las tareas cargadas ya cerradas como registro histórico inflan el conteo: pregunta al usuario si cuentan.
2b. **Cambios de etapa y comentarios nuevos de los productos de los analistas** (agregado el 2026-12-01 a pedido del usuario; entra en la línea *Avances* y tiene un bloque de detalle). Los títulos de las subtareas («Build», «Desarrollo», «Documentación») no dicen de qué producto son: abre siempre la **tarea padre**.
   - **Qué productos:** los padres de las tareas abiertas de Ignacio, Karina, Belén y Patricio (y de lo que cerraron desde la última daily), más sus subtareas (`clickup_get_task` con `include: ["subtasks"]`).
   - **Cambio de etapa:** ClickUp no entrega el historial de estados (el ClickApp *Total time in Status* no está habilitado). Se detecta **comparando con la foto anterior** guardada en [`metodologia/daily_instantanea.json`](../../../metodologia/daily_instantanea.json) (estado del producto y de cada subtarea). Reporta: el producto y la subtarea, el estado anterior y el actual. **Después de entregar la daily, actualiza la foto** (es un archivo local; no escribe en ClickUp). Si no hay foto previa, dilo: ese día es la línea base. Aparte, si un producto tiene `date_updated` posterior a la última daily pero no cambió de estado ni de comentarios, escríbelo como «actualizado, sin saber qué cambió» (puede ser un campo o una etiqueta).
   - **Comentarios nuevos:** `clickup_get_task_comments` en el producto y en las subtareas con responsable de los analistas; toma los de **fecha posterior a la última daily**. Para cada uno indica tarea, quién (por rol: Coordinador, analista), una o dos frases de qué dice y si **pide algo a alguien** (comentario asignado). Sin pegar datos personales: no copies nombres de funcionarios ni RUT que aparezcan en un comentario. Si no hay comentarios nuevos, escribe `sin comentarios nuevos`.
   - **Pendientes de respuesta:** cuenta los comentarios **asignados y sin resolver** por persona (aunque sean antiguos) y nombra el más reciente.
   - **Inconsistencias de etapa:** una tarea madre en una etapa más avanzada (por ejemplo `paso a prod`) con subtareas propias en una etapa anterior (`build`, `backlog`): avísalo.
2c. **Estado actualizado de las tareas de los cinco (agregado el 2026-12-03 a pedido del usuario; va en TODAS las dailys).** La daily debe traer los datos actualizados de las tareas de Victor y de los cuatro analistas, no solo lo que cambió.
   - Para cada persona (por id, como texto): `clickup_filter_tasks` con `assignees: [id]`, `include_closed: false`, `subtasks: true`, `fields: ["status","assignees","due_date","date_updated","list","tags","priority"]`, paginando hasta `has_more = false`. Sin `list_ids` (todo el espacio de trabajo). Una tarea con varios responsables entre los cinco aparece una vez por persona.
   - Guarda `planes/dailys/AAAA-MM-DD_tareas.csv` (UTF-8, separador «;», encabezado `persona;id;nombre;lista;estado;prioridad;vencimiento;actualizada;etiquetas;url`; `prioridad` = Urgente, Alta, Normal, Baja o Sin prioridad (ClickUp: urgent, high, normal, low, none), igual que los grupos de la vista «Prioridades Analítica» del Coordinador; fechas en hora de Chile). Si hay muchas tareas, puedes delegar la lectura y la escritura del CSV a un sub-agente de solo lectura y **verificar sus conteos** contra el total que da ClickUp.
   - Ejecuta `python herramientas/daily_tareas_xlsx.py --csv planes/dailys/AAAA-MM-DD_tareas.csv --hoy AAAA-MM-DD --horizonte AAAA-MM-DD [--previo planes/dailys/<día hábil anterior>_tareas.csv]`: genera `planes/dailys/AAAA-MM-DD_tareas.xlsx` (hojas Resumen, Próximos plazos, Cambios y una por persona) e imprime la tabla de resumen en Markdown.
   - En la daily agrega el bloque *Estado actualizado de las tareas* con esa tabla (abiertas, vencen hoy, hasta el horizonte, vencidas, actualizadas hoy, estancadas, por estado) y el enlace al Excel. Por persona nombra **las tareas que vencen hoy o dentro del horizonte y las que están en trabajo, ordenadas por prioridad (Urgente, Alta, Normal, Baja) y luego por fecha, como en la vista «Prioridades Analítica» del Coordinador**, e indica la prioridad de cada una (`build`, `en ejecución`, `en progreso`); el resto va en el Excel. Si la persona tiene más de ~40 abiertas, no las listes una por una en el texto.
   - Contrasta el CSV de hoy con el del día hábil anterior (hoja *Cambios*): tareas nuevas, cambiadas de estado o de plazo y ya no abiertas. Si no hay CSV previo, dilo: es la línea base.
2d. **Cumplimiento del plan de las 70 vistas (agregado el 2026-12-03 a pedido del usuario; inicio del plan: miércoles 2026-12-09).** El cumplimiento se mide **solo por el estado de las tareas en ClickUp**: una tarea del plan está cumplida cuando ClickUp la tiene cerrada.
   - Insumos: la línea base `planes/plan_vistas/linea_base_2026-12-03.csv` (143 tareas con fecha de 3-dic; no se edita), la configuración `planes/plan_vistas/config.json` (inicio, hitos, feriados y barras propuestas por persona) y el CSV de abiertas del paso 2c. Las tareas de la línea base que ya no aparecen abiertas son **cerradas o reasignadas**: confirma cada una con `clickup_get_task` (estado y `date_closed`) o con `clickup_filter_tasks` con `include_closed: true` y `date_closed_from` = última fecha registrada, y guarda `planes/dailys/AAAA-MM-DD_cerradas.csv` (`persona;id;nombre;estado;cerrada`) **acumulando** las ya conocidas. Si una tarea de la línea base no está ni abierta ni cerrada, el informe la marca «sin información».
   - Ejecuta `python -X utf8 herramientas/plan_vistas_seguimiento.py --hoy AAAA-MM-DD --abiertas planes/dailys/AAAA-MM-DD_tareas.csv --cerradas planes/dailys/AAAA-MM-DD_cerradas.csv`: deja en `planes/plan_vistas/` `AAAA-MM-DD_cumplimiento.xlsx`, `AAAA-MM-DD_gantt.xlsx` y `AAAA-MM-DD_gantt.pdf` (A3 horizontal, una fila por tarea y un color por persona, con las horas de jornada: lunes 9:00 a 16:00, martes y jueves 4,3 h (4 h de presentaciones de la dirección), miércoles 9:00 a 17:20 y viernes 9:00 a 14:30 (semana normal 29,5 h); color claro con ✓ = cerrada, rojo con ! = abierta y vencida; el dibujo está en `herramientas/plan_vistas_gantt.py`) e imprime el bloque Markdown.
   - En la daily agrega el bloque *Cumplimiento del plan de vistas* con esa tabla (% = cerradas entre las que ya debían estar hechas), las vencidas abiertas y las que vencen hoy, y el enlace al Excel y al Gantt. Antes del 9-dic el informe es la línea base: dilo. Si una fecha de ClickUp cambió frente a la línea base, el informe la cuenta como «fecha movida»: avísalo (el Coordinador pidió avisar antes de mover fechas). Si el Coordinador recalibra fechas el 11-dic, **no edites la línea base**: crea una nueva (`linea_base_AAAA-MM-DD.csv`) con su OK y anótalo en `planes/bitacora.md`.
3. **Bloqueos**: `clickup_filter_tasks` con `assignees`, `tags: ["bloqueada"]` y también por estado `bloqueada`, sin cerradas. Por persona. Indica que las tareas
   bloqueadas **de otras personas o sin responsable** (hay decenas, sobre todo en Vistas) quedan fuera de este seguimiento. **Desde cuándo** está bloqueada no se puede saber con
   `clickup_get_bulk_tasks_time_in_status` (el ClickApp "Total time in Status" no está habilitado, verificado 2026-11-26): pregunta al usuario por los que parezcan antiguos.
4. **Riesgos de plazo**: `clickup_filter_tasks` con `assignees`, `due_date_to` = horizonte, `include_closed: false`, `fields` con `due_date` y `assignees`.
   Separa: **vencen hoy o en los próximos 3 días hábiles** y **vencidas recientes** (últimos 7 días): nómbralas con su responsable. **Vencidas antiguas** (más de 14 días): solo conteo.
5. **Para el Coordinador**: revisa los cinco casos del traspaso y escribe solo lo que corresponda; si no hay nada, escribe `nada`.
   - Decisión de nivel A y caso técnico sin estándar documentado: las entradas del registro interno con estado `por levantar` o `levantado`. Si al leer las tareas ves señales de un caso que no está en el registro (un comentario que pide definir qué es dato personal, una anomalía nueva), **avísale al usuario** y no lo decidas tú.
   - Solicitud en riesgo de incumplir el SLA de entrega: tareas del paso 4 con plazo comprometido.
   - Pedido de cambio de prioridad de un solicitante o jefatura: **no se puede detectar desde ClickUp**; pregunta al usuario si hay alguno.
   - Bloqueo que depende de otra área (por ejemplo, Ingeniería de Datos) y supera 3 días hábiles: pregunta cuáles dependen de otra área y desde cuándo, porque ClickUp no lo dice.
6. **Entrega**, exactamente en este formato (cuatro líneas, en este orden, sin agregar otras). Dentro de cada línea, agrupa **por persona**:
   ```
   Daily · <día y fecha>
   - Avances: <qué se terminó desde la última daily; más los cambios de etapa de los productos y los comentarios nuevos relevantes (paso 2b)>
   - Bloqueos: <qué está detenido y por qué>
   - Riesgos de plazo: <qué solicitudes o vistas podrían atrasarse>
   - Para el Coordinador: <lo que requiere su decisión, o "nada">
   ```
   Cada línea en pocas frases; los nombres de tareas como enlaces markdown de ClickUp. No inventes motivos de bloqueo: si ClickUp no lo dice, escribe "motivo por confirmar".
   Después, **fuera del formato**, agrega solo las observaciones útiles para quien arma la daily: personas sin tareas abiertas, tareas estancadas, preguntas pendientes.
   Luego, **también fuera del formato**, agrega el bloque *Estado actualizado de las tareas* del paso 2c (siempre), el bloque *Cambios de etapa y comentarios nuevos* con el detalle del paso 2b, luego el bloque *Continuidad con la daily anterior* del paso 1b (qué sigue igual, qué se resolvió y qué es nuevo) y después el bloque *Responsabilidades del Senior* del paso 6b. Cierra con una sección *Preguntas para Victor* con lo que la skill no puede resolver sola.
6b. **Responsabilidades del Senior** (agregado el 2026-11-30, a pedido del usuario; no forma parte de las cuatro líneas que recibe el Coordinador). Sale del documento de traspaso del 2026-11-18. Tres puntos, cada uno en pocas frases:
   - **Revisiones de nivel B por atender:** tareas abiertas de los cuatro analistas (ids de arriba) que esperan la revisión del usuario. Busca por estado con `clickup_filter_tasks` (`assignees`, `include_closed: false`) y lista las que estén en un estado de revisión (por ahora **tres estados**, definidos por el usuario el 2026-11-30: `en revisión`, `qa dev` y `doc`; significan que la tarea espera la revisión del usuario como Senior. Se reducirán después si hace falta; no agregues otros sin preguntarle). Para cada una indica la lista, el estado y desde cuándo (`date_updated`), y clasifícala antes (A: gobernanza, la ve el Coordinador; B: técnica, la ve el usuario; C: cambio menor o hotfix, verificaciones automáticas). Si no hay ninguna, escríbelo: `ninguna en estado de revisión`. No sustituye preguntar al usuario si un analista le entregó algo fuera de ClickUp.
   - **Frentes de Senior:** las tareas abiertas **del usuario** agrupadas por responsabilidad: revisiones técnicas, decisiones técnicas (registro en `metodologia/escalamientos.md`), metodología (lista Políticas y Estándares `901414357385`), onboarding, soluciones técnicas (tablas de referencia `1800240000005191`, documentar, etiquetar y proteger datos) y calidad de datos (`901414357409`). Por frente: cuántas tareas abiertas hay y cuáles cambiaron desde la última daily (`date_updated`). Lo que no encaje en un frente se deja como "sin clasificar"; no lo fuerces.
   - **Reunión semanal:** la reunión semanal de 30 minutos con el Coordinador (bloqueos y pendientes) aún no tiene día fijado en el repositorio: pregunta al usuario si es hoy y, si lo es, arma esa lista con los bloqueos y los pendientes que dependen de otras áreas. El muestreo del nivel B lo maneja el Coordinador y **no es parte de este bloque** (decisión del usuario, 2026-11-30).
   - **SLA de entrega:** el SLA **no está definido** (el traspaso lo nombra sin valores; el usuario lo definirá). Hasta entonces, el riesgo de SLA se mide solo con el plazo de la tarea (paso 4); dilo así, sin inventar un umbral.
7. **Antes de enviarlo**: muéstraselo al usuario y pregunta si hay algo que ajustar. No lo publiques en ClickUp ni lo envíes tú.

## Límites
- ClickUp no dice por qué una tarea está bloqueada ni de quién depende; esa información la aporta el usuario.
- Alguien puede tener trabajo que no está asignado a su nombre en ClickUp (por ejemplo, responsable técnico en un campo o sin asignar); el seguimiento solo ve lo asignado.
- El bloque de responsabilidades del Senior (6b) es una herramienta del usuario: no se envía al Coordinador salvo que el usuario lo pida. Depende de una definición que aún falta, del usuario: el SLA. Los estados de revisión pendiente (`en revisión`, `qa dev`, `doc`) quedan así por ahora y se pueden reducir después.
- El resumen de la retro tiene otro formato (acuerdos y temas que requieren decisión del Coordinador); armarlo con esta misma fuente es posible, pero no está definido aquí.
