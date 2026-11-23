---
name: auditoria-multiagente
description: Audita con varios agentes independientes decisiones de proceso o de diseño de los productos Gold, en especial el proceso de llenado de tags y COMMENT de Unity Catalog a partir de las tareas de ClickUp. Cinco auditores con ángulos distintos, revisión cruzada anónima opcional y un veredicto con evidencia. Úsala SOLO a pedido del usuario ("auditar", "auditoría multiagente", "consejo de auditores"); no es un paso del ciclo del VDP. Solo lectura; los agentes reciben material sin datos (nunca filas, RUT ni nombres).
---

# Auditoría multiagente de decisiones (adaptada del patrón "LLM Council")

Inspirada en el patrón de consejo con revisión cruzada (revisada en `aiwithremy/claude-skills-llm-council`, 2026-11-23), pero **rehecha para
nuestras reglas**: no escanea el workspace, no guarda transcripciones con contexto, no se activa sola y los agentes solo ven un paquete sin datos.
Los agentes son el mismo modelo: sus errores pueden correlacionarse. **El resultado es insumo para la decisión de Victor y de Gobierno de Datos, no la reemplaza.**

## Alcance (decisión del usuario, 2026-11-23)
- Sirve para auditar **decisiones de proceso o de diseño**, a pedido. **No es un paso del ciclo del VDP** ni un requisito para avanzar de estado en ClickUp.
- Caso de uso principal: **el proceso de llenado de tags y COMMENT de Unity Catalog** en los productos Gold a partir de la información de las tareas de ClickUp
  (qué se extrae, cómo se valida, dónde se registra, cómo se aplica, cómo se ejecuta junto a los VDP y qué pasa en producción).
- **Nunca** se pegan filas con RUT, nombres ni valores de muestra; el material son documentos de diseño, esquemas, reglas y propuestas.
- Para auditar el diseño de un proceso, el "paquete" es el documento de diseño (más las decisiones vigentes); `armar_paquete.py` es opcional y sirve cuando se
  audita la documentación de un objeto concreto.

## Reglas de seguridad (no negociables)
1. **Solo lectura.** No escribe en Databricks ni en ClickUp. Comentar en una tarea solo se propone; se hace con confirmación del usuario.
2. **Paquete sin datos.** Los agentes reciben únicamente el paquete (esquema, comentarios, tags, propuesta, extracto de la spec). Nunca filas, valores de muestra,
   RUT ni nombres de estudiantes o funcionarios. Los correos se enmascaran (`<correo>`); las personas se nombran por rol.
3. **Sin escaneo libre.** El hilo principal elige qué archivos entran al paquete (lista blanca: tarea ClickUp indicada, esquema del objeto, CSV/registro de ese
   producto, las decisiones vigentes de abajo). No se leen `CLAUDE.md` completo, memoria ni otros archivos.
4. **Catálogos:** solo `*_dev` y `gold_prod` en lectura. Cualquier otro `*_prod` requiere preguntar antes.
5. **Los agentes no usan herramientas.** Se les indica que respondan solo con el paquete; el hilo principal verifica los hechos con lecturas propias.
6. **Sin transcripciones con contexto.** El único archivo que se escribe es el informe final (sin datos) en `planes/auditorias/`.
7. **Activación explícita.** No dispararla por frases genéricas ("should I", "cuál opción"). Informar el costo antes de lanzar.

## Procedimiento
### Paso 0. Pre-chequeos deterministas (siempre antes de los agentes)
- Si se audita la documentación de un objeto: `documentar.py` sobre los CSV (errores y advertencias) y, si aplica, contraste de esquema (skill `contraste-tablas`).
- Lo que un script puede decidir **no se le pregunta a un agente**.

### Paso 1. Armar el paquete
```bash
python -I .claude/skills/auditoria-multiagente/armar_paquete.py --objeto gold_dev.<esquema>.<tabla> \
       [--productos <productos.csv> --columnas <columnas.csv>] --salida planes/auditorias/paquete_<tabla>.md
```
Luego el hilo principal lee la tarea ClickUp (solo lectura) y pega en la sección 5 **solo los campos relevantes**: ficha, campos requeridos, tags de clasificación,
comentarios de revisión que afecten a las columnas. Sin datos personales. Agregar la **pregunta de auditoría** concreta (una frase) y las **decisiones vigentes**:
snake_case en tags de vocabulario; `responsable_tecnico` = correo; `subdominio` opcional hasta que lo defina el Coordinador; esquema singular/tablas plural;
`rut_<dominio>`/`dv_<dominio>` (excepción por rol); `clasificacion_producto` (tabla) distinta de `sensibilidad_dato` (columna); `Generada por IA` solo para Silver/Bronze.

