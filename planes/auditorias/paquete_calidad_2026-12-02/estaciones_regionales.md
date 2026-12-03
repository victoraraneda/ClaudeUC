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
