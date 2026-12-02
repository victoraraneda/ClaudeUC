# Revisión de casos del nodo de MERGE v3 (2026-12-01)

Qué se revisó antes de aprobar y cómo se comprobó. «Dev» = prueba real en serverless con tablas de ensayo en `gold_dev.security_prueba` y el código de **cada uno de los cinco VDP** (las tablas se borraron al terminar; no se tocaron tablas reales ni prod). «Local» = `test_parche.py`. «Lectura» = consulta de solo lectura. Historial: la v2 fue juzgada por el consejo (`planes/auditorias/2026-12-01_nodo_merge_v2.md`); esta v3 aplica V-1 a V-3.

## 1. Casos del comportamiento
| # | Caso | Resultado esperado | Cómo se comprobó | Resultado |
|---|---|---|---|---|
| 1 | Versión base (parámetros por defecto) con sobrantes | **No elimina nada**; avisa cuántas sobran | Dev: P1 y `*-1` en las cinco tablas | OK |
| 2 | Lista aprobada pero `DROP_EXTRA = False` | No elimina (la limpieza es explícita) | Dev: P2; Local | OK |
| 3 | Limpieza con `DRY_RUN` | No cambia esquema ni versión | Dev: P3; Local | OK |
| 4 | Limpieza real en una tabla sin column mapping (Patentes) con `ACTIVAR_COLUMN_MAPPING = True` | Activa `name`, elimina las 245 aprobadas con **un solo ALTER**, ignora un nombre inexistente, deja una columna sobrante no aprobada, mismas filas y datos | Dev: P6, P7 | OK |
| 5 | La misma limpieza con `ACTIVAR_COLUMN_MAPPING = False` | Falla antes de escribir y no cambia nada | Dev: P4; Local | OK |
| 6 | La lista aprobada incluye una columna del contrato | Falla antes de escribir | Dev: P5; Local | OK |
| 7 | Limpieza en las cinco tablas, con su código (2, 126, 108, 130 y 245 sobrantes; mapping `id` salvo Patentes) | Elimina las aprobadas con un solo ALTER, deja el contrato, mismas filas y datos | Dev: `*-2` | OK (5 de 5) |
| 8 | Segunda corrida | Sin actualizaciones, inserciones, borrados ni nuevo DROP | Dev: P8 y `*-3` | OK |
| 9 | Columnas nuevas fuera de la huella vacías (caso de `unidad_academica` en Patentes) | El MERGE las rellena (3.332 filas) | Dev: P9 | OK |
| 10 | Un campo cambia sin cambiar la huella | Se actualizan solo las filas afectadas | Dev: P10, P11 | OK |
| 11 | Arreglos con otro orden y mismos elementos (cinco tablas, 11 columnas de arreglo) | No se actualiza ninguna fila | Dev: P12 y `*-4` | OK |
| 12 | Arreglo con elementos distintos | Sí se actualiza | Dev: P13 | OK |
| 13 | Filas que salen de la fuente y vuelven | Se borran y se insertan (comportamiento existente) | Dev: P14 | OK |
| 14 | La entrada pierde una columna esperada, o trae llaves duplicadas | El nodo falla antes de escribir | Dev: P15, P16 | OK |
| 15 | **Secretos Comerciales: las fechas van en `COLUMNAS_GOLD` y el VDP las entrega en NULL** | No cuentan como cambio: sin actualizaciones espurias | Dev: `secretos-1` a `secretos-3` (con control negativo) | OK |
| 16 | El parche se aplica a los cinco notebooks, compila, es idempotente; la versión de limpieza trae la lista; una tabla ausente del archivo de limpieza falla | Sí | Local: 130 comprobaciones | OK |
| 17 | Bloque de sobrantes con un `spark` simulado: solo elimina lo aprobado, un solo ALTER, protege llaves, huella y fechas | Sí | Local | OK |

Resultado de la prueba en dev: **37 de 37 casos OK** (`resultado_prueba_dev.json`).

