# Plan por producto: quién lo toma y qué hay que hacer

2 de diciembre de 2026 · Solo los 9 productos hechos en Visual Data Prep (VDP) · Cada persona sigue con los productos que ya estaba haciendo

## En una página

Ningún producto puede pasar hoy a producción. El dato en sí está bien (las llaves no tienen repetidos ni vacíos). Lo que falta es **cerrar el trabajo**: pruebas finales, QA después de los últimos cambios y que la tarea de ClickUp diga lo mismo que la tabla.

| Producto | Quién lo toma | Qué falta, en una frase | ¿Puede pasar a producción? |
|---|---|---|---|
| Decretos | Karina Oportus | Cerrar la incidencia de decretos que no llegan, hacer la prueba final en producción y dejar una sola clasificación. | No |
| Personas | Belén Zelada | Dar veredicto a la prueba final (hay 3.382 diferencias entre dev y prod) y poner al día la spec y el QA. | No |
| Cursos dictados UC | Ignacio Marín | Documentar y probar las columnas nuevas del 2-dic y explicar por qué prod tiene 2,4 % más filas que dev. | No |
| ref_personas | Belén Zelada | Hacer un QA formal con reglas y veredicto; ya está en producción sin esa revisión. | No (revisar lo que ya está en prod) |
| Presentación en Eventos Académicos | Ignacio Marín | Repetir el QA después del Build del 1-dic y dejar una sola definición de llave y clasificación. | No (aún no está en prod) |
| Patentes | Ignacio Marín | Cerrar el QA con evidencia actual y limpiar las 245 columnas sobrantes que hay en producción. | No |
| Contratos | Belén Zelada | Dejar una sola llave (`id_contrato`), repetir el QA y completar el cierre (Gate y documentación). | No (ya opera; hay que regularizarlo) |
| Estaciones Regionales UC | Belén Zelada | Validar los 3 roles corregidos, repetir el QA y completar el Gate. | No (aún no está en prod) |
| Proyectos (investigación, divulgación y desarrollo) | Karina Oportus | Hacer el QA formal, resolver los registros que faltan frente a DWI y poner las columnas en el orden de la spec. | No (aún no está en prod) |

Siempre participan: **Patricio Alarcón** (QA de todos), **Vicente Quintero** (decide la spec y el Gate) y **Victor Araneda** (revisión técnica; además lleva la incidencia de Decretos y la limpieza de Patentes con Ingeniería).

## Qué se deja fuera, y por qué

- **Etiquetas (tags) en Unity Catalog:** las pone Ingeniería. Aquí no hay tareas de etiquetado.
- **Protección del RUT:** la implementa Ingeniería.
- **`id_decreto` repetidos:** es normal por el origen; no se corrige.
- **Orden de columnas:** se compara con el orden de la spec de ClickUp, no con una regla general. Solo Proyectos y Estaciones no coinciden.
- **Productos sin VDP** (Publicación académica, Unidades Académicas, Cargos unipersonales, Centros UC, Evaluaciones y Creación artística): no están en este plan.

## Qué hay que hacer en cada producto

**Crear** = agregar lo que falta · **Quitar** = sacar lo que sobra · **Modificar** = cambiar lo que existe · **Realizar** = una acción o decisión.

### 1. Decretos
**Lo toma:** Karina Oportus · **QA:** Patricio Alarcón · **Decide:** Vicente Quintero

**Crear**
- Resultado de la prueba final en producción (hoy está en blanco). _(Patricio Alarcón)_
- Veredicto (aprobado o rechazado) en las 4 revisiones de QA, y una revisión nueva después de los cambios de diciembre. _(Patricio Alarcón)_
- Persona responsable del Gate y de QA PROD (hoy sin asignar). _(Vicente Quintero)_

**Quitar**
- Las reglas QA-06 y QA-25 de la spec: los comentarios dicen que ya no se usan. _(Karina Oportus)_
- La referencia a la tabla de prueba `security_prueba.decretos`. _(Karina Oportus)_

