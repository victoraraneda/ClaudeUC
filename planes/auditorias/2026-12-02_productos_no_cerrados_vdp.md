# Auditoría de calidad de los productos de datos no cerrados construidos en Visual Data Prep (VDP)

2026-12-02 · Pedida por Victor Araneda · Versión 2: acotada a los productos con VDP y con las correcciones del mismo día · Consejo en modo ligero (5 auditores) + verificación del hilo principal · Solo lectura en ClickUp y Databricks; nada escrito en ninguno

Reemplaza, para este alcance, a la versión de las 15 tareas (`2026-12-02_productos_no_cerrados.*`) y a su complemento. **Es insumo para la decisión de Victor y del Coordinador; no reemplaza su revisión.**

## Qué cambió respecto de la primera versión

| Corrección de Victor | Cómo quedó aquí |
|---|---|
| El alcance son los productos hechos en VDP | Se auditan **9 de los 15**: los que tienen un notebook Designer (VDP) en el workspace. Quedan fuera Publicación académica, Unidades Académicas, Cargos unipersonales, Centros UC, Evaluaciones de final de semestre y Proyectos de creación artística (no hay VDP de ninguno; el de creación artística figura en `build` en ClickUp pero no existe el notebook) |
| Los `id_decreto` repetidos son normales por origen | Se retiró como hallazgo y como acción (los 128 códigos repetidos quedan como dato informativo, aceptado por Victor) |
| La protección del RUT la implementa Ingeniería | Se retiraron las acciones de masking, RLS y tags de `rut`/`dv` y la condición del Gate sobre eso. Siguen la clasificación contradictoria de Decretos, ARCO y Data Owner/Steward, que son definiciones de gobierno y no del RUT |
| El orden de las columnas es el que muestra la spec de ClickUp | Se compararon las 8 tablas contra el orden de su spec. **Calzan** Patentes, Contratos, Decretos, Personas, Cursos y Eventos. **No calzan** Estaciones (la auditoría va en otro orden) y **Proyectos** (revisado de nuevo, ver sección 3) |

## 0. Sentencia

Separada por ambiente. *Aprobar / aprobar con cambios / detener.* «No promover» significa que la tabla no existe en `gold_prod`.

| # | Producto | VDP | Estado en ClickUp | Dev | Prod | Estado real según la evidencia |
|---|---|---|---|---|---|---|
| 1 | Decretos | Productos_Refinados/Decretos | qa prod · bloqueada | Aprobar con cambios | Detener | Incidencia abierta (67 casos faltantes en prod); Gate GOBD y QA PROD en backlog sin asignado; Sección 8 vacía |
| 2 | Personas | Productos_Refinados/personas | paso a prod · fast_track · retrabajo_qa | Aprobar con cambios | Detener | Smoke test del 25-nov con 3.382 diferencias sin veredicto; Build sigue en «build»; Documentación y Gate en backlog |
| 3 | Cursos dictados UC | Productos_Refinados/VDP - Cursos UC | paso a prod · sin_doc · sin_protec | Aprobar con cambios | Detener | Subtareas en «complete» sin asignado ni evidencia; Gate vacío; columnas nuevas del 2-dic sin QA ni documentación; producción con 2,4 % más filas que dev |
| 4 | ref_personas | Productos_Refinados/ref_personas | paso a prod · ready_for_pull | Detener (formalizar QA) | Detener | Ya está en gold_prod con ~489 mil filas; sin reglas QA ni veredicto; QA DEV, Pedir paso a PROD y QA PROD en backlog; comentarios de otro producto (países) |
| 5 | Presentación en Eventos Académicos | Build/VDP - Eventos Academicos | build · ready_for_pull | Detener | No promover (no existe en gold_prod) | Última QA real «Rechazada» (2-jul); la «Primera revisión» del 2-dic está vacía; 8 subtareas en intake; dos definiciones vivas (PK y clasificación) |
| 6 | Patentes | Productos_Refinados/Patentes - VDP | paso a prod · bloqueada | Aprobar con cambios | Detener | 4 revisiones QA (92,4 a 98,3) pero subtarea QA DEV en intake (DoD 0/7); Gate aprobado con deudas; tag bloqueada sin causa; 245 columnas sobrantes en prod |
| 7 | Contratos | Productos_Refinados/contratos | doc · ready_for_pull · mockup_pendiente | Aprobar con cambios | Detener (regularizar) | Opera en producción desde el 2-nov; Documentación, Gate y QA PROD en backlog; PK cambiada a solo id_contrato el 1-dic sin QA posterior |
| 8 | Estaciones Regionales UC | Build/estaciones_regionales | gobd gate | Aprobar con cambios | No promover (no existe en gold_prod) | Gate (Sección 7) vacío; Build, QA DEV, Documentación y Gate en backlog pese a 2 QA; 3 registros filtrados «momentáneamente» |
| 9 | Proyectos (investigación, divulgación y desarrollo) | Build/Proyectos | build · retrabajo_qa | Detener | No promover (no existe en gold_prod) | QA formal sin hacer (la del 11-nov no tiene puntajes ni veredicto); faltan 462, 609 y 581 registros frente a DWI; la tabla no sigue el orden de columnas de la spec |

**Lectura de conjunto:** de los 9 productos hechos en VDP, **ninguno puede pasar a producción sin cambios**, pero el dato en sí está bien: las PK de las 8 tablas con spec cumplen (sin nulos ni duplicados en dev y prod). Lo que falla es el cierre del proceso: etapa de la tarea contra la realidad, QA posterior a los cambios, Gate, smoke test y coherencia entre spec, Build y documentación.

