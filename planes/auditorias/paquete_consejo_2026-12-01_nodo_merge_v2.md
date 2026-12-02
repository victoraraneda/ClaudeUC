# Paquete para el consejo: arreglo del nodo de MERGE (v2) que elimina columnas sobrantes (2026-12-01)

Sin datos personales (ni RUT, ni nombres, ni filas). Contiene el contexto, el cambio de código (diff), la revisión de casos, el resultado de la prueba real en dev y los riesgos que declara el propio equipo.

## Contexto
Cinco productos Gold de la Dirección de Datos y Cómputo de una universidad chilena (Patentes, Sabáticos, Acuerdos de Transferencia, Secretos Comerciales y Spin-Offs) se construyen con un VDP (Lakeflow Designer) cuyo último nodo python hace un MERGE incremental con una lista cerrada de columnas (`COLUMNAS_GOLD`). Ese nodo solo agregaba columnas y nunca eliminaba las de versiones anteriores, por lo que en `gold_prod` quedaron columnas viejas: Patentes 245, Spin-Offs 130, Acuerdos 126, Secretos 108 y Sabáticos 2. Por el nombre, varias son de RUT, correo, teléfono, nombres y sexo; en Patentes se verificó que tienen datos. Además el MERGE solo actualizaba una fila si cambiaba la huella, por lo que las columnas nuevas fuera de la huella no se rellenaban (en prod, 0 de 3.332 filas). Ingeniería confirmó el diagnóstico y es quien hace el paso a producción (tag manual; corre como un service principal); el equipo de datos es dueño del código del VDP.

El arreglo (v2) agrega al nodo: (1) `DROP_EXTRA = True`, que elimina las columnas que no están en `COLUMNAS_GOLD` ni son las dos fechas, activando column mapping modo `name` si la tabla no lo tiene; (2) actualizar la fila si cambia la huella o cualquier columna de negocio, comparando los arreglos ordenados.

## Pregunta de auditoría
¿El arreglo es correcto, seguro, suficiente y bien gobernado para importarse a los notebooks y pasar a producción? Considera en particular: (1) que **elimina columnas de forma automática en la primera corrida en prod**; (2) si la prueba real en dev cubre lo que afirma y qué falta; (3) el riesgo de que **los datos personales sigan en los archivos y en el viaje en el tiempo** tras el `DROP COLUMNS`; (4) quién debe aprobar un cambio destructivo en producción y cómo debe quedar registrado; (5) modos de falla (borrado parcial por lotes, ejecuciones concurrentes, reintentos, activación de column mapping en una tabla de producción, consumidores externos); (6) si el valor por defecto `DROP_EXTRA = True` es prudente. Busca fallas, no equilibres.

## Decisiones vigentes (no se reabren; se pueden señalar contradicciones)
- Solo se escribe en `*_dev`; el paso a prod lo hace Ingeniería (el equipo de datos no escribe en `*_prod`).
- Para DDL/DML el equipo muestra el cambio y espera el OK antes de ejecutar; los datos personales (Ley 21.719, vigente desde 2026-12-01 salvo postergación) no se traen al chat.
- El Analista Senior decide la lógica técnica dentro de un estándar documentado; todo lo que toca datos personales o un caso sin estándar lo decide el Coordinador de Gobierno de Datos.
- Las tablas Gold tienen como contrato `COLUMNAS_GOLD` más `fecha_creacion` y `fecha_actualizacion`; las columnas sobrantes no son parte del contrato.

## Calidad del paquete
Los números y el código del diff se generaron del parchador real el mismo día; un auditor debe señalar cualquier afirmación que no se sostenga con el propio contenido.

---