**Modificar**
- Dejar una sola clasificación en la spec (hoy dice «Interno» y «Confidencial»). _(Vicente Quintero)_
- Unificar el límite de diferencia con Silver (la spec dice 2 %, la checklist 5 %) y las cifras de filas, que cambian entre secciones. _(Karina Oportus)_

**Realizar**
- Cerrar la incidencia de decretos que no llegan a Silver (plazo del Coordinador: viernes 4 de diciembre). _(Victor Araneda)_
- Reabrir el QA DEV: se cerró en octubre, antes de los cambios de llave y de huella. _(Patricio Alarcón)_

### 2. Personas
**Lo toma:** Belén Zelada · **QA:** Patricio Alarcón · **Decide:** Vicente Quintero

**Crear**
- Veredicto de la prueba final del 25-nov y una prueba nueva con el cambio de nivel educacional. _(Patricio Alarcón)_
- Procedimiento para derechos de las personas (ARCO): hoy dice «no existe procedimiento». _(Vicente Quintero)_
- Número y dimensión a los criterios de QA, y fecha de publicación de la documentación. _(Belén Zelada)_

**Quitar**
- `plan_salud` y `fondo_pension`, si la spec sigue diciendo que no deben entrar (el Build solo quita los ids). _(Belén Zelada)_

**Modificar**
- Spec y QA: hoy la tabla **no tiene** RUT ni `id_buk` repetidos; actualizar lo que dice lo contrario. _(Belén Zelada)_
- Los criterios de QA que usan `rut` y `dv` (las columnas se llaman `rut_funcionario` y `dv_funcionario`) y el límite de 3 % o 5 %. _(Belén Zelada)_
- El estado de la tarea: dice «paso a prod» pero el Build sigue en «build» y la documentación en backlog. _(Belén Zelada)_

**Realizar**
- Contestar los 4 comentarios asignados que siguen sin respuesta. _(Belén Zelada)_

### 3. Cursos dictados UC
**Lo toma:** Ignacio Marín · **QA:** Patricio Alarcón · **Decide:** Vicente Quintero

**Crear**
- Documentar `id_curso`, `numero_academicos`, `vacantes_ocupadas` y `nombre_estudiante_supervisado` en la Sección 6. _(Ignacio Marín)_
- QA de las columnas nuevas del 2-dic, resultado de la prueba final del 4-nov y el Gate completo. _(Patricio Alarcón)_

**Quitar**
- Las tablas de prueba `academico.cursos` y `security_prueba.cursos_uc_vdp`, y el filtro AYU1 que el QA no encuentra en Silver. _(Ignacio Marín)_

**Modificar**
- Dejar una sola definición de la llave (hoy hay 4; la tabla cumple las dos primeras) y que `fuente_origen` sea solo «Banner». _(Ignacio Marín)_

**Realizar**
- Reabrir las subtareas Gate y QA PROD que figuran «completas» sin responsable ni evidencia. _(Vicente Quintero)_
- Explicar por qué prod tiene 4.818 filas más que dev (2,4 %) antes de entregar a Portafolio el 18-dic; fijar una puntualidad mínima (se aprobó con 50 y 88). _(Vicente Quintero)_

### 4. ref_personas
**Lo toma:** Belén Zelada · **QA:** Patricio Alarcón · **Decide:** Vicente Quintero

**Crear**
- Reglas de QA con límites y veredicto (hoy solo hay una validación escrita en la descripción). _(Patricio Alarcón)_
- Data Owner, clasificación del producto y Gate. _(Vicente Quintero)_

**Quitar**
- Los comentarios sobre países, que son de otro producto y anteriores a esta tarea. _(Belén Zelada)_

**Modificar**
- El estado «paso a prod» (QA DEV, pedir paso a prod y QA PROD siguen en backlog) y agregar `fuente_origen` y las fechas de origen a la tabla. _(Belén Zelada)_

