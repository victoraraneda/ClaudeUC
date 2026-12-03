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
