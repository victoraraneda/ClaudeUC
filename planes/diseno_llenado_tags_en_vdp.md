# Diseño: llenado de tags y COMMENT de Unity Catalog desde ClickUp, ejecutado junto a los VDP

Estado: **BORRADOR para auditoría (2026-11-23). Nada implementado.** Es el material que se entregaría a la skill `auditoria-multiagente`
(sin datos: solo proceso, reglas y propuestas). Parte de lo ya construido (P-29): registro `gold_dev.gobernanza.productos`/`columnas` y los notebooks
`doc_uc_01_cargar_registro` y `doc_uc_02_aplicar` (ver `planes/diseno_documentacion_replicable.md` y `herramientas/doc_uc/README.md`).

## 1. Objetivo
Que cada producto Gold creado por un VDP quede **documentado en Unity Catalog** (COMMENT de tabla y columnas + tags de gobierno) con la información que el
equipo ya acordó en la tarea ClickUp del producto, de forma **repetible, trazable y sin intervención manual por producto**, y que ese paso viaje con el VDP
al pasar a producción (lo promueve Ingeniería; en producción solo lo ejecuta el service principal).

## 2. Qué se extrae de la tarea ClickUp (fuente)
| Dato en UC | Campo de la tarea |
|---|---|
| COMMENT de la tabla | Descripción, Objetivo, Granularidad y Fuentes de la ficha (en ese orden) |
| COMMENT de cada columna | Fila de "Campos requeridos" (descripción) |
| Tags de la tabla | `dominio`, `subdominio` (aún sin definir), `data_owner`, `data_steward_producto`, `data_steward_origen`, `responsable_tecnico` (correo), `clasificacion_producto`, `origen_descripcion`, `tarea_origen` |
| Tags de columna | `sensibilidad_dato`, `origen_descripcion` |
Reglas ya decididas: valores de vocabulario en snake_case; `responsable_tecnico` es un correo; `subdominio` y su vocabulario los define el Coordinador de Gobierno;
`clasificacion_producto` (tabla) es independiente de `sensibilidad_dato` (columna); `Generada por IA` solo en Silver/Bronze; las definiciones Gold no se inventan:
si falta un dato en la tarea se reporta como brecha.

## 3. Cómo llega la información a Unity Catalog (flujo actual, P-29)
1. Los 2 CSV de la spec (ficha y columnas) los genera el Coordinador de Gobierno (o un borrador no oficial del analista).
2. `doc_uc_01_cargar_registro`: normaliza (snake_case), valida y **agrega** filas al registro append-only (nunca UPDATE/DELETE).
3. `doc_uc_02_aplicar` (`modo=dev|prod`): lee la fila vigente, contrasta con `information_schema` y emite solo las sentencias que difieren (idempotente);
   en `prod` falla si hay columnas sin definición. Exige 0 pendientes al terminar.
Hoy los pasos 2 y 3 se lanzan a mano; la lectura de la tarea ClickUp y el armado de los CSV también.

## 4. Diseño propuesto v2 (con las decisiones del usuario del 2026-11-23)
**Decisiones del usuario:** (1) el llenado del Unity Catalog **se implementa dentro del mismo proceso de creación de cada producto**: cuando se trabaja el VDP de
un producto (ej. `estaciones_regionales`), en ese mismo trabajo se entrega también la forma de documentar ese producto; (2) la información **se lee desde la tarea
de ClickUp**; (3) si faltan definiciones en producción, **solo debe avisar** (no detener el job).
**Paquete de entrega por producto** = `<producto> - VDP.designer.ipynb` + `<producto> - VDP.job.json` donde el job tiene **dos tareas**:
1. `vdp`: el notebook del VDP (source → sql → output), sin cambios.
2. `doc_uc`: notebook común `doc_uc_desde_clickup` (depende de `vdp`; se ejecuta cuando el VDP terminó bien), con parámetros propios del producto:
   `clickup_task_id`, `esquema`, `objeto`, `modo` (`dev`|`prod`). El `task_id` se usa siempre (nunca se busca por nombre).
