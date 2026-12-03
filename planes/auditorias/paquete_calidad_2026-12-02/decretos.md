# Paquete de calidad: Decretos (tarea 86b8trvvp)

Recopilado el 2026-12-02 desde ClickUp (solo lectura). Fuentes: tarea madre, sus subtareas (incluida la checklist del subtask QA DEV), 44 comentarios de la madre (25 + 19 en dos páginas) y 15 respuestas en hilos, más los comentarios de las subtareas. No se copian valores de ejemplo, RUT, nombres de personas beneficiarias ni números de decreto individuales.

## 1. Identificación

| Atributo | Valor |
| --- | --- |
| Nombre | Decretos |
| Id de tarea | 86b8trvvp |
| Lista | Productos base (901414418086), carpeta Operación Continua |
| Estado actual | qa prod |
| Tags | bloqueada |
| Prioridad | alta |
| Tipo de producto (campo) | Tabla base |
| Tipo de trabajo | Producto de datos |
| Tabla Gold (spec) | gold_dev.academico.decretos y gold_prod.academico.decretos |
| Nivel de calidad (campo) | Sin evaluar |
| Nivel de gobernanza (campo) | Sin evaluar |
| Nivel de criticidad (campo) | Alta |
| Etapa del producto (campo) | DEV |
| Ciclo de trabajo / Proyecto | Ciclo 1 / Migración DWI |
| Data Owner / Data Steward (campos) | Director/a de Desarrollo Académico, DDA / Jefe/a de Carrera y Estudios, DDA |
| Sistema de origen | Sistema de Nombramientos Académicos |
| Formalidad responsable | De facto |
| Asignados en la tarea madre | ninguno |
| Creada por | Vicente Quintero |

## 2. Responsables

Por sección de la tarea (según el encabezado de cada sección): Introducción, Sección 1 (Intake) y Sección 7 (Gate): Coordinador. Sección 2 (Exploración), 4 (Build) y 6 (Documentación): Analista. Sección 5 (QA DEV) y 8 (Smoke Test PROD): Analista QA. La Sección 3 (Spec) no declara responsable en su encabezado.

Subtareas:

| Subtarea | Id | Estado | Asignado | Vencimiento |
| --- | --- | --- | --- | --- |
| Gestionar reu con proveedor | 1k59w4vcnz2 | complete | Vicente Quintero | 2026-11-17 |
| INCIDENCIA - No llegan académicos a Silver | 1k59w4veke7 | backlog | Víctor Araneda (VICTOR MANUEL ARANEDA SEPULVEDA) | 2026-12-01 (prioridad urgente) |
| Intake | 86bb1qdrr | complete | Vicente Quintero | sin fecha |
| Exploración Silver | 86bb1qdrt | complete | Belén Zelada Alzamora | sin fecha |
| Especificación Gold | 86bb1qdrw | complete | Vicente Quintero | sin fecha |
| Build | 86bb1qdry | complete | Karina Oportus Ortega | sin fecha |
| QA DEV | 86bb1qdt0 | complete | Patricio Alarcón Cozano | sin fecha |
| Documentación | 86bb1qdt2 | complete | Karina Oportus Ortega | sin fecha |
| Gate GOBD | 86bb1qdt4 | backlog | sin asignar | sin fecha |
| QA PROD | 86bb1qdt5 | backlog | sin asignar | sin fecha |

Otros nombres que aparecen en los comentarios: Dario Saavedra Contreras (revisión de comparación DWI vs Databricks, rol no declarado en la tarea), Vicente Farías (mencionado como contraparte de ingeniería).

## 3. Spec Gold resumida

**Identificación:** descripción: decretos de nombramiento académico con estado de aprobación válido (Aprobado Nivel III o Firmado), vigentes y no vigentes. Clasificación del producto declarada: Interno. Tasa de actualización: semanal, domingos 1:00. Responsable técnico: vacío en la spec. Consumidores (Sección 1): Portafolio Académico, SIES.

**Fuentes (spec):** una sola tabla, silver_dev.decretos.decrees_requests. La exploración (Sección 2) lista además decrees_dn_current, employees, spriden y las versiones DEPRECADAS en silver.buk.

**Granularidad:** cada fila es la relación entre un académico y una unidad académica, formalizada por un decreto. Pueden existir N filas según las unidades donde está nombrado; jerarquia_unidad_academica indica primaria o secundaria.

**Sí entra:** decretos válidamente aprobados (Aprobado Nivel III o Firmado); nombramientos compartidos; dobles nombramientos.

**No entra:** solicitudes rechazadas o en trámite; decretos de rectoría que no nombran un académico en una unidad (cargos, comisiones). La Sección 1 indica que se desarrollará otro producto para el historial de solicitudes.

