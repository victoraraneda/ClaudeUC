# Catálogo de tags de los productos de datos (tablas y columnas)

Armado el 2026-11-30 desde tres fuentes, solo con lecturas: la especificación de una tarea real de ClickUp (`86b8tqvf1`, estaciones_regionales), el manual UC v0.2 con las decisiones locales (`planes/pendientes_e_incongruencias.md`, P-17/P-28; `.claude/skills/documentar-producto-uc/`) y los tags que hoy existen en `gold_dev` (`information_schema.table_tags` y `column_tags`, solo nombres y conteos).

**Definición:** se llena solo si alguna fuente la dice (se indica cuál). Lo demás queda **en blanco** para completarlo después. Los valores permitidos y las decisiones ya tomadas se anotan aparte, porque no son lo mismo que la definición.

Estado: **vigente** = lo usa el flujo de documentación; **en spec** = aparece en la tarea de ClickUp pero con otro nombre; **prueba** = tag del prototipo de protección de datos (Ley 21.719), no se toca; **descartado** = decidido no usar en el flujo.

## 1. Tags de tabla

| # | Tag | Valores permitidos | Definición | Fuente de la definición | Estado | Aplicado hoy en `gold_dev` | Observaciones |
|---|---|---|---|---|---|---|---|
| T1 | `dominio` | vocabulario del dominio (`academico`, etc.), snake_case | | | vigente | 3 tablas | En la tarea de ClickUp es un campo «Dominio de datos» |
| T2 | `subdominio` | abierto, snake_case (`investigacion`, `productividad_academica`, `docencia`) | | | vigente (sin definir) | ninguna | Su ausencia es solo advertencia; quién lo define y con qué vocabulario está sin resolver |
| T3 | `data_owner` | texto (cargo o área) | Se asigna por producto | Manual UC v0.2 | vigente | 3 tablas | Prevalece sobre `dueno_producto` |
| T4 | `data_steward_producto` | texto, formato `DDC - Analista QA` | | | vigente | 3 tablas | El manual lo llama `steward_producto`; en la tarea de ClickUp aparece como «Data Steward del producto» y también como `data_steward` en el bloque de tags |
| T5 | `data_steward_origen` | texto; `Múltiples fuentes` si el objeto tiene varias fuentes | En objetos multi-fuente vale `Múltiples fuentes` y el desglose va en `detalle_fuentes` | Manual UC v0.2 | vigente | 3 tablas | El manual lo llama `steward_origen` |
| T6 | `responsable_tecnico` | correo | | | vigente | 3 tablas | Debe ir con correo, no con nombre (E-11). Prevalece sobre `custodio_tecnico` |
| T7 | `clasificacion_producto` | `publico`, `interno`, `confidencial` | Clasifica la **tabla**; es independiente de `sensibilidad_dato`, que clasifica cada dato | Skill documentar-producto-uc | vigente | 3 tablas | Se superpone con los tags gobernados `classification` y `uc_classification` (valores `publico`, `interno_uc`, `confidencial_uc`): sin decidir |
| T8 | `origen_descripcion` | `especificacion`, `generada_por_ia`, `curada_manualmente` | | | vigente | 3 tablas | `generada_por_ia` solo para Silver y Bronze, nunca Gold |
| T9 | `fecha_validacion_descripcion` | fecha | | | vigente | ninguna | |
| T10 | `tarea_origen` | enlace de la tarea de ClickUp | | | vigente | 3 tablas | |
| T11 | `estado` | | | | prueba | 1 tabla (`estudiantes.cursos`) | Valor visto: `produccion` |
| T12 | `base_licitud` | | | | prueba | 1 tabla (sandbox) | Modelo de protección de datos (Ley 21.719) |
| T13 | `finalidad` | | | | prueba | 1 tabla (sandbox) | Ídem |
| T14 | `retencion_meses` | | | | prueba | 1 tabla (sandbox) | Ídem |
| T15 | `evaluacion_impacto` | | | | prueba | 1 tabla (sandbox) | Ídem |
| T16 | `decisiones_automatizadas` | | | | prueba | 1 tabla (sandbox) | Ídem |
| T17 | `contiene_datos_personales` | | | | prueba | 1 tabla (sandbox) | Ídem |
| T18 | `dueno_producto` | | | | descartado | 1 tabla (sandbox) | Reemplazado por `data_owner` (decisión 2026-11-11) |
| T19 | `custodio_tecnico` | | | | descartado | 1 tabla (sandbox) | Reemplazado por `responsable_tecnico` (decisión 2026-11-11) |