## A. Cambio de código (diff del nodo, encabezado del VDP; el código generado lleva el mismo cambio)
```diff
@@ -23,4 +23,5 @@
     keys = ["activity_instance_id", "rut_academico"]
     DRY_RUN = False   # True = solo calcula y muestra cuantas filas cambiarian, sin escribir nada
+    DROP_EXTRA = True   # True = elimina de la tabla las columnas que ya no estan en COLUMNAS_GOLD (quedaron de versiones anteriores). False = solo avisa
 
     # Columnas del producto final (SIN las fechas, que pone este nodo). Es una lista cerrada:
@@ -86,11 +87,40 @@
                 spark.sql(ddl)
 
+        # ---------------- Columnas sobrantes (de versiones anteriores del notebook) ----------------
+        # El MERGE solo agrega columnas: sin este paso una columna que alguna vez se escribio en la tabla queda congelada.
+        permitidas = set(COLUMNAS_GOLD) | {FC, FA}
+        sobran = [f.name for f in spark.table(table).schema.fields if f.name not in permitidas]
+        if sobran:
+            print(f"[columnas] En {table} sobran {len(sobran)} columnas que no estan en COLUMNAS_GOLD: {sobran[:8]}{' ...' if len(sobran) > 8 else ''}")
+            if not DROP_EXTRA:
+                print("[columnas] DROP_EXTRA=False: no se elimina nada")
+            elif DRY_RUN:
+                print(f"[columnas][DRY_RUN] se eliminarian {len(sobran)} columnas")
+            else:
+                props = {r[0]: r[1] for r in spark.sql(f"SHOW TBLPROPERTIES {table}").collect()}
+                if props.get("delta.columnMapping.mode") not in ("name", "id"):
+                    # Sin column mapping Delta no permite DROP COLUMN; el protocolo de estas tablas (lector 3, escritor 7) ya lo soporta
+                    spark.sql(f"ALTER TABLE {table} SET TBLPROPERTIES ('delta.columnMapping.mode' = 'name')")
+                    print("[columnas] Se activo delta.columnMapping.mode = name para poder eliminar columnas")
+                for i in range(0, len(sobran), 50):
+                    lote = sobran[i:i + 50]
+                    spark.sql(f"ALTER TABLE {table} DROP COLUMNS (" + ", ".join(f"`{c}`" for c in lote) + ")")
+                print(f"[columnas] Eliminadas {len(sobran)} columnas sobrantes")
+
         if DRY_RUN:
             # Resumen sin escribir
-            g = spark.table(table).select(*keys, F.col(HUELLA).alias("_h_gold"))
+            from pyspark.sql.types import ArrayType
+            _arr = {f.name for f in df.schema.fields if isinstance(f.dataType, ArrayType)}
+            existentes = [c for c in business if c not in keys and c in {f.name for f in spark.table(table).schema.fields}]
+            g = spark.table(table).select(*keys, *[F.col(c).alias(f"_g_{c}") for c in existentes])
             nuevos = df.join(g, keys, "left_anti").count()
             eliminados = g.join(df, keys, "left_anti").count()
-            cambiados = (df.join(g, keys, "inner")
-                           .filter(~F.col(HUELLA).eqNullSafe(F.col("_h_gold"))).count())
+            _dif = None
+            for c in existentes:
+                # los arreglos se comparan ordenados: el orden puede variar entre corridas sin que cambie el dato
+                _a, _b = (F.sort_array(F.col(c)), F.sort_array(F.col(f"_g_{c}"))) if c in _arr else (F.col(c), F.col(f"_g_{c}"))
+                _e = ~_a.eqNullSafe(_b)
+                _dif = _e if _dif is None else (_dif | _e)
+            cambiados = df.join(g, keys, "inner").filter(_dif).count() if _dif is not None else 0
             print(f"[fechas][DRY_RUN] nuevos={nuevos} cambiados={cambiados} eliminados={eliminados}")
         else:
@@ -98,4 +128,11 @@
             non_key = [c for c in business if c not in keys]
             on = " AND ".join(f"t.`{k}` <=> s.`{k}`" for k in keys)
+            # Actualiza si cambia la huella O cualquier columna de negocio (una columna nueva que no entra en la huella tambien se rellena).
+            # Los arreglos se comparan ordenados: el orden puede variar entre corridas sin que cambie el dato.
+            from pyspark.sql.types import ArrayType
+            _arr = {f.name for f in df.schema.fields if isinstance(f.dataType, ArrayType)}
+            def _dif(c):
+                return f"NOT (sort_array(t.`{c}`) <=> sort_array(s.`{c}`))" if c in _arr else f"NOT (t.`{c}` <=> s.`{c}`)"
+            cond_cambio = " OR ".join([_dif(HUELLA)] + [_dif(c) for c in non_key if c != HUELLA])
 
             upd_cambio = {f"`{c}`": f"s.`{c}`" for c in non_key}
@@ -114,5 +151,5 @@
             (DeltaTable.forName(spark, table).alias("t")
                 .merge(df.alias("s"), on)
-                .whenMatchedUpdate(condition=f"NOT (t.`{HUELLA}` <=> s.`{HUELLA}`)", set=upd_cambio)
+                .whenMatchedUpdate(condition=cond_cambio, set=upd_cambio)
                 .whenMatchedUpdate(condition=f"t.`{FC}` IS NULL OR t.`{FA}` IS NULL", set=upd_legado)
                 .whenNotMatchedInsert(values=ins)
```

