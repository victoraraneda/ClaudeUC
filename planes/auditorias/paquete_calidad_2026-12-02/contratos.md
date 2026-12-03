# Paquete de calidad: Contratos (tarea 86b8tquva)

Fuente: ClickUp, lista «Productos base», lectura del 2026-12-02. Solo lectura. Sin valores de ejemplo ni datos personales (se omiten RUT, ids de empleados y de contratos citados en comentarios).

## 1. Identificación
- Nombre: Contratos. Id: 86b8tquva. Creador: Vicente Quintero (Coordinador).
- Estado actual: **doc**. Última actualización: 2026-12-02.
- Tags: `mockup_pendiente`, `ready_for_pull`. (No hay `retrabajo-QA` ni `listo-para-pull`; el tag existente se escribe `ready_for_pull`.)
- Prioridad: Alta. Asignados a la tarea madre: ninguno. Vencimiento: ninguno.
- Tipo de producto: Tabla base. Tipo de trabajo: Producto de datos. Dominio: Funcionario. Proyecto: Migración DWI. Ciclo: Ciclo 2.
- Tabla Gold: `gold_dev.funcionario.contratos` y `gold_prod.funcionario.contratos`.
- Campos personalizados: Nivel de calidad = 🟢 Alto; Nivel de gobernanza = Sin evaluar; Nivel de criticidad = Alta; Etapa del producto = **DEV**; Formalidad responsable = De facto; Sistema de origen = BUK; Data Owner = Director/a de Personas; Data Steward = Subdirector/a de Planificación y Control, DPP.
- Clasificación: Interno. Refresco semanal, domingos 1:00. Responsable técnico: Belén Zelada. Data Steward del producto: Subdirector/a de Planificación y Control, DPP. Consumidores: Portafolio Académico, Prorrectoría.

## 2. Responsables
Por sección: Intake, Spec y Gate = Coordinador; Exploración, Build y Documentación = Analista; QA DEV y Smoke Test PROD = Analista QA.

| Subtarea | Estado | Asignado | Vencimiento |
|---|---|---|---|
| Enviar campos del producto a Víctor González | complete | Vicente Quintero | 2026-11-17 |
| Intake | complete | Vicente Quintero | no |
| Exploración Silver | complete | Belén Zelada Alzamora | no |
| Especificación Gold | complete | Vicente Quintero | no |
| Build | complete | Belén Zelada Alzamora | no |
| QA DEV | complete (cerrada 2026-08-28) | Patricio Alarcón Cozano | no |
| Documentación | **backlog** | sin asignar | no |
| Gate GOBD | **backlog** | sin asignar | no |
| QA PROD | **backlog** | sin asignar | no |

## 3. Spec Gold resumida
- Pregunta de negocio: contratos indefinidos, plazo fijo, honorarios u obra entre la universidad y un funcionario/académico (el texto «y sus modificaciones» está tachado). Alcance: la última modificación de cada contrato.
- Granularidad (Spec): una fila por la última versión de cada contrato (mayor `numero_modificacion`). La descripción del producto en la Spec dice «identificada por `id_contrato` y `numero_modificacion`».
- Entra: todos los contratos y modificaciones históricas (⚠️ contradictorio con «última versión»: ver sección 7), vigentes, inactivos y pendientes; condiciones previsionales y de salud; jefaturas. No entra: decretos de nombramiento académico; contratos de estudiantes.
- PK en la tabla de llaves de la Spec: `id_contrato` = Sí; `numero_modificacion` = No.
- Fuentes: silver_dev.buk (employees_jobs_by_id, current_job, employees, areas_by_id), silver_dev.contrato (tra_fondo_pensiones, tra_plan_salud), gold_dev.pcd (dicc_nivel_educacional), dim_fondo_pensiones, dim_plan_salud. Tabla base de la exploración: employees_job.
- Columnas requeridas (nombre, tipo, sensibilidad):
  - Personales (tag personal): rut_funcionario BIGINT, dv_funcionario STRING, rut_supervisor BIGINT, dv_supervisor STRING.
  - Normales: id_funcionario BIGINT; huella_registro STRING; id_contrato BIGINT (la tabla de llaves lo dice STRING); numero_modificacion INT; tipo_contrato STRING; id_estamento STRING; estamento STRING; id_posicion_trabajo BIGINT; posicion_trabajo STRING; nivel_posicion STRING; jornada_laboral DECIMAL; fecha_inicio_contrato, fecha_termino_contrato_firmada, fecha_termino_contrato_efectiva, fecha_inicio_posicion_trabajo, fecha_inicio_centro_costo DATE; id_unidad_contractual BIGINT; unidad_contractual STRING; centro_costo STRING; id_tipo_actividad_contractual INT; tipo_actividad_contractual STRING; id_campus INT; campus STRING; id_convenio_laboral STRING; convenio_laboral STRING; seguro_de_desempleo BOOLEAN; id_vigencia_contrato INT (0 No vigente, 1 Vigente); vigencia_contrato STRING (calculado); es_contrato_principal BOOLEAN; fuente_origen STRING (valor fijo «Sistema de Gestión de Personas»); fecha_creacion_origen, fecha_actualizacion_origen, fecha_creacion, fecha_actualizacion TIMESTAMP.