**PK:** id_decreto + rut_academico + id_unidad_academica (tres campos marcados como PK).

**Columnas requeridas (39 en la spec):** nombre, tipo, clasificación.

| Columna | Tipo | Clasificación |
| --- | --- | --- |
| id_decreto | BIGINT | Normal |
| huella_registro | STRING | Normal (hash de 18 columnas, incluye vigencia_por_fecha) |
| numero_decreto | INT | Normal |
| rut_academico | BIGINT | Personal |
| dv_academico | STRING | Personal |
| id_estado_nombramiento | INT | Normal |
| estado_nombramiento | STRING | Normal |
| id_categoria_academica | INT | Normal |
| categoria_academica | STRING | Normal |
| id_planta_academica | INT | Normal |
| planta_academica | STRING | Normal |
| clase_nombramiento | STRING | Normal |
| id_tipo_nombramiento | INT | Normal |
| tipo_nombramiento | STRING | Normal |
| id_unidad_academica | INT | Normal |
| unidad_academica | STRING | Normal |
| id_jerarquia_unidad_academica | STRING | Normal |
| jerarquia_unidad_academica | STRING | Normal |
| estado_categoria | STRING | Normal |
| id_nombramiento_compartido | STRING | Normal |
| id_estado_nombramiento_compartido | INT | Normal |
| estado_nombramiento_compartido | STRING | Normal |
| fecha_inicio_decreto | DATE | Normal |
| fecha_fin_decreto | DATE | Normal |
| id_vigencia_por_fecha | INT | Normal |
| vigencia_por_fecha | STRING | Normal |
| solicitud_fecha_inicio | DATE | Normal |
| solicitud_fecha_aprobado_nivel_i / _ii / _iii | DATE | Normal |
| solicitud_fecha_aprobado_firmado | DATE | Normal |
| fuente_origen | STRING | Normal (valor fijo) |
| fecha_creacion_origen, fecha_actualizacion_origen | TIMESTAMP | Normal |
| fecha_creacion, fecha_actualizacion | TIMESTAMP | Normal |

Reglas destacadas: fecha_actualizacion toma, por id_decreto + rut_academico + unidad_academica, el registro con last_updated más reciente; vigencia_por_fecha = 'Vigente' si fecha_fin > fecha actual; se excluyen nombramientos compartidos con estado 3 (Expirado); k de DV en minúscula.

**Vocabularios controlados (9 en la spec):** estado_nombramiento (Firmado 8, Aprobado Nivel III 6); categoria_academica (lista de ids y nombres, sin cantidad declarada en la spec salvo que la sección de documentación requerida menciona 54 valores pendientes de validación con DDA); planta_academica (Adjunta 23, Ordinaria 20, Especial 21, honoraria 1080 que se mapea a Honoraria, Postdoctoral 22); clase_nombramiento (simple, doble, compartido); tipo_nombramiento (13 ids); tabla de mapeo de tipo_interdisciplina a jerarquía y clase; estado_categoria (Vigente, No vigente); vigencia_por_fecha (1, 0); estado_nombramiento_compartido (2 Usado, 1 Inicial, NULL).

**Seguridad:** clasificación Interno (motivo: contiene rut y dv). RLS: sí, por columna unidad académica; tabla de control: no aplica. Column masking: rut_academico y dv_academico. (La sección «Consideraciones de acceso» al final de la spec indica «Confidencial».)

**Reglas de calidad (QA-01 a QA-26 menos QA-03):**

| Regla | Dimensión | Descripción resumida | Umbral |
| --- | --- | --- | --- |
| QA-01 | Completitud | identificadores y descriptivos obligatorios no nulos (20 campos) | 100% |
| QA-02 | Completitud | id/categoria_academica no nulos | 100% |
| QA-04 | Completitud | coherencia de nulos del bloque compartido cuando clase = simple | 100% |
| QA-05 | Unicidad | sin duplicados en la PK | 100% |
| QA-06 | Unicidad | numero_decreto + año no se repite salvo compartido o multi-unidad | 100% de repeticiones explicadas |
| QA-07 | Validez | rut_academico numérico sin puntos ni guion | 100% |
| QA-08 | Validez | dv_academico en {0-9, k} minúscula | 100% |
| QA-09 | Validez | estado_nombramiento en {6,8} y {Firmado, Aprobado Nivel III} | 100% |
| QA-10 | Validez | planta_academica en el vocabulario, sentence case | 100% |
| QA-11 | Validez | tipo_nombramiento en vocabulario | 100% |
| QA-12 | Validez | clase_nombramiento en vocabulario | 100% |
| QA-13 | Validez | jerarquia en {Primaria, Secundaria} | 100% |
| QA-14 | Validez | estado_categoria en {Vigente, No vigente} | 100% |
| QA-15 | Validez | id/vigencia_por_fecha en dominio | 100% |
| QA-16 | Validez | estado compartido en {NULL, 1, 2}; sin valor 3 | 0% de registros con valor excluido |
| QA-17 | Validez | fechas en formato válido y rango razonable | 100% |
| QA-18 | Validez | fuente_origen valor fijo | 100% |
| QA-19 | Consistencia | fecha_fin >= fecha_inicio | 100% |
| QA-20 | Consistencia | vigencia_por_fecha coherente con fecha_fin y fecha actual | 100% |
| QA-21 a QA-24 | Consistencia | coherencias entre id y descripción (vigencia, compartido, jerarquía, clase) | 100% |
| QA-25 | Consistencia | estado_categoria = Vigente en todos los registros | 100% |
| QA-26 | Consistencia | reconciliación de volumen vs Silver | 2% tras filtro por estado_nombramiento |

