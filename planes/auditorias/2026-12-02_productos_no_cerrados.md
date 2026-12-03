# Auditoría de calidad de los productos de datos no cerrados

2026-12-02 · Preparado por Víctor Araneda con el consejo de auditores (modo ligero: 5 auditores) · Solo lectura sobre ClickUp y esquemas de `gold_dev` · Sin RUT, nombres de estudiantes ni correos

## 0. Sentencia

| # | Producto | Estado en ClickUp | Dev | Prod |
|---|---|---|---|---|
| 1 | Decretos | qa prod · bloqueada | Aprobar con cambios | Detener |
| 2 | Personas | paso a prod · fast_track · retrabajo_qa | Aprobar con cambios | Detener |
| 3 | Cursos dictados UC | paso a prod · sin_doc · sin_protec | Aprobar con cambios | Detener |
| 4 | ref_personas | paso a prod · ready_for_pull (lista «Tablas de referencia») | Aprobar con cambios | Detener (verificar si ya existe en prod) |
| 5 | Presentación en Eventos Académicos | build · ready_for_pull | Aprobar con cambios | Detener |
| 6 | Patentes | paso a prod · bloqueada | Aprobar con cambios | Detener |
| 7 | Contratos | doc · ready_for_pull · mockup_pendiente | Aprobar con cambios | Detener (regularizar: un comentario del 2-nov dice que ya está en prod) |
| 8 | Estaciones Regionales UC | gobd gate | Aprobar con cambios | Detener |
| 9 | Proyectos (investigación, divulgación y desarrollo) | build · retrabajo_qa | Aprobar con cambios (seguir en Build) | Detener |
| 10 | Proyectos de creación artística | build | Detener (volver a spec hasta cerrar la exploración) | Detener |
| 11 | Publicación académica | backlog · bloqueada | Detener | Detener |
| 12 | Cargos unipersonales de gestión | xplore silver | Detener (formalizar o descartar la tabla) | Detener |
| 13 | Unidades Académicas | spec gold | Aprobar con cambios (spec) | No aplica (sin objeto) |
| 14 | Centros UC | xplore silver · ready_for_pull | Aprobar con cambios (exploración) | No aplica (sin objeto) |
| 15 | Evaluaciones de final de semestre | xplore silver · prioridad Alta | Aprobar con cambios (plan) | No aplica (sin objeto) |

**Lectura general:** ninguno de los productos con objeto construido está en condiciones de pasar a producción como está. En dev, los más avanzados se aprueban con cambios porque los defectos son de coherencia, QA y gobernanza más que de construcción. Los productos en `xplore silver`, `spec gold` o sin spec se sentencian sobre su plan o su spec. El orden de atención sugerido es el de la tabla.

## 1. Alcance y método
- **Qué se auditó:** los 15 productos de la lista «Productos base» (y ref_personas, de «Tablas de referencia») que ya pasaron de Intake. Las ~70 tareas restantes de la lista están en `intake` y no tienen spec ni objeto que auditar. Las tareas antiguas de las listas del orden anterior, estancadas desde hace meses, quedan fuera.
- **Normas de QA de ClickUp:** (a) Sección 5 de la spec de cada producto con reglas QA-xx por dimensión y umbral; (b) la checklist *Definition of Done* de la subtarea QA DEV: ejecutar todas las reglas, documentar cada una con evidencia, reconciliar volumen contra Silver (umbral 5 %), verificar la PK, si falla volver a Build con tag de retrabajo y documentar el motivo, si pasa completar la Sección 5 y aplicar el tag de listo para pull solo si está aprobado.
- **Normas de coherencia y unicidad agregadas:** (a) estado, etapa, tags, subtareas, secciones, comentarios y objeto real cuentan la misma historia; (b) una sola PK y granularidad en todas las secciones y sin nulos ni duplicados; (c) un solo objeto Gold por producto; (d) un solo responsable por producto y etapa; (e) normas de nombres del proyecto (esquema singular y tablas plural, RUT y DV con sufijo del dominio, columnas de auditoría al final y en orden).
- **Comentarios:** cinco agentes de solo lectura leyeron todos los comentarios y respuestas de hilo de la tarea madre y de sus subtareas, y los resumieron en fichas por producto. Los cinco auditores del consejo trabajaron sobre esas fichas.
- **Verificado por el hilo principal:** el esquema de `gold_dev` (nombres y tipos de columnas) y, en Patentes, la lectura directa de la tarea completa. Los demás hallazgos se contrastaron con las fichas: aparecen en ellas con su fuente.
- **Límites (importante):** (1) los **duplicados y nulos de PK en las tablas NO se verificaron**: la sesión de Databricks venció y esa parte queda pendiente; (2) las fichas son resúmenes de otro agente: lo que no se contrastó contra ClickUp está marcado «verificar»; (3) no se leyó el código de los VDP ni se consultó `gold_prod`; (4) el consejo es el mismo modelo en cinco ángulos: es insumo para decidir, no reemplaza la revisión de Gobierno.

## 2. Hallazgos transversales (confirmados)

1. **Estado y tags no cuentan la historia real.** En casi todos los productos la etapa, el tag o el Gate (paso a prod, qa prod, gobd gate, ready_for_pull) contradice las subtareas (backlog o intake sin asignado) y las secciones. Además, ninguna tarea madre de producto tiene asignado: no hay un responsable único (verificado en ClickUp).
2. **Definition of Done de QA DEV incoherente.** 0/7 con cuatro revisiones (Patentes, Estaciones), 7/7 cerrado meses antes de revisiones posteriores (Contratos, Decretos, Personas, Cursos) o inexistente (Proyectos, Eventos). No hay QA posterior a los cambios de PK, huella y filtros.
3. **Aprobaciones con reglas bloqueantes incumplidas.** PK con nulos (Patentes), 9.873 nulos en id_estamento (Contratos), puntaje forzado de 55 a 100 (Estaciones), Puntualidad de 50 (Cursos), 8,29 % contra 3 % (Personas). El umbral de reconciliación es 2 %, 3 % o 5 % según el producto, sin decir cuál rige.
4. **Gate aprobado para PROD con deudas de fondo.** Tags y permisos «No», RLS sin patrón y ARCO inexistente (Patentes, Contratos, Decretos, Personas); Cursos y ref_personas pasan sin Gate completo; productos sin Data Owner o Data Steward (Desgobernado, Múltiples, Por definir).
5. **Datos personales agregados sin clasificación ni masking.** Nombre de estudiante supervisado (Cursos), género (Patentes, Proyectos), RUT embebido en codigo_proyecto (Creación artística), afiliación sindical (Personas), RUT de ref_personas.
6. **PK, granularidad y objetos paralelos.** PK y granularidad distintas entre secciones (Contratos, Personas, Cursos, Creación artística, Eventos); objetos paralelos en gold_dev.academico (`patente`/`patentes`, `estacion_regional`/`estaciones_regionales`, `secreto_comercial`/`secretos_comerciales`, `cursos`/`cursos_uc`, `persona`, formaciones con `_test`, varias `proyectos_*`, residuos de materialización). Duplicados y nulos de PK en las tablas: NO verificados (sesión de Databricks vencida).
7. **Normas de nombres.** Orden de las columnas de auditoría incumplido en patentes, cursos_uc, eventos_academicos y proyectos (en el medio); `rut` y `dv` sin sufijo en cargos_unipersonales, creaciones_artisticas, proyectos_creaciones_artisticas y publicaciones.
8. **Nombres de tags de la norma contra los reales.** La checklist habla de «listo-para-pull» y «retrabajo-QA»; en ClickUp los tags se llaman `ready_for_pull` y `retrabajo_qa`.

