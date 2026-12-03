# ref_personas (86bcty5at) - paquete de calidad

Fuente: lectura ClickUp (2026-12-02). Solo lectura. Roles inferidos se marcan «(rol inferido)».

## 1. Identificación
- Nombre: ref_personas. Id: 86bcty5at. Lista: «Tablas de referencia» (Operación Continua). Creador: Belén Zelada Alzamora.
- Estado: paso a prod. Tags: ready_for_pull. Prioridad: urgente. Sin asignados en la tarea madre. Creada 2026-10-28; última actualización 2026-11-23.
- Tipo de producto: Tabla de referencias. Tipo de trabajo: Producto de datos. Nivel de calidad = Sin evaluar; Nivel de gobernanza = Sin evaluar. No tiene campos de etapa del producto, criticidad, data owner, data steward ni dominio.
- Tabla Gold: `gold_dev.gobernanza.ref_personas` y `gold_prod.gobernanza.ref_personas`. Actualización: mensual, primer sábado de cada mes, 1:00.
- La tarea usa estructura distinta a «Productos base» (sin plantilla de secciones Intake/Spec/Build/QA/Gate): Requerimiento, Criterios de aceptación (2.1-2.7) y Definition of Done.

## 2. Responsables
No hay responsables por sección (la tarea no usa la plantilla). Subtareas:
| Subtarea | Estado | Asignado | Vencimiento |
|---|---|---|---|
| Definición | complete | Vicente Quintero | sin fecha |
| Desarrollo | backlog | Belén Zelada Alzamora | sin fecha |
| QA DEV | backlog | sin asignado | sin fecha |
| Pedir paso a PROD | backlog | sin asignado | sin fecha |
| QA PROD | backlog | sin asignado | sin fecha |

## 3. Spec resumida
- Requerimiento: tabla de referencia que unifica en un registro por persona los identificadores de BUK, Banner y Saturn, con el RUT como clave (PK), normalizado y sin duplicados; incluye también «sistema de nombramientos» para académicos con decretos que coincidan con BUK (se menciona en el requerimiento; no aparece como columna ni fuente).
- Granularidad: una fila por RUT. PK: rut. («Qué entra / qué no entra» no está declarado como sección; hay reglas de selección por sistema.)
- Columnas (nombre, tipo, sensibilidad): rut STRING (Personal), dv STRING (Personal; la «k» en minúscula), huello_registro STRING (Normal; hash sobre id_buk, pidm, cod_pers), id_buk BIGINT (Normal), cod_pers BIGINT (Normal, Banner), pidm BIGINT (Normal, Saturn). Sin tags de clasificación.
- Casos especiales: la persona puede no existir en los tres sistemas; el identificador faltante queda NULL.
- Fuentes: BUK (`silver_dev.buk.employees`, `employees_job`, `current_job`), Saturn (`silver_dev.saturn.spriden`), Banner (`silver_dev.uc_banner.pers`). Reglas de depuración por sistema (una fila por RUT, criterios de desempate, exclusión de 9 ids de prueba de Saturn).
- Vocabularios controlados: no declarados. Clasificación de seguridad del producto, RLS y column masking: no declarados (solo sensibilidad por columna).
- Reglas de calidad QA-xx con dimensión y umbral: NO existen como tabla; la sección 2.5 pide validar completitud, consistencia de RUT y unicidad de códigos, sin umbrales.
- 2.6 Pipeline estándar; 2.7 Tasa de actualización; Definition of Done: disponible en `gold_prod.gobernanza.ref_personas` y flujo de mantención definido en la tarea.

## 4. QA realizados
- Sección «Validación QA en DEV (13-11-2026)» dentro de la descripción (sin puntajes por dimensión ni veredicto formal):
  - Total de datos: 488,887; sin RUT nulos (filtrados en código); id_buk nulos: 462,742; pidm nulos: 1,704; cod_pers nulos: 336.
  - Consistencia de RUT: sin puntos, guiones ni duplicados; 239 registros de Saturn con RUT que inician con letra «A»; 64,390 registros con menos de 7 dígitos en RUT.
- Subtarea «QA DEV»: backlog, sin asignado, sin Definition of Done visible; no está completa.
- Comentario 2026-10-07 (Patricio Alarcón Cozano): revisó que la tabla pasó correctamente a prod y está validada. Subtareas «Pedir paso a PROD» y «QA PROD» en backlog.