## 1. Cómo se auditó

- **Normas de QA de ClickUp:** (a) Sección 5 de la spec de cada producto (reglas QA-xx por dimensión y umbral; revisión con puntaje y veredicto); (b) checklist «Definition of Done» de la subtarea QA DEV, 7 ítems: ejecutar todas las reglas QA, documentar cada una con evidencia, reconciliar volumen contra Silver (5 %), verificar la PK, y si algo falla mover a Build con el tag `retrabajo-QA`; si todo pasa completar la Sección 5 y poner `listo-para-pull`.
- **Normas de coherencia y unicidad:** estado, etapa, tags, subtareas, secciones, comentarios y objeto real cuentan la misma historia; una sola PK y granularidad; PK sin nulos ni duplicados; un solo objeto por producto; **orden de columnas igual al de la spec de la tarea**.
- **Consejo:** cinco auditores con ángulos distintos (coherencia entre fuentes, QA y Definition of Done, unicidad y contrato, privacidad y gobernanza, operación y responsables) leyeron las fichas con todos los comentarios de cada tarea. Para esta versión se **filtraron** sus hallazgos según las correcciones de Victor; no se volvió a convocar.
- **Verificado por el hilo principal en Databricks (solo conteos y esquema, 2-dic):** unicidad y nulos de la PK declarada en `gold_dev` y `gold_prod`; existencia de cada tabla en `gold_prod`; orden de columnas contra la spec. Lo que dice una ficha y no pude contrastar queda como «por verificar».

## 2. Hallazgos transversales

| # | Sev. | Hallazgo |
|---|---|---|
| T-1 | Crítico | El estado de la tarea madre no coincide con sus subtareas ni con las secciones (Patentes, Personas, Cursos, ref_personas, Contratos, Estaciones, Decretos, Eventos). |
| T-2 | Crítico | La checklist Definition of Done de QA DEV no sirve como control: 0/7 con cuatro QA hechas (Patentes, Estaciones); 7/7 cerrada meses antes de revisiones posteriores (Contratos 28-ago, Personas 31-ago, Decretos 2-oct); inexistente (Proyectos, Eventos). |
| T-3 | Crítico | Se aprobó con reglas bloqueantes incumplidas o puntajes forzados: 9.873 `id_estamento` nulos en Contratos; puntaje «forzado de 55 a 100» en Estaciones; puntualidad de 50,0 y 88,1 en Cursos; 8,29 % frente al 3 % exigido en Personas; PK con nulos en las QA de Patentes (hoy resuelto en la tabla). |
| T-4 | Alto | Tres umbrales de reconciliación distintos (2 %, 3 % y 5 %) sin definir cuál rige. |
| T-5 | Alto | No hay QA posterior a los cambios: PK de Contratos (1-dic), huella de Decretos (1-dic), registros de Estaciones, columnas de Cursos (2-dic). |
| T-6 | Alto | Ningún QA de dev incluye una reconciliación contra `gold_prod`; solo Personas la hizo en el smoke test. |
| T-7 | Alto | La spec y la documentación quedaron atrás de la tabla: Personas y Patentes siguen hablando de PK con nulos o duplicados que la tabla ya no tiene; Contratos, Cursos y Eventos tienen PK o columnas distintas en spec, Build y documentación. |
| T-8 | Medio | Objetos paralelos o de prueba de estos productos en `gold_dev` (`patente`, `estacion_regional`, `cursos`, `security_prueba.*` como destino de Build). |
| T-9 | Medio | Tags con nombres distintos de la norma de ClickUp (`retrabajo_qa` y `ready_for_pull` frente a `retrabajo-QA` y `listo-para-pull`) y `ready_for_pull` puesto sin QA aprobada. |
| T-10 | Medio | Productos sin Data Owner o Data Steward definidos (Proyectos, Eventos, ref_personas); Gate aprobado con deudas de documentación y ARCO. |

## 3. Orden de columnas contra la spec de ClickUp (revisión pedida)

| Tabla | Orden de la spec | Tabla en `gold_dev` | Resultado |
|---|---|---|---|
| `academico.patentes` | auditoría: `fuente_origen`, `fecha_creacion`, `fecha_actualizacion`, `fecha_creacion_origen`, `fecha_actualizacion_origen` | igual | **Calza** |
| `funcionario.contratos` | `fuente_origen`, `fecha_creacion_origen`, `fecha_actualizacion_origen`, `fecha_creacion`, `fecha_actualizacion` | igual | **Calza** |
| `academico.decretos` | igual al de contratos | igual | **Calza** |
| `funcionario.personas` | igual al de contratos | igual | **Calza** |
| `academico.cursos_uc` | igual al de patentes | igual | **Calza** |
| `academico.eventos_academicos` | igual al de patentes | igual | **Calza** |
| `academico.estaciones_regionales` | `fuente_origen`, `fecha_creacion`, `fecha_actualizacion`, `fecha_creacion_origen`, `fecha_actualizacion_origen` | `fuente_origen`, `fecha_creacion_origen`, `fecha_actualizacion_origen`, `fecha_creacion`, `fecha_actualizacion` | **No calza** (solo el orden de las dos parejas de fechas; menor) |
| `academico.proyectos` | `codigo_proyecto` después de `rol_academico`; `institucion_financiadora` y `pais_institucion_financiadora` después de `instrumento`; `genero_investigador_principal` antes de `fuente_origen`; auditoría al final: `fecha_creacion`, `fecha_actualizacion`, `fecha_creacion_origen`, `fecha_actualizacion_origen` | termina en `…, equipo_gestion, fecha_creacion, fecha_actualizacion, fecha_creacion_origen, fecha_actualizacion_origen, genero_investigador_principal, codigo_proyecto, pais_institucion_financiadora`; no tiene `institucion_financiadora` | **No calza.** Tres columnas (agregadas por la definición del 2-dic) quedaron al final, después de las de auditoría, y falta `institucion_financiadora`. Si el orden que vale es otro, hay que corregir la spec |

