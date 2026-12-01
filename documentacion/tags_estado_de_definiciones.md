# Tags de Unity Catalog: qué está definido y qué falta

2026-11-30 · Victor Araneda · Para verificar. Resume `documentacion/catalogo_tags_uc.md` (catálogo completo) y la auditoría del consejo (`planes/auditorias/2026-11-30_propuesta_tags_proteccion_y_administracion.md`).

**Cómo leerlo.** «Definido» significa que hay una decisión escrita tuya (con fecha) o una regla del manual UC v0.2. Ninguna de las entradas de `metodologia/estandares.md` sobre tags (E-09 a E-13) está confirmada por el Coordinador: todas están «por confirmar» y E-12 está «pendiente de definir». Aquí «definición» es el texto que explica qué significa cada tag; **hoy no existe para ningún tag salvo las notas que se indican**.

## 1. Lo que ya está definido
| Tema | Qué se decidió | Quién y cuándo | Fuente |
|---|---|---|---|
| Formato de valores | Vocabularios controlados en `snake_case`, sin tildes | Victor, 2026-11-17 | P-28; E-09 |
| Nombre de los tags de steward | `data_steward_producto` y `data_steward_origen` (no `steward_*`); `data_steward_producto` con formato `DDC - Analista QA` | Victor, 2026-11-11 | P-17; E-11 |
| Responsable técnico | Va con el correo, no con el nombre | Victor, 2026-11-17 | E-11 |
| Clasificación de tabla y de columna | `clasificacion_producto` (tabla) y `sensibilidad_dato` (columna) son distintas y no se cruzan | Manual UC v0.2 y Victor, 2026-11-11 | E-10 |
| Valores de `clasificacion_producto` | `publico`, `interno`, `confidencial` | Victor, 2026-11-17 | E-09 |
| Valores de `sensibilidad_dato` | `normal`, `personal`, `sensible` | Victor, 2026-11-17 | E-09 |
| Valores de `origen_descripcion` | `especificacion`, `generada_por_ia`, `curada_manualmente`; `generada_por_ia` solo para Silver y Bronze | Manual y Victor | E-09, E-10 |
| Solapes con el prototipo de la Ley 21.719 | Prevalecen los del manual (`sensibilidad_dato`, `data_owner`, `responsable_tecnico`); se descartan `pii_clase`, `dueno_producto`, `custodio_tecnico` y `responsable` (columna) para este flujo; los tags de prueba no se tocan | Victor, 2026-11-11 | P-17 |
| Gobierno de los tags | Se crearán como **tags gobernados** | Victor, 2026-11-11 (aún sin ejecutar) | P-17 |
| `subdominio` | `snake_case`, vocabulario abierto que crece (hoy `investigacion`, `productividad_academica`, `docencia`); su ausencia es advertencia | Victor, 2026-11-17 | E-12 (pendiente de definir por Gobierno) |
| Alcance | Solo `gold_dev`; el paso a prod lo hace Ingeniería | Reglas del proyecto | CLAUDE.md |
| Registro | `gold_dev.gobernanza.productos` y `.columnas` (creadas el 2026-11-17) | Victor | P-15, P-17 |
| Quién arma los CSV | El Coordinador de Gobierno | Victor, 2026-11-11 | P-15 |