## 5. Build, Documentación y Gate
- Build/Desarrollo: subtarea Desarrollo en backlog (Belén Zelada Alzamora); la descripción documenta fuentes y reglas de negocio de construcción (2.4). Sin enlace a notebook ni resultado de ejecución declarado.
- Documentación: sin sección; los comentarios indican que quedan pendientes puntos de documentación (ver 6). Sin fecha de publicación en UC.
- Gate de Gobernanza: sin sección ni veredicto. El Coordinador (Vicente Quintero, comentario 2026-09-23) aprueba el paso a PROD con documentación pendiente.

## 6. Comentarios (todos, cronológico; 4 comentarios + 1 respuesta en hilo). Subtareas consultadas (Desarrollo, QA DEV): sin comentarios.
Roles: Vicente Quintero = Coordinador (rol inferido); VICTOR MANUEL ARANEDA SEPULVEDA = analista/Senior (rol inferido); Patricio Alarcón Cozano = rol no declarado.
1. 2026-09-09, Victor: «2.3» define valores para países «No informado» (pais_id -1, nombres, ISO NULL); «2.4» fuentes de países: Banner y Portafolio; tabla de ingesta manual; apoyo de IA para identificar relaciones. Sin asignado.
2. 2026-09-23, Vicente: pregunta la fuente de nombres en español, inglés y códigos ISO, y el procedimiento de mantención ante cambios en la lista de países. Asignado a Victor (por Vicente); NO resuelto (marca); 1 respuesta.
   - Respuesta en hilo, 2026-10-19, Victor: fuente oficial listado de países de la ONU y ISO 3166-1; revisiones «semestrales trimestrales» de `uc_banner.pais`, `saturn.stvnatn` y listado de portafolio; agregar manualmente en el SQL de países del VDP de `ref_paises`.
3. 2026-09-23, Vicente: quedan pendientes los puntos de documentación del comentario anterior; aparte de eso, aprueba el paso a PROD de esta tabla de referencias. Sin asignado.
4. 2026-10-07, Patricio Alarcón Cozano: revisó que la tabla pasó a prod y ya está validada. Sin asignado.
Cronología real: 09-09, 09-23 (dos), 10-07, 10-19 (respuesta en hilo, posterior a la aprobación).

## 7. Hechos de contradicción o vacío (con fuente)
- Los comentarios 1 y 2 y su respuesta tratan de países (`ref_paises`, pais_id, ISO); la tarea describe personas (`ref_personas`: rut, id_buk, cod_pers, pidm).
- Las fechas de los comentarios (septiembre-octubre 2026) son anteriores a la «Validación QA en DEV (13-11-2026)» de la descripción y a la actualización de la tarea (2026-11-23); el comentario del 2026-10-07 dice que la tabla ya pasó a prod y está validada.
- Estado de la tarea = paso a prod (tag ready_for_pull); subtareas QA DEV, Pedir paso a PROD y QA PROD = backlog; Desarrollo = backlog (con la tarea ya con resultados de QA y con comentario de que está en prod).
- Definition of Done: «flujo de mantención definido en la tarea»; la mantención descrita en el hilo (revisión semestral/trimestral, ambigua) se refiere a países; la descripción declara actualización mensual (primer sábado, 1:00).
- La validación QA en DEV (13-11-2026) está en la descripción; la tarea no tiene reglas QA-xx ni umbrales; el reporte da 462,742 de 488,887 con id_buk nulo, 64,390 RUT con menos de 7 dígitos y 239 con letra «A»; no hay veredicto ni decisión registrada.
- Requerimiento: «agrega el sistema de nombramientos», pero la estructura de columnas y las fuentes (2.4) no incluyen ese sistema.
- Columna huello_registro: regla dice hash sobre id_buk, pidm, cod_pers (sin rut); nombre «huello» (ortografía) y la columna `pidm` vs la fuente Saturn `spriden_pidm`, y `cod_pers` Banner (la tarea nombra «spridm» en el requerimiento vs `pidm` en la tabla de columnas).
- En el requerimiento se afirma «un solo registro por persona» y «RUT sin duplicados»; la validación reporta RUT de Saturn con prefijo «A» y RUT cortos (identificadores que pueden no ser RUT).
- Sin campos de dominio, data owner, data steward, criticidad ni clasificación de seguridad del producto; sin RLS ni masking declarados a pesar de columnas rut y dv clasificadas «Personal».
- Comentario 2026-09-23 de Vicente: aprueba con documentación pendiente; el comentario de Victor con las respuestas (2026-10-19) es posterior; el hilo queda sin marca de resuelto.
- Sin comentario de resultado de smoke test PROD, sin fecha de publicación de documentación en UC; el comentario de 2026-10-07 de Patricio Alarcón no cita evidencia.
- La tarea fue creada el 2026-10-28 (date_created) pero hay comentarios fechados 2026-09-09 a 2026-10-19 (fechas de comentarios anteriores a la creación de la tarea).