## 4. QA realizados (Sección 5 de la tarea)

Definition of Done del subtask «QA DEV» (86bb1qdt0): checklist «Definition of Done» con 7 de 7 ítems resueltos (ejecutar reglas de la spec; documentar cada regla con evidencia; reconciliación de volumen vs Silver, umbral 5%; integridad de PK; si falla, mover a Build y tag retrabajo-QA; si pasa, completar Sección 5; aplicar tag listo-para-pull solo si aprobado). Subtask cerrado el 2026-10-02 (campo date_closed del subtask). El campo de descripción del subtask está vacío.

| Revisión (título en la tarea) | Resultado declarado |
| --- | --- |
| Primera revisión QA 02-07-2026 | Tabla con filas de reglas sin puntajes. Reconciliación vs Silver: caída aproximada de 12.000 filas atribuida a filtros; variación residual 0,04%. Observaciones: revisar planta_academica; presencia de fechas de inicio posteriores a fecha de fin. Veredicto: la celda lista «Aprobado / Rechazado» sin marcar y añade «Se etiqueta como retrabajo_qa». |
| Segunda revisión 31-08-2026 | «Actualización post retrabajo»: veredicto sin marcar (Aprobado / Rechazado), motivo: correcciones de formato; pendientes de origen no bloqueantes. |
| Tercera revisión QA 30-09-2026 | Integridad 100; Precisión 100 (se caen unos 43 casos, dentro del umbral 0,05%); Validez 95; Singularidad 100; Puntualidad 100 (actualizado hace 1 día). Veredicto: QA 99.0 (opciones Aprobado/Rechazado sin marcar). Hallazgos en Validez: 156 casos con «PostDoctoral» frente a «Posdoctoral»; 1 registro con fecha_inicio de año 0025; 1.213 registros con fecha_fin = 2999-12-31 (placeholder); 129 registros con fecha_fin < fecha_inicio; problema de vigencia porque el cálculo de «hoy» se fija en cada carga semanal (descrito como bajada de puntaje a 75 en los indicadores afectados). |
| Cuarta revisión QA (sin fecha en el título) | Se rehace porque la tabla se rompió y hubo correcciones menores. Integridad 100; Precisión 100; Validez 96.7 (fechas fuera de rango y fechas fin mayores que inicio, según el texto); Singularidad 100; Puntualidad 100. Veredicto: QA 99.3 (verde). |

Revisiones documentadas en comentarios (fuera de la Sección 5):
- 2026-08-31, Patricio Alarcón Cozano: «Revisión QA: Rechazada». QA-01: 16 nulos en numero_decreto, 1 en dv_academico, 6 en planta_academica. QA-10: 156 registros con «Postdoctoral» (d minúscula) frente a «PostDoctoral» de la spec. QA-19: 129 decretos con fecha_fin < fecha_inicio. QA-20: 28 registros «Vigente» con fecha fin pasada.
- 2026-09-30, Patricio Alarcón Cozano: verifica que se corrigieron los id duplicados; faltan normalizar «Postdoctoral» con d minúscula y corregir el cálculo de la fecha vigente; el resto cumple.
- 2026-09-30, Patricio Alarcón Cozano: «listo! aprobada».
- 2026-10-27, Karina Oportus Ortega: nuevas pruebas QA con QA1, QA4, QA6 y QA19 con falla, y QA26 con el desglose de exclusión: 283 excluidos por estado compartido = 3 (Expirado) y 92 por otra causa.
- 2026-10-28, Karina Oportus Ortega: informa 17 id_decreto duplicados con distinto RUT.

Hallazgos con conteos citados por la analista (hilo del 2026-08-26): QA-01: 23 filas con nulos (se deja por el momento); QA-04: 5 registros con valor «No» en origen que tienen id_nombramiento_compartido (se tratan como null); QA-06: 1.486 fallos y, tras cambiar la regla a decreto + año, 10.593 repeticiones de las que 9.644 no explicadas; QA-17: 1 registro con año 0025; QA-19: 129 fallos; QA-25 fallará por el cambio de columnas de categoría; QA-26: diferencia de 295 registros por exclusión de compartidos Expirados, luego 0,32% tras filtro.

