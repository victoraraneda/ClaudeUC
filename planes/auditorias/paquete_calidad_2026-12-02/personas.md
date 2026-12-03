# Paquete de calidad: Personas (tarea 86b8trwar)

Recopilado el 2026-12-02 desde ClickUp (solo lectura). Fuentes: tarea madre, subtareas (con la checklist de QA DEV), 25 comentarios de la madre (una sola página; la segunda página vino vacía) y 7 respuestas en hilos, más comentarios de las subtareas (ninguno con contenido). No se copian valores de ejemplo, RUT, nombres de funcionarios, correos ni identificadores individuales (id_buk).

## 1. Identificación

| Atributo | Valor |
| --- | --- |
| Nombre | Personas |
| Id de tarea | 86b8trwar |
| Lista | Productos base (901414418086), carpeta Operación Continua |
| Estado actual | paso a prod |
| Tags | fast_track, retrabajo_qa |
| Prioridad | alta |
| Tipo de producto (campo) | Tabla base |
| Tipo de trabajo | Producto de datos |
| Tabla Gold (spec) | gold_dev.funcionario.personas y gold_prod.funcionario.personas |
| Nivel de calidad (campo) | Sin evaluar |
| Nivel de gobernanza (campo) | Sin evaluar |
| Nivel de criticidad (campo) | Alta |
| Etapa del producto (campo) | DEV |
| Ciclo / Proyecto | Ciclo 1 / Migración DWI |
| Data Owner / Data Steward (campos) | Director/a de Personas / Subdirector/a de Planificación y Control, DPP |
| Sistema de origen | BUK |
| Formalidad responsable | De facto |
| Asignados en la madre | ninguno |
| Creada por | Vicente Quintero |

## 2. Responsables

Por sección: Introducción, Sección 1 (Intake) y Sección 7 (Gate): Coordinador. Sección 2, 4 (Build) y 6 (Documentación): Analista. Sección 5 (QA DEV) y 8 (Smoke Test PROD): Analista QA. La Sección 3 (Spec) no declara responsable en el encabezado. En la spec, «Responsable técnico»: Belén Zelada.

| Subtarea | Id | Estado | Asignado | Vencimiento |
| --- | --- | --- | --- | --- |
| Revisar existencia de datos de personas en Banner | 1k59w4vettv | complete | Vicente Quintero | 2026-11-26 (prioridad alta) |
| Enviar campos del producto a Víctor González | 1k59w4vcqn4 | complete | Vicente Quintero | 2026-11-18 (prioridad alta) |
| Intake | 86bb1qa2c | complete | Vicente Quintero | sin fecha |
| Exploración Silver | 86bb1qa2k | complete | Belén Zelada Alzamora | sin fecha |
| Especificación Gold | 86bb1qa2r | complete | Vicente Quintero | sin fecha |
| Build | 86bb1qa31 | build | Belén Zelada Alzamora | sin fecha |
| QA DEV | 86bb1qa36 | complete | Patricio Alarcón Cozano | sin fecha |
| Documentación | 86bb1qa3f | backlog | Belén Zelada Alzamora | sin fecha |
| Gate GOBD | 86bb1qa3t | backlog | sin asignar | sin fecha |
| QA PROD | 86bb1qa43 | backlog | Patricio Alarcón Cozano | sin fecha |

Otros nombres que aparecen: Víctor Araneda (VICTOR MANUEL ARANEDA SEPULVEDA, Analista Senior según el contexto del proyecto; aparece en los comentarios iniciales), Dario Saavedra Contreras (revisión DWI vs Databricks, rol no declarado en la tarea).

## 3. Spec Gold resumida

**Identificación:** tabla maestra de identidad de persona de todo funcionario UC (académicos, administrativos, profesionales); fuente única de verdad de identidad para el ecosistema Gold. Clasificación del producto: Confidencial. Actualización semanal, domingos 1:00. Consumidores (Sección 1): Portafolio Académico, CDDOC, SIPA. Fuente: Sistema de Gestión de Personas (BUK); tablas listadas: pers (silver uc_banner), spriden (silver saturn), employees (silver buk).

**Granularidad:** una fila por persona vinculada a la institución, con el valor actual de sus atributos (snapshot vigente, no versionada). La Sección 1 pide que sea un histórico de todas las personas que han tenido contrato.

**Sí entra:** datos personales, demográficos y de contacto de toda persona con relación laboral vigente o histórica registrada en BUK.