`ref_personas` no tiene spec en la plantilla, así que no hay orden contra el cual comparar.

## 4. Productos: responsables y qué hacer

Roles: **Coordinador** = Vicente Quintero (Intake, Spec y Gate); **Analista** = Build y Documentación; **Analista QA** = Patricio Alarcón; **Analista Senior** = Victor Araneda.

### 4.1 Decretos (86b8trvvp)
**Sentencia:** dev aprobar con cambios · prod detener  
**Estado en ClickUp:** qa prod · bloqueada · **Tabla:** `academico.decretos` · **VDP:** `Productos_Refinados/Decretos`  
**Responsables:** Karina Oportus (Analista) (Build y Documentación); Patricio Alarcón (Analista QA) (QA); Vicente Quintero (Coordinador) (Gate); Victor Araneda (Analista Senior) (incidencia)

- **Agregar:**
  - Smoke test de producción (Sección 8 vacía) con veredicto _(responsable: Patricio Alarcón (Analista QA); prioridad alta)_
  - Veredicto («Aprobado/Rechazado») en las 4 revisiones QA y una revisión nueva posterior al cambio de huella (`vigencia_por_fecha`) y al reproceso _(responsable: Patricio Alarcón (Analista QA); prioridad alta)_
  - Asignado y fecha a las subtareas Gate GOBD y QA PROD; fecha de publicación en UC en la Sección 6 _(responsable: Vicente Quintero (Coordinador); prioridad media)_
- **Quitar:**
  - QA-06 y QA-25 de la spec (los comentarios dicen que se eliminaron) y la referencia al destino de prueba `gold_dev.security_prueba.decretos` _(responsable: Karina Oportus (Analista); prioridad media)_
- **Cambiar:**
  - Una sola clasificación en la spec («Interno» en la identificación, «Confidencial» en documentación y acceso) _(responsable: Vicente Quintero (Coordinador); prioridad alta)_
  - Umbral de QA-26 (2 %) frente a la checklist (5 %); la fuente declarada (una tabla Silver) frente al join real con `decrees_dn_current`; cifras distintas entre secciones (94.425, 93.423, 93.395); vocabulario «Postdoctoral»/«PostDoctoral» _(responsable: Karina Oportus (Analista); prioridad media)_
- **Hacer:**
  - Cerrar la incidencia «No llegan académicos a Silver» (venció el 1-dic; plazo del Coordinador, viernes 4; depende de Ingeniería y del contraste con la otra base) _(responsable: Victor Araneda (Analista Senior); prioridad alta)_
  - Reabrir QA DEV (cerrada el 2-oct, antes de los cambios de PK y huella); contestar los comentarios 9 y 12 sin resolver _(responsable: Patricio Alarcón (Analista QA); prioridad media)_

### 4.2 Personas (86b8trwar)
**Sentencia:** dev aprobar con cambios · prod detener  
**Estado en ClickUp:** paso a prod · fast_track · retrabajo_qa · **Tabla:** `funcionario.personas` · **VDP:** `Productos_Refinados/personas`  
**Responsables:** Belén Zelada (Analista) (Build y Documentación); Patricio Alarcón (Analista QA) (QA y QA PROD); Vicente Quintero (Coordinador) (Gate)

- **Agregar:**
  - Veredicto formal del smoke test del 25-nov (3.382 casos con diferencias en PROD) y un smoke test nuevo con el cambio de `id_nivel_educacional` _(responsable: Patricio Alarcón (Analista QA); prioridad alta)_
  - ID y dimensión DAMA a los criterios de QA (hoy sin QA-xx); tags de `id_fondo_pension` e `id_plan_salud` (sin tag); fecha de publicación en UC _(responsable: Belén Zelada (Analista); prioridad media)_
  - Documentar el procedimiento ARCO (hoy «No existe procedimiento aún») _(responsable: Vicente Quintero (Coordinador); prioridad media)_
- **Quitar:**
  - `plan_salud` y `fondo_pension` si se mantiene el «No entra» de la spec (el Build elimina solo los ids) _(responsable: Belén Zelada (Analista); prioridad media)_
- **Cambiar:**
  - Spec, QA y comentarios que hablan de PK duplicada: **hoy `id_buk` y `rut_funcionario` son únicos y sin nulos en dev y en prod**; actualizar la spec (PK `id_buk`) y los QA 1 y 2 _(responsable: Belén Zelada (Analista); prioridad media)_
  - Criterios de QA que usan `rut`/`dv` a secas (son `rut_funcionario`/`dv_funcionario`); umbral de volumen 3 % frente a 5 %; estado «paso a prod» con Build en «build» y Documentación en backlog; el tag `fast_track` no reemplaza al QA _(responsable: Belén Zelada (Analista); prioridad media)_
- **Hacer:**
  - Contestar los 4 comentarios asignados sin resolver; completar las casillas de estado de la Sección 6 _(responsable: Belén Zelada (Analista); prioridad media)_