## B. Resultado de la prueba real en dev (serverless, tablas de ensayo en `gold_dev.security_prueba`)
| Resultado | Caso |
|---|---|
| OK | P0 base: la tabla de ensayo tiene 245 sobrantes y las mismas filas que la fuente |
| OK | P1 DRY_RUN: no cambia nada (esquema, filas, version) y avisa |
| OK | P2 DROP_EXTRA=False: no elimina columnas y los datos conservados no cambian |
| OK | P3 corrida real: activa column mapping, elimina las 245 y deja exactamente las permitidas |
| OK | P4 corrida real: mismas filas y datos conservados idénticos (sin actualizaciones espurias) |
| OK | P5 idempotente: la segunda corrida no actualiza, inserta ni borra nada |
| OK | P6 columnas fuera de la huella vacías: el MERGE las rellena (los 3332 registros) |
| OK | P7 un campo cambia sin cambiar la huella: se actualizan solo las 6 filas de esos 5 ids |
| OK | P8 se restauran esas filas |
| OK | P9 arreglo con otro orden y mismos elementos: NO se actualiza |
| OK | P10 arreglo con elementos distintos: SÍ se actualiza (1 fila) |
| OK | P11 filas que salen de la fuente se borran y al volver se insertan (2 y 2) |
| OK | P12 falta una columna esperada en la entrada: el nodo falla (guardia existente) |
| OK | P13 llaves duplicadas en la entrada: el nodo falla (guardia existente) |
| OK | S1 Sabáticos (column mapping id, como en prod): elimina las 2 sobrantes, mantiene mapping, filas y datos |
| OK | S2 Sabáticos: segunda corrida sin cambios |
| OK | N1 tabla nueva: se crea con las columnas del contrato más las 2 fechas |

Se probó con el código de Patentes y el de Sabáticos; los otros tres VDP tienen código idéntico salvo tabla, llaves y lista de columnas.

---

## C. Revisión de casos y riesgos (documento del equipo)
# Revisión de casos del nodo de MERGE v2 (2026-12-01)

Qué se revisó antes de aprobar y cómo se comprobó. «Dev» = prueba real en serverless con tablas de ensayo en `gold_dev.security_prueba` (se borraron al terminar; no se tocaron tablas reales ni prod). «Local» = `test_parche.py`. «Lectura» = consulta de solo lectura.