Pasos de `doc_uc_desde_clickup` (lógica común reutilizada de P-29: normalización, validación, contraste con `information_schema`, idempotencia):
a. Lee la tarea por la API de ClickUp (token en un secret scope) y extrae ficha y "Campos requeridos" (parser probado en `clickup_databricks_sync/src/campos_parser.py`).
b. Valida (obligatorios, vocabularios, snake_case, correo del responsable técnico, columnas declaradas vs reales). Las brechas son **avisos**, no errores fatales.
c. Registra una **copia versionada** de lo leído en el registro append-only (`gold_dev.gobernanza.productos`/`columnas`, con `tarea_origen` y `fecha_registro`) para trazabilidad.
d. Aplica solo lo que difiere (COMMENT y tags) sobre el catálogo del modo (`gold_dev` o `gold_prod`).
e. **Aviso sin detener el job:** la tarea termina en éxito y deja el resumen (cobertura, brechas, avisos) en una tabla de avisos y/o como salida del notebook; el canal de
   notificación (correo, comentario en ClickUp) está por definir; un comentario en ClickUp solo con confirmación del usuario.
Sobre el diseño anterior: la opción de celda final dentro del notebook del VDP se descarta (el Designer puede regenerar el código); el job aparte se descarta (se desfasa de la tabla).
Piloto propuesto: `academico.estaciones_regionales` (tarea `86b8tqvf1`), que ya tiene su documentación aplicada y sirve de control (debe dar 0 sentencias).

## 5. Hechos verificados que condicionan el diseño
- El VDP escribe con `CREATE OR REPLACE TABLE`; el COMMENT y los tags **sobrevivieron** a una recreación (verificado en `estaciones_regionales`, 2026-11-17).
- Los notebooks de documentación hoy viven en la carpeta personal del usuario; para producción deben estar en el repo que promueve Ingeniería.
- El registro vive en `gold_dev`; el job de producción debe poder leerlo (decisión pendiente: leer desde `gold_dev` o replicarlo).
- `ALTER`/`COMMENT` sobre la tabla pueden interrumpir procesos concurrentes: por eso solo se emiten sentencias cuando algo difiere.
- Permiso `APPLY TAG` necesario; en producción lo tendría el service principal.

## 6. Riesgos que debe examinar la auditoría
1. Fidelidad: que lo que llega a UC sea exactamente lo acordado en la tarea (sin inferencias del analista ni del sistema).
2. Privacidad: que ningún COMMENT/tag filtre información sensible y que `sensibilidad_dato` por columna no se rellene en bloque con la clasificación de la tabla.
3. Ejecución automática en prod: qué ocurre si el registro cambia entre la validación de Gobierno y el despliegue; quién aprueba.
4. Acoplamiento: que un fallo de documentación no rompa la entrega de datos (o, al revés, que el modo prod sí deba detenerla).
5. Credenciales y red si se lee ClickUp en vivo.
6. Trazabilidad e historia: quién cambió qué y cuándo (registro append-only, `tarea_origen`, `fecha_registro`).
7. Mantenibilidad: dónde viven los notebooks, versionado, qué hace Ingeniería vs el analista.

## 7. Decisiones y preguntas abiertas
Decididas por el usuario (2026-11-23): integrar el llenado al proceso de creación de cada producto (dentro de su entrega VDP + job); fuente = tarea de ClickUp; en producción, solo avisar.
Abiertas: canal del aviso (tabla, correo, comentario en ClickUp); quién crea y custodia el token de ClickUp y si Databricks tiene salida de red a `api.clickup.com` (verificar);
si la documentación solo debe aplicarse cuando la tarea esté en ciertos estados (p. ej. `doc` en adelante) para que un cambio posterior en la tarea no altere producción sin revisión;
dónde viven los notebooks comunes para que Ingeniería los promueva; qué hace el sistema si la tarea está incompleta o cambia el formato del texto.

