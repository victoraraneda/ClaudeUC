# Paquete de calidad: Proyectos de creación artística

Fuente: tarea madre ClickUp 86bbkrm70 (lista «Productos base»), leída el 2026-12-02 (solo lectura). Fechas en UTC.

## 1. Identificación

| Atributo | Valor |
| --- | --- |
| Nombre de la tarea | Proyectos de creación artística |
| Nombre del producto en Intake y Spec | proyectos_creacion |
| Id de tarea | 86bbkrm70 |
| Estado actual | build |
| Tags | ninguno |
| Prioridad | Alta (high); coincide con Intake |
| Asignados en la tarea madre | ninguno |
| Tipo de producto | Tabla (Intake) / Tabla base (campo personalizado) |
| Tabla Gold | gold_dev.academico.proyectos_creacion y gold_prod.academico.proyectos_creacion |
| Campos personalizados | Nivel de calidad: Sin evaluar; Nivel de gobernanza: Sin evaluar; Nivel de criticidad: sin valor; Etapa del producto: Priorizado; Ciclo de trabajo: sin valor; Formalidad responsable: De facto; Data Owner: Director/a de Artes y Cultura, DAC; Data Steward: Coordinador/a de Proyectos, DAC; Sistema de origen: Airtable DAC; Proyecto: Migración DWI; Dominio: Académico; Tipo de trabajo: Producto de datos |
| Consumidor | Portafolio Académico |
| Última actualización de la tarea | 2026-12-02 19:17 (lectura) |

## 2. Responsables

Por sección (plantilla): Intake y Spec = Coordinador; Exploración, Build, Documentación = Analista; QA DEV y Smoke Test = Analista QA; Gate = Coordinador. Spec: Responsable técnico vacío; Data Steward del producto = Analista QA — DDC; Data Steward de origen = Coordinador/a de Proyectos, DAC.

| Subtarea | Estado | Asignado | Vencimiento |
| --- | --- | --- | --- |
| Intake | complete | sin asignado | no tiene |
| Exploración Silver | complete | Karina Oportus Ortega | no tiene |
| Especificación Gold | complete | Vicente Quintero | 2026-11-25 |
| Build | build | Karina Oportus Ortega | no tiene |
| QA DEV | intake | sin asignado | no tiene |
| Documentación | intake | sin asignado | no tiene |
| Gate GOBD | intake | sin asignado | no tiene |
| QA PROD | intake | sin asignado | no tiene |

Ninguna subtarea trae checklist (checklists_count = 0); no existe checklist «Definition of Done» en QA DEV.

## 3. Spec Gold resumida

- **Granularidad:** un participante (persona con RUT) de un proyecto de creación artística y/o investigación con base en las artes adjudicado por la DAC, con su rol.
- **Sí entra:** participantes de los proyectos registrados en `proyectos` de Airtable DAC, en cualquier estado, incluidos los 9 proyectos sin postulación (campos de postulación en NULL). Una obra adjudicada más de una vez genera un conjunto de filas por adjudicación; una postulación FASS puede repetirse en varias filas.
- **No entra:** postulaciones sin proyecto (no adjudicadas, en evaluación, fuera de bases), concursos y áreas OCDE sin proyecto, tabla `instrumentos`, proyectos de investigación no artística.
- **Pendientes marcados («Provisional» / «por confirmar») en la spec:** fecha_inicio_rol y fecha_termino_rol (origen en roles_por_proyecto por confirmar); anio_postulacion (campo de origen por confirmar); anio_adjudicacion; monto_total_pecuniario_aprobado, monto_promedio_anual, monto_subsidio, monto_otros_aportantes (origen en Silver por confirmar); instrumento (un único valor por proyecto, a confirmar); sensibilidad de sexo_postulante (Personal, propuesta por validar). Supuestos pendientes de la analista: unicidad de id_proyecto + rut_academico, que los participantes con RUT sean académicos UC, tratamiento de proyectos sin participantes o personas sin RUT, y origen de los campos provisionales.
- **PK:** id_proyecto + rut_academico (compuesta). id_postulacion no es PK.
- **Columnas requeridas (nombre, tipo, sensibilidad):**
  - id_proyecto STRING Normal; id_postulacion STRING Normal; codigo_proyecto STRING Normal (incluye RUT embebido, no se enmascara por decisión del Coordinador); rut_academico BIGINT Personal; dv_academico STRING Personal; rol_participante STRING Normal.
  - fecha_inicio_rol, fecha_termino_rol DATE Normal; titulo_proyecto, resumen_proyecto, palabras_clave_proyecto, instrumento STRING Normal.
  - anio_convocatoria, anio_postulacion, anio_adjudicacion INT; resultado_postulacion, estado_proyecto STRING; fecha_inicio_proyecto, fecha_termino_proyecto DATE; plazo_ejecucion_meses INT (Normal).
  - monto_pecuniario_aprobado_uc, monto_total_pecuniario_aprobado, monto_promedio_anual_pecuniario_aprobado, monto_pecuniario_subsidio_aprobado, monto_pecuniario_otros_aportantes_aprobado: BIGINT Normal.
  - institucion_financiadora STRING; pais_institucion_financiadora STRING; categoria_superior_ocde, subcategoria_ocde, area_impacto_ods: ARRAY<STRING> (Normal).
  - sexo_postulante STRING Personal (propuesta, por validar).
  - fecha_creacion, fecha_actualizacion TIMESTAMP; fecha_creacion_origen, fecha_actualizacion_origen TIMESTAMP (NULL, limitación documentada); fuente_origen STRING («Airtable DAC»); huella_registro STRING (hash sobre 28 columnas de negocio).
  - Cada columna lleva además tag sensibilidad_dato (Normal o Personal).
