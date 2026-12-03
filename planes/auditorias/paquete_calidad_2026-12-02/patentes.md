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
