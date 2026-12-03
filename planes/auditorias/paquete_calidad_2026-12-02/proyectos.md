# Paquete de calidad: Proyectos (investigación, divulgación y desarrollo)

Fuente: tarea madre ClickUp 86b8tqqrp (lista «Productos base»), leída el 2026-12-02 (solo lectura). Fechas en UTC.

## 1. Identificación

| Atributo | Valor |
| --- | --- |
| Nombre | Proyectos (investigación, divulgación y desarrollo) |
| Id de tarea | 86b8tqqrp |
| Estado actual | build |
| Tags | retrabajo_qa |
| Prioridad | Alta (high); coincide con el Intake («Prioridad: Alta») |
| Asignados en la tarea madre | ninguno |
| Tipo de producto | Tabla (Intake) / Tabla base (campo personalizado) |
| Tabla Gold | gold_dev.academico.proyectos y gold_prod.academico.proyectos |
| Campos personalizados | Nivel de calidad: Sin evaluar; Nivel de gobernanza: Sin evaluar; Nivel de criticidad: Media; Etapa del producto: Priorizado; Ciclo de trabajo: Ciclo 1; Formalidad responsable: De facto; Data Owner: Director/a Ejecutiva, VRIP; Data Steward: Por definir; Sistema de origen: Airtable VRIP; Proyecto: Migración DWI; Dominio: Académico; Tipo de trabajo: Producto de datos |
| Consumidor | Portafolio Académico |
| Actualización (Spec) | Semanal, domingos 1:00 |
| Última actualización de la tarea | 2026-12-02 19:12 |

## 2. Responsables

Por sección de la spec (declarado en la plantilla): Intake y Spec = Coordinador; Exploración, Build y Documentación = Analista; QA DEV y Smoke Test PROD = Analista QA; Gate = Coordinador. Spec: Responsable técnico = Karina Oportus; Data Steward del producto = DDC - Analista QA; Data Steward de origen = Por definir.

Subtareas:

| Subtarea | Estado | Asignado | Vencimiento |
| --- | --- | --- | --- |
| Intake | complete | Vicente Quintero | no tiene |
| Exploración Silver | complete | Karina Oportus Ortega | no tiene |
| Especificación Gold | complete | Vicente Quintero | no tiene |
| Build | complete | Karina Oportus Ortega | no tiene |
| QA DEV | backlog | Patricio Alarcón Cozano | 2026-12-09 |
| Documentación | backlog | Karina Oportus Ortega | 2026-12-10 |
| Gate GOBD | backlog | Vicente Quintero | 2026-12-10 |
| QA PROD | backlog | Patricio Alarcón Cozano | 2026-12-11 |
| Entrega de datos a Portafolio Académico | intake | Vicente Quintero | 2026-12-31 |

Ninguna subtarea trae checklists (checklists_count = 0 en cada una); no se observa checklist «Definition of Done» en QA DEV.

## 3. Spec Gold resumida