- **Vocabularios controlados:** rol_participante (Coejecutor/a, Ejecutor/a responsable); resultado_postulacion (solo Adjudicado); estado_proyecto (Vigente, No iniciado, Finalizado, Término anticipado, Adjudicado no ejecutado, Sin información); sexo_postulante (Femenino, Masculino). Sin vocabulario: instrumento, institucion_financiadora, pais_institucion_financiadora, categoria_superior_ocde, subcategoria_ocde, area_impacto_ods.
- **Clasificación de seguridad:** Interno (RUT y DV, y sexo_postulante propuesto como Personal; ningún campo Sensible).
- **RLS:** Sí. Acceso por unidad académica, tabla de control relacion_rut_unidad vía rut_academico.
- **Masking:** rut_academico, dv_academico y sexo_postulante; sin remuneraciones.
- **Reglas de calidad:**
  - QA-01 Completitud: PK sin nulos, 100%.
  - QA-02 Completitud: dv_academico, rol_participante, huella_registro, fuente_origen sin nulos, 100%.
  - QA-03 Completitud: titulo_proyecto, estado_proyecto, anio_convocatoria, monto_pecuniario_aprobado_uc, institucion_financiadora ≥ 95%.
  - QA-04 Unicidad: 0 duplicados en la PK.
  - QA-05 Consistencia: varianza de volumen vs participantes en Silver ≤ 5%.
  - QA-06 Consistencia: integridad referencial a proyectos y personas, 100%.
  - QA-07 Validez: rol_participante en vocabulario, 100%.
  - QA-08 Validez: estado_proyecto en vocabulario o NULL, 100%.
  - QA-09 Validez: resultado_postulacion solo «Adjudicado» o NULL, 100%.
  - QA-10 Validez: sexo_postulante en vocabulario o NULL, 100%.
  - QA-11 Validez: rut BIGINT positivo y dv 0-9 o K, 100%.
  - QA-12 Exactitud: dv coincide con módulo 11, ≥ 99%.
  - QA-13 Validez: formato DATE, 100%.
  - QA-14 Consistencia: término no anterior a inicio, 100%.
  - QA-15 Validez: 5 montos BIGINT ≥ 0, 100%.
  - QA-16 Validez: años no posteriores al actual y plazo entero > 0, 100%.
  - QA-17 Validez: fuente_origen = «Airtable DAC» y fecha_actualizacion ≥ fecha_creacion, 100%.

## 4. QA realizados (Sección 5)

La Sección 5 es la plantilla sin rellenar: sin fecha de revisión, sin puntajes por dimensión, sin veredicto, sin enlace a la revisión completa. No hay QA realizado registrado. Definition of Done del subtask «QA DEV»: no completa (subtarea en estado intake, sin checklist, sin asignado).

## 5. Build, Documentación y Gate

- **Build (Sección 4):** plantilla sin rellenar (enlace al repositorio, resultado de ejecución y decisiones técnicas con texto de marcador). Subtarea Build en estado build, asignada a Karina Oportus Ortega.
- **Documentación (Sección 6):** plantilla sin rellenar (estado, descripciones, tags, responsables, retrabajo-QA, fecha de publicación en UC DEV). Subtarea en intake.
- **Gate (Sección 7):** plantilla sin rellenar; sin veredicto ni deuda. Subtarea en intake.
- **Smoke Test PROD (Sección 8) y Cierre:** plantilla sin rellenar.

## 6. Comentarios (cronológico, tarea madre)