**Realizar**
- Decidir qué hacer con 462.742 registros sin `id_buk`, 64.390 RUT de menos de 7 dígitos y 239 con prefijo «A». _(Belén Zelada)_

### 5. Presentación en Eventos Académicos
**Lo toma:** Ignacio Marín · **QA:** Patricio Alarcón · **Decide:** Vicente Quintero

**Crear**
- `huella_registro` en la spec: está en el Build y no en los 19 campos. _(Ignacio Marín)_
- QA formal después del Build del 1-dic, con puntajes y veredicto. _(Patricio Alarcón)_
- Data Owner y Data Steward (hoy figuran «Desgobernado»). _(Vicente Quintero)_

**Quitar**
- El tag `ready_for_pull` (la última QA real está «Rechazada») y la «Definición anterior», que contradice a la spec vigente. _(Vicente Quintero)_

**Modificar**
- Las cifras de fechas invertidas (155 y 162) y el estado de las 8 subtareas, que siguen en intake. _(Ignacio Marín)_

**Realizar**
- Explicar los 126 duplicados exactos y los 152 eventos vacíos de julio, y confirmar si hay eventos con más de un ponente. _(Ignacio Marín)_

### 6. Patentes
**Lo toma:** Ignacio Marín · **QA:** Patricio Alarcón · **Decide:** Vicente Quintero

**Crear**
- QA actual de la llave y de la diferencia con Silver (hoy la tabla no tiene llaves nulas ni repetidas) y la prueba final en producción. _(Patricio Alarcón)_
- Las columnas `unidad_academica` y `unidades_academicas_secundarias` en la documentación, y el tag de ClickUp `retrabajo-QA`. _(Ignacio Marín)_

**Quitar**
- Las 245 columnas sobrantes de producción (con aprobación y limpieza física); la tabla `academico.patente`; las fechas «2027»; el tag `bloqueada` o su explicación. _(Ignacio Marín)_

**Modificar**
- La spec («1 caso con llave nula») y el QA («4 casos»): hoy son 0. Y el estado de las subtareas QA DEV, Documentación y QA PROD. _(Vicente Quintero)_

**Realizar**
- Cerrar con la DTD si `publicada` y las patentes «No presentadas» entran o no; nombrar al Data Steward del producto. _(Vicente Quintero)_

### 7. Contratos
**Lo toma:** Belén Zelada · **QA:** Patricio Alarcón · **Decide:** Vicente Quintero

**Crear**
- QA con la llave nueva (`id_contrato` solo, que hoy es única) y la comparación con Silver en la 2ª y 3ª revisión. _(Patricio Alarcón)_
- Las fechas de origen en la documentación y un responsable para Documentación, Gate y QA PROD. _(Vicente Quintero)_

**Quitar**
- Las reglas de QA que citan columnas que no existen y el tag `mockup_pendiente`. _(Patricio Alarcón)_

**Modificar**
- Dejar una sola llave y una sola forma de contar los contratos en la spec, la documentación y el QA; el tipo de `id_contrato`; el estado «doc». _(Belén Zelada)_

**Realizar**
- Reabrir el QA DEV (se cerró en agosto); resolver los 9.873 `id_estamento` sin dato; revisar la jornada de 38,5 h; contestar los 5 comentarios pendientes. _(Belén Zelada)_

### 8. Estaciones Regionales UC
**Lo toma:** Belén Zelada · **QA:** Patricio Alarcón · **Decide:** Vicente Quintero

**Crear**
- El Gate completo, la prueba final en producción, la fecha de publicación de la documentación y el notebook de desarrollo. _(Vicente Quintero)_

**Quitar**
- El puntaje «forzado de 55 a 100» en la 2ª revisión y el filtro temporal de los 3 registros, cuando estén validados. _(Patricio Alarcón)_

**Modificar**
- El orden de las fechas de auditoría (la spec y la tabla lo tienen distinto), el estado «gobd gate» y la prioridad (Alta o Media). _(Belén Zelada)_