## 8. Resultado de la auditoría (2026-11-23) y cambios exigidos (v3, pendiente de aprobación del usuario)
Informe completo: `planes/auditorias/2026-11-23_proceso_llenado_tags_uc.md`. Veredicto: **aprobar con cambios**. Cambios (respetan las 3 decisiones del usuario):
1. ClickUp es la *entrada*: se lee, se registra como candidata (hash) y en `modo=prod` solo se aplica la **versión aprobada** (estado de la tarea `doc`/`gobd gate` o posterior + aprobación del Coordinador); si la tarea cambió, se avisa "pendiente de re-aprobación".
2. Estados de salida explícitos (`APLICADO`, `APLICADO_CON_BRECHAS`, `NO_APLICADO_SIN_LECTURA`, `NO_APLICADO_SIN_APROBACION`); la tarea no deja el job en fallo, escribe siempre en una tabla de avisos y usa un canal de aviso obligatorio.
3. No degradar: nunca escribir vacíos/parciales; campo faltante conserva el valor vigente. Se desactiva el *fallback* del parser antiguo que copia la clasificación de la tabla a las columnas.
4. Registro por ambiente: prod con su propio registro en `gold_prod.gobernanza` (hoy solo existe `ref_pais`, `ref_personas`); sin cruces dev/prod.
5. Privacidad: lista blanca de campos de la tarea, sin payload crudo en logs/tablas, escáner de RUT/correo/nombres en descripciones, token de cuenta de servicio con alcance mínimo y ACL restringida, egreso de red a verificar con Ingeniería.
6. Entrega: notebook común versionado en el repo de Ingeniería, `modo` fijo por job; el piloto debe probar brecha, tarea cambiada y ClickUp caído.
Decisiones abiertas: D1 (¿default "sensible" para columnas sin clasificar en prod?), D2 (aprobación), D3 (Ingeniería: token, red, registro prod, notebook), D4 (correos personales y retención), D5 (canal del aviso).

## 9. CORRECCIÓN DEL USUARIO (2026-11-23): la creación y la documentación son UNA sola tarea, dentro del VDP
La v2 (segunda tarea del job) estaba mal planteada. Lo pedido: **dentro del Visual Data Prep de cada producto, el producto se crea y se documenta en la misma ejecución**,
como parte del propio VDP; no hay una segunda tarea de job ni un notebook aparte.
**Cómo se haría con lo que ya soporta el Designer (verificado leyendo VDP existentes, solo lectura):**
- El Designer tiene nodos `python` (código propio con `inputs["data"][n]`, `spark` y `return {"result": df}`); 3 VDP ya los usan. Además, el VDP `Acuerdos Transferencia`
  ya termina en un **nodo python final (`creacion_tabla`) que crea o hace MERGE de la tabla con `delta`**: hay precedente en el equipo de que la creación de la tabla viva en un nodo python.
- Diseño: el **último nodo del VDP es un nodo python** (`creacion_y_documentacion`) que (1) crea la tabla con las mismas propiedades que el nodo output (column mapping por id),
  (2) la documenta (COMMENT de tabla y columnas + tags) y (3) deja el estado y los avisos. Todo en la misma celda/ejecución, antes de terminar el VDP.
- Los productos que ya usan nodo python final (p. ej. `Acuerdos Transferencia`) solo agregan el bloque de documentación al final de ese nodo. Los que usan el nodo `output` estándar
  lo reemplazan por este nodo python (misma escritura: `CREATE OR REPLACE`).
- La lógica común (normalización, validación, contraste con `information_schema`, idempotencia, lector de ClickUp) vive en un módulo reutilizable que el nodo importa;
  ubicación y versionado a definir con Ingeniería (el nodo debe poder encontrarlo en dev y en prod).
- Parámetros propios del producto dentro del nodo: `clickup_task_id`, tabla destino, llaves. El `modo` (dev/prod) **se deduce del catálogo de la tabla destino**, no es editable.
- Fuente: la tarea de ClickUp (API, token en secret scope). Hasta que el token y la salida de red estén resueltos, el piloto puede leer la misma especificación desde el registro ya cargado
  (misma interfaz `leer_spec(task_id)`); y se puede comprobar el egreso a `api.clickup.com` desde el propio piloto (una llamada sin credenciales; un 401 indica que hay salida).
- Cambios que trae esta versión respecto de la auditoría: (a) el hallazgo H7 (una tarea de documentación que deja el job en fallo) se resuelve dentro del nodo: la tabla se crea primero y la
  documentación va en un bloque que **captura sus errores** y los reporta como estado, sin deshacer la creación; (b) se mantienen los controles de la auditoría (versión aprobada, no degradar,
  lista blanca de campos, escáner de PII, estados de salida, registro por ambiente, canal de aviso); (c) "solo avisar" en prod se mantiene.
- Riesgos nuevos a revisar: el nodo python no se puede previsualizar como los demás; el Designer podría reescribir el código del nodo si se edita desde la interfaz (probar); más código dentro del VDP
  aumenta lo que revisa Ingeniería; un error de la parte de creación sí debe fallar el VDP (a diferencia de la documentación).
