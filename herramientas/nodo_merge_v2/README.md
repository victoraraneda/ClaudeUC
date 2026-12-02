# Nodo de MERGE v3: limpieza explícita de columnas sobrantes y actualización por cualquier columna

Contexto (2026-12-01): los VDP de Patentes, Sabáticos, Acuerdos de Transferencia, Secretos Comerciales y Spin-Offs usan el mismo nodo python de MERGE incremental
(lista cerrada `COLUMNAS_GOLD`). Ese nodo solo agrega columnas (`ADD COLUMNS`) y nunca elimina las de versiones anteriores, así que en `gold_prod` quedaron
columnas viejas (Patentes 245, Spin-Offs 130, Acuerdos 126, Secretos 108, Sabáticos 2). Además el MERGE solo actualiza una fila si cambia la huella.
La v2 eliminaba sobrantes automáticamente; el consejo (`planes/auditorias/2026-12-01_nodo_merge_v2.md`) la detuvo y esta **v3** aplica sus condiciones V-1 a V-3.

| Archivo | Qué hace |
|---|---|
| `parchar_nodo_merge.py` | Lee un `.designer.ipynb` (JSON) y escribe otro con el nodo parchado (encabezado YAML y código generado). Sin `--limpieza` genera la **versión base** (no elimina nada); con `--limpieza archivo.json` genera la **versión de limpieza**. No escribe en Databricks. Idempotente. |
| `limpieza_prod_propuesta_2026-12-01.json` | **Propuesta** (sin aprobar) de columnas a eliminar por tabla, solo nombres: las columnas de `gold_prod` que no están en `COLUMNAS_GOLD` ni son las dos fechas (245, 2, 126, 108 y 130). Requiere la aprobación del Coordinador y de Ingeniería antes de usarse. |
| `test_parche.py` | Pruebas locales sin Spark (130 comprobaciones sobre los 5 notebooks). |
| `prueba_dev_v3.py` | Prueba real en dev (serverless) con tablas de ensayo y **los cinco códigos de VDP** (37 casos). Resultado en `resultado_prueba_dev.json`. |
| `verif_consejo_dev.py` | Verificación de afirmaciones del consejo sobre `DROP COLUMNS` (viaje en el tiempo, historial, `RESTORE`, `REORG`/`VACUUM`, atomicidad). Resultado en `resultado_verif_consejo.json`. |
| `CASOS.md` | Revisión de casos, hallazgos, verificaciones y riesgos que quedan. |

Uso base: `python parchar_nodo_merge.py --entrada "<VDP>.designer.ipynb" --salida "<VDP parchado>.designer.ipynb"`
Uso limpieza: `python parchar_nodo_merge.py --entrada ... --salida ... --limpieza limpieza_aprobada.json` (json `{"academico.patentes": ["col1", ...]}`; si la tabla no está en el archivo, falla).
Luego importar con `databricks workspace import ... --format JUPYTER --overwrite`.

## Qué cambia en el nodo (v3)
1. **Tres parámetros al inicio**, con valores seguros:
   - `DROP_EXTRA = False`: por defecto **no elimina nada**; solo avisa cuántas columnas sobran fuera de `COLUMNAS_GOLD`.
   - `COLUMNAS_A_ELIMINAR = []`: lista cerrada de nombres aprobados. **Una columna que no esté en la lista nunca se elimina**, aunque falte en `COLUMNAS_GOLD`. Si la lista incluye una columna del contrato (o las fechas), el nodo falla antes de escribir.
   - `ACTIVAR_COLUMN_MAPPING = False`: si la tabla no tiene column mapping, solo se activa (modo `name`) con `True`; con `False` y una limpieza pedida, el nodo falla antes de escribir. Es un cambio de protocolo que no se deshace.
2. **Un solo `ALTER TABLE ... DROP COLUMNS`** con todas las aprobadas (atómico; verificado).
3. El MERGE actualiza si cambia la huella **o cualquier columna de negocio** (null-safe; los arreglos se comparan ordenados). `fecha_creacion` y `fecha_actualizacion` no cuentan como cambio (las pone el nodo; en Secretos Comerciales vienen en `COLUMNAS_GOLD` y el VDP las entrega en NULL).
4. La limpieza es una **versión explícita** (`DROP_EXTRA = True`, `ACTIVAR_COLUMN_MAPPING = True` y la lista aprobada) que se publica una vez; después se vuelve a la base. Con la lista ya aplicada, volver a correrla no hace nada.

## Estado (2026-12-01)
- Versión 3 lista: pruebas locales **130 de 130** y prueba real en dev **37 de 37 casos OK** (los cinco VDP, con la limpieza y sin ella).
- La prueba de los cinco VDP encontró un error real de la v2: en Secretos Comerciales (fechas dentro de `COLUMNAS_GOLD`, entregadas en NULL por el VDP) la condición nueva habría actualizado **todas las filas en cada corrida**. Corregido; una prueba de control sin la corrección reproduce el fallo (15 filas actualizadas en cada corrida).
- **No se ha importado nada** a los notebooks ni se ha desplegado. Falta: tu OK para importar la **versión base** a `designer_data_victor`; la aprobación escrita del Coordinador y de Ingeniería para la **versión de limpieza** (V-4); el procedimiento de purga física (`REORG ... APPLY (PURGE)` y `VACUUM`), el aviso a los consumidores y la verificación de lectores externos de Patentes (V-5, V-6, V-8, V-9).