### 4.3 Cursos dictados UC (86b8trwy8)
**Sentencia:** dev aprobar con cambios · prod detener  
**Estado en ClickUp:** paso a prod · sin_doc · sin_protec · **Tabla:** `academico.cursos_uc` · **VDP:** `Productos_Refinados/VDP - Cursos UC`  
**Responsables:** Ignacio Marín (Analista) (Build y columnas nuevas); Patricio Alarcón (Analista QA) (QA); Vicente Quintero (Coordinador) (Gate y entrega a Portafolio)

- **Agregar:**
  - `id_curso`, `numero_academicos`, `vacantes_ocupadas` y `nombre_estudiante_supervisado` a la documentación de la Sección 6; tags de `particularidad_curso` y `tipo_curso` _(responsable: Ignacio Marín (Analista); prioridad alta)_
  - QA de las columnas del 2-dic; veredicto del smoke test del 4-nov; Gate (Sección 7) completo _(responsable: Patricio Alarcón (Analista QA); prioridad alta)_
- **Quitar:**
  - Objetos paralelos `academico.cursos` y `security_prueba.cursos_uc_vdp`; el filtro AYU1 que el QA no encuentra en Silver (el Build usa `gorsdav`) _(responsable: Ignacio Marín (Analista); prioridad media)_
- **Cambiar:**
  - Una sola PK (hay 4 definiciones: `id_imparticion_curso`; con `periodo_academico`+`nrc`+`rut_academico`; con `numero_academicos`; con `id_curso`; **hoy la tabla cumple las dos primeras**); `fuente_origen` (QA acepta «Banner o Migración», la spec fija «Banner») _(responsable: Ignacio Marín (Analista); prioridad media)_
- **Hacer:**
  - Reabrir las subtareas Gate y QA PROD marcadas «complete» sin asignado; fijar una puntualidad mínima bloqueante (se aprobó con 50,0 y 88,1); explicar la diferencia prod frente a dev (+4.818 filas, 2,4 %; el QA de noviembre decía 0,66 %) antes de entregar a Portafolio el 18-dic _(responsable: Vicente Quintero (Coordinador); prioridad alta)_

### 4.4 ref_personas (86bcty5at)
**Sentencia:** dev detener (formalizar qa) · prod detener  
**Estado en ClickUp:** paso a prod · ready_for_pull · **Tabla:** `gobernanza.ref_personas` · **VDP:** `Productos_Refinados/ref_personas`  
**Responsables:** Belén Zelada (Analista) (Desarrollo); Patricio Alarcón (Analista QA) (QA); Vicente Quintero (Coordinador) (Gate y clasificación)

- **Agregar:**
  - Reglas QA-xx con umbrales y veredicto (la validación del 13-nov está en la descripción sin criterios); Data Owner, clasificación del producto y Gate _(responsable: Vicente Quintero (Coordinador); prioridad alta)_
- **Quitar:**
  - Los comentarios sobre países (`ref_paises`, ISO) que figuran en esta tarea y son anteriores a su creación (28-oct): pertenecen a otro producto _(responsable: Belén Zelada (Analista); prioridad media)_
- **Cambiar:**
  - Estado «paso a prod» con QA DEV, Pedir paso a PROD y QA PROD en backlog; la tabla no trae `fuente_origen` ni las fechas de origen _(responsable: Belén Zelada (Analista); prioridad media)_
- **Hacer:**
  - Decidir qué pasa con los 462.742 `id_buk` nulos, los 64.390 RUT de menos de 7 dígitos y los 239 con prefijo «A» (violan «una fila por RUT»; la PK `rut` hoy es única); confirmar si el «sistema de nombramientos» del requerimiento se incorpora _(responsable: Belén Zelada (Analista); prioridad media)_

### 4.5 Presentación en Eventos Académicos (86b8u8kp0)
**Sentencia:** dev detener · prod no promover (no existe en gold_prod)  
**Estado en ClickUp:** build · ready_for_pull · **Tabla:** `academico.eventos_academicos` · **VDP:** `Build/VDP - Eventos Academicos`  
**Responsables:** Ignacio Marín (Analista) (Build); Patricio Alarcón (Analista QA) (QA); Vicente Quintero (Coordinador) (Spec, Gate, Data Owner)

- **Agregar:**
  - `huella_registro` a la spec (está en el Build, no en los 19 campos); QA formal tras el Build del 1-dic con puntajes y veredicto; checklist DoD en QA DEV; Data Owner y Data Steward (hoy «Desgobernado») _(responsable: Ignacio Marín (Analista); prioridad alta)_
- **Quitar:**
  - El tag `ready_for_pull` (la última QA real está «Rechazada»); la «Definición anterior» (PK distinta, clasificación «Confidencial») que convive con la spec vigente _(responsable: Vicente Quintero (Coordinador); prioridad alta)_
- **Cambiar:**
  - Cifras de fechas invertidas (155 en spec y Exploración, 162 en un comentario QA); las 8 subtareas, hoy en intake y sin asignado aunque el Build se hizo el 1-dic _(responsable: Ignacio Marín (Analista); prioridad media)_
- **Hacer:**
  - Explicar los 126 duplicados exactos y los 152 eventos vacíos de la revisión de julio (la spec no los recoge) y confirmar si hay eventos con más de un ponente _(responsable: Ignacio Marín (Analista); prioridad media)_