- Regla es_contrato_principal (Spec): solo vigente; todo F1 vigente es principal; sin F1 y con honorarios vigentes, el de inicio más antiguo; empate por mayor duración; luego aleatorio.
- Vocabularios: estamento (Académico, Administrativo, Profesional) con id_estamento (ACA, ADM, PRO); tipo_contrato (Fijo, A honorarios, Indefinido, Obra).
- Seguridad: Interno (datos personales del funcionario y su supervisor). RLS: Sí, filtro por unidad académica, tabla `relacion_rut_unidad`. Masking: rut_funcionario, dv_funcionario, rut_supervisor, dv_supervisor.
- Reglas QA (Spec):

| Regla | Dimensión | Descripción | Umbral |
|---|---|---|---|
| QA-01 | Completitud | id_contrato, id_funcionario, rut/dv_funcionario, id_estamento, fecha_inicio_contrato, fuente_origen sin nulos | 100% |
| QA-02 | Completitud | id_unidad_contractual y unidad_contratual (así escrito) sin nulos | 100% |
| QA-03 | Unicidad | sin duplicados en PK id_contrato tras filtro de última modificación | 0 |
| QA-04 | Unicidad | exactamente un principal por rut_funcionario en contratos vigentes tipo F1 | 100% |
| QA-05 | Validez | dígito verificador funcionario | 100% |
| QA-06 | Validez | dígito verificador supervisor | 100% |
| QA-07/08/09 | Validez | id_estamento, estamento, fuente_origen en vocabulario | 100% |
| QA-10 | Validez | fechas en formato DATE (incluye nombres fecha_fin_contrato_firmada, fecha_fin_contrato_efectiva, fecha_inicio_posicion_trabajo, fecha_inicio_centro_costo) | 100% |
| QA-11/12/13 | Consistencia | id_estamento–estamento; id_posicion_trabajo–posicion_trabajo 1:1; id_unidad_contractual–unidad 1:1 | 100% |
| QA-17/18 | Consistencia | fecha de término firmada / efectiva posterior o igual al inicio | 100% |
| QA-19/20 | Consistencia | id_funcionario y rut_supervisor existen en gold.funcionario.personas | 100% |
| QA-21 | Consistencia | vigencia recalculada coincide | 100% |
| QA-22 | Consistencia | es_contrato_principal recalculado coincide para F1 (honorarios como advertencia) | 100% sobre F1 |
(La numeración salta de QA-13 a QA-17. QA-14 a QA-16 no existen en la Spec.)

## 4. QA realizados (Sección 5)
Analista QA: Patricio Alarcón Cozano (según comentarios y subtarea).

| Revisión | Resultado declarado |
|---|---|
| 1ª, 15-07-2026 | Sin puntajes por dimensión. PK con estructura correcta pero con nulos; nulos en PK y estamentos; corrección menor de tipo; reconciliación vs Silver sin variación (0%). Veredicto: «Se marca como retrabajo» (comentario del 2026-07-02 la califica Rechazado). |
| Actualización 28-08-2026 | Sin puntajes. Veredicto con las opciones Aprobado/Rechazado sin marca explícita; motivo: se corrigió la mayoría de observaciones de formato y cálculo; pendiente revisar problemas de origen con Data Owner. |
| 2ª completa, 20-10-2026 | Integridad 98.4 (id_estamento 9.873 nulos); Precisión 93.7 (2.476 con fecha_fin_firmada < inicio; 151 con fecha_fin_efectiva < inicio); Validez 95.1 (78.419 posibles placeholders en fecha_termino_contrato_firmada); Singularidad 100; Puntualidad 100. «QA: Aprobada» (sin puntaje total). |
| 3ª completa, 01-12-2026 | Integridad 98.5 (QA-19: 90.5%, ~1.809 id fuera de personas, por casos con más de 1 id_buk por persona y más de 1 rut por id_buk); Precisión 96.4 (283 casos de diferencia Silver–Gold, 0.2349%; QA-17: 2.472 de 118.740; QA-18: 151 de 95.267); Validez 93.7 (9.873 nulos en id_estamento/estamento); Singularidad 100; Puntualidad 100. «QA: 97.7 verde, Aprobada». |

