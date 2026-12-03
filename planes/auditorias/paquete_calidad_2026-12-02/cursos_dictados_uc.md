# Paquete de calidad: Cursos dictados UC (tarea 86b8trwy8)

Recopilado el 2026-12-02 desde ClickUp (solo lectura). Fuentes: tarea madre, subtareas (con la checklist de QA DEV), 33 comentarios de la madre (25 + 8 en dos páginas) y 2 respuestas en hilo; la subtarea «Entrega de datos a Portafolio Académico» no tiene comentarios. No se copian valores de ejemplo, RUT, nombres de personas ni nombres de estudiantes (en un comentario se mencionaba a una persona ayudante: se escribe «una persona»).

## 1. Identificación

| Atributo | Valor |
| --- | --- |
| Nombre | Cursos dictados UC (en la introducción: «cursos_uc») |
| Id de tarea | 86b8trwy8 |
| Lista | Productos base (901414418086), carpeta Operación Continua |
| Estado actual | paso a prod |
| Tags | sin_doc, sin_protec |
| Prioridad | alta |
| Tipo de producto (campo) | Tabla base |
| Tipo de trabajo | Producto de datos |
| Tabla Gold (spec) | gold_dev.academico.cursos_uc y gold_prod.academico.cursos_uc |
| Nivel de calidad (campo) | Alto (verde) |
| Nivel de gobernanza (campo) | Sin evaluar |
| Nivel de criticidad (campo) | Media |
| Etapa del producto (campo) | Priorizado |
| Ciclo / Proyecto | Ciclo 1 / Migración DWI |
| Data Owner / Data Steward (campos) | Director/a de Registros Académicos / Subdirector/a de Registros Académicos |
| Sistema de origen | Banner |
| Formalidad responsable | De facto |
| Asignados en la madre | ninguno |
| Creada por | Vicente Quintero |

## 2. Responsables

Por sección: Introducción y Sección 1 (Intake) y Sección 7 (Gate): Coordinador. Sección 2, 4 (Build) y 6 (Documentación): Analista. Sección 5 (QA DEV) y 8 (Smoke Test PROD): Analista QA. La Sección 3 (Spec) no declara responsable. En la spec: Responsable técnico: Ignacio Marín; Data Steward del producto: «DDC – Analista QA».

| Subtarea | Id | Estado | Asignado | Vencimiento |
| --- | --- | --- | --- | --- |
| Intake | 86bbdy557 | complete | Vicente Quintero | sin fecha |
| Exploración Silver | 86bbdy55d | complete | Ignacio Marín Rojas | sin fecha |
| Especificación Gold | 86bbdy55e | complete | sin asignar | sin fecha |
| Build | 86bbdy55h | complete | Ignacio Marín Rojas | sin fecha |
| QA DEV | 86bbdy55p | complete | sin asignar | sin fecha |
| Documentación | 86bbdy55u | complete | sin asignar | sin fecha |
| Gate GOBD | 86bbdy55x | complete | sin asignar | sin fecha |
| QA PROD | 86bbdy562 | complete | sin asignar | sin fecha |
| Entrega de datos a Portafolio Académico | 1k59w4vg8cj | intake | Vicente Quintero | 2026-12-18 (prioridad urgente) |

Otros nombres en comentarios: Patricio Alarcón Cozano (Analista QA), Dario Saavedra Contreras (revisión DWI/Databricks, rol no declarado), Víctor Araneda (Analista Senior según el contexto del proyecto).

## 3. Spec Gold resumida

**Identificación:** tabla que consolida los cursos dictados por académicos de la UC a grano periodo-curso-sección por académico, desde Banner (sirasgn, ssbsect, scbcrse, scrsyln y catálogos). Cubre pregrado, magíster y doctorado en unidades académicas, Escuela Militar, Deportes y CARA. Clasificación: Interno. Actualización semanal, domingos 1:00. Consumidores (Sección 1): Portafolio Académico, Prorrectoría, SaGA. Fuentes: 10 tablas de silver_dev.saturn (sirasgn, spriden, shrtckn, stvcoll, ssbsect, stvschd, scrsyln, scbcrse, stvcipc, stvterm).

**Granularidad:** un académico que dictó una sección de un curso en un período académico, con sus atributos de participación y del curso.

