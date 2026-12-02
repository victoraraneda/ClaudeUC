# Incidencia de decretos: planes A y B replanteados solo para `silver_prod` (versión 3)

2026-12-02 · Victor Araneda · Reemplaza, en lo que cambia el alcance, a `planes/plan_incidencia_decretos_2026-12-01.md` (plan A) y `planes/plan_b_incidencia_decretos_2026-12-01.md` (plan B v2) · Tarea [Decretos](https://app.clickup.com/t/86b8trvvp) · Plazo que pidió el Coordinador: viernes 4 de diciembre
Los dos documentos anteriores siguen como historial (llevan una nota que apunta a este). El informe del consejo (`planes/auditorias/2026-12-01_plan_b_incidencia_decretos.md`) juzgó el plan B v2, no esta versión: las correcciones K-1 a K-11 se conservan, salvo las que dependían de Gold (ver sección 9).

## 1. Alcance (decisión de Victor, 2026-12-02)
**Solo `silver_prod.decretos`** (`decrees_requests` y `decrees_dn_current`) frente al sistema de origen. Queda **fuera**:
- `gold_dev` y `gold_prod` (producto `academico.decretos`, vistas y cubos): no se miden, no se corrigen y no se les hace QA en esta incidencia.
- La comparación Dev contra Prod (ni de Silver ni de Gold): no se usa `silver_dev`.

Qué cambia en la práctica: desaparecen la clase A «la causamos nosotros» (era la lógica de Gold), el contraste Gold contra Silver y las 15 filas (C-4, I-9), el trabajo de corrección de Karina y el QA de Patricio sobre Gold, y el comentario del COMMENT de `numero_solicitud` (columna de Gold). Si más adelante se quiere incluir Gold, se reabre como una incidencia aparte.

## 2. Qué se pidió (comentario del Coordinador del 1-12) y cómo queda con este alcance
| # | Tarea original | Con alcance solo Silver |
|---|---|---|
| T1 | Consolidar las inconsistencias abiertas (incluidos los `id_decreto` duplicados) y confirmar con Karina e Ingeniería | Igual, pero solo las que se ven en `silver_prod`. Karina confirma cuáles de sus hallazgos de QA nacen en Silver |
| T2 | Verificar con Ingeniería que Silver tenga lo mismo que el origen y comparar conteos Dev y Prod | **Solo Silver contra origen.** Dev contra Prod sale del alcance |
| T3 | Coordinar con Karina y Patricio la corrección y el QA | Karina confirma qué persiste en Silver; la **corrección de Gold queda fuera**. **Patricio mantiene su QA** (QA-01, 04, 06 y 19, decisión de Victor del 2026-12-02): se repite cuando Karina confirme y se informa su resultado aparte, aclarando que mide el producto y no solo Silver |
| T4 | Informar el estado y qué falta | Igual, el viernes 4, con el alcance dicho al inicio |

## 3. Hechos que sostienen el plan (solo `silver_prod`; medidos el 2026-12-01, solo lecturas; vigencia de conteos: 7 días, hasta el 2026-12-08)
| Hecho | Dato |
|---|---|
| Tamaño | `decrees_requests` 107.907 filas; `decrees_dn_current` 2.159 filas |
| `id_decreto` repetido | **128 códigos de decreto con más de un RUT** en `decrees_requests`. En los 128 se verificó (sobre el producto Gold, que lee de Silver) que todo es idéntico salvo el RUT; **verificar la misma comparación directamente en Silver** |
| Llave | La combinación decreto + RUT + unidad + fechas + estado + categoría no tiene duplicados; el `id_decreto` solo no es único |
| Reporte de origen contra Silver | Reporte del **25-09** (caducado, ver C-8). De las 231 filas de la hoja «No están en silver», **164 coinciden** por RUT, categoría, planta y fecha fin; **67 no** (56 solo en fecha fin, 4 en categoría+planta+fecha, 3 solo en categoría, 3 con RUT ausente, 1 en categoría+fecha). De los 56, 12 difieren por un día. La comparación no usa número de solicitud ni `id_decreto` (decisión del 1-12: son sistemas con orígenes distintos) |
| Límite del método | De los 164 que coinciden, 158 son «Rectificación Firmada»: coinciden con un decreto de iguales atributos (posiblemente el original); no prueba que la solicitud misma esté en Silver |
| `decrees_dn_current` | De 7 decretos firmados con fecha fin posterior al 1-12, **5 no aparecen**; la regla con que se arma esa tabla no está verificada |
| Análisis del reporte del 25-09 (planteamiento a Ingeniería) | 283 solicitudes con otro RUT en Silver; 2.724 «Firmadas» en el reporte y «Aprobado Nivel III» en Silver; 240 del reporte que no llegan (215 rectificaciones firmadas); 459 de Silver que el reporte no trae |
| Lo que no sabemos | Qué entrega hoy el sistema de origen y qué entrega el endpoint: no hay extracción actual ni conteo del endpoint |

## 4. Cómo se clasifica cada inconsistencia (sin la clase A)
| Clase | Qué es | Qué hacemos |
|---|---|---|
| **N · Nivel A (datos personales)** | Toca la exactitud de un dato personal (RUT distinto, persona posiblemente equivocada, `id_decreto` con dos RUT) | Va al Coordinador **antes** de clasificarla o aceptarla; se confirma con el origen cuál RUT es el correcto |
| **B · Riesgo propuesto para aceptar** | No genera problema a quienes consumen Silver, **con C-1 y C-2 cumplidas** | Se documenta (C-5) y se pide la firma del Coordinador |
| **C · Reflejo de la fuente** | Silver coincide con lo que entrega la fuente (medido, C-3) pero eso no coincide con el origen | Se informa con evidencia y se pide decisión; si quieren igualar al origen, se extrae del origen |
| **D · Sin determinar** | Falta evidencia o respuesta de Ingeniería | Dueño y fecha. Si vence sin respuesta, se informa como «sin evidencia» y se escala; **no pasa a C** |
| **E · Problema de carga** | Silver no coincide con lo que la fuente entrega | Escalar a Ingeniería; si no se corrige en el plazo, se informa con la decisión pendiente |

## 5. Árbol de decisión (versión 3, sin el paso de Gold)
```
Inconsistencia detectada en silver_prod
│
├─ 0. ¿Toca datos personales? (RUT distinto, persona posiblemente equivocada,
│     un id de decreto con dos RUT)
│     └─ SÍ → Clase N (nivel A): INFORMAR AL COORDINADOR antes de clasificar o aceptar.
│              Confirmar con el origen cuál RUT es el correcto (C-2).
│              Mientras no se confirme, NO se acepta como «llega así».
│     └─ NO → pasa a 1
│
├─ 1. ¿Es un `id_decreto` repetido (clase B propuesta)?
│     └─ SÍ → ¿Se cumplió ANTES la verificación de consumidores (C-1)?
│              ├─ NO o sin evidencia de no uso → NO se acepta; se informa y se pide decisión
│              │     (opciones: columna adicional o identificador único)
│              └─ SÍ, sin uso como llave y con C-2 resuelta → se PROPONE aceptar,
│                    se registra (C-5) y se pide la firma del Coordinador → CERRAR cuando firme
│     └─ NO → pasa a 2
│
├─ 2. ¿Silver coincide con lo que entrega la fuente (endpoint / ingesta)?
│     (con el artefacto de C-3: conteo del endpoint, registro de carga o fecha de corte)
│     ├─ NO  → Clase E (falla de carga) → ESCALAR a Ingeniería con evidencia
│     │          ├─ Se corrige → CERRAR
│     │          └─ No se corrige en el plazo → INFORMAR y pedir decisión al Coordinador
│     ├─ SIN EVIDENCIA → Clase D: dueño (Ingeniería) y fecha
│     │          └─ Vence sin respuesta → INFORMAR «sin evidencia» y escalar (no pasa a C)
│     └─ SÍ  → pasa a 3
│
└─ 3. ¿Lo que entrega la fuente es distinto del origen?
      ├─ NO  → no hay inconsistencia → CERRAR
      └─ SÍ  → Clase C (reflejo de la fuente)
               INFORMAR al Coordinador con la evidencia y PEDIR DECISIÓN (plantilla, sección 8):
                 ├─ Opción 1: aceptar el dato como llega → documentar → CERRAR
                 └─ Opción 2: igualar al origen → «vayan al origen a extraerlo»
                               (decide quién lo asume y cuándo)
```

```mermaid
flowchart TD
  A[Inconsistencia en silver_prod] --> Q0{¿Toca datos personales?}
  Q0 -- Sí --> N[Clase N, nivel A: informar al Coordinador; confirmar RUT correcto con el origen]
  Q0 -- No --> Q1{¿Es id_decreto repetido?}
  Q1 -- Sí --> Q1a{¿Verificación de consumidores C-1 hecha antes?}
  Q1a -- No o sin evidencia --> I1[No se acepta: informar y pedir decisión: columna adicional o identificador único]
  Q1a -- Sí, sin uso como llave y C-2 resuelta --> B[Proponer aceptar: registrar C-5 y pedir firma]
  Q1 -- No --> Q3{¿Silver coincide con la fuente? artefacto C-3}
  Q3 -- No --> E[Clase E: escalar a Ingeniería]
  Q3 -- Sin evidencia --> D[Clase D: dueño y fecha; si vence, informar sin evidencia y escalar]
  Q3 -- Sí --> Q4{¿La fuente difiere del origen?}
  Q4 -- No --> OK[Sin inconsistencia, cerrar]
  Q4 -- Sí --> C[Clase C: informar y pedir decisión]
  C --> C1[Opción 1: aceptar como llega]
  C --> C2[Opción 2: igualar al origen, extraerlo del origen]
```

## 6. Inconsistencias vigentes con este alcance
| # | Inconsistencia | Clase preliminar | Qué falta para confirmarla | Dueño |
|---|---|---|---|---|
| I-1 | `id_decreto` repetido con distinto RUT (128) | **N** y, solo si C-1 y C-2 se cumplen, **B** | C-1, C-2 y firma del Coordinador | Ingeniería (origen) y Coordinador |
| I-2 | 67 decretos del reporte que no coinciden con Silver por RUT, categoría, planta y fecha fin | **C** (probable), pendiente de C-3 | Extracción actual del origen; hoy solo el reporte del 25-09 | Ingeniería |
| I-3 | RUT distinto entre reporte y Silver (283, reporte del 25-09) | **N** (nivel A por defecto) | Confirmar que persiste y cuál RUT es el correcto | Ingeniería |
| I-4 | «Firmada» en el reporte y «Aprobado Nivel III» en Silver (2.724) | **C** (probable), pendiente de C-3 | Ídem; puede ser un desfase de fechas de corte | Ingeniería |
| I-5 | Rectificaciones firmadas que el endpoint no entrega (215 de 240) | **C** (probable), pendiente de C-3 | Qué entrega el endpoint | Ingeniería y área de origen |
| I-6 | 5 de 7 decretos firmados con fecha fin futura ausentes de `decrees_dn_current` | **D** | Regla con que se arma esa tabla | Ingeniería |
| I-7 | Calidad en origen (fechas inconsistentes y nulos, QA de agosto a octubre) | **C** o **D** | Ver cuáles se ven hoy en Silver (los comentarios se hicieron sobre Gold) | Karina y Patricio confirman |

**Salen de la lista por el alcance:** I-8 (dos casos resueltos que eran de Gold) e I-9 (15 filas entre Gold y Silver).

## 7. Calendario (hoy es miércoles 2)
| Día | Qué |
|---|---|
| **Miércoles 2-12** | Reunión corta con Ingeniería (Benjamín): extracción del origen, rectificaciones, `dn_current` y artefacto de «Silver = fuente» (C-3). Karina y Patricio confirman qué hallazgos nacen en Silver |
| **Jueves 3-12** | Se acuerda dueño y fecha por inconsistencia; se repiten los conteos de `silver_prod` (vigencia 7 días); respuesta de consumidores (C-1) |
| **Viernes 4-12** | Informe al Coordinador con estado, clases, decisiones pedidas y qué falta. Con el alcance dicho al inicio |

Lo realista: el viernes se entrega el **estado, las diferencias con su clase y un plan fechado**; no la incidencia cerrada.

## 8. Qué se entrega el viernes (plan B) y plantilla de decisión
Un informe con, por cada inconsistencia: clase, evidencia (**solo conteos**, sin RUT, nombres, correos ni ids individuales, C-9), qué decisión se pide, quién decide, para cuándo y qué pasa si no se decide. Más una **solicitud de decisión** por cada clase N, B y C.

> **Hallazgo:** [una frase, con cifra y fecha de medición]. **Evidencia:** [lo medido en `silver_prod`; lo que entrega la fuente según [artefacto]; el origen difiere en N casos]. **Alcance:** solo `silver_prod.decretos`; Gold y Dev contra Prod no se evaluaron. **Opciones:** (1) aceptar el dato como llega y documentarlo; (2) igualar al origen: requiere una extracción desde el origen, a cargo de [dueño del origen / Ingeniería], con costo [__] y plazo [__]. **Recomendación:** [la elegida y por qué: mínimo riesgo para los datos personales y para quienes consumen Silver]. **Se necesita decisión de:** [Coordinador / dirección] **antes del:** [fecha]. **Si no hay decisión para esa fecha:** el riesgo se mantiene abierto y se registra «sin decisión», se reenvía con copia a [jefatura] y se re-mide antes de reabrir.

## 9. Condiciones del plan B (ajustadas al alcance)
- **C-1 · Consumidores de Silver (previa a aceptar un `id_decreto` repetido):** verificar que nadie use `id_decreto` o `numero_solicitud` como llave única. Antes se revisaron las vistas de Databricks (que leen de Gold); ahora la pregunta es **quién lee `decrees_requests`** (se puede ver con el linaje de solo lectura y preguntando por escrito a los dueños, incluidos clientes externos). Responsable: Victor, plazo jueves 3. **Sin evidencia de no uso, no se acepta.**
- **C-2 · RUT correcto:** confirmar con el origen, en al menos un caso (para ver el patrón) y luego en los 128, cuál RUT es el correcto. Mientras no se confirme, es nivel A.
- **C-3 · «Silver = fuente» y definiciones:** definir una vez qué es «origen» (el sistema de nombramientos) y qué es «fuente» (lo que entrega el endpoint o la ingesta de Ingeniería); y obtener un artefacto concreto de Silver = fuente (conteo del endpoint, registro de carga o fecha de corte).
- ~~C-4 · Gold = Silver~~: **fuera de alcance** (Gold).
- **C-5 · Registro del riesgo aceptado:** 3 a 5 líneas en la tarea con contexto, estándar aplicado (o «primera vez: sin estándar»), decisión, alternativa descartada, dueño, fecha de revisión y vencimiento. Umbral de reapertura (propuesto, por confirmar): reabrir si los `id_decreto` repetidos pasan de 128. Monitoreo: repetir la medición en cada revisión.
- **C-6 · Solicitud de decisión completa:** la plantilla de la sección 8 con costo y plazo de la opción 2 y la consecuencia de no decidir.
- **C-7 · Contrato comunicado (reducida):** avisar a los dueños de lo que lee `decrees_requests` que `id_decreto` no es único (la llave es la combinación completa). El COMMENT en Silver lo aplica Ingeniería. El COMMENT de `numero_solicitud` en Gold queda fuera.
- **C-8 · Evidencia con fecha:** toda medición lleva su fecha; vigencia máxima 7 días para conteos y 30 para comparaciones con reportes. El reporte del 25-09 está caducado: no sirve para afirmar «reflejo de la fuente»; hay que repetir con una extracción actual.
- **C-9 · Minimización:** solo conteos y números de caso agregados; sin RUT, nombres, correos ni ids individuales.
- **Límite:** cierra **nuestra parte** y deja registrada la decisión que corresponde a otros. Si el Coordinador pide igualar al origen, la incidencia sigue abierta hasta esa extracción.

## 10. Qué cambió respecto de la versión anterior
| Antes | Ahora |
|---|---|
| Línea base con Silver y Gold, Dev y Prod | Solo `silver_prod` |
| Clase A «la causamos nosotros» (lógica de Gold) y paso 2 del árbol | Eliminadas; el árbol pasa de 5 a 4 pasos |
| C-4 (Gold contra Silver, 15 filas) e I-9 | Fuera de alcance |
| T3 con corrección de Karina y QA de Patricio sobre Gold | Solo confirmar qué nace en Silver |
| C-1 revisaba las vistas de Gold | Revisa quién lee `decrees_requests` |
| C-7 incluía el COMMENT de `numero_solicitud` | Solo el aviso sobre `id_decreto` |
| Riesgo «`id_decreto` repetido» medido con `cubo_decreto_pa` | Ese efecto en vistas no se evalúa; queda como riesgo desconocido a cargo de quien lea Silver |

## 11. Riesgos de reducir el alcance
1. **Un problema que hoy se ve en Gold puede quedar sin dueño** (las 15 filas, el efecto del id repetido en `cubo_decreto_pa`): se informa en el viernes como «fuera de alcance, no evaluado», no como resuelto.
2. Que el Coordinador esperara incluir Gold en «cerrar la incidencia»: dejar el alcance escrito al inicio del informe y preguntarle si lo acepta.
3. Sin comparar Dev contra Prod, un cambio de `silver_dev` no pasa por esta incidencia.

## 12. Preguntas para Victor
1. ¿El alcance se lo comunico al Coordinador en el informe del viernes o antes, en la tarea? (no publico nada sin tu OK)
2. ~~¿Dejo fuera el QA de Patricio?~~ Resuelta (2026-12-02): **se mantiene**. Queda por definir si esos QA corren sobre Gold dev o prod (por ahora, solo lectura, como en la línea base).
3. ¿Subtareas en ClickUp para T1 a T4? (solo con tu OK)