## 2. Tags de columna (atributo)

| # | Tag | Valores permitidos | Definición | Fuente de la definición | Estado | Aplicado hoy en `gold_dev` | Observaciones |
|---|---|---|---|---|---|---|---|
| C1 | `sensibilidad_dato` | `normal`, `personal`, `sensible` | Clasifica cada **dato** (columna); es independiente de `clasificacion_producto` | Skill documentar-producto-uc | vigente | 67 columnas de 3 tablas | En la tarea de ClickUp la misma clasificación se llama `clasificacion_dato` (y la columna «Tag de clasificación»). Un RUT es `personal` como mínimo |
| C2 | `origen_descripcion` | `especificacion`, `generada_por_ia`, `curada_manualmente` | | | vigente | 67 columnas de 3 tablas | Mismo vocabulario que el de tabla |
| C3 | `clasificacion_dato` | `normal`, `personal` (en la spec) | | | en spec | ninguna | Es el nombre que usa la tarea de ClickUp; en Unity Catalog el tag vigente es `sensibilidad_dato` (ver incongruencias) |
| C4 | `pii_clase` | `ninguno`, `identificador`, `personal` (prueba) | | | descartado | 6 columnas (sandbox) | Reemplazado por `sensibilidad_dato` (decisión 2026-11-11) |
| C5 | `responsable` | | | | descartado | 6 columnas (sandbox) | Reemplazado por `data_owner` |
| C6 | `rol_columna` | | | | prueba | 2 columnas (sandbox) | |
| C7 | `pk` | marca sin valor | | | solo en el sincronizador | ninguna | Lo agrega `campos_parser.py` del proyecto `clickup_databricks_sync` (no se usa). La llave primaria ya está en la sección «Llaves e identificadores» de la spec |

## 3. Cosas que se ven al cruzar las fuentes
1. **Nombres distintos para lo mismo** entre la tarea de ClickUp y Unity Catalog: `data_steward` (bloque de tags de la tarea) frente a `data_steward_producto` y `data_steward_origen`; `clasificacion_dato` (tarea) frente a `sensibilidad_dato` (manual y catálogo). Hay que fijar un nombre.
2. **Tags de la ficha que no están como tag:** la tarea trae «Tasa de actualización», «Momento de actualización», RLS y column masking, que hoy no tienen tag.
3. **Tags gobernados existentes en el workspace** (no aplicados en estas tablas): `classification`, `uc_classification`, `pii_categoria`, `uc_data_type`, `particion_por`. Los tags de este catálogo siguen siendo libres: el catálogo acepta cualquier valor y solo `documentar.py` valida los vocabularios.
4. **Cobertura:** la lectura de ClickUp fue de una sola tarea (`86b8tqvf1`); los tags aplicados hoy se leyeron en todo `gold_dev`. No revisé las demás tareas de *Productos base*: si otras especificaciones usan otros tags, no están aquí.

## 4. Para completar
Las celdas de definición en blanco son las de T1, T2, T4, T6, T8, T9, T10, C2 y todas las de prueba. Cuando quieras, las vamos llenando; las de prueba (T11 a T17, C6) dependen de qué se decida sobre el modelo de la Ley 21.719.

---

# PARTE B. Tags propuestos (2026-11-30): propuesta, nada adoptado

Estado de todo lo de esta parte: **propuesta** para el consejo y para Gobierno de Datos. Ningún tag de aquí existe en Unity Catalog ni se ha pedido crearlo. La columna «Definición» queda en blanco para completarla después; «Para qué serviría» es mi razonamiento con su fuente.