**Sí entra:** cursos de pregrado, magíster y doctorado en unidades académicas, Escuela Militar, Deportes y CARA; se asume que Banner no registra Educación Continua (reportar si no es así).

**No entra:** niveles fuera de pregrado, magíster y doctorado (por ejemplo diplomado, postítulo, filtrados vía stvcipc_desc); registros de inscripción de alumnos (shrtckn). Descartados: sirasgn_primary_ind, ssbsect_crse_title, ssbsect_intg_cde, scbcrse_ceu_ind. Se excluyen RUT marcados AYU1 (ayudantes).

**PK:** id_imparticion_curso (hash/concatenación de periodo_academico + nrc + rut_academico); además periodo_academico, nrc y rut_academico marcados como parte de PK compuesta.

**Columnas requeridas (36):** (tipo, sensibilidad)

id_curso (STRING, Normal); id_imparticion_curso (STRING, Normal); huella_registro (STRING, Normal, hash de 18 columnas); periodo_academico (STRING); nrc (STRING); rut_academico (BIGINT, Personal); dv_academico (STRING, Personal); categoria_participacion_academico (STRING); porcentaje_responsabilidad_academico (DOUBLE); numero_academicos (INTEGER, sin regla de negocio escrita); porcentaje_sesiones_academico (DOUBLE); id_unidad_academica_impartidora (INTEGER); unidad_academica_impartidora (STRING); nombre_curso (STRING); sigla_curso (STRING); seccion_curso (INTEGER); vacantes_ocupadas (INTEGER); nombre_estudiante_supervisado (STRING, Personal, sólo si vacantes_ocupadas <= 3, nombres separados por «;»); id_tipo_curso (STRING); tipo_curso (STRING, sin tag); id_nivel_formativo (STRING); nivel_formativo (STRING); creditos (DOUBLE); area_formacion_general (STRING); modalidad_curso (STRING); particularidad_curso (STRING, calculado, sin sensibilidad declarada); dictado_en_ingles (BOOLEAN); fecha_inicio_curso, fecha_termino_curso (DATE); fuente_origen (STRING); fecha_creacion, fecha_actualizacion, fecha_creacion_origen, fecha_actualizacion_origen (TIMESTAMP). Resto de columnas: Normal.

**Vocabularios controlados:** categoria_participacion_academico (Y a Principal, NULL a Secundario); tipo_curso (catálogo cerrado de 10 valores de stvschd_desc, marcado «DOCUMENTAR»); nivel_formativo (Pregrado, Magister, Doctorado); modalidad_curso (10 códigos: PR, OL, REPR, HIB, OS, PROS, OA, OC, PROA, PROC con su valor); fuente_origen (Banner y MIGRACION a Banner).

**Clasificación de seguridad:** Interno (por contener rut_academico y dv_academico, dato Personal). RLS: sí, acceso por unidad académica; tabla de control gold.organizacion.unidades_academicas. Column masking: rut_academico y dv_academico.

**Reglas de calidad:**

| Regla | Dimensión | Descripción resumida | Umbral |
| --- | --- | --- | --- |
| QA-01 | Completitud | id_curso, periodo_academico, nrc, rut_academico, id_imparticion_curso y numero_academicos sin nulos | 100% |
| QA-02 | Completitud | nombre_curso, unidad_academica_impartidora, tipo_curso, fecha_inicio_curso, fecha_termino_curso sin nulos | >= 95% |
| QA-03 | Unicidad | sin duplicados en id_imparticion_curso ni en id_curso + rut_academico | 0 |
| QA-04 | Consistencia | varianza de volumen vs sirasgn deduplicado tras filtro de nivel formativo | <= 5%, justificado |
| QA-05 | Validez | nivel_formativo solo Pregrado, Magíster o Doctorado | 100% |
| QA-06 | Validez | tipo_curso en catálogo cerrado | 100% |
| QA-07 | Validez | fuente_origen solo Banner o Migración | 100% |
| QA-08 | Validez | fecha_inicio <= fecha_termino | 100% |
| QA-09 | Precisión | rut_academico + dv_academico cumple el algoritmo de DV chileno | 100% |
| QA-10 | Consistencia | categoria_participacion_academico contiene solo 1 o 2, no bloqueante | monitoreo |
| QA-11 | Validez | modalidad_curso, regla diferida hasta confirmar catálogo con el Data Steward | pendiente de definición |

## 4. QA realizados (Sección 5 de la tarea)

