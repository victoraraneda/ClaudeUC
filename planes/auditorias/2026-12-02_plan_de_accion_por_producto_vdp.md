# Plan de acción por producto: quién toma cada producto y qué cambios necesita

2026-12-02 · Versión corregida y acotada a los 9 productos hechos en Visual Data Prep (VDP) · Base: auditoría `2026-12-02_productos_no_cerrados_vdp` · Solo lectura en ClickUp y Databricks

Cada persona toma **los productos que venía haciendo**, según quién tiene hoy cada subtarea y cada comentario asignado en ClickUp. No se propone repartir ni mover carga. No se asignó nada en ClickUp.

Las correcciones de Victor ya están aplicadas: los `id_decreto` repetidos son normales por origen, la protección del RUT la implementa Ingeniería, y el orden de columnas se mide contra la spec de ClickUp.

## 1. Quién toma cada producto

| # | Producto | Líder (Build, spec técnica y Documentación) | QA | Decide (Spec y Gate) | Revisión técnica nivel B | Estado → sentencia |
|---|---|---|---|---|---|---|
| 1 | Decretos | Karina Oportus (Analista) | Patricio Alarcón (Analista QA) | Vicente Quintero (Coordinador) | Victor Araneda (Analista Senior) (también lidera la incidencia de datos faltantes en producción) | qa prod · bloqueada → dev: aprobar con cambios; prod: detener |
| 2 | Personas | Belén Zelada (Analista) | Patricio Alarcón (Analista QA) | Vicente Quintero (Coordinador) | Victor Araneda (Analista Senior) | paso a prod · fast_track · retrabajo_qa → dev: aprobar con cambios; prod: detener |
| 3 | Cursos dictados UC | Ignacio Marín (Analista) | Patricio Alarcón (Analista QA) | Vicente Quintero (Coordinador) | Victor Araneda (Analista Senior) | paso a prod · sin_doc · sin_protec → dev: aprobar con cambios; prod: detener |
| 4 | ref_personas | Belén Zelada (Analista) | Patricio Alarcón (Analista QA) | Vicente Quintero (Coordinador) | Victor Araneda (Analista Senior) | paso a prod · ready_for_pull → dev: detener (formalizar qa); prod: detener |
| 5 | Presentación en Eventos Académicos | Ignacio Marín (Analista) | Patricio Alarcón (Analista QA) | Vicente Quintero (Coordinador) | Victor Araneda (Analista Senior) | build · ready_for_pull → dev: detener; prod: no promover (no existe en gold_prod) |
| 6 | Patentes | Ignacio Marín (Analista) | Patricio Alarcón (Analista QA) | Vicente Quintero (Coordinador) | Victor Araneda (Analista Senior) (también la limpieza de columnas sobrantes en producción, con Ingeniería) | paso a prod · bloqueada → dev: aprobar con cambios; prod: detener |
| 7 | Contratos | Belén Zelada (Analista) | Patricio Alarcón (Analista QA) | Vicente Quintero (Coordinador) | Victor Araneda (Analista Senior) | doc · ready_for_pull · mockup_pendiente → dev: aprobar con cambios; prod: detener (regularizar) |
| 8 | Estaciones Regionales UC | Belén Zelada (Analista) | Patricio Alarcón (Analista QA) | Vicente Quintero (Coordinador) | Victor Araneda (Analista Senior) | gobd gate → dev: aprobar con cambios; prod: no promover (no existe en gold_prod) |
| 9 | Proyectos (investigación, divulgación y desarrollo) | Karina Oportus (Analista) | Patricio Alarcón (Analista QA) | Vicente Quintero (Coordinador) | Victor Araneda (Analista Senior) | build · retrabajo_qa → dev: detener; prod: no promover (no existe en gold_prod) |

## 2. Cambios por producto

**Crear** = agregar lo que falta · **Quitar** = eliminar lo que sobra o contradice · **Modificar** = cambiar lo que existe · **Realizar** = hacer una acción o decisión.

### 2.1 Decretos (86b8trvvp)
**Quién lo toma:** Karina Oportus (Analista) · **QA:** Patricio Alarcón (Analista QA) · **Decide:** Vicente Quintero (Coordinador) · **Revisión nivel B:** Victor Araneda (Analista Senior) (también lidera la incidencia de datos faltantes en producción)  
**Estado en ClickUp:** qa prod · bloqueada · **Tabla:** `academico.decretos` · **VDP:** `Productos_Refinados/Decretos` · **Sentencia:** dev aprobar con cambios, prod detener  
**Situación:** Incidencia abierta (67 casos faltantes en prod); Gate GOBD y QA PROD en backlog sin asignado; Sección 8 vacía

