# Auditoría (modo ligero): propuesta a Ingeniería sobre el módulo común — 2026-11-25

Material auditado: `planes/propuesta_ingenieria_modulo_comun.md` (versión del 2026-11-24, sin datos; correos y nombre enmascarados en el paquete). Cinco auditores sin revisión cruzada; veredicto y verificaciones del hilo principal.

## 0. Sentencia

| Qué | Sentencia |
|---|---|
| El documento tal como estaba | **Aprobar con cambios** (no enviar tal cual). Los cambios resultantes ya se aplicaron en una versión nueva |
| La propuesta técnica, Fase 0 en dev | **Aprobar**: es solo una prueba de viabilidad |
| La propuesta técnica, producción | **Detener** hasta cumplir las condiciones de la sección 4 (sin cambio respecto de la sentencia del 2026-11-23) |

## 1. Hallazgos confirmados

| # | Sev. | Hallazgo | Evidencia / verificación | Estado |
|---|---|---|---|---|
| 1 | Alto | Fallo silencioso si el módulo no se encuentra: el VDP carga pero queda sin documentar, sin fila de aviso | §3 y §8 de la versión anterior; lo describieron 3 auditores | Corregido: estado `MODULO_NO_ENCONTRADO` con fila de aviso y pregunta a Ingeniería (continuar o fallar) |
| 2 | Alto | La "versión fija" no es inmutable si el CI sobrescribe `v1_5/` | §3 y §5 | Corregido: en prod se publica solo si no existe; las versiones anteriores no se borran |
| 3 | Alto | Quien escribe en el Volume ejecuta código como `git.pcd` (con acceso al scope y a metadatos de prod); "pasa por MR" no cubre quién tiene `WRITE VOLUME` | §3, §5 | Corregido: escritura solo para el CI, tags protegidos, sin subidas manuales en prod |
| 4 | Alto | Orden de despliegue: si el tag despliega el VDP antes de publicar el módulo, queda sin documentar | §6, Fase 2 (sin secuencia) | Corregido: el CI publica antes de importar notebooks y falla si falta la versión |
| 5 | Alto | La Fase 0 dependía de permisos y del scope, listados como posteriores | §5 contra §6 | Corregido: las filas 1 a 3 quedan como requisito de la Fase 0 |
| 6 | Medio | Cifras inconsistentes: "~270 líneas", "36 PCD" contra "35", "tres cosas" contra ocho solicitudes | **Verificado:** `bloque_doc.py` tiene 289 líneas y `lector_clickup.py` 161, en total 450. Quedan 35 VDP de `pcd` por pasar a prod (36 creados, 1 ya en prod) | Corregido |
| 7 | Medio | Jerga sin explicar: bloque, spec aprobada, subdominio, Coordinador de Gobierno | Texto | Corregido: VDP, bloque y spec se definen; `subdominio` se describe como etiqueta de gobierno |
| 8 | Medio | Mención a que los auditores eran IA, referencias a documentos y a "seis condiciones" que el lector no tiene, marcadores internos, tono de eslogan, exceso de tablas y negritas, voces mezcladas, alternativas rotuladas A, C, D | Texto; **pedido expreso del usuario** | Corregido: reescrito en primera persona, sin menciones a IA ni al consejo |
| 9 | Medio | Faltaban plazos y un "sí/no" limpio: las decisiones mezclaban la Fase 0 con el resto | §10 | Corregido: la Fase 0 se pide por separado, con un plazo |
| 10 | Medio | La firma de Gobierno bloquea prod y no figuraba en el plan | §6 | Corregido: párrafo bajo el plan por fases |
| 11 | Bajo | El ejemplo de código no pasaba la tabla de avisos; el módulo no puede llevar esa constante (hallazgo del hilo principal) | Código real: hoy es una constante sustituida al insertar el bloque (`{{AVISOS_TABLA}}`) | Corregido en el ejemplo y en el texto |
| 12 | Bajo | El documento nombra scopes, rutas del repo de plataforma y cuentas: mapa de ataque si se reenvía | §4, §5 | Mitigado con un aviso de uso interno; los nombres se mantienen porque Ingeniería los necesita |

## 2. Discrepancias y calibración