### 4.6 Patentes (86b8tqurj)
**Sentencia:** dev aprobar con cambios · prod detener  
**Estado en ClickUp:** paso a prod · bloqueada · **Tabla:** `academico.patentes` · **VDP:** `Productos_Refinados/Patentes - VDP`  
**Responsables:** Ignacio Marín (Analista) (Build y Documentación); Patricio Alarcón (Analista QA) (QA); Vicente Quintero (Coordinador) (Gate y Data Owner)

- **Agregar:**
  - Evidencia de QA-01 y QA-05 actuales (hoy: 0 PK nulas y 0 duplicados en dev y prod) y de QA-06 (reconciliación ≤5 %, sin resultado en ninguna revisión); smoke test de producción (Sección 8 vacía) _(responsable: Patricio Alarcón (Analista QA); prioridad alta)_
  - Las columnas `unidad_academica` y `unidades_academicas_secundarias` a la Sección 6 (documentación 21 columnas, spec 22); el tag `retrabajo-QA` (la Sección 6 declara retrabajo Sí) _(responsable: Ignacio Marín (Analista); prioridad media)_
- **Quitar:**
  - El objeto paralelo `academico.patente`; las fechas «2027» de los retrabajos 03 y 04; el tag `bloqueada` o documentar su causa; **las 245 columnas sobrantes de producción** (limpieza explícita con aprobación y purga física) _(responsable: Ignacio Marín (Analista); prioridad alta)_
- **Cambiar:**
  - Spec («1 caso de PK nula») y QA («4 casos») a la realidad actual (0); el estado de las subtareas QA DEV, Documentación y QA PROD (en intake sin asignado, DoD 0/7, aunque hay 4 revisiones); el tag de `genero_inventor_principal` («Personal» con tag «normal») _(responsable: Vicente Quintero (Coordinador); prioridad media)_
- **Hacer:**
  - Cerrar con la DTD el punto de `publicada` y las patentes «No presentadas» (comentario asignado al Coordinador, sin resolver); nombrar al Data Steward del producto (hoy «Analista QA, DDC») _(responsable: Vicente Quintero (Coordinador); prioridad media)_

### 4.7 Contratos (86b8tquva)
**Sentencia:** dev aprobar con cambios · prod detener (regularizar)  
**Estado en ClickUp:** doc · ready_for_pull · mockup_pendiente · **Tabla:** `funcionario.contratos` · **VDP:** `Productos_Refinados/contratos`  
**Responsables:** Belén Zelada (Analista) (Build, Spec y Documentación); Patricio Alarcón (Analista QA) (QA); Vicente Quintero (Coordinador) (Gate)

- **Agregar:**
  - QA-03 con la nueva PK (`id_contrato` solo; **hoy es única en dev y prod**) y una revisión posterior al cambio del 1-dic; la línea de reconciliación contra Silver en la 2ª y 3ª revisión; `fecha_creacion_origen` y `fecha_actualizacion_origen` a la documentación _(responsable: Patricio Alarcón (Analista QA); prioridad alta)_
  - Asignado y fecha a las subtareas Documentación, Gate y QA PROD _(responsable: Vicente Quintero (Coordinador); prioridad media)_
- **Quitar:**
  - Reglas QA que citan columnas inexistentes (`fecha_fin_contrato_*`, `unidad_contratual`) y la que valida columnas eliminadas; el tag `mockup_pendiente` sin explicación _(responsable: Patricio Alarcón (Analista QA); prioridad media)_
- **Cambiar:**
  - Spec, Sección 6 y QA-03 a **una sola PK y granularidad** (hoy conviven `id_contrato`, `id_contrato`+`numero_modificacion`, «última versión» y «todas las modificaciones»); tipo de `id_contrato` (STRING en llaves, BIGINT en campos); estado «doc» y tag `ready_for_pull` frente a subtareas en backlog _(responsable: Belén Zelada (Analista); prioridad alta)_
- **Hacer:**
  - Reabrir QA DEV (cerrada el 28-ago antes de la 2ª y 3ª revisión); resolver o dejar escrita la excepción de los 9.873 `id_estamento` nulos (QA-01 exige 100 %); revisar el linaje de `jornada_laboral` (38,5 h en un campo sin decimales); contestar los 5 comentarios asignados sin resolver _(responsable: Belén Zelada (Analista); prioridad alta)_

### 4.8 Estaciones Regionales UC (86b8tqvf1)
**Sentencia:** dev aprobar con cambios · prod no promover (no existe en gold_prod)  
**Estado en ClickUp:** gobd gate · **Tabla:** `academico.estaciones_regionales` · **VDP:** `Build/estaciones_regionales`  
**Responsables:** Belén Zelada (Analista) (validación de roles); Patricio Alarcón (Analista QA) (QA); Vicente Quintero (Coordinador) (Gate)

- **Agregar:**
  - Gate (Sección 7) completo; Sección 8; fecha de publicación en UC; el notebook de desarrollo (campo vacío); QA posterior a la corrección de los 3 registros con rol nulo _(responsable: Vicente Quintero (Coordinador); prioridad alta)_
- **Quitar:**
  - El puntaje «forzado de 55 a 100» en la 2ª revisión (reportar el real o documentar la excepción); el filtro «momentáneo» una vez validados los 3 registros _(responsable: Patricio Alarcón (Analista QA); prioridad alta)_
- **Cambiar:**
  - El orden de las columnas de auditoría: la spec pone `fecha_creacion` y `fecha_actualizacion` antes de las de origen y la tabla las pone después; el estado «gobd gate» (Build, QA DEV, Documentación y Gate en backlog); la prioridad (Alta en el campo, Media en Intake) _(responsable: Belén Zelada (Analista); prioridad media)_
