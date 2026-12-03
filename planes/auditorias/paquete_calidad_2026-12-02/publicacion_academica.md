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
