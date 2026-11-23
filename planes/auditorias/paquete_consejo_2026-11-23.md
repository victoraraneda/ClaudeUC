## A. PREGUNTA DE AUDITORÍA
Se pidió una auditoría + deliberación + sentencia sobre (1) el PROCESO de documentar en Unity Catalog dentro del propio VDP, leyendo la tarea de ClickUp, y (2) los DOS CASOS ya aplicados en gold_dev (estaciones_regionales y personas). Entregar acotaciones, reparos, sugerencias y advertencias. Evaluar: ¿el proceso es correcto, seguro y replicable? ¿qué falla o es riesgoso en cada caso? ¿qué debe cambiar antes de aplicarlo a más productos o a producción?

## B. DECISIONES VIGENTES
snake_case en tags de vocabulario; responsable_tecnico = correo; subdominio opcional hasta que lo defina el Coordinador; esquema singular/tablas plural; rut_<dominio>/dv_<dominio> (excepción por rol); clasificacion_producto (tabla) distinta de sensibilidad_dato (columna); "Generada por IA" solo para Silver/Bronze. Solo se escribe en *_dev; paso a PROD lo hace Ingeniería por commit. DDL/DML requieren OK del usuario. Decisión del usuario: creación y documentación = UNA tarea dentro del VDP; la fuente es la tarea ClickUp; en producción solo avisar (no detener el job); A1: en prod se aplica la spec aprobada embebida y ClickUp solo avisa cambios.

## C. DOCUMENTO DE DISEÑO (secciones 1-16)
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
- **Objetos de prueba (BORRADOS el 2026-11-23 con OK del usuario):** `gold_dev.academico.zz_prueba_doc_estaciones_regionales`, `gold_dev.academico.zz_prueba_doc_avisos` y el notebook `/Workspace/Users/<correo>/Drafts/piloto_doc_estaciones_regionales.designer.ipynb`.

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


## D. INFORME DE LA AUDITORÍA PREVIA (v3->v4)
# Auditoría multiagente: proceso de llenado de tags/COMMENT de Unity Catalog desde ClickUp, ejecutado junto al VDP

Fecha: 2026-11-23. Modo ligero (5 auditores, sin revisión cruzada). Material entregado a los agentes: `planes/diseno_llenado_tags_en_vdp.md` v2 + decisiones
vigentes; **sin datos** (ni filas, ni RUT, ni nombres, ni correos). Los agentes no usaron herramientas. Veredicto redactado por el hilo principal con lecturas propias.
Límite: los 5 agentes son el mismo modelo; es insumo para Victor y el Coordinador de Gobierno, no los reemplaza.

## Veredicto: **aprobar con cambios** (no implementar la v2 tal cual)
La integración al proceso de creación del producto, la lectura desde la tarea de ClickUp y "solo avisar" se pueden mantener **si** se agregan 6 controles. Sin ellos,
una edición en ClickUp llegaría a producción sin revisión y "éxito" del job podría significar "no se documentó nada".