**No entra:** `plan_salud` y `fondo_pension` (viven en gold.funcionario.contratos); vigencia institucional (laboral, académica, estudiantil); personas sin relación laboral (solo estudiantes); historial de cambios de atributos.

**PK:** id_buk (BIGINT) marcada como PK; rut_funcionario (BIGINT) marcada como «No».

**Columnas requeridas (45):** nombre (tipo, clasificación):

id_buk (BIGINT, Normal); huella_registro (STRING, Normal, hash de 31 columnas); rut_funcionario (BIGINT, Personal); dv_funcionario (STRING, Personal); nombres, primer_apellido, segundo_apellido (STRING, Personal); codigo_pais_nacimiento (STRING, Personal); nacionalidad, sexo, estado_civil (STRING, Personal); fecha_nacimiento, fecha_defuncion (DATE, Personal); telefono_oficina, telefono_particular, email_uc, email_personal, direccion, calle, numero_calle, comuna, ciudad, region, numero_departamento (STRING, Personal); numero_cargas_familiares (INT, Personal); fecha_ingreso_universidad (DATE, Normal); id_fondo_pension (INT, Normal, sin tag); fondo_pension (STRING, Personal); fecha_inicio_fondo_pension (DATE, Personal); id_plan_salud (INT, Normal, sin tag); plan_salud (STRING, Personal); fecha_inicio_plan_salud (DATE, Personal); id_sindicato, sindicato, fecha_inicio_sindicato (INT/STRING/DATE, Sensible); id_nivel_educacional (INT, Normal); nivel_educacional (STRING, Personal); id_vigencia_funcionario (INT, Normal); vigencia_funcionario (STRING, Normal); fuente_origen (STRING, Normal); fecha_creacion_origen, fecha_actualizacion_origen, fecha_creacion, fecha_actualizacion (TIMESTAMP, Normal).

**Vocabularios controlados:** estado_civil (Soltero, Casado, Divorciado, Acuerdo de Unión Civil, Viudo); sexo (M a Masculino, F a Femenino); fuente_origen (Sistema de Gestión de Personas); region (15 regiones listadas); vigencia_funcionario (activo a Vigente, inactivo a No vigente, pendiente a Pendiente; id 1, 0, 3).

**Clasificación de seguridad:** Confidencial; motivo: contiene afiliación sindical (dato sensible, Ley 21.719). RLS: sí, filtro por unidad académica; tabla de control relacion_rut_unidad. Column masking: datos personales y datos sensibles (sindicato).

**Criterios de QA (16, numerados sin ID «QA-xx» en la spec, con «tipo de validación»; no tienen dimensión DAMA ni umbral salvo los indicados):**

1. id_buk NOT NULL y único (integridad de clave); 2. rut + dv sin duplicados con distinto id_buk; 3. rut BIGINT sin puntos, guion ni DV; 4. dv un carácter, k en minúscula; 5. campos NOT NULL (12 campos incluidos las 4 fechas de auditoría) con 0% nulos; 6. campos nullable (13) con nulidad real no superior a la documentada; 7. sexo solo Masculino/Femenino; 8. nacionalidad en valores normales; 9. estado_civil en valores normales; 10. fecha_nacimiento formato DATE, no nula, no futura; 11. fecha_defuncion >= fecha_nacimiento; 12. fecha_creacion_origen <= fecha_actualizacion_origen; 13. fuente_origen valor fijo; 14. fecha_creacion/fecha_actualizacion NOT NULL y creación <= actualización; 15. variación de conteo de filas vs Silver <= 3%; 16. numero_cargas_familiares INT no negativo.

## 4. QA realizados (Sección 5 de la tarea)

Definition of Done del subtask «QA DEV» (86bb1qa36): checklist con 7 de 7 ítems resueltos (mismos ítems estándar); subtask cerrado el 2026-08-31 (date_closed). Descripción vacía.

