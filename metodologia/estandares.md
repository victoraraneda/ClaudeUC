# Metodología del equipo: glosario y biblioteca de estándares

Actualizado: 2026-11-26. Responsable de mantenerla: el Analista Senior (según el traspaso de responsabilidades del 2026-11-18).
Regla de uso: el Coordinador define el **qué** y el Senior resuelve el **cómo**. Un estándar de esta lista solo vale para decidir sin consultar si **está aquí**.
Estado de cada entrada: todas salen de decisiones ya tomadas en el proyecto (`CLAUDE.md`, bitácora, pendientes). **Ninguna está aún confirmada por el Coordinador como estándar formal**: la columna "Confirmación" parte en "por confirmar".

## 1. Glosario

| Término | Qué significa |
|---|---|
| Carril rápido | Cambios o solicitudes que no necesitan volver al backlog ni a la exploración Silver para resolverse. Lo ideal es que retomen el flujo en una etapa anterior al QA de dev. Los principios y límites (qué va por el carril rápido) los define el Coordinador. |
| Evaluación de Pertinencia | Documento donde se evalúa si un equipo o persona solicita datos pertinentes para su proyecto. Lo revisa y aprueba Gabriela; una vez aprobado, el equipo de analistas toma el caso. Las derivaciones a este documento son decisión del Coordinador (nivel A). |
| Nivel A | Gobernanza de datos: datos personales o sensibles, definiciones que afectan a otras unidades, estándares nuevos. Lo revisa siempre el Coordinador. |
| Nivel B | Revisión técnica de productos y vistas estándar, incluidos cambios de lógica o modelado dentro de estándares. Lo revisa el Senior; el Coordinador muestrea (inicio: 1 de cada 5 productos; al arrancar, 1 de cada 2). |
| Nivel C | Cambios menores sin tocar la lógica (por ejemplo, agregar columnas) y hotfix. Se resuelven con verificaciones automáticas y el autochequeo del analista. |
| Verificaciones automáticas | Los trabajos de revisión que ya implementaron los analistas junior. **Por inventariar**: aún no están listadas aquí. |
| Primera vez | Caso que no encaja en un estándar existente: el Senior pide el estándar de acción al Coordinador y lo documenta aquí. |

## 2. Qué se escala al Coordinador (y qué no)
Solo llega al Coordinador: una decisión de nivel A; un caso técnico sin estándar documentado; una solicitud en riesgo de incumplir el SLA de entrega; un pedido de cambio de prioridad de un solicitante o jefatura; un bloqueo que depende de otra área y lleva más de 3 días hábiles. Todo lo demás lo resuelve el Senior y se registra en la tarea.

### Qué escala un analista al Senior (confirmado por el usuario, 2026-11-26)
Un analista lleva al Senior: un caso sin estándar o dudoso (primera vez); un caso que toca datos personales o sensibles, una definición que afecta a otras unidades, una excepción o un estándar nuevo (nivel A); el riesgo de no llegar al plazo, apenas se note; un bloqueo de otra área de más de 3 días hábiles; un pedido de cambio de prioridad o de alcance de un solicitante o jefatura; un "cambio menor" que termina tocando la lógica (pasa a nivel B); y cualquier cosa que implique escribir en producción o compartir datos personales.

## 3. Estándares vigentes