## 1. Hallazgos confirmados (convergen ≥3 auditores o verificados por el hilo principal)
| # | Hallazgo | Quién lo vio | Severidad | Verificación |
|---|---|---|---|---|
| H1 | **Cambio en ClickUp llega a prod sin revisión.** Leer la tarea "en vivo" en cada corrida permite que una edición (incluso bajar `sensibilidad_dato`) cambie producción sin pasar por Gobierno. | Fidelidad, Contrato, Operación, Privacidad, Gobierno (5/5) | Crítico | Es consecuencia directa del diseño (v2, 4.a y 4.d; sección 7 lo deja abierto). |
| H2 | **"Éxito" ≠ "documentado".** Sin canal de aviso definido y sin distinguir "aplicado con brechas" de "no se pudo leer ClickUp" (token, red, parser), el job termina bien y nadie se entera. | Fidelidad, Contrato, Operación, Gobierno (4/5) | Crítico | Es consecuencia del diseño (4.e: canal "por definir"). |
| H3 | **Token y salida de red a ClickUp sin dueño ni verificación.** Token personal con acceso a todo el workspace; custodia, rotación, ACL del scope y egreso desde Databricks no están resueltos; riesgo de volcarlo a logs. | Privacidad, Operación, Contrato, Fidelidad (4/5) | Crítico | **No verificado**: no probé la salida de red desde Databricks (requiere ejecutar código en el workspace); queda para Ingeniería. |
| H4 | **Producción escribe/lee `gold_dev`** (registro en `gold_dev.gobernanza`). Acopla ambientes y contradice "nada se escribe en `*_prod` salvo el service principal" en espíritu. | Gobierno, Contrato, Operación, Fidelidad (4/5) | Alto | **Verificado:** `gold_prod.gobernanza` solo tiene `ref_pais` y `ref_personas`; el registro existe solo en `gold_dev` (2 productos). |
| H5 | **Parser de la tarea puede degradar o inventar.** Parseo parcial puede sobrescribir un COMMENT bueno; el parser antiguo aplica por defecto la clasificación de la tabla a las columnas sin clasificación propia. | Fidelidad, Operación, Privacidad, Contrato (4/5) | Alto | **Verificado:** `clickup_databricks_sync/src/campos_parser.py` (`extract_columnas`) tiene ese *fallback*; contradice la regla "no se rellena sensibilidad por columna en bloque". |
| H6 | **Datos personales en tags/COMMENT.** Correos de responsables (funcionarios) legibles por todo el catálogo; COMMENT de columna sale de texto libre y podría traer ejemplos con RUT/correos; el parser podría volcar payload crudo a logs/tabla de avisos. | Privacidad (con apoyo de Fidelidad) | Alto | Plausible por diseño; falta un escáner de patrones y una lista blanca de campos. |
| H7 | **Falla de `doc_uc` puede marcar fallido el job del VDP de Ingeniería.** | Contrato | Alto | Comportamiento de los jobs de Databricks: una tarea fallida deja la corrida en fallo. Mitigación: la tarea captura sus errores y termina con un estado explícito. |
| H8 | **Notebook común sin ubicación ni versionado** y `modo` editable por producto; un cambio al común afecta a todos los productos. | Contrato, Operación, Gobierno | Medio-alto | Verificado: hoy viven en la carpeta personal del usuario. |
| H9 | **El piloto con 0 sentencias solo prueba idempotencia**, no fallas, brechas ni concurrencia. | 5/5 | Medio | Evidente. |

## 2. Discrepancias y cosas descartadas
- **"El registro append-only no es idempotente y duplicaría filas por reintento" (Operación):** **refutado para el cargador actual.** Verificado el 2026-11-17: repetir la carga insertó 0 filas (compara con la versión vigente) y el registro tiene 1 fila vigente por producto. La nueva tarea debe reutilizar ese mismo control.
- **"Viola el principio de registro como fuente única" (Gobierno):** válido solo si ClickUp pasa a ser el origen que se aplica directo. Se resuelve así: ClickUp es la *entrada*; lo que se aplica es siempre la **versión aprobada del registro**.
- **"Las brechas solo como aviso vulnera el manual" (Gobierno, Privacidad):** es una **decisión del usuario** (2026-11-23). Se respeta, con las mitigaciones H2/H5 y el punto de decisión D1 de abajo.
- **Costo de mantenimiento, retención del registro (21.719):** reales pero secundarios; se anotan como pendientes.

## 3. Cambios exigidos al diseño (v3) — respetan tus 3 decisiones
1. **Congelar la versión aprobada (H1, H2).** La tarea de ClickUp se lee y se **registra como candidata** (con hash del contenido). En `modo=prod` solo se aplica la versión **aprobada** (estado de la tarea `doc`/`gobd gate` o posterior *y* aprobación registrada por el Coordinador). Si la tarea cambió después de aprobar: se sigue aplicando la aprobada y se avisa "pendiente de re-aprobación".
2. **Estados de salida explícitos (H2, H7):** `APLICADO`, `APLICADO_CON_BRECHAS`, `NO_APLICADO_SIN_LECTURA`, `NO_APLICADO_SIN_APROBACION`. La tarea nunca deja el job en fallo por esto, pero el estado se escribe siempre en una tabla de avisos y se notifica por un canal **obligatorio** antes de activar en prod.
3. **Regla de no degradar (H5):** nunca escribir valores vacíos ni parciales; un campo faltante conserva el valor vigente y se avisa. **Se desactiva el *fallback* del parser** que copia la clasificación de la tabla a las columnas: sin `sensibilidad_dato` propio, la columna queda "sin clasificar" y se avisa.
4. **Registro por ambiente (H4):** el job en dev escribe `gold_dev.gobernanza`; el de prod necesita su propio registro en `gold_prod.gobernanza` creado y poblado por el proceso de Ingeniería. Prohibido cruzar ambientes.
5. **Privacidad (H3, H6):** lista blanca de campos de la tarea; no registrar payload crudo; escáner de RUT/correo/nombres en las descripciones (si encuentra, no aplica ese texto y avisa); token de una cuenta de servicio dedicada (no personal), con alcance mínimo, en un secret scope con ACL restringida, sin imprimirlo; pedir a Ingeniería confirmar egreso de red a `api.clickup.com`.
6. **Entrega (H8):** notebook común versionado en el repo de Ingeniería, parámetros fijos por job (`modo` no editable por quien lanza), y el piloto debe incluir casos de brecha, de tarea cambiada y de ClickUp caído, no solo el de 0 sentencias.