- **Crear:**
  - Smoke test de producción (Sección 8 vacía) con veredicto _(responsable: Patricio Alarcón; prioridad alta)_
  - Veredicto («Aprobado/Rechazado») en las 4 revisiones QA y una revisión nueva posterior al cambio de huella (`vigencia_por_fecha`) y al reproceso _(responsable: Patricio Alarcón; prioridad alta)_
  - Asignado y fecha a las subtareas Gate GOBD y QA PROD; fecha de publicación en UC en la Sección 6 _(responsable: Vicente Quintero; prioridad media)_
- **Quitar:**
  - QA-06 y QA-25 de la spec (los comentarios dicen que se eliminaron) y la referencia al destino de prueba `gold_dev.security_prueba.decretos` _(responsable: Karina Oportus; prioridad media)_
- **Modificar:**
  - Una sola clasificación en la spec («Interno» en la identificación, «Confidencial» en documentación y acceso) _(responsable: Vicente Quintero; prioridad alta)_
  - Umbral de QA-26 (2 %) frente a la checklist (5 %); la fuente declarada (una tabla Silver) frente al join real con `decrees_dn_current`; cifras distintas entre secciones (94.425, 93.423, 93.395); vocabulario «Postdoctoral»/«PostDoctoral» _(responsable: Karina Oportus; prioridad media)_
- **Realizar:**
  - Cerrar la incidencia «No llegan académicos a Silver» (venció el 1-dic; plazo del Coordinador, viernes 4; depende de Ingeniería y del contraste con la otra base) _(responsable: Victor Araneda; prioridad alta)_
  - Reabrir QA DEV (cerrada el 2-oct, antes de los cambios de PK y huella); contestar los comentarios 9 y 12 sin resolver _(responsable: Patricio Alarcón; prioridad media)_

### 2.2 Personas (86b8trwar)
**Quién lo toma:** Belén Zelada (Analista) · **QA:** Patricio Alarcón (Analista QA) · **Decide:** Vicente Quintero (Coordinador) · **Revisión nivel B:** Victor Araneda (Analista Senior)  
**Estado en ClickUp:** paso a prod · fast_track · retrabajo_qa · **Tabla:** `funcionario.personas` · **VDP:** `Productos_Refinados/personas` · **Sentencia:** dev aprobar con cambios, prod detener  
**Situación:** Smoke test del 25-nov con 3.382 diferencias sin veredicto; Build sigue en «build»; Documentación y Gate en backlog

- **Crear:**
  - Veredicto formal del smoke test del 25-nov (3.382 casos con diferencias en PROD) y un smoke test nuevo con el cambio de `id_nivel_educacional` _(responsable: Patricio Alarcón; prioridad alta)_
  - ID y dimensión DAMA a los criterios de QA (hoy sin QA-xx); tags de `id_fondo_pension` e `id_plan_salud` (sin tag); fecha de publicación en UC _(responsable: Belén Zelada; prioridad media)_
  - Documentar el procedimiento ARCO (hoy «No existe procedimiento aún») _(responsable: Vicente Quintero; prioridad media)_
- **Quitar:**
  - `plan_salud` y `fondo_pension` si se mantiene el «No entra» de la spec (el Build elimina solo los ids) _(responsable: Belén Zelada; prioridad media)_
- **Modificar:**
  - Spec, QA y comentarios que hablan de PK duplicada: **hoy `id_buk` y `rut_funcionario` son únicos y sin nulos en dev y en prod**; actualizar la spec (PK `id_buk`) y los QA 1 y 2 _(responsable: Belén Zelada; prioridad media)_
  - Criterios de QA que usan `rut`/`dv` a secas (son `rut_funcionario`/`dv_funcionario`); umbral de volumen 3 % frente a 5 %; estado «paso a prod» con Build en «build» y Documentación en backlog; el tag `fast_track` no reemplaza al QA _(responsable: Belén Zelada; prioridad media)_
- **Realizar:**
  - Contestar los 4 comentarios asignados sin resolver; completar las casillas de estado de la Sección 6 _(responsable: Belén Zelada; prioridad media)_

### 2.3 Cursos dictados UC (86b8trwy8)
**Quién lo toma:** Ignacio Marín (Analista) · **QA:** Patricio Alarcón (Analista QA) · **Decide:** Vicente Quintero (Coordinador) · **Revisión nivel B:** Victor Araneda (Analista Senior)  
**Estado en ClickUp:** paso a prod · sin_doc · sin_protec · **Tabla:** `academico.cursos_uc` · **VDP:** `Productos_Refinados/VDP - Cursos UC` · **Sentencia:** dev aprobar con cambios, prod detener  
**Situación:** Subtareas en «complete» sin asignado ni evidencia; Gate vacío; columnas nuevas del 2-dic sin QA ni documentación; producción con 2,4 % más filas que dev

- **Crear:**
  - `id_curso`, `numero_academicos`, `vacantes_ocupadas` y `nombre_estudiante_supervisado` a la documentación de la Sección 6; tags de `particularidad_curso` y `tipo_curso` _(responsable: Ignacio Marín; prioridad alta)_
  - QA de las columnas del 2-dic; veredicto del smoke test del 4-nov; Gate (Sección 7) completo _(responsable: Patricio Alarcón; prioridad alta)_
