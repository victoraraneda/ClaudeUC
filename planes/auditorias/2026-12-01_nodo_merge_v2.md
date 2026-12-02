# Consejo (modo ligero, 5 auditores): arreglo del nodo de MERGE v2 que elimina columnas sobrantes

2026-12-01 · Solicitado por Victor Araneda · Material: `herramientas/nodo_merge_v2/` (parche, pruebas, `CASOS.md`) · Paquete: `planes/auditorias/paquete_consejo_2026-12-01_nodo_merge_v2.md` (sin datos personales).
Auditores: fidelidad a la fuente, privacidad y sensibilidad, contrato y consumidores, gobierno y estándares, operación y replicabilidad. Sin revisión cruzada. Son el mismo modelo: sus errores pueden correlacionarse. **Esto es insumo para tu decisión y la del Coordinador, no la reemplaza.**
Lo verificable lo comprobé por mi cuenta, con lecturas en prod y con una prueba en dev con tablas de ensayo (borradas al terminar): `herramientas/nodo_merge_v2/verif_consejo_dev.py` y `resultado_verif_consejo.json`.

## 0. Sentencia
| Qué se sentencia | Veredicto |
|---|---|
| **Actualizar por cualquier columna de negocio** (arreglos comparados ordenados), que rellena las columnas nuevas fuera de la huella | **Aprobar con cambios** (avisar el efecto en `fecha_actualizacion`; medir rendimiento) |
| **Eliminar las columnas sobrantes desde el nodo, tal como está** (`DROP_EXTRA = True` por defecto, automático, sin lista ni tope) | **Detener.** Debe ser una acción explícita, con lista de columnas aprobada y un solo `ALTER` |
| **Activar column mapping en `gold_prod.academico.patentes`** | **Detener** hasta verificar lectores externos y hacerlo explícito |
| **Importar el parche a los notebooks de dev** (`designer_data_victor`) | **Aprobar con cambios**: importar solo después de aplicar V-1 a V-3, para que el código que viaje no borre nada por defecto |
| **Paso a producción** | **Detener** hasta cumplir las condiciones V-1 a V-9 y contar con la aprobación escrita del Coordinador y de Ingeniería |

## 1. Hallazgos confirmados
| # | Sev. | Hallazgo | Evidencia / cómo se confirmó |
|---|---|---|---|
| 1 | Crítico | **El DROP es automático y por defecto.** `DROP_EXTRA = True` elimina en la primera corrida en prod, también si el nodo se corre a mano o desde el canvas; solo `DRY_RUN` lo evita. Sin lista de columnas, sin tope y sin confirmación | Diff del nodo; en el historial de dev hay corridas interactivas que escriben. Coinciden los cinco auditores |
| 2 | Crítico | **No hay aprobación de quien debe decidir.** Se eliminan columnas con RUT, correo y sexo: es nivel A (Coordinador de Gobierno) y el despliegue es de Ingeniería; no hay aprobación ni registro de decisión (3 a 5 líneas), y es un caso sin estándar (primera vez) | Decisiones vigentes del paquete; ausencia de registro |
| 3 | Alto | **Una lista `COLUMNAS_GOLD` mal editada borraría columnas legítimas.** La comprobación «no eliminaría nada en dev» es de un momento puntual; solo `DRY_RUN` protege. Llaves, huella y fechas sí están protegidas (el nodo exige que estén en la lista) | Diff; caso 14 de `CASOS.md`. **Matiz del hilo principal:** la protección de llaves y huella viene de las aserciones existentes del nodo, no solo de la prueba simulada |
| 4 | Alto | **Los datos eliminados siguen legibles hasta la purga.** **Verificado en dev:** tras el `DROP COLUMNS`, `SELECT ... VERSION AS OF` devolvió los 3 valores de la columna eliminada. Tras `REORG TABLE ... APPLY (PURGE)` con retención 0 horas y `VACUUM`, el viaje en el tiempo a esa versión dejó de ser posible. Falta responsable, plazo y confirmación de quién la ejecuta | `resultado_verif_consejo.json` (casos 1 y 4); `CASOS.md` riesgo 1 |
| 5 | Alto | **El borrado en lotes de 50 no es atómico.** **Verificado en dev:** si falla el segundo lote quedan 51 de 101 columnas (el primer lote ya se aplicó). Un solo `ALTER ... DROP COLUMNS` con 245 columnas **funciona** y es **atómico** (con una columna inexistente no cambia nada) | `resultado_verif_consejo.json` (casos 5, 5b y 6) |
| 6 | Alto | **Activar column mapping sobre una tabla de producción es un cambio de protocolo** que no se puede deshacer y no se probó con lectores externos (conectores, Delta Sharing, clientes no Databricks). El protocolo de la tabla (lector 3, escritor 7) ya lo soporta, pero eso no cubre a los clientes | `CASOS.md` §3 y riesgo 4 |
| 7 | Alto | **Hay lecturas de las columnas que se eliminarían.** **Verificado en el linaje de columnas (últimos 90 días, solo conteos):** Patentes 747 eventos y 2 lectores; Acuerdos 378 eventos y 1 lector; Sabáticos 94 eventos, 2 tipos de entidad y 8 lectores (con dashboards y consultas sobre la tabla); Secretos y Spin-Offs, 0. El linaje no dice si es `SELECT *` o una columna por nombre | Consulta de hoy a `system.access.column_lineage`; contradice la idea de que «no hay vistas, no hay consumidores» |
| 8 | Alto | **El primer relleno mueve `fecha_actualizacion`** en las filas que se rellenan (3.332 en Patentes): quien cargue de forma incremental por esa fecha reprocesará todo. No se había avisado | Prueba P6 de dev |
| 9 | Medio | **Prueba incompleta de la réplica:** Acuerdos, Secretos y Spin-Offs no se ensayaron con sus datos, y no se probó una falla a mitad de camino ni ejecuciones simultáneas. «Código idéntico» deja sin cubrir justo lo que varía (tabla, llaves y lista de columnas) | `CASOS.md` riesgo 5 |
| 10 | Medio | **Sin registro persistente de lo eliminado en el propio nodo** (imprime 8 nombres y un conteo). **Matiz verificado en dev:** el historial de Delta sí registra la operación `DROP COLUMNS` con todos los nombres, así que queda un rastro durable; falta dejarlo también en la tarea y la bitácora | `resultado_verif_consejo.json` (caso 2b) |
| 11 | Medio | **Consumidores posicionales** (`SELECT *`, `INSERT ... SELECT *`, exportaciones a CSV): cambian el esquema y el orden de columnas | No cubierto en el paquete |
| 12 | Bajo | **Rendimiento:** la condición del MERGE compara todas las columnas en cada corrida; no se midió | Diff |

