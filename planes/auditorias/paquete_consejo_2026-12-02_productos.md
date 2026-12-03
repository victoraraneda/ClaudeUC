# Paquete del consejo: auditoría de calidad de los productos de datos no cerrados (2026-12-02)

Sin filas, RUT, nombres de estudiantes o funcionarios ni correos. Los nombres de los miembros del equipo (responsables) aparecen como tales.

## 1. Pregunta de auditoría
Para cada uno de los 15 productos de la lista «Productos base» (y ref_personas) que no están cerrados y ya pasaron de la etapa Intake: ¿cumple las normas de QA dadas en ClickUp y las normas de coherencia y unicidad? ¿Qué falta agregar, quitar, cambiar y hacer, y quién es el responsable? Para la sentencia hay que considerar TODOS los comentarios de la tarea de cada producto.

## 2. Normas de QA dadas en ClickUp
- **Sección 5 de la spec de cada producto** («Criterios de calidad y QA»): reglas QA-xx con dimensión DAMA (completitud, unicidad, consistencia, validez) y umbral; revisión QA registrada con puntaje por dimensión (Integridad, Precisión, Validez, Singularidad, Puntualidad), veredicto y enlace a la revisión completa.
- **Definition of Done de la subtarea «QA DEV»** (checklist de 7 ítems): (1) ejecutar todas las reglas QA definidas en la spec; (2) documentar el resultado de cada regla con evidencia; (3) verificar la reconciliación de volumen contra Silver (umbral 5 %); (4) verificar la integridad de la PK; (5) si alguna regla falla: mover la tarea madre a Build, aplicar el tag retrabajo-QA y documentar el motivo; (6) si todas pasan: completar la Sección 5 de la tarea madre; (7) aplicar el tag listo-para-pull solo si está aprobado.
- Estados de la lista: intake, backlog, xplore silver, spec gold, build, qa dev, doc, gobd gate, paso a prod, qa prod, complete. Secciones de la tarea: 1 Intake (Coordinador), 2 Exploración Silver (Analista), 3 Spec Gold (Coordinador), 4 Build (Analista), 5 QA DEV (Analista QA), 6 Documentación (Analista), 7 Gate de Gobernanza (Coordinador), 8 Smoke Test PROD (Analista QA), Cierre.

## 3. Normas de coherencia y unicidad que se agregan (definidas por Victor, vigentes en el proyecto)
**Coherencia entre fuentes de verdad de un mismo producto:** el estado de la tarea madre, la etapa, los tags, el estado de las subtareas, las secciones de la tarea, los comentarios y el objeto real en gold_dev deben contar la misma historia. Una afirmación (conteo, PK, columna, vocabulario, clasificación, filtro) debe ser la misma en spec, build, QA, documentación y comentarios. Un comentario asignado debe estar resuelto antes de avanzar de etapa.
**Normas de diseño:** esquema en singular y tablas en plural; RUT y DV con sufijo del dominio (`rut_academico`/`dv_academico`, `rut_funcionario`, `rut_estudiante`), nunca `rut` ni `dv` a secas en productos nuevos; columnas de auditoría al final y en este orden: `fuente_origen`, `fecha_creacion_origen`, `fecha_actualizacion_origen`, `fecha_creacion`, `fecha_actualizacion`; columnas en snake_case; clasificación del producto y por columna coherentes con el masking declarado.
**Unicidad:** (a) la PK declarada no debe tener nulos ni duplicados; (b) una sola definición de PK y de granularidad en todas las secciones; (c) un solo objeto Gold por producto (no tablas paralelas ni versiones antiguas conviviendo); (d) un id que identifica la entidad no debe aparecer repetido con atributos distintos sin explicación; (e) una sola tarea y un solo responsable por producto y etapa.

## 4. Hechos verificados por el hilo principal en gold_dev (solo esquema, 2026-12-02)
- Orden de las columnas de auditoría: cumplen la norma `academico.estaciones_regionales`, `academico.decretos`, `funcionario.contratos`, `funcionario.personas`, `academico.cargos_unipersonales`, `academico.centros_anid`. NO cumplen el orden: `academico.patentes` y `academico.cursos_uc` y `academico.eventos_academicos` (ponen fecha_creacion y fecha_actualizacion antes de las de origen).
- `academico.proyectos` tiene las columnas de auditoría en el medio de la tabla y después otras 3 columnas de negocio.
- `academico.cargos_unipersonales`, `academico.creaciones_artisticas`, `academico.proyectos_creaciones_artisticas` y `academico.publicaciones` usan `rut`/`dv` sin sufijo; las dos de creación artística y `publicaciones` no tienen columnas de auditoría; `proyectos_creaciones_artisticas` trae columnas sin normalizar (por ejemplo `name`, `fecha_de_inicio_rol`).
- Objetos paralelos en gold_dev.academico: `patente`/`patentes`; `secreto_comercial`/`secretos_comerciales`; `estacion_regional`/`estaciones_regionales`; `persona`; `cursos` y `cursos_uc`; `formacion_academica_*`/`formaciones_academicas` (+ `_test` y `_testmvp`); `proyectos` y varias `proyectos_*`; residuos de materialización (`__materialization_*`, `event_log_*`).
- Aún NO verificados: duplicados y nulos de PK en las tablas (la sesión de Databricks venció; se hará después).

## 5. Instrucciones para los auditores
Responde SOLO con este archivo (no abras otros ni uses herramientas). Lo que no esté aquí es «no verificable». Cada ficha de la sección 6 es un resumen de la tarea de ClickUp hecho por otro agente; si ves una contradicción entre la ficha y las normas, es un hallazgo. Recuerda que el estado «intake» de la madre en varios productos ya es contradictorio con lo que dicen sus comentarios.

---
## 6. Fichas por producto (con todos los comentarios)


=== FICHA: patentes ===

# Paquete de calidad: Patentes (tarea 86b8tqurj)

Fuente: ClickUp, lista «Productos base», lectura del 2026-12-02. Solo lectura. Sin valores de ejemplo ni datos personales.

## 1. Identificación
- Nombre: Patentes. Id: 86b8tqurj. Creador: Vicente Quintero (Coordinador).
- Estado actual: **paso a prod**. Última actualización de la tarea: 2026-11-30.
- Tags: `bloqueada` (única). No tiene `retrabajo-QA` ni `listo-para-pull`.
- Prioridad: Alta. Asignados a la tarea madre: ninguno. Fecha de vencimiento: ninguna.
- Tipo de producto (campo): Tabla base. Tipo de trabajo: Producto de datos. Dominio: Académico. Proyecto: Migración DWI. Ciclo: Ciclo 2.
- Tabla Gold: `gold_dev.academico.patentes` / `gold_prod.academico.patentes` (introducción: `academico.patentes`).
- Campos personalizados: Nivel de calidad = Sin evaluar; Nivel de gobernanza = Sin evaluar; Nivel de criticidad = Baja; Etapa del producto = **Intake**; Formalidad responsable = De facto; Sistema de origen = Airtable VRIP; Data Owner = Director/a de Transferencia y Desarrollo, DTD; Data Steward = Subdirector/a de Transferencia y Propiedad Intelectual, DTD.
- Clasificación del producto: Interno. Refresco semanal, domingos 1:00. Responsable técnico declarado: Ignacio Marín. Data Steward del producto: Analista QA, DDC.

## 2. Responsables
Por sección de la spec (según encabezados de la tarea): Intake/Spec y Gate = Coordinador; Exploración, Build y Documentación = Analista; QA DEV y Smoke Test PROD = Analista QA.

Subtareas (todas sin correo):

| Subtarea | Estado | Asignado | Vencimiento |
|---|---|---|---|
| Revisar existencia de RUT nulos que rompen la PK | complete | Vicente Quintero | 2026-11-17 |
| Intake | complete | Vicente Quintero | no |
| Exploración Silver | complete | Ignacio Marín Rojas | no |
| Especificación Gold | complete | Vicente Quintero | no |
| Build | complete | Ignacio Marín Rojas | no |
| QA DEV | **intake** | sin asignar | no |
| Documentación | **intake** | sin asignar | no |
| Gate GOBD | complete | Vicente Quintero | 2026-10-30 |
| QA PROD | **intake** | sin asignar | no |
| Validar con DTD si se deben incluir patentes 'No presentadas' | complete | Vicente Quintero | 2026-11-03 |