## 3. Por producto: sentencia, responsables, hallazgos y acciones

### 1. Decretos (tarea `86b8trvvp`)
- **Estado en ClickUp:** qa prod · bloqueada
- **Sentencia:** dev **Aprobar con cambios** · prod **Detener**
- **Responsables:** Karina Oportus (Analista) (spec y build); Patricio Alarcón (Analista QA); Víctor Araneda (Analista Senior) (incidencia); Vicente Quintero (Coordinador) (Gate); Ingeniería

| Severidad | Hallazgo | Evidencia |
|---|---|---|
| Alto | Gate GOBD y QA PROD en backlog sin asignado y Sección 8 (Smoke Test PROD) vacía, con la tarea en «qa prod» y el Gate aprobado con deudas. | Fichas decretos §1, §5, §7 |
| Alto | Incidencia abierta: 67 decretos del reporte de origen no coinciden con Silver y la vigencia queda congelada por el MERGE (solo actualiza si cambia la huella). Comparación del 2-dic: 69 de 231 no coinciden en gold_prod. | decretos §6 (comentarios 39 a 43); comparación del 2-dic |
| Alto | Spec desactualizada: sigue con QA-06 y QA-25 que los comentarios dicen eliminados o modificados; fuente única en la spec contra un join con decrees_dn_current en uso; umbral QA-26 de 2 % contra 5 % de la checklist; clasificación Interno en una sección y Confidencial en otra. | decretos §7 (hechos 7 a 10) |
| Alto | QA DEV cerrada con checklist 7/7 el 2-oct, antes de los cambios de PK, huella y filtros de oct a dic; los 4 veredictos sin marcar. | decretos §4, §6 |
| Medio | `id_decreto` repetido con distinto RUT: los comentarios hablan de 17 casos; la medición del 1-dic en Silver da 128 códigos con más de un RUT (mismo decreto, solo cambia el RUT). Cifras distintas por criterio de conteo: verificar. | decretos §6; plan del 1-dic |
| Medio | El Build apunta a `gold_dev.security_prueba.decretos` (objeto de prueba) y la documentación sigue en borrador sin fecha de publicación en UC; volúmenes que no calzan (94.425 contra 93.423 y 93.395). | decretos §5, §7 |

**Agregar**
- Smoke Test PROD (Sección 8) con veredicto · *Responsable:* Patricio Alarcón (Analista QA) · *Prioridad:* Alta
- Veredicto en las 4 revisiones QA y nueva revisión tras el cambio de huella (vigencia_por_fecha) · *Responsable:* Patricio Alarcón (Analista QA) · *Prioridad:* Alta
- Fecha de publicación en UC en la documentación · *Responsable:* Karina Oportus (Analista) · *Prioridad:* Media

**Quitar**
- QA-06 y QA-25 de la spec si están eliminados; el apunte del Build a `security_prueba` · *Responsable:* Karina Oportus (Analista) · *Prioridad:* Media

**Cambiar**
- Spec: fuente (join con decrees_dn_current), umbral único de volumen, una sola clasificación, huella con vigencia_por_fecha · *Responsable:* Karina Oportus (Analista) · *Prioridad:* Alta
- Cifras de la documentación (94.425) al conteo real · *Responsable:* Karina Oportus (Analista) · *Prioridad:* Media

**Hacer**
- Cerrar la incidencia de decretos: solución con Ingeniería y contraste del Coordinador (plazo del Coordinador: viernes 4-dic) · *Responsable:* Víctor Araneda (Analista Senior) · *Prioridad:* Alta
- Asignar Gate GOBD y QA PROD y reabrir QA DEV · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta
- Decidir tratamiento del `id_decreto` repetido (nivel A: toca datos personales) · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta

### 2. Personas (tarea `86b8trwar`)
- **Estado en ClickUp:** paso a prod · fast_track · retrabajo_qa
- **Sentencia:** dev **Aprobar con cambios** · prod **Detener**
- **Responsables:** Belén Zelada (Analista) (build y documentación); Patricio Alarcón (Analista QA) (QA PROD); Vicente Quintero (Coordinador) (Gate y Data Owner)

| Severidad | Hallazgo | Evidencia |
|---|---|---|
| Crítico | Gate «Aprobado para PROD» con tags y permisos no implementados, RLS sin patrón y ARCO inexistente; clasificación Confidencial con dato sensible (afiliación sindical) y datos de salud y previsión. | personas §3, §5; auditor de privacidad |
| Alto | Smoke Test del 25-nov con 3.382 casos con diferencias y sin veredicto; la aprobación fast-track del 1-dic no trae puntajes ni evidencia en prod. | personas §5, §7 |
| Alto | Estado «paso a prod» con la subtarea Build en «build» y Documentación, Gate y QA PROD en backlog. | personas §2 |
| Alto | Tercera revisión con varianza de volumen de 8,29 % contra el 3 % de la spec (5 % en la checklist) y Precisión de 78,0, pero QA DEV cerrada el 31-ago con 7/7, antes de las tres revisiones. | personas §4, §7 (hecho 7) |
| Alto | La spec excluye plan_salud y fondo_pension en «Qué NO entra» pero los lista como campos requeridos, y la Sección 6 los documenta; id_fondo_pension e id_plan_salud sin tag. | personas §3, §7 |
| Medio | PK declarada `id_buk` pero la regla QA exige rut más dv único; el Build declara 384 a 386 filas con problemas de unicidad; criterios de QA sin ID y con nombres `rut`/`dv` en vez de `rut_funcionario`/`dv_funcionario`. | personas §3, §7 |

**Agregar**
- Veredicto del Smoke Test y nuevo Smoke Test con el cambio de id_nivel_educacional · *Responsable:* Patricio Alarcón (Analista QA) · *Prioridad:* Alta
- Tags para id_fondo_pension e id_plan_salud; procedimiento ARCO · *Responsable:* Belén Zelada (Analista) · *Prioridad:* Alta
- Marcar la casilla de estado de la Sección 6 y fecha de publicación en UC · *Responsable:* Belén Zelada (Analista) · *Prioridad:* Media

**Quitar**
- plan_salud y fondo_pension si siguen fuera de alcance (o quitarlos de «Qué NO entra» si entran) · *Responsable:* Belén Zelada (Analista) · *Prioridad:* Alta

**Cambiar**
- Una sola PK y granularidad (id_buk o rut_funcionario) en spec, Build y QA; renumerar criterios QA con ID y renombrar a rut_funcionario/dv_funcionario · *Responsable:* Belén Zelada (Analista) · *Prioridad:* Alta
- Umbral de volumen: 3 % o 5 %, uno solo · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Media

**Hacer**
- Detener el paso a PROD hasta implementar tags, RLS, masking y ARCO (decisión de gobernanza) · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta
- Reabrir QA DEV tras las tres revisiones y resolver los 4 comentarios asignados · *Responsable:* Patricio Alarcón (Analista QA) · *Prioridad:* Media