| Fecha | Autor (rol) | Resumen | Asignado / resuelto |
| --- | --- | --- | --- |
| 2026-08-28 | Karina Oportus Ortega (Analista) | Comparte la relación de tablas seleccionadas para la exploración Silver (imagen adjunta). Dirigido a Vicente Quintero. | no / no marcado |
| 2026-11-25 | Vicente Quintero (Coordinador) | Indica a Karina que la Spec Gold está en la Sección 3 pero faltaban elementos en la Exploración; pide, sin bloquear el avance: explorar roles_por_proyecto y personas en el formato de la Sección 2 (más proyectos.id); validar unicidad de id_proyecto + rut_academico; cuantificar proyectos sin participantes y personas sin RUT; confirmar si todos los participantes con RUT son académicos UC y reportar la estructura del array roles_por_proyecto; normalización en Silver (sin formato string-JSON, tipos DATE, INT, BIGINT, RUT 12345678-9; instrumento único por proyecto); indicar dónde viven anio_postulacion, anio_adjudicacion, fechas de rol y los 4 montos adicionales (si alguno no existe, quitarlo de la Spec); aclarar proyectos.name vs titulo_del_proyecto, institucion_que_financia y la unión con postulaciones N:1 (caso FASS); reportar si hay resultados de postulación distintos de «Adjudicado»; completar % de nulos de fecha_de_termino y resumen_del_proyecto. | asignado a Karina Oportus Ortega por Vicente Quintero / resolved = false |
| 2026-11-26 | Karina Oportus Ortega (Analista) | «Se realiza nuevamente la exploración silver con las nuevas columnas integradas.» | no / no marcado |

## 7. Hechos de contradicción o vacío (con fuente)

1. Estado de la tarea madre = build y subtarea Build en build; las Secciones 4 (Build), 5 (QA), 6, 7 y 8 están sin rellenar. Campo «Etapa del producto» = Priorizado.
2. El nombre de la tarea es «Proyectos de creación artística»; el Intake y la Spec llaman al producto «proyectos_creacion» y el nombre técnico es academico.proyectos_creacion. Un comentario de validación de la tarea Proyectos (2026-03-31) pedía el nombre proyecto_creacion_artisticas.
3. Intake: granularidad hipotética = una fila por postulación o adjudicación y alcance «limitado a proyectos adjudicados»; Spec: una fila por participante con RUT y «en cualquier estado».
4. Intake: PK candidata id_proyecto y «a evaluar» PK compuesta con rut_academico; Exploración Silver (Sección 2): «NO se requiere PK compuesta con RUT», la tabla está a nivel proyecto y no existe id_proyecto explícito; Spec: PK compuesta id_proyecto + rut_academico, con la unicidad aún pendiente de validar por la analista.
5. Exploración: la relación con personas se maneja vía array roles_por_proyecto «sin explotar filas»; Spec: una fila por participante (explota el array).
6. Exploración (Sección 2): «Requiere limpieza (REPLACE/FROM_JSON) en Gold» para campos string-JSON; Spec: «En Gold no se limpia ni se castea» y los campos llegan normalizados desde Silver. Un comentario del 2026-11-25 pide la normalización en Silver.
7. Exploración dice «Preguntas abiertas para la Spec: no hay» (en las dos exploraciones); el comentario del 2026-11-25 lista 9 elementos pendientes de exploración, marcado como no resuelto y asignado a Karina Oportus.
8. Exploración de 2026-11-26 (comentario) declara que se repitió con nuevas columnas; la tarea contiene una subsección «Exploración Silver 26-11-2026» pero no hay respuesta registrada a los puntos del comentario del 2026-11-25 (resolved = false).
9. Spec: campo disciplinar OCDE con 91% de nulos «pasa tal cual»; Exploración: «Decisión requerida en Gold: inferir disciplina desde codigo_proyecto, título o palabras clave» (severidad Alta), pregunta abierta «no hay».
10. Spec: 9 campos con «Provisional» u origen «por confirmar» en Silver (fechas de rol, anio_postulacion, anio_adjudicacion, 4 montos adicionales); Spec nombra solo algunos como excluibles si no existen (comentario del 2026-11-25).
11. Spec: Responsable técnico vacío; Sección 6 tiene la tabla de responsables vacía para responsable técnico.
12. Spec: sexo_postulante clasificado Personal «propuesta, por validar»; la clasificación del producto Interno queda condicionada a validación legal.
13. Spec incluye huella_registro sobre 28 columnas; las demás columnas listadas (cuenta de campos de negocio) no se enumeran en la spec.
14. Nombre de campos de monto en Spec: «pecuniario»; en la tarea Proyectos un comentario (2026-05-27) señaló la grafía «pecunario» en la tabla de producción de creaciones artísticas.
15. Subtareas QA DEV, Documentación, Gate GOBD y QA PROD sin asignado ni fecha; Intake sin asignado aunque está complete.
16. Campo «Nivel de Criticidad» y «Ciclo de trabajo» sin valor (en la tarea Proyectos tienen valor).