- **Hacer:**
  - Validar los roles corregidos por el Data Steward (comentario asignado del 1-dic, sin resolver) y decidir si se reincorporan; aclarar si la tabla de junio (228 registros, 7 columnas, `nombre_centro`) fue reemplazada por la actual (119 registros, 14 columnas); eliminar `estacion_regional` _(responsable: Belén Zelada (Analista); prioridad media)_

### 4.9 Proyectos (investigación, divulgación y desarrollo) (86b8tqqrp)
**Sentencia:** dev detener · prod no promover (no existe en gold_prod)  
**Estado en ClickUp:** build · retrabajo_qa · **Tabla:** `academico.proyectos` · **VDP:** `Build/Proyectos`  
**Responsables:** Karina Oportus (Analista) (Build y Documentación); Patricio Alarcón (Analista QA) (QA DEV 9-dic y QA PROD 11-dic); Vicente Quintero (Coordinador) (Spec y Gate)

- **Agregar:**
  - Revisión QA formal en la Sección 5 con puntajes y veredicto (la del 11-nov no los tiene; los resultados están en un comentario del 10-nov con QA-01 y QA-11 fallando); checklist DoD en QA DEV (no existe); medición de QA-04 (diferencias de 7 % a 27 %; faltan 462, 609 y 581 registros frente a DWI) _(responsable: Patricio Alarcón (Analista QA); prioridad alta)_
  - `institucion_financiadora`, que la spec incluye y la tabla no tiene; Data Steward del producto (hoy «Por definir») _(responsable: Karina Oportus (Analista); prioridad alta)_
- **Quitar:**
  - El tag `retrabajo_qa` o corregir la Sección 6 (declara «retrabajo: No») _(responsable: Karina Oportus (Analista); prioridad media)_
- **Cambiar:**
  - **Orden de columnas según la spec:** `codigo_proyecto` debe ir después de `rol_academico`, `pais_institucion_financiadora` después de `instrumento` y `genero_investigador_principal` antes de `fuente_origen`; hoy esas tres columnas están al final, después de las de auditoría. Ajustar la tabla (VDP) o, si el orden vigente es otro, la spec _(responsable: Karina Oportus (Analista); prioridad media)_
  - `institucion_financiadora` tiene tres definiciones (spec: solo DTD; Karina: sin cofinanciadora; Vicente: pregunta sin respuesta registrada); el alcance (la spec excluye creación artística, los comentarios de marzo a mayo la tratan) _(responsable: Vicente Quintero (Coordinador); prioridad media)_
- **Hacer:**
  - Decidir por escrito el bloqueo por saltos de línea (depende de Ingeniería) y re-planificar los vencimientos (QA DEV 9-dic, Documentación y Gate 10-dic, QA PROD 11-dic) _(responsable: Vicente Quintero (Coordinador); prioridad media)_

## 5. Verificación de PK y existencia en producción (2-dic, solo conteos)

| Tabla | PK declarada | `gold_dev` | `gold_prod` |
|---|---|---|---|
| `academico.patentes` | `id_patente`+`rut_academico` | 3.336 filas, sin nulos ni duplicados | 3.332 filas, igual |
| `funcionario.contratos` | `id_contrato` | 120.771, único | 120.768, único |
| `academico.estaciones_regionales` | `id_estacion_regional`+`rut_academico`+`rol_academico` | 119, sin nulos ni duplicados | no existe |
| `academico.decretos` | `id_decreto`+`rut_academico`+`id_unidad_academica` | 95.131, sin nulos ni duplicados | 95.131, igual |
| `funcionario.personas` | `id_buk` | 26.243, único; `rut_funcionario` también único | 26.241, igual |
| `academico.cursos_uc` | `id_imparticion_curso` | 196.811, único | 201.629, único (+4.818, 2,4 %) |
| `academico.proyectos` | `id_proyecto_origen`+`rut_academico`+`rol_academico` | 48.121, sin nulos ni duplicados | no existe |
| `academico.eventos_academicos` | `id_evento`+`rut_academico` | 46.345, sin nulos ni duplicados | no existe |
| `gobernanza.ref_personas` | `rut` | 488.945, único y sin nulos | 489.302, igual |

## 6. Condiciones para pasar de ambiente

- **B-1.** Una definición escrita y única de PK y granularidad en spec, Build, QA y documentación (la tabla ya cumple en casi todos).
- **B-2.** QA posterior al último cambio, con la checklist Definition of Done completa y con evidencia; ningún puntaje «forzado».
- **B-3.** Un solo umbral de reconciliación contra Silver, definido por el Coordinador, y una reconciliación `gold_dev` frente a `gold_prod` cuando el producto ya existe en producción.
- **B-4.** Gate de gobernanza completo en lo que es de gobierno: clasificación única, Data Owner y Data Steward nombrados y procedimiento ARCO si corresponde. (La protección técnica del RUT la implementa Ingeniería y no se exige aquí.)
- **B-5.** Un solo objeto Gold por producto: retirar paralelos y `security_prueba` como destino de Build.
- **B-6.** Estado, etapa, tags y subtareas de la tarea madre iguales a la realidad; ninguna subtarea «complete» sin asignado ni evidencia; comentarios asignados resueltos.
- **B-7.** Smoke test de producción con veredicto (Sección 8) y orden de columnas igual al de la spec.

## 7. Reparos, sugerencias y advertencias