- **Fallo silencioso (auditores 3 y 5 lo pusieron *crítico*):** se calibra a *alto*. La carga de datos ya terminó cuando se documenta, así que lo que se pierde es la documentación, no los datos; el riesgo real es que nadie lo note. Por eso la mitigación es dejar una fila de aviso y dejar la decisión final a Ingeniería.
- **Integridad del Volume (auditor 2: *crítico*):** *alto*. Es un riesgo de diseño que la propuesta ahora mitiga y que Ingeniería debe confirmar.
- **Costo de la versión en la ruta (auditores 3 y 5):** es una compensación real, porque subir de versión implica cambiar una línea en cada VDP. Se mantiene a propósito, ya que hace explícito qué corre en producción, y el documento lo reconoce. No se cambió el diseño.
- **Hilo principal:** al verificar se vio que el ejemplo no pasaba la tabla de avisos y que el módulo no puede llevar la constante `gold_dev`. Ya está corregido.

## 3. Descartados

- *"El comentario `# CI convierte gold_dev -> gold_prod` rompe la verificación de que no quede ningún `_dev`"* (auditor 1): el `sed` reemplaza todas las apariciones, incluido el comentario. Además el comentario ya no está.
- *"La jerga VDP y PCD no se explica"* (auditor 4): se acepta en parte. VDP y PCD son términos del propio repo de Ingeniería (`designer_data`, grupo `mdi_pcd_uc`). Se explicó VDP en la primera mención y PCD se dejó.
- *"No se demostró que hoy el código no se revise"* (auditor 1): válido. Se quitó la frase y se reemplazó por el problema concreto: el código viaja dentro del JSON del notebook, donde es difícil de revisar.
- *"Las 16 pruebas, las 16 columnas y los dos productos probados no están respaldados"*: verificados. Hay 16 llamadas `check` en `test_negativas.py`, 16 columnas en `documentacion_avisos_v2` y dos filas de la v2 con bloque 1.5.
- *"Falta la alternativa B"*: era un error de rotulado, no una alternativa omitida. Se renumeró de 1 a 4.
- Auditor 3, "faltan USE CATALOG y MANAGE": se agregó "los permisos de uso de catálogo y esquema que correspondan". Los privilegios exactos los define Ingeniería.

## 4. Condiciones para pasar de ambiente

**Para ejecutar la Fase 0 en dev:** Volume de dev; `READ VOLUME` para `git.pcd`; lectura del scope de ClickUp para `git.pcd`; tabla de avisos v2 (existe en `gold_dev`, verificada el 2026-11-24).

**Para producción (sin cambios):** firma de Gobierno de la spec de cada producto; cuenta de servicio de ClickUp y cierre del token personal; tabla de avisos de prod con permisos y retención; Volume de prod con escritura solo para el CI; decisión sobre el caso "módulo no encontrado".

## 5. Reparos, sugerencias y advertencias

**Reparos:** (1) la versión anterior del documento citaba una revisión hecha con IA y códigos internos sin explicar, contenido que el lector no podía usar. (2) El ejemplo de código del borrador anterior no era compatible con el diseño real, porque dejaba una constante de ambiente dentro del módulo.

**Sugerencias:** adjuntar el DDL de la tabla de avisos al enviar; ofrecer el `.whl` como destino a largo plazo si Ingeniería lo prefiere; probar el caso de versión inexistente ya en la Fase 0.

**Advertencias:** no extrapolar la prueba de la Fase 0 (un VDP, en dev) a los 35 VDP de `pcd`; no pasar un VDP con el bloque a un commit de prod sin la firma de Gobierno (`funcionario.personas` ya existe en `gold_prod`).

## 6. Decisiones que son de otra persona

- **Ingeniería:** viabilidad del import desde un Volume en serverless y en Designer; capacidad del CI para publicar; permisos; si el Job debe fallar cuando el módulo no se encuentra; política de retiro de versiones.
- **Coordinador de Gobierno:** firma de la spec; retención de la tabla de avisos.
- **Victor:** enviar el documento y por qué canal; el plazo que se pide.

## 7. Chequeos permanentes (los que aplicaron)

Aplicaron el 1 (aprobación real: la firma), el 5 (reversibilidad, ya resuelta en el bloque), el 7 (ambientes y orden de despliegue), el 8 (credenciales: token personal temporal), el 10 (replicabilidad, que es el objeto del documento) y el 12 (calidad del paquete: se contrastaron las cifras con el código). Los demás no aplican a un documento de propuesta.

## Límite

Los cinco auditores fueron el mismo modelo, sin revisión cruzada (modo ligero). Esto no sustituye la opinión de Ingeniería, que es quien puede confirmar lo técnico.