| Revisión | Puntajes y veredicto declarados |
| --- | --- |
| Primera, 13-ago-2026 | Formato de filas de reglas, sin puntajes. Integridad de PK: casos con problemas en id y RUT que requieren revisión pero pasan; variables completamente nulas por dependencia de la ingesta; ajustes menores de tipo. Reconciliación: 25.631 filas en Silver a 25.599 en Gold (0,13%, dentro del umbral). Veredicto: opciones Aprobado/Rechazado sin marcar; «se señalan cambios menores antes de paso a documentación». |
| Segunda, 2-sep-2026 | Integridad 66.6 (anomalías de formato; 7.538 campos placeholder restaron 2.2 puntos); Precisión 100; Validez 100; Singularidad 99.6 (algunos duplicados en PK y conflictos rut/dv); Puntualidad 95 (3 días). Gobernanza: Trazabilidad y Seguridad sin puntaje. Veredicto: QA 92.2, Gov 0; «Aprobado con anomalías de formato reportadas a ingeniería». |
| Tercera, 15-oct-2026 | Integridad 89.6 (QA-5 todas las fechas nulas; QA-6 en 9 de 13 columnas opcionales muchos nulos, mayoría sobre 40%; placeholders en 10 columnas); Precisión 78.0 (QA-15: diferencia Silver vs Gold 8,29% sobre el 5%, causa conocida); Validez 91.7 (QA-14 cero puntos por fecha_actualizacion nula); Singularidad 100; Puntualidad 100. Veredicto: QA 92.5 (verde). |
| Cuarta, 10-nov-2026 | Integridad 92.2 (placeholders y campos opcionales con muchos nulos); Precisión 99.9 (reconciliación volumétrica 99.7%, validación RUT módulo 11 99.9%); Validez 100; Singularidad 100; Puntualidad 100. Veredicto: QA 98.4 «Aprobado». |
| Actualización fast track, 01-dic-2026 | Sin puntajes. Verificación de una nueva query con corrección del cálculo de id_nivel_educacional (en DEV se etiquetaba con letras A a Ñ y en PROD con números); «se dio como aprobado, en camino nuevamente a solicitar el paso a Prod». |

Revisiones en comentarios (fuera de la sección):
- 2026-07-01 Patricio Alarcón Cozano «Rechazado»: renombrar pais_de_nacimiento a pais_nacimiento, fecha_de_nacimiento a fecha_nacimiento y numero_de_calle a numero_calle; revisar 3 RUT que aparecen 4 veces; id_buk con 57 casos de sospecha de repetición entre personas (2 id_buk compartidos entre 3 RUT y 24 entre 2 RUT); RUT con menos de 7 dígitos; verificar cantidad de casos en Silver; pendiente fecha_creacion; 5.709 nulos en email_uc (22,59%).
- 2026-08-13 Patricio Alarcón Cozano «Aprobada, pendiente a cambios menores»: rut debería ser bigint y está en string; id_vigencia_funcionario pedido como String y está como Int; variación en Silver (employees) de 25.631 a 25.599 filas al comparar RUT distintos.
- 2026-09-08 Patricio Alarcón Cozano: 23 id_buk duplicados (3 filas cada uno, 69 filas) con los mismos tres valores de fondo_pension en distinto orden.
- 2026-09-24 Patricio Alarcón Cozano: bloqueante por formato (espacios en blanco, saltos de línea, dobles espacios) y por duplicados en PK.
- 2026-09-29 Patricio Alarcón Cozano: los «/n» eran falsos positivos de «s/n»; anomalías de formato reportadas a ingeniería, no bloqueantes; «pasa como aprobada».

## 5. Build, Documentación, Gate, QA PROD

**Build (Sección 4):** enlaces al notebook y al Visual Data Prep; resultado en DEV: «corre sin error». Observaciones declaradas: homologación pendiente de nombres de planes de salud y fondos de pensión; inconsistencias de BUK al 13-10-26: 6 RUT con más de una ficha F1 (con id_buk distintos), 2 RUT que no cumplen con status activo para ficha de persona de interés, 17 RUT con fichas F2. Consideraciones QA preliminares: QA 5, 12, 15 y 17 (fechas nulas, no evaluables). Decisiones técnicas: casos sin registro único tras los filtros (desglose al 21-sep: 2.011 RUT con id_buk distintos; 386 filas en problemas en la versión 13/08 y 384 en la del 08/09: 314 de RUT con id_buk distintos y 69 totalmente duplicadas); columnas de fecha de auditoría nulas; se eliminan id_fondo_pension e id_plan_salud (mapeo aleatorio creado en el código, sin dato de origen); decisión de fecha_ingreso_universidad (9-oct); criterios de selección de un registro por RUT (9-oct: 2.151 RUT duplicados, 4.492 registros; filtros con eliminaciones de 567, 21, 1.626, 13, 95 y 19 registros); el 9-nov se elimina el azar y se queda el id_buk mayor; criterios de contrato principal y vigencia_contrato (4-nov); regla determinista para cargas familiares (6-nov); cálculo de id_nivel_educacional y nivel_educacional (letras A a Ñ a números, valor «Completar» con id 15). Subtask Build: estado «build».

