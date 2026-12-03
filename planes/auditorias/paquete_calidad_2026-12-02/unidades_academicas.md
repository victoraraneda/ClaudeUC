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