- **Quitar:**
  - Objetos paralelos `academico.cursos` y `security_prueba.cursos_uc_vdp`; el filtro AYU1 que el QA no encuentra en Silver (el Build usa `gorsdav`) _(responsable: Ignacio Marín; prioridad media)_
- **Modificar:**
  - Una sola PK (hay 4 definiciones: `id_imparticion_curso`; con `periodo_academico`+`nrc`+`rut_academico`; con `numero_academicos`; con `id_curso`; **hoy la tabla cumple las dos primeras**); `fuente_origen` (QA acepta «Banner o Migración», la spec fija «Banner») _(responsable: Ignacio Marín; prioridad media)_
- **Realizar:**
  - Reabrir las subtareas Gate y QA PROD marcadas «complete» sin asignado; fijar una puntualidad mínima bloqueante (se aprobó con 50,0 y 88,1); explicar la diferencia prod frente a dev (+4.818 filas, 2,4 %; el QA de noviembre decía 0,66 %) antes de entregar a Portafolio el 18-dic _(responsable: Vicente Quintero; prioridad alta)_

### 2.4 ref_personas (86bcty5at)
**Quién lo toma:** Belén Zelada (Analista) · **QA:** Patricio Alarcón (Analista QA) · **Decide:** Vicente Quintero (Coordinador) · **Revisión nivel B:** Victor Araneda (Analista Senior)  
**Estado en ClickUp:** paso a prod · ready_for_pull · **Tabla:** `gobernanza.ref_personas` · **VDP:** `Productos_Refinados/ref_personas` · **Sentencia:** dev detener (formalizar qa), prod detener  
**Situación:** Ya está en gold_prod con ~489 mil filas; sin reglas QA ni veredicto; QA DEV, Pedir paso a PROD y QA PROD en backlog; comentarios de otro producto (países)

- **Crear:**
  - Reglas QA-xx con umbrales y veredicto (la validación del 13-nov está en la descripción sin criterios); Data Owner, clasificación del producto y Gate _(responsable: Vicente Quintero; prioridad alta)_
- **Quitar:**
  - Los comentarios sobre países (`ref_paises`, ISO) que figuran en esta tarea y son anteriores a su creación (28-oct): pertenecen a otro producto _(responsable: Belén Zelada; prioridad media)_
- **Modificar:**
  - Estado «paso a prod» con QA DEV, Pedir paso a PROD y QA PROD en backlog; la tabla no trae `fuente_origen` ni las fechas de origen _(responsable: Belén Zelada; prioridad media)_
- **Realizar:**
  - Decidir qué pasa con los 462.742 `id_buk` nulos, los 64.390 RUT de menos de 7 dígitos y los 239 con prefijo «A» (violan «una fila por RUT»; la PK `rut` hoy es única); confirmar si el «sistema de nombramientos» del requerimiento se incorpora _(responsable: Belén Zelada; prioridad media)_

### 2.5 Presentación en Eventos Académicos (86b8u8kp0)
**Quién lo toma:** Ignacio Marín (Analista) · **QA:** Patricio Alarcón (Analista QA) · **Decide:** Vicente Quintero (Coordinador) · **Revisión nivel B:** Victor Araneda (Analista Senior)  
**Estado en ClickUp:** build · ready_for_pull · **Tabla:** `academico.eventos_academicos` · **VDP:** `Build/VDP - Eventos Academicos` · **Sentencia:** dev detener, prod no promover (no existe en gold_prod)  
**Situación:** Última QA real «Rechazada» (2-jul); la «Primera revisión» del 2-dic está vacía; 8 subtareas en intake; dos definiciones vivas (PK y clasificación)

- **Crear:**
  - `huella_registro` a la spec (está en el Build, no en los 19 campos); QA formal tras el Build del 1-dic con puntajes y veredicto; checklist DoD en QA DEV; Data Owner y Data Steward (hoy «Desgobernado») _(responsable: Ignacio Marín; prioridad alta)_
- **Quitar:**
  - El tag `ready_for_pull` (la última QA real está «Rechazada»); la «Definición anterior» (PK distinta, clasificación «Confidencial») que convive con la spec vigente _(responsable: Vicente Quintero; prioridad alta)_
- **Modificar:**
  - Cifras de fechas invertidas (155 en spec y Exploración, 162 en un comentario QA); las 8 subtareas, hoy en intake y sin asignado aunque el Build se hizo el 1-dic _(responsable: Ignacio Marín; prioridad media)_
- **Realizar:**
  - Explicar los 126 duplicados exactos y los 152 eventos vacíos de la revisión de julio (la spec no los recoge) y confirmar si hay eventos con más de un ponente _(responsable: Ignacio Marín; prioridad media)_