## 2. Hallazgos de la revisión
- **Corregido en la v2 (antes del consejo):** un arreglo que solo cambiaba de orden contaba como cambio; ahora se compara ordenado.
- **Corregido en la v3 (hallado por la prueba de los cinco VDP):** en **Secretos Comerciales**, `fecha_creacion` y `fecha_actualizacion` están dentro de `COLUMNAS_GOLD` y el VDP las entrega en NULL (nodo `prepare_5`). La condición nueva del MERGE comparaba también esas fechas y habría **actualizado todas las filas en cada corrida**, moviendo `fecha_actualizacion` a todo. **Control negativo:** con una versión sin la corrección, la prueba reproduce el fallo (15 filas actualizadas en cada corrida y datos distintos). Ahora esas dos fechas se excluyen de la comparación.
- **Error de mi prueba (corregido):** una expectativa de 5 filas fue 6, porque una patente con dos inventores ocupa dos filas (llave id + RUT).

## 3. Lo verificado sobre las tablas reales (solo lectura)
| Revisión | Resultado |
|---|---|
| ¿`COLUMNAS_GOLD` + 2 fechas = columnas de la tabla en dev? | Sí, en las cinco: el nodo no eliminaría nada en dev |
| ¿Qué quedaría en prod tras la limpieza? | Las mismas columnas que dev; se eliminarían 245 (Patentes), 2 (Sabáticos), 126 (Acuerdos), 108 (Secretos) y 130 (Spin-Offs); la lista propuesta está en `limpieza_prod_propuesta_2026-12-01.json` |
| Particiones, clustering, restricciones o Change Data Feed en prod | Ninguno |
| Row filters o column masks en prod | Ninguno |
| Vistas en `gold_prod` que lean esas tablas | Ninguna, **pero el linaje de 90 días muestra lecturas de las columnas sobrantes** (Patentes 747 eventos y 2 lectores; Acuerdos 378 y 1; Sabáticos 94 y 8; Secretos y Spin-Offs, 0) |
| Tipos de columna | Sin `MAP` ni `STRUCT`; los 11 arreglos son `array<string>` |
| Column mapping en prod | `id` en Sabáticos, Acuerdos, Secretos y Spin-Offs; **ninguno en Patentes** |

## 4. Verificaciones del consejo en dev (`verif_consejo_dev.py`)
- Tras `DROP COLUMNS`, `SELECT ... VERSION AS OF` **sigue mostrando los datos eliminados** hasta que se purguen.
- `REORG TABLE ... APPLY (PURGE)` con retención de 0 horas y `VACUUM` dejan inaccesible esa versión.
- `RESTORE` a la versión previa **sí devuelve las columnas** dentro de la retención (168 horas).
- El historial de Delta registra la operación `DROP COLUMNS` con los nombres eliminados.
- Un solo `ALTER` con 245 columnas funciona y es **atómico**; el borrado en lotes de 50 no lo es (por eso la v3 usa un solo `ALTER`).

## 5. Riesgos que quedan (no se pueden cerrar con pruebas en dev)
1. **Aprobación (V-4):** la versión de limpieza solo puede publicarse con la aprobación escrita del Coordinador (nivel A) y de Ingeniería, y el registro de la decisión.
2. **Purga física (V-5):** tras el `DROP`, los datos personales siguen legibles por viaje en el tiempo hasta que Ingeniería ejecute `REORG ... APPLY (PURGE)` y `VACUUM`; falta dueño y fecha.
3. **Consumidores (V-6):** hay lecturas recientes de las columnas sobrantes (Patentes, Acuerdos y Sabáticos); hay que avisar y verificar si usan columnas por nombre o `SELECT *`.
4. **Column mapping en Patentes:** cambio de protocolo irreversible; falta verificar lectores externos antes de publicar la versión de limpieza.
5. **`fecha_actualizacion` (V-8):** el primer relleno de las columnas nuevas de Patentes mueve la fecha en 3.332 filas; avisar a quien cargue de forma incremental.
6. **Falla a mitad de camino y ejecuciones simultáneas:** con un solo `ALTER` el borrado es atómico; la concurrencia del job no se probó.