### 3. Cursos dictados UC (tarea `86b8trwy8`)
- **Estado en ClickUp:** paso a prod · sin_doc · sin_protec
- **Sentencia:** dev **Aprobar con cambios** · prod **Detener**
- **Responsables:** Ignacio Marín (Analista) (cambios del 2-dic); Patricio Alarcón (Analista QA); Vicente Quintero (Coordinador)

| Severidad | Hallazgo | Evidencia |
|---|---|---|
| Crítico | `nombre_estudiante_supervisado` (dato personal de estudiantes) agregado el 2-dic: la spec lo marca Personal pero el masking declarado cubre solo rut_academico y dv_academico; el producto sigue Interno. | cursos §3, §7 (hechos 6 y 7) |
| Alto | Todas las subtareas «complete» y sin asignado, Gate (Sección 7) sin completar y Smoke Test del 4-nov sin veredicto, con el paso a PROD aprobado el 2-oct con deudas. | cursos §1, §2, §5 |
| Alto | id_curso, numero_academicos, vacantes_ocupadas y nombre_estudiante_supervisado están en la spec y los comentarios pero no en la Sección 6 ni en el QA. | cursos §7 (hecho 6) |
| Alto | Revisiones aprobadas con Puntualidad de 50,0 (4.ª) y 88,1 (5.ª); QA-04 con 16,77 % de diferencia «explicada» contra el 5 %. | cursos §4 |
| Medio | PK con cuatro definiciones distintas (id_imparticion_curso; con periodo, nrc y rut; QA-01 incluye numero_academicos; QA-03 id_curso + rut). QA-07 acepta «Migración» y la spec exige «Banner». | cursos §3, §7 (hecho 8) |
| Medio | Objetos paralelos en gold_dev: `academico.cursos`, `academico.cursos_uc` y `security_prueba.cursos_uc_vdp`; `cursos_uc` no cumple el orden de las columnas de auditoría (verificado en esquema). | esquema gold_dev, cursos §6 |

**Agregar**
- Columnas nuevas a Sección 6, QA y huella; masking y tag de nombre_estudiante_supervisado; tags de tipo_curso y particularidad_curso · *Responsable:* Ignacio Marín (Analista) · *Prioridad:* Alta
- Veredicto del Smoke Test y Gate completo · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta

**Quitar**
- Tabla paralela `academico.cursos` y la de prueba `security_prueba.cursos_uc_vdp` cuando no las use nadie (verificar con Ingeniería) · *Responsable:* Ignacio Marín (Analista) · *Prioridad:* Media

**Cambiar**
- Una sola PK; QA-07 y la spec de fuente_origen a un valor; orden de columnas de auditoría · *Responsable:* Ignacio Marín (Analista) · *Prioridad:* Media
- Umbral mínimo de Puntualidad como regla bloqueante · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Media

**Hacer**
- Reabrir las subtareas marcadas «complete» sin sustento y repetir QA con las columnas nuevas antes de la entrega a Portafolio (vence 18-dic) · *Responsable:* Patricio Alarcón (Analista QA) · *Prioridad:* Alta

### 4. ref_personas (tarea `86bcty5at`)
- **Estado en ClickUp:** paso a prod · ready_for_pull (lista «Tablas de referencia»)
- **Sentencia:** dev **Aprobar con cambios** · prod **Detener (verificar si ya existe en prod)**
- **Responsables:** Belén Zelada (Analista); Patricio Alarcón (Analista QA); Vicente Quintero (Coordinador)

| Severidad | Hallazgo | Evidencia |
|---|---|---|
| Crítico | Tabla con RUT y DV (dato personal; 488.887 filas) sin clasificación del producto, RLS, masking, Data Owner, Data Steward ni Gate. | ref_personas §1, §3, §5 |
| Alto | Los comentarios de la tarea (9-sep a 19-oct) tratan de países (`ref_paises`) y son anteriores a su creación (28-oct); el del 7-oct dice que ya pasó a prod. Parece una tarea mal vinculada: verificar. | ref_personas §6 |
| Alto | Estado «paso a prod» con QA DEV, Pedir paso a PROD y QA PROD en backlog; sin reglas QA-xx ni umbrales ni veredicto. | ref_personas §2, §4 |
| Alto | Validación del 13-nov con 462.742 de 488.887 sin id_buk, 64.390 RUT con menos de 7 dígitos y 239 con prefijo «A», sin decisión; la PK declarada es `rut` pero dv sin el sufijo del dominio. | ref_personas §3, §4 |
| Medio | No hay tabla `ref_personas` en los esquemas academico, funcionario, estudiante, referencia ni general de gold_dev: dónde vive el objeto está por verificar. | esquema gold_dev (hilo principal) |

**Agregar**
- Spec con reglas QA-xx y umbrales; clasificación, RLS y masking; Data Owner y Steward · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta
- QA DEV formal con veredicto y Smoke PROD · *Responsable:* Patricio Alarcón (Analista QA) · *Prioridad:* Alta

**Quitar**
- Comentarios de ref_paises de esta tarea (moverlos a la de países) · *Responsable:* Belén Zelada (Analista) · *Prioridad:* Media

**Cambiar**
- Nombres de columnas al estándar (`rut_persona`/`dv_persona` según el dominio que se defina) y `huello_registro` mal escrito · *Responsable:* Belén Zelada (Analista) · *Prioridad:* Media

**Hacer**
- Decidir qué hacer con IDs inválidos (RUT cortos y prefijo A) y con el sistema de nombramientos del requerimiento; restringir el acceso mientras tanto · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta

### 5. Presentación en Eventos Académicos (tarea `86b8u8kp0`)
- **Estado en ClickUp:** build · ready_for_pull
- **Sentencia:** dev **Aprobar con cambios** · prod **Detener**
- **Responsables:** Ignacio Marín (Analista); Patricio Alarcón (Analista QA); Vicente Quintero (Coordinador)

| Severidad | Hallazgo | Evidencia |
|---|---|---|
| Crítico | Tag `ready_for_pull` con las 8 subtareas en intake y sin asignado, Sección 5 vacía (revisión del 2-dic sin puntajes) y última revisión formal «Rechazada» (2-jul) sin aprobación posterior; comentario «se solicita paso a prod» el 13-jul. | eventos §1, §4 |
| Alto | Dos definiciones conviven: PK `id_evento + rut_academico` e Interno en la spec; PK `activity_instance_id + rut + nombre_ponencia` y Confidencial en la «Definición anterior»; huella_registro está en el Build pero no en los 19 campos. | eventos §7 (hechos 3, 9 y 10) |
| Alto | Cifras de fechas invertidas distintas (155 en spec y exploración, 162 en el comentario de QA); 126 duplicados y 152 eventos vacíos que la spec no recoge. | eventos §4, §7 |
| Alto | Data Owner, Data Steward y Formalidad en «Desgobernado». | eventos §1 |
| Medio | `eventos_academicos` no cumple el orden de las columnas de auditoría (verificado en esquema); `descripcion_evento` con riesgo de nombres de autores sin tag. | esquema gold_dev; eventos §3 |

**Agregar**
- Revisión QA completa con puntajes y veredicto tras el Build del 1-dic · *Responsable:* Patricio Alarcón (Analista QA) · *Prioridad:* Alta
- huella_registro a la spec; Data Owner y Steward · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta

**Quitar**
- Tag ready_for_pull y la «Definición anterior» de la tarea · *Responsable:* Ignacio Marín (Analista) · *Prioridad:* Alta

