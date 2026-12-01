# Paquete para el consejo: plan B de la incidencia de decretos (2026-12-01)

Sin datos personales (ni RUT, ni nombres de académicos). Contiene el plan B con su árbol de decisión. Los números son conteos medidos con solo lecturas el 2026-12-01.

## Contexto
La Dirección de Datos y Cómputo de una universidad chilena mantiene el producto Gold `academico.decretos` (decretos de nombramiento académico), que se construye desde dos tablas Silver (`decrees_requests` y `decrees_dn_current`) que Ingeniería carga desde un sistema de origen vía endpoint. El Coordinador de Gobierno de Datos encargó a un Analista Senior (Victor) liderar el cierre de una incidencia: consolidar inconsistencias abiertas (incluidos `id_decreto` duplicados), verificar con Ingeniería que Silver tenga lo mismo que el origen, comparar Dev y Prod, coordinar corrección y QA con dos analistas e informar el estado antes del viernes 2026-12-04. El plan A busca cerrar todo; **el plan B es lo que se hace si no se alcanza**.

## Pregunta de auditoría
¿El plan B y su árbol de decisión son correctos, suficientes y prudentes? En concreto: (1) ¿es defendible **aceptar el `id_decreto` repetido** como riesgo y documentarlo con firma del Coordinador? (2) ¿es defendible que, cuando una inconsistencia sea solo un reflejo de la fuente (Silver coincide con lo que entrega la fuente pero eso no coincide con el origen), **el equipo informe y pida una decisión al Coordinador o a un nivel superior** («si quieren que sea como el origen, que se extraiga del origen»)? (3) ¿Qué falla, falta o sobra en el árbol, en la clasificación A a E y en las condiciones C-1 a C-4? (4) ¿Qué debería cambiarse antes de usarlo? Busca fallas, no equilibres.

## Decisiones vigentes (no se reabren; se pueden señalar contradicciones)
- El Analista Senior decide lógica y modelado dentro de un estándar documentado y registra la decisión; todo caso técnico sin estándar o de gobernanza de datos (datos personales, definiciones que afectan a otras unidades, excepciones) lo decide el Coordinador. Los escalamientos los levanta el Senior personalmente; no se usan etiquetas de ClickUp.
- La llave primaria del producto es id_decreto + rut_academico + unidad académica (decisión del Coordinador, agosto 2026); la unicidad de `id_decreto` solo no se exige.
- Silver Dev y Prod coinciden; el Gold no se compara con el origen directamente, solo con Silver.
- El sistema de origen solo se conoce por un reporte del 2026-09-25 y lo que informa Ingeniería; no hay una extracción actual.
- Datos personales: Ley 21.719 (vigente desde 2026-12-01 salvo que se publique la postergación).

## Calidad del paquete
Los números se verificaron contra Databricks el mismo día. Un auditor debe señalar cualquier afirmación que no se sostenga con el propio plan.

---

# Plan B: cierre de la incidencia de decretos si no llegamos con todo lo necesario