## 2. Discrepancias y calibración
- **Cuatro auditores calificaron «crítico» el DROP por defecto y la falta de aprobación** (hallazgos 1 y 2): lo mantengo. Matizo que **no es irreversible dentro de la retención** (ver descartados), pero eso es justo la ventana en la que los datos personales siguen legibles (hallazgo 4).
- **Contrato calificó «crítico» la falta de verificación de consumidores externos:** lo bajo a **alto** (hallazgo 7): el linaje muestra lecturas en tres de las cinco tablas y ninguna en dos; es un riesgo concreto, pero medido.
- **Privacidad calificó «crítico» que el DROP no borra los datos:** lo bajo a **alto**: está verificado que `REORG ... APPLY (PURGE)` más `VACUUM` los deja inaccesibles por viaje en el tiempo (no se inspeccionaron los archivos físicos); el riesgo es que nadie lo ejecute.

## 3. Descartados o refutados
- **«`RESTORE` no devuelve las columnas con column mapping» (operación):** refutado en dev: `RESTORE TABLE ... TO VERSION AS OF` devolvió las 245 columnas (la tabla volvió a 246). Es una vía de reversa **dentro de la retención de 168 horas**. En `CASOS.md` escribí «no se pueden recuperar»: era inexacto y se corrige.
- **«`sort_array` puede fallar con arreglos de estructuras o MAP» (fidelidad y operación):** refutado con lectura: los 11 arreglos de las cinco tablas son `array<string>`; no hay `MAP` ni `STRUCT`.
- **«17 de 17 contra 14 casos de `CASOS.md`»:** no es una contradicción: `CASOS.md` agrupa los 17 casos de la prueba en 14 filas y las 75 comprobaciones locales son otra prueba.
- **«El nodo podría eliminar llaves o la huella»:** refutado por las aserciones del propio nodo (`HUELLA` y las llaves deben estar en la lista); ver hallazgo 3.
- **«Verificar si la vista previa del Designer ejecuta el código con `DRY_RUN = False`»:** no verificable sin ejecutar una vista previa; se asume que sí escribe (las corridas interactivas del historial de dev lo hacen).

