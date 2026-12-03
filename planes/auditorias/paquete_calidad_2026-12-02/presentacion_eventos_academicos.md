# Paquete de calidad: Presentación en Eventos Académicos

Fuente: tarea madre ClickUp 86b8u8kp0 (lista «Productos base»), leída el 2026-12-02 (solo lectura). Fechas en UTC.

## 1. Identificación

| Atributo | Valor |
| --- | --- |
| Nombre | Presentación en Eventos Académicos (producto «Eventos académicos») |
| Id de tarea | 86b8u8kp0 |
| Estado actual | build |
| Tags | ready_for_pull |
| Prioridad | Baja (low); coincide con Intake |
| Asignados en la tarea madre | ninguno |
| Tipo de producto | Tabla (Intake) / Tabla base (campo personalizado) |
| Tabla Gold | gold_dev.academico.eventos_academicos y gold_prod.academico.eventos_academicos |
| Campos personalizados | Nivel de calidad: Sin evaluar; Nivel de gobernanza: Sin evaluar; Nivel de criticidad: Media; Etapa del producto: Intake; Ciclo de trabajo: Ciclo 5; Formalidad responsable: Desgobernado; Data Owner: Desgobernado; Data Steward: Desgobernado; Sistema de origen: Portafolio Académico; Proyecto: Integración Portafolio Académico; Dominio: Académico; Tipo de trabajo: Producto de datos |
| Consumidores | Unidades Académicas, VRAI, DDA |
| Última actualización de la tarea | 2026-12-02 19:12 |

## 2. Responsables

Por sección (plantilla): Intake y Spec = Coordinador; Exploración, Build y Documentación = Analista; QA DEV y Smoke Test = Analista QA; Gate = Coordinador. Spec: Data Steward del producto = Analista QA — DDC; Responsable técnico vacío; Data Owner y Data Steward de origen = Desgobernado.

| Subtarea | Estado | Asignado | Vencimiento |
| --- | --- | --- | --- |
| Intake | intake | sin asignado | no tiene |
| Exploración Silver | intake | sin asignado | no tiene |
| Especificación Gold | intake | sin asignado | no tiene |
| Build | intake | sin asignado | no tiene |
| QA DEV | intake | sin asignado | no tiene |
| Documentación | intake | sin asignado | no tiene |
| Gate GOBD | intake | sin asignado | no tiene |
| QA PROD | intake | sin asignado | no tiene |

Ninguna subtarea trae checklist (checklists_count = 0); no existe checklist «Definition of Done» en QA DEV. Los autores de comentarios que trabajan el producto son Ignacio Marín Rojas (Analista), Patricio Alarcón Cozano (Analista QA) y Vicente Quintero (Coordinador).

## 3. Spec Gold resumida