### 2.6 Patentes (86b8tqurj)
**Quién lo toma:** Ignacio Marín (Analista) · **QA:** Patricio Alarcón (Analista QA) · **Decide:** Vicente Quintero (Coordinador) · **Revisión nivel B:** Victor Araneda (Analista Senior) (también la limpieza de columnas sobrantes en producción, con Ingeniería)  
**Estado en ClickUp:** paso a prod · bloqueada · **Tabla:** `academico.patentes` · **VDP:** `Productos_Refinados/Patentes - VDP` · **Sentencia:** dev aprobar con cambios, prod detener  
**Situación:** 4 revisiones QA (92,4 a 98,3) pero subtarea QA DEV en intake (DoD 0/7); Gate aprobado con deudas; tag bloqueada sin causa; 245 columnas sobrantes en prod

- **Crear:**
  - Evidencia de QA-01 y QA-05 actuales (hoy: 0 PK nulas y 0 duplicados en dev y prod) y de QA-06 (reconciliación ≤5 %, sin resultado en ninguna revisión); smoke test de producción (Sección 8 vacía) _(responsable: Patricio Alarcón; prioridad alta)_
  - Las columnas `unidad_academica` y `unidades_academicas_secundarias` a la Sección 6 (documentación 21 columnas, spec 22); el tag `retrabajo-QA` (la Sección 6 declara retrabajo Sí) _(responsable: Ignacio Marín; prioridad media)_
- **Quitar:**
  - El objeto paralelo `academico.patente`; las fechas «2027» de los retrabajos 03 y 04; el tag `bloqueada` o documentar su causa; **las 245 columnas sobrantes de producción** (limpieza explícita con aprobación y purga física) _(responsable: Ignacio Marín; prioridad alta)_
- **Modificar:**
  - Spec («1 caso de PK nula») y QA («4 casos») a la realidad actual (0); el estado de las subtareas QA DEV, Documentación y QA PROD (en intake sin asignado, DoD 0/7, aunque hay 4 revisiones); el tag de `genero_inventor_principal` («Personal» con tag «normal») _(responsable: Vicente Quintero; prioridad media)_
- **Realizar:**
  - Cerrar con la DTD el punto de `publicada` y las patentes «No presentadas» (comentario asignado al Coordinador, sin resolver); nombrar al Data Steward del producto (hoy «Analista QA, DDC») _(responsable: Vicente Quintero; prioridad media)_

### 2.7 Contratos (86b8tquva)
**Quién lo toma:** Belén Zelada (Analista) · **QA:** Patricio Alarcón (Analista QA) · **Decide:** Vicente Quintero (Coordinador) · **Revisión nivel B:** Victor Araneda (Analista Senior)  
**Estado en ClickUp:** doc · ready_for_pull · mockup_pendiente · **Tabla:** `funcionario.contratos` · **VDP:** `Productos_Refinados/contratos` · **Sentencia:** dev aprobar con cambios, prod detener (regularizar)  
**Situación:** Opera en producción desde el 2-nov; Documentación, Gate y QA PROD en backlog; PK cambiada a solo id_contrato el 1-dic sin QA posterior

- **Crear:**
  - QA-03 con la nueva PK (`id_contrato` solo; **hoy es única en dev y prod**) y una revisión posterior al cambio del 1-dic; la línea de reconciliación contra Silver en la 2ª y 3ª revisión; `fecha_creacion_origen` y `fecha_actualizacion_origen` a la documentación _(responsable: Patricio Alarcón; prioridad alta)_
  - Asignado y fecha a las subtareas Documentación, Gate y QA PROD _(responsable: Vicente Quintero; prioridad media)_
- **Quitar:**
  - Reglas QA que citan columnas inexistentes (`fecha_fin_contrato_*`, `unidad_contratual`) y la que valida columnas eliminadas; el tag `mockup_pendiente` sin explicación _(responsable: Patricio Alarcón; prioridad media)_
- **Modificar:**
  - Spec, Sección 6 y QA-03 a **una sola PK y granularidad** (hoy conviven `id_contrato`, `id_contrato`+`numero_modificacion`, «última versión» y «todas las modificaciones»); tipo de `id_contrato` (STRING en llaves, BIGINT en campos); estado «doc» y tag `ready_for_pull` frente a subtareas en backlog _(responsable: Belén Zelada; prioridad alta)_
- **Realizar:**
  - Reabrir QA DEV (cerrada el 28-ago antes de la 2ª y 3ª revisión); resolver o dejar escrita la excepción de los 9.873 `id_estamento` nulos (QA-01 exige 100 %); revisar el linaje de `jornada_laboral` (38,5 h en un campo sin decimales); contestar los 5 comentarios asignados sin resolver _(responsable: Belén Zelada; prioridad alta)_

