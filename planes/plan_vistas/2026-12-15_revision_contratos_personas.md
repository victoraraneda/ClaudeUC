# Revisión de inconsistencias de Contratos y Personas (vista `cubo_contrato_pa` y productos) · 15-dic-2026

Solo lectura: tarea y comentarios de ClickUp, Excel y SQL de DWI de `cubo_contrato_pa` (el Excel con RUT se borró), `silver_dev` (buk, uc_banner) y `gold_dev` (agregados, sin filas). **No se leyó `silver_prod`** (regla: se pregunta antes). Detalle de la spec leída por un subagente de lectura.

## 1. Causa principal de la inconsistencia de `cubo_contrato_pa`: son definiciones distintas, no datos perdidos
| # | Qué pasa | Evidencia | Qué hacer |
|---|---|---|---|
| 1 | **La PK compuesta (id_contrato, numero_modificacion) no puede coincidir.** En Gold `numero_modificacion` no es el de DWI: la spec (decisión del Coordinador, 24-11) dice que se calcula como el número de fechas de actualización distintas en Silver (1 a 7) y que la **PK es solo `id_contrato`** (una fila por contrato, la última versión). En el Excel hay 133.266 filas y hasta 44 versiones por contrato, y hasta contratos con una sola fila tienen `numero_modificacion` 1, 2, 3… | Gold: 120.809 filas = 120.809 `id_contrato`. Excel: 78.246 contratos. En Silver `employees_job` hay 248.912 filas, 120.635 `job_id`, hasta 12 filas por `job_id`: Silver guarda el historial y Gold se queda con la última fila | Comparar por `id_contrato`, no por la PK compuesta. **Por esta comparación 78.237 de los 78.246 contratos del Excel (99,99 %) están en Gold**; 9 no. Anotarlo en la tarea y en el checklist |
| 2 | **`inicio_contrato` de DWI es la fecha de ingreso a la universidad**, no el inicio del contrato | Solo el 10 % coincide con `fecha_inicio_contrato` de Gold, y el **86 % coincide con `personas.fecha_ingreso_universidad`** (67.249 de 78.237). Confirma la nota de Belén del 23-11 | Decidir con el Coordinador: (a) la vista replica DWI usando `fecha_ingreso_universidad` (se une por rut) o (b) se deja el inicio real del contrato y se documenta el cambio. Recomiendo (a) para Portafolio Académico, con (b) como columna aparte si la piden |
| 3 | **`termino_contrato` no calza (53 %)**: ni con `fecha_termino_contrato_firmada` (41.382) ni con la efectiva (7.092) ni combinándolas (41.384) | Indefinido: DWI trae 2999-12-31 en 73 %, pero en 13.343 contratos (27 %) trae una fecha real donde Gold firmada = 2999 y la efectiva falta en 5.847. Fijo, honorarios y obra: la fecha de DWI es posterior a la firmada en 74 %, 75 % y 61 % | No se explica con Silver: la regla de DWI viene de PeopleSoft (`COALESCE(termino_contrato, fin_contrato)`). Hay que preguntar a DPP/Data Owner (igual que la jornada, comentario del 15-12) qué fecha entra |
| 4 | **`cod_pers` no existe en Gold** (por eso Belén bloqueó la vista el 23-10) | Sí existe en `silver_dev.uc_banner.pers` con `rut`: **cubre 17.366 de los 17.376 ruts de contratos (99,94 %) y ninguno con dos códigos** | Resoluble: unir `uc_banner.pers` por rut para sacar `cod_pers` (o pedir a Ingeniería que lo agregue a personas) |
| 5 | **Vínculo contratos → personas por `id_funcionario`**: 5.726 contratos (4,7 %; 1.804 ids) apuntan a un `id_buk` que Personas no conservó (deja una ficha por rut) | Los 5.726 tienen su rut en Personas. Es el 90,5 % del QA-19 | Unir por `rut_funcionario`, no por `id_buk`; y en el producto aclarar que `id_funcionario` puede no existir en Personas |
| 6 | **Otros campos del Excel contra Gold**: rut 100 %, tipo de contrato 100 %, posición de trabajo 99,99 %, estamento 98,5 %, unidad contractual 97,0 %, campus 86,8 % | En campus, DWI trae el texto «NULL» en unas 10.300 filas donde Gold sí tiene campus (la vista completa el dato) | Aceptar como mejora; sin acción |
| 7 | **Incongruencia en la spec de Contratos**: el «SÍ entra» habla de «modificaciones históricas», pero la granularidad es «la última versión» | Leída en la tarea del producto | El Coordinador debe corregir la Spec (ya lo pidió él: «consignar en Spec Gold» que la PK es id_contrato) |
| 8 | Gold ya no tiene el problema del contrato principal: **0 ruts con más de un contrato principal** (antes 6.912 en la revisión rechazada) | `gold_dev.funcionario.contratos`, 17.376 ruts | — |

