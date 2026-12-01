# Consejo (modo ligero, 5 auditores): propuesta de tags de protección de datos y de administración de productos

2026-11-30 · Solicitada por Victor Araneda · Material: `documentacion/catalogo_tags_uc.md` (Parte B) y su paquete `planes/auditorias/paquete_consejo_2026-11-30_tags.md` (sin datos, sin correos, sin nombres).
Auditores: fidelidad a la fuente, privacidad y sensibilidad, contrato y consumidores, gobierno y estándares, operación y replicabilidad. Sin revisión cruzada (modo ligero). Son el mismo modelo: sus errores pueden correlacionarse. **Esto es insumo para tu decisión y la del Coordinador, no la reemplaza.**
Por instrucción del usuario, **no se corrigió el catálogo**: primero se ve qué se acepta.

## 0. Sentencia
| Qué se sentencia | Veredicto |
|---|---|
| **La propuesta como lista a adoptar completa** (35 tags) | **Detener.** Hay que reducirla a un núcleo, resolver solapes y quitar lo no verificado (condiciones C-1 a C-10) |
| **Un piloto con un núcleo reducido, en `gold_dev`** | **Aprobar con cambios** (C-1 a C-8 antes de crear nada) |
| **`gold_prod`** | **Detener.** Nada de esto debe tocar producción; además ningún tag propuesto tiene hoy proceso que lo aplique |

## 1. Hallazgos confirmados
Severidad adoptada por el hilo principal (que puede diferir de la de los auditores, ver sección 2).