### 2.8 Estaciones Regionales UC (86b8tqvf1)
**Quién lo toma:** Belén Zelada (Analista) · **QA:** Patricio Alarcón (Analista QA) · **Decide:** Vicente Quintero (Coordinador) · **Revisión nivel B:** Victor Araneda (Analista Senior)  
**Estado en ClickUp:** gobd gate · **Tabla:** `academico.estaciones_regionales` · **VDP:** `Build/estaciones_regionales` · **Sentencia:** dev aprobar con cambios, prod no promover (no existe en gold_prod)  
**Situación:** Gate (Sección 7) vacío; Build, QA DEV, Documentación y Gate en backlog pese a 2 QA; 3 registros filtrados «momentáneamente»

- **Crear:**
  - Gate (Sección 7) completo; Sección 8; fecha de publicación en UC; el notebook de desarrollo (campo vacío); QA posterior a la corrección de los 3 registros con rol nulo _(responsable: Vicente Quintero; prioridad alta)_
- **Quitar:**
  - El puntaje «forzado de 55 a 100» en la 2ª revisión (reportar el real o documentar la excepción); el filtro «momentáneo» una vez validados los 3 registros _(responsable: Patricio Alarcón; prioridad alta)_
- **Modificar:**
  - El orden de las columnas de auditoría: la spec pone `fecha_creacion` y `fecha_actualizacion` antes de las de origen y la tabla las pone después; el estado «gobd gate» (Build, QA DEV, Documentación y Gate en backlog); la prioridad (Alta en el campo, Media en Intake) _(responsable: Belén Zelada; prioridad media)_
- **Realizar:**
  - Validar los roles corregidos por el Data Steward (comentario asignado del 1-dic, sin resolver) y decidir si se reincorporan; aclarar si la tabla de junio (228 registros, 7 columnas, `nombre_centro`) fue reemplazada por la actual (119 registros, 14 columnas); eliminar `estacion_regional` _(responsable: Belén Zelada; prioridad media)_

### 2.9 Proyectos (investigación, divulgación y desarrollo) (86b8tqqrp)
**Quién lo toma:** Karina Oportus (Analista) · **QA:** Patricio Alarcón (Analista QA) · **Decide:** Vicente Quintero (Coordinador) · **Revisión nivel B:** Victor Araneda (Analista Senior)  
**Estado en ClickUp:** build · retrabajo_qa · **Tabla:** `academico.proyectos` · **VDP:** `Build/Proyectos` · **Sentencia:** dev detener, prod no promover (no existe en gold_prod)  
**Situación:** QA formal sin hacer (la del 11-nov no tiene puntajes ni veredicto); faltan 462, 609 y 581 registros frente a DWI; la tabla no sigue el orden de columnas de la spec

- **Crear:**
  - Revisión QA formal en la Sección 5 con puntajes y veredicto (la del 11-nov no los tiene; los resultados están en un comentario del 10-nov con QA-01 y QA-11 fallando); checklist DoD en QA DEV (no existe); medición de QA-04 (diferencias de 7 % a 27 %; faltan 462, 609 y 581 registros frente a DWI) _(responsable: Patricio Alarcón; prioridad alta)_
  - `institucion_financiadora`, que la spec incluye y la tabla no tiene; Data Steward del producto (hoy «Por definir») _(responsable: Karina Oportus; prioridad alta)_
- **Quitar:**
  - El tag `retrabajo_qa` o corregir la Sección 6 (declara «retrabajo: No») _(responsable: Karina Oportus; prioridad media)_
- **Modificar:**
  - **Orden de columnas según la spec:** `codigo_proyecto` debe ir después de `rol_academico`, `pais_institucion_financiadora` después de `instrumento` y `genero_investigador_principal` antes de `fuente_origen`; hoy esas tres columnas están al final, después de las de auditoría. Ajustar la tabla (VDP) o, si el orden vigente es otro, la spec _(responsable: Karina Oportus; prioridad media)_
  - `institucion_financiadora` tiene tres definiciones (spec: solo DTD; Karina: sin cofinanciadora; Vicente: pregunta sin respuesta registrada); el alcance (la spec excluye creación artística, los comentarios de marzo a mayo la tratan) _(responsable: Vicente Quintero; prioridad media)_
- **Realizar:**
  - Decidir por escrito el bloqueo por saltos de línea (depende de Ingeniería) y re-planificar los vencimientos (QA DEV 9-dic, Documentación y Gate 10-dic, QA PROD 11-dic) _(responsable: Vicente Quintero; prioridad media)_

## 3. Qué le toca a cada persona