## 4. Decisiones que no son mías (para Victor / Gobierno / Ingeniería)
- **D1 (Victor):** "solo avisar" en prod: ¿incluso cuando falta `sensibilidad_dato` de columnas con RUT/nombre/contacto? Alternativa que no detiene el job: tratarlas como **sensible por defecto** hasta que Gobierno las clasifique (el aviso se mantiene).
- **D2 (Coordinador de Gobierno):** quién aprueba y cómo queda registrada la aprobación (¿estado `gobd gate` de la tarea?, ¿campo propio?).
- **D3 (Ingeniería):** cuenta de servicio y token de ClickUp, egreso de red, registro propio en `gold_prod.gobernanza`, ubicación y versionado del notebook común, permisos `APPLY TAG`.
- **D4 (Gobierno):** política de exposición de correos personales en tags (¿alias de rol?) y retención del registro (Ley 21.719).
- **D5 (Victor):** canal del aviso (tabla de avisos obligatoria + ¿correo?; comentario en ClickUp solo con tu OK).


## E. CÓDIGO
### E1. bloque_doc.py (se inserta en el nodo python final del VDP)
```python
# ---------------- Documentacion en Unity Catalog (P-32): tarea ClickUp -> COMMENT y tags ----------------
# Se ejecuta DESPUES de crear/actualizar la tabla y solo en una carga real (nunca en vista previa ni en DRY_RUN).
# Un error de este bloque NO deshace la carga: se captura y se informa como estado en la tabla de avisos.
# Dev: se documenta con lo leido de la tarea ClickUp (si no se puede leer, con la spec aprobada y se avisa).
# Prod: se aplica SPEC_APROBADA (viaja en el commit del VDP); ClickUp en vivo solo sirve para avisar de cambios.
import json, re, hashlib, copy, datetime
DOC_TASK_ID = "{{TASK_ID}}"
DOC_AVISOS_TABLA = "{{AVISOS_TABLA}}"
DOC_SECRET_SCOPE, DOC_SECRET_KEY = "{{SECRET_SCOPE}}", "{{SECRET_KEY}}"   # donde vive el token de ClickUp (cuenta de servicio)
DOC_SIMULACION = {{SIMULACION}}   # solo piloto: permite simular casos con el widget doc_caso; en produccion debe ser False
{{LECTOR}}
SPEC_APROBADA = json.loads(r'''{{SPEC_JSON}}''')


def _doc_en_unity_catalog(tabla):
    VOCAB = {"clasificacion_producto": {"publico", "interno", "confidencial"},
             "sensibilidad_dato": {"normal", "personal", "sensible"},
             "origen_descripcion": {"especificacion", "generada_por_ia", "curada_manualmente"}}
    SNAKE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)*$")
    EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    PII = [("RUT", re.compile(r"\b\d{1,2}\.?\d{3}\.?\d{3}-[\dkK]\b")), ("correo", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"))]
    SENS = re.compile(r"(^|_)(rut|dv|run|nombre|nombres|apellido|apellidos|correo|email|telefono|direccion|nacimiento|genero|sexo)($|_)", re.I)
    TAGS_TABLA = ["dominio", "subdominio", "data_owner", "data_steward_producto", "data_steward_origen", "responsable_tecnico",
                  "clasificacion_producto", "origen_descripcion", "tarea_origen"]
    OBLIG_FICHA = ["descripcion", "objetivo", "granularidad"]
    cat, esq, obj = tabla.split(".")
    caso = "normal"
    if DOC_SIMULACION:
        try:
            caso = dbutils.widgets.getAll().get("doc_caso", "normal")
        except Exception:
            caso = "normal"
    modo = "prod" if (cat.endswith("_prod") or caso.startswith("modo_prod")) else "dev"
    avisos, estado = [], "APLICADO"

    def q(s):
        return "'" + str(s).replace("\\", "\\\\").replace("'", "''") + "'"

    def hash_spec(s):
        return hashlib.sha256(json.dumps({"ficha": s["ficha"], "columnas": s["columnas"]}, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:16]

    def pii(texto):
        return [n for n, rx in PII if rx.search(texto or "")]

    # 1. Lectura de la tarea de ClickUp (egreso de red + token). Lector completo de la tarea: pendiente (ver diseno).
    egreso = "no probado"
    try:
        import urllib.request, urllib.error
        try:
            urllib.request.urlopen(urllib.request.Request("https://api.clickup.com/api/v2/user"), timeout=10)
            egreso = "200"
        except urllib.error.HTTPError as e:
            egreso = f"HTTP {e.code} (hay salida de red)"
    except Exception as e:
        egreso = f"SIN SALIDA: {type(e).__name__}"
    live, lectura, estado_tarea = None, "OK", ""
    try:
        token = dbutils.secrets.get(DOC_SECRET_SCOPE, DOC_SECRET_KEY).strip()   # el valor nunca se imprime; strip por si se guardó con salto de línea
        md_t, estado_tarea, miembros = leer_tarea(DOC_TASK_ID, token)
        live = parsear_spec(md_t, miembros, f"https://app.clickup.com/t/{DOC_TASK_ID}")
        if not live["columnas"] or not live["ficha"].get("descripcion"):
            live = None   # no degradar: una lectura parcial no se aplica
            raise ValueError("la tarea no sigue la plantilla (sin ficha o sin columnas)")
    except Exception as e:
        lectura = "SIN_LECTURA"
        avisos.append(("SIN_LECTURA", f"no se pudo leer ClickUp ({type(e).__name__}: {str(e)[:80]})"))
    if caso in ("tarea_cambiada", "modo_prod_tarea_cambiada"):   # simulacion: la tarea cambio despues de aprobar
        live = copy.deepcopy(SPEC_APROBADA)
        live["ficha"]["objetivo"] = live["ficha"]["objetivo"] + " (editado en ClickUp)"
        lectura = "OK (simulada)"
        avisos = [a for a in avisos if a[0] != "SIN_LECTURA"]

    # 2. Que spec se aplica
    h_aprob = hash_spec(SPEC_APROBADA)
    h_leida = hash_spec(live) if live else None
    if modo == "prod":
        spec = copy.deepcopy(SPEC_APROBADA)
        if live and h_leida != h_aprob:
            estado = "PENDIENTE_REAPROBACION"
            avisos.append(("PENDIENTE_REAPROBACION", "la tarea de ClickUp cambio despues de la aprobacion; se aplica la version aprobada"))
    else:
        spec = copy.deepcopy(live or SPEC_APROBADA)
    if caso == "sin_definir":
        spec["columnas"].pop("vigencia_rol", None)
    if caso == "vocab_invalido":
        spec["columnas"]["rol_academico"]["sensibilidad_dato"] = "ultrasecreto"
    if caso == "texto_con_rut":
        spec["columnas"]["fuente_origen"]["descripcion"] = "Sistema de origen; ejemplo 11.111.111-1 contacto <correo>"

    # 3. Validacion de la ficha (lo invalido no se aplica; lo faltante conserva el valor vigente)
    ficha = {}
    for k, v in spec["ficha"].items():
        v = (v or "").strip()
        if not v:
            continue
        if k in VOCAB and v not in VOCAB[k]:
            avisos.append(("BRECHA", f"ficha {k}='{v}' fuera del vocabulario: no se aplica")); continue
        if k in ("dominio", "subdominio") and not SNAKE.match(v):
            avisos.append(("BRECHA", f"ficha {k}='{v}' no esta en snake_case: no se aplica")); continue
        if k == "responsable_tecnico" and not EMAIL.match(v):
            avisos.append(("BRECHA", "ficha responsable_tecnico no es un correo: no se aplica")); continue
        if k in OBLIG_FICHA + ["detalle_fuentes"] and pii(v):
            avisos.append(("BRECHA", f"ficha {k} contiene {pii(v)}: no se aplica")); continue
        ficha[k] = v
    if not ficha.get("subdominio"):
        avisos.append(("BRECHA", "falta subdominio (aun no definido): no se aplica"))
    # 4. Estado actual del objeto
    reales = {r[0]: (r[1] or "") for r in spark.sql(
        f"SELECT column_name, comment FROM {cat}.information_schema.columns WHERE table_schema={q(esq)} AND table_name={q(obj)}").collect()}
    com_act = (spark.sql(f"SELECT comment FROM {cat}.information_schema.tables WHERE table_schema={q(esq)} AND table_name={q(obj)}").collect()[0][0] or "")
    tags_act = {r[0]: r[1] for r in spark.sql(
        f"SELECT tag_name, tag_value FROM {cat}.information_schema.table_tags WHERE schema_name={q(esq)} AND table_name={q(obj)}").collect()}
    ctags = {}
    for r in spark.sql(f"SELECT column_name, tag_name, tag_value FROM {cat}.information_schema.column_tags WHERE schema_name={q(esq)} AND table_name={q(obj)}").collect():
        ctags.setdefault(r[0], {})[r[1]] = r[2]

    def sentencias():
        sent = []
        if all(ficha.get(k) for k in OBLIG_FICHA):
            nuevo = "\n".join([ficha["descripcion"], f"Objetivo: {ficha['objetivo']}", f"Granularidad: {ficha['granularidad']}"] +
                              ([f"Fuentes: {ficha['detalle_fuentes']}"] if ficha.get("detalle_fuentes") else []))
            if com_act.strip() != nuevo.strip():
                sent.append(f"COMMENT ON TABLE {tabla} IS {q(nuevo)}")
        tg = ", ".join(f"{q(t)} = {q(ficha[t])}" for t in TAGS_TABLA if ficha.get(t) and tags_act.get(t) != ficha[t])
        if tg:
            sent.append(f"ALTER TABLE {tabla} SET TAGS ({tg})")
        for c in sorted(reales):
            d = spec["columnas"].get(c)
            if not d:
                continue
            desc = (d.get("descripcion") or "").strip()
            if desc and not pii(desc) and reales[c].strip() != desc:
                sent.append(f"COMMENT ON COLUMN {tabla}.{c} IS {q(desc)}")
            tcol = {}
            for t in ("sensibilidad_dato", "origen_descripcion"):
                v = (d.get(t) or "").strip()
                if v and v in VOCAB[t] and ctags.get(c, {}).get(t) != v:
                    tcol[t] = v
            if tcol:
                sent.append(f"ALTER TABLE {tabla} ALTER COLUMN {c} SET TAGS (" + ", ".join(f"{q(a)} = {q(b)}" for a, b in tcol.items()) + ")")
        return sent

    # 5. Brechas por columna (sin inventar valores)
    for c in sorted(reales):
        d = spec["columnas"].get(c)
        nivel = "CRITICO" if SENS.search(c) else "BRECHA"
        if not d:
            avisos.append((nivel if SENS.search(c) else "BRECHA", f"columna {c} sin definicion en la spec: conserva su valor vigente"))
            continue
        if not (d.get("descripcion") or "").strip():
            avisos.append(("BRECHA", f"columna {c} sin descripcion"))
        elif pii(d["descripcion"]):
            avisos.append(("BRECHA", f"columna {c}: la descripcion contiene {pii(d['descripcion'])}: no se aplica"))
        s = (d.get("sensibilidad_dato") or "").strip()
        if not s:
            avisos.append((nivel, f"columna {c} sin sensibilidad_dato: queda sin clasificar" + (" (nombre sensible)" if SENS.search(c) else "")))
        elif s not in VOCAB["sensibilidad_dato"]:
            avisos.append((nivel, f"columna {c}: sensibilidad_dato='{s}' fuera del vocabulario: no se aplica"))
    for c in spec["columnas"]:
        if c not in reales:
            avisos.append(("BRECHA", f"columna declarada {c} no existe en la tabla"))

    sent = sentencias()
    for s in sent:
        spark.sql(s)
    pendientes = len(sentencias()) if sent else 0
    if estado == "APLICADO" and any(a[0] in ("BRECHA", "CRITICO") for a in avisos):
        estado = "APLICADO_CON_BRECHAS"
    resumen = {"tabla": tabla, "modo": modo, "caso": caso, "estado": estado, "lectura_clickup": lectura, "estado_tarea": estado_tarea, "egreso_clickup": egreso,
               "hash_aprobada": h_aprob, "hash_leida": h_leida, "sentencias": len(sent),
               "avisos_criticos": sum(1 for a in avisos if a[0] == "CRITICO"), "avisos_total": len(avisos)}
    try:
        spark.sql(f"CREATE TABLE IF NOT EXISTS {DOC_AVISOS_TABLA} (fecha_hora TIMESTAMP, tabla STRING, task_id STRING, modo STRING, estado STRING, "
                  f"lectura_clickup STRING, egreso_clickup STRING, hash_aprobada STRING, hash_leida STRING, sentencias INT, avisos STRING)")
        spark.createDataFrame([(datetime.datetime.now(), tabla, DOC_TASK_ID, modo, estado, lectura, egreso, h_aprob, h_leida, len(sent),
                                json.dumps([f"{a}: {b}" for a, b in avisos], ensure_ascii=False))],
                              "fecha_hora timestamp, tabla string, task_id string, modo string, estado string, lectura_clickup string, egreso_clickup string, "
                              "hash_aprobada string, hash_leida string, sentencias int, avisos string").write.mode("append").saveAsTable(DOC_AVISOS_TABLA)
    except Exception as e:
        print(f"[doc][AVISO] no se pudo escribir la tabla de avisos: {type(e).__name__}")
    resumen["pendientes_tras_aplicar"] = pendientes
    print("[doc] " + json.dumps(resumen, ensure_ascii=False))
    for a, b in avisos:
        print(f"[doc][{a}] {b}")
    return resumen


if ESCRIBIR and DOC_ACTIVA:
    try:
        _doc_resumen = _doc_en_unity_catalog(table)
    except Exception as _e:   # la documentacion nunca deshace ni rompe la carga de datos
        print(f"[doc][ERROR] la documentacion fallo y no se aplico: {type(_e).__name__}: {str(_e)[:300]}")
elif not ESCRIBIR:
    print("[doc] vista previa o DRY_RUN: no se documenta")


```
### E2. lector_clickup.py
```python
"""Lector de la tarea de ClickUp para la documentación en Unity Catalog (P-32). Sin dependencias de Databricks: se puede probar localmente.

Qué hace
- `parsear_spec(markdown, miembros)`: convierte el `markdown_description` de una tarea "Producto base" (plantilla actual del DDC) en la spec
  {"ficha": {...}, "columnas": {col: {...}}, "hash": "..."}.
- `leer_tarea(task_id, token)`: llama a la API de ClickUp (solo lectura) y devuelve (markdown, estado_de_la_tarea, miembros).

Reglas de seguridad / fidelidad (hallazgos de la auditoría 2026-11-23)
- **Lista blanca**: solo se extraen los campos nombrados abajo; el resto del texto de la tarea se descarta. Nunca se imprime ni se guarda el contenido crudo.
- **Sin inventar**: un campo ausente queda vacío (se avisa en el validador del bloque); NO hay fallback que copie la clasificación de la tabla a las columnas.
- Los vocabularios se normalizan a snake_case (publico, interno, normal, personal...).
- `responsable_tecnico` se resuelve a un correo con la lista de miembros del workspace: nombre exacto o, si no, coincidencia única; ambigüedad o ausencia = vacío (aviso).
- `detalle_fuentes` se compone de forma determinista desde las tablas "Fuentes de datos (inputs)" de la tarea: "<sistema> (capa <capa>): <tabla>, <tabla>".
"""
import hashlib, json, re, unicodedata

API = "https://api.clickup.com/api/v2"


def _norm(s):
    s = unicodedata.normalize("NFD", str(s or ""))
    return " ".join("".join(c for c in s if unicodedata.category(c) != "Mn").casefold().split())


def _snake(s):
    return _norm(s).replace(" ", "_") if str(s or "").strip() else ""


def _limpia(t):
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t or "")           # enlaces markdown [texto](url) -> texto
    t = re.sub(r"\\([_*#\[\]()<>|!`.\-+])", r"\1", t)             # escapes de markdown (\_ \# ...)
    t = re.sub(r"<br\s*/?>", " ", t, flags=re.I)
    t = re.sub(r"\*\*|__", "", t)
    return " ".join(t.split())