**Cambiar**
- Una sola PK y clasificación; cifras de fechas invertidas · *Responsable:* Ignacio Marín (Analista) · *Prioridad:* Media

**Hacer**
- Asignar las 8 subtareas y retomar el flujo desde QA DEV · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta

### 6. Patentes (tarea `86b8tqurj`)
- **Estado en ClickUp:** paso a prod · bloqueada
- **Sentencia:** dev **Aprobar con cambios** · prod **Detener**
- **Responsables:** Ignacio Marín (Analista) (responsable técnico, build y documentación); Patricio Alarcón (Analista QA); Vicente Quintero (Coordinador) (Gate, spec y Data Owner de origen); Víctor Araneda (Analista Senior) (columnas sobrantes en prod)

| Severidad | Hallazgo | Evidencia |
|---|---|---|
| Crítico | Gate «Aprobado para PROD» con tags y permisos «No coinciden», ARCO «No» y datos personales «Sí», con la tarea bloqueada desde el 30-nov sin causa escrita. | patentes §5, §6 (comentario 13), Sección 7 leída en ClickUp |
| Alto | Subtarea QA DEV en intake, sin asignado y checklist en 0/7, aunque hay cuatro revisiones QA en la Sección 5; Documentación y QA PROD también en intake; no hay Smoke Test. | patentes §2, §4; subtareas leídas en ClickUp |
| Alto | PK con nulos sin cierre: QA-01 exige 100 % y es bloqueante; el Build y la 3.ª revisión reportan 4 registros con RUT nulo, la spec dice 1 caso y la 4.ª revisión no los menciona. | Sección 3 QA-01; Sección 4 punto 2; Sección 5 (leídas en ClickUp) |
| Alto | Documentación con 21 columnas contra 22 de la spec (faltan `unidad_academica` y `unidades_academicas_secundarias`); retrabajo-QA declarado «Sí» sin el tag; retrabajos 03 y 04 fechados en «2027». | Sección 3 y 6 leídas en ClickUp |
| Medio | `genero_inventor_principal` con sensibilidad Personal y tag «normal» (aunque se enmascara); producto Interno con RUT, DV y género. | Sección 3 leída en ClickUp |
| Medio | Punto de negocio sobre `publicada` y «No presentadas» sin resolver (comentario asignado al Coordinador); la spec lo deja ⚠️ pendiente. `patentes` no cumple el orden de auditoría y existe la tabla paralela `patente` (verificado en esquema). | patentes §3, §6; esquema gold_dev |
| Verificar | En prod la tabla conserva 245 columnas sobrantes con datos personales que ya no están en el contrato (caso aparte, en curso con Ingeniería). | análisis del 1-dic |

**Agregar**
- `unidad_academica` y `unidades_academicas_secundarias` a la Sección 6; tag retrabajo_qa; causa del bloqueo escrita · *Responsable:* Ignacio Marín (Analista) · *Prioridad:* Alta
- 5.ª revisión QA con QA-01, QA-05 y QA-06 medidos sobre la tabla actual y Smoke Test PROD · *Responsable:* Patricio Alarcón (Analista QA) · *Prioridad:* Alta

**Quitar**
- Tabla paralela `academico.patente` (verificar uso) · *Responsable:* Ingeniería · *Prioridad:* Baja
- Fechas «2027» de los retrabajos · *Responsable:* Ignacio Marín (Analista) · *Prioridad:* Baja

**Cambiar**
- Spec QA-01: el conteo real de PK nulas; tag de `genero_inventor_principal` a personal; orden de auditoría (verificar impacto en prod antes) · *Responsable:* Ignacio Marín (Analista) · *Prioridad:* Media

**Hacer**
- Cerrar o asignar QA DEV, Documentación y QA PROD y revisar el Gate · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta
- Cerrar el punto de `publicada` con el Data Owner de DTD · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Media
- Limpieza de columnas sobrantes en prod (caso en curso) · *Responsable:* Víctor Araneda (Analista Senior) · *Prioridad:* Alta

### 7. Contratos (tarea `86b8tquva`)
- **Estado en ClickUp:** doc · ready_for_pull · mockup_pendiente
- **Sentencia:** dev **Aprobar con cambios** · prod **Detener (regularizar: un comentario del 2-nov dice que ya está en prod)**
- **Responsables:** Belén Zelada (Analista) (responsable técnico y spec); Patricio Alarcón (Analista QA); Vicente Quintero (Coordinador)

| Severidad | Hallazgo | Evidencia |
|---|---|---|
| Crítico | PK y granularidad contradictorias: `id_contrato` solo (tabla de llaves y QA-03, desde el 1-dic) contra `id_contrato + numero_modificacion` (descripción, Sección 6); «todas las modificaciones» contra «última versión». | contratos §3, §6, §7 |
| Crítico | QA DEV cerrada el 28-ago con 7/7, antes de la 2.ª (20-oct) y 3.ª (1-dic) revisiones; la 3.ª se aprueba con 9.873 nulos en id_estamento (QA-01 exige 100 %) y QA-19 al 90,5 %; no hay QA posterior al cambio de PK. | contratos §4, §7 |
| Alto | Estado «doc» con ready_for_pull y Gate «Aprobado», pero las subtareas Documentación, Gate y QA PROD en backlog, con tags y permisos «No», ARCO «No» y documentación en borrador sin fecha en UC. | contratos §2, §5, §7 |
| Alto | Reglas QA con nombres inexistentes (`fecha_fin_contrato_*`, `unidad_contratual`), numeración con saltos (QA-14 a 16) y QA-10 sobre columnas eliminadas; la documentación omite fecha_creacion_origen y fecha_actualizacion_origen. | contratos §3, §5 |
| Alto | Comentario del 2-dic: la jornada del convenio es de 38,5 h y el campo no admite decimales, con QA aprobada sin revisión posterior. | contratos §6 (comentario 20) |
| Medio | Cinco comentarios asignados sin resolver (cuatro a Vicente, uno a Belén); producto Interno con RUT y DV del funcionario y de su supervisor y vínculo laboral: evaluar clasificación (hoy Interno; `personas` es Confidencial). | contratos §7; auditor de privacidad |

**Agregar**
- Revisión QA con la PK nueva y línea de reconciliación contra Silver con umbral · *Responsable:* Patricio Alarcón (Analista QA) · *Prioridad:* Alta
- Las dos columnas de auditoría de origen a la documentación y fecha de publicación en UC · *Responsable:* Belén Zelada (Analista) · *Prioridad:* Media

**Quitar**
- Reglas QA sobre columnas eliminadas y el typo `unidad_contratual` · *Responsable:* Belén Zelada (Analista) · *Prioridad:* Media

**Cambiar**
- Spec, Sección 6 y QA-03 a una sola PK y granularidad; id_contrato BIGINT en ambas tablas · *Responsable:* Belén Zelada (Analista) · *Prioridad:* Alta
- Tag ready_for_pull y estado «doc» al estado real · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Media

**Hacer**
- Revisar el linaje de jornada_laboral y reabrir QA DEV · *Responsable:* Belén Zelada (Analista) · *Prioridad:* Alta
- Asignar Gate y QA PROD; decidir la clasificación con el Data Owner de personas · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta

