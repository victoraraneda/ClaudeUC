---
name: resumen-daily
description: Arma desde el tablero de ClickUp el resumen de la daily en cuatro líneas fijas (Avances, Bloqueos, Riesgos de plazo, Para el Coordinador) y chequea los cinco casos que se escalan al Coordinador. Úsala cuando el usuario diga "resumen de la daily", "prepara la daily", "qué le levanto al Coordinador" o al cerrar la retro. Solo lee ClickUp; no comenta ni mueve tareas.
---

# Resumen de la daily

Formato del traspaso al Analista Senior (2026-11-18): el Coordinador no asiste a la daily y recibe este resumen, **siempre en las mismas cuatro líneas**.
Solo **lee** ClickUp. No crees, muevas ni comentes tareas sin confirmación (regla del proyecto). Sin datos personales en el texto.

## Lecciones (leer antes y proponer después)
- **Antes de empezar:** lee [`LECCIONES.md`](LECCIONES.md).
- **Al terminar:** si aprendiste algo nuevo y verificable, propónselo al usuario y guárdalo **solo con su OK**.

## Parámetros (los supuestos están marcados "verificar" y se confirman con el usuario la primera vez)
- **Listas del tablero** (verificar que son las que revisa la daily): Productos base `901414418086`, Vistas `901414357696`,
  Servicios API `901414357691`, Pipelines `901414357700`, Revisiones `901414381313`, Soporte y Mantenciones `901414357708`.
- **Estados cerrados** (cuentan como avance al cerrarse): `complete`, `entregada`, `completada`.
- **Bloqueo:** tarea abierta con la etiqueta `bloqueada` o en estado `bloqueada`. El estado `inconsistencia` de Vistas: **verificar** si cuenta como bloqueo.
- **Riesgo de plazo:** tarea abierta vencida, o que vence dentro de los próximos **3 días hábiles** (**verificar** el umbral; el SLA de entrega no tiene valores definidos).
- **Días hábiles:** lunes a viernes; no considera feriados (avisar si cae uno en el período).
- **Etiquetas para escalar** (aún no existen en ClickUp; **crearlas requiere el OK del usuario**): `nivel_a` (gobernanza de datos) y `sin_estandar` (caso sin estándar documentado).

## Pasos
1. **Fecha y hora**: llama a `clickup_get_user` y usa su `current_time` (no el reloj propio). La "última daily" es el día hábil anterior.
2. **Avances**: `clickup_filter_tasks` sobre las listas, con `date_closed_from` = día de la última daily y `fields` mínimos (`status`, `list`).
   Resume por lista con conteos y nombra las 3 a 5 tareas más relevantes.
3. **Bloqueos**: `clickup_filter_tasks` con `tags: ["bloqueada"]` (y por estado `bloqueada` si la lista lo tiene), sin tareas cerradas.
   Muchas tareas pueden estar bloqueadas a la vez (en Vistas hay decenas): resume **por lista con el conteo**, y destaca solo las que llevan más tiempo
   o las que bloquean entregas con plazo. **Desde cuándo** está bloqueada no se puede saber con `clickup_get_bulk_tasks_time_in_status` (el ClickApp
   "Total time in Status" no está habilitado en este espacio, verificado 2026-11-26): usa `date_updated` solo como pista y **pregunta al usuario** por los bloqueos que parezcan antiguos.
4. **Riesgos de plazo**: `clickup_filter_tasks` con `due_date_to` = hoy más 3 días hábiles, `include_closed: false` y `fields` con `due_date` y `assignees`.
   El tablero tiene muchas tareas vencidas hace meses y sin responsable (Pipelines, Revisiones, Servicios API): **no las listes una a una**. Separa en tres:
   - **Vencen hoy o en los próximos 3 días hábiles**: nómbralas con su responsable.
   - **Vencidas recientes** (últimos 7 días): nómbralas.
   - **Vencidas antiguas** (más de 14 días): solo un conteo por lista, como observación de higiene del tablero; el usuario decide si corresponde mencionarlas.
5. **Para el Coordinador**: revisa los cinco casos del traspaso y escribe solo lo que corresponda; si no hay nada, escribe `nada`.
   - Decisión de nivel A (gobernanza de datos): tareas con la etiqueta `nivel_a`.
   - Caso técnico sin estándar documentado: tareas con la etiqueta `sin_estandar`.
   - Solicitud en riesgo de incumplir el SLA de entrega: tareas del paso 4 con plazo comprometido.
   - Pedido de cambio de prioridad de un solicitante o jefatura: **no se puede detectar desde ClickUp**; pregunta al usuario si hay alguno.
   - Bloqueo que depende de otra área (por ejemplo, Ingeniería de Datos) y supera 3 días hábiles: de los del paso 3, los que llevan más de 3 días hábiles
     en bloqueo; **pregunta cuáles dependen de otra área**, porque ClickUp no lo dice.
6. **Entrega**, exactamente en este formato (cuatro líneas, en este orden, sin agregar otras):
   ```
   Daily · <día y fecha>
   - Avances: <qué se terminó desde la última daily>
   - Bloqueos: <qué está detenido y por qué>
   - Riesgos de plazo: <qué solicitudes o vistas podrían atrasarse>
   - Para el Coordinador: <lo que requiere su decisión, o "nada">
   ```
   Cada línea en una o dos frases; los nombres de tareas como enlaces markdown de ClickUp. No inventes motivos de bloqueo: si ClickUp no lo dice, escribe "motivo por confirmar".
7. **Antes de enviarlo**: muéstraselo al usuario y pregunta si hay algo que ajustar. No lo publiques en ClickUp ni lo envíes tú.

## Límites
- ClickUp no dice por qué una tarea está bloqueada ni de quién depende; esa información la aporta el usuario.
- El resumen de la retro tiene otro formato (acuerdos y temas que requieren decisión del Coordinador); armarlo con esta misma fuente es posible, pero no está definido aquí.