**Reparos**
- Aprobar con reglas bloqueantes incumplidas o puntajes forzados (Contratos, Estaciones, Cursos, Personas).
- Cerrar subtareas de QA y de Gate sin revisión posterior o sin asignado (Contratos, Personas, Decretos, Cursos).
- Poner tags de avance (`ready_for_pull`, `fast_track`) sin QA aprobada ni Gate.
- Responder en comentarios sin llevarlo a la spec ni a las secciones (Contratos: PK; Proyectos: `institucion_financiadora`; Decretos: huella).
- Dejar spec y documentación atrás de la tabla (Personas y Patentes describen problemas de PK que ya no existen).

**Sugerencias**
- Que el estado de la tarea madre salga de sus subtareas y no al revés.
- Que la checklist Definition of Done se reabra cuando cambie la spec, la PK o la huella.
- Una regla escrita para el umbral de reconciliación y otra para la puntualidad mínima aprobable.
- Que cada QA de un producto que ya existe en producción incluya una comparación `gold_dev` frente a `gold_prod`.
- Cuando se agregue una columna a una spec, agregarla en el VDP en la posición que dice la spec.

**Advertencias**
- Entregar a Portafolio (vence el 18-dic) Cursos con la diferencia de 2,4 % entre ambientes sin explicar.
- Patentes en producción mantiene 245 columnas de versiones antiguas que ningún QA midió (el nodo de MERGE solo agrega columnas).
- Mantener tablas paralelas o de prueba como destino de un Build: un consumidor puede leer la equivocada.
- ref_personas ya está en producción sin QA formal, sin Gate y sin Data Owner definido.

## 8. Decisiones que son de otra persona

| Decisión | Quién |
|---|---|
| Umbral único de reconciliación; puntualidad mínima; qué hacer con los Gate «aprobados con deudas»; Data Owners y Stewards pendientes; clasificación definitiva de Decretos, Eventos y Contratos | Coordinador (Vicente Quintero) |
| Limpieza de las columnas sobrantes de Patentes en producción; formato de saltos de línea; endpoint de rectificaciones de Decretos; retiro de objetos paralelos; protección del RUT | Ingeniería |
| Incidencia de Decretos | Victor Araneda |
| Orden de columnas de Proyectos y Estaciones: ajustar la tabla o la spec | Coordinador con la analista del producto |

## 9. Orden de atención y pendientes por persona

**Orden (por riesgo):** 1 Decretos · 2 Personas · 3 Cursos dictados UC · 4 ref_personas · 5 Eventos académicos · 6 Patentes · 7 Contratos · 8 Estaciones Regionales · 9 Proyectos.