**Piloto propuesto (necesita OK del usuario):** copia del VDP de `estaciones_regionales` que escriba a una tabla de prueba en `gold_dev` (no sobrescribe el producto), con el nodo python final;
comprobar creación, documentación (0 sentencias contra la documentación ya aplicada del producto real), casos de brecha, y el egreso a ClickUp; después borrar la tabla de prueba (con OK).

## 10. AJUSTES PROPUESTOS (v4) tras la auditoría y la corrección del usuario (2026-11-23) — a decidir
Se mantiene: (1) creación y documentación en una sola tarea dentro del VDP (nodo python final); (2) la información sale de la tarea de ClickUp; (3) en producción solo se avisa.
| # | Ajuste | Hallazgo que resuelve | Efecto sobre tus decisiones |
|---|---|---|---|
| 1 | **Spec aprobada dentro del VDP.** El nodo lleva una constante `SPEC_APROBADA` (JSON con ficha, columnas y su hash) generada desde la tarea de ClickUp cuando Gobierno aprueba; viaja en el commit del VDP. En **dev** el nodo lee la tarea en vivo, documenta con lo leído y muestra la diferencia con la aprobada. En **prod** aplica la `SPEC_APROBADA` y lee ClickUp solo para detectar cambios ("pendiente de re-aprobación"). | H1 (cambio sin revisión), H4 (registro entre ambientes), H3 (prod ya no depende de ClickUp para documentar), H7 | Matiza la decisión 2: en prod la fuente aplicada es el snapshot de ClickUp aprobado; ClickUp en vivo solo avisa de cambios. **Decisión tuya (A1).** |
| 2 | **Documentación después de la creación y aislada.** El nodo crea la tabla primero (si falla, falla el VDP) y luego ejecuta el bloque de documentación dentro de `try/except`: nunca deshace ni rompe la creación. | H7, H2 | Respeta la decisión 3. |
| 3 | **Estados de salida explícitos** (`APLICADO`, `APLICADO_CON_BRECHAS`, `NO_APLICADO_SIN_LECTURA`, `PENDIENTE_REAPROBACION`) registrados siempre en una tabla de avisos **del mismo ambiente** (`<catalogo>.gobernanza.documentacion_avisos`) y escritos en la salida del nodo. | H2, H4 | Respeta la decisión 3. El canal adicional (alerta SQL o correo) lo decide Ingeniería; comentario en ClickUp solo con tu OK. |
| 4 | **No degradar y sin inventar.** Nunca se escribe vacío ni parcial: lo que falta conserva el valor vigente y se avisa; un vocabulario o correo inválido no se aplica. Se **elimina el fallback** del parser antiguo (copiar la clasificación de la tabla a las columnas). | H5 | — |
| 5 | **Aviso reforzado para columnas con nombre sensible sin clasificar** (rut, dv, nombres, correo, teléfono, dirección, género…). No se les pone un valor inventado; el aviso las lista como crítico, y el Coordinador decide. (Alternativa: valor provisional "sensible", que requiere que Gobierno lo incorpore al vocabulario.) | H6, privacidad | Mantiene "solo avisar" sin dejar un RUT callado. **Decisión tuya (A2).** |
| 6 | **Privacidad del material leído:** lista blanca de campos de la tarea; no se guarda ni imprime el payload crudo; escáner de RUT, correos y nombres en los textos (si hay coincidencia, ese texto no se aplica y se avisa). | H6 | — |
| 7 | **Token de ClickUp** de una cuenta de servicio dedicada, con permisos mínimos, en un secret scope con ACL restringida y sin imprimirlo. Con el ajuste 1, solo se necesita en dev y para detectar cambios en prod. El egreso de red se comprueba en el piloto. | H3 | — |
| 8 | **Un módulo común, versionado.** Mientras se prueba, el código va en el propio nodo; para producción se acuerda con Ingeniería un módulo único (repo o Volume) importado por el nodo, para que un cambio no se copie 36 veces. | H8 | — |
| 9 | **Herramienta de integración**: un script que agrega o actualiza el nodo en un VDP existente (reemplaza el nodo `output` o agrega el bloque al nodo python final) y genera la `SPEC_APROBADA` desde ClickUp; así el paso se aplica igual a cada producto. | replicabilidad | — |
| 10 | **Piloto con casos negativos**, no solo "0 sentencias": brecha de columna, tarea cambiada, ClickUp inaccesible, texto con RUT, vocabulario inválido, tabla nueva y tabla recreada. | H9 | — |
Orden de trabajo sugerido: (a) piloto en una tabla de prueba de `gold_dev` con la lógica dentro del nodo (ajustes 2, 3, 4, 5, 6, 10); (b) lector de ClickUp y egreso (7); (c) `SPEC_APROBADA` y modo prod simulado en dev (1); (d) herramienta de integración (9); (e) módulo común con Ingeniería (8).

