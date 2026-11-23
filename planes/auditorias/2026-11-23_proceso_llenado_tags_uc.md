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