Hallazgos de revisiones citados en comentarios (no en la Sección 5): ver sección 6 (2026-07-02 y 2026-08-28).

Definition of Done del subtask «QA DEV»: el subtask está **complete** (cerrado 2026-08-28), asignado a Patricio Alarcón, y la checklist «Definition of Done» tiene **7 de 7 ítems resueltos**. Observación: se cerró el 2026-08-28, antes de la 2ª y 3ª revisión (20-10 y 01-12).

## 5. Build, Documentación y Gate
- Build (Sección 4): notebook y VDP enlazados. Resultado DEV con «observaciones»: id_campus no único; inconsistencias con definiciones de BUK (id_contrato nulo ligado a fichas I1; 8.340 filas con ficha F1, id_contrato nulo y fecha de ingreso anterior a hoy; 30 ruts / 60 registros con más de un contrato F1 vigente al 13/10/26; 35 casos de ficha H% con contratos Fijo/Indefinido/Obra). QA preliminar: nulos en id_estamento; 1 caso nulo en id_unidad_contractual; 30 id_posicion_trabajo con nombres distintos (QA 12); QA 13 no cumple 1:1; QA17 1.036 contratos fijos; QA 18; QA 19.
- Decisiones técnicas declaradas: cálculo de numero_modificacion con fecha_actualizacion_silver de employees_job (current_job si falta); fechas firmada/efectiva por tipo de contrato; columnas eliminadas fecha_inicio_posicion_trabajo y fecha_inicio_centro_costo; uso conjunto de employees_job y current_job; cálculo de es_contrato_principal (versiones agosto y 9 de octubre 2026); vigencia_contrato con comparación contra GETDATE(); centro_costo (versión 30-11-2026) desde employees_job_by_id; filtros de active_since futuro e id_contrato nulo.
- Documentación (Sección 6): estado «[X] Borrador», doc fechado 14-10-2026. Retrabajo-QA: Sí. Post primera revisión 04-09-2026: definiciones de es_contrato_principal y numero_modificacion; criterios de fechas; se eliminan fecha_inicio_posicion_trabajo y fecha_inicio_centro_costo. Post segunda revisión 30-11-2026: se eliminan registros con id_contrato nulo; se agrega huella_registro; consistencia de fechas; definiciones finales de es_contrato_principal; **nueva PK solo id_contrato**; remapeo de centro_costo. Fecha de publicación UC DEV y PROD: `[dd-mm-aaaa]` sin completar. Alcance declarado: 119.485 registros, 17.162 funcionarios únicos. Tabla de columnas y tags de la Sección 6 (34 filas) no incluye fecha_creacion_origen ni fecha_actualizacion_origen.
- Gate (Sección 7): clasificación Interno; ¿tags y permisos coinciden? **No**; RLS Sí (por unidad académica); tratamiento diferenciado No; datos personales Sí; ARCO documentado **No**. Veredicto: «Aprobado para PROD»; deuda técnica en documentación y protección de datos. Subtarea Gate GOBD: **backlog**.
- Smoke Test PROD (Sección 8): «Revisión rápida 24-11-2026»: diferencia en el conteo de numero_modificacion entre Dev y Prod (p. ej. 3 en Dev, 4 en Prod), afecta ~16.000 filas en equivalencia; se recomienda PK solo id_contrato y excluir numero_modificacion del análisis de equivalencia QA Prod. Subtarea QA PROD: backlog.

## 6. Comentarios (cronológico; incluye respuestas en hilo)
Roles: Vicente Quintero = Coordinador; Belén Zelada Alzamora = Analista (build); Patricio Alarcón Cozano = Analista QA.

