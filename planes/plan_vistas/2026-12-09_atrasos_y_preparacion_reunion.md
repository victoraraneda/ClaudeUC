# Tareas con atraso y preparación de la reunión del 11 de diciembre (plan de las 70 vistas)

9 de diciembre de 2026 · Propuesta para tu revisión. Datos leídos de ClickUp (solo lectura); no se movió, comentó ni cerró nada. Alcance: solo el paso de las vistas a Databricks y los productos que las vistas necesitan.

## 1. Cuatro tareas con atraso

Hoy hay **4 tareas abiertas y vencidas** (plazo 4-dic, 1 día hábil de atraso: el 7 no se trabajó y el 8 fue feriado). Ninguna es un olvido: las cuatro dependen de otra cosa. Esto es lo que falta en cada una y lo que propongo.

| # | Tarea | Responsable | Por qué está atrasada | Qué hay que hacer | Fecha propuesta |
|---|---|---|---|---|---|
| 1 | [Depositar en SFTP — cubo_derechos_autor_pa](https://app.clickup.com/t/1k59w4vgh7r) | Victor | La vista debe estar en producción antes de depositar. El QA PROD ya se cerró el 4-dic; la vista está en `paso a prod` y tu comentario del 3-dic dice que la solicitud a Ingeniería «ya está en envío». | Preguntar a Ingeniería si la vista ya pasó a producción. Si pasó, pedir el depósito (el correo del Coordinador supone 1 o 2 días). Si no, pedir la fecha. | 11-dic, si hoy o mañana pasa a producción |
| 2 | [Depositar en SFTP — cubo_derechos_obtentor_pa](https://app.clickup.com/t/1k59w4vgh7u) | Victor | Igual que la anterior (mismo motivo y mismo comentario). | Se pide junto con la anterior, en un solo mensaje. | 11-dic, junto con la 1 |
| 3 | [INCIDENCIA - No llegan académicos a Silver](https://app.clickup.com/t/1k59w4veke7) (Urgente) | Victor, con Ingeniería | El caso está con Ingeniería desde el 30-nov. El 2-dic dejaste tu revisión en producción (231 solicitudes del reporte de origen: 228 con RUT, 164 coinciden en los 4 campos y 67 no) y aclaraste que el reporte es del 25-sep, por lo que hace falta una extracción actual. **El Coordinador respondió el 3-dic con 4 preguntas y en ClickUp no hay respuesta.** | Responder las 4 preguntas (ver sección 2) y fijar con Ingeniería cuándo llega la extracción actual del origen. Afecta a las vistas `decreto_pa` y `decreto_acceso_academico_pa`. | Responder el 9 o 10-dic; fecha de cierre la fija la extracción de Ingeniería |
| 4 | [Build de Personas](https://app.clickup.com/t/86bb1qa31) (Normal) | Belén | El producto Personas ya está en `paso a prod` y la solicitud de paso se cerró el 4-dic, pero esta subtarea sigue en `build` y no tiene comentarios. Es un desorden de estado o falta trabajo: no se sabe cuál. | Preguntar a Belén hoy: si el build está terminado, que la cierre; si falta algo, que diga qué y cuánto. De esta tarea depende la vista `persona_pa` (Construir el 23-dic). | Respuesta hoy; cierre el 10-dic |

**Regla de la skill y del correo:** una fecha no se mueve sin avisar antes al Coordinador. Por eso propongo que el aviso del 11-dic incluya estas cuatro con su nueva fecha, y que antes de eso no se cambie nada en ClickUp.

### Borrador para la tarea 3 (respuesta al Coordinador)
Solo con lo que ya está medido; lo que falta va marcado.
- **¿Se sigue rompiendo la PK por ids duplicados?** Sin dato nuevo en ClickUp: **verificar** con Benjamín (Ingeniería) y con una consulta de solo lectura del contador de ids repetidos.
- **¿Cuántos datos faltan en la PCD frente al origen?** Medido el 2-dic contra el reporte del 25-sep: de 231 solicitudes, 3 no tienen el RUT en `decrees_requests` y solo 43 lo tienen en `decrees_dn_current`; en Gold 162 coinciden. **Falta la extracción actual del origen** para dar la cifra de hoy.
- **¿Cuántos datos tienen problemas?** 67 solicitudes no coinciden en los 4 campos; 54 de ellas difieren solo en la fecha de término.
- **¿Cuáles son los próximos pasos?** (1) Ingeniería entrega la extracción actual; (2) se repite la comparación con esa extracción; (3) se define qué se corrige en Silver y qué en Gold.

## 2. Preparación de la reunión del 11-dic

**Qué es la reunión:** el Coordinador revisará el avance y recalibrará las fechas. Del inicio del plan al 11-dic hay **3 días de trabajo (9, 10 y 11)**, 22 horas de jornada por persona; el 7 y el 8 no se trabajaron. Por eso el material tiene que ser corto y salir de lo ya medido. **Verificar** la hora de la reunión.

### 2.1 Qué se lleva
1. **Estado al 9-dic** (de ClickUp): 138 tareas con fecha, 20 cerradas, 15 de las 19 que ya debían estar hechas (79 %), 4 vencidas (las de la sección 1). Fuente: [Gantt](2026-12-09_gantt.pdf) y [cumplimiento](2026-12-09_cumplimiento.xlsx).
2. **El problema de fondo:** solo 29 de las 70 vistas tienen pasos y fecha; 41 no (25 bloqueadas, 14 en `inconsistencia`, 2 libres) y ningún paso pasa del 7-ene frente a la meta del 29-ene.
3. **El calendario real:** 21 al 23-dic con la mitad de capacidad (el 23 hasta el mediodía; 24 y 25 libres) y el 31-dic hasta el mediodía. Hoy hay tareas con fecha el 24-dic (día libre) que hay que mover.
4. **Las dependencias con productos:** Proyectos, Proyectos de creación artística, Personas, Decretos, Contratos y Estaciones Regionales; qué vista depende de cuál y en qué estado está el producto.

### 2.2 Qué se le pide decidir al Coordinador
Solo lo que afecta a las vistas, en este orden:
1. **Fechas de las 41 vistas sin plan,** o aclarar que la meta del 29-ene es para las 29 con plan (mejora M-1).
2. **Dueño de las 43 vistas sin responsable** (propuesta por grupo de cliente en el plan).
3. **Nuevas fechas de lo atrasado** (sección 1) y de lo que cae el 24-dic.
4. **Cuándo se pasa el paso a PROD de cada vista:** solo después de que su producto esté en producción (M-3).
5. **Qué significa «entregada»:** QA PROD aprobado, documentación hecha y depósito verificado (M-6).
6. **Prioridades:** que Urgente sea para los productos que desbloquean vistas (M-7).

### 2.3 Qué se prepara y cuándo (solo vistas)
| Día (horas de jornada) | Qué | Quién | Entregable |
|---|---|---|---|
| Miércoles 9-dic | Responder hoy el atraso de Belén (tarea 4) y la consulta a Ingeniería por las dos vistas de derechos (tareas 1 y 2). Abrir la matriz vista → producto → estado del producto → causa del bloqueo. | Victor; Belén | Mensajes enviados; matriz abierta con las 70 vistas |
| Miércoles 9-dic | Cada analista escribe la causa de cada vista bloqueada que tiene asignada (Ignacio 4, Belén 2, Karina 1). | Ignacio, Belén, Karina | Causa en una línea por vista |
| Jueves 10-dic (8,3 h) | Matriz versión 1 (primero las vistas con producto crítico); propuesta de fechas para las 41 vistas; estimación de esfuerzo por analista; responder las preguntas del Coordinador sobre la incidencia. | Victor; analistas | Matriz v1; tabla de fechas; respuesta en la tarea 3 |
| Jueves 10-dic | Checklist único de QA para vistas (una página). | Victor | Checklist; Patricio lo usa desde el 14-dic |
| Viernes 11-dic (5,5 h) | Reunión: llevar 2 páginas (estado y atrasos; decisiones pedidas con la propuesta de fechas). Después: anotar acuerdos y actualizar fechas en ClickUp **solo con el OK del Coordinador**. | Victor, Coordinador | Plan recalibrado |

### 2.4 Lo que no se alcanza (se presenta como pendiente)
- La matriz completa de las 70 vistas (la versión completa queda para el 16-dic).
- Fechas firmes de las vistas bloqueadas sin causa conocida: se informa qué falta y quién lo responde.
- La definición de plazos con Ingeniería para depósitos: hasta que haya respuesta de Ingeniería, el depósito de derechos de autor y de obtentor es la prueba real de cuánto demora.

## 3. Qué necesito de ti
1. ¿Mantengo las fechas propuestas (11-dic para los depósitos) o prefieres otra?
2. ¿Confirmas la hora de la reunión del 11-dic y quién asiste además del Coordinador?
3. ¿Quieres que redacte el mensaje a Belén y la consulta a Ingeniería (tareas 1, 2 y 4) y el borrador de la respuesta de la tarea 3 para publicarlo? No publico nada sin tu OK.