## 5. Build, Documentación, Gate, QA PROD y Smoke Test PROD

**Build (Sección 4):** enlaces al notebook de desarrollo (apunta a gold_dev.security_prueba.decretos) y a dos comentarios de observaciones. Decisiones técnicas declaradas: se modifica QA 6 (se evalúa id_decreto + año); cambio en la definición de id_categoria_academica y categoria_academica; se elimina QA 25 porque fallará por ese cambio. Subtask Build: complete.

**Documentación (Sección 6):** estado «Borrador» marcado; documentación fechada 05-10-2026 con descripción, objetivo, alcance (94.425 filas, 18.125 académicos/as, 54 unidades, 49 categorías, 5 plantas, 13 tipos de nombramiento), tabla de descripción de columnas, tags de producto (clasificacion_producto Interno; data_owner; data_steward; responsable_tecnico) y tags por columna (rut_academico y dv_academico Personal; el resto Normal). «¿Hubo retrabajo-QA?»: Sí; ajustes: «Postdoctoral» con d minúscula y corrección del filtro de PK. Fecha de publicación en Unity Catalog: DEV y PROD con la plantilla sin completar ([dd-mm-aaaa]). Subtask Documentación: complete. Comentario 2026-10-05 de Karina Oportus Ortega: «listo documentación sección 6».

**Gate de Gobernanza (Sección 7):** clasificación Interno. «Tags y permisos en UC coinciden»: No se han implementado, deuda técnica. RLS: sí requerido, patrón aplicado: ninguno aún. Tratamiento diferenciado: No. Contiene datos personales: Sí; procedimiento ARCO: no aún, deuda. Veredicto: «Aprobado para PROD, con deudas de implementación de criterios de gobernanza por falta de definición». Comentario del Coordinador 2026-10-02: «Se aprueba el paso a PROD», con deuda técnica: documentar tarea ClickUp (asignada a Karina Oportus Ortega), documentar en Unity Catalog, proteger datos, fechas de auditoría. Subtask Gate GOBD: backlog, sin asignar.

**QA PROD / Smoke Test PROD (Sección 8):** «Primera revisión QA Prod» está con la plantilla sin completar (conteos de DEV, PROD y diferencia vacíos; veredicto sin marcar). Subtask QA PROD: backlog, sin asignar. Lo declarado fuera de la sección: comparación de volumen DEV vs PROD del 2026-10-15 (93.423 en DEV vs 93.395 en PROD, 28 filas de diferencia) y comparación de tablas de origen (decrees_dn_current: 9.336 filas en DEV vs 1.986 en PROD; decrees_requests: 104.098 en DEV vs 104.129 en PROD), ver comentarios. La tarea está en estado qa prod con tag bloqueada.

## 6. Comentarios (44 en la tarea madre, orden cronológico; más 2 en la subtarea incidencia)

Resueltos: solo se indica «resuelto: sí/no» cuando ClickUp devuelve el campo; en los demás casos ClickUp no entrega estado (sin asignación ni marca).