## B.1 Qué encontré y qué no (límites de la búsqueda)
- **No encontré un caso de éxito independiente** que muestre una política de protección de datos con tags implementada y medida. Lo que hay: documentación oficial de Databricks y Microsoft, los estándares abiertos de data products (ODPS) y de contratos de datos (ODCS), y **un caso de proveedor** (Tide con Atlan, escrito por Atlan, sin métricas de cumplimiento).
- Lo que sí se desprende de esas fuentes y apoya las propuestas:
  1. **Databricks ya clasifica datos personales con tags de sistema `class.*`** (nombre de persona, correo, teléfono, dirección, fecha de nacimiento, salud, biométricos, etnia, opinión política, afiliación sindical y otros), aplicados automáticamente a columnas. Conviene **reutilizarlos y no inventar un tag propio por cada tipo de dato personal**. En nuestro workspace existen tablas de sistema `system.data_classification.*` (verificado 2026-11-30), así que la función está disponible; **no verifiqué qué tablas cubre ni si reconoce el RUT chileno**. Los prefijos `system.`, `class.`, `sap.` y `ai.` son reservados.
  2. **Los tags gobernados** limitan claves y valores a los permitidos, y son los únicos que sirven para políticas de acceso por atributos (ABAC: máscara de columna y filtro de filas) con `has_tag` y `has_tag_value`. Un tag de tabla **no se hereda a las columnas**: la política mira el tag directo de la columna.
  3. **Los tags se guardan como texto plano** y pueden replicarse: no deben llevar valores sensibles. Esto afecta hoy a `responsable_tecnico`, que lleva un correo personal.
  4. **Caso Tide (una sola fuente, escrita por el proveedor Atlan, sin métricas de cumplimiento; una segunda página dio 404):** el equipo dice haber acordado con el área Legal **qué cuenta como dato personal** (glosario único) antes de etiquetar, porque las definiciones cambiaban según quién las listara. Es un indicio, no una prueba.
  5. **ODPS** trae `status` (`proposed`, `draft`, `active`, `deprecated`, `retired`), `version`, `domain`, `type` (`sourceAligned`, `aggregate`, `consumerAligned`) y responsables como miembros con rol (`owner`, `data steward`). **No** tiene campos de clasificación, SLA, retención ni privacidad. **ODCS** (leído solo por resumen de buscador, no en su sitio) sí: clasificación por propiedad (ejemplo `public`, `restricted`, `confidential`) y SLA con propiedades como latencia, retención, frecuencia y disponibilidad, con un «driver» (`regulatory`, `analytics`, `operational`).
  6. **Microsoft (guía de adopción de Purview):** cada dominio de gobierno es dueño de sus etiquetas de sensibilidad, clasificación y retención; el glosario y la taxonomía de etiquetas son comunes. La página advierte que parte de Purview está siendo retirada.
  7. **En nuestro workspace ya hay 127 políticas de tags** (leídas con la CLI). Entre ellas hay de sistema que se superponen con lo propuesto: `system.general_domain` (dominio), `system.certification_status` (certificación), `sap.PersonalData.*` (datos personales según SAP) y las propias `classification`, `uc_classification`, `pii_categoria`, `uc_data_type` y `particion_por`. **Antes de crear un tag nuevo hay que ver si ya existe uno equivalente.**
- **Ley 21.719 (Chile)**, según fuentes secundarias (KPMG, Segpres, estudios de abogados, Garrigues); **no pude leer el texto de la ley** (LeyChile no entrega el articulado a mis herramientas), así que **la numeración de artículos y el umbral de edad quedan sin verificar y se quitaron de las tablas**: bases de licitud (consentimiento, ejecución de contrato, obligación legal, interés legítimo, defensa de derechos); datos sensibles con consentimiento expreso salvo excepciones; consentimiento de menores por sus representantes (las fuentes secundarias hablan de menores de 14 años); derechos de acceso, rectificación, supresión, oposición, portabilidad y bloqueo; evaluación de impacto antes de un tratamiento de alto riesgo; notificación de vulneraciones a la Agencia; informar transferencias internacionales; delegado de protección de datos dentro del modelo de prevención (voluntario). **Vigencia (verificado 2026-11-30 con prensa y estudios jurídicos, no con el texto oficial): sigue siendo el 1 de diciembre de 2026 hasta que se publique la postergación. El proyecto del Ejecutivo (septiembre de 2026) lo aprobó el Senado a fines de octubre con fecha 15 de octubre de 2027, y la comisión de Constitución de la Cámara lo aprobó en general el 5 de noviembre; está en Hacienda, sin publicación en el Diario Oficial.** Registro de actividades de tratamiento y plazos de conservación: **no encontré qué dice la ley**; las propuestas sobre eso son de diseño propio.