### 8. Estaciones Regionales UC (tarea `86b8tqvf1`)
- **Estado en ClickUp:** gobd gate
- **Sentencia:** dev **Aprobar con cambios** · prod **Detener**
- **Responsables:** Belén Zelada (Analista) (validación y build); Patricio Alarcón (Analista QA); Vicente Quintero (Coordinador) (Gate y Data Steward)

| Severidad | Hallazgo | Evidencia |
|---|---|---|
| Alto | Estado «gobd gate» con el Gate (Sección 7) y la Sección 8 vacías, y Build, QA DEV, Documentación y Gate en backlog sin asignado. | estaciones §2, §5 |
| Alto | QA DEV con checklist en 0/7 y subtarea sin asignado, con dos revisiones documentadas (21-oct, 24-nov); la 2.ª revisión tiene un puntaje «forzado de 55 a 100» por 107 placeholders y reutiliza el notebook de la 1.ª. | estaciones §4 |
| Alto | Los 3 registros con rol nulo se filtraron «momentáneamente» (20-nov); el Data Steward dijo el 1-dic que ya se corrigieron y falta la validación de Belén, y la QA posterior al filtro no consta. | estaciones §6 (comentario 8) |
| Medio | La tabla de 2026-06 (228 registros, 7 columnas, `nombre_centro`) no se reconcilia con la spec (119 registros, 14 columnas); campo «Notebook de desarrollo» vacío; prioridad Alta en el campo y Media en el Intake; existe `academico.estacion_regional` paralela (verificado en esquema). | estaciones §6, §7; esquema gold_dev |

**Agregar**
- QA posterior al filtro y a la reincorporación de los 3 roles; Gate y Sección 8 · *Responsable:* Patricio Alarcón (Analista QA) · *Prioridad:* Alta
- Enlace del notebook de desarrollo · *Responsable:* Belén Zelada (Analista) · *Prioridad:* Baja

**Quitar**
- El puntaje forzado de 55 a 100 (documentar la excepción o reportar el real); tabla paralela `estacion_regional` (verificar) · *Responsable:* Patricio Alarcón (Analista QA) · *Prioridad:* Media

**Cambiar**
- Estado de la tarea al real o completar las subtareas que faltan · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta

**Hacer**
- Validar los 3 roles corregidos y reincorporarlos o decidir que no entran · *Responsable:* Belén Zelada (Analista) · *Prioridad:* Alta

### 9. Proyectos (investigación, divulgación y desarrollo) (tarea `86b8tqqrp`)
- **Estado en ClickUp:** build · retrabajo_qa
- **Sentencia:** dev **Aprobar con cambios (seguir en Build)** · prod **Detener**
- **Responsables:** Karina Oportus (Analista); Patricio Alarcón (Analista QA); Vicente Quintero (Coordinador); Ingeniería (saltos de línea)

| Severidad | Hallazgo | Evidencia |
|---|---|---|
| Alto | Sección 5 con una sola entrada (11-nov) sin puntajes ni veredicto; los resultados están en un comentario del 10-nov con QA-01 y QA-11 fallando; QA DEV en backlog sin checklist; faltan 462, 609 y 581 registros contra los cubos de DWI. | proyectos §4, §6; comentario del 2-dic |
| Alto | Tag retrabajo_qa con la Sección 6 declarando «No»; la spec incluye columnas (codigo_proyecto, genero_investigador_principal, institucion_financiadora) que un comentario del 2-dic dice que faltan; la lógica de institucion_financiadora tiene tres versiones. | proyectos §6, §7 |
| Alto | La spec excluye creación artística pero los comentarios de marzo a mayo revisan cinco productos, con creación artística incluida; existen varios objetos `proyectos_*` paralelos. | proyectos §7; esquema gold_dev |
| Medio | `academico.proyectos` tiene las columnas de auditoría en el medio y tres columnas de negocio después (verificado en esquema); genero_investigador_principal Personal sin masking; Data Steward «Por definir». | esquema gold_dev; proyectos §3 |

**Agregar**
- Checklist Definition of Done en QA DEV y revisión QA formal; columnas que faltan según el comentario del 2-dic · *Responsable:* Karina Oportus (Analista) · *Prioridad:* Alta
- Masking de genero_investigador_principal; Data Steward · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Media

**Quitar**
- Objetos `proyectos_*` paralelos cuando se defina el producto (con Ingeniería) · *Responsable:* Ingeniería · *Prioridad:* Baja

**Cambiar**
- Sección 6 y tag de retrabajo coherentes; auditoría al final de la tabla; lógica de institucion_financiadora a una sola versión · *Responsable:* Karina Oportus (Analista) · *Prioridad:* Media

**Hacer**
- Decidir saltos de línea con Ingeniería antes de seguir; replanificar QA DEV (vence 9-dic), Documentación y Gate (10-dic) · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta

### 10. Proyectos de creación artística (tarea `86bbkrm70`)
- **Estado en ClickUp:** build
- **Sentencia:** dev **Detener (volver a spec hasta cerrar la exploración)** · prod **Detener**
- **Responsables:** Karina Oportus (Analista); Vicente Quintero (Coordinador)

| Severidad | Hallazgo | Evidencia |
|---|---|---|
| Alto | PK y granularidad distintas entre Intake (una fila por postulación, solo adjudicados), Exploración («no se requiere PK compuesta con RUT») y Spec (una fila por participante, PK id_proyecto + rut_academico, en cualquier estado). | creación artística §3, §7 |
| Alto | El comentario del 25-nov (9 pendientes de exploración, asignado a Karina) sigue sin resolver; la Exploración dice «preguntas abiertas: no hay» y la Spec tiene unos 9 campos provisionales. | creación artística §6, §7 |
| Alto | Secciones 4 a 8 vacías y QA-01 a QA-17 definidas sin ejecución; subtareas QA DEV, Documentación, Gate y QA PROD en intake y sin asignado. | creación artística §2, §4 |
| Alto | `codigo_proyecto` incluye el RUT y «no se enmascara por decisión del Coordinador»: una vía de reidentificación; clasificación Interno condicionada a una validación legal de `sexo_postulante`. | creación artística §3; auditor de privacidad |
| Medio | Los objetos existentes `academico.creaciones_artisticas` y `proyectos_creaciones_artisticas` usan `rut` y `dv` sin sufijo, no tienen columnas de auditoría y traen columnas sin normalizar (`name`, `fecha_de_inicio_rol`) (verificado en esquema). | esquema gold_dev |

**Agregar**
- Respuesta a los 9 pendientes de exploración y la Sección 2 completa · *Responsable:* Karina Oportus (Analista) · *Prioridad:* Alta
- Responsable técnico y Data Steward · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Media

**Quitar**
- Contradicción sobre limpiar o no los campos string-JSON (decidir una) · *Responsable:* Karina Oportus (Analista) · *Prioridad:* Media

**Cambiar**
- PK y granularidad a una sola; renombrar rut/dv y agregar auditoría en el objeto Gold · *Responsable:* Karina Oportus (Analista) · *Prioridad:* Media

**Hacer**
- Decidir si `codigo_proyecto` con RUT puede quedar sin masking · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta

### 11. Publicación académica (tarea `86b8trwpj`)
- **Estado en ClickUp:** backlog · bloqueada
- **Sentencia:** dev **Detener** · prod **Detener**
- **Responsables:** Vicente Quintero (Coordinador); Víctor Araneda (Analista Senior)