**Realizar**
- Validar los 3 roles corregidos por el Data Steward y repetir el QA; aclarar si la tabla de junio fue reemplazada; eliminar `estacion_regional`. _(Belén Zelada)_

### 9. Proyectos (investigación, divulgación y desarrollo)
**Lo toma:** Karina Oportus · **QA:** Patricio Alarcón · **Decide:** Vicente Quintero

**Crear**
- QA formal con puntajes y veredicto, y medir los registros que faltan frente a DWI (462, 609 y 581). _(Patricio Alarcón)_
- La columna `institucion_financiadora` (está en la spec y no en la tabla) y un Data Steward. _(Karina Oportus)_

**Quitar**
- El tag `retrabajo_qa`, o corregir la Sección 6 que dice «sin retrabajo». _(Karina Oportus)_

**Modificar**
- El orden de las columnas según la spec: `codigo_proyecto`, `pais_institucion_financiadora` y `genero_investigador_principal` están al final, después de las de auditoría. _(Karina Oportus)_
- Dejar una sola definición de `institucion_financiadora` (hoy hay tres versiones). _(Vicente Quintero)_

**Realizar**
- Decidir cómo se resuelve el bloqueo por saltos de línea (depende de Ingeniería) y mover los vencimientos del 9, 10 y 11 de dic. _(Vicente Quintero)_

## Qué le toca a cada persona

### Vicente Quintero
| Producto | Qué | Tarea | Prioridad |
|---|---|---|---|
| Decretos | Modificar | Dejar una sola clasificación en la spec (hoy dice «Interno» y «Confidencial»). | Alta |
| Cursos dictados UC | Realizar | Reabrir las subtareas Gate y QA PROD que figuran «completas» sin responsable ni evidencia. | Alta |
| Cursos dictados UC | Realizar | Explicar por qué prod tiene 4.818 filas más que dev (2,4 %) antes de entregar a Portafolio el 18-dic; fijar una puntualidad mínima (se aprobó con 50 y 88). | Alta |
| ref_personas | Crear | Data Owner, clasificación del producto y Gate. | Alta |
| Presentación en Eventos Académicos | Crear | Data Owner y Data Steward (hoy figuran «Desgobernado»). | Alta |
| Presentación en Eventos Académicos | Quitar | El tag `ready_for_pull` (la última QA real está «Rechazada») y la «Definición anterior», que contradice a la spec vigente. | Alta |
| Estaciones Regionales UC | Crear | El Gate completo, la prueba final en producción, la fecha de publicación de la documentación y el notebook de desarrollo. | Alta |
| Decretos | Crear | Persona responsable del Gate y de QA PROD (hoy sin asignar). | Media |
| Personas | Crear | Procedimiento para derechos de las personas (ARCO): hoy dice «no existe procedimiento». | Media |
| Patentes | Modificar | La spec («1 caso con llave nula») y el QA («4 casos»): hoy son 0. Y el estado de las subtareas QA DEV, Documentación y QA PROD. | Media |
| Patentes | Realizar | Cerrar con la DTD si `publicada` y las patentes «No presentadas» entran o no; nombrar al Data Steward del producto. | Media |
| Contratos | Crear | Las fechas de origen en la documentación y un responsable para Documentación, Gate y QA PROD. | Media |
| Proyectos (investigación, divulgación y desarrollo) | Modificar | Dejar una sola definición de `institucion_financiadora` (hoy hay tres versiones). | Media |
| Proyectos (investigación, divulgación y desarrollo) | Realizar | Decidir cómo se resuelve el bloqueo por saltos de línea (depende de Ingeniería) y mover los vencimientos del 9, 10 y 11 de dic. | Media |