2026-12-01 · Victor Araneda · Complementa `planes/plan_incidencia_decretos_2026-12-01.md` (plan A) · Tarea [Decretos](https://app.clickup.com/t/86b8trvvp) · Plazo del Coordinador: viernes 4 de diciembre

## 1. Para qué sirve
El plan A busca cerrar todo antes del viernes. El plan B dice **qué hacemos y qué entregamos si no alcanzamos**: cómo clasificar cada inconsistencia, cuáles aceptamos, cuáles informamos para que decida el Coordinador (o alguien superior) y cuáles escalamos. La idea es poder cerrar nuestra parte con evidencia, sin quedarnos con problemas que no son nuestros.

## 2. Postura que adopta el plan (definida por Victor, 2026-12-01)
1. **`id_decreto` repetido:** se acepta como riesgo; no es un problema para nosotros. Se documenta y lo firma el Coordinador (ver condición C-1).
2. **Si la inconsistencia es solo un reflejo de la fuente** (lo que entrega el endpoint o la ingesta) y no coincide con el «origen», es un problema de la fuente, no de nuestro producto. **Se informa la inconsistencia y se pide una decisión al Coordinador o a quien corresponda:** si quieren que el producto quede igual al origen, que se vaya al origen a extraerlo.
3. **Lo que sí es nuestro se corrige o se documenta con fecha:** diferencias que aparecen en Gold y no en Silver.

## 3. Hechos que sostienen el plan (medidos el 2026-12-01, solo lecturas)
| Hecho | Dato |
|---|---|
| Silver Dev contra Prod | `decrees_requests` 107.907 y `decrees_dn_current` 2.159 filas; 0 diferencias por clave en ambos sentidos |
| Gold Dev contra Prod | `academico.decretos` 95.131 filas; mismos pares (id_decreto, rut) |
| `id_decreto` repetido | 128 códigos con dos filas y dos RUT distintos (256 filas) en Gold; 128 en Silver. La llave compuesta (id_decreto + RUT + unidad) no tiene duplicados |
| Quién lee `id_decreto` | 9 vistas lo mencionan (8 en `gold_dev.views` y 1 de prueba en `gold_dev.academico`); `cubo_decreto_pa` (Portafolio Académico) lo entrega como `numero_solicitud` y lo cruza por ese campo para emparejar decretos principal y secundario; `cubo_decreto_ciencias_2030` también lo entrega como `numero_solicitud` |
| Efecto en las vistas | `cubo_decreto_pa`: 95.019 filas y 94.891 `numero_solicitud` distintos (128 repetidos); `cubo_decreto_ciencias_2030`: 10.672 filas y 10.614 distintos (58 repetidos) |
| Reporte de origen contra Silver | De 231 «no están en silver», 164 coinciden por RUT, categoría, planta y fecha fin; 67 no (56 solo en fecha fin, 12 de ellos por un día) |
| `decrees_dn_current` | 5 de 7 decretos firmados con fecha fin futura no aparecen |
| Lo que no sabemos | Qué entrega exactamente el sistema de origen hoy: solo hay un reporte del 25-09 y la palabra de Ingeniería |

## 4. Cómo se clasifica cada inconsistencia
| Clase | Qué es | Qué hacemos |
|---|---|---|
| **A · La causamos nosotros** | Aparece en Gold y no en Silver (lógica del producto) | Se corrige (Karina) y se prueba (Patricio); si no alcanza, se documenta con fecha |
| **B · Riesgo aceptado** | No genera problema a nuestro producto (hoy: `id_decreto` repetido) | Se documenta, se verifica la condición y firma el Coordinador |
| **C · Reflejo de la fuente** | Silver coincide con lo que la fuente entrega, pero eso no coincide con el origen | Se informa con evidencia y se pide decisión; si quieren igualar al origen, se extrae del origen |
| **D · Sin determinar** | Falta evidencia o respuesta de Ingeniería | Se fija dueño y fecha; si vence sin respuesta, pasa a C con la evidencia disponible |
| **E · Problema de carga** | Silver no coincide con lo que la fuente entrega (falla de ingesta) | Escalar a Ingeniería; si no se corrige en el plazo, se informa con la decisión pendiente |

## 5. Árbol de decisión
```
Inconsistencia detectada
│
├─ 1. ¿Aparece en Gold pero NO en Silver?
│     ├─ SÍ  → Clase A (la causamos).
│     │        ¿Se alcanza a corregir y probar antes del viernes?
│     │          ├─ SÍ → Corregir (Karina) + QA (Patricio) → CERRAR
│     │          └─ NO → Documentar con fecha y dueño → INFORMAR el plazo
│     └─ NO  → pasa a 2
│
├─ 2. ¿Silver coincide con lo que entrega la fuente (endpoint / ingesta)?
│     ├─ NO  → Clase E (falla de carga) → ESCALAR a Ingeniería con evidencia
│     │          ├─ Se corrige → CERRAR
│     │          └─ No se corrige en el plazo → INFORMAR y pedir decisión al Coordinador
│     ├─ NO SABEMOS → Clase D: dueño (Ingeniería) y fecha
│     │          └─ Vence sin respuesta → tratar como C con la evidencia disponible
│     └─ SÍ  → pasa a 3
│
├─ 3. ¿Lo que entrega la fuente es distinto del origen?
│     ├─ NO  → no hay inconsistencia → CERRAR
│     └─ SÍ  → Clase C (reflejo de la fuente)
│              INFORMAR al Coordinador con la evidencia y PEDIR DECISIÓN:
│                ├─ Opción 1: aceptar el dato como llega → documentar → CERRAR
│                └─ Opción 2: igualar al origen → «vayan al origen a extraerlo»
│                              (decide quién lo asume: dueño del origen o Ingeniería)
│
└─ 4. ¿Es un `id_decreto` repetido con distinto RUT?  (caso especial, clase B)
      ├─ ¿Algún cliente usa `id_decreto` / `numero_solicitud` como llave única?  (condición C-1)
      │     ├─ NO o sin uso verificado → ACEPTAR, documentar y pedir firma del Coordinador → CERRAR
      │     └─ SÍ  → avisar al dueño de ese cliente; ofrecer una columna adicional
      │              (por ejemplo RUT + decreto) o un identificador único → decisión del Coordinador
      └─ ¿La inconsistencia toca datos personales (RUT equivocado, persona distinta)?
            └─ SÍ → tratarla como nivel A (gobernanza): la ve el Coordinador antes de aceptarla
```

```mermaid
flowchart TD
  A[Inconsistencia detectada] --> Q1{¿Aparece en Gold y no en Silver?}
  Q1 -- Sí --> A1[Clase A: la causamos]
  A1 --> Q1a{¿Se alcanza a corregir y probar?}
  Q1a -- Sí --> OK1[Corregir + QA, cerrar]
  Q1a -- No --> I1[Documentar con fecha e informar plazo]
  Q1 -- No --> Q2{¿Silver coincide con lo que entrega la fuente?}
  Q2 -- No --> E[Clase E: falla de carga, escalar a Ingeniería]
  Q2 -- No sabemos --> D[Clase D: dueño y fecha; si vence pasa a C]
  Q2 -- Sí --> Q3{¿La fuente difiere del origen?}
  Q3 -- No --> OK2[Sin inconsistencia, cerrar]
  Q3 -- Sí --> C[Clase C: informar y pedir decisión]
  C --> C1[Opción 1: aceptar como llega]
  C --> C2[Opción 2: igualar al origen, extraerlo del origen]
  A --> Q4{¿id_decreto repetido?}
  Q4 -- Sí --> Q4a{¿Un cliente lo usa como llave única?}
  Q4a -- No o sin uso verificado --> B[Clase B: aceptar, documentar, firma del Coordinador]
  Q4a -- Sí --> B2[Avisar al dueño del cliente; columna adicional o identificador único]
```

## 6. Clasificación preliminar de las inconsistencias conocidas
| # | Inconsistencia | Clase preliminar | Qué falta para confirmarla |
|---|---|---|---|
| I-1 | `id_decreto` repetido con distinto RUT (128) | **B** | Condición C-1 (uso por clientes) y firma del Coordinador |
| I-2 | 67 decretos del reporte que no coinciden con Silver por RUT, categoría, planta y fecha fin | **C** (probable) | Extracción actual del origen; hoy solo hay un reporte del 25-09 |
| I-3 | RUT distinto entre reporte y Silver (283, reporte del 25-09) | **C** o **D** | Confirmar que persiste con una extracción actual |
| I-4 | «Firmada» en el reporte y «Aprobado Nivel III» en Silver (2.724) | **C** | Ídem; puede ser un desfase de fechas de corte |
| I-5 | Rectificaciones firmadas que el endpoint no entrega | **C** | Confirmación de Ingeniería sobre qué entrega el endpoint |
| I-6 | 5 de 7 decretos firmados con fecha fin futura ausentes de `decrees_dn_current` | **D** | Regla con que se arma esa tabla |
| I-7 | Calidad en origen: fechas inconsistentes y nulos (QA de agosto a octubre) | **C** o **A** | Ver cuáles siguen y si el Gold los transforma o los deja tal cual |
| I-8 | Casos individuales ya resueltos (119106, 113348) | cerradas | — |

## 7. Qué entregamos el viernes si se activa el plan B
Un informe al Coordinador con, por cada inconsistencia: clase, evidencia (conteos, sin datos personales), qué decisión se pide, quién la debe tomar y para cuándo. Más una **solicitud de decisión** por cada clase C y B.

**Plantilla de la solicitud de decisión:**
> **Hallazgo:** [descripción en una frase, con cifra]. **Evidencia:** Silver Dev y Prod coinciden; el producto Gold refleja Silver; Silver refleja lo que entrega [endpoint/ingesta]; [el origen difiere en N casos]. **Alcance:** [qué productos y clientes afecta]. **Opciones:** (1) aceptar el dato como llega y documentarlo; (2) igualar al origen: requiere una extracción desde el origen, a cargo de [dueño del origen / Ingeniería]. **Recomendación:** [la que corresponda]. **Se necesita decisión de:** [Coordinador / dirección] **antes del:** [fecha].

## 8. Condiciones y límites del plan B
- **C-1 (para aceptar `id_decreto` repetido):** verificar que ningún cliente use `id_decreto` o `numero_solicitud` como llave única. Hoy dos vistas lo entregan con 128 y 58 repetidos, y `cubo_decreto_pa` cruza por ese campo. Si un cliente lo usa como llave, pasa a «avisar al dueño del cliente».
- **C-2:** el Coordinador firma por escrito la aceptación (un comentario en la tarea basta).
- **C-3:** «origen» debe quedar definido: hoy se usa el reporte de origen del 25-09 y lo que cuenta Ingeniería; sin una extracción actual no se puede afirmar que la diferencia es de la fuente.
- **C-4:** Gold debe reflejar Silver. Hoy Dev y Prod coinciden entre sí, pero falta contrastar Gold contra Silver paso a paso con la definición del producto (estados aprobados, exclusión de expirados).
- **Límite:** el plan B no cierra la incidencia: cierra **nuestra parte** y deja registrada la decisión que corresponde a otros. Si el Coordinador pide igualar al origen, la incidencia sigue abierta hasta que se haga esa extracción.

## 9. Riesgos del plan B
1. Que se perciba como traspaso de responsabilidad: se mitiga con evidencia y con las decisiones pedidas por escrito.
2. Que un cliente (Portafolio Académico u otro) sí dependa de la unicidad: se mitiga con C-1.
3. Que no haya respuesta del Coordinador a la solicitud de decisión: se fija una fecha, y vencida se registra como «sin decisión».
4. Que la fuente cambie y las diferencias se muevan: se fecha cada medición.