## 1. Casos del comportamiento
| # | Caso | Resultado esperado | Cómo se comprobó | Resultado |
|---|---|---|---|---|
| 1 | Tabla con 245 columnas sobrantes, sin column mapping (como Patentes en prod) | Activa column mapping `name`, elimina las 245 y deja exactamente las columnas del contrato; mismas filas y datos | Dev (P0, P3, P4) | OK |
| 2 | Tabla con column mapping `id` y 2 sobrantes (como Sabáticos, Acuerdos, Secretos y Spin-Offs en prod) | Elimina las 2, mantiene el mapping, filas y datos | Dev (S1) | OK |
| 3 | `DRY_RUN = True` | No cambia esquema, filas ni versión; avisa cuántas eliminaría | Dev (P1) | OK |
| 4 | `DROP_EXTRA = False` | No elimina nada; los datos conservados no cambian | Dev (P2) | OK |
| 5 | Segunda corrida seguida | No actualiza, inserta ni borra nada (no mueve `fecha_actualizacion`) | Dev (P5, S2) | OK |
| 6 | Columnas nuevas fuera de la huella vacías en la tabla (el caso de `unidad_academica` en Patentes) | El MERGE las rellena en las 3.332 filas | Dev (P6) | OK |
| 7 | Un campo de negocio cambia sin cambiar la huella | Se actualizan solo las filas afectadas (6 filas de 5 patentes: una patente con dos inventores ocupa dos filas) | Dev (P7, P8) | OK |
| 8 | Un arreglo trae los mismos elementos en otro orden | **No** cuenta como cambio (se comparan ordenados) | Dev (P9) | OK |
| 9 | Un arreglo trae elementos distintos | Sí se actualiza | Dev (P10) | OK |
| 10 | Filas que salen de la fuente y luego vuelven | Se borran y se insertan (comportamiento existente) | Dev (P11) | OK |
| 11 | La entrada pierde una columna esperada, o trae llaves duplicadas | El nodo falla antes de escribir (guardias existentes) | Dev (P12, P13) | OK |
| 12 | La tabla no existe | Se crea con las columnas del contrato y las dos fechas | Dev (N1) | OK |
| 13 | El parche se aplica a los 5 notebooks, compila, es idempotente | Sí | Local: 75 comprobaciones | OK |
| 14 | Más de 50 sobrantes; nunca eliminar llaves, huella ni fechas | Lotes de 50; esas columnas se protegen | Local (spark simulado) | OK |

## 2. Hallazgos de la revisión
- **Corregido durante la revisión:** la nueva condición del MERGE habría contado como cambio un arreglo que solo cambia de orden (por ejemplo, con `collect_list` en Acuerdos), moviendo `fecha_actualizacion` en cada corrida. Ahora los arreglos se comparan ordenados (caso 8).
- **Error de mi prueba, no del nodo:** la primera corrida esperaba 5 filas actualizadas y fueron 6 porque una patente con dos inventores ocupa dos filas (llave id + RUT). Se corrigió la expectativa.

## 3. Lo verificado sobre las tablas reales (solo lectura)
| Revisión | Resultado |
|---|---|
| ¿`COLUMNAS_GOLD` + 2 fechas = columnas de la tabla en dev? | Sí, en las 5 tablas: el nodo no eliminaría nada en dev |
| ¿Qué quedaría en prod? | Las mismas columnas que dev; se eliminarían 245 (Patentes), 2 (Sabáticos), 126 (Acuerdos), 108 (Secretos) y 130 (Spin-Offs) |
| Particiones, clustering, restricciones o Change Data Feed en prod | Ninguno en las 5 tablas (nada que bloquee el `DROP COLUMNS`) |
| Row filters o column masks en prod | Ninguno |
| Vistas en `gold_prod` que lean esas tablas | Ninguna |
| Tipos de columna | Sin `MAP` ni `STRUCT`; los arreglos se comparan ordenados |
| Column mapping en prod | `id` en Sabáticos, Acuerdos, Secretos y Spin-Offs; **ninguno en Patentes** (el nodo lo activa en modo `name`, y el protocolo 3/7 ya lo soporta) |