| # | Sev. | Hallazgo | Evidencia / cómo se confirmó |
|---|---|---|---|
| 1 | Alto | **Siete tags duplican campos de ClickUp** (AT3, AT5, AT6, AT7, AT9, AT10, AT11) sin decidir cuál es la fuente de verdad ni cómo se sincronizan | La tarea `86b8tqvf1` trae los campos «Tipo de producto», «Nivel de Criticidad», «Nivel de gobernanza», «Sistema de origen» y en la spec «Tasa de actualización» y consumidores. B.6.2 lo admite sin resolverlo |
| 2 | Alto | **Solapes con tags que ya existen en el workspace**: `system.general_domain` (vs `dominio`), `system.certification_status` (vs AT6), `sap.PersonalData.*` (vs PT1/PC1), `classification`/`uc_classification` (vs `clasificacion_producto`, ya pendiente en T7), `pii_categoria` | Lista de las 127 políticas leída por CLI el 2026-11-30. No leí los valores ni el uso real de esas políticas |
| 3 | Alto | **Citas de la ley presentadas como hecho sin haber leído el texto**: números de artículo (16, 16 quáter, 15 ter), umbral de 14 años (PT3), obligación de informar transferencias (PT12), «conservación limitada» (PT7) | B.1 admite que el texto no se pudo leer; las tablas B.2 a B.4 lo escriben como si lo estuviera |
| 4 | Alto | **PT14 `nivel_anonimizacion` y PT15 `proteccion_aplicada` son declaraciones que nadie verifica**: un tag que dice `anonimizado` puede sacar una tabla del alcance de la ley por error, y `rls` puede ser falso | Hoy los tags son libres y solo `documentar.py` valida; ningún proceso compara el tag con las políticas reales |
| 5 | Alto | **PT3 `trata_datos_menores` está mal modelado**: la condición de menor es del titular (fila), no de la tabla; un `no` da falsa seguridad. Además `sensibilidad_dato` (C1) no distingue menores ni categorías | Razonamiento sobre la Parte A, C1, y B.2 PT3 |
| 6 | Alto | **Casi ningún tag tiene un consumidor nombrado** (una política ABAC con `has_tag`, un proceso, un informe). Candidatos a decorativos: PT6, PT8, PT10, PT13, PC4, AC2, AT4, AT12 | Ninguna fila de B.2 a B.5 nombra consumidor |
| 7 | Alto | **Sin mecanismo de aplicación ni de sincronización**: no dice quién aplica cada tag (script, VDP, a mano, clasificación automática), cómo se mantiene idempotente ni qué pasa con el desfase ClickUp/catálogo | `documentar.py` hoy fija 10 tags de tabla y 2 de columna (`TAGS_PROD`, `TAGS_COL`) y el registro `productos`/`columnas` tiene columnas fijas: adoptar tags nuevos exige ampliar ambos |
| 8 | Alto | **Los valores cerrados no se imponen**: hoy los tags son libres; solo los **gobernados** sirven para ABAC y limitan valores. No hay decisión de cuáles gobernar | Parte A §3.3 y B.1.2 |
| 9 | Alto | **Sin dueño ni aprobador por tag, sin definiciones y sin prioridad**: no separa lo indispensable para la ley de lo prescindible; solo PT2, PT4 y PT7 nombran al Coordinador | Las definiciones en blanco son **a pedido del usuario**, pero eso bloquea cualquier adopción |
| 10 | Medio | **Datos personales dentro de los propios tags**: `responsable_tecnico` lleva un correo en texto plano; `data_steward_*` y `eipd_referencia` o `valor_centinela` (texto libre) pueden filtrar. Los tags se guardan en texto plano y se replican | Documentación de Databricks (reportada por el lector); T6 de la Parte A |
| 11 | Medio | **Nombres incoherentes**: `proteccion_aplicada` (tabla) frente a `proteccion_columna`; `tipo_identificador` frente a `identificacion_titular`; `titulares_categoria` en plural; sin regla de prefijos | B.2 PT13/PT15, B.3 PC2/PC3 |
| 12 | Medio | **Contradice una decisión vigente**: «los tags de prueba no se tocan», pero PT5 y PT9 «reemplazan» `finalidad` y `evaluacion_impacto`, y PT1, PT4, PT7, PT11 acotan valores de tags de prueba | Parte A, T12 a T17. Los valores reales hoy en la tabla de prueba (verificados por conteo de pares tag-valor) son `interes_legitimo`, `24`, `si`, `no`, `prueba_gestion_academica` y `no_aplica`: el último no calza con `requiere_eipd` (`si`/`no`/`por_evaluar`) |
| 13 | Medio | **Tags de derechos del titular ausentes**: ninguno ubica la columna llave del titular, ni el canal de solicitudes, bloqueo, portabilidad ni incidentes | El esquema `gobernanza` ya tiene `solicitudes_titular` e `incidentes` (CLAUDE.md): **verificar** si esas tablas cubren esto y no hace falta tag |
| 14 | Medio | **Tags que envejecen sin disparador**: AT13 (`fecha_proxima_revision`), AT9, AT1, AT14, AT2 | Nada en el paquete consulta esas fechas o estados |
| 15 | Medio | **Redundancia con Unity Catalog**: AC1 `es_llave` frente a restricciones PK/FK; AC3 `valor_centinela` es texto libre y va mejor en el COMMENT; AT4 `capa` repite el nombre del catálogo; AT12 aplica a Silver, no a Gold | B.4, B.5 (ya marcados «verificar») |
| 16 | Medio | **ODCS se citó con base en un resumen de buscador**, no en su sitio; sostiene PT7, AT7 y AT8 | Cabecera del paquete |
| 17 | Medio | **PT15, PC3 y PT1 no sirven para ABAC por columna** si solo están en la tabla: los tags de tabla no se heredan a columnas | Documentación de Databricks (lector) |
| 18 | Bajo | **Caso Tide sobredimensionado** («lo decisivo»): una sola fuente, escrita por el proveedor, sin métricas de cumplimiento y con una segunda página en 404 | Informe del lector del caso |
| 19 | Bajo | **Faltan permisos y efectos de borrar o renombrar un tag gobernado** (APPLY TAG, ASSIGN, valores huérfanos) | No cubierto en el paquete |