1. 2026-07-01, Belén: se hizo cambio de orden y tipos de datos según lo indicado; pendiente solicitar a ingeniería la fecha_creacion (hoy nulos). Menciona a Patricio. **Asignado a Vicente Quintero (por Belén). No resuelto.**
2. 2026-07-02, Patricio: revisión «Rechazado» pendiente de nombres de columnas (a Belén). Observaciones: completar regla de numero_modificacion (cada rut con un solo principal; hay con 2 y hasta 4); 3 casos con DV inconsistente con su rut; lista de 12 columnas por renombrar (p. ej. nivel_posicion→nivel, jornada_laboral→hora_de_trabajo, fecha_inicio_contrato→inicio_contrato, fecha_fin_contrato_firmada→fin_contrato, fecha_termino_contrato_efectiva→termino_contrato, id_fondo_pension→id_afp, entre otras); duda sobre el nombre de fecha_inicio_plan_salud; 3.556 casos con salida efectiva menor a la firmada (criterio QA-06); revisar criterio QA-07 (fechas afp y plan de salud pueden ser anteriores al ingreso); 145 numero_modificacion con salto (~0,2%); pendiente corregir rut_supervisor y su dv. Sin asignación.
3. 2026-07-14, Belén: updates: contrato principal si fijo o indefinido, honorarios por decidir; se eliminan y no se consideran criterios Q06 y Q07 (decisión de Vicente); nombres de columnas ya actualizados; numero_modificacion con partición por rut_funcionario e id_contrato; pendiente conocer definiciones de fechas de inicio y término; tabla base pasa a buk.employee_job.
4. 2026-08-10, Vicente: preguntas de la exploración ya derivadas al Data Owner; quedan 4 pendientes (contrato principal si todos son honorarios; si las renovaciones generan nuevo job_id; qué representa contract_finishing_date_1 en honorarios; qué representa numero_contrato). **Asignado a Vicente. No resuelto.**
5. 2026-08-17, Vicente: se modifica la spec: se saca fecha_inicio_centro_costo por no existir en origen; se mejora la definición de numero_modificacion (se calcula en la PCD según fecha de actualización de Silver).
6. 2026-08-28, Patricio: revisión «Rechazada» por problema en el cálculo del contrato principal (a Belén). Observaciones: 6.912 personas con más de 1 contrato principal; 1.853 nulos en estamento/id_estamento; 30 id_posicion con múltiples nombres (236 casos); inconsistencias de fechas (1.036 y 161 casos, ambos enunciados «fecha_termino_firmada >= fecha_inicio»); 1.505 id_funcionario sin relación con personas (QA 19); jornada_laboral pedida Decimal pero está float; 1 persona con varios campos clave nulos. Hilo: Belén (2026-08-28): modificado el cálculo de principales y el tipo de jornada_laboral; Patricio (2026-08-28): quedan 10 ruts sin principal asignado.
7. 2026-08-31, Patricio: deja casos no normalizados de `unidad_contractual` (imagen).
8. 2026-09-08, Patricio: verificó el porteo de SQL a VDP: misma estructura, 5 filas con diferencias (casos 1–3 SQL Vigente vs VDP No vigente con fecha real; casos 4–5 al revés y es_contrato_principal distinto). Hilo: Belén (2026-09-11): «Resuelto, modificado el código para vdp».
9. 2026-09-08, Patricio: información sobre un contrato que sale único en ambas tablas (misma persona sin id_contrato, no se puede emparejar). Hilo: Belén (2026-09-08) detalla que en current_job hay un registro con casi todo nulo salvo ids, y que en employees existe un registro inactivo con fecha de inicio futura; pregunta por qué se generan registros nulos para personas que aún no ingresan. **Asignado a Vicente (por Belén), no resuelto.**
10. 2026-09-09, Belén: respecto a id_contrato nulos: 9.783 registros de current_job que no cumplirían la PK `id_contrato + numero_modificacion`; 9.475 con funcionarios inactivos, 121 con activos; 9.780 con fecha de entrada menor a hoy; 3 con fecha de entrada futura; caso importante con año de ingreso 4725. **Asignado a Vicente (por Belén). No resuelto.** Hilo (4 respuestas): (a) 2026-10-02 Belén: updates post reunión BUK: fichas I1 son «personas de interés» sin contratos; se propone considerar solo F1, excluir honorarios e inactivos y dejar fuera filas de id_contrato nulo; fichas pueden crearse antes del ingreso; el año 4725 es error de carga. (b) 2026-10-02 Vicente: de acuerdo con el punto 2; pide documentar las fichas inactivas; consulta qué pasa con quienes solo tienen honorarios. (c) 2026-10-05 Belén (resuelto: sí): solo F1 como principales; 3.837 ruts sin ficha F1 al 05/10/26; afecta QA-04. (d) 2026-10-07 Vicente: definición: principal = F1 vigente; si hay más de una F1 se documenta y se trabaja con el origen; sin F1, honorario vigente de inicio más antiguo, luego mayor duración, luego aleatorio. **Asignado a Belén (por Vicente). No resuelto.**
11. 2026-09-29, Vicente: «UPDATE 29/09/26: se define agregar la huella_registro».
12. 2026-10-21, Vicente: «Se aprueba paso a PROD»; deuda técnica en PROD: documentar en Unity Catalog, proteger datos, fechas de auditoría.
13. 2026-10-23, Belén: tabla bloqueada porque gold_prod tiene menos registros que gold_dev.
14. 2026-11-02, Belén: tabla desbloqueada; queda lista en producción con 16 registros menos en prod que en dev: 8 por falta de employee_id en silver_prod.buk.employees y 8 que nunca llegaron a silver prod (cita ids de contrato).
15. 2026-11-03, Belén: se levantó diferencia de numero_modificacion entre dev y prod; campo calculado con problemas conocidos desde origen; se consultará a ingeniería. Hilo: Belén (2026-11-03) análisis detallado: 119.860 contratos en ambos ambientes; 103.317 con igual numero_modificacion, 14.842 con valor menor en prod y 1.701 con mayor; el cálculo de gold es correcto y la diferencia viene del historial disponible en silver (dev desde 08-05-2025 a 03-11-2026; prod desde 02-07-2025 a 28-10-2026); 14.060 contratos (95%) con cargas en dev anteriores al inicio de prod; 71 con cargas posteriores; 711 con cargas adicionales dentro del periodo; la PK (id_contrato + numero_modificacion) difiere entre ambientes en todos los afectados; sugiere mejorar el cálculo si el origen lo permite.
16. 2026-11-03, Patricio: adjunta detalle de 1.000 casos con diferencias (archivo).
17. 2026-11-16, Belén: se agregan registros a fecha_creacion y fecha_actualizacion y se agregan fecha_creacion_origen y fecha_actualizacion_origen.
18. 2026-12-01, Belén: se define nueva PK de contratos: numero_modificacion no se incluye (depende de la cantidad de cargas por ambiente); queda un registro por contrato; conversado con Patricio y Victor; «por confirmar» a Vicente.
19. 2026-12-01, Vicente: «Confirmo»; pide dejar consignado en la Spec Gold y otras secciones que referencian la PK (a Belén). Sin asignación formal. Reacción de Belén.
20. 2026-12-02, Vicente: revisar con DPP el origen del campo de jornada (minuta del 02-dic-2026): la jornada del convenio colectivo es 38,5 horas y el campo no admite decimales; posible causa: el producto lee «jornada base» y no «horario laboral» de Buk. Pendiente: revisar el linaje del campo y confirmar a qué campo de Buk debería apuntar. Sin asignación.