## 3. Spec Gold resumida
- Granularidad: una fila por relación patente–académico inventor (patente prioritaria o no, de cualquier tipo de protección).
- Entra: todas las patentes de Airtable VRIP, de los tres tipos de protección (Patente de invención, Diseño industrial, Modelo de utilidad), explotadas por inventor.
- No entra: ⚠️ pendiente validar con el Data Owner si se excluyen las no publicadas (`publicada` = NO; 747 registros en la exploración). Mientras tanto `publicada` es informativa y no filtra. (La introducción/descripción del producto dice «ya haya sido publicada».)
- PK: `id_patente` + `rut_academico`.
- Fuentes: `silver_dev.dtd__patentes.patentes` y `silver_dev.dtd__patentes.personas`.
- Columnas requeridas (nombre, tipo, sensibilidad/tag):
  - id_patente STRING normal; id_airtable STRING normal; huella_registro STRING normal.
  - rut_academico BIGINT personal; dv_academico STRING personal.
  - numero_solicitud STRING normal; id_familia_patente STRING normal; titulo_solicitud STRING normal; tipo_proteccion STRING normal; tipo_prioridad STRING normal; estado_patentamiento STRING normal.
  - fecha_solicitud DATE normal (regla: se filtran filas con fecha nula); fecha_concesion DATE normal; pais_solicitud STRING normal.
  - genero_inventor_principal STRING: sensibilidad «Personal», tag «normal» (la spec lo declara así).
  - unidad_academica STRING normal; unidades_academicas_secundarias ARRAY<STRING> normal; publicada STRING normal.
  - fuente_origen STRING normal (valor fijo «Airtable VRIP"); fecha_creacion, fecha_actualizacion, fecha_creacion_origen, fecha_actualizacion_origen TIMESTAMP normal.
- Vocabularios controlados: tipo_proteccion (3 valores); tipo_prioridad (Prioridad / No prioridad, derivado de `primera_prioridad`); estado_patentamiento (No vigente, No presentada, Concedida, En tramitación).
- Seguridad: Interno (por rut/dv y género). RLS: Sí, acceso por unidad académica, tabla `relacion_rut_unidad` vía `rut_academico`. Masking: rut_academico, dv_academico, genero_inventor_principal.
- Reglas QA:

| Regla | Dimensión | Descripción | Umbral |
|---|---|---|---|
| QA-01 | Completitud | PK sin nulos | 100%, bloqueante; 1 caso conocido en origen con rut nulo, debe corregirse antes del Build |
| QA-02 | Completitud | dv_academico sin nulos | 100% |
| QA-03 | Completitud | id_airtable, titulo_solicitud, tipo_proteccion, estado_patentamiento, publicada sin nulos | 100% |
| QA-04 | Completitud | tipo_prioridad sin nulos | monitoreo, no bloquea PROD |
| QA-05 | Unicidad | sin duplicados en PK | 0 |
| QA-06 | Consistencia | varianza de volumen vs suma de ambas tablas Silver (tras explotar inventores) | ≤5% |
| QA-07/08/09 | Validez | vocabularios tipo_proteccion, tipo_prioridad, estado_patentamiento | 100% |
| QA-10 | Validez | fuente_origen = «Airtable VRIP» | 100% |
| QA-11 | Validez | fecha_solicitud y fecha_concesion formato DATE | 100% |
| QA-12 | Completitud condicional | nulos en numero_solicitud, fecha_solicitud, pais_solicitud explicados por estado «No presentada» | ≥95% |
| QA-13 | Completitud condicional | nulos en fecha_concesion explicados por estado ≠ Concedida | ≥95% |

- Exploración (Sección 2): 1.794 registros en patentes Silver; 805 en personas. Anomalías declaradas: existe `patentes1` casi equivalente (se confirma `patentes` como la correcta); 1 id de inventor con RUT nulo en origen. Hay una pregunta abierta del analista sobre el supuesto (4) («no me queda claro»); sin respuesta visible en la tarea.

## 4. QA realizados (Sección 5)
Cuatro revisiones. Analista QA según comentarios: Patricio Alarcón Cozano.

| Revisión | Integridad | Precisión | Validez | Singularidad | Puntualidad | Veredicto |
|---|---|---|---|---|---|---|
| 1ª, 09-10-2026 | 97.18 | 91.67 | 73.13 | 100 | 100 | «QA: 92.4 bloqueado» (Rechazado) |
| 2ª, 22-10-2026 | 92.6 | 100 | 68.8 | 100 | 100 (55.4) | «QA: 92.2 (83.3) Aprobado pendiente a correcciones desde ingeniería» |
| 3ª, 04-11-2026 | 92.8 | 100 | 93.8 | 100 | 100 | «QA: 97.3» verde |
| 4ª (sin fecha) | 97.8 | 100 | 93.8 | 100 | 100 | «QA: 98.3 Aprobado con calidad alta» |

Hallazgos con conteos:
- 1ª: bloqueada por completitud de PK; nulos: dv_academico 4, titulo_solicitud 1, tipo_proteccion 667; 137 concesiones anteriores a la solicitud; saltos de línea en id_patente 21 (bloqueantes), numero_solicitud 3, titulo_solicitud 6.
- 2ª: titulo_solicitud 1 nulo, tipo_proteccion 667 nulos (QA3); tipo_prioridad 667 nulos de 4.015 filas (QA4); anomalías trim: numero_solicitud 104, titulo_solicitud 201, pais_solicitud 171; doble espacio: numero_solicitud 2, titulo_solicitud 112; saltos de línea id_patente 21, numero_solicitud 3, titulo_solicitud 6. Puntualidad: notebook indica tabla Gold actualizada hace 14 días y DB a veces «ayer» (pendiente).
- 3ª: 4 IDs nulos conocidos en id_patente, rut_academico y dv_academico pendientes; 673 (16.7%) nulos en tipo_prioridad; id_patente 21 trim; unidad_academica 16 trim.
- 4ª: OPT-01 completitud de opcionales 58.3 (peso 1); FMT-02 anomalías cosméticas 0.0 (peso 1).

Definition of Done del subtask «QA DEV»: el subtask está en estado **intake**, sin asignado, y la checklist «Definition of Done» tiene **0 de 7 ítems resueltos** (ejecutar reglas, documentar evidencia, reconciliación ≤5%, integridad de PK, retrabajo-QA, completar Sección 5, tag listo-para-pull). No está completa en ClickUp. La Sección 5 de la tarea madre sí está completada con 4 revisiones. Tag `listo-para-pull` no presente.

## 5. Build, Documentación y Gate
- Build (Sección 4, Analista): notebook VDP y tabla en DEV enlazados. Resultado: tabla se construye sin errores; fechas de auditoría (4 columnas) «quedan pendientes»; 4 registros con RUT nulo (misma familia de patente y título). Decisión: huella_registro sobre numero_solicitud, id_familia_patente, titulo_solicitud, tipo_proteccion, tipo_prioridad, estado_patentamiento, pais_solicitud; `publicada` se omite por la consulta pendiente.
- Documentación (Sección 6): estado «[X] Borrador». Fecha de publicación en UC DEV: `[dd-mm-aaaa]` (sin completar). Retrabajo-QA: Sí. Retrabajos declarados: 01 anomalías de formato que afectan la PK, requerimiento a Ingeniería; 02 se agregan unidad_academica y unidades_academicas_secundarias por la vista cubo_patentes_no_prioridad_pa; 03 (fecha escrita «18/11/2027») se filtran RUTs nulos y/o fecha_solicitud nula; 04 (fecha escrita «27/11/2027») se agregan fechas de auditoría, caso particular documentado con adjunto, «no debe ser añadido a la tabla». La tabla de descripción de columnas del doc no incluye unidad_academica ni unidades_academicas_secundarias; la tabla de tags tampoco. La descripción de `fecha_solicitud` dice «puede ser nula si aún no se ha solicitado».
- Gate (Sección 7, Coordinador): clasificación Interno; ¿tags y permisos coinciden? **No**; RLS Sí (acceso por unidad académica); tratamiento diferenciado No; datos personales Sí; procedimiento ARCO documentado: **No**. Veredicto: «Aprobado para PROD». Deuda declarada: funcional en comentarios, técnica en documentación y protección de datos. Subtarea Gate GOBD: complete.
- Sección 8 (Smoke Test PROD): vacía. Subtarea QA PROD: intake. Cierre: plantilla sin completar.

## 6. Comentarios de la tarea madre (cronológico)
Tarea madre sin asignado en ninguno de los comentarios salvo donde se indica.

1. 2026-06-02, Dario Saavedra Contreras (rol no declarado en la tarea; actúa como revisor de producto en PROD): revisión en Prod: 15 variables iguales en PROD y DEV con mismos tipos; 2.148 registros en PROD vs 2.228 en DEV (80 más en DEV). Alerta 1: `rut` es string y debería separarse del DV como otros productos base. Alerta 2: `fecha_de_solicitud` Date pero `fecha_de_concesion` String. Dirigido a Vicente Quintero y a Victor Araneda. Sin asignación; sin resolver explícito.
2. 2026-06-16, Vicente Quintero (Coordinador): «Accionables»: separar rut_academico (INT) de dv_academico (STRING); transformar a DATE; revisar si hay textos como «SIN INFORMACION»/«NO INFORMADO» y avisar. Sin asignación. Respuesta (hilo) 2026-06-23, Victor Araneda Sepúlveda (analista): ya está modificado el producto con los accionables.
3. 2026-06-23, Dario Saavedra Contreras: validación de actualización en DEV: separación de RUT parcialmente resuelta (se crearon rut_academico bigint y dv_academico string, pero sigue la columna `rut` string; recomienda eliminarla); fecha_de_concesion pasó a date (resuelto); con fecha ya date no admite textos como «SIN INFORMACION». Dirigido a Vicente y a Victor. Sin asignación.
4. 2026-10-09, Patricio Alarcón Cozano (Analista QA): primera revisión QA, tabla rechazada por bloqueantes (saltos de línea y completitud de PK); adjunta imagen con anomalías. Hilo: 2026-10-19 Vicente Quintero pregunta a Patricio si se «levantó a INGD».
5. 2026-10-19, Patricio Alarcón: adjunta archivo con filas de anomalías de formato.
6. 2026-10-19, Ignacio Marín Rojas (Analista): adjunta archivo con las filas con RUT nulo.
7. 2026-10-21, Patricio Alarcón: a Ignacio: siguen apareciendo saltos de línea en id_patente, numero_solicitud y titulo_solicitud. Hilo: Ignacio (2026-10-21) dice que se decidió seguir con la construcción mientras se espera el requerimiento a Ingeniería; si no, se puede bloquear y devolver a Build. Patricio (2026-10-21): que avance y queda pendiente verificar la corrección desde ingeniería.
8. 2026-10-22, Patricio Alarcón: se completó la revisión QA; de nuevo hay bloqueantes ya reportados a ingeniería, a la espera de resolución, por lo que se decidió avanzar.
9. 2026-10-30, Vicente Quintero: punto funcional: validar con DTD si se incluyen patentes con estado «No presentada» (problemas de completitud). **Asignado a Vicente Quintero (por sí mismo). Resuelto: no** (el hilo no está marcado como resuelto). La subtarea «Validar con DTD…» está complete.
10. 2026-10-30, Vicente Quintero: «Se aprueba el paso a PROD». Deudas en PROD (enlaza al comentario anterior): documentar en Unity Catalog; proteger datos; fechas de auditoría. Sin asignación.
11. 2026-11-03, Ignacio Marín: se agregan unidad_academica y unidades_academicas_secundarias por la vista cubo_patentes_no_prioridad_pa.
12. 2026-11-18, Ignacio Marín: «se filtran RUTs nulos».
13. 2026-11-30, Patricio Alarcón: «Bloqueada por problemas de paso a producción». Sin detalle.

Subtareas: QA DEV, Documentación y QA PROD sin comentarios (las demás no se consultaron salvo QA DEV: 0 comentarios).

## 7. Hechos de contradicción o vacío (con fuente)
- Estado de la tarea «paso a prod» (campo status) vs. campo «Etapa del producto» = Intake vs. subtareas QA DEV, Documentación y QA PROD en «intake».
- Campo «Nivel de calidad» = Sin evaluar y «Nivel de gobernanza» = Sin evaluar, frente a Sección 5 con 98.3 (cuarta revisión) y Sección 7 con veredicto.
- Subtarea QA DEV en intake, sin asignado y con checklist DoD 0/7, mientras la Sección 5 tiene cuatro revisiones y el comentario del 2026-10-30 aprueba el paso a PROD.
- Tag `bloqueada` y comentario del 2026-11-30 (bloqueada por problemas de paso a producción), frente al veredicto del Gate «Aprobado para PROD» (comentario del 2026-10-30 y Sección 7).
- Tag `listo-para-pull` ausente; tag `retrabajo-QA` ausente aunque la Sección 6 declara retrabajo-QA = Sí con 4 retrabajos.
- Sección 5, 1ª revisión: veredicto bloqueado; 2ª: «Aprobado pendiente a correcciones»; 3ª: verde con 4 IDs nulos conocidos en PK pendientes; la regla QA-01 exige 100% en PK como bloqueante. Retrabajo-QA-03 y Build dicen que se filtraron RUT nulos (comentario 2026-11-18); la cuarta revisión no menciona los nulos de PK.
- Spec Sección 3 «Qué NO entra»: ⚠️ publicada pendiente de validar con Data Owner; el comentario del 2026-10-30 (punto funcional) sigue sin resolver; la descripción del producto en Spec y Sección 6 dice «ya ha sido publicada»; Alcance de la Sección 6 declara 4.019 registros y 1.717 patentes distintas. La exploración reporta publicada = NO en 747 registros de Silver.
- Spec exige fechas de auditoría generadas por pipeline y QA; Build dice que quedan pendientes; Retrabajo-QA-04 declara que se agregan (fecha escrita «27/11/2027»); comentario del Coordinador (2026-10-30) las lista como deuda.
- Fechas escritas «18/11/2027» y «27/11/2027» en retrabajos 03 y 04, posteriores a la fecha de lectura (2026-12-02).
- Spec: fecha_solicitud «se filtran filas nulas»; Sección 6 describe fecha_solicitud como «puede ser nula si aún no se ha solicitado»; QA-12 espera nulos en fecha_solicitud explicados por «No presentada».
- Spec lista 22 columnas (incluye unidad_academica y unidades_academicas_secundarias); Sección 6 (descripción de columnas y tags por columna) lista 21 sin esas dos.
- genero_inventor_principal: sensibilidad «Personal» pero tag «normal» (Spec y Sección 6), y se enmascara según Column Masking.
- Sección 7: «¿Tags y permisos coinciden con la clasificación?» = No; ARCO documentado = No; la Sección 6 declara fecha de publicación UC DEV sin completar y estado Borrador; subtarea Documentación en intake.
- Spec QA-01 dice «existe 1 caso conocido en origen con rut nulo» y la regla `rut_academico` «1 caso de origen pendiente de corrección»; Build y 3ª revisión QA reportan 4 registros/IDs nulos.
- Comentario del 2026-06-23 (Dario): sigue presente la columna `rut` string; no hay verificación posterior visible en la tarea. Los conteos de volumen PROD/DEV de esa fecha (2.148/2.228) no se actualizan después; Sección 8 (Smoke Test PROD) vacía.
- Pregunta abierta del analista en Sección 2 sobre el supuesto (4) sin respuesta visible.
- Data Steward del producto = «Analista QA, DDC» (Spec) sin nombre; subtarea QA DEV sin asignado.


=== FICHA: contratos ===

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


=== FICHA: estaciones_regionales ===

# Paquete de calidad: Estaciones Regionales UC (tarea 86b8tqvf1)

Fuente: ClickUp, lista «Productos base», lectura del 2026-12-02. Solo lectura. Sin valores de ejemplo ni datos personales (se omiten los RUT citados en comentarios y los ejemplos de la exploración).

## 1. Identificación
- Nombre: Estaciones Regionales UC. Id: 86b8tqvf1. Creador: Vicente Quintero (Coordinador).
- Estado actual: **gobd gate**. Última actualización: 2026-12-01.
- Tags: ninguno (no hay `retrabajo-QA`, `listo-para-pull` ni `bloqueada`).
- Prioridad: Alta (la sección Intake declara prioridad «Media»). Asignados a la tarea madre: ninguno. Vencimiento: ninguno.
- Tipo de producto: Tabla base. Tipo de trabajo: Producto de datos. Dominio: Académico. Proyecto: Migración DWI. Ciclo: Ciclo 3.
- Tabla Gold: `gold_dev.academico.estaciones_regionales` / `gold_prod.academico.estaciones_regionales` (Introducción: `estaciones_regionales`).
- Campos personalizados: Nivel de calidad = Sin evaluar; Nivel de gobernanza = Sin evaluar; Nivel de criticidad = Baja; Etapa del producto = **DEV**; Formalidad responsable = De facto; Sistema de origen = Airtable VRIP; Data Owner = Director/a de Investigación, DINV; Data Steward = Coordinador Ejecutivo RCER UC.
- Clasificación: Interno. Refresco semanal, domingos 1:00. Responsable técnico: Belén Zelada. Data Steward del producto: DDC – Analista QA. Consumidores: VRIP, Portafolio Académico.

## 2. Responsables
Por sección: Intake, Spec y Gate = Coordinador; Exploración, Build y Documentación = Analista; QA DEV y Smoke Test PROD = Analista QA.

| Subtarea | Estado | Asignado | Vencimiento |
|---|---|---|---|
| Revisar taggeo implementado por Víctor | complete | Vicente Quintero | 2026-11-17 |
| Revisar roles nulos que rompen PK | complete | Vicente Quintero | 2026-11-18 |
| Intake | complete | Vicente Quintero | no |
| Exploración Silver | complete | Belén Zelada Alzamora | no |
| Especificación Gold | complete | Vicente Quintero | no |
| Build | **backlog** | sin asignar | no |
| QA DEV | **backlog** | sin asignar | no |
| Documentación | **backlog** | sin asignar | no |
| Gate GOBD | **backlog** | sin asignar | no |
| QA PROD | **backlog** | sin asignar | no |

## 3. Spec Gold resumida
- Pregunta de negocio: qué académicos UC participan o han participado en Estaciones Regionales UC y características de esa participación (estación, período, tipo de vínculo). Fuera de alcance: otras modalidades de estadía o vínculo regional no gestionadas por VRIP.
- Granularidad: una fila por participación de un académico (rol Académico miembro o Director) en una estación, para un período; un mismo académico puede tener más de un rol en la misma estación.
- Entra: participaciones de roles_rcer con rol_rcer IN (Académico Miembro, Director) vinculadas a una estación válida del catálogo. No entra: roles Colaborador o Estudiante Doctorado; registros cuyo centro_estacion_rol no resuelve a una estación del catálogo. No hay pendientes marcados con ⚠️ en la Spec.
- PK: id_estacion_regional + rut_academico + rol_academico.
- Fuentes: `silver_dev.rcer.roles_rcer` (principal, filtro rol_rcer en Académico Miembro y Director) y `silver_dev.rcer.centros_y_estaciones_regionales_uc` (complementaria).
- Columnas requeridas (nombre, tipo, sensibilidad):
  - id_estacion_regional STRING normal; huella_registro STRING normal (hash sobre nombre_estacion_regional, rol_academico, vigencia_rol, fecha_inicio_rol, fecha_termino_rol).
  - rut_academico BIGINT personal; dv_academico STRING personal.
  - nombre_estacion_regional STRING normal; rol_academico STRING normal; vigencia_rol STRING normal (fuente de verdad sobre vigencia, no la fecha de término); fecha_inicio_rol DATE normal; fecha_termino_rol DATE normal (sin transformar; puede contener fecha centinela).
  - fuente_origen STRING normal (valor fijo «Airtable VRIP»); fecha_creacion, fecha_actualizacion, fecha_creacion_origen, fecha_actualizacion_origen TIMESTAMP normal.
- Vocabularios: rol_academico (Académico miembro, Director); vigencia_rol (Vigente, No vigente).
- Seguridad: Interno (rut y dv como Personal, regla 9 citada). RLS: Sí, acceso por unidad académica, tabla `relacion_rut_unidad`. Masking: rut_academico y dv_academico.
- Reglas QA:

| Regla | Dimensión | Descripción | Umbral |
|---|---|---|---|
| QA-01 | Completitud | PK sin nulos | 100% |
| QA-02 | Completitud | nombre_estacion_regional y fecha_inicio_rol sin nulos | ≥95% |
| QA-03 | Unicidad | sin duplicados en PK | 0 |
| QA-04 | Consistencia | varianza de volumen vs roles_rcer filtrado | ≤5% justificado |
| QA-05/06/07 | Validez | rol_academico, vigencia_rol y fuente_origen en vocabulario | 100% |
| QA-08 | Validez | fecha_inicio_rol y fecha_termino_rol formato DATE | 100% |
| QA-09 | Validez | rut numérico y dv de un carácter | 100% |
| QA-10 | Consistencia | huella_registro recalculada coincide | 100% |

- Exploración (Sección 2): sin anomalías de formato declaradas; ~20 ruts con participación en más de una estación; pregunta abierta si solo considerar Académico Miembro (la Spec incluye también Director y excluye Colaborador y Estudiante Doctorado).

## 4. QA realizados (Sección 5)
Analista QA según comentarios: Patricio Alarcón Cozano.

| Revisión | Integridad | Precisión | Validez | Singularidad | Puntualidad | Veredicto |
|---|---|---|---|---|---|---|
| 1ª, 21-10-2026 | 89.0 | 98.3 | 92.0 | 99.5 | 100 | «QA: 93.7 Bloqueada por errores en PK» |
| 2ª, 24-11-2026 | 97.5 | 100 | 100 | 100 | 100 | «QA: 99.5 Aprobada» |

Hallazgos con conteos:
- 1ª: QA-01 5 filas no cumplen la PK; 7 de los 9 campos no obligatorios con nulos; variación de volumen Gold vs Silver 4,2%; fecha_termino_rol con 110 valores placeholder (fechas extremas); QA-03: PK duplicadas relacionadas con los casos conocidos.
- 2ª: campos opcionales sin nulos 77.8% (peso 1, monitoreo); los 119 casos de Silver están en Gold; QA-08: 107 valores placeholder en fecha_termino_rol para roles vigentes, «por lo que se forzó el puntaje de ese indicador de 55 a 100». El enlace de la revisión completa indica que es el mismo notebook de la 1ª, actualizado.

Definition of Done del subtask «QA DEV»: subtarea en **backlog**, sin asignado; checklist «Definition of Done» con **0 de 7 ítems resueltos**. La Sección 5 de la tarea madre sí está completada con 2 revisiones. Sin tag `listo-para-pull`.

## 5. Build, Documentación y Gate
- Build (Sección 4, registro 15-10-2026): campo «Notebook de desarrollo» vacío. Resultado DEV: 119 registros; 2 registros totalmente nulos provenientes de Silver (se cita `silver_dev.rcer.roler_rcer`). Decisiones: se filtra rol Director y Académico Miembro; se dejan fuera Estudiante Doctorado, Colaborador y registros nulos (5 nulos: 3 con rol_academico nulo y 2 con todas las columnas nulas). Actualización 20-11-2026: se filtran 3 registros con rol_academico nulo (los otros 2 totalmente nulos fueron corregidos por Ingeniería hace semanas), «momentáneamente», para continuar y agregar fechas de creación/actualización Gold, dado que la PK no permite nulos.
- Documentación (Sección 6): estado «[X] Borrador», doc fechado 15-10-2026. Alcance: 119 registros, 98 personas únicas, 7 estaciones; 113 Académico miembro (89 personas) y 6 Director (5 personas); 107 vigentes (90%) y 12 no vigentes; columnas de negocio con 0 nulos. Retrabajo-QA: Sí: 10-11-26 se corrigen 2 registros totalmente nulos (ya no aparecen desde origen); 20-11-2026 se filtran 3 registros con rol_academico nulo porque rompen la PK. Fecha de publicación UC DEV y PROD: `[dd-mm-aaaa]` sin completar. Tags de producto y por columna (14 columnas) completos.
- Gate (Sección 7): **sin completar** (plantilla con «Sí / No» en cada campo, veredicto «Aprobado para PROD / Devuelto» sin marcar). Subtarea Gate GOBD: backlog.
- Sección 8 (Smoke Test PROD): plantilla vacía. Subtarea QA PROD: backlog. Cierre: plantilla.

## 6. Comentarios de la tarea madre (cronológico; incluye hilos)
Roles: Vicente Quintero = Coordinador; Belén Zelada Alzamora = Analista (build); Patricio Alarcón Cozano = Analista QA; Victor Araneda Sepúlveda = analista que aplica los cambios en productos; Dario Saavedra Contreras = revisor de producto en PROD (rol no declarado en la tarea).

1. 2026-06-02, Dario Saavedra: revisión de producto en PROD: 228 registros en PROD y 228 en DEV; 7 variables iguales en nombre. Alerta 1: fecha_inicio_rol y fecha_termino_rol son String. Alerta 2: rut y dv String «el RUT vuelve a cambiar». Alerta 3: falta normalización del centro (ausencia de ID), `nombre_centro`. Dirigido a Victor Araneda. Sin asignación.
2. 2026-06-16, Vicente: «Accionables»: transformar fechas a DATE; revisar que no existan textos en el campo (si los hay, avisar); separar en rut_academico (INT) y dv_academico (STRING); «Nada que hacer, no existe ID en el origen». Sin asignación. Hilo: 2026-06-23 Victor Araneda: producto modificado con los accionables.
3. 2026-06-23, Dario Saavedra: validación de actualización en DEV: fechas a DATE resuelto; textos anómalos previos se habrían convertido a NULL; separación de RUT parcialmente resuelta: se separó pero no se renombraron, siguen llamándose `rut` y `dv` en vez de rut_academico y dv_academico. Dirigido a Vicente y Victor. Sin asignación. Hilo: 2026-06-23 Victor Araneda: producto modificado con los accionables.
4. 2026-10-19, Belén: se identifican 5 registros en problemas: 3 con rol_academico nulo (todos de la misma estación) y 2 totalmente nulos provenientes de Silver roles_rcer; cita los ruts (omitidos aquí). **Asignado a Vicente Quintero (por Belén). No resuelto.** Hilo: 2026-11-10 Belén: respuesta pendiente del Data Steward para los 3 registros de rol nulo; se soluciona la ingesta de los 2 totalmente nulos.
5. 2026-10-21, Patricio: se hizo la revisión QA; cumple la gran mayoría de criterios; se bloquea por los casos con problemas en PK reportados por el analista.
6. 2026-10-28, Vicente: se consultó al Data Steward por los tres roles nulos; en espera de respuesta. Reacción de Belén. Sin asignación.
7. 2026-11-24, Vicente a Patricio: entiende que Belén filtró los casos que rompen la integridad pero sigue viendo referencias en la tabla de QA: «¿Cuál es el estado real?». Sin asignación. Hilo: 2026-11-24 Belén: efectivamente los casos fueron filtrados; quedó pendiente actualizar el estado en ClickUp para que Patricio modificara el QA. 2026-11-24 Patricio: «Actualizada» la QA; el nuevo estado tiene puntaje 99.5 por nulos en opcionales.
8. 2026-12-01, Vicente a Belén: el Data Steward comenta que ya se corrigieron los casos sin rol; pide validar y confirmar por la tarea cuando se expresen los cambios. **Asignado a Belén Zelada (por Vicente). No resuelto.** Reacción de Belén.

Subtareas: QA DEV sin comentarios (las demás no se consultaron).

## 7. Hechos de contradicción o vacío (con fuente)
- Estado de la tarea «gobd gate» y etapa «DEV»; subtareas Build, QA DEV, Documentación, Gate GOBD y QA PROD en backlog (solo Intake, Exploración, Spec y dos revisiones puntuales completas); Secciones 4, 5 y 6 con contenido; Sección 7 (Gate) y 8 vacías.
- Checklist DoD de QA DEV 0/7 y subtarea sin asignado frente a dos revisiones QA documentadas (21-10 y 24-11).
- Nivel de calidad = Sin evaluar, frente a la 2ª revisión QA = 99.5 Aprobada.
- Prioridad de la tarea = Alta (campo) vs Prioridad «Media» (Sección 1, Intake).
- Sección 4, campo «Notebook de desarrollo» vacío; se cita `silver_dev.rcer.roler_rcer` (tabla distinta del nombre `roles_rcer` de la fuente).
- Registros: Build 15-10 declara 119 registros con 5 nulos filtrados (incluye 3 con rol nulo y 2 totalmente nulos); la 2ª revisión QA (24-11) y la Sección 6 declaran 119 registros en Silver/Gold; el Build (20-11) indica que luego se filtran 3 registros más y que 2 totalmente nulos fueron corregidos por Ingeniería. Comentario de Belén (2026-10-19) y Build en la Sección 4 describen 5 registros problemáticos.
- Comentarios del 2026-10-28 y 2026-12-01: el Data Steward respondió que ya se corrigieron los casos sin rol; Build (20-11) y comentario de Belén (2026-11-24) indican que esos 3 casos se filtraron «momentáneamente». No hay confirmación de que se hayan reincorporado.
- 1ª revisión QA: Validez 92.0 con 110 placeholders; 2ª: 107 placeholders para roles vigentes y puntaje «forzado de 55 a 100». Spec dice que fecha_termino_rol se deja «sin transformar (puede contener fecha centinela)».
- Comentario del 2026-06-02 reporta 228 registros en PROD y DEV, 7 variables, y `nombre_centro`; la Spec actual tiene 14 columnas y 119 registros; la tarea no indica si la tabla en PROD fue reemplazada. Comentario del 2026-06-16: «no existe ID en el origen», y la Spec define id_estacion_regional resuelto contra el catálogo (`centros_y_estaciones_regionales_uc.id`).
- Comentario del 2026-06-23 (renombre rut/dv pendiente): no hay verificación posterior en la tarea; la Spec ya usa rut_academico y dv_academico.
- Sección 6: «Documentación del producto 15-10-2026», incluye retrabajos del 10-11 y 20-11-2026; estado Borrador; fecha de publicación UC sin completar; subtarea Documentación en backlog.
- Sección 7 vacía y sin veredicto con estado «gobd gate»; Spec incluye RLS y masking, pero no hay registro de verificación de tags y permisos.
- Subtareas «Revisar taggeo implementado por Víctor» y «Revisar roles nulos que rompen PK» completas, con vencimientos 2026-11-17 y 2026-11-18; la 2ª revisión QA del 24-11 y el comentario del 2026-12-01 siguen tratando casos sin rol.
- QA-04 (varianza ≤5%): 1ª revisión 4,2% vs Silver; 2ª revisión sin reporte de varianza (declara los 119 casos de Silver en Gold).
- Spec: Data Steward del producto «DDC - Analista QA» sin nombre propio; QA DEV sin asignado.


=== FICHA: decretos ===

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


=== FICHA: personas ===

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


=== FICHA: cursos_dictados_uc ===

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


=== FICHA: proyectos ===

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


=== FICHA: proyectos_creacion_artistica ===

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


=== FICHA: presentacion_eventos_academicos ===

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


=== FICHA: publicacion_academica ===

# Publicación académica (86b8trwpj) - paquete de calidad

Fuente: lectura ClickUp (2026-12-02). Solo lectura. Roles de autores de comentarios: los inferidos se marcan «(rol inferido)».

## 1. Identificación
- Nombre: Publicación académica. Id: 86b8trwpj. Lista: «Productos base» (Operación Continua).
- Estado actual: backlog. Etapa del producto (campo): Intake. Creada 2026-03-09; última actualización 2026-11-27. Creador: Vicente Quintero.
- Tags: bloqueada. Prioridad: alta (tarea) / «Alta» en Intake de la descripción. Sin asignados en la tarea madre. Sin fecha de vencimiento.
- Tipo de producto: Tabla base (campo) / «Tabla» (descripción). Tipo de trabajo: Producto de datos. Dominio: Académico. Ciclo de trabajo: Ciclo 1. Proyecto: Migración DWI.
- Tabla Gold (nombre técnico): NO declarada (la Sección 3 conserva la plantilla: «gold_dev. y gold_prod.» sin esquema ni tabla).
- Campos personalizados: Nivel de calidad = Sin evaluar; Nivel de gobernanza = Sin evaluar; Nivel de criticidad = Media; Formalidad responsable = De facto; Data Owner = Director/a de Bibliotecas; Data Steward = Subdirector/a Recursos de Información y Archivos, BUC; Sistema de origen = SIPA.
- Adjuntos: 2 (no se listan).

## 2. Responsables
Por sección de la spec (según la plantilla): Intake/Spec = Coordinador; Exploración/Build/Documentación = Analista; QA = Analista QA; Gate = Coordinador. En la tarea no hay nombres nominados por sección; la tarea madre no tiene asignados.

Subtareas:
| Subtarea | Estado | Asignado | Vencimiento |
|---|---|---|---|
| Gestionar accesos a Workspace de BUC | complete | Vicente Quintero | 2026-11-25 |
| Definir y solicitar accesos a Workspace BUC (para Juanpi también) | complete | Vicente Quintero | 2026-11-11 |
| Intake | intake | Vicente Quintero | 2026-12-04 |
| Exploración Silver | intake | sin asignado | sin fecha |
| Especificación Gold | intake | sin asignado | sin fecha |
| Build | intake | sin asignado | sin fecha |
| QA DEV | intake | sin asignado | sin fecha |
| Documentación | intake | sin asignado | sin fecha |
| Gate GOBD | intake | sin asignado | sin fecha |
| QA PROD | intake | sin asignado | sin fecha |

## 3. Spec Gold resumida
La Sección 3 (Especificación Gold) está VACÍA: todos los atributos de identificación, fuentes, granularidad, llaves, campos requeridos, vocabularios, clasificación de seguridad, RLS, masking y reglas QA están en blanco o con texto de plantilla (reglas QA-01 a QA-07 genéricas, con «xxxx» y «()» sin completar).
Lo que sí hay está en Intake (Sección 1), como hipótesis a validar:
- Pregunta de negocio: qué publicaciones académicas han creado académicos/as UC registradas en SIPA, con características bibliográficas (tipo, año, idioma, autores, revista/editorial, indexación, DOI) y métricas de impacto (cuartil, factor de impacto, citaciones WOS y Scopus).
- Consumidores: Portafolio Académico, Análisis Institucional, DDA, Unidades Académicas. Prioridad: Alta.
- Granularidad hipotética: una fila por publicación y autor/a académico/a (publicación × académico/a).
- PK candidata: id de la publicación + rut_academico (dv_academico separado obligatorio); nombres a confirmar en Silver.
- Supuestos a confirmar: id único sin nulos; un id por publicación; autor identificable por RUT/DV; coautores sin RUT (externos) incluidos o no; atributos multivalor (idioma, palabras clave, revista) sin romper la granularidad.
- Seguridad/RLS dependen de poder identificar al académico por RUT/DV (pendiente de Silver).
- Sección 2 (Exploración Silver): vacía (tablas y columnas sin completar). «Exploración previa del sistema de origen existente?» = No.
- Sin pendientes marcados con ⚠️ en la descripción.

## 4. QA realizados (Sección 5 de la tarea)
- Sección 5 de la descripción: plantilla sin completar (sin resultados por regla, sin reconciliación, sin veredicto).
- Subtarea «QA DEV»: estado intake, sin asignado, sin Definition of Done visible (la subtarea no tiene descripción). No está completa.
- Revisiones de QA existen solo como comentarios (ver sección 6), sobre `gold_dev.academico.publicaciones`, sin puntajes por dimensión:
  - 2026-03-25 (Dario Saavedra Contreras): Rechazado. Comparación contra el cubo DWI: columnas 17 (DWI) vs 22 (Databricks); registros 167,038 (DWI) vs 152,930 (Databricks); faltan en Databricks autores, tipo_publicacion, ano_publicacion; tipos de dato; rut leído como float por nulos.
  - 2026-04-02: Rechazada. Fechas como string (debe ser TIMESTAMP/fecha); columna «autores» no está (existe autor_principal 1/0).
  - 2026-04-07 (Vicente Quintero): Rechazado, 3 hallazgos (lista de autores, autor_principal, tipo de fechas).
  - 2026-04-14 (Dario): «Aprobada» con observaciones: separador doble «||» en autores; publicaciones con más de un autor repetidas una sola vez; RUT nulo: 1,539,425 nulos vs 155,858 no nulos.
  - 2026-04-14 (Vicente): mejoras a incluir (filtro académicos no UC; revisar mapeo codpers a RUT; eliminar columna autor).
  - 2026-04-29 (Dario): revisión con 3 hallazgos (campo autor sigue visible; se eliminaron RUT nulos; cod_pers completamente vacío/null). Luego validación el mismo día: todas las correcciones atendidas, solicitar paso a producción.

## 5. Build, Documentación y Gate de Gobernanza
- Build (Sección 4): plantilla sin completar (sin notebook, sin resultado de ejecución, sin decisiones técnicas). Subtarea Build: intake.
- Documentación (Sección 6): plantilla sin completar; estado sin marcar; sin fecha de publicación en UC (DEV vacío); sin respuesta a «retrabajo-QA». Subtarea Documentación: intake.
- Gate de Gobernanza (Sección 7): plantilla sin completar; sin veredicto ni deuda declarada. Subtarea Gate GOBD: intake.
- Smoke test PROD (Sección 8) y Cierre: plantilla sin completar. Subtarea QA PROD: intake.
- Decisiones técnicas visibles solo en comentarios: se genera columna autor para encadenar autores (2026-04-06), opción 1 acordada; luego se pide eliminarla (2026-04-14).

## 6. Comentarios (todos, cronológico). Tarea madre: 11 comentarios; ninguno asignado ni marcado resuelto; reply_count 0 en todos. Subtareas revisadas: sin comentarios en la madre de subtareas consultadas (no se consultaron las subtareas de accesos).
Roles: Dario Saavedra Contreras = QA (rol inferido por el contenido); Vicente Quintero = Coordinador (creador de la tarea; rol inferido); VICTOR MANUEL ARANEDA SEPULVEDA = analista/Senior que construye (rol inferido).
1. 2026-03-25, Dario Saavedra Contreras (QA): revisión Rechazado; compara DWI `cubo_publicaciones_pa` vs `gold_dev.academico.publicaciones` (columnas 17 vs 22; registros 167,038 vs 152,930; columnas ausentes/mapeos; tipos de dato sugeridos; rut float por nulos; snake_case cumplido). Menciona a Victor. No asignado, sin resolver marcado.
2. 2026-04-02, Dario: validación Rechazada; fechas deben ser TIMESTAMP o fecha; falta columna «autores» (hay autor_principal 1/0 y debería salir al menos nombre completo).
3. 2026-04-06, Victor: se generó la columna autor para encadenar autores con su publicación; consulta si opción 1 (esa) o 2 (todos los nombres y RUT juntos); prefiere la 1.
4. 2026-04-06, Dario: concuerda con la opción 1.
5. 2026-04-07, Vicente (Coordinador): revisión Rechazado: incluir lista de autores en el orden de SIPA con separador estándar; incluir autor_principal (1 al primer codpers, 0 al resto); fechas TIMESTAMP o tipo estándar.
6. 2026-04-14, Dario: Revisión «Aprobada» con observaciones (separador doble «||»; publicaciones con varios autores con una sola fila; nulos en RUT: 1,539,425 vs 155,858; pregunta si realmente no se tienen esos RUT).
7. 2026-04-14, Vicente: tras revisión de Dario, falta filtro para excluir autores no UC; revisar mapeo codpers a RUT (muchos NULL); eliminar columna autor dejando solo el RUT.
8. 2026-04-28, Dario: indica que Victor atendió las revisiones; pide pasar a revisar a dev (a Dario mismo).
9. 2026-04-29, Dario: Revisión: aún se ve el campo autor que se pidió quitar; se eliminaron todos los RUT null; columna cod_pers completamente vacía. Menciona a Gonzalo C. y Victor.
10. 2026-04-29, Victor: los comentarios ya fueron atendidos.
11. 2026-04-29, Dario: Validación: se revisan las correcciones y todas fueron atendidas; solicitar paso a producción. Menciona a Victor y Gonzalo C.

## 7. Hechos de contradicción o vacío (con fuente)
- Estado de tarea = backlog y etapa del producto = Intake (campos), pero hay comentarios de QA de marzo-abril 2026 que validan `gold_dev.academico.publicaciones` y piden paso a producción (29-04-2026).
- Los comentarios mencionan la tabla `gold_dev.academico.publicaciones`; la Sección 3 no declara nombre técnico (solo «gold_dev. y gold_prod.»).
- Spec (Intake) plantea granularidad publicación × académico y PK con rut_academico; la Sección 3 de la spec está vacía; los comentarios de 2026-04-14 piden eliminar la columna autor dejando solo el RUT, y de 2026-04-07 piden incluir la lista de autores.
- Comentario 2026-04-14 (Dario): veredicto «Aprobada» con observaciones; el mismo día el Coordinador lista mejoras obligatorias; el 2026-04-29 hay una revisión con hallazgos y luego validación.
- Comentario 2026-04-29: «cod_pers completamente vacía»; el 2026-04-14 se había pedido revisar el mapeo codpers a RUT; la validación final no registra evidencia (conteos) en el texto.
- Subtareas Intake: estado intake (vencimiento 2026-12-04), mientras la tarea tiene tag «bloqueada» sin comentario que indique el bloqueo.
- Subtarea Especificación Gold y QA DEV: sin asignado ni fechas; Secciones 2 a 8 sin completar pese a QA ejecutado.
- Nivel de calidad y Nivel de gobernanza: «Sin evaluar» pese a revisiones de QA.
- Reglas QA-01 a QA-07: texto de plantilla, no hay reglas específicas con umbrales; los hallazgos de QA citados no remiten a IDs QA-xx.
- Subtareas de accesos a Workspace BUC (completadas) no tienen relación visible con las secciones de la spec.
- Notas de alcance del Intake piden «verificar en Silver si es posible identificar al académico (RUT/DV)»; los comentarios de QA reportan 1,539,425 RUT nulos antes del filtro (sin registro de la decisión sobre coautores externos en la spec).


=== FICHA: unidades_academicas ===

# Unidades Académicas (86b8tqxg5) - paquete de calidad

Fuente: lectura ClickUp (2026-12-02). Solo lectura. Roles inferidos se marcan «(rol inferido)». Se omiten los valores de ejemplo de la exploración.

## 1. Identificación
- Nombre: Unidades Académicas (en la spec: «Unidades»; en la descripción: «unidades académicas»). Id: 86b8tqxg5. Lista: «Productos base».
- Estado: spec gold. Etapa del producto (campo): Priorizado. Creada 2026-03-09; última actualización 2026-10-28. Creador: Vicente Quintero.
- Tags: ninguno. Prioridad: alta. Sin asignados en la tarea madre. Sin vencimiento.
- Tipo de producto: Tabla base (campo). Tipo de trabajo: Producto de datos. Dominio: Organización. Ciclo de trabajo: Ciclo 4. Proyecto: Migración DWI.
- Tabla Gold: `gold_dev.organizacion.unidades` y `gold_prod.organizacion.unidades` (en la spec). En otra línea de la spec se escribe `gold.organizacion.unidades`.
- Campos: Nivel de criticidad = Alta; Nivel de calidad = Sin evaluar; Nivel de gobernanza = Sin evaluar; Formalidad responsable = De facto; Data Owner = Pro Secretario/a General, SG; Data Steward = «Por definir»; Sistema de origen = BUK.

## 2. Responsables
Por sección (plantilla): Intake/Spec = Coordinador; Exploración/Build/Documentación = Analista; QA = Analista QA; Gate = Coordinador. En la spec: Data Steward del producto = «Analista QA, DCC»; Responsable técnico = vacío.

Subtareas:
| Subtarea | Estado | Asignado | Vencimiento |
|---|---|---|---|
| Intake | complete | Vicente Quintero | sin fecha |
| Exploración Silver | complete | Ignacio Marín Rojas | sin fecha |
| Especificación Gold | backlog | Vicente Quintero | 2026-12-18 (tiempo registrado: 3,5 h; tiene 3 subtareas propias, no leídas en detalle) |
| Build | backlog | sin asignado | sin fecha |
| QA DEV | backlog | sin asignado | sin fecha |
| Documentación | backlog | sin asignado | sin fecha |
| Gate GOBD | backlog | sin asignado | sin fecha |
| QA PROD | backlog | sin asignado | sin fecha |

## 3. Spec Gold resumida
Intake (Coordinador): pregunta inicial «todas las unidades académicas y contractuales»; pregunta final «todas las unidades académicas». Consumidores: Portafolio Académico, Prorrectoría. Data Owner: Director/a de Personas DPP y Pro Secretario General SG; Steward de origen: Subdirector de Planificación y Control, DPP. Notas de alcance: contener unidades académicas (tachado «y contractuales»); identificador de jerarquía (Facultad 1, Escuela 2; resto tachado); permitir filtrar solo facultades o solo escuelas e institutos; no contener campus salvo Sede Regional Villarrica; insumo: listado web de facultades, escuelas e institutos.

Exploración Silver: fuente `silver_dev.buk.organization_areas` (sin filtro, fuente principal), 1,690 registros, 15 columnas. Anomalías declaradas: unidad madre poblada incluso en depth 1; depth va de 0 a 6 (4, 5, 6 no definidos en el alcance); unidades repetidas con distintos id y depth; `unidad_administrativa` con 1,679 «NO», 7 «SI» y 4 NULL (unidades administrativas calificadas «NO»). Pregunta abierta: cómo reconocer campus (no hay columna).

Especificación (Sección 3, completa en gran parte):
- Granularidad: una fila por unidad (académica o administrativa) de la estructura organizacional UC.
- SÍ entra: unidades académicas (facultades nivel 1; escuelas e institutos nivel 2; departamentos nivel 3; otras niveles 4-6); unidades administrativas (direcciones superiores 1, direcciones 2, subdirecciones 3, áreas 4, otras 5-6); vigentes e inactivas; cobertura histórica completa. Pendientes marcados como pregunta en la spec: «¿Centros UC?», «¿Estaciones regionales?» (no con ⚠️).
- NO entra: campus; unidades e instituciones externas a la UC; carreras; programas de pregrado, magíster, doctorado.
- PK: id_unidad.
- Columnas (nombre, tipo, sensibilidad/tag): id_unidad BIGINT, nombre_unidad STRING, tipo_unidad STRING, subtipo_unidad STRING, es_interdisciplinaria STRING, id_unidad_madre BIGINT, centro_costo STRING, id_vigencia_unidad STRING, vigencia_unidad STRING, fecha_creacion_origen TIMESTAMP, fecha_actualizacion_origen TIMESTAMP, fecha_creacion TIMESTAMP, fecha_actualizacion TIMESTAMP; todas Normal / tag «normal».
- Reglas: tipo_unidad calculado desde unidad_administrativa; subtipo_unidad desde depth y tipo (niveles 1/2/3 y otros); vigencia: active a «Vigente», inactive a «No vigente»; es_interdisciplinaria 'Sí' o NULL.
- Vocabularios: tipo_unidad (2 valores); subtipo_unidad (8 valores: Facultad, Escuela o Instituto, Departamento, Dirección superior, Dirección, Subdirección, Área, Otro); vigencia_unidad; es_interdisciplinaria.
- Clasificación de seguridad: Interno («no contiene datos personales ni sensibles, pero tampoco es de interés público»). RLS: No. Column masking: no aplicar.
- Reglas QA (versión específica): QA-01 PK sin nulos `id_unidad` 100%; QA-02 completitud de columnas nombre_unidad, es_unidad_academica, tipo_unidad, nivel_jerarquico, vigencia_unidad, fecha_creacion, fecha_actualizacion 100%; QA-03 unicidad id_unidad 0 duplicados; QA-04 varianza de volumen vs Silver ≤5%; QA-05 validez nivel_jerarquico solo 1, 2 o 3 100%; QA-06 tipo_unidad sin INDEFINIDO 100%; QA-07 integridad referencial id_unidad_padre 100%; QA-08 reportar % nulos de id_peoplesoft e id_banner (no bloquea).
- La descripción contiene además una segunda tabla de reglas QA genéricas (plantilla QA-01 a QA-07, con «xxxx» y «()»).
- Documentación requerida en UC, consideraciones de acceso (restringido al equipo DDC hasta Política de Acceso a Datos vigente) y entregables esperados: declarados.

## 4. QA realizados (Sección 5)
- La descripción no tiene Sección 5 (QA DEV) de la plantilla; no hay revisiones de QA registradas. Subtarea «QA DEV»: backlog, sin asignado, sin Definition of Done visible; no está completa.

## 5. Build, Documentación y Gate
- No hay secciones de Build, Documentación ni Gate en la descripción. Subtareas Build, Documentación, Gate GOBD y QA PROD: backlog, sin asignado. Sin fecha de publicación en UC, sin veredicto ni deuda declarada.
- Declarado en comentario de 2026-07-28: el Coordinador debe cerrar la definición de data owner y data steward con la contraparte antes de documentar la tabla.

## 6. Comentarios (todos, cronológico; tarea madre: 5 comentarios + 1 respuesta en hilo). Subtareas consultadas (Especificación Gold): sin comentarios.
Roles: Vicente Quintero = Coordinador (rol inferido); Ignacio Marín Rojas = analista de exploración (asignado a la subtarea Exploración Silver).
1. 2026-07-28, Vicente Quintero (Coordinador): debe cerrar la definición de data owner y data steward con la contraparte antes de documentar la tabla en la etapa de construcción. Asignado a Vicente Quintero (por sí mismo); NO resuelto.
2. 2026-07-28, Vicente Quintero: dudas con la contraparte (data owner/steward; cómo se consideran Centros UC y Estaciones Regionales y cómo se identifican en la data), temas con ingeniería de datos (descartar error de ingesta: solo 4 valores en cost_center; 100% nulos en cod_unidad_ps; unidad_administrativa 98% «NO»), preguntas para Ignacio Marín (ids únicos vs nombres únicos; activas vs inactivas; origen de last_updated; consistencia de depth; unidades interfacultades; ids vs Sistema de Nombramientos). Incluye «Respuesta a las dudas abiertas»: no se espera columna que identifique campus; recuerda que depth 4, 5 o 6 dependen de un área de Administración de Campus. Sin asignado; sin marca de resuelto. 1 respuesta en hilo.
   - Respuesta en hilo, 2026-07-29, Ignacio Marín Rojas (analista): nombres repetidos con distintos id (ej. «Decanato»); 1305 activas y 385 inactivas (cifras en el comentario; algunas inactivas son versiones anteriores); last_updated es la fecha de llegada al catálogo silver; depth no es suficientemente consistente para identificar niveles (ejemplos de unidades con distinto depth según su padre); unidades interdisciplinarias identificables con depth 2 y padre «Unidades Interdisciplinarias» sin relación directa a las facultades padres; ids no son consistentes con el Sistema de Nombramientos Académicos.
3. 2026-07-29, Vicente Quintero: otro analista (Vicente Farías, nombrado en el comentario) explora los problemas de calidad para determinar si el error es de ingesta o del origen. Sin asignado.
4. 2026-07-29, Vicente Quintero: se confirma que los problemas de calidad vienen de origen; Vicente Quintero trabajará con el jefe de proyectos de Desarrollo Digital para determinar los problemas de la API y gatillar la corrección. Asignado a Vicente Quintero (asignado por sí mismo); RESUELTO.
5. 2026-08-05, Vicente Quintero: se modifica el alcance por la incapacidad de construir un producto de todas las unidades organizacionales (ausencia de sistema fuente); se limita a una tabla base de unidades académicas, mantenida por la DDC, con SG como Data Owner. Sin asignado.

## 7. Hechos de contradicción o vacío (con fuente)
- Comentario 2026-08-05 limita el alcance a unidades académicas con SG como Data Owner; la Sección 3 (spec) sigue describiendo «unidades académicas y administrativas», «Data Owner: Múltiples» (SG para académicas, DPP para administrativas) y reglas para unidades administrativas. El Intake aún lista DPP como data owner.
- Campo Data Steward = «Por definir»; la spec declara Steward de origen = Subdirector de Planificación y Control, DPP, Steward del producto = «Analista QA, DCC»; el comentario del 2026-07-28 (no resuelto) pide cerrar owner y steward con la contraparte.
- Campos de la spec: `nivel_jerarquico` y `es_unidad_academica` figuran en reglas QA-02/QA-05, pero no están en la lista de campos requeridos (que tiene subtipo_unidad, es_interdisciplinaria); `id_unidad_padre`, `id_peoplesoft` e `id_banner` (QA-07, QA-08) vs `id_unidad_madre` en campos; la regla de subtipo usa `nivel_jerarquico` y el origen es `depth`; vocabulario `es_interidisciplinaria` (ortografía distinta de `es_interdisciplinaria`).
- QA-05 (`nivel_jerarquico` solo 1, 2 o 3) vs la spec de subtipo_unidad, que define niveles 4, 5 y 6 («Otro» o «Área»).
- QA-06 menciona valor «INDEFINIDO» en tipo_unidad; el vocabulario controlado de tipo_unidad no incluye ese valor.
- Subtipo «Área» (vocabulario) vs «Área o Equipo» (descripción de la columna); en la regla, nivel 4 administrativo = Área y niveles 5 y 6 = Otro.
- Spec: «Cobertura histórica completa», «Unidades inactivas» incluidas; Intake: «no debe contener los campus salvo Sede Regional Villarrica»; el comentario 2026-07-28 dice que no se espera columna que identifique campus y la exploración indica que no hay columna para reconocerlos.
- Dos tablas de reglas QA en la misma descripción (una de plantilla con «xxxx», con ≤5% justificado por «perfeccionamiento» y `fuente_origen`/`fecha_inicio`, y otra específica); `fuente_origen` no aparece en las columnas requeridas.
- Dos «Sección 3 - Especificación Gold» en la descripción.
- Estado de tarea = spec gold, etapa = Priorizado; subtarea Especificación Gold = backlog (vence 2026-12-18) con 3,5 h registradas; subtarea Intake = complete.
- Subtarea Exploración Silver = complete, con preguntas abiertas (campus; cost_center con 4 valores; cod_unidad_ps 100% nulo) cuyo cierre no figura en la spec.
- Preguntas abiertas en la spec («¿Centros UC?», «¿Estaciones regionales?») sin respuesta registrada; el comentario del 28-07 las plantea sin resolver.
- Nombre del producto: «Unidades» (spec) vs «Unidades Académicas» (tarea); nombre técnico `organizacion.unidades` incluye unidades administrativas según la spec.
- Documentación requerida cita linaje «Sistema de Gestión de Personas → Bronze → Silver»; la fuente declarada es `silver.buk.organization_areas` (en la exploración `silver_dev.buk...`).
- Spec: clasificación «Interno» con tag de columnas «normal»; la sección de documentación pide tags «público, interno o confidencial según corresponda».


=== FICHA: ref_personas ===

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


=== FICHA: cargos_unipersonales_gestion ===

# Cargos unipersonales de gestión (ClickUp 86bae6bx2)

Fuente: lectura de ClickUp el 2026-12-02 (solo lectura). Sin valores de ejemplo, filas ni correos.

## 1. Identificación
- Nombre: Cargos unipersonales de gestión (nombre del producto en la spec: «Cargos Unipersonales»).
- Id: 86bae6bx2. Lista «Productos base». Creada 2026-06-12 por Vicente Quintero; última actualización 2026-12-02 00:39.
- Estado: **xplore silver**. Campo «Etapa del producto»: **Intake**.
- Tags: ninguno. Prioridad: Baja. Asignados de la tarea madre: ninguno. Fecha de vencimiento: ninguna.
- Tipo de producto: «Tabla base» (campo) / «Tabla» (texto de la Introducción). Tipo de trabajo: Producto de datos. Ciclo 5.
- Tabla Gold prevista (en la sección «Definición anterior»): `gold_dev.academico.cargos_unipersonales` y `gold_prod.academico.cargos_unipersonales`.
- Campos: Criticidad Alta; Nivel de gobernanza Sin evaluar; Nivel de calidad Sin evaluar; Formalidad responsable «De facto»; Dominio Académico; Data Owner «Pro Secretario/a General, SG»; Data Steward «Por definir»; Sistema de origen Portafolio Académico; Proyecto «Integración Portafolio Académico».

## 2. Responsables
Por sección de la spec: Introducción y Sección 1 Intake: Coordinador. Sección 2 Exploración Silver: Analista. La descripción no tiene secciones 3 a 8 con la plantilla nueva; solo la «Definición anterior» (flujo previo).

Subtareas (todas creadas 2026-12-01/02 por Vicente Quintero, todas con estado «intake», sin asignado, sin fecha de vencimiento):
| Subtarea | Estado | Asignado | Vencimiento |
|---|---|---|---|
| Intake | intake | nadie | no |
| Exploración Silver | intake | nadie | no |
| Especificación Gold | intake | nadie | no |
| Build | intake | nadie | no |
| QA DEV | intake | nadie | no |
| Documentación | intake | nadie | no |
| Gate GOBD | intake | nadie | no |
| QA PROD | intake | nadie | no |

Data Owner (tabla de la Intake): cargos con decreto: Pro Secretario/a General, SG; cargos sin decreto: «No definido formalmente» (autodeclarado por académicos). Data Steward: «Por definir» en ambos.

## 3. Contenido Intake y Exploración Silver
**Intake (completa en texto):**
- Pregunta de negocio: qué cargos unipersonales de gestión ha desempeñado cada académico UC, con qué decreto, vigencia y unidad asociada.
- Consumidor: DDA. Prioridad: Baja.
- Alcance: `activity_template_id = 89` de Portafolio Académico, solo `is_local = 0`; entra lo ingresado por el académico y por Secretaría General (columna `ingresado_por` derivada de `ownership_status`); fuera copias locales, comisiones UC y cargos externos; un registro por decreto; sin campos choice; unidad asociada es texto libre sin id, su reconciliación queda fuera de alcance; contiene RUT, acceso restringido (clasificación a definir en Spec).
- Hipótesis: granularidad = un decreto de nombramiento de un académico en un cargo; PK candidata `activity_instance_id` (compuesta con `rut_academico` si una instancia se vincula a más de un académico en `user_activity_rels`); supuestos a confirmar: una instancia = un decreto; una instancia = un académico; `ownership_status` solo 0, 1, 3; consistencia suficiente de texto libre; `fecha_termino` puede ser proyectada o nula. Campo candidato `vigencia_cargo` (BOOLEAN) a evaluar en Spec.
- «¿Exploración previa del sistema de origen existente?»: No.

**Exploración Silver (Sección 2): vacía.** Tabla de fuentes exploradas, tabla de columnas, granularidad detectada, cardinalidad relacional, anomalías y preguntas abiertas: todas sin contenido (solo la plantilla).

**Spec Gold (plantilla nueva): no existe.** Existe una «Definición anterior (flujo previo)» marcada «solo referencia histórica», con spec completa:
- Granularidad: un decreto de nombramiento; PK `activity_instance_id` (BIGINT).
- Fuentes Silver listadas (sin exploración): `activity_instances`, `activity_instance_field_values`, `activity_fields`/`fields`, `user_activity_rels`, `users`.
- Columnas: activity_instance_id, rut_academico (BIGINT), dv_academico, cargo, descripcion_cargo, facultad, instituto_o_escuela, departamento, fecha_inicio_cargo, fecha_termino_cargo, numero_decreto, ingresado_por, más cinco columnas de auditoría estándar. No incluye `vigencia_cargo`.
- Vocabulario `ingresado_por`: 0 Sistema institucional, 1 Académico, 3 Gestor de datos.
- QA: QA-01 completitud (lista de campos sin nulos), QA-02 unicidad PK, QA-03 vocabulario, QA-04 ownership_status 0/1/3 (reportar el 2), QA-05 término >= inicio, QA-06 fuente_origen fija, QA-07 varianza de volumen vs Silver <= 5%.
- Clasificación: Confidencial; tags por columna; acceso restringido al equipo DDC.

## 4. Qué falta para pasar a la etapa siguiente
- Para salir de «xplore silver» hacia «spec gold»: completar la Sección 2 (fuentes, columnas, granularidad, cardinalidad, anomalías, preguntas abiertas). Hoy está en blanco y sin analista asignado.
- Spec Gold con la plantilla nueva (identificación, fuentes, llaves, campos con clasificación de sensibilidad, vocabularios, RLS, column masking, QA): no existe; solo la definición del flujo previo.
- Data Steward por definir; Data Owner de cargos sin decreto no definido formalmente.
- Subtareas sin asignado ni fechas; todas en «intake».

## 5. Comentarios (tarea madre; las 8 subtareas no tienen comentarios)
Roles inferidos: Vicente Quintero = Coordinador (creador de la tarea); Ignacio Marín Rojas = analista que construyó; Patricio Alarcón Cozano = revisor/QA (rol inferido por el contenido; verificar). Ninguno de los comentarios tiene respuestas (reply_count 0).
1. 2026-07-02 13:50, Ignacio Marín Rojas: sube tabla a gold_dev para validación de Patricio Alarcón; `fecha_creacion_origen` y `fecha_actualizacion_origen` no están en las tablas originales; `fecha_creacion` y `fecha_actualizacion` pendientes. Sin asignar; sin resolver (no aplica).
2. 2026-07-02 21:36, Patricio Alarcón Cozano: revisión. Observaciones: rut es bigint y debería ser string; duplicados en PK, propone incorporar rut; `descripcion_cargo` y `departamento` con más de 80% de nulos, corroborar; corroborar mismatch entre `ownership_status` (silver) e `ingresado_por` (gold). Pendientes: solicitar todas las fechas; revisar término menor que inicio; consultar mínimos y máximos de `fecha_termino_cargo` como placeholders (1900-01-01 y 3000-12-31), dirigido a Vicente Quintero. Incluye link a un notebook. Sin asignar.
3. 2026-07-02 21:40, Vicente Quintero (Coordinador): responde: error suyo, el estándar del RUT es BIGINT; de acuerdo en rut como PK en muchas tablas de Portafolio pero aquí (cargos unipersonales) no tiene sentido más de un académico por registro, pide enviar casos para revisar; campos opcionales poco utilizados; pregunta cuál es el mismatch. Sin asignar.
4. 2026-07-02 22:09, Ignacio Marín Rojas: corrige observaciones. RUT queda BIGINT. 9 casos donde el mismo id apunta a 2 rut distintos; se acepta según comentario de Vicente. Mismatch: en 10 casos (13 originales, 3 eliminados por filtro) un `ownership_status` 0 pasaba a Académico por duplicados con 0 y 1; last_updated muestra al académico como fuente más reciente; decide dejar al Académico como owner en esos 10. Sin asignar.
5. 2026-07-02 22:49, Vicente Quintero: «Modifiqué ligeramente el orden de las columnas», pide atender. **Asignado a Ignacio Marín Rojas; resuelto (sí).**
6. 2026-07-03 13:40, Ignacio Marín Rojas: modificó el orden de columnas; pendiente validación de Patricio Alarcón. Sin asignar.
7. 2026-07-03 13:59, Patricio Alarcón Cozano: verifica correcciones; solo queda solicitar fechas a ingeniería e incorporar (las cuatro fechas), menciona a Victor Araneda e Ignacio Marín. Sin asignar.
8. 2026-07-13 14:22, Ignacio Marín Rojas: añade datos para `fecha_creacion_origen` y `fecha_actualizacion_origen`; `fecha_creacion` y `fecha_actualizacion` siguen pendientes; menciona a Vicente Quintero. Sin asignar.
9. 2026-07-13 20:04, Ignacio Marín Rojas: «Se solicita paso a prod». Sin asignar.

## 6. Hechos de contradicción o vacío (con fuente)
- La tarea está en estado «xplore silver» y etapa «Intake», pero los comentarios (2026-07-02 a 2026-07-13) describen una tabla ya subida a gold_dev, revisada y con paso a prod solicitado. Las subtareas fueron creadas el 2026-12-01/02, todas en «intake».
- La Sección 2 (Exploración Silver) está vacía, pese a que la tabla Gold fue construida y revisada en julio.
- No existe Spec Gold en la plantilla nueva; solo la definición del flujo previo.
- La definición anterior fija `rut_academico` BIGINT y PK solo `activity_instance_id`; la Intake admite PK compuesta si hay más de un académico por instancia; el comentario 4 reporta 9 casos donde el mismo id apunta a 2 rut distintos y «se acepta». La QA-02 de la definición anterior (sin duplicados en `activity_instance_id`) no se menciona como verificada en los comentarios.
- Comentario 2 dice que rut «debería ser string»; el comentario 3 aclara BIGINT; la definición anterior ya decía BIGINT.
- El campo candidato `vigencia_cargo` de la Intake no está en la lista de columnas de la definición anterior.
- La definición anterior lista Data Owner «No definido formalmente» y exige Data Steward asignado; el campo Data Steward dice «Por definir».
- Dos de las cuatro fechas de auditoría (`fecha_creacion`, `fecha_actualizacion`) figuran pendientes en el último comentario de estado (2026-07-13 14:22); no hay comentario posterior que lo cierre, salvo la solicitud de paso a prod 6 horas después.
- Los valores placeholder de fechas (1900-01-01, 3000-12-31) y los casos de término menor que inicio, consultados el 2026-07-02, no tienen respuesta registrada en los comentarios.
- Nivel de criticidad «Alta» con prioridad «Baja».
- Sin Data Steward ni analista asignado en la tarea madre ni en subtareas.


=== FICHA: centros_uc ===

# Centros UC (ClickUp 86bae6az1)

Fuente: lectura de ClickUp el 2026-12-02 (solo lectura). Sin valores de ejemplo, filas ni correos.

## 1. Identificación
- Nombre: Centros UC. Id: 86bae6az1. Lista «Productos base». Creada 2026-06-12 por Vicente Quintero; última actualización 2026-11-23 21:44.
- Estado: **xplore silver**. Campo «Etapa del producto»: **Intake**.
- Tags: `ready_for_pull`. Prioridad: Baja. Asignados de la tarea madre: ninguno. Vencimiento: ninguno.
- Tipo de producto: «Tabla base». Tipo de trabajo: Producto de datos. Ciclo 5. Dominio Académico.
- Tabla Gold prevista: **no declarada** (no hay sección de Spec ni nombre técnico).
- Campos: Data Owner «Pro Secretario/a General, SG»; Data Steward «Por definir»; Sistema de origen Portafolio Académico; Proyecto «Integración Portafolio Académico»; Formalidad responsable «De facto»; Nivel de gobernanza y de calidad Sin evaluar. No tiene campo de criticidad con valor.

## 2. Responsables
- Introducción y Sección 1 Intake: Coordinador. Sección 2 Exploración Silver: Analista. La descripción no tiene secciones de Spec ni siguientes.
- Subtarea única: **Exploración Silver**, estado **complete**, asignada a **Karina Oportus Ortega** (también creadora), creada 2026-11-23 20:08, cerrada/actualizada 2026-11-23 21:44, sin fecha de vencimiento.
- No hay subtareas de Intake, Spec, Build, QA, Documentación ni Gate.

## 3. Contenido Intake y Exploración Silver
**Intake:**
- Pregunta: qué académicos participan en algún centro de investigación creado por la universidad y dependiente de la Vicerrectoría de Investigación, y con qué rol.
- Consumidor: DDA. Prioridad: Baja. Data Owner: Pro Secretario/a General, SG; Steward por definir.
- Alcance: 38 centros oficiales; Secretaría General informa solo a los directores; los demás roles los informan los académicos.
- Hipótesis: granularidad = participación (académico + centro + rol); PK candidata `activity_instance_id` + `rut_academico`, alternativa centro + rut + rol; supuestos: template único, un académico puede estar en varios centros y roles, centro en texto abierto con variantes, distinción director/otros reconocible por `ownership_status`, posible superposición de filas por director + rol autodeclarado, filtros fijos `activity_template_id` e `is_local = 0`.

**Exploración Silver (completada, generada 2026-11-23, template 85, 408 registros base, 4 campos):**
- Fuentes: `silver_dev.portafolio.activity_fields` (principal, filtro template 85) más activity_instances, activity_fields_namespaces, activity_groups, activity_instance_field_values, activity_kinds, activity_templates, users, user_activity_rels (complementarias). Nota: son tablas de `silver_dev`.
- Campos perfilados: `centro_uc`, `fecha_de_inicio`, `rol_del_academico_a`, `fecha_de_termino`, todos texto libre; solo término admite nulos (72, 17,65%). Cardinalidades: centro 261, inicio 263, rol 184, término 219. (Se omiten ejemplos.)
- Granularidad detectada: una fila = una participación (académico, centro, rol, periodo). PK `activity_instance_id + rut_academico` confirmada pero el RUT sobra (cada instancia tiene exactamente un usuario). PK alternativa centro + rut + rol descartada (20 combinaciones repetidas, 57 filas; solo 1 con mismas fechas). Hipótesis de template único confirmada, 1 valor por campo.
- Cardinalidad: académico a centro 1:N (169 en 1, 57 en 2, 12 en 3, 7 en 4, 1 en 5); centro a académico 1:N muy disperso (promedio 1,5; máximo 11; 187 de 242 nombres de centro con un solo académico); par académico+centro a rol: 339 con 1 rol, 12 con 2, 1 con 3.
- Origen: 295 registros por académico (1), 108 por gestor de datos (3), ninguno con 0. Los 108 con valor 3 tienen todos rol de dirección; 61 registros del académico también dicen «director» (la distinción no es exclusiva).
- Anomalías: centro en texto libre con 261 valores (242 normalizados) contra 38 oficiales, requiere tabla de equivalencias con el catálogo de la Vicerrectoría de Investigación; entidades que no son Centros UC (ANID/Milenio, externos, otras unidades, valor genérico); roles escritos dentro del campo centro y una descripción larga de proyecto; rol en texto libre (184 valores, 170 normalizados), 3 «No informado», roles que no corresponden a un centro; superposición de origen (1 académico director registrado por ambos orígenes, 1 director de SG con otro rol autodeclarado, repeticiones de periodos sucesivos de dirección); fechas: 86 sin término, 30 con término futuro (116 vigentes), 2 inicios anteriores a 1970 (uno 1900-01-01 aparente relleno), 1 término anterior al inicio, término máximo en 2226 (aparente error de tipeo); 5 copias locales excluidas.
- Preguntas abiertas para la Spec: «no hay».

**Spec Gold:** no existe (la descripción termina en la Sección 2).

## 4. Qué falta para pasar a la etapa siguiente
- La Exploración Silver tiene contenido y subtarea completa; falta que el estado de la tarea madre avance a «spec gold» (sigue en «xplore silver», etapa «Intake»).
- Falta toda la Spec Gold (identificación, fuentes, llaves, campos, vocabularios, clasificación, RLS, QA) y sus subtareas.
- Plantilla de Exploración: las tablas «Fuentes exploradas» y los perfiles existen, pero no hay tabla de «Tipo de dato real / % nulos» en el formato de la plantilla (se pegó un perfil generado).
- Pendientes de decisión de negocio sin registrar: tabla de equivalencias de centros con el catálogo oficial (¿quién la provee?), tratamiento de entidades que no son Centros UC, tratamiento de fechas anómalas.
- Data Steward por definir.

## 5. Comentarios
No hay comentarios en la tarea madre ni en la subtarea «Exploración Silver».

## 6. Hechos de contradicción o vacío (con fuente)
- «Preguntas abiertas para la Spec: no hay», pero la sección de anomalías describe varias decisiones sin resolver (tabla de equivalencias con el catálogo, entidades fuera de alcance, fechas anómalas, superposición director/rol autodeclarado).
- La Intake dice que Secretaría General informa solo a directores; la exploración halló 61 registros ingresados por académicos que también dicen «director» y 108 de SG que son todos de dirección.
- Las fuentes exploradas están en `silver_dev.portafolio`; la tarea no menciona `silver_prod`.
- La tarea tiene el tag `ready_for_pull` pero su estado es «xplore silver», etapa «Intake», y no hay Spec.
- Los 38 centros oficiales se citan en la Intake, pero no hay catálogo adjunto ni referencia al origen del catálogo.
- El perfil indica «Registros base: 408» mientras el análisis de cardinalidad menciona 295 + 108 = 403 por origen, y 5 copias locales excluidas (408 - 5 = 403; coherente solo si los 408 incluyen las copias locales; verificar).
- Karina Oportus Ortega figura como creadora y asignada de la subtarea; la Intake indica que la exploración es del rol Analista (consistente), pero no hay asignado en la tarea madre.
- Sin comentarios que documenten revisión o aprobación de la exploración.


=== FICHA: evaluaciones_final_semestre ===

# Evaluaciones de final de semestre (ClickUp 86bae65bu)

Fuente: lectura de ClickUp el 2026-12-02 (solo lectura). Sin valores de ejemplo, filas ni correos.

## 1. Identificación
- Nombre: Evaluaciones de final de semestre. Id: 86bae65bu. Lista «Productos base». Creada 2026-06-12 por Vicente Quintero; última actualización 2026-12-02 13:25.
- Estado: **xplore silver**. Campo «Etapa del producto»: **Intake**.
- Tags: ninguno. Prioridad: **Alta**. Asignados de la tarea madre: ninguno. Vencimiento de la madre: ninguno (las subtareas sí tienen, ver abajo).
- Tipo de producto: «Tabla base» (campo) / «Tabla» (texto). Tipo de trabajo: Producto de datos. Ciclo 5. Dominio Académico.
- Tabla Gold prevista: no definida; la Spec solo tiene la plantilla («gold_dev. y gold_prod.» sin nombre).
- Campos: Data Owner «Director/a de Enseñanza e Innovación Docente, CDDOC»; Data Steward «Jefe/a Evaluación e Investigación de la Docencia, CDDOC»; Sistema de origen Watermark; Proyecto «Integración Plataforma CDDOC»; Formalidad responsable «De facto»; Nivel de gobernanza y de calidad Sin evaluar. Sin campo de criticidad con valor.

## 2. Responsables
- Introducción y Sección 1: Coordinador. Sección 2 Exploración: Analista. Sección 3 Spec: sin responsable declarado en el texto. Sección 4 Build: Analista. Sección 5 QA DEV: Analista QA. Sección 6 Documentación: Analista. Sección 7 Gate: Coordinador. Sección 8 Smoke Test PROD: Analista QA.
- Subtareas:
| Subtarea | Estado | Asignado | Vencimiento |
|---|---|---|---|
| Validar que ingesta entregó todo lo necesario para el procesamiento | complete | Vicente Quintero | 2026-12-01 |
| Intake | complete | Vicente Quintero | 2026-12-01 |
| Exploración Silver | intake | nadie | 2026-12-03 |
| Especificación Gold | intake | Vicente Quintero | 2026-12-04 |
| Build | intake | nadie | 2026-12-10 |
| QA DEV | intake | nadie | 2026-12-11 |
| Documentación | intake | nadie | 2026-12-11 |
| Gate GOBD | intake | Vicente Quintero | 2026-12-14 |
| QA PROD | intake | nadie | 2026-12-15 |
| Conceder accesos productivos a Portafolio | intake | nadie | 2026-12-15 |
- Data Owner (Intake): Director/a de Enseñanza e Innovación Docente, CDDOC; Steward de origen: Jefe/a Evaluación e Investigación de la Docencia, CDDOC.

## 3. Contenido Intake y Exploración Silver
**Intake (completa):**
- Pregunta: resultado de las evaluaciones de la docencia (Encuesta Docente y Evaluación de Cursos con Docencia Tutorial) respondidas por estudiantes al fin de cada semestre, por docente, curso y sección.
- Consumidores: Portafolio Académico, Comisiones de Calificación, Decanos. Prioridad Alta.
- Alcance: exploración Silver se hace aunque la lógica esté definida, para consignar la calidad de Silver; fuente Watermark; instrumentos ED y DT, otros fuera; tabla agregada por instrumento, curso, sección y período, con resultados por pregunta, principio orientador y dimensión, y a nivel curso, UA y UC; replica un script en R que debe reproducirse en Databricks con el mismo resultado; la asignación pregunta a principio/dimensión está codificada en el script; comentarios abiertos con cantidad y % de respuesta; académico identificado por RUT.
- Hipótesis: granularidad por instrumento, curso, sección, período (año y semestre) y académico evaluado; PK candidata instrumento + sigla + sección + año + semestre + RUT. Supuestos: una sección puede tener más de un académico; cada curso en una sola UA; Silver permite asociar respuestas a instrumento/curso/sección/período/académico; Silver trae el universo de encuestados para % de respuesta; comentarios por estudiante vinculables a su pregunta abierta, concatenados con «;».

**Exploración Silver (Sección 2): vacía** (tablas de fuentes y columnas en blanco; granularidad, cardinalidad, anomalías y preguntas abiertas sin contenido).

**Spec Gold (Sección 3): solo plantilla**, sin ningún campo completado (identificación, fuentes, granularidad, llaves, campos, vocabularios, RLS, column masking en blanco). Las reglas QA tienen marcadores sin completar (PK vacía, «xxxx») y QA-04 hace referencia a «ambas tablas Silver de origen» y a «filtrado de algunos tipos de perfeccionamiento»; QA-06 con valores vacíos; QA-07 menciona `fecha_inicio`/`fecha_termino`.
- Secciones 4 a 8 (Build, QA DEV, Documentación, Gate, Smoke Test): plantilla vacía.

## 4. Qué falta para pasar a la etapa siguiente
- Exploración Silver completa (todas las tablas, columnas, granularidad, cardinalidad, anomalías, preguntas abiertas); subtarea sin asignado, vence 2026-12-03.
- Spec Gold completa (toda la Sección 3), asignada a Vicente Quintero, vence 2026-12-04.
- Los supuestos de la Intake (RUT del académico asociado, universo de encuestados, comentarios por estudiante) están por validar en Silver.
- Esquema del script en R (asignación pregunta a principio y dimensión) no está adjunto en la tarea (adjuntos de la madre: 0).
- Build, QA, Documentación, Gate, QA PROD y accesos productivos sin asignar (salvo Gate).

## 5. Comentarios
No hay comentarios en la tarea madre ni en ninguna de las 10 subtareas.

## 6. Hechos de contradicción o vacío (con fuente)
- La regla general indica que una sección vacía se devuelve a la etapa anterior, y la Exploración Silver (Sección 2) está vacía; sin embargo, la subtarea «Especificación Gold» ya tiene asignado y fecha (2026-12-04), un día después del vencimiento de la exploración (2026-12-03), que no tiene asignado.
- La subtarea «Exploración Silver» no tiene asignado y vence 2026-12-03 (un día después de la fecha de lectura).
- La nota de alcance 1 dice que la exploración Silver se realiza igualmente para consignar la calidad, pero no hay analista responsable.
- La tarea dice tipo «Tabla» pero el alcance describe una «tabla agregada» y el campo dice «Tabla base».
- La QA-04 de la plantilla menciona «ambas tablas Silver de origen» y «tipos de perfeccionamiento», texto que no corresponde a este producto (parece arrastrado de otra plantilla); la QA-07 usa `fecha_inicio`/`fecha_termino` que no están definidas en la Intake.
- La Intake dice que el producto lleva el RUT del académico, pero la clasificación de seguridad y sensibilidad de la Spec está vacía; la plantilla de Gate pregunta por datos personales y procedimiento ARCO.
- Los consumidores incluyen Portafolio Académico, Comisiones de Calificación y Decanos, y existe la subtarea «Conceder accesos productivos a Portafolio» sin asignado; la Intake no define clasificación ni RLS.
- La Sección 6 (Documentación) cita como ejemplo de tags «steward_producto → DDC - Analista QA» y «data_owner → CDDOC», coherente con los campos de la tarea; no hay Responsable técnico asignado.
- El «Responsable técnico» y los analistas de Build, QA y Documentación no están asignados.
- Nivel de gobernanza y de calidad «Sin evaluar»; criticidad sin valor; prioridad Alta.
- Sin comentarios ni adjuntos que respalden la validación de la ingesta pese a que la subtarea «Validar que ingesta entregó todo lo necesario» está completa (cerrada 2026-12-01 con vencimiento 2026-12-01).