## 2. Personas
- Producto sano en dev: 26.260 filas = 26.260 ruts = 26.260 `id_buk`; 0 nulos en `fecha_ingreso_universidad` y en dv; los 17 niveles educacionales tienen un solo id cada uno (el error de 3.085 diferencias del Smoke Test del 25-11 ya no está en dev).
- **Silver contra Gold:** `silver_dev.buk.employees` tiene 26.308 ruts y Gold 26.260: **48 ruts (0,18 %) no llegan** a Personas (F1 activos 6, fichas H 6, I1 3 entre los primeros; el resto por revisar). Un rut puede tener varias fichas: 2.035 con 2, 170 con 3, 10 con 4 y 3 con 5 (8,4 % de los ruts), y de ahí salen las diferencias de `fecha_ingreso_universidad` (365 en el Smoke Test) según la regla F1 sobre H.
- **Abiertos conocidos:** `email_uc` nulo en 5.852 filas (22,3 %); Smoke Test PROD sin veredicto (25-11); 16 `id_buk` antiguos de `silver_dev` sin equivalente en prod.
- Para destrabar el QA PROD (Patricio, 16-12): el **Gate GOBD está en `backlog` y venció el 14-12** (Coordinador), aunque la sección 7 ya dice «Aprobado para PROD, con deudas»; falta marcarlo en ClickUp.

## 3. Contratos (producto): qué falta
- QA PROD de Patricio sin hacer (vencía hoy). El Smoke Test del 24-11 ya recomendó excluir `numero_modificacion` de la comparación dev/prod (se calcula con fechas de Silver y difiere); aplicar esa exclusión en el QA PROD.
- Comentarios sin resolver en la tarea: 9.783 registros de `current_job` con `id_contrato` nulo, 16 contratos de `silver_dev.buk` ausentes en `silver_prod.buk` (8 sin `employee_id`), y la jornada (comparar con DPP).

## 4. Propuesta para destrabar (a decidir)
1. **`cubo_contrato_pa`:** (a) comparar por `id_contrato`; (b) `cod_pers` desde `uc_banner.pers` por rut; (c) `inicio_contrato` desde `personas.fecha_ingreso_universidad` (decide el Coordinador); (d) `termino_contrato`: consulta a DPP/Data Owner, mientras tanto marcar «diferencia de definición» y no bloquear; (e) unir contratos con personas por rut.
2. **Contratos y Personas (QA PROD):** marcar el Gate de Personas, excluir `numero_modificacion` en el QA PROD de Contratos y pedir al Coordinador la corrección de la Spec.
3. Con 1(a) a 1(c) la vista puede pasar a `qa dev` con la nota de `termino_contrato` como comentario abierto.
Por verificar: el Excel de DWI es un corte distinto de Gold (Gold tiene 42.572 contratos más, 96 % no vigentes y la mayoría de 2022 a 2025); conviene confirmar con DPP qué contratos incluye `ft_contrato_ano`.

---
# Anexo (15-dic, a pedido de Victor): la inconsistencia de Patricio es dev contra prod
Patricio se refiere a **datos distintos para la misma observación entre `gold_dev` y `gold_prod`** (Smoke Test PROD de Contratos y de Personas). Comparación por llave, solo conteos, columnas y tipos idénticos (36 y 42), sin mirar `silver_prod`.

