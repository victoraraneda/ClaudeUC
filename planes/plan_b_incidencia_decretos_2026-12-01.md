# Plan B (versión 2): cierre de la incidencia de decretos si no llegamos con todo lo necesario

> **2026-12-02: el alcance se redujo a solo `silver_prod`.** Ver `planes/plan_decretos_solo_silver_prod_2026-12-02.md` (versión 3). Este documento queda como historial; lo de Gold y Dev contra Prod ya no aplica.

2026-12-01 · Victor Araneda · Complementa `planes/plan_incidencia_decretos_2026-12-01.md` (plan A) · Tarea [Decretos](https://app.clickup.com/t/86b8trvvp) · Plazo del Coordinador: viernes 4 de diciembre
**Versión 2:** incorpora las 11 correcciones del consejo (`planes/auditorias/2026-12-01_plan_b_incidencia_decretos.md`); el detalle de qué cambió está en la sección 10.

## 1. Para qué sirve
El plan A busca cerrar todo antes del viernes. El plan B dice **qué hacemos y qué entregamos si no alcanzamos**: cómo clasificar cada inconsistencia, cuáles proponemos aceptar, cuáles informamos para que decida el Coordinador (o alguien superior) y cuáles escalamos. Cierra **nuestra parte** con evidencia, sin quedarnos con problemas que no son nuestros y **sin cerrar como «aceptado» nada que no hayamos verificado**.

## 2. Postura que adopta el plan (Victor, 2026-12-01)
1. **`id_decreto` repetido:** se **propone** aceptarlo como riesgo, **solo si** se cumplen las condiciones C-1 (clientes) y C-2 (RUT correcto) y lo firma el Coordinador. No se da por aceptado de antemano. Es una decisión del Coordinador, que el 31-08 pidió indagarlos y, si no se corrigen, calcular un identificador único.
2. **Si la inconsistencia es solo un reflejo de la fuente** (Silver coincide con lo que entrega la fuente, y eso no coincide con el origen), es un problema de la fuente: **se informa y se pide una decisión al Coordinador o a quien corresponda**; si quieren el producto igual al origen, que se vaya al origen a extraerlo. Para decir «reflejo de la fuente» hace falta evidencia medida (C-3).
3. **Lo que toca datos personales** (un RUT que podría ser el de otra persona) **se trata como nivel A**: lo ve el Coordinador antes de aceptar cualquier cosa (principio de calidad del dato de la Ley 21.719: datos exactos y actuales; el responsable es quien trata el dato, no la fuente).
4. **Lo que es nuestro se corrige o se documenta con fecha:** diferencias que aparecen en Gold y no en Silver.

## 3. Hechos que sostienen el plan (medidos el 2026-12-01, solo lecturas; cada cifra lleva su fecha)
| Hecho | Dato |
|---|---|
| Silver Dev contra Prod | `decrees_requests` 107.907 y `decrees_dn_current` 2.159 filas; 0 diferencias por clave en ambos sentidos. **Comparan el mismo origen: no prueban que Silver coincida con la fuente** |
| Gold Dev contra Prod | `academico.decretos` 95.131 filas; mismos pares (id_decreto, rut) |
| Gold contra Silver | Silver filtrado a «Firmado» y «Aprobado Nivel III» da 95.424 claves; sin los expirados, 95.146; Gold tiene 95.131: **15 de diferencia sin explicar** (por cerrar en C-4) |
| `id_decreto` repetido | 128 códigos con dos filas y dos RUT distintos (256 filas) en Gold; 128 en Silver. **En los 128, número de decreto, unidad, fechas, categoría y estado son idénticos; solo cambia el RUT** (210 filas de «Nombramiento simple» y 46 de «Doble nombramiento»). Compatible con un decreto compartido legítimo o con un error de ingesta: no sabemos cuál |
| Llave del producto | id_decreto + RUT + unidad académica no tiene duplicados |
| Quién lee `id_decreto` | 9 vistas lo mencionan (8 en `gold_dev.views` y 1 de prueba); `cubo_decreto_pa` (Portafolio Académico) lo entrega como `numero_solicitud` y lo usa para emparejar principal y secundario; `cubo_decreto_ciencias_2030` también lo entrega como `numero_solicitud`. **Clientes fuera de Databricks: no verificados** |
| Efecto hoy en las vistas | `cubo_decreto_pa`: 95.019 filas y 94.891 `numero_solicitud` distintos (128 repetidos; la diferencia con las 95.131 de Gold se debe al filtro de estados de la vista). Las 256 filas de los ids repetidos son todas «primarias» sin secundario: **0 con unidad secundaria equivocada**. El riesgo es **latente**: aparecería si un id repetido tuviera primario con secundario |
| Reporte de origen contra Silver | Reporte del **25-09** (ya caducó, ver C-8): de 231 «no están en silver», 164 coinciden por RUT, categoría, planta y fecha fin; 67 no (56 solo en fecha fin, 12 de ellos por un día) |
| `decrees_dn_current` | 5 de 7 decretos firmados con fecha fin futura no aparecen |
| Lo que no sabemos | Qué entrega exactamente el sistema de origen hoy y qué entrega el endpoint (no hay extracción actual ni conteo del endpoint) |

## 4. Cómo se clasifica cada inconsistencia
| Clase | Qué es | Qué hacemos |
|---|---|---|
| **N · Nivel A (datos personales)** | Toca la exactitud de un dato personal (RUT distinto, persona posiblemente equivocada, `id_decreto` con dos RUT) | Va al Coordinador **antes** de clasificarla o aceptarla. Se confirma con Karina y con el origen cuál RUT es el correcto |
| **A · La causamos nosotros** | Aparece en Gold y no en Silver (lógica del producto) | Se corrige (Karina) y se prueba (Patricio); si no alcanza, se documenta con fecha |
| **B · Riesgo propuesto para aceptar** | No genera problema a nuestro producto, **con C-1 y C-2 cumplidas** | Se documenta con el registro de C-5 y se pide la firma del Coordinador |
| **C · Reflejo de la fuente** | Silver coincide con lo que entrega la fuente **(medido, C-3)**, pero eso no coincide con el origen | Se informa con evidencia y se pide decisión; si quieren igualar al origen, se extrae del origen |
| **D · Sin determinar** | Falta evidencia o respuesta de Ingeniería | Se fija dueño y fecha. **Si vence sin respuesta, se informa como «sin evidencia» y se escala; no se convierte en C** |
| **E · Problema de carga** | Silver no coincide con lo que la fuente entrega | Escalar a Ingeniería; si no se corrige en el plazo, se informa con la decisión pendiente |

## 5. Árbol de decisión (versión 2)
```
Inconsistencia detectada
│
├─ 0. ¿Toca datos personales? (RUT distinto, persona posiblemente equivocada,
│     un id de decreto con dos RUT)
│     └─ SÍ → Clase N (nivel A): INFORMAR AL COORDINADOR antes de clasificar o aceptar.
│              Confirmar con Karina y con el origen cuál RUT es el correcto (C-2).
│              Mientras no se confirme, NO se acepta como «llega así».
│     └─ NO → pasa a 1
│
├─ 1. ¿Es un `id_decreto` repetido (clase B propuesta)?
│     └─ SÍ → ¿Se cumplió ANTES la verificación de clientes (C-1)?
│              ├─ NO o sin evidencia de no uso → NO se acepta; se informa y se pide decisión
│              │     (opciones: columna adicional o identificador único)
│              └─ SÍ, sin uso como llave y con C-2 resuelta → se PROPONE aceptar,
│                    se registra (C-5) y se pide la firma del Coordinador → CERRAR cuando firme
│     └─ NO → pasa a 2
│
├─ 2. ¿Aparece en Gold pero NO en Silver?  (requiere C-4: contraste Gold contra Silver)
│     ├─ SÍ  → Clase A (la causamos)
│     │        ¿Se alcanza a corregir y probar antes del viernes?
│     │          ├─ SÍ → Corregir (Karina) + QA (Patricio) → CERRAR
│     │          └─ NO → Documentar con fecha y dueño → INFORMAR el plazo
│     └─ NO  → pasa a 3
│
├─ 3. ¿Silver coincide con lo que entrega la fuente (endpoint / ingesta)?
│     (con el artefacto de C-3: conteo del endpoint, registro de carga o fecha de corte)
│     ├─ NO  → Clase E (falla de carga) → ESCALAR a Ingeniería con evidencia
│     │          ├─ Se corrige → CERRAR
│     │          └─ No se corrige en el plazo → INFORMAR y pedir decisión al Coordinador
│     ├─ SIN EVIDENCIA → Clase D: dueño (Ingeniería) y fecha
│     │          └─ Vence sin respuesta → INFORMAR «sin evidencia» y escalar (no pasa a C)
│     └─ SÍ  → pasa a 4
│
└─ 4. ¿Lo que entrega la fuente es distinto del origen?
      ├─ NO  → no hay inconsistencia → CERRAR
      └─ SÍ  → Clase C (reflejo de la fuente)
               INFORMAR al Coordinador con la evidencia y PEDIR DECISIÓN (plantilla, sección 7):
                 ├─ Opción 1: aceptar el dato como llega → documentar → CERRAR
                 └─ Opción 2: igualar al origen → «vayan al origen a extraerlo»
                               (decide quién lo asume: dueño del origen o Ingeniería, y cuándo)
```

```mermaid
flowchart TD
  A[Inconsistencia detectada] --> Q0{¿Toca datos personales?}
  Q0 -- Sí --> N[Clase N, nivel A: informar al Coordinador; confirmar RUT correcto con Karina y el origen]
  Q0 -- No --> Q1{¿Es id_decreto repetido?}
  Q1 -- Sí --> Q1a{¿Verificación de clientes C-1 hecha antes?}
  Q1a -- No o sin evidencia --> I1[No se acepta: informar y pedir decisión: columna adicional o identificador único]
  Q1a -- Sí, sin uso como llave y C-2 resuelta --> B[Proponer aceptar: registrar C-5 y pedir firma]
  Q1 -- No --> Q2{¿En Gold y no en Silver? requiere C-4}
  Q2 -- Sí --> A1[Clase A: corregir y probar, o documentar con fecha]
  Q2 -- No --> Q3{¿Silver coincide con la fuente? artefacto C-3}
  Q3 -- No --> E[Clase E: escalar a Ingeniería]
  Q3 -- Sin evidencia --> D[Clase D: dueño y fecha; si vence, informar sin evidencia y escalar]
  Q3 -- Sí --> Q4{¿La fuente difiere del origen?}
  Q4 -- No --> OK[Sin inconsistencia, cerrar]
  Q4 -- Sí --> C[Clase C: informar y pedir decisión]
  C --> C1[Opción 1: aceptar como llega]
  C --> C2[Opción 2: igualar al origen, extraerlo del origen]
```

## 6. Clasificación preliminar de las inconsistencias conocidas
| # | Inconsistencia | Clase preliminar | Qué falta para confirmarla |
|---|---|---|---|
| I-1 | `id_decreto` repetido con distinto RUT (128; mismo decreto, solo cambia el RUT) | **N** (nivel A) y, solo si C-1 y C-2 se cumplen, **B** | C-1, C-2 y firma del Coordinador |
| I-2 | 67 decretos del reporte que no coinciden con Silver por RUT, categoría, planta y fecha fin | **C** (probable), pendiente de C-3 | Extracción actual del origen; hoy solo un reporte del 25-09 |
| I-3 | RUT distinto entre reporte y Silver (283, reporte del 25-09) | **N** (nivel A por defecto) | Confirmar que persiste y cuál RUT es el correcto |
| I-4 | «Firmada» en el reporte y «Aprobado Nivel III» en Silver (2.724) | **C** (probable), pendiente de C-3 | Ídem; puede ser un desfase de fechas de corte |
| I-5 | Rectificaciones firmadas que el endpoint no entrega | **C** (probable), pendiente de C-3 | Confirmación de Ingeniería sobre qué entrega el endpoint |
| I-6 | 5 de 7 decretos firmados con fecha fin futura ausentes de `decrees_dn_current` | **D** | Regla con que se arma esa tabla |
| I-7 | Calidad en origen: fechas inconsistentes y nulos (QA de agosto a octubre) | **C** o **A** | Ver cuáles siguen y si el Gold los transforma o los deja tal cual |
| I-8 | Dos casos individuales ya resueltos en la tarea | cerradas | — |
| I-9 | Diferencia de 15 filas entre Gold y Silver filtrado | **A** (por confirmar) | C-4 |

## 7. Qué entregamos el viernes si se activa el plan B
Un informe al Coordinador con, por cada inconsistencia: clase, evidencia (**solo conteos**, sin RUT, nombres ni ids individuales: C-9), qué decisión se pide, quién la debe tomar, para cuándo y qué pasa si no se decide. Más una **solicitud de decisión** por cada clase N, B y C.

**Plantilla de la solicitud de decisión (versión 2):**
> **Hallazgo:** [descripción en una frase, con cifra y fecha de medición]. **Evidencia:** [lo medido: Silver Dev y Prod coinciden; Gold refleja Silver salvo N filas; lo que entrega la fuente según [artefacto]; el origen difiere en N casos]. **Alcance:** [productos y clientes afectados, incluidos los externos consultados]. **Opciones:** (1) aceptar el dato como llega y documentarlo; (2) igualar al origen: requiere una extracción desde el origen, a cargo de [dueño del origen / Ingeniería], con costo estimado [__] y plazo [__]. **Recomendación:** [la elegida y por qué, con el criterio: mínimo riesgo para los datos personales y para los clientes]. **Se necesita decisión de:** [Coordinador / dirección] **antes del:** [fecha]. **Si no hay decisión para esa fecha:** el riesgo se mantiene abierto y se registra «sin decisión», se reenvía la solicitud con copia a [jefatura] y se re-mide antes de reabrir el tema.

## 8. Condiciones del plan B
- **C-1 · Clientes (previa a aceptar un `id_decreto` repetido):** verificar que ningún cliente use `id_decreto` o `numero_solicitud` como llave única. Cubre las vistas de Databricks (hecho) **y a los dueños de los clientes externos** (Portafolio Académico en su propia base, SIES y otros): se les pregunta por escrito, con dueño del encargo (Victor) y plazo (jueves 3). **Sin evidencia de no uso, no se acepta.**
- **C-2 · RUT correcto:** confirmar con Karina y con el origen, en al menos un caso (para ver el patrón) y luego en los 128, cuál RUT es el correcto. Mientras no se confirme, la discrepancia es nivel A.
- **C-3 · «Silver = fuente» y definiciones:** definir una sola vez qué es «origen» (el sistema de nombramientos) y qué es «fuente» (lo que entrega el endpoint o la ingesta de Ingeniería); y obtener un artefacto concreto de la pata Silver = fuente (conteo del endpoint, registro de carga o fecha de corte), entregado por Ingeniería.
- **C-4 · Gold = Silver:** contrastar Gold con Silver paso a paso con la definición del producto (estados aprobados, exclusión de expirados) y explicar la diferencia de 15 filas, antes de clasificar algo como clase A.
- **C-5 · Registro del riesgo aceptado:** 3 a 5 líneas en la tarea con contexto, estándar aplicado (o «primera vez: sin estándar»), decisión, alternativa descartada, **dueño, fecha de revisión y vencimiento**. **Umbral de reapertura (propuesto, por confirmar con el Coordinador):** reabrir si los `id_decreto` repetidos pasan de 128, o si aparece uno con primario y secundario. **Monitoreo:** repetir la medición de repetidos en cada revisión.
- **C-6 · Solicitud de decisión completa:** la plantilla de la sección 7 con costo y plazo de la opción 2 y la consecuencia de no decidir.
- **C-7 · Contrato comunicado:** documentar en el diccionario y en el COMMENT de `numero_solicitud` que **no es único** (la llave es id_decreto + RUT + unidad), y avisar a los dueños de Portafolio Académico (`cubo_decreto_pa`), de `cubo_decreto_ciencias_2030` y de los clientes externos. El COMMENT en Unity Catalog lo aplica Ingeniería.
- **C-8 · Evidencia con fecha:** toda medición lleva su fecha. **Vigencia máxima propuesta: 7 días corridos** para conteos y 30 para comparaciones con reportes; el reporte de origen del 25-09 está caducado y no sirve para afirmar «reflejo de la fuente»: hay que repetir la comparación con una extracción actual.
- **C-9 · Minimización:** los informes y solicitudes llevan solo conteos y números de caso agregados; **sin RUT, nombres, correos ni ids de decreto individuales.**
- **Límite:** el plan B no cierra la incidencia: cierra **nuestra parte** y deja registrada la decisión que corresponde a otros. Si el Coordinador pide igualar al origen, la incidencia sigue abierta hasta que se haga esa extracción.

## 9. Riesgos del plan B
1. Que se perciba como traspaso de responsabilidad: se mitiga con evidencia medida y fechada y con decisiones pedidas por escrito.
2. Que un cliente (Portafolio Académico u otro) sí dependa de la unicidad: C-1 es previa; sin evidencia de no uso, no se acepta.
3. Que no haya respuesta del Coordinador o de Ingeniería: la solicitud lleva fecha y consecuencia; vencida, se registra «sin decisión» o «sin evidencia», se reenvía a la jefatura y se mantiene abierto el riesgo (nunca pasa a «aceptado» por silencio).
4. Que la fuente cambie y las diferencias se muevan: toda medición lleva fecha y vigencia (C-8).
5. Que un `id_decreto` repetido atribuya un decreto a la persona equivocada: se trata como nivel A (clase N).
6. Que aparezcan nuevos repetidos tras la firma: umbral de reapertura y monitoreo (C-5).

## 10. Qué cambió respecto de la versión 1 (correcciones del consejo)
| Corrección | Dónde quedó |
|---|---|
| K-1 Invertir C-1: verificación previa; sin evidencia no se acepta | §2.1, §5 paso 1, C-1 |
| K-2 Reordenar el árbol: datos personales e `id_decreto` repetido primero | §5 (pasos 0 y 1) |
| K-3 «D vencida» se informa como sin evidencia, no pasa a C | §4 clase D, §5 paso 3 |
| K-4 Medir «Silver = fuente» y definir origen y fuente | C-3 |
| K-5 Discrepancias de RUT como nivel A | §2.3, §4 clase N, I-1 e I-3, C-2 |
| K-6 Registro del riesgo aceptado con umbral de reapertura y monitoreo | C-5 |
| K-7 Solicitud de decisión completa | §7 y C-6 |
| K-8 Contrastar Gold con Silver (15 filas) | §3, §5 paso 2, C-4, I-9 |
| K-9 Comunicar a los consumidores | C-7 |
| K-10 Re-medición fechada y vigencia máxima | §3, C-8 |
| K-11 Quitar los ids individuales | §6 I-8, C-9 |

**No se agregó** (por decisión del 2026-12-01): cambiar ahora las vistas a llave compuesta (queda como opción), base de licitud y responsable del tratamiento (fuera de esta incidencia) y capacidad de Karina y Patricio (se pregunta en la reunión).