### Vicente Quintero (Coordinador)
_Decide la spec y el Gate de cada producto, el umbral único de reconciliación y los Data Owners y Stewards pendientes._
| Producto | Tipo | Qué hacer | Prioridad |
|---|---|---|---|
| Decretos | Modificar | Una sola clasificación en la spec («Interno» en la identificación, «Confidencial» en documentación y acceso) | Alta |
| Cursos dictados UC | Realizar | Reabrir las subtareas Gate y QA PROD marcadas «complete» sin asignado; fijar una puntualidad mínima bloqueante (se aprobó con 50,0 y 88,1); explicar la diferencia prod frente a dev (+4.818 filas, 2,4 %; el QA de noviembre decía 0,66 %) antes de entregar a Portafolio el 18-dic | Alta |
| ref_personas | Crear | Reglas QA-xx con umbrales y veredicto (la validación del 13-nov está en la descripción sin criterios); Data Owner, clasificación del producto y Gate | Alta |
| Presentación en Eventos Académicos | Quitar | El tag `ready_for_pull` (la última QA real está «Rechazada»); la «Definición anterior» (PK distinta, clasificación «Confidencial») que convive con la spec vigente | Alta |
| Estaciones Regionales UC | Crear | Gate (Sección 7) completo; Sección 8; fecha de publicación en UC; el notebook de desarrollo (campo vacío); QA posterior a la corrección de los 3 registros con rol nulo | Alta |
| Decretos | Crear | Asignado y fecha a las subtareas Gate GOBD y QA PROD; fecha de publicación en UC en la Sección 6 | Media |
| Personas | Crear | Documentar el procedimiento ARCO (hoy «No existe procedimiento aún») | Media |
| Patentes | Modificar | Spec («1 caso de PK nula») y QA («4 casos») a la realidad actual (0); el estado de las subtareas QA DEV, Documentación y QA PROD (en intake sin asignado, DoD 0/7, aunque hay 4 revisiones); el tag de `genero_inventor_principal` («Personal» con tag «normal») | Media |
| Patentes | Realizar | Cerrar con la DTD el punto de `publicada` y las patentes «No presentadas» (comentario asignado al Coordinador, sin resolver); nombrar al Data Steward del producto (hoy «Analista QA, DDC») | Media |
| Contratos | Crear | Asignado y fecha a las subtareas Documentación, Gate y QA PROD | Media |
| Proyectos (investigación, divulgación y desarrollo) | Modificar | `institucion_financiadora` tiene tres definiciones (spec: solo DTD; Karina: sin cofinanciadora; Vicente: pregunta sin respuesta registrada); el alcance (la spec excluye creación artística, los comentarios de marzo a mayo la tratan) | Media |
| Proyectos (investigación, divulgación y desarrollo) | Realizar | Decidir por escrito el bloqueo por saltos de línea (depende de Ingeniería) y re-planificar los vencimientos (QA DEV 9-dic, Documentación y Gate 10-dic, QA PROD 11-dic) | Media |

### Victor Araneda (Analista Senior)
_Además de lo que sigue, hace la revisión técnica de nivel B de cada producto antes del Gate._
| Producto | Tipo | Qué hacer | Prioridad |
|---|---|---|---|
| Decretos | Realizar | Cerrar la incidencia «No llegan académicos a Silver» (venció el 1-dic; plazo del Coordinador, viernes 4; depende de Ingeniería y del contraste con la otra base) | Alta |

### Patricio Alarcón (Analista QA)
_QA de los 9 productos; la prioridad es repetir los QA posteriores a los cambios de PK, huella y filtros._
| Producto | Tipo | Qué hacer | Prioridad |
|---|---|---|---|
| Decretos | Crear | Smoke test de producción (Sección 8 vacía) con veredicto | Alta |
| Decretos | Crear | Veredicto («Aprobado/Rechazado») en las 4 revisiones QA y una revisión nueva posterior al cambio de huella (`vigencia_por_fecha`) y al reproceso | Alta |
| Personas | Crear | Veredicto formal del smoke test del 25-nov (3.382 casos con diferencias en PROD) y un smoke test nuevo con el cambio de `id_nivel_educacional` | Alta |
| Cursos dictados UC | Crear | QA de las columnas del 2-dic; veredicto del smoke test del 4-nov; Gate (Sección 7) completo | Alta |
| Patentes | Crear | Evidencia de QA-01 y QA-05 actuales (hoy: 0 PK nulas y 0 duplicados en dev y prod) y de QA-06 (reconciliación ≤5 %, sin resultado en ninguna revisión); smoke test de producción (Sección 8 vacía) | Alta |
| Contratos | Crear | QA-03 con la nueva PK (`id_contrato` solo; **hoy es única en dev y prod**) y una revisión posterior al cambio del 1-dic; la línea de reconciliación contra Silver en la 2ª y 3ª revisión; `fecha_creacion_origen` y `fecha_actualizacion_origen` a la documentación | Alta |
| Estaciones Regionales UC | Quitar | El puntaje «forzado de 55 a 100» en la 2ª revisión (reportar el real o documentar la excepción); el filtro «momentáneo» una vez validados los 3 registros | Alta |
| Proyectos (investigación, divulgación y desarrollo) | Crear | Revisión QA formal en la Sección 5 con puntajes y veredicto (la del 11-nov no los tiene; los resultados están en un comentario del 10-nov con QA-01 y QA-11 fallando); checklist DoD en QA DEV (no existe); medición de QA-04 (diferencias de 7 % a 27 %; faltan 462, 609 y 581 registros frente a DWI) | Alta |
| Decretos | Realizar | Reabrir QA DEV (cerrada el 2-oct, antes de los cambios de PK y huella); contestar los comentarios 9 y 12 sin resolver | Media |
| Contratos | Quitar | Reglas QA que citan columnas inexistentes (`fecha_fin_contrato_*`, `unidad_contratual`) y la que valida columnas eliminadas; el tag `mockup_pendiente` sin explicación | Media |