### Paso 2. Cinco auditores en paralelo (sub-agentes `general-purpose`, mismo mensaje)
Cada uno recibe: su rol, el paquete completo y la instrucción de **buscar activamente fallas** en su ángulo, citar evidencia del paquete (sección y fila/columna) y no usar herramientas.
Salida: 150-300 palabras, lista de hallazgos con **severidad** (crítico/alto/medio/bajo), **evidencia** y **qué verificar**.

| # | Auditor | Ángulo |
|---|---|---|
| 1 | **Fidelidad a la fuente** | ¿La propuesta dice lo que dice la spec? Inventos, omisiones, contradicciones, texto "plausible" sin respaldo. |
| 2 | **Privacidad y sensibilidad** | Ley 21.719: clasificación de cada columna (RUT, nombres, género, contacto, identificadores indirectos), COMMENT que filtre información, tag de tabla vs columna mal cruzados. |
| 3 | **Contrato y consumidores** | Nombres, tipos y orden vs prod y vs la norma; efectos en cubos/vistas y en jobs; cambios de tipo silenciosos. |
| 4 | **Gobierno y estándares** | Vocabularios, snake_case, obligatorios, trazabilidad (`origen_descripcion`), consistencia con otros productos documentados, responsables. |
| 5 | **Operación y replicabilidad** | Idempotencia, ejecución por el service principal, qué pasa si falla, rollback, orden respecto de otros productos, dependencias. |

Plantilla del prompt de cada auditor:
```
Eres el auditor "<ROL>" de una auditoría de decisiones sobre un producto de datos. Ángulo: <ÁNGULO>.
Trabaja SOLO con el paquete siguiente; no uses herramientas ni accedas a archivos, bases de datos ni internet. Si algo no está en el paquete, dilo como "no verificable".
Busca activamente qué está mal o es riesgoso. No equilibres, no halagues. Para cada hallazgo: severidad, evidencia (sección y columna/fila del paquete) y qué verificar.
150-300 palabras, sin preámbulo.
--- PREGUNTA DE AUDITORÍA ---
<pregunta>
--- PAQUETE ---
<paquete>
```

### Paso 3. Revisión cruzada anónima (5 revisores en paralelo; modo ligero: omitir este paso)
Barajar las 5 respuestas como A-E. Cada revisor responde, en menos de 200 palabras: (1) qué hallazgos **no tienen evidencia** en el paquete (posible invención),
(2) qué severidades están mal calibradas, (3) qué faltó que ninguno vio. Mismas reglas: sin herramientas, solo paquete y respuestas.

### Paso 4. Veredicto (lo redacta el hilo principal, no un sub-agente)
**Se hace SIEMPRE que se invoque el consejo** (decisión del usuario, 2026-11-23): auditar, deliberar (revisión cruzada) y **sentenciar**, con acotaciones, reparos, sugerencias y advertencias.
Antes de redactar, el hilo principal **verifica por su cuenta** cada hallazgo que se pueda comprobar (leer el código, la spec —solo nombres de columna—, `information_schema`, `gold_prod` en solo lectura). Un hallazgo que el código o los metadatos refutan va a "Descartados"; uno que ningún auditor vio pero el hilo principal descubre al verificar se agrega (marcando que es del hilo principal).
Estructura obligatoria del informe:
0. **Sentencia** al inicio: separada por ambiente (dev / prod) y por caso cuando se auditan varios: *aprobar / aprobar con cambios / detener*.
1. **Hallazgos confirmados**: tabla con número, severidad, hallazgo y evidencia (archivo y línea, sección, consulta). Lo no verificable se marca "verificar".
2. **Discrepancias**: dónde los auditores o los revisores chocan, y la calibración de severidad que adopta el hilo principal con su razón.
3. **Descartados**: hallazgos sin evidencia o refutados, con la causa (para que se vea qué se rechazó). Incluir los errores del propio paquete o del hilo principal que los agentes heredaron.
4. **Condiciones para pasar de ambiente** (p. ej. B-1…B-n para producción): lista concreta y verificable.
5. **Acotaciones y reparos / Sugerencias / Advertencias** (tres bloques separados): reparos = lo hecho que debe corregirse o no repetirse (incluye fallas de proceso del propio equipo: informar tarde, afirmaciones inexactas); sugerencias = mejoras; advertencias = riesgos si se avanza sin atender.
6. **Decisiones que son de otra persona** (Coordinador de Gobierno, Ingeniería, Data Owner, Victor).