## 2. Tags que se usan hoy (12): qué tienen y qué les falta
| Tag | Nivel | Nombre | Valores | Definición escrita | Dueño o aprobador | Lo que falta |
|---|---|---|---|---|---|---|
| `dominio` | tabla | sí | vocabulario de dominios sin lista cerrada | no | no | Lista de dominios y quién la aprueba. Choca con la política de sistema `system.general_domain` |
| `subdominio` | tabla | sí | abierto | no | no | Quién lo define y con qué vocabulario (E-12) |
| `data_owner` | tabla | sí | texto libre (cargo o área) | solo «se asigna por producto» | el Data Owner de cada producto | Formato único del texto |
| `data_steward_producto` | tabla | sí | `DDC - Analista QA` | no | no | La spec de ClickUp lo llama `data_steward`: alinear |
| `data_steward_origen` | tabla | sí | texto; `Múltiples fuentes` si hay varias | sí (manual) | no | Alinear con `data_steward` de la spec |
| `responsable_tecnico` | tabla | sí | correo | no | no | Hoy es un correo personal en texto plano: decidir si pasa a un correo de área |
| `clasificacion_producto` | tabla | sí | sí (3) | sí (breve) | no | Quién aprueba los niveles; decidir frente a `classification` y `uc_classification` (T7) |
| `origen_descripcion` | tabla y columna | sí | sí (3) | no | no | Nada técnico; falta su definición |
| `fecha_validacion_descripcion` | tabla | sí | fecha | no | no | Qué fecha es y quién la fija |
| `tarea_origen` | tabla | sí | enlace de ClickUp | no | no | Nada técnico; falta su definición |
| `sensibilidad_dato` | columna | sí | sí (3) | sí (breve) | el Coordinador | La spec de ClickUp la llama `clasificacion_dato` (y «Tag de clasificación»): fijar un nombre. Quién clasifica los identificadores indirectos |

## 3. Decisiones que faltan (y de quién son)
| # | Decisión | De quién | Dónde se arrastra |
|---|---|---|---|
| D-1 | **RESUELTA 2026-11-30:** `data_steward_producto`, `data_steward_origen` y `sensibilidad_dato`; falta corregir la plantilla de la spec de ClickUp. Era: nombre único de los tags de steward y de clasificación de dato | Victor y Coordinador | Catálogo, sección 3.1 |
| D-2 | Confirmar los 16 estándares de `metodologia/estandares.md` (E-09 a E-13 son los de tags) | Coordinador | Pauta de la reunión del 2026-11-30 |
| D-3 | **RESUELTA 2026-11-30:** se mantiene `clasificacion_producto`; Ingeniería decide la convivencia. Era: `clasificacion_producto` frente a `classification` y `uc_classification` (valores `publico`, `interno_uc`, `confidencial_uc`) | Coordinador y Victor | P-17 punto 3 |
| D-4 | Qué tags serán gobernados y quién puede crearlos | Ingeniería y Coordinador | P-17; pauta punto 7 |
| D-5 | Quién aprueba los niveles y cada cambio de vocabulario | Coordinador | Pauta punto 8; E-13 |
| D-6 | Quién define `subdominio` y su vocabulario | Coordinador | E-12 |
| D-7 | Si los tags de protección de datos (`pii_clase`, `finalidad`, `base_licitud`…) conviven con los del manual o se reemplazan, y su alcance | Coordinador y Victor | P-17; pauta punto 6 |
| D-8 | Correo de área en vez de correo personal en `responsable_tecnico` | Victor y Coordinador | Auditoría, hallazgo 10 |
| D-9 | Fuente de verdad entre ClickUp y el catálogo para los 7 tags de administración que duplican campos de ClickUp, y sentido de la sincronización | Victor | Auditoría, C-3 |
| D-10 | Cuántos y cuáles tags de la propuesta se adoptan (núcleo mínimo) | Victor y Coordinador | Auditoría, C-1 |
| D-11 | Qué se considera dato sensible o de menores; lista de bases de licitud; plazos de conservación | Coordinador (con Legal) | Auditoría, sección 6 |
| D-12 | Qué hacer con los tags de prueba: dejarlos, reemplazarlos por los propuestos o descartarlos | Victor | Auditoría, hallazgo 12 |
| D-13 | Definir el SLA de entrega (condiciona `sla_frescura`) | Victor | Skill `resumen-daily` |