| Severidad | Hallazgo | Evidencia |
|---|---|---|
| Alto | Secciones 2 a 8 y la spec vacías, sin nombre técnico Gold, pero hay siete revisiones QA en comentarios (25-mar a 29-abr) sobre `gold_dev.academico.publicaciones` que terminan con «validado, solicitar paso a producción». | publicación §1, §6 |
| Alto | La tabla existente usa `rut` sin sufijo y no tiene columnas de auditoría (verificado en esquema); RUT nulos 1.539.425 contra 155.858 sin decisión; los comentarios piden a la vez lista de autores y eliminar la columna autor. | esquema gold_dev; publicación §6 |
| Alto | Sin clasificación, RLS ni masking aunque el origen es SIPA con RUT de autores; tag bloqueada sin causa. | publicación §3, §7 |

**Agregar**
- Spec Gold en la plantilla actual con PK, clasificación y reglas QA · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta

**Cambiar**
- rut a rut_academico y dv a dv_academico; agregar columnas de auditoría · *Responsable:* Víctor Araneda (Analista Senior) · *Prioridad:* Media

**Hacer**
- Decidir si se rehace desde spec y cómo tratar los autores sin RUT · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta

### 12. Cargos unipersonales de gestión (tarea `86bae6bx2`)
- **Estado en ClickUp:** xplore silver
- **Sentencia:** dev **Detener (formalizar o descartar la tabla)** · prod **Detener**
- **Responsables:** Ignacio Marín (Analista); Vicente Quintero (Coordinador)

| Severidad | Hallazgo | Evidencia |
|---|---|---|
| Alto | Estado y etapa en exploración con la Sección 2 vacía y sin spec en la plantilla nueva, pero los 9 comentarios de julio describen una tabla subida a gold_dev, revisada y con «se solicita paso a prod»; la tabla existe en gold_dev. | cargos §1, §6; esquema gold_dev |
| Alto | Fechas placeholder y término menor que el inicio sin respuesta; 9 casos de un mismo id con 2 RUT «aceptados» aunque la definición anterior fija la PK en activity_instance_id solo; sin Data Steward; clasificación Confidencial en la definición anterior y «a definir» en el Intake. | cargos §6 |
| Medio | La tabla existente usa `rut` y `dv` sin sufijo. | esquema gold_dev |

**Agregar**
- Exploración Silver y Spec en la plantilla actual · *Responsable:* Ignacio Marín (Analista) · *Prioridad:* Alta

**Cambiar**
- Estado de la tarea a la realidad; rut/dv al sufijo del dominio · *Responsable:* Ignacio Marín (Analista) · *Prioridad:* Media

**Hacer**
- Decidir si la tabla sigue y completar clasificación, Owner y Steward · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta

### 13. Unidades Académicas (tarea `86b8tqxg5`)
- **Estado en ClickUp:** spec gold
- **Sentencia:** dev **Aprobar con cambios (spec)** · prod **No aplica (sin objeto)**
- **Responsables:** Vicente Quintero (Coordinador); Ignacio Marín (Analista)

| Severidad | Hallazgo | Evidencia |
|---|---|---|
| Alto | El comentario del 5-ago limita el alcance a las unidades académicas con SG como owner, pero la spec sigue incluyendo unidades administrativas con Data Owner «Múltiples»; Data Steward «Por definir» (comentario del 28-jul sin resolver). | unidades §1, §6 |
| Alto | Dos tablas de QA y dos «Sección 3»; reglas que citan columnas que no están en la lista de campos (`nivel_jerarquico`, `es_unidad_academica`, `id_unidad_padre`, `id_peoplesoft`, `id_banner`); QA-05 con niveles 1 a 3 contra niveles 4 a 6 en el subtipo; «INDEFINIDO» fuera del vocabulario. | unidades §7 |

**Agregar**
- Data Owner y Data Steward definidos · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta

**Quitar**
- Plantilla genérica de QA duplicada · *Responsable:* Ignacio Marín (Analista) · *Prioridad:* Media

**Cambiar**
- Reescribir la spec con una sola tabla de campos y de QA y el alcance del 5-ago (vence 18-dic) · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Media

**Hacer**
- Resolver el comentario del 28-jul · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Media

### 14. Centros UC (tarea `86bae6az1`)
- **Estado en ClickUp:** xplore silver · ready_for_pull
- **Sentencia:** dev **Aprobar con cambios (exploración)** · prod **No aplica (sin objeto)**
- **Responsables:** Karina Oportus (Analista); Vicente Quintero (Coordinador)

| Severidad | Hallazgo | Evidencia |
|---|---|---|
| Medio | Tag ready_for_pull con la tarea en exploración, sin spec ni subtareas siguientes ni comentarios. | centros §1 |
| Medio | La exploración dice «preguntas abiertas: no hay» pero deja decisiones sin resolver: equivalencias de 261 textos de centro contra los 38 oficiales, entidades que no son Centros UC y fechas anómalas; 408 contra 403 registros. | centros §3 |

**Agregar**
- Preguntas abiertas de la exploración y subtareas siguientes · *Responsable:* Karina Oportus (Analista) · *Prioridad:* Media

**Quitar**
- Tag ready_for_pull · *Responsable:* Karina Oportus (Analista) · *Prioridad:* Media

**Hacer**
- Definir clasificación y Data Steward (hoy «Por definir») · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Baja

### 15. Evaluaciones de final de semestre (tarea `86bae65bu`)
- **Estado en ClickUp:** xplore silver · prioridad Alta
- **Sentencia:** dev **Aprobar con cambios (plan)** · prod **No aplica (sin objeto)**
- **Responsables:** Vicente Quintero (Coordinador)

| Severidad | Hallazgo | Evidencia |
|---|---|---|
| Alto | La exploración vence el 3-dic sin asignado y la spec el 4-dic con plantilla vacía; siete subtareas sin asignado y prioridad Alta; sin analista. | evaluaciones §2 |
| Alto | Contiene RUT con resultados de evaluación de docencia y comentarios de estudiantes, con consumidores externos (Portafolio, Comisiones, Decanos); no hay clasificación, RLS ni responsable técnico y la subtarea «Conceder accesos productivos a Portafolio» está sin asignado. | evaluaciones §3, §6 |
| Medio | QA-04 y QA-07 de la plantilla son de otro producto; PK y nombre de tabla sin definir. | evaluaciones §3 |

**Agregar**
- Analista asignado; clasificación y RLS antes de conceder accesos · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Alta

**Quitar**
- Reglas QA ajenas de la plantilla · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Media

**Cambiar**
- Plazos de exploración y spec o reasignar · *Responsable:* Vicente Quintero (Coordinador) · *Prioridad:* Media

## 4. Lo que le toca a cada persona