## 11. Decisiones tomadas sobre la v4 (2026-11-23)
- **A1 (usuario): APROBADA.** En producción se aplica la `SPEC_APROBADA` embebida en el VDP; ClickUp en vivo solo sirve para detectar cambios y avisar "pendiente de re-aprobación". En dev el nodo lee la tarea en vivo.
- **A2: pendiente de respuesta explícita.** Mientras tanto se trabaja con la recomendación (aviso reforzado para columnas con nombre sensible sin clasificar, sin valor inventado).
- Siguiente paso: piloto en `gold_dev` con tabla de prueba (necesita OK para crear y luego borrar la tabla de prueba).

## 12. RESULTADO DEL PILOTO (2026-11-23, `gold_dev`, tabla de prueba `zz_prueba_doc_estaciones_regionales`)
Copia del VDP de `estaciones_regionales` con el bloque de documentación dentro de su nodo python final (`fechas_gold`); herramientas en `herramientas/doc_en_vdp/`.
- **Una sola ejecución crea y documenta:** tabla nueva (119 filas) + 30 sentencias (COMMENT y tags). La documentación de la tabla de prueba quedó **idéntica** a la del producto real: 14/14 COMMENT de columnas, 8/8 tags de tabla, 28/28 tags de columna y mismo COMMENT de tabla.
- **Casos (8 ejecuciones, todas SUCCESS):** repetir la carga → 0 sentencias (idempotente); columna sin definición → conserva su valor y avisa; vocabulario inválido (`ultrasecreto`) → no se aplica y avisa; texto con RUT y correo → no se aplica y avisa; tarea cambiada en dev → aplica el cambio (1 sentencia) y restaurar → 1 sentencia;
  tarea cambiada en modo prod → aplica la versión aprobada y marca `PENDIENTE_REAPROBACION`; ClickUp sin lectura (sin token) → documenta con la spec aprobada y avisa `SIN_LECTURA` sin romper la carga.
- **Egreso de red a ClickUp: hay salida** desde el cómputo de Databricks (`api.clickup.com` respondió HTTP 400 sin credenciales). Falta el token (cuenta de servicio) y el lector de la tarea.
- **Pendiente tras el piloto:** lector real de la tarea ClickUp con lista blanca y token en secret scope; módulo común versionado con Ingeniería; tabla de avisos por ambiente en `gobernanza`; retirar el parámetro de simulación `doc_caso`; `subdominio` (Coordinador); aplicar el patrón a otro producto con nodo `output` estándar.
- **Objetos de prueba (BORRADOS el 2026-11-23 con OK del usuario):** `gold_dev.academico.zz_prueba_doc_estaciones_regionales`, `gold_dev.academico.zz_prueba_doc_avisos` y el notebook `/Workspace/Users/victor.araneda@uc.cl/Drafts/piloto_doc_estaciones_regionales.designer.ipynb`.

## 13. Lector de ClickUp escrito y probado offline (2026-11-23)
`herramientas/doc_en_vdp/lector_clickup.py` + 34 pruebas (`tests/`): contra el texto de la tarea de `estaciones_regionales` reproduce la spec ya aprobada (ficha, 14 columnas, sensibilidad);
cumple los controles de la auditoría: **lista blanca** (solo campos nombrados), **sin fallback** de clasificación de la tabla a las columnas, tarea sin plantilla → no inventa nada, responsable ambiguo → correo vacío (no adivina),
lectura parcial → no se aplica (`SIN_LECTURA`). Hallazgo: el texto de `detalle_fuentes` aprobado a mano ("... (fuente principal) ...") difiere del compuesto por regla desde las tablas de la tarea
("Airtable VRIP (capa Silver): tabla1, tabla2"); para que la spec aprobada y la leída en vivo tengan el mismo hash, **SPEC_APROBADA debe generarse con el mismo parser** (`generar_spec.py --desde-markdown`);
al adoptarlo en un producto ya documentado cambiaría el texto de "Fuentes" del COMMENT de la tabla (requiere revisión de Gobierno).
Integrado en el bloque (`leer_tarea` + `parsear_spec` incrustados; `DOC_SIMULACION=False` por defecto). **No probado de punta a punta**: falta el token (cuenta de servicio) en un secret scope y una corrida en dev.
Limitación de mi lado: el conector de ClickUp que uso trunca el texto largo de las tareas, por eso la prueba usa un recorte de la tarea (14 columnas visibles); la prueba completa se hará con la API y el token.