### Agregados por el hilo principal (ningún auditor los vio o los resolví al verificar)
| # | Sev. | Hallazgo |
|---|---|---|
| H1 | Bajo (error propio) | **El conteo está mal: son 35 tags, no 36.** Las filas son 15 + 4 + 14 + 3, pero PC1 es «no crear tag», así que los tags reales de protección en columna son 3. B.6.1 dice 36 (conté el total de filas). Lo señaló el auditor de fidelidad y lo confirmé contando las filas del catálogo |
| H2 | Informativo | **La vigencia de la ley sigue siendo 1 de diciembre de 2026 hasta que se publique la postergación.** El proyecto del Ejecutivo (septiembre de 2026) fue aprobado por el Senado a fines de octubre con fecha 15 de octubre de 2027, y la comisión de Constitución de la Cámara lo aprobó en general el 5 de noviembre; pasó a Hacienda. No encontré publicación en el Diario Oficial. Fuentes: prensa y estudios jurídicos, no el texto oficial |
| H3 | Informativo | **La clasificación automática de Databricks existe en nuestro workspace**: hay tablas de sistema `system.data_classification.*` (resultados, aplicaciones de tags `class.*`, estados por tabla). Resuelve el «no verificable» de PC1 en cuanto a disponibilidad. **No verifiqué qué tablas cubre ni si reconoce el RUT chileno** |

## 2. Discrepancias y calibración
- **«Crítico» de tres auditores** (dos fuentes de verdad con ClickUp; sin mecanismo de aplicación; definiciones en blanco). Los bajo a **alto**: es una propuesta, no un cambio en curso, y no causa daño hasta que se adopte. Se convierten en **condiciones previas a adoptar**, no en razones para descartar la lista.
- **Definiciones en blanco como crítico (gobierno):** no se acepta como hallazgo de falla: fue una instrucción expresa. Se mantiene solo como condición (dueño y aprobador por tag).
- **Fidelidad pide quitar los números de artículo; privacidad pide que se verifique el umbral de edad.** Coinciden. Adopto ambas.
- **«Más de 50 tags por objeto» (contrato y gobierno):** lo bajo a **informativo**. Verificado: hoy la tabla con más tags tiene 8, y aunque se aplicaran las 29 propuestas de tabla más los 10 vigentes serían unos 39 por tabla, bajo el límite de 50. Por columna el máximo hoy es 3. Lo que sí pesa es el costo de mantención, no el límite.
- **Privacidad (crítico en PT14/PT15) frente a operación (alto):** adopto **alto**; la solución común es renombrarlos `declarado_*` o sacarlos hasta que haya una verificación contra políticas reales.

## 3. Descartados o refutados
- **«El límite de 50 tags se superaría» (B.6.1):** refutado con conteos (ver arriba).
- **«La disponibilidad de `class.*` no es verificable»:** parcialmente resuelto (H3). Sigue sin verificarse la cobertura del RUT.
- **«El consejo ya observó identificadores indirectos» (fuente interna no verificable desde el paquete):** el punto está en la sentencia del 2026-11-23 (chequeo 11); aceptado, sin problema.
- **«Tags de tabla sin dueño» para los de la Parte A:** fuera del alcance de esta auditoría.
- **Error del paquete que los agentes heredaron:** el conteo de 36 (H1).

## 4. Condiciones para pasar a un piloto en `gold_dev`
| # | Condición |
|---|---|
| C-1 | **Reducir a un núcleo mínimo.** Candidato (a decidir por ti y el Coordinador): PT1, PT2, PT4, PT7, PC1 (con `class.*`), AT1 y AT11. Lo demás queda en lista de espera |
| C-2 | **Resolver los solapes** leyendo los valores y el uso real de `classification`, `uc_classification`, `pii_categoria`, `system.general_domain`, `system.certification_status` y `sap.PersonalData.*`, antes de crear un tag equivalente |
| C-3 | **Decidir la fuente de verdad ClickUp frente a catálogo** para cada tag duplicado y el sentido de la sincronización |
| C-4 | **Quitar los números de artículo, el umbral de 14 años y toda afirmación de la ley** hasta leer el texto oficial (Diario Oficial) o contrastar con Legal |
| C-5 | **Renombrar PT14 y PT15 como `declarado_*` o sacarlos** hasta tener una verificación contra las políticas reales |
| C-6 | **Nombrar un consumidor por cada tag del núcleo** (qué política, informe o proceso lo usa) |
| C-7 | **Decidir cuáles serán tags gobernados** (los de valores cerrados que alimenten ABAC) y quién tiene permiso para crearlos |
| C-8 | **Dueño, aprobador y definición por cada tag del núcleo.** La clasificación sensible, menor o la base de licitud la fija el Coordinador |
| C-9 | **Unificar nombres y prefijos** (pares de la discrepancia 11) |
| C-10 | **Si se adopta:** ampliar `documentar.py` y el registro (`productos`, `columnas`), y avisar de los UNSET antes de ejecutar |