## B.2 Tags de tabla propuestos: protección de datos
| # | Tag propuesto | Valores propuestos | Definición | Para qué serviría | Fuente o razón | Relación con lo existente | Núcleo candidato | Consumidor | Dueño y aprobador |
|---|---|---|---|---|---|---|---|---|---|
| PT1 | `contiene_datos_personales` | `si`, `no` | | Marcar qué tablas entran al alcance de la ley y permitir políticas por tabla | Ley 21.719; ya existe en la tabla de prueba | Es el de prueba T17, con valores acotados | sí | | |
| PT2 | `trata_datos_sensibles` | `si`, `no` | | Las categorías sensibles exigen consentimiento expreso salvo excepciones y más protección (artículo por verificar) | Ley 21.719 (fuentes secundarias, texto no leído) | Nuevo. Quién define «sensible» es del Coordinador | sí | | |
| PT3 | `trata_datos_menores` | `si`, `no` | | Avisar que la tabla puede contener datos de niños, niñas y adolescentes, que tienen reglas propias de consentimiento (umbral de edad y artículo por verificar). **Ojo:** la condición de menor es del titular (fila), no de la tabla: un `no` no garantiza ausencia | Ley 21.719 (fuentes secundarias, texto no leído) | Nuevo. Condición de menor por fila: **verificar** si conviene resolverlo con una columna de datos y no con un tag | no | | |
| PT4 | `base_licitud` | `consentimiento`, `ejecucion_contrato`, `obligacion_legal`, `interes_legitimo`, `defensa_derechos` | | Dejar escrito con qué base se trata el dato; acreditarla es del responsable | Ley 21.719 (KPMG, Segpres); ya existe en prueba | Es el de prueba T12 (valor actual en la tabla de prueba: `interes_legitimo`). Lista cerrada por confirmar con el Coordinador | sí | | |
| PT5 | `finalidad_codigo` | código de un registro de finalidades (por definir) | | Enlazar la tabla con la finalidad del tratamiento sin escribir texto libre en el tag | Diseño propio; ya existe `finalidad` en prueba | Propuesta de reemplazo de `finalidad` (T13); los tags de prueba no se tocan: decidir. Depende de un registro de finalidades que no existe | no | | |
| PT6 | `titulares_categoria` | `estudiantes`, `academicos`, `funcionarios`, `externos` (puede ir más de uno) | | Saber de quiénes son los datos, para atender solicitudes de los titulares | Diseño propio | Nuevo | no | | |
| PT7 | `retencion_meses` | número entero | | Plazo de conservación fijado por la política, para borrado o anonimización | Se supone el principio de conservación limitada (**no encontré qué dice la ley sobre plazos**); ODCS (resumen de buscador): la retención es una propiedad de SLA | Es el de prueba T14. Quién fija el plazo: Gobierno | sí | | |
| PT8 | `accion_fin_retencion` | `eliminar`, `anonimizar`, `archivar` | | Qué hacer al vencer el plazo | Diseño propio | Nuevo | no | | |
| PT9 | `requiere_eipd` | `si`, `no`, `por_evaluar` | | La evaluación de impacto es previa a tratamientos de alto riesgo (artículo por verificar) | Ley 21.719 (fuente secundaria, texto no leído) | Propuesta de reemplazo de `evaluacion_impacto` (T15), pero los tags de prueba no se tocan: decidir. El valor actual en la tabla de prueba es `no_aplica`, que no calza con `si`/`no`/`por_evaluar` | no | | |
| PT10 | `eipd_referencia` | identificador del documento | | Enlazar la tabla con su evaluación hecha | Diseño propio | Nuevo | no | | |
| PT11 | `decisiones_automatizadas` | `si`, `no` | | Marcar tratamientos con decisiones automatizadas | Ya existe en prueba | Es el de prueba T16 | no | | |
| PT12 | `transferencia_internacional` | `si`, `no` | | Las fuentes secundarias dicen que hay que informar las transferencias internacionales (por verificar en el texto) | Ley 21.719 (fuente secundaria, texto no leído) | Nuevo | no | | |
| PT13 | `identificacion_titular` | `directa`, `indirecta`, `ninguna` | | Saber si la tabla permite ubicar a una persona (por RUT o por combinación de campos) para atender derechos del titular | Diseño propio | Nuevo | no | | |
| PT14 | `declarado_nivel_anonimizacion` | `identificado`, `seudonimizado`, `anonimizado` | | Distinguir tablas con datos reales de las de pruebas o publicables. **Es una declaración: nada la verifica**; un `anonimizado` erróneo podría sacar una tabla del alcance de la ley. Necesita un criterio del Coordinador | Diseño propio | Nuevo. Renombrado `declarado_*` por el consejo (C-5); o sacarlo hasta tener verificación | no | | |
| PT15 | `declarado_proteccion_aplicada` | `rls`, `masking`, `rls_masking`, `ninguna` | | Dejar visible qué mecanismo se declaró para la tabla; la spec ya declara RLS y column masking. **Nada verifica que exista la política real**; un tag de tabla tampoco sirve para ABAC por columna (no se hereda) | Spec de la tarea de ClickUp (secciones RLS y Column Masking) | Nuevo. Renombrado `declarado_*` por el consejo (C-5). Hoy no es tag | no | | |

