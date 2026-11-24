# Propuesta a Ingeniería: módulo común versionado para documentar en Unity Catalog desde los VDP

**De:** Victor Araneda (Dirección de Datos y Cómputo) · **Fecha:** 2026-11-24 · **Estado:** borrador para enviar (no enviado)
**Contexto:** revisión de diseño del 2026-11-23 (cinco auditores independientes, hechos con IA, más verificación del analista contra el código), que aprobó el uso en dev con cambios y **detuvo el paso a producción** hasta cumplir seis condiciones. Las condiciones y hallazgos que se mencionan en este documento están explicados en el Anexo.

---

## 1. Resumen

Los VDP ya pueden **crear y documentar su tabla en una sola ejecución** (COMMENT de tabla y columnas + tags de gobierno, leídos desde la tarea de ClickUp). Está probado en dev con dos productos (`academico.estaciones_regionales` y `funcionario.personas`).

Hoy el código que documenta (~270 líneas, versión 1.5) está **copiado dentro de cada VDP**. Antes de llevarlo a producción y extenderlo a los 35 PCD y al resto de los productos, proponemos **una sola copia versionada** que los VDP importen. Para eso necesitamos tres cosas de Ingeniería:

1. Un **Volume por ambiente** donde viva el módulo.
2. Un **paso en el CI** que lo publique (a dev en cada push, a prod en cada tag).
3. **Permisos** para que la identidad que ejecuta los Jobs lo lea.

**Decisión que se solicita:** aprobar este enfoque (o indicar la alternativa preferida) y asignar responsables para los puntos de la sección 5.

---

## 2. Problema

| Hoy | Consecuencia |
|---|---|
| El bloque se copia en el último nodo de cada VDP | Corregir un error exige editar y re-desplegar cada producto (36 PCD + productos Gold) |
| Cada VDP queda "congelado" en la versión con que se creó | Un cambio del bloque = un commit y un paso a producción **por producto** |
| No hay forma de saber qué versión corre en cada producto | Se registra `bloque_version` en cada ejecución, pero detectar no corrige |

La revisión del 2026-11-23 lo marcó como un hallazgo de severidad **alta que debe resolverse antes de escalar** a más productos: *el código del bloque está duplicado en cada VDP y no tiene versión*. Por eso exigió, como condición para producción, **decidir con Ingeniería dónde vive un módulo común y fijar la versión del bloque dentro de cada VDP**.

---

## 3. Propuesta

**Git como fuente, un Volume por ambiente como copia de ejecución, el CI como quien despliega.**

```
repo (rama dev / main)          CI                         Volume del ambiente            VDP (Job como git.pcd)
 doc_uc/ (módulo + versión) ──► publica en cada push  ──► /Volumes/gold_dev/gobernanza/   ──► import doc_uc (versión fija)
                                (dev) o cada tag (prod)     codigo/doc_uc/v1_5/
                                                          /Volumes/gold_prod/gobernanza/
                                                            codigo/doc_uc/v1_5/
```

**Cómo queda cada VDP.** El nodo final pasa de ~270 líneas a algo como:

```python
import sys
sys.path.insert(0, "/Volumes/gold_dev/gobernanza/codigo/doc_uc/v1_5")   # CI convierte gold_dev -> gold_prod
from doc_uc import documentar
documentar(tabla=table, task_id="86b8tqvf1", spec=SPEC_APROBADA)
```

- Cada VDP conserva solo lo propio del producto: el `task_id` y la `SPEC_APROBADA`.
- **Versión fija por directorio** (`v1_5/`): un cambio del módulo no altera lo ya aprobado en producción. Se pasa a una versión nueva cambiando una línea del VDP.
- La ruta lleva `gold_dev`, que el `sed` `_dev`→`_prod` del despliegue a producción ya convierte (el CI hoy verifica que no quede ningún `_dev`).
- **Si el módulo no se encuentra**, el VDP **sigue cargando sus datos**: un pequeño tramo en el nodo captura el error de import, imprime el aviso y termina sin documentar. La documentación nunca debe romper una carga.
- Todo el código del módulo pasa por **revisión de MR**, como el resto del repo. Hoy ese mismo código está repetido en cada VDP sin revisión centralizada; esta propuesta lo concentra en un punto revisable.

---

## 4. Qué sabemos del despliegue y qué no pudimos verificar

Lo que sabemos hoy del despliegue (leído del `README.md` y del `.gitlab-ci.yml` de `designer_data`; corríjannos si algo está mal):

- DEV: el push a `dev` dispara `deploy_designer_dev`, que ejecuta el Job de cada notebook cambiado como `git.pcd`.
- PROD: un tag sobre `main` dispara `deploy_designer_prod`, que **importa solo el notebook**, cambia `_dev`→`_prod` y hace upsert del Job como `git.pcd`.
- Por eso **un `.py` común dentro del repo no llega a producción** sin cambiar el CI, y por eso se propone el Volume.