## 5. Reparos, sugerencias y advertencias
**Reparos (a corregir o no repetir)**
1. Conté 36 tags cuando son 35 y lo afirmé como cifra (H1). Contar antes de afirmar.
2. Puse artículos de la ley y un umbral de edad en las tablas como hechos, cuando el propio B.1 decía que no se pudo leer el texto. Lo que no se verificó va marcado «verificar» dentro de la propia celda.
3. Describí el caso Tide como «lo decisivo» siendo una sola fuente del proveedor.
4. La búsqueda no logró un caso de éxito independiente y la propuesta dependió de documentación de proveedores y de la Parte A: debí decirlo al inicio de la respuesta, no solo en B.1.

**Sugerencias**
1. Obtener el texto oficial de la ley (PDF del Diario Oficial del 2024-12-13) para verificar artículos, categorías y plazos; o pedírselo a Legal. Si me lo pasas, lo reviso.
2. Probar la clasificación automática en una tabla de `gold_dev` (solo lectura sobre `system.data_classification.results`) para ver si reconoce el RUT.
3. Partir por los tags que ya existen en la tabla de prueba (`contiene_datos_personales`, `base_licitud`, `retencion_meses`): tienen valores reales, no hay que inventar nada.
4. Dejar fuera de los tags lo que va mejor en el COMMENT (`valor_centinela`) o en restricciones (llaves).

**Advertencias**
1. Si se avanza sin atender C-3, el catálogo y ClickUp divergirán y habrá dos «verdades».
2. Un tag declarativo sin verificación puede dar falsa seguridad frente a la ley (PT14, PT15, PT3).
3. La ley entraría en vigencia el 2026-12-01 salvo que se publique antes la postergación; no hay certeza hoy.
4. `responsable_tecnico` con correo seguirá en texto plano en los tags mientras no se defina un correo de área.

## 6. Decisiones que son de otra persona
- **Coordinador de Gobierno de Datos:** qué es dato sensible o de menores; lista de bases de licitud; plazos de conservación; si `class.*` reemplaza a un tag propio; el núcleo mínimo.
- **Legal / Delegado de protección de datos (si existe):** el texto exacto de la ley y su aplicación a la universidad; el registro de actividades de tratamiento.
- **Ingeniería:** crear tags gobernados y sus permisos; ampliar el registro y los sincronizadores.
- **Victor (Senior):** fuente de verdad ClickUp frente a catálogo, nombres y prefijos, y orden del piloto.

## 7. Chequeos permanentes
| # | Chequeo | Resultado |
|---|---|---|
| 1 | ¿La aprobación es real? | No aplica a una propuesta; el núcleo requerirá aprobación del Coordinador fuera de la fuente editable (C-8) |
| 2 | Comprobaciones circulares | Riesgo en PT14/PT15: el tag se compara consigo mismo (hallazgo 4) |
| 3 | Degradación | Cambiar un tag a `anonimizado` o `publico` sin freno podría bajar protección: debe pedir re-aprobación |
| 4 | Fallo parcial y estado | No aplica aún (sin mecanismo, hallazgo 7) |
| 5 | Reversibilidad | Si se renombra, hay UNSET (C-10); guardar el valor anterior |
| 6 | Acople datos y documentación | Los tags no obligan a re-ejecutar la carga; no verificado para tablas con RLS |
| 7 | Ambientes | Nada en `gold_prod`; el producto existente (`fact_decreto`) no se tocó |
| 8 | Credenciales | No aplica |
| 9 | Escáner de PII y textos libres | Hallazgo 10: correos en tags y tags de texto libre (`valor_centinela`, `eipd_referencia`, `finalidad_codigo`) |
| 10 | Replicabilidad | Hallazgo 7 |
| 11 | Sensibilidad de los casos | Identificadores indirectos (PC2, PT13): requiere definición del Coordinador, marcado «verificar con Gobierno» |
| 12 | Calidad del paquete | El paquete tenía un error de conteo (H1) y atribuía a la ley lo que no se leyó (hallazgo 3) |