- **Granularidad:** una fila = proyecto + académico (RUT UC) + rol ejercido.
- **Sí entra:** proyectos de investigación, divulgación y desarrollo (financiamiento interno, nacional o internacional) postulados o adjudicados por académicos UC, gestionados por DINV (subinter, subnac) y DTD vía Airtable VRIP.
- **No entra:** proyectos de creación artística (DAC); investigadores externos sin RUT UC; 7 registros con RUT/DV inválido; 74 registros huérfanos de investigadores_por_proyecto (DTD) sin match en adjudicados; proyectos con tipo_de_proyecto = 'Proyecto Estudiante' (DTD).
- **Pendientes marcados en la spec (⚠️ equivalentes):** tipo_proyecto solo parcialmente derivable (derivación desde instrumento pendiente con el equipo de origen «antes del Build»); tipo_financiamiento: caso EXTERNO de subnac y DTD sin campo explícito pendientes; validación de moneda CLP en montos de subnac/DTD; mapeo de tipo_proyecto DTD pendiente; QA-09 y QA-10 con excepciones conocidas (pendiente de 100%).
- **PK:** id_proyecto_origen + rut_academico + rol_academico.
- **Columnas requeridas (nombre, tipo, sensibilidad):**
  - id_proyecto_origen STRING Normal; huella_registro STRING Normal (hash sobre las columnas de negocio); rut_academico BIGINT Personal; dv_academico STRING Personal; rol_academico STRING Normal; codigo_proyecto STRING Normal; titulo_proyecto STRING Normal; estado_proyecto STRING Normal; resultado_postulacion STRING Normal; resultado_postulacion_detalle STRING Normal; resumen_proyecto STRING Normal; palabras_clave_proyecto STRING Normal; tipo_proyecto STRING Normal; tipo_financiamiento STRING Normal; agencia_financiamiento STRING Normal; instrumento STRING Normal.
  - institucion_financiadora ARRAY<STRING> Normal (solo DTD, resto NULL); pais_institucion_financiadora ARRAY<STRING> Normal (solo DTD, resto NULL).
  - anio_convocatoria INT; anio_postulacion INT; anio_adjudicacion INT; plazo_ejecucion INT (Normal).
  - monto_total_aprobado_proyecto, monto_promedio_anual_aprobado, monto_total_uc_aprobado, monto_aprobado_subsidio, monto_aprobado_otros_aportantes: BIGINT Normal (CLP).
  - fecha_inicio_proyecto, fecha_termino_proyecto, fecha_inicio_rol, fecha_termino_rol: DATE Normal.
  - area_conocimiento_ocde, subarea_conocimiento_ocde, area_impacto_ods, unidad_academica_patrocinante: ARRAY<STRING> Normal.
  - proyecto_interdisciplinario STRING Normal; genero_investigador_principal STRING Personal.
  - fuente_origen STRING (dinv_subinter / dinv_subnac / dtd); equipo_gestion STRING (DINV o DTD); fecha_creacion, fecha_actualizacion TIMESTAMP; fecha_creacion_origen, fecha_actualizacion_origen TIMESTAMP (NULL, limitación documentada).
  - La tabla de campos de la spec contiene además una fila vacía antes de fuente_origen.
- **Vocabularios controlados:** rol_academico (Title Case; espacios extra no corregidos), estado_proyecto, resultado_postulacion, resultado_postulacion_detalle (13 valores, sentence case), tipo_proyecto (mapeo «pendiente»), tipo_financiamiento (Interno/Nacional/Internacional; EXTERNO pendiente), proyecto_interdisciplinario (Sí/No/Sin información). OCDE/ODS sin tabla de mapeo, se resuelven por catálogo en Build.
- **Clasificación de seguridad:** Interno (por contener rut_academico y dv_academico).
- **RLS:** Sí. Acceso por unidad académica, tabla de control relacion_rut_unidad.
- **Masking:** rut_academico y dv_academico siempre; sin campos de remuneración.
- **Reglas de calidad:**
  - QA-01 Completitud: PK sin nulos, 100%.
  - QA-02 Completitud: núcleo (titulo_proyecto, estado_proyecto, anio_postulacion, instrumento, fuente_origen, equipo_gestion) ≥ 95%.
  - QA-03 Unicidad: 0 duplicados en PK.
  - QA-04 Consistencia: varianza de volumen vs suma de 3 fuentes Silver tras exclusiones ≤ 5%.
  - QA-05 Validez: RUT/DV 100%.
  - QA-06 Validez: fuente_origen 100%.
  - QA-07 Validez: estado y resultado en vocabulario 100%.
  - QA-08 Validez: formato DATE 100%.
  - QA-09 Validez: tipo_financiamiento, pendiente de 100%.
  - QA-10 Validez: rol_academico Title Case, pendiente de 100% (~327 registros con espacios extra).
  - QA-11 Completitud: campos de alta nulidad, informativo, no bloqueante.

## 4. QA realizados (Sección 5)

La Sección 5 contiene una sola entrada: «Primera revisión QA 11-11-2026». Texto: se encontraron saltos de línea en el sondeo inicial, se bloqueó la tarea, se frenó el análisis de calidad y se levantó ticket a ingeniería; la revisión se retoma cuando ingeniería notifique la corrección. No hay puntajes por dimensión, ni veredicto, ni hallazgos con conteos en la Sección 5.

Resultados por regla QA publicados fuera de la Sección 5, en comentario de Karina Oportus (2026-11-10): QA 1 falla (213 casos por rol académico nulo desde origen); QA 2 aprueba; QA 3 sin duplicados; QA 4, 5, 6 pasan; QA 7 señalada con estado de proyectos en subinter «No adjudicado» y «No ratificado»; QA 8 pasa; QA 9 con 2 nulos; QA 10 pasa; QA 11 falla (con archivo de RUT no permitidos). Numeración tal como se escribió en el comentario.

Definition of Done del subtask «QA DEV»: el subtask está en backlog, sin checklist; no está completa.