## B.3 Tags de columna propuestos: protección de datos
| # | Tag propuesto | Valores propuestos | Definición | Para qué serviría | Fuente o razón | Relación con lo existente | Núcleo candidato | Consumidor | Dueño y aprobador |
|---|---|---|---|---|---|---|---|---|---|
| PC1 | tipo de dato personal | **no crear tag propio**: usar los `class.*` de Databricks (`class.name`, `class.email_address`, `class.phone_number`, `class.street_address`, `class.date_of_birth`, `class.health_data`, etc.) | | Evitar duplicar una clasificación que el catálogo ya detecta y mantiene | Documentación de Databricks | Es lo contrario de `pii_clase` (descartado). La función existe en nuestro workspace (tablas `system.data_classification.*`). **Verificar** qué cubre y que reconozca el RUT chileno (no aparece en la lista de tags regionales) | sí | | |
| PC2 | `tipo_identificador` | `directo`, `indirecto`, `ninguno` | | Distinguir el RUT o el nombre (directos) de datos que identifican combinados (carrera + año + sede); `sensibilidad_dato` no lo dice | Diseño propio; punto ya observado por el consejo (identificadores indirectos) | Nuevo, complementa a `sensibilidad_dato` | no | | |
| PC3 | `declarado_proteccion_columna` | `mascara`, `hash`, `tokenizada`, `ninguna` | | Que una política ABAC use `has_tag_value` para enmascarar por tag y no columna por columna | Documentación de Databricks (ABAC) | Nuevo. Renombrado `declarado_*` por coherencia con PT15 (C-5, C-9). Para ABAC debe ser tag gobernado. La spec ya declara masking en columnas de RUT | no | | |
| PC4 | `fuente_dato_personal` | `proporcionado_titular`, `derivado`, `tercero` | | Saber de dónde viene el dato, necesario para informar al titular | Diseño propio; **no verificado en la ley** | Nuevo, de baja prioridad | no | | |

## B.4 Tags de tabla propuestos: administración de los productos
| # | Tag propuesto | Valores propuestos | Definición | Para qué serviría | Fuente o razón | Relación con lo existente | Núcleo candidato | Consumidor | Dueño y aprobador |
|---|---|---|---|---|---|---|---|---|---|
| AT1 | `estado_ciclo_vida` | `propuesto`, `borrador`, `activo`, `obsoleto`, `retirado` | | Saber qué productos se pueden usar en desarrollos nuevos | ODPS (`status`) | Nuevo. Distinto del estado de la tarea de ClickUp | sí | | |
| AT2 | `version_producto` | texto, ejemplo `1.0.0` | | Identificar la versión del contrato del producto | ODPS (`version`) | Nuevo | no | | |
| AT3 | `tipo_producto` | los valores de ClickUp («Tabla base» y otros; **verificar la lista**) | | Distinguir tabla base, producto refinado y vista | Campo «Tipo de producto» de la tarea | Nuevo como tag; hoy está solo en ClickUp | no | | |
| AT4 | `capa` | `bronze`, `silver`, `gold` | | Filtrar el catálogo por capa sin depender del nombre del catálogo | Arquitectura medallion del proyecto | **Verificar** si aporta algo: el catálogo ya lo dice en su nombre | no | | |
| AT5 | `criticidad` | `alta`, `media`, `baja` | | Priorizar atención de incidentes y revisiones | Campo «Nivel de Criticidad» de la tarea | Nuevo como tag; hoy está solo en ClickUp | no | | |
| AT6 | `nivel_gobernanza` | los valores de ClickUp (hoy «Sin evaluar» y otros; **verificar**) | | Saber si el producto ya pasó el gate de gobernanza | Campo «Nivel de gobernanza» de la tarea | Se solapa con la política de sistema `system.certification_status`: **verificar** | no | | |
| AT7 | `frecuencia_actualizacion` | `diaria`, `semanal`, `mensual`, otras | | Dejar visible la tasa de actualización que la spec ya declara | Spec («Tasa de actualización»); ODCS (SLA: frecuencia) | Nuevo como tag | no | | |
| AT8 | `sla_frescura` | por definir | | Compromiso de actualización. **El SLA del equipo no está definido** | ODCS (SLA: latencia y frecuencia) | Reservado hasta definir el SLA | no | | |
| AT9 | `consumidores` | lista de sistemas cliente (`pa`, `saga`, `sipa`, …) | | Saber a quién avisar antes de un cambio de tipo o de nombre | Campo «Consumidor(es)» de la tarea; necesidad vista en los informes de impacto | Nuevo. Mantenerlo al día es costoso: ver quién lo mantiene | no | | |
| AT10 | `sistema_origen` | nombre del sistema (Banner, BUK, Airtable VRIP, …) | | Trazabilidad a la fuente, sin depender del linaje | Campo «Sistema de origen» de la tarea | Se solapa con `data_steward_origen` y con el linaje: **verificar** si hace falta | no | | |
| AT11 | `estado_documentacion` | `sin_documentar`, `borrador`, `verificado` | | Medir cobertura de documentación; hoy se usa la etiqueta `sin_doc` en ClickUp | Sección 6 de la spec; etiqueta `sin_doc` | Nuevo | sí | | |
| AT12 | `version_reglas_carga` | versión de las reglas de silver, ejemplo `v2` | | Saber con qué reglas de limpieza se cargó la tabla | Reglas de carga a Silver v2 (1.9: registrar la versión) | Nuevo; se aplicaría a tablas silver, no a gold | no | | |
| AT13 | `fecha_proxima_revision` | fecha | | Forzar la revisión periódica de clasificación y plazos | Diseño propio (Purview: cada dominio mantiene sus etiquetas) | Nuevo | no | | |
| AT14 | `producto_sucesor` | nombre técnico del producto | | Orientar la migración cuando un producto pasa a `obsoleto` (por ejemplo `estudiantes` a `estudiante`) | Migración a VDP en curso | Nuevo | no | | |