def _tablas(md):
    """Devuelve una lista de (titulo_previo, encabezados, filas) para cada tabla markdown del texto."""
    lineas = md.split("\n")
    out, i = [], 0
    while i < len(lineas):
        if lineas[i].lstrip().startswith("|") and i + 1 < len(lineas) and re.match(r"^\s*\|[\s:\-|]+\|\s*$", lineas[i + 1]):
            previo = ""
            for j in range(i - 1, -1, -1):
                if lineas[j].strip():
                    previo = lineas[j].strip()
                    break
            cab = [_limpia(c) for c in lineas[i].strip().strip("|").split("|")]
            filas, k = [], i + 2
            while k < len(lineas) and lineas[k].lstrip().startswith("|"):
                celdas = re.split(r"(?<!\\)\|", lineas[k].strip().strip("|"))
                filas.append([_limpia(c) for c in celdas])
                k += 1
            out.append((_limpia(previo), cab, filas))
            i = k
        else:
            i += 1
    return out


def _correo(nombre, miembros):
    """miembros: {nombre_completo: correo}. Nombre exacto; si no, coincidencia única por contención de todas las palabras."""
    directo = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", nombre or "")
    if directo:                      # la tarea ya trae el correo (texto o enlace mailto)
        return directo.group(0)
    n = _norm(nombre)
    if not n:
        return ""
    exactos = [c for m, c in miembros.items() if _norm(m) == n]
    if len(exactos) == 1:
        return exactos[0]
    palabras = n.split()
    parecidos = [c for m, c in miembros.items() if all(p in _norm(m).split() for p in palabras)]
    return parecidos[0] if len(set(parecidos)) == 1 else ""