## 5. Build, Documentación y Gate

- **Build (Sección 4):** enlace al repositorio de la tabla en gold_dev; «Resultado de ejecución en DEV» enlaza a un comentario (el de resultados QA de Karina, 2026-11-10). Decisiones técnicas declaradas: proyectos internos, nacionales o internacionales se clasifican como investigación; divulgación = instrumentos de subnac_gestion.postulaciones_proyectos (CIENCIA PUBLICA productos, espacios, p comunitarios, distribución; EXPLORA; EXPLORA SALUD MENTAL); proyectos de desarrollo no están definidos en origen. Subtarea Build en complete.
- **Documentación (Sección 6):** estado Borrador, «Documentación del producto: 10/11/2026». Descripción, objetivo y alcance rellenos; descripción de columnas copiada de la Spec; tags `clasificacion_dato` por columna. «¿Hubo retrabajo-QA?» marcado No. Fecha de publicación en UC: DEV y PROD con marcador sin rellenar. Subtarea Documentación en backlog.
- **Gate (Sección 7):** sin rellenar (plantilla), sin veredicto ni deuda. Subtarea Gate GOBD en backlog.
- **Smoke Test PROD (Sección 8) y Cierre:** sin rellenar.

## 6. Comentarios (cronológico, tarea madre; ninguno asignado a alguien salvo indicación; ninguno de las subtareas fue consultado fuera de la lectura de la tarea)