## 4. Condiciones para pasar de ambiente
| # | Condición |
|---|---|
| V-1 | **Valor seguro por defecto:** `DROP_EXTRA = False` en el código base. La limpieza se hace en una versión explícita, con una **lista `COLUMNAS_A_ELIMINAR`** por tabla (los nombres aprobados). El nodo **nunca elimina una columna que no esté en esa lista**; si hay otras sobrantes solo avisa. Esto también resuelve el hallazgo 3 |
| V-2 | **Un solo `ALTER TABLE ... DROP COLUMNS`** en lugar de lotes (verificado: atómico y funciona con 245 columnas) |
| V-3 | **Column mapping explícito:** parámetro `ACTIVAR_COLUMN_MAPPING = False` por defecto; solo se activa en la versión de limpieza y **después** de verificar los lectores externos de Patentes |
| V-4 | **Aprobación escrita antes del primer DROP en prod:** Coordinador de Gobierno (nivel A) e Ingeniería (despliegue); registro de la decisión en la tarea (3 a 5 líneas con contexto, alternativa descartada y responsable) y entrada en `metodologia/estandares.md` («primera vez») |
| V-5 | **Purga física** como parte del procedimiento, con dueño, orden y fecha: Ingeniería ejecuta, justo después del DROP, `REORG TABLE ... APPLY (PURGE)` y `VACUUM` con la retención ajustada; y confirma por escrito. El procedimiento se probó en dev (hallazgo 4) |
| V-6 | **Aviso a los consumidores antes del DROP** y revisión de los lectores del linaje (Sabáticos, Patentes y Acuerdos), con una ventana de gracia; la reversa dentro de las 168 horas es `RESTORE` |
| V-7 | **Probar los cinco VDP** con su código y los datos de su tabla (incluido el caso de arreglos de Acuerdos) y documentar una falla a mitad de camino y una ejecución simultánea |
| V-8 | **Avisar el efecto en `fecha_actualizacion`** de la primera corrida (Patentes, 3.332 filas) a quien cargue de forma incremental |
| V-9 | **Dejar constancia de lo eliminado** (lista completa, fecha y ejecutor) en la tarea y en la bitácora; el historial de Delta lo registra, pero no basta como único respaldo |

## 5. Reparos, sugerencias y advertencias
**Reparos**
1. Dejé `DROP_EXTRA = True` por defecto: una acción destructiva debe ser explícita.
2. Escribí en `CASOS.md` que las columnas «no se pueden recuperar»: con `RESTORE` sí, dentro de la retención. Se corrige.
3. Presenté «no hay vistas en `gold_prod`» como una señal de seguridad sin haber mirado el linaje, que sí muestra lecturas.
4. Dejé la purga física como «Ingeniería debería… (verificar)» sin dueño ni fecha.

**Sugerencias**
1. Versión 3 del nodo con V-1, V-2 y V-3 (el cambio de código es pequeño y se prueba con los mismos 17 casos más los nuevos).
2. Un `RESTORE` previo ensayado en dev como plan de reversa documentado.
3. Si se quiere limpieza automática futura, que sea una alerta («sobran N columnas») y no un borrado.

**Advertencias**
1. Con el código actual, el tag de producción borra 245, 130, 126, 108 y 2 columnas en la primera corrida, sin aprobación.
2. Mientras no se haga la purga, los datos personales siguen legibles por viaje en el tiempo (Ley 21.719).
3. Hay lectores recientes de las columnas que se eliminarían (Patentes, Acuerdos y Sabáticos).

## 6. Decisiones que son de otra persona
- **Coordinador de Gobierno de Datos:** aprobar la eliminación de columnas con datos personales y la purga (nivel A).
- **Ingeniería:** aprobar y ejecutar el despliegue, activar (o no) column mapping en Patentes, ejecutar la purga física y confirmar los lectores externos.
- **Dueños de los consumidores** (dashboards y consultas de Sabáticos, Patentes y Acuerdos): confirmar que no usan las columnas por nombre.
- **Victor (Senior):** versión 3 del nodo y orden del despliegue.

## 7. Chequeos permanentes (aplicados a este caso)
| # | Resultado |
|---|---|
| 1 | La aprobación debe ser externa y previa (V-4) |
| 2 | Comprobación circular: la prueba de dev usa la lista de columnas del propio VDP como contrato; V-1 la separa en una lista aprobada |
| 3 | Degradación: una edición de `COLUMNAS_GOLD` no debe poder borrar nada (V-1) |
| 4 | Fallo parcial: lotes no atómicos (hallazgo 5, V-2) |
| 5 | Reversibilidad: `RESTORE` dentro de 168 horas, verificado; después, no |
| 6 | Acople datos y documentación: el primer relleno mueve `fecha_actualizacion` (V-8) |
| 7 | Ambientes: el código de dev viaja a prod con `_prod`; el DROP corre con el service principal |
| 8 | Credenciales: no aplica |
| 9 | Datos personales: columnas con RUT, correo y sexo; purga física (V-5) |
| 10 | Replicabilidad: cinco VDP con el mismo nodo (V-7) |
| 11 | Sensibilidad: nivel A (V-4) |
| 12 | Calidad del paquete: una afirmación inexacta («no se pueden recuperar») y una señal mal medida («no hay vistas»); corregidas |