Definition of Done del subtask «QA DEV» (86bbdy55p): checklist con 7 de 7 ítems resueltos (mismos ítems estándar); subtask cerrado el 2026-10-13 (date_closed); sin asignado; descripción vacía.

| Revisión | Puntajes y veredicto declarados |
| --- | --- |
| Primera con último formato, 8-sep-2026 | Integridad 100; Precisión 100 (pérdida de datos por modificación de filtros, se da como aprobado); Validez 100; Singularidad 100; Puntualidad 100. Veredicto: QA 100, Gov 19.9 (rojo). |
| Segunda actualización, 24-sep-2026 | Por correcciones desde ingeniería y build. Integridad 100; Precisión 100 (1 diferencia entre silver y gold tras corregir filtros); Validez 100; Singularidad 100; Puntualidad 100. Veredicto: QA 100; anomalías de formato corregidas. |
| Tercera actualización (sin fecha en el título) | Por nuevas columnas con spec definitiva. Integridad 100; Precisión 100; Validez 100 (modalidad_curso presenta 307 nulos); Singularidad 100; Puntualidad 100. Veredicto: QA 100. |
| Cuarta, 1-nov-2026 | Integridad 97.0 (OPT 01 con 72.2 por nulos en 6 de 22 campos opcionales); Precisión 97.0 (19 RUT distintos con formato atípico); Validez 100; Singularidad 100; Puntualidad 50.0 (la query desde ingeniería se actualizó hace más de 25 días). Veredicto: QA 88.8 (amarillo) Aprobado. |
| Fast track y actualización de puntajes, 30-nov-2026 | Por la nueva columna numero_academicos; fast track que comprueba ausencia de nulos y coherencia del cálculo. Integridad 98.0 (OPT-01 81.8%); Precisión 100; Validez 100; Singularidad 100; Puntualidad 100. Veredicto: QA 99.6 (verde). |
| Quinta, 2-dic-2026 | Integridad 98.4 (OPT-01 85.7%); Precisión 100; Validez 100; Singularidad 100; Puntualidad 88.1 (PUNT-03 Bronze a Silver 64.3%; hace 9 días que no se actualiza silver). Veredicto: QA 97.3 (verde) Aprobada. |

Revisiones en comentarios:
- 2026-08-26 Patricio Alarcón Cozano «Revisión: Aceptada»: revisar los registros cuya fuente es Migración (vienen escritos «MIGRACION»); existe un caso con RUT y DV inválidos.
- 2026-09-08 Patricio Alarcón Cozano: cumple los nuevos requerimientos; QA-09: 1 registro con DV incorrecto; QA-04: varianza 16,77% vs Silver deduplicado explicada por filtros de nivel formativo, ayudantes AYU1 y registros sin scbcrse_cipc_code; fecha_creacion y fecha_creacion_origen 100% nulos.
- 2026-09-08 Ignacio Marín Rojas: de 254 mil registros en Silver deduplicado, 8 mil se pierden por nivel académico y 33 mil por el filtro de ayudantes (alrededor de 17%).
- 2026-09-25 Patricio Alarcón Cozano: conciliación con Silver: 8.167 registros de nivel Postítulo y 513 con cipc_code nulo se filtran según la spec; el código AYU1 no existe en sirasgn ni en ssbsect, scbcrse o scrsyln, por lo que el filtro no se puede aplicar solo desde silver; el bloqueo actual se debe a una nueva revisión explícita del formato de textos (espacios, dobles espacios, saltos de línea), criterio obligatorio.
- 2026-09-25 Patricio Alarcón Cozano: la columna nombre_curso tiene 646 anomalías (espacios al inicio y dobles espacios); la conciliación con Silver se corrige y queda aprobado con 1 caso de diferencia.
- 2026-09-29 Patricio Alarcón Cozano (respuestas al hilo del Coordinador): reconoce no haber actualizado la revisión a las exigencias; verificó las correcciones del analista y de ingeniería; las anomalías de formato dejaron de ser bloqueantes; aprobada.
- 2026-10-01 Patricio Alarcón Cozano: modalidad_curso «Remoto» debería ser «Online» según la spec; 307 valores nulos.

## 5. Build, Documentación, Gate y Smoke Test PROD