## B.5 Tags de columna propuestos: administración
| # | Tag propuesto | Valores propuestos | Definición | Para qué serviría | Fuente o razón | Relación con lo existente | Núcleo candidato | Consumidor | Dueño y aprobador |
|---|---|---|---|---|---|---|---|---|---|
| AC1 | `es_llave` | `pk`, `fk`, `ninguna` | | Marcar llaves para QA y contraste; hoy solo está en la spec | Sección «Llaves e identificadores» de la spec; el sincronizador usaba `pk` | **Verificar**: Unity Catalog tiene restricciones de llave primaria; un tag puede ser redundante | no | | |
| AC2 | `columna_auditoria` | `si`, `no` | | Distinguir las cinco columnas de auditoría estándar de las de negocio | Convención de columnas de auditoría del proyecto | Nuevo, de baja prioridad | no | | |
| AC3 | `valor_centinela` | valor y significado (por ejemplo, la fecha 2999-12-31) | | Advertir a los consumidores de valores especiales en la columna | Spec y QA de `estaciones_regionales` (fecha centinela) | **Cuidado:** es texto libre en un tag; verificar si va mejor en el COMMENT | no | | |

## B.6 Observaciones del autor sobre la propuesta (corregidas tras el consejo del 2026-11-30)
1. Son **35 tags** (15 de tabla y 3 de columna en protección de datos; 14 de tabla y 3 de columna en administración). PC1 no es un tag nuevo (usa `class.*`). Antes decía 36 por error.
2. Más tags no es mejor: cada uno hay que mantenerlo. El límite de 50 por objeto **no es un problema hoy** (la tabla con más tags tiene 8; con todas las propuestas de tabla serían unos 39), pero el costo de mantención sí.
3. Varias de administración (AT3, AT5, AT6, AT7, AT9, AT10, AT11) **duplican información que ya está en ClickUp**. Hay que decidir la fuente de verdad y el sentido de la sincronización antes de copiarla al catálogo.
4. `responsable_tecnico` con correo en un tag es un dato personal en texto plano: pendiente definir si pasa a un correo de área.
5. Los tags de valores cerrados que alimenten políticas de acceso (ABAC) tienen que ser **tags gobernados**; los libres no limitan valores.
6. Ninguna propuesta depende de datos reales; todo es sobre nombres y valores.
7. Las columnas «Núcleo candidato», «Consumidor» y «Dueño y aprobador» se agregaron tras el consejo (condiciones C-1, C-6 y C-8): «Núcleo candidato» es mi sugerencia; las otras dos están en blanco para llenarlas.