def parsear_spec(markdown, miembros=None, task_url=""):
    md = markdown or ""
    miembros = miembros or {}
    tablas = _tablas(md)
    atrib = {}
    for previo, cab, filas in tablas:
        if len(cab) >= 2 and _norm(cab[0]) == "atributo":
            for f in filas:
                if len(f) >= 2:
                    atrib[_norm(f[0])] = f[1]
    ficha = {
        "descripcion": atrib.get("descripcion del producto", ""),
        "objetivo": atrib.get("objetivo del producto", ""),
        "granularidad": "",
        "detalle_fuentes": "",
        "dominio": _snake(atrib.get("dominio de datos", "")),
        "subdominio": _snake(atrib.get("subdominio", "")),
        "data_owner": atrib.get("data owner", ""),
        "data_steward_producto": atrib.get("data steward del producto", ""),
        "data_steward_origen": atrib.get("data steward de origen", ""),
        "responsable_tecnico": _correo(atrib.get("responsable tecnico", ""), miembros),
        "clasificacion_producto": _snake(atrib.get("clasificacion del producto", "")),
        "origen_descripcion": "especificacion",
        "tarea_origen": task_url,
    }
    # Granularidad: texto tras "¿Qué representa una fila en esta tabla?" hasta "¿Qué SÍ entra..."
    mm = re.search(r"qu[eé] representa una fila en esta tabla\??", md, re.I)
    if mm:
        resto = md[mm.end():]
        corte = re.search(r"¿?\s*qu[eé] s[ií] entra|¿?\s*qu[eé] no entra|llaves e identificadores", resto, re.I)
        ficha["granularidad"] = _limpia(resto[: corte.start() if corte else len(resto)]).strip(" :")
    # Fuentes: tablas "Tablas" de la sección de inputs (columnas: nombre fuente, sistema de origen, capa de ingesta)
    grupos = {}
    for previo, cab, filas in tablas:
        h = [_norm(c) for c in cab]
        if "nombre fuente" in h and ("sistema de origen" in h or "tipo de origen" in h) and _norm(previo) == "tablas":
            i_n, i_s = h.index("nombre fuente"), h.index("sistema de origen" if "sistema de origen" in h else "tipo de origen")
            i_c = h.index("capa de ingesta") if "capa de ingesta" in h else None
            for f in filas:
                if len(f) > max(i_n, i_s):
                    nombre, sistema = f[i_n], f[i_s]
                    m_cs = re.search(r"\(([a-z_]+\.[a-z_0-9]+)\)", sistema)
                    if m_cs and "." not in nombre:   # formato "Tipo de origen" = "Tabla (silver_dev.esquema)" y Nombre fuente = tabla
                        nombre, sistema = f"{m_cs.group(1)}.{nombre}", ""
                    clave = (sistema, f[i_c] if i_c is not None and len(f) > i_c else "")
                    grupos.setdefault(clave, []).append(nombre)
    ficha["detalle_fuentes"] = "; ".join((f"{s} (capa {c})" if s and c else (s or (f"capa {c}" if c else "Fuentes"))) + ": " + ", ".join(ts) for (s, c), ts in grupos.items())
    # Columnas: tabla "Campos requeridos" (Campo | Tipo | Descripción | Regla | Clasificación de sensibilidad | Tag...)
    columnas = {}
    for previo, cab, filas in tablas:
        h = [_norm(c) for c in cab]
        es_clasif = lambda x: "sensibilidad" in x or x == "clasificacion del dato"   # plantillas: "Clasificación de sensibilidad" o "Clasificación del dato"
        if h and h[0] == "campo" and any(es_clasif(x) for x in h) and "descripcion" in h:
            i_d = h.index("descripcion")
            i_s = next(i for i, x in enumerate(h) if es_clasif(x))
            for f in filas:
                if len(f) > max(i_d, i_s) and f[0]:
                    columnas[f[0]] = {"descripcion": f[i_d], "sensibilidad_dato": _snake(f[i_s]), "origen_descripcion": "especificacion"}
    spec = {"ficha": ficha, "columnas": columnas}
    spec["hash"] = hash_spec(spec)
    return spec