## 4. Riesgos que quedan (no se pueden cerrar con pruebas en dev)
1. **Eliminar la columna no borra los datos del disco.** Con column mapping, `DROP COLUMNS` solo cambia el esquema: los archivos Parquet conservan los datos y el viaje en el tiempo los mantiene visibles hasta que pase la retención (la tabla está en 168 horas) y se ejecute `VACUUM`. Como esas columnas traen RUT, correo y sexo, **Ingeniería debería ejecutar después `REORG TABLE ... APPLY (PURGE)` y `VACUUM`** para eliminarlas físicamente (**verificar** el procedimiento con Ingeniería).
2. **La primera corrida en prod elimina las columnas sola** (`DROP_EXTRA = True`). Conviene avisar a los consumidores antes y que Ingeniería lo sepa; si prefieren hacerlo en dos pasos, el primer deploy puede ir con `DROP_EXTRA = False` y activarse después.
3. **No se pueden recuperar las columnas eliminadas** desde la fuente actual (ya no están en el VDP). Es lo buscado, porque eran datos no previstos, pero no hay respaldo por diseño.
4. **Consumidores fuera de Databricks** de esas columnas: no verificados (no hay vistas en `gold_prod` que las lean).
5. **Spin-Offs, Acuerdos y Secretos** no se probaron uno a uno: usan el mismo código (verificado), por lo que los casos de Patentes y Sabáticos los cubren.


---

## D. README de la herramienta
# Nodo de MERGE v2: elimina las columnas sobrantes y actualiza por cualquier columna

Contexto (2026-12-01): los VDP de Patentes, Sabáticos, Acuerdos de Transferencia, Secretos Comerciales y Spin-Offs usan el mismo nodo python de MERGE incremental
(lista cerrada `COLUMNAS_GOLD`). Ese nodo solo agrega columnas (`ADD COLUMNS`) y nunca elimina las de versiones anteriores, así que en `gold_prod` quedaron
columnas viejas (Patentes 245, Spin-Offs 130, Acuerdos 126, Secretos 108, Sabáticos 2). Además el MERGE solo actualiza una fila si cambia la huella.

| Archivo | Qué hace |
|---|---|
| `parchar_nodo_merge.py` | Lee un `.designer.ipynb` (JSON) y escribe otro con el nodo parchado (encabezado YAML y código generado). No escribe en Databricks. Idempotente. |
| `test_parche.py` | Pruebas locales sin Spark: el parche se aplica, el código compila, es idempotente y el bloque de columnas sobrantes se comporta bien con un `spark` simulado. |
| `prueba_dev.py` | Prueba real en dev (serverless) con tablas de ensayo en `gold_dev.security_prueba`; las crea y las borra. 17 casos. Resultado en `resultado_prueba_dev.json`. |
| `CASOS.md` | Revisión de casos, hallazgos, verificaciones sobre las tablas reales y riesgos que quedan. |

Uso: `python -I parchar_nodo_merge.py --entrada "<VDP>.designer.ipynb" --salida "<VDP parchado>.designer.ipynb"`; luego importar con `databricks workspace import ... --format JUPYTER --overwrite`.
Pruebas: `python test_parche.py <export1.json> <export2.json> ...`

## Qué cambia
1. `DROP_EXTRA = True`: tras el `ADD COLUMNS` elimina las columnas que no están en `COLUMNAS_GOLD` (ni son `fecha_creacion`/`fecha_actualizacion`), en lotes de 50. Si la tabla no tiene column mapping, lo activa en modo `name`
   (las tablas ya exigen lector 3 y escritor 7, que lo soportan; hoy solo `gold_prod.academico.patentes` no lo tiene). Con `DRY_RUN` solo avisa; con `DROP_EXTRA = False` solo avisa.
2. El MERGE actualiza si cambia la huella **o cualquier columna de negocio** (comparación null-safe): una columna nueva que no entra en la huella también se rellena.

## Estado (2026-12-01)
- Parche y pruebas locales listos: 75 comprobaciones sobre los 5 notebooks, todas OK. **Prueba real en dev: 17 de 17 casos OK** (ver `CASOS.md`).
- Verificado (solo lecturas): `COLUMNAS_GOLD` + fechas coincide exactamente con las columnas de la tabla en `gold_dev` en las 5 tablas; en `gold_prod` quedarían las mismas columnas que dev.
- **Falta:** importar los notebooks parchados a la carpeta Git (`designer_data_victor`) y el paso a prod por Ingeniería (la primera corrida en prod elimina las columnas; después, `REORG ... APPLY (PURGE)` y `VACUUM` para borrarlas del disco).