**Build (Sección 4):** enlaces al notebook, al repositorio (apunta a gold_dev.academico.cursos_uc) y al VDP; en un comentario del 2026-09-11 la tabla VDP queda registrada en gold_dev.security_prueba.cursos_uc_vdp. Resultado en DEV: se construye sin errores; 0,2% de los datos con categoria_participacion_academico distinto de Principal o Secundario a la espera de respuesta del Data Steward; fecha_creacion y fecha_creacion_origen no disponibles «Se soluciona con implementación de sirasgn_primary_ind». Decisiones técnicas: se usa scrsyln_long_course_title como prioridad del COALESCE del nombre del curso; sirasgn.sirasgn_activity_date se usa como fecha_actualizacion_origen. Filtro de ayudantes: EXISTS contra silver_dev.general.gorsdav (atributo TIPO_AYUDANTE = AYU1 por periodo + NRC + persona). Subtask Build: complete.

**Documentación (Sección 6):** casilla «Borrador» marcada; descripción del producto, descripción de columnas (sin fecha del documento en el título), tags de producto (Interno, data_owner, data_steward, responsable_tecnico) y por columna. En las tablas de columnas y tags de la Sección 6 no aparecen id_curso, numero_academicos, vacantes_ocupadas ni nombre_estudiante_supervisado (búsqueda de texto). «¿Hubo retrabajo-QA?»: Sí; lista de 9 retrabajos (nuevas definiciones tres veces, exclusión de ayudantes, deduplicación de un RUT incorrecto, vacantes_ocupadas por la vista cubo_cursos_dictados_pa, columnas de auditoría, numero_academicos, reposición de posición y nombre_estudiante_supervisado). Fechas de publicación en UC: DEV y PROD sin completar. Subtask Documentación: complete, sin asignado. Comentario 2026-10-01 de Ignacio Marín Rojas: «se completa primer borrador de documentación».

**Gate (Sección 7):** la plantilla está sin completar (clasificación «[transcribir…]», «Sí / No» sin marcar, patrón, tratamiento diferenciado, datos personales y procedimiento ARCO sin respuesta); el veredicto dice «Aprobado para PROD / Devuelto» sin marcar. Subtask Gate GOBD: complete, sin asignado. Comentario del Coordinador del 2026-10-02: «Se aprueba el paso a PROD», con deuda técnica: documentar en Unity Catalog, proteger datos, fechas de auditoría.

**Smoke Test PROD (Sección 8):**
- Primera, 13-oct-2026: esquema (texto de la plantilla); conteo DEV 196.812, PROD 197.353, diferencia 0,2749%; PK y contenido «cumple con diferencias derivadas de la actualización en Prod»; permisos sin marcar; veredicto «Pendiente a integrar sistema de seguridad y privacidad de datos».
- Segunda, 4-nov-2026: DEV 196.811, PROD 198.125, diferencia 0,66%; PK y contenido sin marcar; permisos sin marcar; veredicto en blanco.
Subtask QA PROD: complete, sin asignado.

## 6. Comentarios (33 en la tarea madre, cronológico; más 2 respuestas)