| Persona | Pendientes (por prioridad) |
|---|---|
| **Vicente Quintero (Coordinador)** | Cursos dictados UC: hacer — Reabrir las subtareas Gate y QA PROD marcadas «complete» sin asignado; fijar una puntualidad mínima bloqueante…<br>Decretos: cambiar — Una sola clasificación en la spec («Interno» en la identificación, «Confidencial» en documentación y acceso)<br>Estaciones Regionales UC: agregar — Gate (Sección 7) completo; Sección 8; fecha de publicación en UC; el notebook de desarrollo (campo vacío); QA …<br>Presentación en Eventos Académicos: quitar — El tag `ready_for_pull` (la última QA real está «Rechazada»); la «Definición anterior» (PK distinta, clasifica…<br>ref_personas: agregar — Reglas QA-xx con umbrales y veredicto (la validación del 13-nov está en la descripción sin criterios); Data Ow…<br>Contratos: agregar — Asignado y fecha a las subtareas Documentación, Gate y QA PROD<br>Decretos: agregar — Asignado y fecha a las subtareas Gate GOBD y QA PROD; fecha de publicación en UC en la Sección 6<br>Patentes: cambiar — Spec («1 caso de PK nula») y QA («4 casos») a la realidad actual (0); el estado de las subtareas QA DEV, Docum…<br>Patentes: hacer — Cerrar con la DTD el punto de `publicada` y las patentes «No presentadas» (comentario asignado al Coordinador,…<br>Personas: agregar — Documentar el procedimiento ARCO (hoy «No existe procedimiento aún»)<br>Proyectos (investigación, divulgación y desarrollo): cambiar — `institucion_financiadora` tiene tres definiciones (spec: solo DTD; Karina: sin cofinanciadora; Vicente: pregu…<br>Proyectos (investigación, divulgación y desarrollo): hacer — Decidir por escrito el bloqueo por saltos de línea (depende de Ingeniería) y re-planificar los vencimientos (Q… |
| **Victor Araneda (Analista Senior)** | Decretos: hacer — Cerrar la incidencia «No llegan académicos a Silver» (venció el 1-dic; plazo del Coordinador, viernes 4; depen… |
| **Patricio Alarcón (Analista QA)** | Contratos: agregar — QA-03 con la nueva PK (`id_contrato` solo; **hoy es única en dev y prod**) y una revisión posterior al cambio …<br>Cursos dictados UC: agregar — QA de las columnas del 2-dic; veredicto del smoke test del 4-nov; Gate (Sección 7) completo<br>Decretos: agregar — Smoke test de producción (Sección 8 vacía) con veredicto<br>Decretos: agregar — Veredicto («Aprobado/Rechazado») en las 4 revisiones QA y una revisión nueva posterior al cambio de huella (`v…<br>Estaciones Regionales UC: quitar — El puntaje «forzado de 55 a 100» en la 2ª revisión (reportar el real o documentar la excepción); el filtro «mo…<br>Patentes: agregar — Evidencia de QA-01 y QA-05 actuales (hoy: 0 PK nulas y 0 duplicados en dev y prod) y de QA-06 (reconciliación …<br>Personas: agregar — Veredicto formal del smoke test del 25-nov (3.382 casos con diferencias en PROD) y un smoke test nuevo con el …<br>Proyectos (investigación, divulgación y desarrollo): agregar — Revisión QA formal en la Sección 5 con puntajes y veredicto (la del 11-nov no los tiene; los resultados están …<br>Contratos: quitar — Reglas QA que citan columnas inexistentes (`fecha_fin_contrato_*`, `unidad_contratual`) y la que valida column…<br>Decretos: hacer — Reabrir QA DEV (cerrada el 2-oct, antes de los cambios de PK y huella); contestar los comentarios 9 y 12 sin r… |
| **Belén Zelada (Analista)** | Contratos: cambiar — Spec, Sección 6 y QA-03 a **una sola PK y granularidad** (hoy conviven `id_contrato`, `id_contrato`+`numero_mo…<br>Contratos: hacer — Reabrir QA DEV (cerrada el 28-ago antes de la 2ª y 3ª revisión); resolver o dejar escrita la excepción de los …<br>Estaciones Regionales UC: cambiar — El orden de las columnas de auditoría: la spec pone `fecha_creacion` y `fecha_actualizacion` antes de las de o…<br>Estaciones Regionales UC: hacer — Validar los roles corregidos por el Data Steward (comentario asignado del 1-dic, sin resolver) y decidir si se…<br>Personas: agregar — ID y dimensión DAMA a los criterios de QA (hoy sin QA-xx); tags de `id_fondo_pension` e `id_plan_salud` (sin t…<br>Personas: cambiar — Criterios de QA que usan `rut`/`dv` a secas (son `rut_funcionario`/`dv_funcionario`); umbral de volumen 3 % fr…<br>Personas: cambiar — Spec, QA y comentarios que hablan de PK duplicada: **hoy `id_buk` y `rut_funcionario` son únicos y sin nulos e…<br>Personas: hacer — Contestar los 4 comentarios asignados sin resolver; completar las casillas de estado de la Sección 6<br>Personas: quitar — `plan_salud` y `fondo_pension` si se mantiene el «No entra» de la spec (el Build elimina solo los ids)<br>ref_personas: cambiar — Estado «paso a prod» con QA DEV, Pedir paso a PROD y QA PROD en backlog; la tabla no trae `fuente_origen` ni l…<br>ref_personas: hacer — Decidir qué pasa con los 462.742 `id_buk` nulos, los 64.390 RUT de menos de 7 dígitos y los 239 con prefijo «A…<br>ref_personas: quitar — Los comentarios sobre países (`ref_paises`, ISO) que figuran en esta tarea y son anteriores a su creación (28-… |
| **Karina Oportus (Analista)** | Proyectos (investigación, divulgación y desarrollo): agregar — `institucion_financiadora`, que la spec incluye y la tabla no tiene; Data Steward del producto (hoy «Por defin…<br>Decretos: cambiar — Umbral de QA-26 (2 %) frente a la checklist (5 %); la fuente declarada (una tabla Silver) frente al join real …<br>Decretos: quitar — QA-06 y QA-25 de la spec (los comentarios dicen que se eliminaron) y la referencia al destino de prueba `gold_…<br>Proyectos (investigación, divulgación y desarrollo): cambiar — **Orden de columnas según la spec:** `codigo_proyecto` debe ir después de `rol_academico`, `pais_institucion_f…<br>Proyectos (investigación, divulgación y desarrollo): quitar — El tag `retrabajo_qa` o corregir la Sección 6 (declara «retrabajo: No») |
| **Ignacio Marín (Analista)** | Cursos dictados UC: agregar — `id_curso`, `numero_academicos`, `vacantes_ocupadas` y `nombre_estudiante_supervisado` a la documentación de l…<br>Patentes: quitar — El objeto paralelo `academico.patente`; las fechas «2027» de los retrabajos 03 y 04; el tag `bloqueada` o docu…<br>Presentación en Eventos Académicos: agregar — `huella_registro` a la spec (está en el Build, no en los 19 campos); QA formal tras el Build del 1-dic con pun…<br>Cursos dictados UC: cambiar — Una sola PK (hay 4 definiciones: `id_imparticion_curso`; con `periodo_academico`+`nrc`+`rut_academico`; con `n…<br>Cursos dictados UC: quitar — Objetos paralelos `academico.cursos` y `security_prueba.cursos_uc_vdp`; el filtro AYU1 que el QA no encuentra …<br>Patentes: agregar — Las columnas `unidad_academica` y `unidades_academicas_secundarias` a la Sección 6 (documentación 21 columnas,…<br>Presentación en Eventos Académicos: cambiar — Cifras de fechas invertidas (155 en spec y Exploración, 162 en un comentario QA); las 8 subtareas, hoy en inta…<br>Presentación en Eventos Académicos: hacer — Explicar los 126 duplicados exactos y los 152 eventos vacíos de la revisión de julio (la spec no los recoge) y… |

## 10. Qué sigue

1. Decidir el orden de columnas de Proyectos y Estaciones (tabla o spec).
2. Con tu OK, proponer un comentario resumen en cada tarea con los pendientes de su responsable. **No se publica nada en ClickUp sin confirmación.**
3. Registrar los pendientes nuevos en `planes/pendientes_e_incongruencias.md`.