def hash_spec(spec):
    return hashlib.sha256(json.dumps({"ficha": spec["ficha"], "columnas": spec["columnas"]}, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:16]


def leer_tarea(task_id, token, timeout=20):
    """Solo lectura. Devuelve (markdown_description, estado, miembros{nombre: correo}). Lanza excepción si falla (el bloque la captura)."""
    import urllib.request
    def get(url):
        req = urllib.request.Request(url, headers={"Authorization": token})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8"))
    t = get(f"{API}/task/{task_id}?include_markdown_description=true")
    miembros = {}
    try:
        for team in get(f"{API}/team").get("teams", []):
            for m in team.get("members", []):
                u = m.get("user", {})
                if u.get("username") and u.get("email"):
                    miembros[u["username"]] = u["email"]
    except Exception:
        pass   # sin lista de miembros el correo queda vacío y el validador lo avisa
    return t.get("markdown_description") or t.get("description") or "", (t.get("status") or {}).get("status", ""), miembros

```

## F. Evidencia de los dos casos aplicados (solo agregados; sin filas)
### Caso 1: gold_dev.academico.estaciones_regionales (VDP en /Build, tarea ClickUp en estado "doc", plantilla generación (a): "Clasificación de sensibilidad")
- 1.ª ejecución real con el bloque falló (SyntaxError: el lector incrustado traía triples comillas dobles que rompían la cabecera YAML del nodo); se corrigió convirtiéndolas y validando la celda completa con ast.parse.
- Tras corregir: tabla creada/actualizada y documentada en la misma corrida; 1 sentencia en la 1.ª corrida (COMMENT de la tabla), 0 en la repetición. Aviso: falta `subdominio`. SPEC_APROBADA = lo leído (hash igual).
- Efectos colaterales de re-ejecutar el VDP (no de la documentación): el MERGE con whenNotMatchedBySourceDelete eliminó 3 filas que ya no estaban en Silver (122 -> 119) y reordenó las columnas de fechas al final. Esto se informó con retraso: antes se había dicho que quedaban "mismos datos".
- El COMMENT de la tabla cambió al texto de ClickUp (granularidad con guion largo; fuentes compuestas por el parser: "<sistema> (capa X): tablas") respecto del texto aprobado a mano: pendiente revisión de Gobierno.
### Caso 2: gold_dev.funcionario.personas (VDP en /Productos_Refinados, tarea ClickUp en estado "paso a prod", plantilla generación (b): "Clasificación del dato", "Tipo de origen", mailto, tags por columna)
- Lector ajustado al 2.º formato; 39 pruebas offline OK (34 sobre estaciones_regionales + 5 con un texto de prueba inventado).
- Spec viva: 44 columnas leídas (13 normal, 28 personal, 3 sensible); 2 declaradas en la tarea y ausentes en la tabla (id_fondo_pension, id_plan_salud); subdominio vacío; responsable técnico resuelto a correo (viene en la tarea como enlace mailto).
- El nodo python final (patrón nuevo: marca "Salida del nodo", ESCRIBIR) recibió el bloque sin cambios de herramienta. Ejecutada 2 veces en dev como job serverless one-time: SUCCESS ambas. Tabla 26.158 filas antes y después, llaves únicas. 42/42 columnas con COMMENT (antes 0), 7 tags de tabla, tags de columna: sensibilidad normal 11 / personal 28 / sensible 3 (suma 42) y origen_descripcion=especificacion en 42. 1.ª corrida 86 sentencias, 2.ª 0. Estado APLICADO_CON_BRECHAS.
- Observación: la spec viva y el SPEC_APROBADA embebido se generaron en el mismo instante desde la misma lectura, por lo que "hash_leida == hash_aprobada" es tautológico; no hubo aprobación de Gobierno distinta de la lectura. Los tags de columna de sensibilidad vienen tal cual de la tarea (sin revisión de Gobierno). La tabla contiene datos personales de funcionarios (RUT, contacto, dirección, columnas sensibles).
- La tarea de Personas figura en "paso a prod": no se sabe si el VDP ya está en producción con otro contenido.
### Estado de la credencial
- Se usa un token PERSONAL temporal del usuario de ClickUp, guardado en un secret scope de Databricks (scope nuevo porque el scope existente `clickup` es de otra persona); cierre obligatorio pendiente (borrar clave, regenerar token, cargar token de cuenta de servicio). El token tiene los permisos completos del usuario en ClickUp (el bloque solo hace GET).
- Un scope previo creado con otro nombre quedó huérfano y vacío (requiere borrado por admin).
- El bloque escribe filas en una tabla de avisos en gold_dev.gobernanza.documentacion_avisos (campos: fecha_hora, tabla, task_id, modo, estado, lectura_clickup, egreso_clickup, hash_aprobada, hash_leida, sentencias, avisos); `sentencias` guarda el CONTEO de sentencias (INT); los avisos (columna `avisos`) llevan mensajes con nombres de columna. [Corregido tras la sentencia: el paquete decía "texto" por error.]
- El código del bloque y del lector se copia dentro de CADA VDP (no hay módulo común); cada nuevo producto implica regenerar la spec y reinsertar el bloque con una herramienta local (agregar_bloque.py).