### Belén Zelada (Analista)
| Producto | Tipo | Qué hacer | Prioridad |
|---|---|---|---|
| Contratos | Modificar | Spec, Sección 6 y QA-03 a **una sola PK y granularidad** (hoy conviven `id_contrato`, `id_contrato`+`numero_modificacion`, «última versión» y «todas las modificaciones»); tipo de `id_contrato` (STRING en llaves, BIGINT en campos); estado «doc» y tag `ready_for_pull` frente a subtareas en backlog | Alta |
| Contratos | Realizar | Reabrir QA DEV (cerrada el 28-ago antes de la 2ª y 3ª revisión); resolver o dejar escrita la excepción de los 9.873 `id_estamento` nulos (QA-01 exige 100 %); revisar el linaje de `jornada_laboral` (38,5 h en un campo sin decimales); contestar los 5 comentarios asignados sin resolver | Alta |
| Personas | Crear | ID y dimensión DAMA a los criterios de QA (hoy sin QA-xx); tags de `id_fondo_pension` e `id_plan_salud` (sin tag); fecha de publicación en UC | Media |
| Personas | Quitar | `plan_salud` y `fondo_pension` si se mantiene el «No entra» de la spec (el Build elimina solo los ids) | Media |
| Personas | Modificar | Spec, QA y comentarios que hablan de PK duplicada: **hoy `id_buk` y `rut_funcionario` son únicos y sin nulos en dev y en prod**; actualizar la spec (PK `id_buk`) y los QA 1 y 2 | Media |
| Personas | Modificar | Criterios de QA que usan `rut`/`dv` a secas (son `rut_funcionario`/`dv_funcionario`); umbral de volumen 3 % frente a 5 %; estado «paso a prod» con Build en «build» y Documentación en backlog; el tag `fast_track` no reemplaza al QA | Media |
| Personas | Realizar | Contestar los 4 comentarios asignados sin resolver; completar las casillas de estado de la Sección 6 | Media |
| ref_personas | Quitar | Los comentarios sobre países (`ref_paises`, ISO) que figuran en esta tarea y son anteriores a su creación (28-oct): pertenecen a otro producto | Media |
| ref_personas | Modificar | Estado «paso a prod» con QA DEV, Pedir paso a PROD y QA PROD en backlog; la tabla no trae `fuente_origen` ni las fechas de origen | Media |
| ref_personas | Realizar | Decidir qué pasa con los 462.742 `id_buk` nulos, los 64.390 RUT de menos de 7 dígitos y los 239 con prefijo «A» (violan «una fila por RUT»; la PK `rut` hoy es única); confirmar si el «sistema de nombramientos» del requerimiento se incorpora | Media |
| Estaciones Regionales UC | Modificar | El orden de las columnas de auditoría: la spec pone `fecha_creacion` y `fecha_actualizacion` antes de las de origen y la tabla las pone después; el estado «gobd gate» (Build, QA DEV, Documentación y Gate en backlog); la prioridad (Alta en el campo, Media en Intake) | Media |
| Estaciones Regionales UC | Realizar | Validar los roles corregidos por el Data Steward (comentario asignado del 1-dic, sin resolver) y decidir si se reincorporan; aclarar si la tabla de junio (228 registros, 7 columnas, `nombre_centro`) fue reemplazada por la actual (119 registros, 14 columnas); eliminar `estacion_regional` | Media |

### Karina Oportus (Analista)
| Producto | Tipo | Qué hacer | Prioridad |
|---|---|---|---|
| Proyectos (investigación, divulgación y desarrollo) | Crear | `institucion_financiadora`, que la spec incluye y la tabla no tiene; Data Steward del producto (hoy «Por definir») | Alta |
| Decretos | Quitar | QA-06 y QA-25 de la spec (los comentarios dicen que se eliminaron) y la referencia al destino de prueba `gold_dev.security_prueba.decretos` | Media |
| Decretos | Modificar | Umbral de QA-26 (2 %) frente a la checklist (5 %); la fuente declarada (una tabla Silver) frente al join real con `decrees_dn_current`; cifras distintas entre secciones (94.425, 93.423, 93.395); vocabulario «Postdoctoral»/«PostDoctoral» | Media |
| Proyectos (investigación, divulgación y desarrollo) | Quitar | El tag `retrabajo_qa` o corregir la Sección 6 (declara «retrabajo: No») | Media |
| Proyectos (investigación, divulgación y desarrollo) | Modificar | **Orden de columnas según la spec:** `codigo_proyecto` debe ir después de `rol_academico`, `pais_institucion_financiadora` después de `instrumento` y `genero_investigador_principal` antes de `fuente_origen`; hoy esas tres columnas están al final, después de las de auditoría. Ajustar la tabla (VDP) o, si el orden vigente es otro, la spec | Media |

