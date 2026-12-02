# Plan para cerrar la incidencia de decretos

> **2026-12-02: el alcance se redujo a solo `silver_prod`.** Ver `planes/plan_decretos_solo_silver_prod_2026-12-02.md` (versión 3). Este documento queda como historial; lo de Gold y Dev contra Prod ya no aplica.

2026-12-01 · Victor Araneda (lidera) · Tarea madre [Decretos](https://app.clickup.com/t/86b8trvvp) (en `qa prod`, con la etiqueta `bloqueada`) · Subtarea [INCIDENCIA - No llegan académicos a Silver](https://app.clickup.com/t/1k59w4veke7) (urgente, asignada a Victor) · **Plazo que pide el Coordinador: viernes 4 de diciembre**

## 1. Qué se pidió
Comentario del Coordinador del 1-12 (te asignó el cierre; dijo que el problema de consumo de la API del sistema de origen ya se corrigió, pero quedan inconsistencias):

| # | Tarea | Entrega |
|---|---|---|
| T1 | Consolidar las inconsistencias que siguen abiertas, incluidos los `id_decreto` duplicados, y confirmar con Karina e Ingeniería cuáles quedan | Lista única de inconsistencias abiertas, cada una con dueño y estado |
| T2 | Verificar con Ingeniería que Silver tenga lo mismo que el sistema de origen, y comparar los conteos entre Dev y Prod | Cuadro de conteos y diferencias, y confirmación de Ingeniería |
| T3 | Coordinar con Karina Oportus y Patricio Alarcón la corrección y la revisión QA de lo que corresponda | Qué se corrige, quién, y resultado del QA |
| T4 | Informar el estado y qué falta para cerrar la incidencia | Comentario en la tarea, antes del viernes 4 |

Dos cosas a notar: la subtarea de la incidencia tiene **fecha de vencimiento hoy 1-12**, mientras el Coordinador dio el viernes 4: conviene pedirle que confirme cuál vale; y la tarea madre tiene la etiqueta `bloqueada` sin que esté claro por qué. Tú ya respondiste que le darías seguimiento en la misma tarea.

## 2. Dónde estamos hoy (línea base, solo lecturas del 1-12)
**Dev contra Prod ya coincide.** Resumen de lo medido hoy:

| Qué | Dev | Prod | Diferencia |
|---|---|---|---|
| `silver.decretos.decrees_requests` (filas) | 107.907 | 107.907 | 0 |
| `silver.decretos.decrees_dn_current` (filas) | 2.159 | 2.159 | 0 |
| Filas de silver en un ambiente y no en el otro (por clave: decreto, RUT, unidad, fechas, estado, categoría) | — | — | 0 en ambos sentidos y en las dos tablas |
| `gold.academico.decretos` (filas) | 95.131 | 95.131 | 0; mismos pares (id_decreto, rut) en ambos |

Eso cierra lo que Karina documentó el 15-oct (28 filas de diferencia en gold; `decrees_dn_current` con 9.336 en Dev y 1.986 en Prod).

**Lo que sigue abierto:**
- **`id_decreto` repetido con distinto RUT:** 128 códigos de decreto en silver (Dev y Prod) y 128 `id_decreto` en gold. La llave compuesta (`id_decreto` + RUT + unidad académica) no tiene duplicados, así que cumple como PK, pero el `id_decreto` solo no es único. En los comentarios figuraban 21 (31-ago) y 17 (28-oct): **verificar si es el mismo criterio de conteo**.
- **Reporte de origen contra silver** (hoja «No están en silver (231)», comparada por RUT, categoría, planta y fecha fin): 164 coinciden en los 4 campos; 67 no (56 solo en fecha fin, 4 en categoría+planta+fecha, 3 solo en categoría, 3 con RUT ausente, 1 en categoría+fecha). Detalle en `planes/decretos_no_coinciden_2026-12-01.xlsx`.
- **Análisis anterior** (`planes/decretos_planteamiento_y_pauta_ingenieria.md`, reporte con última solicitud del 25-09): 283 solicitudes con otro RUT en silver, 2.724 «Firmadas» en el reporte y «Aprobado Nivel III» en silver, 240 del reporte que no llegan a silver (215 rectificaciones firmadas) y 459 de silver que el reporte no trae.
- **`decrees_dn_current`:** de los 7 decretos firmados con fecha fin posterior a hoy, 5 no aparecen ahí. Por verificar la regla con que se arma esa tabla.

## 3. Plan por tarea

### T1 · Consolidar las inconsistencias (hoy y mañana)
1. Armar la lista única (sección 4) con lo que ya sabemos; marcar cada fila como «abierta», «por confirmar» o «cerrada».
2. Mandar la lista a Karina e Ingeniería (Benjamín está viendo el caso desde el 30-11) para que confirmen cuáles siguen y cuáles ya no.
3. Para los `id_decreto` repetidos: sacar los 128 códigos, medir cuántos siguen repetidos en el origen (Ingeniería) y decidir con el Coordinador entre corregir en origen o construir un identificador único (opción que ya planteó el 31-ago).
- **Listo cuando:** cada inconsistencia tiene estado confirmado y un dueño.

### T2 · Silver contra origen y Dev contra Prod (mañana y jueves)
1. **Dev contra Prod:** ya medido hoy (sección 2). Repetir el jueves, porque las cargas se actualizan, y dejar el cuadro en la tarea.
2. **Silver contra origen:** hay que pedir a Ingeniería una extracción actual del sistema de origen (conteos por tipo de decreto, por estado y por año, y la lista de claves) o ejecutar con ellos una comparación por clave. Sin esa extracción solo podemos comparar contra el reporte del 25-09, que es antiguo.
3. Resolver las preguntas abiertas con Ingeniería: ¿las rectificaciones deberían llegar por el endpoint? ¿cómo se asigna la persona cuando hay más de una? ¿por qué faltan los decretos firmados con fecha futura en `dn_current`?
- **Listo cuando:** Ingeniería confirma por escrito que Silver coincide con el origen, o lista las diferencias con causa.

### T3 · Corrección y QA con Karina y Patricio (jueves)
1. Con la lista confirmada, separar lo que corrige **Ingeniería (origen o carga)**, lo que corrige **Karina (lógica del producto en gold)** y lo que **no se corrige** (se documenta).
2. Karina corrige en dev y deja el resultado en la tarea; Patricio repite los QA que fallaban (QA-01, QA-04, QA-06, QA-19) y el de conteos entre ambientes.
3. Lo corregido en dev pasa a Ingeniería con el commit y la solicitud de paso a prod, como siempre.
- **Listo cuando:** cada corrección tiene su QA o una decisión de no corregir.
- **Ojo con la carga de trabajo:** Karina tiene en `build` el producto de proyectos de creación artística y Patricio tiene pendiente el QA PROD de Personas.

### T4 · Informe de estado (viernes)
1. Publicar en la tarea un comentario con: qué se verificó, cuáles inconsistencias siguen abiertas, qué corrige quién y la fecha, y qué falta para cerrar (borrador en la sección 6).
2. **No lo publico yo**: lo apruebas y lo publicas tú.

## 4. Lista inicial de inconsistencias
| # | Inconsistencia | Evidencia | Estado | Dueño |
|---|---|---|---|---|
| I-1 | `id_decreto` repetido con distinto RUT | 128 hoy (21 el 31-ago; 17 el 28-oct) | Abierta | Ingeniería (origen) y Karina (identificador único) |
| I-2 | Decretos del reporte de origen que no están en silver por RUT, categoría, planta y fecha fin | 67 de 231; 56 solo en fecha fin; 12 de esos por exactamente un día | Abierta; pide extracción de origen | Ingeniería |
| I-3 | RUT distinto entre reporte y silver | 283 (reporte del 25-09) | Por confirmar si persiste | Ingeniería |
| I-4 | Estado distinto: «Firmada» en el reporte y «Aprobado Nivel III» en silver | 2.724 (reporte del 25-09) | Por confirmar | Ingeniería |
| I-5 | Rectificaciones firmadas que el endpoint no entrega | 215 de 240 faltantes (reporte del 25-09) | Abierta | Ingeniería y área de origen |
| I-6 | Decretos firmados con fecha fin futura ausentes de `decrees_dn_current` | 5 de 7 | Por verificar la regla | Ingeniería |
| I-7 | Calidad del dato en origen: fechas inconsistentes (129 con fin menor que inicio, 28 «Vigente» con fecha pasada, un año 0025) y nulos | Comentarios QA de agosto-octubre | Por confirmar si siguen | Karina y Patricio |
| I-8 | Decretos que no llegaban a gold (casos 119106 y 113348) | Comentarios del 28-oct y 1-nov | Cerradas (resueltas) | — |

## 5. Calendario
| Día | Qué |
|---|---|
| **Martes 1-12 (hoy)** | Línea base (hecha); lista de inconsistencias; mensajes a Karina, Ingeniería y Patricio |
| **Miércoles 2-12** | Reunión corta con Ingeniería (Benjamín): extracción del origen, rectificaciones, `dn_current`; Karina confirma qué persiste |
| **Jueves 3-12** | Se acuerda qué se corrige y quién; Patricio repite QA de lo corregido; se repiten los conteos entre ambientes |
| **Viernes 4-12 (mañana)** | Informe a Vicente Quintero con estado y qué falta |

El viernes difícilmente quedará todo corregido y con QA: lo realista es entregar el **estado, las diferencias confirmadas y un plan fechado** de lo que falte.

## 6. Mensajes sugeridos (borradores, sin enviar)
**A Karina:** «Karina, el Coordinador me encargó cerrar la incidencia de decretos antes del viernes. ¿Puedes confirmarme cuáles inconsistencias siguen abiertas según tu última revisión (id_decreto repetidos, fechas inconsistentes, nulos)? Adjunto una lista inicial para que la corrijas o completes.»

**A Ingeniería (Benjamín):** «Necesito confirmar dos cosas para cerrar la incidencia: (1) que `decrees_requests` y `decrees_dn_current` de Silver tengan lo mismo que el sistema de origen: ¿me pueden dar una extracción actual con conteos por tipo de decreto, estado y año, o comparar por clave conmigo?; (2) por qué el endpoint no entrega las rectificaciones firmadas y por qué 5 decretos firmados con fecha fin futura no están en `decrees_dn_current`. Dev y Prod de Silver ya coinciden en filas.»

**A Patricio:** «Patricio, cuando Karina deje corregido lo que corresponda, ¿puedes repetir los QA 1, 4, 6 y 19 y la comparación de conteos entre Dev y Prod? Te aviso la fecha el jueves.»

**Borrador del informe para Vicente (viernes):**
> Estado de la incidencia de decretos al [fecha]. Verificado: Silver Dev y Prod coinciden (107.907 y 2.159 filas, sin diferencias por clave) y Gold Dev y Prod coinciden (95.131 filas). Abierto: [lista de inconsistencias confirmadas con dueño y fecha]. Pendiente de Ingeniería: [extracción del origen / respuesta sobre rectificaciones y `dn_current`]. Para cerrar falta: [lista]. Próxima revisión: [fecha].

## 7. Criterio de cierre de la incidencia
- [ ] Ingeniería confirma que Silver coincide con el origen (o las diferencias están explicadas).
- [ ] Conteos de Dev y Prod coinciden en Silver y Gold (hoy sí).
- [ ] Los `id_decreto` repetidos están resueltos (corregidos en origen o con identificador único) o aceptados por el Coordinador.
- [ ] Cada inconsistencia abierta tiene corrección con QA, o una decisión escrita de no corregir.
- [ ] El Coordinador recibe el informe de estado y da el visto bueno.

## 8. Preguntas para ti
1. ¿Vale el plazo del viernes 4 o el vencimiento de hoy 1-12 de la subtarea?
2. ¿Por qué la tarea madre tiene la etiqueta `bloqueada`? ¿se levanta al cerrar la incidencia?
3. ¿Quieres que cree subtareas en ClickUp para T1 a T4? (Creo o muevo tareas solo con tu OK.)
4. ¿Con quién agendamos la reunión con Ingeniería del miércoles?