| Fecha | Autor (rol) | Resumen | Asignado / resuelto |
| --- | --- | --- | --- |
| 2026-03-24 | Vicente Quintero (Coordinador) | Revisión 23/03/2026 DEV [Rechazado]. Compara columnas DWI vs Databricks para cinco proyectos (nacionales 31 vs 33, internacionales 32 vs 33, internos 31 vs 33, creaciones artísticas 29 vs 33, divulgación 25 vs 33), cada uno marcado APROBADO en estructura con lista de columnas faltantes y extras y la observación de cambio de nombre por estándar. Tipo de datos: rechazado, la mayoría está como string; propone estructura de 33 columnas con tipos. Arquitectura: rechazado; debe reestructurarse, el módulo proyecto_general debe centralizar todos los proyectos sin filtros previos. | no / no marcado |
| 2026-03-31 | Dario Saavedra Contreras (revisor; rol no declarado en el texto) | Segunda validación en DEV, por proyecto: falta la columna «Proyecto titulo» en todos, «Agencia» en divulgación; creación artística debe llamarse proyecto_creacion_artisticas; sub_area_de_conocimiento_ocde sin cruce de tabla (llega el id de Airtable); en proyectos generales faltan columnas para filtros (ej. tipo de fondo, institución del investigador). | no / no marcado |
| 2026-04-20 | Dario Saavedra Contreras | Validación en producción: no existe esquema academico en gold_prod, por lo que no hay ningún producto base de proyectos. | no / no marcado |
| 2026-05-27 | Dario Saavedra Contreras | Validación en producción por tipo de proyecto. Divulgación: 43 variables iguales en Prod y Dev; 16.080 vs 15.360 registros (720 de diferencia); alertas de columnas redundantes (rut, pa_rut, pa_rut_from_roles; resultado_de_postulacion y pa_resultado_de_postulacion; roles). Internacionales: 43 variables; 11.408 vs 8.310 (3.098, ~27% menos en Dev). Internos: 43 variables; 59.976 vs 55.800 (4.176, ~7%). Nacionales: 43 variables; 64.291 vs 58.234 (6.057, ~9,4%); alerta de varianza cero en pais_institucion_que_financia. Creaciones artísticas: 33 variables; 696 vs 692; errores tipográficos «pecunario» en 5 columnas de monto y 3 nombres distintos a las otras bases (categoria_superior_ocde, subcategoria_ocde, objetivo_ods). Menciona a Victor Araneda y Vicente Quintero. | no / no marcado |
| 2026-05-27 | Vicente Quintero (respuesta en hilo de la validación; id de comentario en el hilo del 2026-05-27) | Pide fijarse en la calidad de la columna instrumento: proyectos internos incluyen instrumentos de financiamiento nacionales; puede pasar en otras tablas. | no / no marcado |
| 2026-05-29 | Dario Saavedra Contreras (hilo) | Al revisar los instrumentos no puede definir cuál es nacional, interno o internacional; consulta si existe documentación y si lo ve el Analista de PA o la VRIP; adjunta catastro de instrumentos. | no / no marcado |
| 2026-05-29 | Vicente Quintero (hilo) | Pide a Dario revisar dos insumos (definiciones VRIP de instrumentos y categorías; código Postgres de cada cubo en DWI) para generar una lista que valide la VRIP. | no / no marcado |
| 2026-06-15 | Dario Saavedra Contreras | Estructura de filtro de instrumentos: dominios permitidos de fuente de financiamiento (Externo nacional, Externo internacional, Interno) y tipo de proyecto (Investigación, Investigación aplicada, Divulgación); reglas de validación por combinaciones exactas. Menciona a Victor Araneda. | no / no marcado |
| 2026-06-16 | Victor Araneda Sepúlveda (Analista Senior) (hilo del anterior) | Responde que, al no estar homologado el tipo de proyecto con los valores indicados, solo se tomarán en cuenta los que tengan el valor «Proyecto». | no / no marcado |
| 2026-09-09 | Karina Oportus Ortega (Analista) | Pregunta a Vicente Quintero y Victor Araneda en qué tipo de moneda llegan los montos originales. | no / no marcado |
| 2026-09-09 | Karina Oportus Ortega | Solicita al equipo de ingeniería cambiar el formato de los montos a bigint y corregir columnas con formato inválido. | no / no marcado |
| 2026-09-29 | Karina Oportus Ortega | Agrega la tabla tipo_de_cambio por necesidad de moneda en proyectos internacionales. | no / no marcado |
| 2026-10-30 | Karina Oportus Ortega | «Se bloquea por falta de tablas y columnas.» | no / no marcado |
| 2026-11-10 | Karina Oportus Ortega | «En tipo de proyecto de desarrollo no está definido desde origen.» | no / no marcado |
| 2026-11-10 | Karina Oportus Ortega | Resultados de reglas QA (ver sección 4 de este documento), con adjuntos de evidencia. Menciona a Vicente Quintero y Patricio Alarcón. | no / no marcado |
| 2026-11-10 | Patricio Alarcón Cozano (Analista QA) | Encontró saltos de línea; adjunta dos documentos (columnas con saltos y filas con saltos) para aislarlos. Dirigido a Karina Oportus. | no / no marcado |
| 2026-11-17 | Karina Oportus Ortega | Se agrega columna de fecha de actualización y creación en gold. | no / no marcado |
| 2026-11-18 | Vicente Quintero | «¿En qué estamos acá? No veo la razón del bloqueo ni la tabla de QA DEV.» Pide actualización. | no / no marcado |
| 2026-11-18 | Patricio Alarcón Cozano (hilo) | Explica que encontró saltos de línea, levantó el bloqueo, se paró la revisión QA y se avisó a ingeniería; lo anotará en su sección. | no / no marcado |
| 2026-12-02 11:00 | Vicente Quintero | Resultados de validación de academico.proyectos vs lo que DWI entrega a Portafolio Académico. Diferencia de volumen a favor de la PCD explicada por filtros temporales de los cubos. Problemas: faltan 462 co-investigadores del Concurso de Investigación Interdisciplinaria; 609 registros de cubo_proyectos_internos_pa no están en academico.proyectos (incluye 22 filas DTD y 23 proyectos que no existen); faltan 581 registros de cubo_proyectos_nacionales_pa (cruce por rut + título). Campos que faltan: codigo_proyecto, genero_investigador_principal, pais_institucion_que_financia. Próximos pasos: revisar insumos adjuntos y determinar motivo; agregar columnas codigo_proyecto, genero_investigador_principal, institucion_financiadora y pais_institucion_que_financia según nueva definición de la Spec; continuar el avance sin esperar la resolución de los saltos de línea y, si no se resuelven, documentar la limitación en QA DEV. Dirigido a Karina Oportus. | no asignado formalmente / no marcado |
| 2026-12-02 18:47 | Karina Oportus Ortega | Responde que, según la reunión con el origen, no existe una institución cofinanciadora para institucion_financiadora; el país de la institución financiadora en internacionales se obtiene de consolidado, en nacionales se asume Chile y en DTD viene del país de la institución que financia; para que entren todos los académicos también se sacarían los roles 2 evitando la pérdida de datos informada en el contraste con DWH. Reacción de Vicente Quintero (1). | no / no marcado |
| 2026-12-02 18:55 | Vicente Quintero | Pregunta a Karina Oportus cómo se llenaba institucion_financiadora en DWI, para replicar esa lógica. | no / no marcado |
| 2026-12-02 19:05 | Karina Oportus Ortega (hilo del anterior) | Pregunta a Vicente Quintero cómo se llamaba en los proyectos antiguos la columna de la institución cofinanciadora. | no / no marcado |