| # | Fecha | Autor (rol) | Resumen fiel | Asignado / Resuelto |
| --- | --- | --- | --- | --- |
| 1 | 2026-03-25 | Dario Saavedra Contreras (revisor DWI/Databricks) | Revisión [Rechazado] de gold_dev.academico.cursos frente al cubo de cursos dictados de DWI: faltan columnas en Databricks (año, unic_id_curso, unidad_academica, id_unidad_academica, nivel_academico, semestre), registros DWI 202.669 vs Databricks 207.346, cambios de nombre lógicos, tipos de datos, error ortográfico en porcentaje_de_resposabilidad, banderas Y/N a booleano, recomendación de integridad referencial. Dirigido a Víctor Araneda. | |
| 2 | 2026-03-30 | Víctor Araneda (Analista Senior) | Su único comentario: el nrc debería ser STRING porque puede contener letras; el resto está check. | |
| 3 | 2026-04-01 | Dario Saavedra Contreras | Revisión [Rechazado]: columnas faltantes en Databricks que existen en DWI (unic_id_curso, nivel_academico); la columna «rut» debe indicar rut_docente para ser autoexplicable. | |
| 4 | 2026-04-06 | Víctor Araneda | Pregunta si lo de rut docente no podría ir modificado en la vista, ya que los productos base deberían llevar definiciones más estándar. | |
| 5 | 2026-04-06 | Dario Saavedra Contreras | La definición estándar está bien, pero «rut» queda abierto; propone dejarle un sufijo (rut_docente, rut_academico u otro). | |
| 6 | 2026-04-20 | Dario Saavedra Contreras | Revisión en producción: no se encuentra el esquema gold_prod.academico, por lo que no hay ningún producto base. Dirigido a Vicente Quintero y Víctor Araneda. | |
| 7 | 2026-08-26 | Vicente Quintero (Coordinador) | Llegaron nuevas definiciones de Registros Académicos; debe incorporarlas a la Spec antes de continuar el flujo. | |
| 8 | 2026-08-26 | Vicente Quintero | Incorpora nuevas definiciones que responden preguntas abiertas: Banner solo cursos de pregrado, magíster y doctorado, no se debe hacer nada; sí existe atributo de curso dictado en inglés y de área de formación general; los cursos especiales se pueden calcular (columna particularidad_curso); el diccionario de formato curso quedó en las reglas de negocio y pide al analista actualizar el diccionario; existe otra columna de Registros Académicos para el rol del académico; se establece el mapeo para el valor MIGRACION. | |
| 9 | 2026-08-26 | Ignacio Marín Rojas (Analista) | Se construye la tabla en gold_dev; quedan comentarios en la Sección 4. | |
| 10 | 2026-08-26 | Patricio Alarcón Cozano (Analista QA) | Revisión {Aceptada}: revisar «fuente_migración» (viene escrita MIGRACION) y un caso con RUT y DV inválidos. | |
| 11 | 2026-08-27 | Ignacio Marín Rojas | Estado de nuevas indicaciones: la mayoría implementadas sin problemas; la tabla scrattr no se encuentra en silver_dev.saturn; SSBSECT_INSM_CODE contiene valores abreviados que incluyó en el diccionario controlado de la sección, y dice que quizás no entendió bien la indicación. | |
| 12 | 2026-08-31 | Ignacio Marín Rojas | Se implementan las correcciones. | |
| 13 | 2026-09-01 | Vicente Quintero | Se revisará la definición del producto porque un caso de Portafolio planteó que, para que los profesores vean su portafolio sin los ayudantes, se debe dejar fuera de la carga docente a quienes tengan el código AYU1 (una persona ayudante aparece en la programación de docentes). | |
| 14 | 2026-09-02 | Vicente Quintero | Se incluyen en la definición: agregar id_curso (concatenación), agregar id_imparticion_curso (periodo_academico + nrc + rut_academico) y el filtro de RUT para excluir ayudantes. | |
| 15 | 2026-09-03 | Ignacio Marín Rojas | Se implementan las 3 nuevas definiciones. | |
| 16 | 2026-09-08 | Patricio Alarcón Cozano | Revisión: cumple los nuevos requerimientos con puntos por resolver: QA-09 un registro con DV incorrecto; QA-04 varianza 16,77% vs Silver deduplicado; fecha_creacion y fecha_creacion_origen 100% nulos. Dirigido a Ignacio Marín Rojas. | |
| 17 | 2026-09-08 | Ignacio Marín Rojas | QA-09: se corrige, el RUT es incorrecto desde origen y el pidm está duplicado con un nuevo RUT, se deduplica; QA-04: varianza explicada por el filtro de ayudantes (alrededor de 17%); fecha_creacion y fecha_creacion_origen quedan pendientes. | |
| 18 | 2026-09-08 | Patricio Alarcón Cozano | Se actualiza la sección 5 al formato solicitado por el Coordinador. | |
| 19 | 2026-09-11 | Ignacio Marín Rojas | Se construye la tabla en VDP y queda registrada en gold_dev.security_prueba.cursos_uc_vdp. | |
| 20 | 2026-09-25 | Patricio Alarcón Cozano | Conciliación con Silver: nivel formativo (8.167 Postítulo y 513 sin cipc_code se filtran según spec); AYU1 no existe en ningún campo de sirasgn, ssbsect, scbcrse ni scrsyln, el filtro no se aplica solo desde silver; spriden y college no filtran nada; explica que el bloqueo actual se debe a la revisión explícita del formato de textos como criterio obligatorio. Dirigido a Ignacio Marín Rojas. | |
| 21 | 2026-09-25 | Ignacio Marín Rojas | Documenta el filtro para excluir ayudantes (AYU1) en la sección 4; pregunta a Patricio Alarcón Cozano qué columnas tienen problemas de salto de línea o espacios. | |
| 22 | 2026-09-25 | Patricio Alarcón Cozano | Solo nombre_curso con 646 anomalías (espacios al inicio y dobles espacios); se corrigió la conciliación con Silver y el ítem queda aprobado con 1 caso de diferencia. | |
| 23 | 2026-09-28 | Vicente Quintero | Pregunta a Patricio Alarcón Cozano cuál es el estado real, porque ve la tarea «ready_for_pull» y el último veredicto es de rechazo. | 2 respuestas |
| 23a-b | 2026-09-29 | Patricio Alarcón Cozano | No actualizó la revisión a las exigencias definidas el día anterior; luego «se verificaron las correcciones aplicadas por Ignacio y desde ingeniería»; las anomalías de formato ya no se consideran bloqueantes; cumple todo y se da como aprobada. | |
| 24 | 2026-09-29 | Vicente Quintero | Error en la definición de la Spec: falta la sigla y la sección del curso. | |
| 25 | 2026-09-29 | Vicente Quintero | UPDATE 29/09/2026: incluir huella_registro, sigla_curso y seccion_curso. | asignado a Ignacio Marín Rojas (por Ignacio Marín Rojas, según ClickUp); resuelto: sí |
| 26 | 2026-09-29 | Ignacio Marín Rojas | Se implementan las nuevas definiciones. | |
| 27 | 2026-10-01 | Ignacio Marín Rojas | Se completa el primer borrador de documentación. | |
| 28 | 2026-10-01 | Patricio Alarcón Cozano | «Remoto» debería ser «Online» según la spec; además 307 valores nulos. | |
| 29 | 2026-10-02 | Ignacio Marín Rojas | «Online» fue un error al escribir el diccionario controlado, debe ser «Remoto» según origen; confirma que los nulos vienen de origen. | |
| 30 | 2026-10-02 | Vicente Quintero | Se aprueba el paso a PROD; deuda técnica: documentar en Unity Catalog, proteger datos, fechas de auditoría. | |
| 31 | 2026-10-30 | Ignacio Marín Rojas | Se agrega la columna vacantes_ocupadas por requerimiento de la vista cubo_cursos_dictados_pa. | |
| 32 | 2026-12-02 | Vicente Quintero | Nueva definición para responder a necesidad de Portafolio Académico: reordenar numero_academicos al lugar definido por la Spec y crear nombre_estudiante_supervisado según la Spec. | asignado a Ignacio Marín Rojas (por Vicente Quintero); resuelto: sí |
| 33 | 2026-12-02 | Ignacio Marín Rojas | Se agrega la columna nombre_estudiante_supervisado y se corrige su posición en la tabla. | |