- **Granularidad:** la participación de un académico UC en un evento académico, identificada por la ponencia presentada. Un académico tiene más de una fila si participó en más de un evento o presentó más de una ponencia.
- **Sí entra:** participaciones de académicos UC en eventos académicos (template 18, is_local = 0), todos los tipos de evento, incluida «Conferencia», con un académico asociado.
- **No entra:** eventos artísticos; actividades «Charlas, conferencias magistrales y master class» (otro producto); copias locales (is_local = 1); el evento sin académico asociado (id 2677099) mientras no se corrija en origen.
- **Pendientes marcados en la spec:** QA-14 (dv módulo 11) «propuesta, medir primero, umbral por definir». No se marcan otros pendientes con ⚠️ en la Sección 3. En la «Definición anterior» conservada al final de la tarea aparece una advertencia de gobernanza (fuente desgobernada).
- **PK:** id_evento + rut_academico.
- **Columnas requeridas (nombre, tipo, sensibilidad):** id_evento BIGINT Normal; rut_academico BIGINT Personal; dv_academico STRING Personal; nombre_evento STRING Normal; nombre_ponencia STRING Normal (puede ser nulo, 35 casos creados el 29-03-2023); tipo_evento_academico STRING Normal; lugar_evento STRING Normal; pais_realizacion STRING Normal; institucion_organizadora STRING Normal; pais_institucion_organizadora STRING Normal; descripcion_evento STRING Normal (riesgo documentado de nombres de autores); fecha_inicio_evento DATE Normal; fecha_termino_evento DATE Normal (155 casos con término anterior al inicio, se cargan y reportan); ingresado_por STRING Normal; fuente_origen STRING Normal; fecha_creacion, fecha_actualizacion TIMESTAMP; fecha_creacion_origen, fecha_actualizacion_origen TIMESTAMP (Normal). Total 19 campos.
- **Vocabularios controlados:** tipo_evento_academico (18 valores, con «Mesa Redonda» de Silver como «Mesa redonda» en Gold); ingresado_por (0 Sistema institucional, 1 Académico, 2 Deprecado, 3 Gestor de datos); pais_realizacion sin transformaciones (se mantiene «No informado», «República checa» se corrige en origen); fuente_origen «Portafolio Académico».
- **Clasificación de seguridad:** Interno (contiene rut_academico y dv_academico, datos personales no sensibles).
- **RLS:** Sí. Acceso por unidad académica, tabla de control relacion_rut_unidad vía rut_academico.
- **Masking:** rut_academico y dv_academico.
- **Reglas de calidad:**
  - QA-01 Completitud: PK sin nulos, 100% (bloqueante).
  - QA-02 Completitud: dv_academico sin nulos, 100%.
  - QA-03 Unicidad: 0 duplicados en PK.
  - QA-04 Completitud: tipo_evento_academico, ingresado_por, fuente_origen sin nulos, 100%.
  - QA-05 Completitud: nombre_evento y pais_realizacion ≥ 99%.
  - QA-06 Validez: tipo_evento_academico en vocabulario, 100%.
  - QA-07 Validez: ingresado_por en el conjunto, 100%.
  - QA-08 Validez: fuente_origen, 100%.
  - QA-09 Validez: fechas en formato DATE, 100%.
  - QA-10 Validez: 0 registros con is_local = 1.
  - QA-11 Consistencia: varianza de volumen respecto de instancias del template 18 con is_local = 0 y académico asociado ≤ 5%.
  - QA-12 Consistencia (informativa): término ≥ inicio, reportar (hoy 155 casos), no bloquea.
  - QA-13 Completitud (informativa): % de nulos de opcionales, reportar.
  - QA-14 Validez (propuesta): dv módulo 11, medir primero.

## 4. QA realizados (Sección 5)

La Sección 5 contiene «Primera revisión QA 02-12-2026» con la tabla de dimensiones (Integridad, Precisión, Validez, Singularidad, Puntualidad) sin puntajes ni comentarios, veredicto «Aprobado / Rechazado» sin elegir (semáforo en plantilla), y «Enlace de la revisión completa» vacío. Sin hallazgos con conteos.

Revisiones registradas en comentarios (julio de 2026, flujo anterior; no están en la Sección 5):
- 2026-07-02, Patricio Alarcón Cozano: revisión «Rechazada». Hallazgos: duplicados en la PK propuestos por Ignacio; «Mesa Redonda» en mayúsculas; 126 duplicados exactos; 152 eventos con datos completamente vacíos; pendientes: solicitar fechas de creación y actualización a ingeniería; 162 casos con fecha_inicio > fecha_termino.
- 2026-07-03, Patricio Alarcón Cozano: «Correcciones verificadas»; queda pendiente la solución para fechas de eventos inconsistentes y solicitar fechas a ingeniería.

Definition of Done del subtask «QA DEV»: no completa (subtarea en intake, sin checklist, sin asignado).

## 5. Build, Documentación y Gate

- **Build (Sección 4):** enlace al VDP y a la tabla en gold_dev; «Se ejecuta sin problemas». Decisión técnica: se agrega la columna huella_registro sobre nombre_evento, nombre_ponencia, tipo_evento_academico, lugar_evento, pais_realizacion, institucion_organizadora, pais_institucion_organizadora, descripcion_evento, fecha_inicio_evento, fecha_termino_evento. Subtarea Build en intake.
- **Documentación (Sección 6):** plantilla sin rellenar (Borrador/Verificado sin marcar; descripciones, tags y fechas vacíos).
- **Gate (Sección 7):** plantilla sin rellenar; sin veredicto ni deuda.
- **Smoke Test PROD (Sección 8) y Cierre:** sin rellenar.
- La tarea conserva al final una «Definición anterior (flujo previo)» con otra especificación (ver sección 7 de este documento).

## 6. Comentarios (cronológico, tarea madre; ninguno asignado formalmente ni marcado resuelto)