| # | Fecha | Autor (rol) | Resumen fiel | Asignado / Resuelto |
| --- | --- | --- | --- | --- |
| 1 | 2026-03-24 | Dario Saavedra Contreras (revisor de comparación DWI/Databricks) | Revisión [Rechazados]: modificar tipos de datos y columnas faltantes en gold_dev.academico.decreto frente al cubo de DWI. Compara estructura (DWI 16 columnas, Databricks 31; registros DWI 91.323, Databricks 90.000 aprox.), lista columnas que coinciden, que faltan en cada lado, tipos de datos y observaciones de nomenclatura, NaN como texto y formato mixto de fechas; recomienda asegurar que la ausencia de unidad_secundaria no afecte reportes de facultades compartidas. Dirigido a Víctor Araneda. | sin asignar; 1 respuesta |
| 1a | 2026-06-04 | Víctor Araneda (Analista Senior) | Respuesta: se limpiaron id_nom_compartido (ahora id_nombramiento_compartido) e id_planta_academica y se definieron tipos; unidad_secundaria queda a la espera de la regla de negocio. | |
| 2 | 2026-03-27 | Víctor Araneda | Constancia de que existen las columnas de nombramiento compartido pero no aparece columna de categoría ni de unidad del compartido, salvo que esté implícita; correcciones realizadas. | |
| 3 | 2026-04-01 | Dario Saavedra Contreras | Validación [Rechazada]: faltan numero_solicitud, antecedente_decreto, unidad_secundaria; la primera tiene datos en DWI, las otras dos no. | 1 respuesta |
| 3a | 2026-04-06 | Víctor Araneda | Esas columnas actualmente no están en BUK; si se necesitan, hay que coordinar estrategia. | |
| 4 | 2026-04-06 | Dario Saavedra Contreras | Si no llegan las columnas no hay nada que hacer por ahora; validación [Aceptada]; ver cómo obtenerlas si alguna fuente las necesita. | |
| 5 | 2026-05-29 | Dario Saavedra Contreras | Revisión del producto en producción: volumetría (PROD 94.292, DEV 94.283, DWI 92.142), mismas 34 variables en PROD y DEV; alertas por columnas que existen en DWI y no en PROD (numero_solicitud, antecedente_decreto, unidad_secundaria) y por datos personales desagregados en PROD frente a solo rut en DWI. | sin asignar |
| 6 | 2026-05-29 | Vicente Quintero (Coordinador) | Pide revisar el diagnóstico a Víctor; el decreto no debe tener nombres ni apellidos, eso vive en Persona. | |
| 7 | 2026-06-02 | Víctor Araneda | Consulta si la lógica de dobles nombramientos va a quedar o si ya se acordó la regla. | |
| 8 | 2026-06-09 | Vicente Quintero | Se define eliminar las columnas nombres, primer_apellido, segundo_apellido; luego se pasa a PROD. | |
| 9 | 2026-07-01 | Belén Zelada Alzamora (Analista) | Se hizo el cambio de orden y de tipos de datos; queda pendiente solicitar a ingeniería la fecha_creacion (nulos por ahora). Dirigido a Patricio Alarcón Cozano. | asignado a Vicente Quintero; resuelto: no |
| 10 | 2026-07-02 | Patricio Alarcón Cozano (Analista QA) | Revisión [Rechazado]: confirmar duplicados en id_decreto (486), validez de la PK (73 combinaciones repetidas), año mínimo 25 en fecha_inicio_decreto, tipos integer pendientes de validación, mayúsculas en estado_nombramiento y «honorario» en planta_academica, id_vigencia_por_fecha no está en campos requeridos, confirmar con DDA la categoría «Posdoctoral», sin nulos en estado_tipo_nombramiento. Pendientes: incorporar fecha_creacion y confirmar vocabulario de categoria_academica. | sin asignar |
| 11 | 2026-07-13 | Vicente Quintero | Redefinición por inclusión de nuevos datos: se modifica la definición para incorporar unidades académicas secundarias, jerarquía y clase de nombramiento (simple, doble, compartido). | |
| 12 | 2026-07-14 | Belén Zelada Alzamora | Updates: quedan 18 filas duplicadas sin diferencias; valores «25» en años de fecha_inicio_decreto (2 casos); columnas agregadas clase_nombramiento, tipo_interdisciplina, jerarquia_unidad_academica; pendientes fecha_creacion_origen y fecha_actualizacion_origen; se agrega id_vigencia_por_fecha. | asignado a Víctor Araneda; resuelto: no |
| 13 | 2026-07-20 | Belén Zelada Alzamora | En Databricks existen id_tipo_decreto y tipo_decreto que repiten id_tipo_nombramiento y tipo_nombramiento; considerar para la próxima actualización. | |
| 14 | 2026-08-13 | Karina Oportus Ortega (Analista) | Pregunta cómo dejar jerarquia_unidad_academica si su id es null. | |
| 15 | 2026-08-13 | Vicente Quintero | Responde «Primaria». | |
| 16 | 2026-08-13 | Karina Oportus Ortega | Explica que el DV no viene en el origen BUK y se usó employees (document_number) y spriden de Banner para obtenerlo. | 1 respuesta |
| 16a | 2026-08-14 | Vicente Quintero | No le gusta agregar dependencias con otros sistemas (más puntos de falla); trabajar con ingeniería para corregir la ingesta del DV desde el Sistema de Nombramientos y averiguar si existen fechas de creación y actualización en origen. | |
| 17 | 2026-08-25 | Karina Oportus Ortega | Adjunta el archivo de valores nulos; la última fila (id_decreto 118807) tiene dv nulo porque es un RUT inventado. | |
| 18 | 2026-08-26 | Karina Oportus Ortega | Resultados QA: QA1 23 filas con nulos (se deja por ahora); QA4 5 registros «No» en origen con id compartido (tratar como null); QA6 1.486 fallos (número de decreto se repite para varios RUT); QA17 1 registro con año 0025; QA19 129 fallos; QA25 fallará por cambio de columnas de categoría; QA26 diferencia de 295 por exclusión de Expirados. | 4 respuestas |
| 18a-d | 2026-08-26 | Vicente Quintero y Karina Oportus Ortega | Quintero: QA1 entregar archivo; QA4 de acuerdo; QA6 consultado al Data Steward; QA17 vencido; QA19 sin acción por ahora; se elimina QA25. Oportus: QA1 y QA26 0,32% tras filtro. Quintero: se modifica QA6 para incluir el año; es lo último por validar para pasar a QA. Oportus: con la regla nueva QA-06 muestra 10.593 repeticiones de decreto + año, 9.644 no explicadas por ser decretos colectivos; sugiere analizar id_decreto + año. | |
| 19 | 2026-08-31 | Patricio Alarcón Cozano | Revisión QA: {Rechazada}. Detalle de QA-01, QA-10, QA-19 y QA-20 (ver sección 4). | dirigido a Karina Oportus Ortega |
| 20 | 2026-08-31 | Vicente Quintero | Se elimina el criterio QA-06 por no responder a la necesidad de unicidad; id_decreto + rut_academico + id_unidad_academica cumple como PK. | |
| 21 | 2026-08-31 | Karina Oportus Ortega | Responde: QA 1 y QA 19 ya reportados; QA 10 viene de la fuente así; QA 20: se corrige el código para que use CURRENT_DATE() en vez de GET_DATE(). | |
| 22 | 2026-08-31 | Vicente Quintero | Se modifica QA 10 para que quede «Postdoctoral»; queda documentado en la descripción del campo. El resto de puntos debe quedar documentado pero no bloquear la aprobación de QA. | |
| 23 | 2026-08-31 | Patricio Alarcón Cozano | Queda listo para pasar a la siguiente etapa. | |
| 24 | 2026-09-03 | Vicente Quintero | 21 identificadores de decreto se repiten rompiendo la unicidad; en origen aparece un solo académico por identificador pero a Silver llegan 2; indagar con ingeniería y origen; si no se puede corregir, calcular el identificador único. | 1 respuesta |
| 24a | 2026-09-03 | Karina Oportus Ortega | Con la llave id_decreto + rut_academico + id_unidad_academica no hay duplicados; solo con id_decreto sí, por eso no se usó solo id_decreto. Adjunta consultas. | |
| 25 | 2026-09-30 | Patricio Alarcón Cozano | Verificó la corrección de ids duplicados; faltan normalizar «Postdoctoral» con d minúscula y corregir el cálculo de la fecha vigente; el resto cumple. | dirigido a Karina Oportus Ortega |
| 26 | 2026-09-30 | Karina Oportus Ortega | Se vuelve a correr el visual de decretos porque se había roto en el nuevo sistema; los errores de fechas vienen de origen. | |
| 27 | 2026-09-30 | Patricio Alarcón Cozano | «listo! aprobada». | |
| 28 | 2026-10-02 | Vicente Quintero | Se aprueba el paso a PROD; deuda técnica: documentar tarea de ClickUp (Karina Oportus Ortega), documentar en Unity Catalog, proteger datos, fechas de auditoría. | |
| 29 | 2026-10-05 | Karina Oportus Ortega | «listo documentación sección 6». | |
| 30 | 2026-10-15 | Karina Oportus Ortega | Diferencia de 28 filas entre gold_dev (93.423) y gold_prod (93.395); criterio de consistencia esperado: PROD >= DEV; documenta la lógica de last_updated en DEV; diferencias en tablas de origen (decrees_dn_current 9.336 DEV vs 1.986 PROD; decrees_requests 104.098 DEV vs 104.129 PROD). Dirigido a Víctor Araneda, Vicente Quintero, Patricio Alarcón Cozano y Vicente Farías. | 1 respuesta |
| 30a | 2026-10-19 | Vicente Quintero | Pide trabajar con ingeniería para determinar la diferencia en decrees_dn_current. | |
| 31 | 2026-10-26 | Vicente Quintero | Pide a Karina Oportus Ortega indagar por qué un decreto con término indefinido no llega a gold_prod. | asignado a Karina Oportus Ortega; resuelto: sí |
| 32 | 2026-10-27 | Karina Oportus Ortega | Cambio de filtros de la PK integrando nombramiento 1 y 2; ahora llega id_decreto solicitado y llegan 21 decretos más. Dirigido a Patricio Alarcón Cozano: nuevas pruebas QA con QA1, QA4, QA6 y QA19 con falla; QA26: 283 excluidos por estado compartido = 3 y 92 por otra causa. | 2 respuestas |
| 32a-b | 2026-10-27 | Vicente Quintero y Karina Oportus Ortega | Quintero pregunta si ese cambio pasará a PROD cuando se revise el volumen en ingeniería; Oportus responde «si». | |
| 33 | 2026-10-27 | Karina Oportus Ortega | Nuevamente llegan id_decreto duplicados, ahora con otros RUT; ingeniería informa que lo están viendo junto con los valores que no llegan. | |
| 34 | 2026-10-28 | Karina Oportus Ortega | Se corrige la condición de row number a sugerencia de ingeniería agregando codigo_estado y se conecta current; 17 id_decreto duplicados con distinto RUT. Adjunta evidencias de QA 1, 4, 6 y 19. | |
| 35 | 2026-11-03 | Vicente Quintero | Pide a Karina Oportus Ortega revisar un caso donde la consulta entrega un registro pero en origen se ven tres; se pierde un decreto vigente de un académico. | asignado a Karina Oportus Ortega; resuelto: sí; 1 respuesta |
| 35a | 2026-11-03 | Karina Oportus Ortega | En DEV y PROD llega solo un dato; levantará el caso a ingeniería. | |
| 36 | 2026-11-16 | Karina Oportus Ortega | Agregada fecha de actualización y de creación en Gold. | |
| 37 | 2026-12-01 | Vicente Quintero | Pide a Víctor Araneda liderar el cierre de la incidencia (la API del origen ya se corrigió pero persisten inconsistencias): consolidar inconsistencias abiertas incluidos id_decreto duplicados, verificar con ingeniería que Silver tenga lo mismo que el origen y comparar conteos DEV vs PROD, coordinar con Karina Oportus Ortega y Patricio Alarcón Cozano la corrección y revisión QA, informar estado y qué falta. Plazo: viernes 4. | asignado a Víctor Araneda (por Vicente Quintero); resuelto: no |
| 38 | 2026-12-01 | Víctor Araneda | Verificará los puntos citados y los cerrará, con seguimiento en el mismo hilo. | |
| 39 | 2026-12-01 | Karina Oportus Ortega | El problema está en cómo está armado el MERGE, no en la fórmula de vigencia: la vigencia depende de la fecha del día y el MERGE solo actualiza una fila cuando cambia huella_registro; como la huella no cambia con el tiempo, la vigencia queda congelada en el valor del día de carga. | |
| 40 | 2026-12-01 | Karina Oportus Ortega | Dos decretos no aparecen en silver ni en gold (silver_dev, silver_prod y gold_dev); coincide con el reporte: son Rectificaciones Firmadas que el endpoint no entrega; forman parte de las 215 Rectificaciones Firmadas ya anotadas como fuera de silver; hay que pedir a ingesta que el endpoint las exponga. | |
| 41 | 2026-12-01 | Víctor Araneda | Debido a problemas de actualización por la creación de fecha_actualizacion gold, la huella de registro definida quedó deprecada; se actualizará la huella incluyendo la vigencia. | |
| 42 | 2026-12-01 | Vicente Quintero | Se aprueba la incorporación de vigencia_por_fecha al cálculo de huella_registro; Karina Oportus Ortega lo documentará en la Spec Gold. | |
| 43 | 2026-12-02 | Víctor Araneda | Adjunta un Excel de comparación silver vs gold; quedan 67 casos faltantes en producción, de los que 2 son decretos vigentes; hay incoherencias con el origen (categoría y fecha fin) y muchos sin fecha de inicio en origen; estrategia: ver si los vigentes llegan al json junto con ingeniería y, si no, levantar el caso. | |