Nota de orden: los comentarios de 2026-12-02 18:47 (respuesta de Karina), 18:55 (pregunta de Vicente) y 19:05 (hilo) aparecen cruzados entre sí: la respuesta de Karina precede a la pregunta que parece responder.

## 7. Hechos de contradicción o vacío (con fuente)

1. Tag `retrabajo_qa` presente en la tarea; Sección 6 declara «¿Hubo retrabajo-QA?» = No (Documentación, 10/11/2026).
2. Estado de la tarea madre = build; subtarea Build = complete; Documentación (Sección 6) está en Borrador con fecha 10/11/2026 mientras QA DEV está en backlog y la Sección 5 no tiene veredicto.
3. Campo «Etapa del producto» = Priorizado mientras el estado es build.
4. La Sección 5 fecha la primera revisión QA el 11-11-2026; los resultados por regla QA y el aviso de saltos de línea están en comentarios del 2026-11-10; Sección 4 enlaza como «resultado de ejecución en DEV» a un comentario de resultados QA.
5. Comentario del 2026-11-18 de Vicente («No veo la razón del bloqueo ni la tabla de QA DEV») frente a Sección 5 que declara el bloqueo por saltos de línea; el 2026-12-02 Vicente indica continuar sin esperar la resolución de los saltos de línea.
6. Spec: tipo_proyecto con derivación «pendiente de resolver antes del Build»; Build (Sección 4) define investigación/divulgación por instrumento y declara que desarrollo no está definido en origen; Spec mantiene «Investigación / Divulgación / Desarrollo» y el mapeo como pendiente.
7. Spec: institucion_financiadora y pais_institucion_financiadora son ARRAY<STRING> «solo disponible en DTD»; comentario de Karina (2026-12-02) describe origen para internacionales, nacionales (Chile) y DTD y que no existe cofinanciadora; comentario de Vicente (2026-12-02) lista institucion_financiadora y pais_institucion_que_financia (nombre distinto al de la Spec) como columnas por agregar.
8. Spec y Documentación (Sección 6) incluyen codigo_proyecto y genero_investigador_principal; comentario del 2026-12-02 los lista como campos que faltan en academico.proyectos.
9. Sección 6 (Documentación) omite en su lista de columnas visibles las columnas institucion_financiadora y pais_institucion_financiadora (presentes en la Spec).
10. Spec excluye proyectos de creación artística (DAC); comentarios de 2026-03-24, 2026-03-31 y 2026-05-27 revisan «creaciones artísticas» como parte de este producto, con 5 productos separados (nacionales, internacionales, internos, divulgación, creación artística), y el comentario del 2026-03-24 rechaza la arquitectura pidiendo un módulo proyecto_general sin filtros; la Spec define una sola tabla.
11. Spec fija 33+ columnas con tipos BIGINT/DATE/INT; comentario del 2026-03-24 declaraba tipos mayormente STRING (rechazado); no hay evidencia posterior en la tarea de revisión de tipos contra la Spec actual.
12. Spec QA-04: varianza de volumen ≤ 5%; comentarios del 2026-05-27 reportan diferencias de 7% a 27% entre Prod y Dev en proyectos internos e internacionales, y comentario del 2026-12-02 reporta 609 y 581 registros faltantes frente a cubos de DWI. Sección 5 no tiene medición de QA-04.
13. Comentario del 2026-04-20: no existe esquema academico en gold_prod; Spec nombra gold_prod.academico.proyectos como destino.
14. Spec describe fecha_inicio_rol como inexistente en subinter (0 de 10.595); el Intake/Spec no indica el tratamiento de ese vacío más allá de «alta nulidad».
15. Sección 7 (Gate) y Sección 8 (Smoke Test) sin rellenar; subtareas Documentación, Gate y QA PROD tienen vencimiento entre 2026-12-10 y 2026-12-11 con estado backlog.
16. Subtarea QA DEV vence 2026-12-09; no tiene checklist «Definition of Done».
17. Spec: Responsable técnico = Karina Oportus; campo «Data Steward» de la tarea = Por definir; «Data Steward del producto» = DDC - Analista QA.
18. Los comentarios del 2026-12-02 (18:47, 18:55, 19:05) preguntan por la lógica de institucion_financiadora en DWI sin respuesta registrada a esa pregunta.