| Fecha | Autor (rol) | Resumen |
| --- | --- | --- |
| 2026-07-01 | Ignacio Marín Rojas (Analista) | Envía la tabla generada a Patricio Alarcón para validación. Algunas fechas de inicio son inconsistentes con las de término. fecha_creacion y fecha_actualizacion quedan pendientes. En la base, is_local se almacena como «true» y «false». |
| 2026-07-02 | Ignacio Marín Rojas | Sugiere cambiar la llave a (activity_instance_id, rut) porque hay eventos con más de un ponente. |
| 2026-07-02 | Patricio Alarcón Cozano (Analista QA) | Revisión Rechazada (ver sección 4). |
| 2026-07-02 | Ignacio Marín Rojas | Sube nueva versión: elimina eventos duplicados (activity_instance_id, rut y nombre_ponencia iguales), corrige «Mesa Redonda» a «Mesa redonda», elimina eventos sin tipo de evento (debería resolver los 152; a corroborar). Pendientes: solicitar fecha de creación y actualización; inconsistencias de fechas de inicio y término, a resolver tras conversar los motivos. |
| 2026-07-03 | Patricio Alarcón Cozano | Correcciones verificadas; pendiente solución de fechas de eventos inconsistentes y solicitud de fechas a ingeniería. Menciona a Victor Araneda e Ignacio Marín. |
| 2026-07-03 | Vicente Quintero (Coordinador) | Se confirmó en el origen que los registros tienen las fechas cambiadas: error de usuario y de falta de validación del sistema, no algo a corregir; pide cubrir las fechas de creación y actualización con Ingeniería de Datos y, con eso, estarían listos para documentar y pasar a prod. |
| 2026-07-13 | Ignacio Marín Rojas | «Se solicita paso a prod.» |
| 2026-12-01 | Ignacio Marín Rojas | «Se construye tabla en gold_dev.» Se agrega huella_registro sobre las 10 columnas indicadas en la Sección 4. |

## 7. Hechos de contradicción o vacío (con fuente)

1. Estado de la tarea madre = build; tag `ready_for_pull`; Etapa del producto = Intake; las 8 subtareas están en intake y sin asignado.
2. Tag `ready_for_pull` presente; la Sección 5 (QA DEV, 02-12-2026) no tiene puntajes ni veredicto; las Secciones 6 y 7 están sin rellenar.
3. Comentario del 2026-07-13 «Se solicita paso a prod»; comentario del 2026-12-01 «Se construye tabla en gold_dev»; la Sección 4 describe el build con la columna huella_registro, que no figura en la lista de 19 campos requeridos de la Spec.
4. La última revisión QA en comentarios (2026-07-02) es «Rechazada»; la verificación de correcciones del 2026-07-03 no declara veredicto de aprobación; no hay veredicto en la Sección 5.
5. Spec QA-12: 155 casos con término anterior al inicio; comentario del 2026-07-02: 162 casos; Sección 2 (Exploración): 155 registros.
6. Comentario del 2026-07-02 (QA): 126 duplicados exactos y 152 eventos con datos vacíos; Exploración Silver y Spec no mencionan esos conteos; comentarios del 2026-07-02 indican que se eliminaron duplicados y eventos sin tipo, con «a corroborar».
7. Exploración, supuesto «Una instancia puede tener más de un académico»: «No se da en el universo actual»; comentario del 2026-07-02 de Ignacio: «hay eventos en los que hay más de un ponente».
8. Spec incluye fecha_creacion_origen y fecha_actualizacion_origen como TIMESTAMP «generado por el pipeline»; comentarios de julio las dan por pendientes de solicitar a ingeniería; el 2026-07-03 el Coordinador pide cubrirlas con Ingeniería de Datos.
9. Spec (Sección 3) declara PK id_evento + rut_academico; la «Definición anterior» conservada al final declara PK activity_instance_id + rut + nombre_ponencia, QA-01 con campos nulos distintos, QA-05 «fecha término ≥ inicio 100%», clasificación Confidencial y acceso restringido al equipo DDC, mientras la Spec vigente clasifica como Interno.
10. «Definición anterior»: la propia sección declara «Tags de clasificación en la tabla: confidencial»; Spec vigente: Interno. No hay indicación en la tarea de cuál rige para Unity Catalog.
11. Sección 5 dice «Primera revisión QA 02-12-2026», mientras existen revisiones QA de julio de 2026 en comentarios y el comentario de «paso a prod» del 2026-07-13.
12. Intake: Exploración previa «No»; Sección 2 incluye anomalías (1 evento sin académico, 155 con fechas invertidas, 13 con ownership_status = 3, 35 sin nombre_ponencia) que la Spec trata como casos documentados; «Preguntas abiertas para la Spec: No hay».
13. Spec: Responsable técnico vacío; Data Steward de origen y Data Owner «Desgobernado»; Gate (Sección 7) vacío para una tabla con RLS y masking declarados.
14. Spec: «Tasa y momento de actualización: Fuera de alcance (Ingeniería de Datos)»; Sección 8 vacía.