### Patricio Alarcón (Analista QA)
- [Alta] **Decretos** (agregar): Smoke Test PROD (Sección 8) con veredicto
- [Alta] **Decretos** (agregar): Veredicto en las 4 revisiones QA y nueva revisión tras el cambio de huella (vigencia_por_fecha)
- [Alta] **Personas** (agregar): Veredicto del Smoke Test y nuevo Smoke Test con el cambio de id_nivel_educacional
- [Alta] **Cursos dictados UC** (hacer): Reabrir las subtareas marcadas «complete» sin sustento y repetir QA con las columnas nuevas antes de la entrega a Portafolio (vence 18-dic)
- [Alta] **ref_personas** (agregar): QA DEV formal con veredicto y Smoke PROD
- [Alta] **Presentación en Eventos Académicos** (agregar): Revisión QA completa con puntajes y veredicto tras el Build del 1-dic
- [Alta] **Patentes** (agregar): 5.ª revisión QA con QA-01, QA-05 y QA-06 medidos sobre la tabla actual y Smoke Test PROD
- [Alta] **Contratos** (agregar): Revisión QA con la PK nueva y línea de reconciliación contra Silver con umbral
- [Alta] **Estaciones Regionales UC** (agregar): QA posterior al filtro y a la reincorporación de los 3 roles; Gate y Sección 8
- [Media] **Personas** (hacer): Reabrir QA DEV tras las tres revisiones y resolver los 4 comentarios asignados
- [Media] **Estaciones Regionales UC** (quitar): El puntaje forzado de 55 a 100 (documentar la excepción o reportar el real); tabla paralela `estacion_regional` (verificar)

### Karina Oportus (Analista)
- [Alta] **Decretos** (cambiar): Spec: fuente (join con decrees_dn_current), umbral único de volumen, una sola clasificación, huella con vigencia_por_fecha
- [Alta] **Proyectos (investigación, divulgación y desarrollo)** (agregar): Checklist Definition of Done en QA DEV y revisión QA formal; columnas que faltan según el comentario del 2-dic
- [Alta] **Proyectos de creación artística** (agregar): Respuesta a los 9 pendientes de exploración y la Sección 2 completa
- [Media] **Decretos** (agregar): Fecha de publicación en UC en la documentación
- [Media] **Decretos** (quitar): QA-06 y QA-25 de la spec si están eliminados; el apunte del Build a `security_prueba`
- [Media] **Decretos** (cambiar): Cifras de la documentación (94.425) al conteo real
- [Media] **Proyectos (investigación, divulgación y desarrollo)** (cambiar): Sección 6 y tag de retrabajo coherentes; auditoría al final de la tabla; lógica de institucion_financiadora a una sola versión
- [Media] **Proyectos de creación artística** (quitar): Contradicción sobre limpiar o no los campos string-JSON (decidir una)
- [Media] **Proyectos de creación artística** (cambiar): PK y granularidad a una sola; renombrar rut/dv y agregar auditoría en el objeto Gold
- [Media] **Centros UC** (agregar): Preguntas abiertas de la exploración y subtareas siguientes
- [Media] **Centros UC** (quitar): Tag ready_for_pull

### Víctor Araneda (Analista Senior)
- [Alta] **Decretos** (hacer): Cerrar la incidencia de decretos: solución con Ingeniería y contraste del Coordinador (plazo del Coordinador: viernes 4-dic)
- [Alta] **Patentes** (hacer): Limpieza de columnas sobrantes en prod (caso en curso)
- [Media] **Publicación académica** (cambiar): rut a rut_academico y dv a dv_academico; agregar columnas de auditoría

### Vicente Quintero (Coordinador)
- [Alta] **Decretos** (hacer): Asignar Gate GOBD y QA PROD y reabrir QA DEV
- [Alta] **Decretos** (hacer): Decidir tratamiento del `id_decreto` repetido (nivel A: toca datos personales)
- [Alta] **Personas** (hacer): Detener el paso a PROD hasta implementar tags, RLS, masking y ARCO (decisión de gobernanza)
- [Alta] **Cursos dictados UC** (agregar): Veredicto del Smoke Test y Gate completo
- [Alta] **ref_personas** (agregar): Spec con reglas QA-xx y umbrales; clasificación, RLS y masking; Data Owner y Steward
- [Alta] **ref_personas** (hacer): Decidir qué hacer con IDs inválidos (RUT cortos y prefijo A) y con el sistema de nombramientos del requerimiento; restringir el acceso mientras tanto
- [Alta] **Presentación en Eventos Académicos** (agregar): huella_registro a la spec; Data Owner y Steward
- [Alta] **Presentación en Eventos Académicos** (hacer): Asignar las 8 subtareas y retomar el flujo desde QA DEV
- [Alta] **Patentes** (hacer): Cerrar o asignar QA DEV, Documentación y QA PROD y revisar el Gate
- [Alta] **Contratos** (hacer): Asignar Gate y QA PROD; decidir la clasificación con el Data Owner de personas
- [Alta] **Estaciones Regionales UC** (cambiar): Estado de la tarea al real o completar las subtareas que faltan
- [Alta] **Proyectos (investigación, divulgación y desarrollo)** (hacer): Decidir saltos de línea con Ingeniería antes de seguir; replanificar QA DEV (vence 9-dic), Documentación y Gate (10-dic)
- [Alta] **Proyectos de creación artística** (hacer): Decidir si `codigo_proyecto` con RUT puede quedar sin masking
- [Alta] **Publicación académica** (agregar): Spec Gold en la plantilla actual con PK, clasificación y reglas QA
- [Alta] **Publicación académica** (hacer): Decidir si se rehace desde spec y cómo tratar los autores sin RUT
- [Alta] **Cargos unipersonales de gestión** (hacer): Decidir si la tabla sigue y completar clasificación, Owner y Steward
- [Alta] **Unidades Académicas** (agregar): Data Owner y Data Steward definidos
- [Alta] **Evaluaciones de final de semestre** (agregar): Analista asignado; clasificación y RLS antes de conceder accesos
- [Media] **Personas** (cambiar): Umbral de volumen: 3 % o 5 %, uno solo
- [Media] **Cursos dictados UC** (cambiar): Umbral mínimo de Puntualidad como regla bloqueante
- [Media] **Patentes** (hacer): Cerrar el punto de `publicada` con el Data Owner de DTD
- [Media] **Contratos** (cambiar): Tag ready_for_pull y estado «doc» al estado real
- [Media] **Proyectos (investigación, divulgación y desarrollo)** (agregar): Masking de genero_investigador_principal; Data Steward
- [Media] **Proyectos de creación artística** (agregar): Responsable técnico y Data Steward
- [Media] **Unidades Académicas** (cambiar): Reescribir la spec con una sola tabla de campos y de QA y el alcance del 5-ago (vence 18-dic)
- [Media] **Unidades Académicas** (hacer): Resolver el comentario del 28-jul
- [Media] **Evaluaciones de final de semestre** (quitar): Reglas QA ajenas de la plantilla
- [Media] **Evaluaciones de final de semestre** (cambiar): Plazos de exploración y spec o reasignar
- [Baja] **Centros UC** (hacer): Definir clasificación y Data Steward (hoy «Por definir»)