## Contratos (llave `id_contrato`)
- Dev 120.809 filas, prod 120.806: **16 solo en dev** (11 no vigentes y 5 vigentes) y **13 solo en prod** (10 y 3); 120.793 en común.
- **`numero_modificacion` difiere en 16.561 filas (13,7 %)**: dev trae 1 más que prod en 14.472, 1 menos en 1.572, y diferencias de 2 o 3 en el resto. Es el valor que el Smoke Test del 24-11 ya veía (~16.000 filas).
- **Sin `numero_modificacion`, solo 14 filas difieren** (`huella_registro` 14, `rut_supervisor` y dv 7, `es_contrato_principal` 4, `fecha_inicio_contrato` 3, `id_convenio_laboral` 2 y cinco campos con 1). Con las 29 filas que están solo en un ambiente, la diferencia real es de unas 43 filas (0,04 %).
- **Causa:** `numero_modificacion` se calcula contando las fechas de actualización distintas de Silver; `silver_dev` y `silver_prod` tienen historiales de carga distintos, así que el mismo contrato recibe un número distinto en cada ambiente. Por construcción nunca va a coincidir. La spec (24-11) ya lo saca de la PK; falta sacarlo también del criterio del QA PROD y definir si el campo debe seguir exponiéndose.

## Personas (llave `rut_funcionario`)
- Dev 26.260 filas, prod 26.258: **2 solo en dev**; 26.258 en común y **382 con alguna diferencia (1,5 %)**.
- Por columna: **`fecha_ingreso_universidad` 365**, `id_vigencia_funcionario` y `vigencia_funcionario` 10, `id_buk` 4, `id_sindicato` y `sindicato` 4, `fondo_pension` 2, y 1 en `email_uc`, `plan_salud`, `fecha_inicio_plan_salud` y `fecha_inicio_fondo_pension`. `huella_registro` difiere en 381, como consecuencia.
- Lo que dijo el Smoke Test del 25-11 (3.382 diferencias, 3.085 por `id_nivel_educacional`) ya no está: en dev y prod hoy coinciden.
- **Las 365 de `fecha_ingreso_universidad`:** en las 365 la fecha de dev es **anterior** a la de prod; todas tienen 2 a 5 fechas de `active_since` distintas en el historial de `silver_dev.buk.employees`. En 247 de las 365 (68 %) la última fila de Silver coincide con el valor de prod, es decir, **dev quedó con un valor viejo** (se construyó el 10-12 y Silver siguió actualizándose, última carga 15-12); en 117 la última fila no coincide con ninguno (regla de selección de ficha) y solo 1 coincide con dev.

## Para destrabar
1. **Contratos:** excluir `numero_modificacion` del criterio del QA PROD (ya recomendado el 24-11 y aceptado por el Coordinador) y registrar las 29 filas que están solo en un ambiente. Con eso Contratos queda en 99,9 % y se puede aprobar.
2. **Personas:** re-ejecutar el VDP en dev (así bajan las 247 de `fecha_ingreso_universidad` y sus `huella_registro`) y volver a comparar; las 117 restantes y las 2 filas solo en dev dependen de la regla de selección de ficha y de la carga de `silver_prod`.
3. **Necesito tu OK para leer `silver_prod.buk` (solo conteos):** para confirmar que la diferencia de `numero_modificacion` viene de los historiales de carga y para explicar las 117 fechas, las 16 y 13 filas solo en un ambiente y los 2 ruts solo en dev.

---
# Anexo 2 (15-dic tarde): revisión en Silver, dev contra prod (con la instrucción de Victor de revisarlo directo en Silver; `silver_prod.buk` leído solo con conteos)
**Corrección al anexo anterior:** dije que en Personas «dev quedó viejo» y que re-ejecutar el VDP lo arreglaba. **No es así**: la diferencia viene del historial de Silver, y re-ejecutar no cambia nada mientras `silver_dev` y `silver_prod` tengan historiales distintos.