Nota: los comentarios 1 a 6 aparecen en la segunda página de ClickUp; del 7 en adelante en la primera. La fecha del comentario 25 en ClickUp indica como asignador a Ignacio Marín Rojas.

## 7. Hechos de contradicción o vacío (solo hechos con fuente)

1. Estado vs subtareas: la tarea está en «paso a prod» y todos los subtasks de etapa (Especificación Gold, QA DEV, Documentación, Gate GOBD, QA PROD) están en complete y sin asignado; la Sección 7 está con la plantilla sin completar y la Sección 8 segunda revisión sin veredicto (fuente: subtareas, Secciones 7 y 8).
2. Tags: la tarea tiene sin_doc y sin_protec; el subtask Documentación está complete y la Sección 6 está en «Borrador» con fechas de publicación en UC sin completar; la Sección 6 declara retrabajo-QA con 9 ítems y no hay tag retrabajo_qa (fuente: tags, subtareas, Sección 6).
3. Gate: el Coordinador aprobó el paso a PROD el 2026-10-02 con deuda técnica (UC, protección, fechas de auditoría); la Sección 7 no tiene respuestas; la Primera revisión QA Prod (13-oct) tiene veredicto «Pendiente a integrar sistema de seguridad y privacidad de datos» (fuente: comentario 30, Secciones 7 y 8).
4. Nivel de calidad «Alto» y gobernanza «Sin evaluar»; Etapa del producto «Priorizado» mientras el estado es paso a prod (fuente: campos y estado). La primera revisión registra Gov 19.9 (rojo) y no hay puntaje de gobernanza en las siguientes (fuente: Sección 5).
5. Nombre del producto: la introducción dice «cursos_uc»; la tarea se llama «Cursos dictados UC»; el comentario del 2026-04-20 informa que no existe gold_prod.academico; el Build apunta a gold_dev.academico.cursos_uc y un comentario del 2026-09-11 registra la tabla en gold_dev.security_prueba.cursos_uc_vdp; los comentarios de DWI hablan de gold_dev.academico.cursos (fuente: Introducción, comentarios 6 y 19, Build).
6. Columnas nuevas vs Sección 6: id_curso, numero_academicos, vacantes_ocupadas y nombre_estudiante_supervisado figuran en la spec (y los tres últimos en retrabajos y comentarios) y no aparecen en las tablas de columnas y tags de la Sección 6 (fuente: spec, comentarios, Sección 6; verificado por búsqueda de texto).
7. nombre_estudiante_supervisado: la spec lo marca Personal; el column masking de la spec solo menciona rut_academico y dv_academico; la clasificación del producto es Interno por contener rut y dv (fuente: spec).
8. Reglas de QA: QA-01 incluye numero_academicos como «campo PK» aunque la PK declarada es id_imparticion_curso + periodo_academico + nrc + rut_academico; QA-07 acepta «Banner o Migración» mientras la spec exige fuente_origen = Banner para todos los registros (mapeo MIGRACION a Banner); QA-10 habla de «1 o 2» mientras el vocabulario es Principal y Secundario; QA-11 sigue «pendiente de definición» (fuente: spec).
9. Umbrales: la spec fija QA-04 en <= 5%; la revisión del 2026-09-08 registra 16,77% explicado por filtros; la checklist de QA DEV habla de 5% (fuente: spec, comentario 16, checklist).
10. Fechas de auditoría: la spec dice fecha_creacion_origen «desde sirasgn_activity_date» y fecha_actualizacion_origen «desde last_updated de sirasgn»; el Build declara que sirasgn_activity_date se usa como fecha_actualizacion_origen y que fecha_creacion y fecha_creacion_origen no estaban disponibles; el comentario del 2026-09-08 las registra 100% nulas (fuente: spec, Build, comentario 16).
11. Filtro de ayudantes: la spec lo describe por «código AYU1»; el comentario del 2026-09-25 indica que el código no existe en sirasgn, ssbsect, scbcrse ni scrsyln; el Build usa gorsdav como fuente del atributo (fuente: spec, comentario 20, Build).
12. modalidad_curso: el comentario del 2026-10-01 dice «Remoto debería ser Online según spec» y el del 2026-10-02 que «Online fue error en el diccionario» (la spec hoy dice Remoto); la Tercera revisión QA y el comentario reportan 307 nulos que el analista atribuye a origen (fuente: comentarios 28 y 29, spec, Sección 5).
13. Puntualidad: la Cuarta revisión da 50.0 (query actualizada hace más de 25 días) y la Quinta 88.1 (silver sin actualizar hace 9 días); ambas con veredicto aprobado (fuente: Sección 5).
14. Volumen PROD vs DEV: Primera Sección 8: PROD mayor que DEV (0,2749%); Segunda: 0,66%; la Sección 5 no registra un conteo de filas (fuente: Sección 8).
15. Documentación de retrabajo: el retrabajo 3 enlaza a un comentario con un id de 15 dígitos; los ids de comentarios de la tarea tienen 14 dígitos (fuente: Sección 6 y listado de comentarios).
16. Responsable técnico: la spec dice Ignacio Marín; el Data Steward del producto es «DDC – Analista QA»; el campo de la tarea para Data Steward dice «Subdirector/a de Registros Académicos» (fuente: spec y campos).
17. Subtarea «Entrega de datos a Portafolio Académico» en estado intake, urgente, vence el 2026-12-18; los comentarios del 2026-12-02 piden dos cambios (reordenar numero_academicos y crear nombre_estudiante_supervisado) con resolución marcada y ejecución comentada el mismo día; la Quinta revisión QA del mismo día no menciona nombre_estudiante_supervisado (fuente: subtarea, comentarios 32 y 33, Sección 5).
18. Spec: numero_academicos no tiene regla de negocio escrita ni huella; la huella_registro de la spec lista 18 columnas y no incluye numero_academicos, vacantes_ocupadas ni nombre_estudiante_supervisado (fuente: spec).