Lo que **no pudimos verificar** con los permisos del analista:

| Punto | Qué pasó |
|---|---|
| ¿El CI puede publicar a un Volume? | Los jobs vienen de `pcd_uc/platform` (`ci/elt_designer_visual/…` y `cd/elt_designer_visual/…`), que el analista no puede leer |
| ¿`git.pcd` puede leer el Volume? | `git.pcd` es el usuario `git.pcd@uc.cl`; el analista no tiene `READ METADATA` sobre `gold_dev`/`gold_prod` y no puede ver sus permisos |
| Estado actual | `gold_prod` **no tiene Volumes**; `gold_dev` tiene 6, ninguno relacionado |

---

## 5. Solicitud concreta

| # | Qué | Quién (propuesto) | Ambiente |
|---|---|---|---|
| 1 | Crear el Volume `gobernanza.codigo` (nombre a gusto de Ingeniería) | Ingeniería | dev y prod |
| 2 | Paso de CI que copie `doc_uc/` del repo al Volume, en una ruta con versión (`doc_uc/v1_5/`) | Ingeniería | dev (push) y prod (tag) |
| 3 | `WRITE VOLUME` para la identidad del CI y `READ VOLUME` para `git.pcd@uc.cl` (o su grupo) | Ingeniería | dev y prod |
| 4 | Confirmar la ruta de import soportada en un Job serverless (`sys.path` con ruta `/Volumes/...`) | Ingeniería, con una prueba | dev |
| 5 | Dar a `git.pcd@uc.cl` lectura del secret scope del token de ClickUp (hoy `ddc-doc-clickup`/`clickup_token`) | Ingeniería | dev y prod |
| 6 | **Cuenta de servicio de ClickUp** con alcance mínimo, y cierre del token personal temporal | Ingeniería / Gobierno | dev y prod |
| 7 | Crear `gold_prod.gobernanza.documentacion_avisos_v2` (DDL listo: `planes/ddl_documentacion_avisos_v2.sql`) con `GRANT` a Gobierno y a `git.pcd` | Ingeniería | prod |
| 8 | Retención de la tabla de avisos (propuesta: 400 días) | Gobierno de datos (a validar) | prod |

---

## 6. Plan por fases

| Fase | Contenido | Quién | Criterio de salida |
|---|---|---|---|
| **0. Prueba de viabilidad en dev** | Crear el Volume de dev, subir el módulo a mano y correr **un** VDP piloto (`estaciones_regionales`) importándolo, ejecutado como `git.pcd` | Analista + Ingeniería | El Job termina en SUCCESS, importa el módulo y escribe su fila en la tabla de avisos |
| **1. CI en dev** | El paso de CI publica el módulo en cada push a `dev` | Ingeniería | Un cambio al módulo aparece en el Volume sin intervención manual |
| **2. Producción** | Volume de prod, permisos, tabla de avisos de prod, cuenta de servicio de ClickUp, y publicación por tag | Ingeniería | Un VDP piloto con el bloque corre en prod y deja su fila de avisos |
| **3. Extensión** | Migrar los demás productos (empezando por los PCD de nivel 0) | Analista | Cada VDP llama al módulo con versión fija |

Condición previa para producción, fuera de este pedido: **que el Coordinador de Gobierno firme la especificación aprobada** (descripciones y clasificación de sensibilidad de cada columna) de cada producto. La revisión detuvo producción hasta contar con esa firma, porque en prod el bloque aplica esa especificación tal como viaja en el commit del VDP.

---

## 7. Alternativas consideradas

| Alternativa | Por qué no se prefiere |
|---|---|
| **A. `.py` común en el repo, importado con `sys.path`** | El CI de prod importa solo notebooks: habría que modificar el CI igualmente, y la ruta del Git folder en dev está ligada al home de un usuario |
| **C. Paquete `.whl` instalado vía `environment`/`libraries` del Job** | Es lo más formal, pero exige un pipeline de build y modificar el `.job.json` (el CI hoy lo limpia). Puede ser el destino a largo plazo |
| **D. Notebook común con `%run`** | No sabemos si un `.designer.ipynb` lo admite, y es lo menos robusto para producción |
| **Seguir copiando el bloque en cada VDP** | Es lo que hay hoy: funciona con 2 productos y no escala a 36+ |

---

## 8. Riesgos y mitigaciones

| Riesgo | Mitigación |
|---|---|
| Un cambio del módulo altera la documentación de productos ya aprobados | Versión fija por directorio; subir de versión es un cambio explícito en cada VDP |
| El módulo no está disponible y el Job falla | El nodo captura el error de import: la carga continúa y queda el aviso en el log |
| Código con permiso de escribir `COMMENT` y tags en producción | Pasa por MR; la spec aprobada viaja en el commit del VDP; en prod ClickUp solo avisa de cambios; freno a rebajas de sensibilidad y valor previo con reversa |
| Token personal de ClickUp en el secret scope | Cuenta de servicio de alcance mínimo y cierre del personal antes de prod (fila 6) |
| `sed` `_dev`→`_prod` y la verificación de "ningún `_dev`" | El módulo no lleva rutas `_dev` salvo la del Volume, que el `sed` convierte |