### Patricio Alarcón
| Producto | Qué | Tarea | Prioridad |
|---|---|---|---|
| Decretos | Crear | Resultado de la prueba final en producción (hoy está en blanco). | Alta |
| Decretos | Crear | Veredicto (aprobado o rechazado) en las 4 revisiones de QA, y una revisión nueva después de los cambios de diciembre. | Alta |
| Personas | Crear | Veredicto de la prueba final del 25-nov y una prueba nueva con el cambio de nivel educacional. | Alta |
| Cursos dictados UC | Crear | QA de las columnas nuevas del 2-dic, resultado de la prueba final del 4-nov y el Gate completo. | Alta |
| ref_personas | Crear | Reglas de QA con límites y veredicto (hoy solo hay una validación escrita en la descripción). | Alta |
| Presentación en Eventos Académicos | Crear | QA formal después del Build del 1-dic, con puntajes y veredicto. | Alta |
| Patentes | Crear | QA actual de la llave y de la diferencia con Silver (hoy la tabla no tiene llaves nulas ni repetidas) y la prueba final en producción. | Alta |
| Contratos | Crear | QA con la llave nueva (`id_contrato` solo, que hoy es única) y la comparación con Silver en la 2ª y 3ª revisión. | Alta |
| Estaciones Regionales UC | Quitar | El puntaje «forzado de 55 a 100» en la 2ª revisión y el filtro temporal de los 3 registros, cuando estén validados. | Alta |
| Proyectos (investigación, divulgación y desarrollo) | Crear | QA formal con puntajes y veredicto, y medir los registros que faltan frente a DWI (462, 609 y 581). | Alta |
| Decretos | Realizar | Reabrir el QA DEV: se cerró en octubre, antes de los cambios de llave y de huella. | Media |
| Contratos | Quitar | Las reglas de QA que citan columnas que no existen y el tag `mockup_pendiente`. | Media |

### Belén Zelada
| Producto | Qué | Tarea | Prioridad |
|---|---|---|---|
| Contratos | Modificar | Dejar una sola llave y una sola forma de contar los contratos en la spec, la documentación y el QA; el tipo de `id_contrato`; el estado «doc». | Alta |
| Contratos | Realizar | Reabrir el QA DEV (se cerró en agosto); resolver los 9.873 `id_estamento` sin dato; revisar la jornada de 38,5 h; contestar los 5 comentarios pendientes. | Alta |
| Personas | Crear | Número y dimensión a los criterios de QA, y fecha de publicación de la documentación. | Media |
| Personas | Quitar | `plan_salud` y `fondo_pension`, si la spec sigue diciendo que no deben entrar (el Build solo quita los ids). | Media |
| Personas | Modificar | Spec y QA: hoy la tabla **no tiene** RUT ni `id_buk` repetidos; actualizar lo que dice lo contrario. | Media |
| Personas | Modificar | Los criterios de QA que usan `rut` y `dv` (las columnas se llaman `rut_funcionario` y `dv_funcionario`) y el límite de 3 % o 5 %. | Media |
| Personas | Modificar | El estado de la tarea: dice «paso a prod» pero el Build sigue en «build» y la documentación en backlog. | Media |
| Personas | Realizar | Contestar los 4 comentarios asignados que siguen sin respuesta. | Media |
| ref_personas | Quitar | Los comentarios sobre países, que son de otro producto y anteriores a esta tarea. | Media |
| ref_personas | Modificar | El estado «paso a prod» (QA DEV, pedir paso a prod y QA PROD siguen en backlog) y agregar `fuente_origen` y las fechas de origen a la tabla. | Media |
| ref_personas | Realizar | Decidir qué hacer con 462.742 registros sin `id_buk`, 64.390 RUT de menos de 7 dígitos y 239 con prefijo «A». | Media |
| Estaciones Regionales UC | Modificar | El orden de las fechas de auditoría (la spec y la tabla lo tienen distinto), el estado «gobd gate» y la prioridad (Alta o Media). | Media |
| Estaciones Regionales UC | Realizar | Validar los 3 roles corregidos por el Data Steward y repetir el QA; aclarar si la tabla de junio fue reemplazada; eliminar `estacion_regional`. | Media |