Comentarios de la subtarea INCIDENCIA (1k59w4veke7): 2026-12-01 Víctor Araneda: el caso está levantado a ingeniería y una persona de ingeniería lo revisa desde el lunes 30-11. 2026-12-02 Víctor Araneda: revisión en producción (solo lectura y conteos) comparando la hoja «No están en silver (231)» del reporte de origen con silver_prod.decretos y gold_prod: de 231, 228 tienen el RUT en decrees_requests, 164 coinciden en los cuatro campos y 67 no (54 solo difieren en fecha fin); en decrees_dn_current solo 43 tienen el RUT; en gold_prod 162 coinciden; con fecha fin futura hay 7 filas; 158 de las 164 coincidencias son rectificaciones firmadas; el reporte es del 25-09 y se requiere extracción actual. Las subtareas Gestionar reu con proveedor y las de etapas (Intake a QA PROD) no tienen comentarios (las de QA DEV y las demás se consultaron: QA DEV sin comentarios).

Nota de conteo: la tabla incluye 44 comentarios de nivel superior y 15 respuestas de hilo; la numeración agrupa algunos.

## 7. Hechos de contradicción o vacío (solo hechos con fuente)

1. Estado vs subtareas: la tarea está en «qa prod» y los subtasks «Gate GOBD» y «QA PROD» están en backlog y sin asignar; la Sección 7 tiene veredicto «Aprobado para PROD» y la Sección 8 está con plantilla sin completar (fuente: tarea y subtareas).
2. Etapa del producto (campo) dice DEV, estado de la tarea es qa prod, y el comentario del 2026-10-02 aprueba el paso a PROD (fuente: campos personalizados, estado, comentario 28).
3. Nivel de calidad y nivel de gobernanza están «Sin evaluar» mientras la Sección 5 registra 99.0 y 99.3 (fuente: campos y Sección 5).
4. Tags: la checklist del subtask QA DEV marca «Aplicar tag listo-para-pull» como resuelto y la tarea solo tiene el tag bloqueada; la Sección 6 declara retrabajo-QA «Sí» y no aparece el tag retrabajo_qa (fuente: checklist, tags, Sección 6).
5. Veredictos en Sección 5: las revisiones 1 a 4 dejan las opciones «Aprobado / Rechazado» sin marcar; los veredictos se leen en comentarios o en puntajes (fuente: Sección 5).
6. Fechas de la Sección 5: la «Primera revisión QA 02-07-2026» incluye una fila «Resultado por regla QA 31-08-26»; el comentario de rechazo de Patricio Alarcón Cozano es del 2026-08-31 (fuente: Sección 5 y comentario 19).
7. QA-06 y QA-25: la spec aún lista QA-06 (numero_decreto + año) y QA-25; el comentario del 2026-08-31 dice que se elimina QA-06; el Build declara «se modifica QA 6» y «se elimina QA 25» (fuente: spec, Build, comentarios 20 y 18).
8. Umbral de volumen: la spec define QA-26 con 2% y la Definition of Done habla de umbral 5% (fuente: spec y checklist de QA DEV).
9. Spec vs exploración: la spec declara como única fuente silver_dev.decretos.decrees_requests; la exploración incluye decrees_dn_current, employees, spriden, y los comentarios del 2026-08-27 y 2026-10-27 describen un join con decrees_dn_current (fuente: spec, Sección 2, comentarios).
10. Clasificación: la spec declara Interno en la identificación y en seguridad; la sección «Documentación requerida» pide tag de clasificación confidencial y la de «Consideraciones de acceso» dice Confidencial (fuente: spec).
11. Spec: estado_nombramiento_compartido define el valor 3/Expirado y a la vez ordena excluirlo; la regla QA-16 pide 0% de registros con ese valor (fuente: spec). Un comentario del 2026-10-27 cuenta 283 excluidos por ese motivo y otros 92 por otra causa en QA-26.
12. Responsable técnico: vacío en la spec; el tag de documentación responsable_tecnico apunta a Karina Oportus Ortega (fuente: spec y Sección 6).
13. Documentación: estado «Borrador»; fechas de publicación en UC sin completar; el subtask Documentación está complete; el comentario del Gate del 2026-10-02 deja «Documentar en Unity Catalog» como deuda (fuente: Sección 6, subtask, comentario 28).
14. Huella de registro: el comentario del 2026-12-01 dice que la huella «quedó deprecada» y se aprobó incorporar vigencia_por_fecha; la spec ya lista vigencia_por_fecha entre las 18 columnas del hash; el comentario 42 encarga a Karina Oportus Ortega documentarlo en la spec (fuente: spec y comentarios 41 y 42).
15. Volúmenes: Sección 6 declara 94.425 filas; el comentario del 2026-10-15 cuenta 93.423 en DEV y 93.395 en PROD; el comentario del 2026-05-29 cita 94.292 en PROD y 94.283 en DEV (fuente: Sección 6 y comentarios 5 y 30).
16. Formato del valor de planta: la spec lista «Postdoctoral» en el vocabulario de planta_academica y el comentario del 2026-08-31 indica que se modificó QA-10 para ese valor; la QA del 2026-08-31 cita «PostDoctoral» como valor de la spec; el comentario 25 del 2026-09-30 todavía pide normalizar la d minúscula (fuente: spec y comentarios 19, 22 y 25).
17. Vigencia: la causa descrita el 2026-09-30 (cálculo fijado en cada carga) y la del 2026-12-01 (MERGE que no actualiza la fila) son el mismo síntoma; la spec define vigencia con «fecha actual» y la tasa de actualización semanal (fuente: Sección 5, comentario 39, spec).
18. Incidencia abierta: el subtask de incidencia está en backlog con vencimiento 2026-12-01 y los comentarios del 2026-12-01 y 2026-12-02 informan 67 casos faltantes en producción; el comentario 37 fija plazo el viernes 4 (fuente: subtask y comentarios).
19. Columnas de nombre: el comentario del 2026-06-09 define eliminar nombres, primer_apellido y segundo_apellido; la spec no los incluye (consistente); la Sección 6 no los incluye (fuente: comentario 8, spec, Sección 6).
20. Los comentarios 9 (2026-07-01) y 12 (2026-07-14) de Belén Zelada Alzamora quedan sin resolver y asignados a Vicente Quintero y Víctor Araneda respectivamente (fuente: ClickUp).