### Ignacio Marín (Analista)
| Producto | Tipo | Qué hacer | Prioridad |
|---|---|---|---|
| Cursos dictados UC | Crear | `id_curso`, `numero_academicos`, `vacantes_ocupadas` y `nombre_estudiante_supervisado` a la documentación de la Sección 6; tags de `particularidad_curso` y `tipo_curso` | Alta |
| Presentación en Eventos Académicos | Crear | `huella_registro` a la spec (está en el Build, no en los 19 campos); QA formal tras el Build del 1-dic con puntajes y veredicto; checklist DoD en QA DEV; Data Owner y Data Steward (hoy «Desgobernado») | Alta |
| Patentes | Quitar | El objeto paralelo `academico.patente`; las fechas «2027» de los retrabajos 03 y 04; el tag `bloqueada` o documentar su causa; **las 245 columnas sobrantes de producción** (limpieza explícita con aprobación y purga física) | Alta |
| Cursos dictados UC | Quitar | Objetos paralelos `academico.cursos` y `security_prueba.cursos_uc_vdp`; el filtro AYU1 que el QA no encuentra en Silver (el Build usa `gorsdav`) | Media |
| Cursos dictados UC | Modificar | Una sola PK (hay 4 definiciones: `id_imparticion_curso`; con `periodo_academico`+`nrc`+`rut_academico`; con `numero_academicos`; con `id_curso`; **hoy la tabla cumple las dos primeras**); `fuente_origen` (QA acepta «Banner o Migración», la spec fija «Banner») | Media |
| Presentación en Eventos Académicos | Modificar | Cifras de fechas invertidas (155 en spec y Exploración, 162 en un comentario QA); las 8 subtareas, hoy en intake y sin asignado aunque el Build se hizo el 1-dic | Media |
| Presentación en Eventos Académicos | Realizar | Explicar los 126 duplicados exactos y los 152 eventos vacíos de la revisión de julio (la spec no los recoge) y confirmar si hay eventos con más de un ponente | Media |
| Patentes | Crear | Las columnas `unidad_academica` y `unidades_academicas_secundarias` a la Sección 6 (documentación 21 columnas, spec 22); el tag `retrabajo-QA` (la Sección 6 declara retrabajo Sí) | Media |

## 4. Decisiones que se necesitan antes de avanzar

| Decisión | Quién | Afecta a |
|---|---|---|
| Umbral único de reconciliación contra Silver (hoy 2 %, 3 % y 5 %) y puntualidad mínima aprobable | Vicente Quintero (Coordinador) | Decretos, Personas, Cursos, todos los QA |
| Clasificación definitiva del producto (Decretos: «Interno» o «Confidencial»; Eventos: dos definiciones; Contratos) | Vicente Quintero (Coordinador) | Decretos, Eventos, Contratos |
| Gate «aprobado con deudas»: si se exige cerrar las deudas de gobierno antes de producción | Vicente Quintero (Coordinador) | Patentes, Contratos, Decretos, Personas |
| Data Owner y Data Steward de Proyectos, Eventos y ref_personas | Vicente Quintero (Coordinador) | Proyectos, Eventos, ref_personas |
| Orden de columnas de Proyectos y Estaciones: ajustar la tabla (VDP) o la spec | Vicente Quintero (Coordinador) con Karina Oportus y Belén Zelada | Proyectos, Estaciones |
| Limpieza de las 245 columnas sobrantes de Patentes en producción y purga física | Victor Araneda con Ingeniería | Patentes |
| Incidencia de datos faltantes de Decretos en producción (plazo del Coordinador: viernes 4-dic) | Victor Araneda con Ingeniería | Decretos |
| Explicar la diferencia de 2,4 % entre prod y dev antes de entregar a Portafolio el 18-dic | Ignacio Marín y Patricio Alarcón | Cursos |

## 5. Orden de atención

1 Decretos · 2 Personas · 3 Cursos dictados UC · 4 ref_personas · 5 Eventos académicos · 6 Patentes · 7 Contratos · 8 Estaciones Regionales · 9 Proyectos.

## 6. Qué no se hizo

- No se asignó ni comentó nada en ClickUp: los comentarios resumen por tarea se publican solo con tu OK.
- Los 6 productos sin VDP (Publicación académica, Unidades Académicas, Cargos unipersonales, Centros UC, Evaluaciones de final de semestre y Proyectos de creación artística) quedan fuera de este plan.