**Documentación (Sección 6):** casillas «Borrador» y «Verificado y publicado» ambas sin marcar; documentación fechada 14-10-2026 con descripción (alcance: 26.014 registros únicos, 43,7% vigentes, 55,9% no vigentes), descripción de columnas, tags de producto (Confidencial, data_owner, data_steward, responsable_tecnico) y por columna (personal, sensible, normal). «¿Hubo retrabajo-QA?»: Sí, con 4 tandas (post primera, segunda, tercera revisión y cambios del 30-11-2026: mejora de huella y cálculo de id_nivel_educacional). Fecha de publicación en UC: DEV y PROD sin completar. Subtask Documentación: backlog. Comentario 2026-10-19 del Coordinador: «Quedó pendiente de completar la sección ¿Hubo retrabajo QA? en Documentación; todo el resto perfecto» (ya aparece completada en la tarea).

**Gate (Sección 7):** clasificación Confidencial; tags y permisos en UC: «No se han implementado, deuda técnica de gobernanza»; RLS requerido: Sí, patrón aplicado: ninguno aún; tratamiento diferenciado: Sí (enmascarar direcciones y datos de contacto); datos personales: Sí; procedimiento ARCO: «Sí. No existe procedimiento aún, deuda de gobernanza»; veredicto: «Aprobado para PROD, con deudas de implementación de criterios de gobernanza por falta de definición». Subtask Gate GOBD: backlog, sin asignar. Comentario del Coordinador 2026-08-18: aprueba el paso a PROD con trabajos pendientes (documentación y etiquetado de producto y columnas; resolver con el Data Owner 386 filas en problemas; sin información en fechas de creación y actualización).

**Smoke Test PROD (Sección 8):**
- Primera, 03-nov-2026: esquema (nombres, tipos, orden, nulidad: texto de la plantilla); conteo DEV 26.112, PROD 26.087, diferencia 0,0957%; integridad de PK y contenido con opciones sin marcar; permisos sin marcar; veredicto «Bloqueado» por diferencias en filas de id_buk idénticos debidas a filtros no deterministas.
- Segunda, 25-nov-2026: 3.382 casos de DEV con diferencias en PROD y 3.384 de PROD sin equivalente en DEV; diferencias por columna: id_nivel_educacional 3.085; nivel_educacional 523; huella_registro 378; fecha_ingreso_universidad 365; id_vigencia_funcionario 9; vigencia_funcionario 9; fecha_inicio_sindicato 3; sindicato 2; id_sindicato 2; email_uc 1; fondo_pension 1. La analista encontró un error en cómo se etiquetan id_nivel_educacional y nivel_educacional (más de un id por nivel). Sin veredicto marcado.
Subtask QA PROD: backlog, asignado a Patricio Alarcón Cozano.

## 6. Comentarios (25 en la tarea madre, cronológico; más 7 respuestas)