## 14. Prueba de punta a punta con ClickUp (2026-11-23, dev, ejecución puntual con el token personal del usuario)
Notebook puntual (ya borrado) que lee el token de `ddc-doc-clickup`/`clickup_token`, llama a la API, parsea la tarea `86b8tqvf1` con `lector_clickup.py` y compara con la spec aprobada (CSV). Solo conteos y nombres de campos; el token no se imprimió. Resultado:
- Token leído (44 caracteres), API OK, estado de la tarea `doc`, 33 miembros, **responsable técnico resuelto a correo**.
- **14/14 columnas idénticas** a lo aprobado (descripción y sensibilidad); **11 campos de la ficha idénticos**; `subdominio` vacío (la tarea no lo trae).
- 2 diferencias, ambas explicadas: `granularidad` (1 carácter: la tarea dice "— por eso", la versión aprobada a mano dice "; por eso") y `detalle_fuentes` (la tarea compone "Airtable VRIP (capa Silver): silver_dev.rcer.roles_rcer, silver_dev.rcer.centros_y_estaciones_regionales_uc" frente al texto escrito a mano).
- Hash leído 78e9014aa777ddfa frente al de la spec CSV c0c0931a6e906151: difieren solo por esas 2 diferencias. **Conclusión:** el lector es fiel a la tarea; para que `SPEC_APROBADA` y la lectura en vivo coincidan, hay que generar `SPEC_APROBADA` con el mismo parser desde la tarea (y aceptar el pequeño cambio de texto del COMMENT de la tabla, con revisión de Gobierno).
**Token temporal:** sigue vigente el cierre obligatorio (borrar la clave del scope, regenerar el token personal y cargar el de la cuenta de servicio).

## 15. Aplicado al VDP real de `estaciones_regionales` en dev (2026-11-23)
Resultado verificado: el nodo `fechas_gold` crea/actualiza la tabla y la documenta en la misma ejecución, leyendo la tarea de ClickUp en vivo (estado de la tarea `doc`). `SPEC_APROBADA` = lo leído (hash 78e9014aa777ddfa), 1 sentencia en la primera ejecución (COMMENT de la tabla) y 0 en la repetición;
aviso `falta subdominio` (esperado). Aprendizajes: (1) el bloque incrustado no puede contener `"""` (rompe la cabecera YAML del nodo): `agregar_bloque.py` lo convierte y valida la celda completa; (2) la ejecución también aplicó los cambios normales del VDP
(MERGE: 3 filas eliminadas por Silver; fechas al final). Tabla de avisos creada: `gold_dev.gobernanza.documentacion_avisos`. **Falta para producción:** `SPEC_APROBADA` firmada por Gobierno en el commit, módulo común con Ingeniería, token de cuenta de servicio, tabla de avisos de prod, retiro del token personal, `subdominio`.

## 16. Segundo producto: `funcionario.personas` (2026-11-23)
Mismo patrón sobre el nodo `fechas_gold_tabla_final` (marca "Salida del nodo" y `ESCRIBIR` presentes: sin cambios en `agregar_bloque.py`). Lector ampliado al 2.º formato de plantilla de ClickUp (columna "Clasificación del dato", "Tipo de origen" = `Tabla (catalogo.esquema)`, correo en enlace mailto). Resultado en dev: 26.158 filas sin cambio, 42/42 columnas comentadas, tags de tabla y de columna aplicados, 86 sentencias en la 1.ª corrida y 0 en la 2.ª, estado `APLICADO_CON_BRECHAS` por `subdominio` e `id_fondo_pension`/`id_plan_salud` (en la tarea, no en la tabla). Evidencia de que el patrón sirve para las dos generaciones de plantilla.