### Karina Oportus
| Producto | Qué | Tarea | Prioridad |
|---|---|---|---|
| Proyectos (investigación, divulgación y desarrollo) | Crear | La columna `institucion_financiadora` (está en la spec y no en la tabla) y un Data Steward. | Alta |
| Decretos | Quitar | Las reglas QA-06 y QA-25 de la spec: los comentarios dicen que ya no se usan. | Media |
| Decretos | Quitar | La referencia a la tabla de prueba `security_prueba.decretos`. | Media |
| Decretos | Modificar | Unificar el límite de diferencia con Silver (la spec dice 2 %, la checklist 5 %) y las cifras de filas, que cambian entre secciones. | Media |
| Proyectos (investigación, divulgación y desarrollo) | Quitar | El tag `retrabajo_qa`, o corregir la Sección 6 que dice «sin retrabajo». | Media |
| Proyectos (investigación, divulgación y desarrollo) | Modificar | El orden de las columnas según la spec: `codigo_proyecto`, `pais_institucion_financiadora` y `genero_investigador_principal` están al final, después de las de auditoría. | Media |

### Ignacio Marín
| Producto | Qué | Tarea | Prioridad |
|---|---|---|---|
| Cursos dictados UC | Crear | Documentar `id_curso`, `numero_academicos`, `vacantes_ocupadas` y `nombre_estudiante_supervisado` en la Sección 6. | Alta |
| Presentación en Eventos Académicos | Crear | `huella_registro` en la spec: está en el Build y no en los 19 campos. | Alta |
| Patentes | Quitar | Las 245 columnas sobrantes de producción (con aprobación y limpieza física); la tabla `academico.patente`; las fechas «2027»; el tag `bloqueada` o su explicación. | Alta |
| Cursos dictados UC | Quitar | Las tablas de prueba `academico.cursos` y `security_prueba.cursos_uc_vdp`, y el filtro AYU1 que el QA no encuentra en Silver. | Media |
| Cursos dictados UC | Modificar | Dejar una sola definición de la llave (hoy hay 4; la tabla cumple las dos primeras) y que `fuente_origen` sea solo «Banner». | Media |
| Presentación en Eventos Académicos | Modificar | Las cifras de fechas invertidas (155 y 162) y el estado de las 8 subtareas, que siguen en intake. | Media |
| Presentación en Eventos Académicos | Realizar | Explicar los 126 duplicados exactos y los 152 eventos vacíos de julio, y confirmar si hay eventos con más de un ponente. | Media |
| Patentes | Crear | Las columnas `unidad_academica` y `unidades_academicas_secundarias` en la documentación, y el tag de ClickUp `retrabajo-QA`. | Media |

### Victor Araneda
- Cerrar la incidencia de Decretos (plazo del Coordinador: viernes 4 de diciembre; depende de Ingeniería).
- Coordinar con Ingeniería la limpieza de las columnas sobrantes de Patentes en producción.
- Revisión técnica de cada producto antes de que el Coordinador cierre el Gate.

## Decisiones que hay que tomar antes

| Decisión | Quién decide |
|---|---|
| Un solo límite de diferencia con Silver (hoy hay 2 %, 3 % y 5 %) y una puntualidad mínima para aprobar | Vicente Quintero |
| Qué clasificación tiene cada producto (Decretos y Eventos tienen dos distintas) | Vicente Quintero |
| Si un producto con deudas de gobierno puede pasar al Gate | Vicente Quintero |
| Orden de las columnas de Proyectos y Estaciones: ajustar la tabla o la spec | Vicente Quintero con Karina Oportus y Belén Zelada |
| Data Owner y Data Steward de Proyectos, Eventos y ref_personas | Vicente Quintero |

**Orden sugerido:** 1 Decretos, 2 Personas, 3 Cursos, 4 ref_personas, 5 Eventos, 6 Patentes, 7 Contratos, 8 Estaciones, 9 Proyectos.