---

## 9. Lo que ya está hecho (para dimensionar el esfuerzo)

- Bloque **v1.5** desplegado en dev en 2 productos, probado en vivo en modo solo-documentar (sin recargar datos).
- **Tabla de avisos v2** en dev (16 columnas: ambiente, versión del bloque, estado de la tarea, quién ejecutó, avisos críticos…).
- **16 pruebas negativas** con `spark` simulado: ClickUp caído, tarea cambiada, columna sensible sin clasificar, dato personal en una descripción, tabla de avisos sin permiso, entre otras.
- Hallazgos de la revisión ya resueltos en la herramienta: la comprobación posterior a aplicar ahora relee el estado real; ninguna clasificación de sensibilidad puede **bajar** por una edición de la tarea de ClickUp; se guarda el valor anterior de cada comentario y tag con la sentencia para revertirlo; existe un modo "solo documentar" que no recarga los datos; el estado distingue si ClickUp no pudo leerse; un fallo en una sentencia no deja la documentación a medias sin registro; y se retiró el código de simulación que había quedado en el bloque (detalle en el Anexo).
- Manual de uso: `documentacion/manual_documentacion_en_vdp.html`.

Pendientes de otros: firma de Gobierno de la especificación, `subdominio`, y las brechas de `personas` (`id_fondo_pension`, `id_plan_salud`).

---

## 10. Decisiones que se piden

- [ ] ¿Aprueban el enfoque Git → Volume → VDP, o prefieren otra alternativa de la sección 7?
- [ ] ¿Pueden hacer la **Fase 0** (Volume de dev + prueba con un VDP piloto) y confirmar la ruta de import? Es lo que decide si el resto es viable.
- [ ] ¿Quién asume cada punto de la sección 5 y con qué plazo?
- [ ] ¿Hay un lugar ya usado para código compartido que deberíamos preferir?

---

## Anexo. Glosario de los códigos de la revisión del 2026-11-23

La revisión numeró sus **hallazgos** con `H` y sus **condiciones para producción** con `B`. Se resumen aquí para que el documento se entienda sin ella.

**Hallazgos (H)**

| Código | Qué decía | Estado |
|---|---|---|
| H2 | La comprobación posterior a aplicar usaba el estado capturado *antes* de aplicar, así que no detectaba nada | Resuelto: relee el estado real |
| H3 | Quien editara la tarea de ClickUp podía **bajar** la clasificación de sensibilidad de una columna (por ejemplo de sensible a normal) y se aplicaba solo | Resuelto: una rebaja no se aplica sin la spec aprobada y queda un aviso |
| H4 | El código del bloque está duplicado en cada VDP y sin versión | **Es el objeto de esta propuesta** |
| H5 | No se guardaba el valor anterior de comentarios y tags, así que no había cómo revertir | Resuelto: tabla de valores previos con la sentencia de reversa |
| H6 | Documentar obligaba a re-ejecutar el VDP completo y recargar los datos | Resuelto: modo "solo documentar" |
| H7 | Token personal de ClickUp con permisos completos, aunque el bloque solo lee | **Pendiente (solicitud 6 de la sección 5)** |
| H8 | El estado de la tarea de ClickUp no condicionaba nada y "no se pudo leer ClickUp" quedaba como aplicado sin más | Resuelto: estado propio y aviso |
| H9 | Un fallo a mitad de las sentencias dejaba documentación parcial y sin registro | Resuelto: cada sentencia se aísla y siempre se registra |
| H12 | Código de simulación residual dentro del bloque | Resuelto: retirado |
| H16 | Tabla de avisos solo en dev, sin permisos de creación en prod ni retención | **Pendiente (solicitudes 7 y 8 de la sección 5)** |

**Condiciones para producción (B)**

| Código | Condición | Estado |
|---|---|---|
| B-1 | Firma real de Gobierno de la especificación aprobada | Pendiente (Gobierno) |
| B-2 | Corregir H2, H8 y H9 | Hecho |
| B-3 | Freno a las rebajas de sensibilidad y valor previo (H3 y H5) | Hecho |
| B-4 | Retirar la simulación (H12), fijar la versión del bloque en cada VDP y decidir con Ingeniería el módulo común (H4) | Parcial: falta la decisión de esta propuesta |
| B-5 | Token de cuenta de servicio con alcance mínimo, cierre del token personal y tabla de avisos de prod con permisos y retención (H7 y H16) | Pendiente (Ingeniería) |
| B-6 | Modo "solo documentar" (H6) | Hecho |
