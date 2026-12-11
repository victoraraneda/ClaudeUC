# Lecciones de resumen-daily

Qué se aprendió al armar el resumen de la daily. **Léelo antes de empezar.**

## Cómo se mantiene
- Al terminar, propón al usuario las lecciones nuevas (una frase de regla, el motivo con su evidencia y la fecha). **No las guardes sin su OK.**
- Solo entran lecciones **verificadas** (con un conteo, una consulta o un archivo que las respalde). Nada que sea una sospecha.
- Sin datos personales: ni RUT, ni nombres, ni correos, ni filas.
- Si una lección deja de ser cierta, se corrige o se borra.

## Lecciones

### 1. Con tantas tareas bloqueadas, el resumen debe ir por conteos
En seis listas operativas había 36 tareas con la etiqueta `bloqueada` a la vez (32 en Vistas y 4 en Productos base), y **ninguna está asignada a las cinco personas seguidas** (no verifiqué si tienen otro responsable o ninguno). Listarlas una por una haría ilegible la daily: resume por persona, y las bloqueadas de otras personas déjalas como observación aparte. *(2026-11-26, prueba con el tablero real)*

### 2. No se puede medir el tiempo en estado: falta un ClickApp
`clickup_get_bulk_tasks_time_in_status` falla porque el ClickApp "Total time in Status" no está habilitado. Sin eso no se sabe desde cuándo está bloqueada una tarea ni si pasó de 3 días hábiles; hay que preguntarlo al usuario o pedir al administrador que lo habilite (Settings, ClickApps). *(2026-11-26)*

### 3. Muchas tareas vencidas hace meses inflarían la línea de riesgos
En seis listas había 30 tareas abiertas con plazo vencido o próximo; la mayoría vencieron entre marzo y octubre y 20 de las 30 no tienen responsable. Los riesgos reales eran 5. Separa lo vigente de lo antiguo y deja lo antiguo como conteo. *(2026-11-26)*

### 4. Los avances pueden incluir tareas registradas ya cerradas
Las tareas que se cargan al ClickUp como trabajo histórico ya vienen cerradas y cuentan como "avance" del día en que se crearon (el 25-11 entraron 11 así para las cinco personas seguidas). Si el resultado parece inflado, pregunta al usuario si esas cuentan. *(2026-11-26)*

### 5. Busca a las personas por id: hay nombres que se parecen
"Karina" coincide con Karina Castro y Karina Oportus; "Patricio Alarcón" con Patricio Elías y con María Paz Alarcón; "Ignacio" con cinco personas. Resuelve siempre con `clickup_get_workspace_members` y guarda el id. Una persona sin tareas abiertas (Ignacio Marín el 26-11, con 17 tareas todas cerradas) no es un error de búsqueda. *(2026-11-26)*

### 6. Hay listas del orden anterior con nombres repetidos, y sus tareas están estancadas
Existen dos listas llamadas "Productos base" (`901414418086` y `901408157795`) y dos "Revisiones" (`901414381313` y `901410919477`), más Migración PCD, Hotfixs y Rectificaciones. El usuario confirmó que siguen vigentes. 21 de las tareas abiertas de Victor están ahí: ninguna tiene fecha de vencimiento y la última actualización de cada una es de entre noviembre de 2024 y mayo de 2026 (más de seis meses). Identifica estas listas siempre por id, y trata lo que no se mueve hace más de 60 días como conteo de tareas estancadas. *(2026-11-26)*

### 7. El nombre del estado cerrado cambia según la lista
Los estados cerrados son `complete`, `completada`, `entregada` (en Vistas) y `completadas` (en Necesidades de datos); en listas antiguas `entregada` aparece como abierto. No dependas del nombre: usa `include_closed` y `date_closed_from`. *(2026-11-26)*

### 8. Una tarea compartida entre dos personas se cuenta dos veces
Una tarea asignada a dos personas aparece en las abiertas y en las cerradas de cada una: en los conteos por persona suma dos veces y, al verificar los CSV que arma un sub-agente, hay que deduplicar por id. Evidencia: «QA DEV — cubo_especialidades_medicas_pa» figuraba en Ignacio y en Patricio (15 registros de cierre = 14 tareas, 2026-12-10).

### 9. Una tarea reasignada y cerrada el mismo día parece una salida sin cierre
Si una tarea cambia de responsable y se cierra el mismo día, sale de las abiertas de la persona anterior sin cierre propio y aparece cerrada a nombre de la persona nueva. Antes de decir «reasignada sin cerrar», cruza por id contra las cerradas del día de todas las personas. Evidencia: 7 «Paso a PROD — *_ciencias_2030» salieron de las abiertas de Victor el 10-12 y están cerradas por Ignacio entre las 17:54 y las 18:02 (2026-12-11).

## Propuestas pendientes de OK
_(ninguna)_