| # | Fecha | Autor (rol) | Resumen fiel | Asignado / Resuelto |
| --- | --- | --- | --- | --- |
| 1 | 2026-03-24 | Dario Saavedra Contreras (revisor DWI/Databricks) | Revisión [Rechazado] de gold_dev.funcionario.persona frente al cubo de personas de DWI: responder a la diferencia de cantidad de registros (DWI 471.943, Databricks 30.991) y a columnas que no están en Databricks; lista columnas coincidentes, faltantes en cada lado, tipos, calidad (guiones en lugar de nulos en fecha_defuncion, DOUBLE en cod_pers y teléfonos) y recomendaciones de gobierno (asegurar que quitar nro_hijos o plan_salud no afecte beneficios). Dirigido a Víctor Araneda. | sin asignar; 1 respuesta |
| 1a | 2026-06-02 | Víctor Araneda (Analista Senior) | Atendió pais_de_nacimiento, fecha_defuncion y tipos; nro de hijos no traía información; plan_salud está en contratos y consulta si dejarla en persona; la diferencia con DWI es esperable porque DWI contiene funcionarios y estudiantes. | |
| 2 | 2026-03-27 | Víctor Araneda | La gran diferencia de registros se debe a que el cubo de DWI contiene también estudiantes históricos; se realizaron las modificaciones. | |
| 3 | 2026-03-31 | Vicente Quintero (Coordinador) | Última modificación necesaria: incluir numero_cargas_familiares. | asignado a Víctor Araneda; resuelto: no |
| 4 | 2026-07-01 | Belén Zelada Alzamora (Analista) | Se hizo el cambio de orden y modificaciones de tipo; pendiente solicitar a ingeniería la fecha_creacion (nulos por ahora). Dirigido a Patricio Alarcón Cozano. | asignado a Vicente Quintero; resuelto: no |
| 5 | 2026-07-01 | Patricio Alarcón Cozano (Analista QA) | Revisión [Rechazado]: detalle en la sección 4. | sin asignar |
| 6 | 2026-07-08 | Belén Zelada Alzamora | Updates: observaciones 1, 2 y 3 modificadas (pais_nacimiento, fecha_nacimiento, numero_calle); RUT repetidos corregidos; id_buk duplicados con segundo filtro de versión más actual; pendiente fecha_creacion; sin resolver 5.709 nulos en email_uc (22,59%); para document_type «otro» el dv queda NULL, para «rut» se toma el último dígito del número de documento (en RUT creados por la plataforma el dv no será correcto); revisar con Data Owner. | asignado a Vicente Quintero; resuelto: no |
| 7 | 2026-07-08 | Belén Zelada Alzamora | Dos personas se identifican con el mismo id_buk y RUT en silver_dev.buk.employees; por ahora queda el registro más actual y una persona eliminada. | |
| 8 | 2026-07-09 | Víctor Araneda | Caso particular revisado por la analista: una persona con 2 id_buk, 2 RUT, 2 números de documento y 2 nombres distintos (solo cambia la composición de apellidos); no permite verificar la información contractual. Adjunta detalle. | |
| 9 | 2026-08-10 | Vicente Quintero | Las preguntas levantadas en la exploración (valores de family_allowance_section y columnas de responsabilidad familiar) fueron derivadas a la Dirección de Personas y se espera respuesta. | |
| 10 | 2026-08-12 | Belén Zelada Alzamora | Consideraciones para QA DEV: QA 2 (2.011 RUT con id_buk distintos; 1.516 tras filtrar por actualización; 457 tras vigencia; 158 tras fecha de ingreso; 23 RUT con filas duplicadas y mismo id_buk, 69 filas; total 386 filas en problemas, datos enviados por Teams); QA 5 (fechas de auditoría nulas); QA 6 (fecha_defuncion con alto porcentaje de nulos); QA 12 no evaluable; QA 17 no evaluable. | |
| 11 | 2026-08-12 | Belén Zelada Alzamora | Por confirmar: id_plan_salud e id_fondo_pension no existen en el origen (solución: valores aleatorios); id_vigencia_funcionario no existe en origen, mapeo activo 1, inactivo 0, pendiente 3. | |
| 12 | 2026-08-13 | Patricio Alarcón Cozano | Revisión QA: {Aprobada} pendiente a cambios menores (rut como bigint, id_vigencia_funcionario, variación 25.631 a 25.599). Dirigido a Belén Zelada Alzamora. | 2 respuestas |
| 12a-b | 2026-08-14 | Belén Zelada Alzamora; Vicente Quintero | Zelada: tipo de rut ya modificado; la diferencia de RUT únicos entre gold y silver se debe a personas principalmente extranjeras cuyo primer registro viene de otro tipo de documento (32 casos). Quintero: se modifica la definición de id_vigencia_funcionario para que sea INT. | |
| 13 | 2026-08-18 | Vicente Quintero | Se aprueba el paso a PROD con pendientes: documentación y etiquetado del producto y columnas; resolver con el Data Owner 386 filas en problemas (317 de RUT con id_buk distintos y 69 con RUT e id_buk iguales); sin información en fechas de creación y actualización del origen ni en Gold. | |
| 14 | 2026-08-25 | Vicente Quintero | La plantilla no estaba pegada en la tarea, por lo que no se completaron las secciones 4 y 5; pide regularizar. Dirigido a Belén Zelada Alzamora y Patricio Alarcón Cozano. | 2 respuestas |
| 14a-b | 2026-08-25 | Patricio Alarcón Cozano; Belén Zelada Alzamora | «Lista la sección 5»; «Lista la sección 4». | |
| 15 | 2026-09-08 | Patricio Alarcón Cozano | 23 id_buk duplicados (3 filas cada uno, 69 filas) con los mismos tres valores de fondo_pension en distinto orden entre SQL y VDP; adjunta casos. | 1 respuesta |
| 15a | 2026-09-21 | Belén Zelada Alzamora | Actualización de casos detallada en Sección 4; adjunta archivo con la totalidad de casos en problemas. | |
| 16 | 2026-09-24 | Patricio Alarcón Cozano | Adjunta el detalle del bloqueante: revisión de formato (espacios, saltos de línea, dobles espacios) acordada como decisión metodológica reciente; este eje y los duplicados en PK se consideran bloqueantes. Dirigido a Belén Zelada Alzamora. | 1 respuesta |
| 16a | 2026-09-25 | Belén Zelada Alzamora | Los saltos de línea en dirección, numero_calle y numero_departamento corresponden a direcciones sin número (s/n), decisión pendiente; los espacios en «sindicato» se solucionan por código; se solicita a ingeniería resolver espacios en numero_calle, calle y numero_departamento. | |
| 17 | 2026-09-29 | Patricio Alarcón Cozano | Los hallazgos de «/n» eran falsos positivos de «s/n»; anomalías de formato reportadas a ingeniería, no bloqueantes; «pasa como aprobada». | sin respuestas |
| 18 | 2026-09-29 | Vicente Quintero | UPDATE: rut debe llamarse rut_funcionario; dv debe llamarse dv_funcionario; incluir huella_registro. | |
| 19 | 2026-10-02 | Belén Zelada Alzamora | Updates post reunión API BUK: fecha_ingreso_universidad con múltiples registros (corresponde a la creación de la ficha del puesto; propuesta de mantener la más antigua); id_buk + rut_funcionario: hasta el 01/10/26 había 160 RUT únicos con más de un id_buk y no cumple la granularidad; propuesta de mantener la ficha F1, luego Honorarios sobre I1 y por último aleatorio; funcionarios con status activo y ficha I1 son posibles errores de carga (2 registros en Gold). | asignado a Vicente Quintero (por Belén Zelada Alzamora); resuelto: sí |
| 20 | 2026-10-02 | Vicente Quintero | Plantea un problema con elegir la fecha más antigua sin considerar tipo de contrato y propone orden (primer contrato a plazo fijo, luego primer indefinido, luego honorarios); el cuerpo del comentario incluye la respuesta de acuerdo con el orden, priorizando en honorarios el vigente de fecha de inicio más antigua y aleatorio en empate. | asignado a Belén Zelada Alzamora; resuelto: sí |
| 21 | 2026-10-19 | Vicente Quintero | Quedó pendiente completar «¿Hubo retrabajo QA?» en Documentación; todo el resto perfecto. | asignado a Belén Zelada Alzamora; resuelto: no |
| 22 | 2026-10-23 | Belén Zelada Alzamora | Tabla bloqueada porque la cantidad de registros en gold_prod es menor que en gold_dev. | |
| 23 | 2026-10-30 | Belén Zelada Alzamora | Tabla desbloqueada; diferencia permanente de 18 registros presentes en DEV y no en PROD: 2 no recuperables (funcionarios que ya no están en el origen) y 16 por historial de id_buk antiguos presentes en silver_dev y no en silver_prod; no influyen en el resultado por la regla de última actualización por RUT pero sí en el conteo total; podrían aumentar con el tiempo. | |
| 24 | 2026-11-03 | Patricio Alarcón Cozano | Diferencias que requieren actualizar filtros no deterministas; hay que solicitar actualización en PROD; se bloquea hasta verificarla. | |
| 25 | 2026-11-16 | Belén Zelada Alzamora | Se agregan registros a las columnas fecha_creacion y fecha_actualizacion. | |