Subtareas: la QA DEV no tiene comentarios; Documentación, Gate GOBD y QA PROD no se consultaron (sin contenido visible; la tarea madre no marca comentarios en subtareas).

## 7. Hechos de contradicción o vacío (con fuente)
- Estado de la tarea «doc», Etapa del producto «DEV», tag `ready_for_pull`, comentario de aprobación a PROD (2026-10-21) y Gate con veredicto «Aprobado para PROD» en la Sección 7, mientras la subtarea Gate GOBD está en backlog y Documentación también.
- Sección 7 (Gate) llena con veredicto, pero la Sección 8 contiene una revisión rápida del 24-11-2026 de datos en PROD y comentarios del 2026-11-02 (desbloqueada y lista en producción), mientras el estado del campo es «doc» y la documentación es borrador sin fecha de publicación en UC.
- Nivel de calidad = 🟢 Alto; Nivel de gobernanza = Sin evaluar; Gate: tags y permisos no coinciden (No) y ARCO No.
- PK: Spec (tabla de llaves) = id_contrato; descripción del producto en Spec: «identificada por id_contrato y numero_modificacion»; QA-03 en Spec: PK id_contrato. Comentario de Belén (2026-12-01) dice «se define una nueva PK», el Coordinador pide consignarla en la Spec «y otras secciones»; el comentario del 2026-09-09 y la Sección 6 (retrabajo post 30-11) mencionan PK `id_contrato + numero_modificacion`.
- Tipo de id_contrato: STRING en la tabla de llaves de la Spec y BIGINT en la tabla de campos.
- Spec «Qué SÍ entra»: «todos los contratos y modificaciones históricas»; la misma Spec dice «última versión»/«reteniendo únicamente la última modificación». La Introducción tacha «y sus modificaciones».
- Spec incluye fecha_inicio_posicion_trabajo y fecha_inicio_centro_costo como requeridas, y QA-10 las valida; Build y comentario del 2026-08-17 dicen que se eliminaron del requerimiento (centro_costo); Sección 6 las elimina.
- QA-22 y QA-04 de la Spec: la regla de es_contrato_principal para honorarios cambia entre Spec (honorarios entran como principal si no hay F1), comentario 2026-10-05 de Belén (solo F1; honorarios sin principal), Build 9-oct (H% puede ser principal) y comentario 2026-10-07 del Coordinador (honorario vigente si no hay F1). Spec QA-22 excluye honorarios hasta definir criterio.
- Nombres: QA usa `unidad_contratual` (typo) en QA-02 y QA-13; QA-10, QA-17 y QA-18 usan fecha_fin_contrato_firmada/efectiva, mientras las columnas se llaman fecha_termino_contrato_*. QA-14 a QA-16 ausentes.
- Comentario del 2026-07-02 propone renombrar columnas a nombres de la fuente (p. ej. `jornada_laboral`→`hora_de_trabajo`); la Spec dice «renombrar desde campo fuente `hora_de_trabajo`» hacia `jornada_laboral`.
- Jornada: Spec dice DECIMAL; QA 28-08 dice que se pide Decimal pero estaba float; Belén (2026-08-28) modificó el tipo; el comentario del 2026-12-02 indica que el campo no admite decimales (38,5 h) y apunta a posible fuente incorrecta («jornada base» vs «horario laboral»). La tercera revisión QA (01-12) no menciona jornada.
- Subtarea QA DEV complete desde 2026-08-28 con DoD 7/7, antes de la 2ª y 3ª revisión; la 1ª revisión (15-07) y la actualización (28-08) no tienen puntajes por dimensión, la 2ª y 3ª no incluyen la «Reconciliación de Volumen vs. Silver» como línea propia (la 3ª reporta una diferencia de 283 casos, 0.2349%). La 1ª reporta reconciliación 0%.
- Sección 4 (Build) reporta como inconsistencias de origen: 30 ruts con más de un F1 vigente; QA 3ª revisión: Singularidad 100; QA-04 (un principal por rut) no se reporta en la 3ª revisión. El comentario del 2026-08-28 reporta 10 ruts sin principal; el comentario del 2026-10-05 reporta 3.837 ruts sin F1.
- Observación declarada de «id_estamento tiene 9.873 nulos» (2ª y 3ª revisión) frente a QA-01 (id_estamento sin nulos 100%) y al comentario del 2026-08-28 (1.853 nulos); la 3ª revisión declara Aprobada.
- Tabla de documentación (Sección 6): 34 campos y tags, sin fecha_creacion_origen ni fecha_actualizacion_origen, que sí están en la Spec y se agregaron según comentario del 2026-11-16. Fecha de publicación UC DEV/PROD sin completar.
- Retrabajo-QA = Sí en la Sección 6; no hay tag `retrabajo-QA`. Tag `mockup_pendiente` presente sin mención en secciones.
- Sección 8 (24-11-2026): «se recomendó actualizar la PK» ya el 24-11; el comentario que define la PK es del 2026-12-01 y la confirmación del Coordinador del mismo día.
- Comentarios con «Asignado» sin resolver: 2026-07-01 (a Vicente), 2026-08-10 (a Vicente), 2026-09-08 (hilo, a Vicente), 2026-09-09 (a Vicente), 2026-10-07 (a Belén).
- Documentación: «Data Steward del producto» = Subdirector/a de Planificación y Control, DPP (rol del origen), sin persona del equipo DDC (Analista QA) como en los otros productos.