## 4. Verificaciones que faltan
| # | Qué verificar | Cómo |
|---|---|---|
| V-1 | **Hecho el 2026-11-30:** leí el texto oficial de la Ley 21.719 (Diario Oficial 2024-12-13). Verificados: sensibles (art. 2 g), menores (art. 16 quáter), bases de licitud (arts. 12 y 13), conservación (art. 3 c), deber de información (art. 14 ter). Quedan sin buscar: EIPD (art. 15 ter), transferencias (arts. 27 a 29), decisiones automatizadas y los plazos de las sanciones | Texto extraído del PDF con `pypdf` |
| V-2 | Qué cubre la clasificación automática (`system.data_classification.*`) y si reconoce el RUT chileno | Lectura de `system.data_classification.results` sobre una tabla de `gold_dev` |
| V-3 | Valores y uso real de las políticas de tags existentes (`classification`, `uc_classification`, `pii_categoria`, `system.general_domain`, `system.certification_status`, `sap.PersonalData.*`) | `tag-policies` por CLI (solo lectura) |
| V-4 | Los valores reales de los campos de ClickUp (tipo de producto, criticidad, nivel de gobernanza): hoy solo leí una tarea | Lectura de más tareas de *Productos base* |
| V-5 | Si las tablas `gobernanza` (`solicitudes_titular`, `incidentes`) ya cubren los derechos del titular y no hacen falta tags nuevos | Lectura de su esquema |
| V-6 | Estado de la postergación de la ley (hoy vigente el 2026-12-01 salvo publicación) | Diario Oficial, `senado.cl`, `camara.cl` |

## 5. Propuesta nueva (35 tags): en qué está
- **Estado:** propuesta, nada adoptado ni creado. El consejo sentenció: lista completa, detener; piloto con un núcleo en `gold_dev`, aprobar con cambios; producción, detener.
- **Núcleo candidato (mi sugerencia, a decidir, D-10):**
| Tag | Qué le falta antes de usarse |
|---|---|
| `contiene_datos_personales` (PT1) | Definición, dueño, consumidor. Ya existe en la tabla de prueba |
| `trata_datos_sensibles` (PT2) | Qué es «sensible» (D-11), consumidor |
| `base_licitud` (PT4) | Lista cerrada de bases (D-11), dueño. Ya existe en la tabla de prueba (valor `interes_legitimo`) |
| `retencion_meses` (PT7) | Plazos por tipo de dato (D-11); acción al vencer. Ya existe en la tabla de prueba (valor `24`) |
| tipo de dato personal con `class.*` (PC1) | V-2: ¿cubre el RUT? |
| `estado_ciclo_vida` (AT1) | Valores, quién lo cambia |
| `estado_documentacion` (AT11) | Valores y sincronización con la etiqueta `sin_doc` de ClickUp |
- **Los otros 28 tags** quedan en lista de espera. Los tres renombrados `declarado_*` (PT14, PT15, PC3) y los siete que duplican ClickUp necesitan decisión previa (D-9, D-12).
- **Condiciones del consejo que siguen abiertas:** C-1 (núcleo), C-2 (solapes), C-3 (fuente de verdad), C-6 (consumidor por tag), C-7 (gobernados), C-8 (dueño y definición), C-10 (ampliar `documentar.py` y el registro). Ya aplicadas en el catálogo: C-4 (quitar artículos), C-5 (renombrar `declarado_*`), C-9 en parte (unificar nombres).

## 6. Para la reunión con Vicente Quintero
Los puntos D-1, D-2, D-3, D-4, D-5, D-6, D-7 y D-8 son los de la pauta (`planes/pauta_reunion_vicente_quintero_2026-11-30.md`, sección 2). D-9 a D-13 son tuyos o requieren al Coordinador más adelante.

## 7. Para que verifiques
Si algo de «lo ya definido» (sección 1) no es como lo decidiste, o falta una decisión que ya tomaste, dímelo y lo corrijo. En particular confirma: que `data_steward_producto` quedó con el formato `DDC - Analista QA`, que los vocabularios en `snake_case` siguen vigentes y que el `data_owner` sigue siendo texto libre.