## 7. Hechos de contradicción o vacío (solo hechos con fuente)

1. Estado vs subtareas: la tarea está en «paso a prod»; el subtask Build está en estado «build», Documentación y Gate GOBD están en backlog y QA PROD en backlog (fuente: subtareas).
2. Smoke Test: la Segunda revisión QA Prod (25-11) lista 3.382 casos con diferencias y no tiene veredicto; la Primera quedó «Bloqueado»; el tag fast_track y la actualización QA del 01-12 declaran aprobación y camino a solicitar el paso a Prod (fuente: Sección 8, Sección 5, tags).
3. Spec contra sí misma: «Qué NO entra» excluye plan_salud y fondo_pension; «Campos requeridos» incluye id_fondo_pension, fondo_pension, fecha_inicio_fondo_pension, id_plan_salud, plan_salud y fecha_inicio_plan_salud; la Sección 6 documenta fondo_pension, plan_salud y sus fechas y su alcance cita porcentajes de plan de salud y fondo de pensión; el Build elimina solo id_fondo_pension e id_plan_salud (fuente: spec, Build, Sección 6).
4. Llave: la spec marca id_buk como PK y rut_funcionario como no PK; el QA 2 exige no duplicados de rut + dv con distinto id_buk; el Build declara 384 a 386 filas en problemas de unicidad y 160 RUT con más de un id_buk al 01/10/26 (fuente: spec, Build, comentario 19).
5. Nombres: el criterio de QA de la spec usa «rut» y «dv»; los campos de la spec se llaman rut_funcionario y dv_funcionario; el comentario del 2026-09-29 indica el renombre; en la spec el campo es codigo_pais_nacimiento y el comentario del 2026-07-01 pide pais_nacimiento (fuente: spec y comentarios 5 y 18).
6. Reglas de QA: la spec define 16 criterios; los comentarios de Build y de QA mencionan QA 17 y QA 12 como no evaluables y la Tercera revisión cita QA-14 como validez de fecha_actualizacion mientras el criterio 14 de la spec es auditoría de pipeline en categoría distinta de las dimensiones del scorecard (fuente: spec, Build, Sección 5).
7. Umbral de volumen: la spec fija ≤ 3% (criterio 15); la checklist del QA DEV habla de 5%; la Tercera revisión reporta 8,29% con causa conocida y puntaje 78.0 en Precisión (fuente: spec, checklist, Sección 5).
8. Fechas de auditoría: la spec exige 0% de nulos en fecha_creacion_origen, fecha_actualizacion_origen, fecha_creacion y fecha_actualizacion; el Build las declara nulas por falta de información de Silver; el comentario del 2026-11-16 informa que se agregaron registros a fecha_creacion y fecha_actualizacion; la spec describe fecha_creacion_origen y fecha_actualizacion_origen como «mantener formato de origen» (fuente: spec, Build, comentario 25).
9. Documentación: estado con ambas casillas sin marcar; fechas de publicación en UC sin completar; el subtask Documentación está en backlog; el comentario del 2026-10-19 y la Sección 6 muestran retrabajo QA completado (fuente: Sección 6, subtarea, comentario 21).
10. Gate: la respuesta ARCO dice «Sí. No existe procedimiento aún» en la misma línea; los tags y permisos no están implementados; RLS sin patrón aplicado; la aprobación del Coordinador del 2026-08-18 es anterior a la Sección 7 (fuente: Sección 7, comentario 13).
11. Calidad: Nivel de calidad y de gobernanza «Sin evaluar» mientras la Sección 5 registra QA 98.4; el puntaje de gobernanza («Gov: 0») aparece solo en la segunda revisión (fuente: campos y Sección 5).
12. Etapa del producto (campo) = DEV mientras el estado es paso a prod (fuente: campos y estado).
13. Población: Dario Saavedra Contreras indicó el 2026-03-24 que el producto contiene solo funcionarios activos; la Sección 6 declara 55,9% no vigentes y repositorio histórico; la spec y la Sección 1 piden histórico (fuente: comentario 1, Sección 6, spec).
14. Volumen: el comentario 23 declara una diferencia permanente de 18 registros DEV vs PROD; el Smoke Test del 03-11 registra 26.112 en DEV y 26.087 en PROD (diferencia 25) y la Sección 6 declara 26.014 registros (fuente: comentario 23, Sección 8, Sección 6).
15. Responsable técnico: la spec dice «Belén Zelada» y el tag de documentación apunta al correo de esa persona (sin discrepancia); sin fecha de vencimiento en las subtareas de etapa (fuente: spec y Sección 6).
16. Comentarios abiertos: los comentarios 3 (2026-03-31), 4 (2026-07-01), 6 (2026-07-08) y 21 (2026-10-19) figuran con resolved = false y asignados (fuente: ClickUp).
17. Intake vs spec: la Sección 1 pide histórico de personas con contrato; las preguntas de exploración sobre family_allowance_section y responsabilidades familiares figuran derivadas a la Dirección de Personas sin respuesta registrada (fuente: Sección 2 y comentario 9).