### Chequeos permanentes (se aplican en cada invocación, con prioridad cuando se audita el llenado de UC dentro de los VDP)
Surgieron de la sentencia del 2026-11-23 (`planes/auditorias/2026-11-23_consejo_documentacion_en_vdp_dos_casos.md`); el hilo principal los revisa y los auditores reciben esta lista en su prompt:
1. **¿La "aprobación" es real?** Que `SPEC_APROBADA`/versión aprobada no salga de la misma lectura que se compara (tautología de hash); firma de Gobierno y hash registrado fuera de la fuente editable.
2. **Comprobaciones circulares:** toda verificación posterior debe releer el estado real (no variables capturadas antes de aplicar) y compararse contra algo distinto de lo que se aplicó.
3. **Degradación:** ¿puede una edición de la fuente bajar una clasificación sin freno ni aviso? ¿hay coherencia nombre de columna ↔ clasificación, no solo "falta valor"?
4. **Fallo parcial y estado:** `try` por sentencia, registro siempre escrito, estados que reflejen `SIN_LECTURA`, condición por estado de la tarea de ClickUp.
5. **Reversibilidad:** ¿se guarda el valor anterior para revertir?
6. **Acople datos/documentación:** ¿documentar obliga a re-ejecutar la carga? Informar **antes** de ejecutar qué cambia en datos (conteos, filas borradas por MERGE, orden de columnas).
7. **Ambientes:** ¿el producto ya existe en `gold_prod` (solo lectura de metadatos)? ¿qué viaja en el próximo commit y en qué modo corre? ¿tabla de avisos, permisos y retención por ambiente?
8. **Credenciales:** alcance, ACL, temporalidad y cierre del token; scopes huérfanos.
9. **Escáner de PII y textos libres:** qué campos cubre (incluidos responsables y stewards), qué patrones (RUT sin guion, teléfonos, nombres).
10. **Replicabilidad:** código duplicado por VDP, versión del bloque dentro de cada VDP, código de simulación residual, patrones de nodo no probados, pruebas negativas (ClickUp caído, token vencido, plantilla distinta).
11. **Sensibilidad de los casos:** revisar solo nombres de columna y conteos; marcar "verificar con Gobierno" las columnas `normal` que sean identificadores indirectos o derivados de datos personales.
12. **Calidad del paquete:** antes de lanzar, contrastar cada afirmación del paquete que describa código o datos con el código real (un error del paquete se propaga a los cinco auditores).

### Paso 5. Entrega y registro
- Informe en `planes/auditorias/<AAAA-MM-DD>_<objeto>.md` (sin datos ni correos). Borrar el paquete si contiene algo que no deba quedar.
- Actualizar `planes/bitacora.md` (qué se auditó, resultado, quién decide) y abrir `P-xx` si hay pendientes.
- Proponer al usuario un comentario resumen en la tarea ClickUp; **no publicarlo sin su OK**.

## Costo y modos
- **Completo:** 5 auditores + 5 revisores = 10 sub-agentes + veredicto del hilo principal. Es el modo cuando el usuario pide "deliberar", "auditen y sentencien" o equivalente; ahí su pedido cuenta como OK del costo.
- **Ligero:** 5 auditores, sin revisión cruzada = 5 sub-agentes (por defecto si el usuario no pide deliberación).
- Informar el modo y el costo aproximado antes de lanzar; esperar el OK del usuario salvo que el pedido ya lo incluya.
- **Mecánica que funcionó (2026-11-23):** los agentes leen un único archivo de paquete (`planes/auditorias/paquete_consejo_<fecha>.md`, sin datos ni correos, lectura en partes si se trunca) en vez de recibirlo pegado; se les prohíbe abrir otro archivo. Los revisores reciben un resumen de las cinco respuestas (A-E, orden barajado). Lanzar los **cinco** revisores del modo completo (la sesión del 2026-11-23 lanzó solo 2: quedó como "completo parcial").

## Límites conocidos
- Mismo modelo en todos los agentes: no es una segunda opinión independiente de un humano. Lo decisivo siguen siendo las verificaciones deterministas y la revisión del Coordinador de Gobierno.
- Un agente solo ve lo que hay en el paquete: si la spec de ClickUp está incompleta, el hallazgo correcto puede ser "falta información", no un error.
- Los agentes podrían usar herramientas pese a la instrucción: por eso el hilo principal no ejecuta nada que ellos sugieran y verifica todo con lecturas propias.