| ID | Estándar | Alcance | Origen | Confirmación |
|---|---|---|---|---|
| E-01 | Esquema en singular y tablas en plural (`gold_dev.estudiante.personas`). Los esquemas en plural son legado. | Solo lo construido en VDP; `pcd` y legado no VDP no se renombran | CLAUDE.md, decisión del equipo | por confirmar |
| E-02 | RUT y DV con el sufijo del dominio: `rut_estudiante`, `rut_academico`, `rut_funcionario`. Nunca `rut` o `dv` a secas en productos nuevos. | Solo VDP | CLAUDE.md | por confirmar |
| E-03 | Excepción por rol al E-02: si la persona de la columna no es la del producto, el sufijo sigue su rol (`rut_docente` en `estudiante.secciones`, `rut_supervisor` en `funcionario`). | Solo VDP | 2026-11-11 | por confirmar |
| E-04 | Columnas de auditoría al final y en este orden: `fuente_origen`, `fecha_creacion_origen`, `fecha_actualizacion_origen`, `fecha_creacion`, `fecha_actualizacion`. | Productos Gold | CLAUDE.md | por confirmar |
| E-05 | SQL con columnas tipadas (`CAST(x AS STRING)`, `TRY_CAST(x AS INT\|DATE\|TIMESTAMP)`), nombres en `snake_case` y estados traducidos con `CASE` ("Vigente" y "No vigente"). | Productos Gold | CLAUDE.md | por confirmar |
| E-06 | Salida con `write_mode: overwrite` a `gold_dev.<dominio>.<producto>`. | Productos Gold | CLAUDE.md | por confirmar |
| E-07 | Escritura solo en `*_dev`. Lectura de `gold_prod` permitida para comparar. El paso a producción lo hace Ingeniería (VDP y `job.json` en la rama `dev` de `designer_data`). | Todo el equipo | CLAUDE.md | por confirmar |
| E-08 | Tras renombrar una columna, la antigua no debe quedar en la tabla: se verifica en `information_schema` después de cada re-ejecución. | Cambios de nombres | 2026-11-16, decisión del usuario | por confirmar |
| E-09 | Tags de vocabulario controlado en `snake_case`: `clasificacion_producto` (`publico`, `interno`, `confidencial`), `sensibilidad_dato` (`normal`, `personal`, `sensible`), `origen_descripcion` (`especificacion`, `generada_por_ia`, `curada_manualmente`), `dominio`, `subdominio`. | Documentación UC | 2026-11-17 | por confirmar |
| E-10 | `clasificacion_producto` (de la tabla) y `sensibilidad_dato` (de cada columna) son dimensiones distintas: no se cruzan ni se corrigen una con la otra. `Generada por IA` solo para Silver o Bronze. | Documentación UC | 2026-11-11 | por confirmar |
| E-11 | `responsable_tecnico` va con el correo, no el nombre. Los tags de steward se llaman `data_steward_producto` y `data_steward_origen`; `data_steward_producto` con el formato `DDC - Analista QA`. | Documentación UC | 2026-11-17 | por confirmar |
| E-12 | `subdominio`: `snake_case`, vocabulario abierto. Mientras no esté definido por Gobierno, su ausencia es solo una advertencia. | Documentación UC | 2026-11-17 | **pendiente de definir** |
| E-13 | Si un cambio toca granularidad, llave primaria, vocabulario o clasificación, el producto vuelve a Spec Gold y requiere re-aprobación. | Documentación UC | Manual UC v0.2 | por confirmar |
| E-14 | Vistas y cubos: nombre `cubo_<entidad>_<cliente>`; su SQL vive en `sqlassets`. Las vistas en VDP son exploratorias: no se crean como VDP sin que se pida. | Vistas | CLAUDE.md | por confirmar |
| E-15 | No se traen filas con datos personales al chat ni se guardan exports de notebooks con outputs. Se trabaja con esquema, conteos y agregados. | Todo el equipo | CLAUDE.md | por confirmar |
| E-16 | Flujo de estados en ClickUp (Productos base): intake, backlog, xplore silver, spec gold, build, qa dev, doc, gobd gate, paso a prod, qa prod, complete. | Productos base | CLAUDE.md | por confirmar |

## 4. Cómo se agrega un estándar nuevo
1. Aparece un caso que no encaja: es "primera vez". El Senior lo levanta personalmente al Coordinador y pide el estándar (ver skill `registro-decision-tecnica`); queda anotado en [`escalamientos.md`](escalamientos.md).
2. Con la respuesta, se agrega una fila aquí con el siguiente ID (E-17, E-18…), su alcance, el origen con fecha y quién lo definió.
3. Se avisa al equipo en la daily o en la retro, que es donde se socializa.
4. Un estándar que cambia se corrige en su fila (con fecha); no se deja uno viejo conviviendo con el nuevo.

## 5. Pendientes de esta biblioteca
- Inventariar las verificaciones automáticas de los analistas junior (nivel C).
- Que el Coordinador confirme o corrija cada estándar (columna "Confirmación").
- Definir los principios y límites del carril rápido.
- Definir el SLA de entrega (el traspaso lo nombra pero no da valores).