## Silver no es igual en dev y en prod
| Tabla `buk` | `silver_dev` | `silver_prod` |
|---|---|---|
| `employees` | 413.788 filas, 28.692 `employee_id`, 26.308 ruts, 73 fechas de carga, desde 2025-05-05 | 326.763 filas, 28.673 `employee_id`, 26.297 ruts, 78 cargas, desde 2025-07-10 |
| `employees_job` | 248.912 filas, 120.635 `job_id`, 73 cargas, desde 2025-05-08 | 228.026 filas, 120.632 `job_id`, 85 cargas, desde 2025-07-02 |
| `current_job` | 145.803 filas, 80.452 ids, 72 cargas | 150.109 filas, 80.350 ids, 86 cargas |
Hay 12 ruts solo en `silver_dev` y 1 solo en `silver_prod`. Ambos llegan al 15-dic 11:02, pero **dev guarda un historial más largo (desde mayo y principios de julio de 2025) y prod tiene más cargas recientes**.

## Contratos: `numero_modificacion`
- **Confirmado:** recalculando el número con la regla del VDP (cantidad de fechas de carga distintas) en cada Silver, **16.479 contratos difieren entre dev y prod**, con la misma distribución que Gold (dev trae 1 más en 14.490, 1 menos en 1.473, 2 más en 288, 2 menos en 184, 3 menos en 44). El recálculo coincide con Gold: dev 120.592 de 120.809 y prod 120.701 de 120.806 (la diferencia es la carga posterior a la última ejecución de Gold).
- **14.065 de las 16.561 filas distintas (85 %)** tienen cargas en `silver_dev` anteriores al inicio de `silver_prod` (2-jul-2025): son las que dev cuenta de más.
- **Los 29 contratos en un solo ambiente:** los 13 solo en prod **no existen en `silver_dev`** (contratos nuevos que dev no tiene); de los 16 solo en dev, los 16 están en `silver_dev` pero **8 no existen en `silver_prod`** (nunca llegaron a prod) y 8 sí están en `silver_prod` y no pasaron el filtro de Gold prod (los 8 sin `employee_id` ya anotados en la tarea; por verificar).

## Personas: `fecha_ingreso_universidad` (365 casos)
- El VDP calcula la fecha como el **mínimo de todo el historial** de `active_since` según el tipo de ficha. Con historiales distintos, el mínimo es distinto.
- **En las 365, el valor de dev existe en cargas de `silver_dev` anteriores al 10-jul-2025 (inicio de `silver_prod`)**, y solo en 7 también en cargas posteriores; el valor de prod está en el historial de `silver_prod` en las 365. Por eso la fecha de dev es siempre la más antigua.
- Las últimas filas de cada Silver coinciden en 362 de las 365: lo vigente es igual; lo que cambia es la profundidad del historial.
- **Los 2 ruts solo en dev:** están en `silver_dev` y **no están en `silver_prod`**. Hay 12 ruts solo en `silver_dev` en total (los 2 son parte de ellos).

## Qué significa y cómo destrabar
1. **No es un error de los productos Gold**: Contratos y Personas están construidos igual; lo distinto es la materia prima. Mientras `silver_dev` y `silver_prod` no tengan la misma historia, el QA PROD «dev contra prod» va a seguir mostrando diferencias.
2. **Contratos:** excluir `numero_modificacion` del QA PROD (ya recomendado); registrar los 13 contratos solo en prod (faltan en `silver_dev`) y los 16 solo en dev (8 sin llegar a prod).
3. **Personas:** aceptar la diferencia de `fecha_ingreso_universidad` como efecto del historial, o definir la regla para que no dependa de él (por ejemplo, calcular el mínimo solo desde la fecha en que ambos Silver tienen carga, o usar la última fila). Decisión del Coordinador (afecta a Portafolio Académico).
4. **Petición a Ingeniería:** alinear `silver_dev` con `silver_prod` (mismo historial o cargar desde la misma fecha), o confirmar que el historial de `silver_prod` es el correcto para producción.
5. Pedir que el QA PROD de Contratos y Personas compare **contra Silver de prod** y no solo dev contra prod.