### Belén Zelada (Analista)
- [Alta] **Personas** (agregar): Tags para id_fondo_pension e id_plan_salud; procedimiento ARCO
- [Alta] **Personas** (quitar): plan_salud y fondo_pension si siguen fuera de alcance (o quitarlos de «Qué NO entra» si entran)
- [Alta] **Personas** (cambiar): Una sola PK y granularidad (id_buk o rut_funcionario) en spec, Build y QA; renumerar criterios QA con ID y renombrar a rut_funcionario/dv_funcionario
- [Alta] **Contratos** (cambiar): Spec, Sección 6 y QA-03 a una sola PK y granularidad; id_contrato BIGINT en ambas tablas
- [Alta] **Contratos** (hacer): Revisar el linaje de jornada_laboral y reabrir QA DEV
- [Alta] **Estaciones Regionales UC** (hacer): Validar los 3 roles corregidos y reincorporarlos o decidir que no entran
- [Media] **Personas** (agregar): Marcar la casilla de estado de la Sección 6 y fecha de publicación en UC
- [Media] **ref_personas** (quitar): Comentarios de ref_paises de esta tarea (moverlos a la de países)
- [Media] **ref_personas** (cambiar): Nombres de columnas al estándar (`rut_persona`/`dv_persona` según el dominio que se defina) y `huello_registro` mal escrito
- [Media] **Contratos** (agregar): Las dos columnas de auditoría de origen a la documentación y fecha de publicación en UC
- [Media] **Contratos** (quitar): Reglas QA sobre columnas eliminadas y el typo `unidad_contratual`
- [Baja] **Estaciones Regionales UC** (agregar): Enlace del notebook de desarrollo

### Ignacio Marín (Analista)
- [Alta] **Cursos dictados UC** (agregar): Columnas nuevas a Sección 6, QA y huella; masking y tag de nombre_estudiante_supervisado; tags de tipo_curso y particularidad_curso
- [Alta] **Presentación en Eventos Académicos** (quitar): Tag ready_for_pull y la «Definición anterior» de la tarea
- [Alta] **Patentes** (agregar): `unidad_academica` y `unidades_academicas_secundarias` a la Sección 6; tag retrabajo_qa; causa del bloqueo escrita
- [Alta] **Cargos unipersonales de gestión** (agregar): Exploración Silver y Spec en la plantilla actual
- [Media] **Cursos dictados UC** (quitar): Tabla paralela `academico.cursos` y la de prueba `security_prueba.cursos_uc_vdp` cuando no las use nadie (verificar con Ingeniería)
- [Media] **Cursos dictados UC** (cambiar): Una sola PK; QA-07 y la spec de fuente_origen a un valor; orden de columnas de auditoría
- [Media] **Presentación en Eventos Académicos** (cambiar): Una sola PK y clasificación; cifras de fechas invertidas
- [Media] **Patentes** (cambiar): Spec QA-01: el conteo real de PK nulas; tag de `genero_inventor_principal` a personal; orden de auditoría (verificar impacto en prod antes)
- [Media] **Cargos unipersonales de gestión** (cambiar): Estado de la tarea a la realidad; rut/dv al sufijo del dominio
- [Media] **Unidades Académicas** (quitar): Plantilla genérica de QA duplicada
- [Baja] **Patentes** (quitar): Fechas «2027» de los retrabajos

### Ingeniería
- [Baja] **Patentes** (quitar): Tabla paralela `academico.patente` (verificar uso)
- [Baja] **Proyectos (investigación, divulgación y desarrollo)** (quitar): Objetos `proyectos_*` paralelos cuando se defina el producto (con Ingeniería)

## 5. Discrepancias y calibración
- **Severidad de la clasificación contradictoria (Decretos, Eventos):** los auditores la pusieron entre crítica y alta. Se adopta **alta**: es un dato verificable con Gobierno antes de publicar tags y no hay evidencia de exposición real.
- **Producto en prod:** Contratos, ref_personas y Cursos aparecen «en prod» según comentarios; los auditores lo trataron como hecho. Se deja como **verificar** (solo se leyó gold_dev; no se consultó prod).
- **Repetidos de `id_decreto`:** los comentarios hablan de 17 casos y la medición del 1-dic dio 128 códigos con más de un RUT; son distintos criterios de conteo: verificar.

## 6. Descartados o corregidos
- Un auditor señaló `gold_dev.funcionario.persona` como objeto paralelo de Personas: **no existe** en el esquema (sí `funcionario.personas` y, de legado, `academico.persona`).
- Las cifras de columnas «faltantes» de Patentes (22 de la spec contra 21 de la documentación) se verificaron leyendo la tarea: son dos columnas.
- Afirmaciones de «datos en prod» o de tablas en `security_prueba` salen de comentarios y notebooks vinculados: no se verificaron en Databricks.

## 7. Condiciones para pasar a producción (B-1 a B-6)
1. **B-1:** Subtareas y estado de la tarea coherentes, con responsable asignado en la madre.
2. **B-2:** QA DEV con checklist completa **después** del último cambio de PK, huella o filtros, con veredicto y puntajes en la Sección 5.
3. **B-3:** Una sola PK, granularidad y clasificación en todas las secciones; PK sin nulos ni duplicados verificada en la tabla.
4. **B-4:** Gate de gobernanza con tags, RLS, masking y ARCO resueltos (o excepción escrita y fechada de quien decide).
5. **B-5:** Smoke Test PROD con veredicto; documentación publicada en UC con fecha.
6. **B-6:** Un solo objeto Gold por producto y normas de nombres cumplidas.

## 8. Reparos, sugerencias y advertencias
**Reparos (lo hecho que debe corregirse)**
- Aprobar o mover de etapa sin cerrar la checklist de QA DEV ni resolver los comentarios asignados.
- Aprobar el Gate «para PROD» con deudas de protección de datos personales.
- Puntajes «forzados» o veredictos aprobados con una regla bloqueante incumplida, sin dejar la excepción escrita.
- Cambiar la PK o la huella sin repetir el QA, y dejar tags en estado `ready_for_pull` sin sustento.
**Sugerencias**
- Una sola fuente de verdad del estado: que una tarea no avance de etapa si sus subtareas anteriores no están completas (regla o automatización de ClickUp, decisión del Coordinador).
- Definir un solo umbral de reconciliación y unificar los nombres de los tags con la checklist.
- Obligar a repetir QA tras cualquier cambio de PK, huella o filtro.
- Limpiar con Ingeniería los objetos paralelos de `gold_dev.academico`.
**Advertencias (riesgos si se avanza sin atenderlo)**
- Personas, Cursos, Patentes y ref_personas llevan datos personales con protección incompleta hacia producción.
- Decretos con incidencia abierta y vigencia congelada: los consumidores reciben datos desactualizados.
- La ley 21.719 exige exactitud y protección del dato personal; un Gate aprobado con deudas no sustituye esa obligación.

## 9. Decisiones que son de otra persona
- **Coordinador (Gobierno de Datos):** clasificación y Gate de Personas, Contratos, Patentes, Decretos, Cursos y ref_personas; Data Owner y Steward faltantes; si `codigo_proyecto` puede ir sin masking; regla de avance de etapa.
- **Ingeniería:** saltos de línea, endpoint de rectificaciones, carga de Silver, objetos paralelos y columnas sobrantes de prod.
- **Data Owners:** tratamiento del `id_decreto` repetido, `publicada` en Patentes, vocabularios.
- **Víctor Araneda:** incidencia de decretos y columnas sobrantes; ordenar las asignaciones.

## 10. Chequeos permanentes del consejo (aplicados)
Aplicables a esta auditoría: **7 (ambientes):** varios productos «en prod» sin verificar → verificar; **11 (sensibilidad):** columnas normales que son indirectas (jornada, género) → verificar con Gobierno; **12 (calidad del paquete):** el paquete resume fichas de otro agente; se contrastó lo decisivo y lo demás queda marcado. Los chequeos 1 a 6, 8 a 10 son propios de la documentación dentro del VDP y no se evaluaron aquí.
