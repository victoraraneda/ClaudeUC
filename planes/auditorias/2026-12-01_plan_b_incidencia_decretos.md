# Consejo (modo ligero, 5 auditores): plan B y árbol de decisión de la incidencia de decretos

2026-12-01 · Solicitado por Victor Araneda · Material: `planes/plan_b_incidencia_decretos_2026-12-01.md` (paquete `planes/auditorias/paquete_consejo_2026-12-01_plan_b.md`, sin datos personales).
Auditores: fidelidad a la fuente, privacidad y sensibilidad, contrato y consumidores, gobierno y estándares, operación y replicabilidad. Sin revisión cruzada. Son el mismo modelo: sus errores pueden correlacionarse. **Esto es insumo para tu decisión y la del Coordinador, no la reemplaza.**
Por instrucción del usuario, **el plan B no se modificó**: primero se evalúan las correcciones.

## 0. Sentencia
| Qué se sentencia | Veredicto |
|---|---|
| **Estrategia general del plan B** (clasificar cada inconsistencia, informar con evidencia y pedir decisión al Coordinador cuando la causa es la fuente) | **Aprobar con cambios** |
| **Aceptar el `id_decreto` repetido como «no es problema para nosotros»** (clase B) | **Detener tal como está.** Solo se puede proponer como riesgo a aceptar **después** de la verificación de clientes y de revisar quién es el RUT correcto, y la decisión es del Coordinador, no nuestra |
| **Regla «D vencida pasa a C»** (sin respuesta, se trata como reflejo de la fuente) | **Detener.** Cambiarla |
| **Clase C («reflejo de la fuente») para I-2 a I-5** | **Aprobar con cambios:** no se puede afirmar «Silver refleja lo que entrega la fuente» sin medirlo |
| **Tratamiento de las discrepancias de RUT** (I-3 y los 128 `id_decreto` con dos RUT) | **Detener como clase B o C; tratarlas como nivel A** (datos personales) |
| **Producción** | No aplica: el plan no cambia nada en Prod |

## 1. Hallazgos confirmados
| # | Sev. | Hallazgo | Evidencia / cómo se confirmó |
|---|---|---|---|
| 1 | Alto | **El árbol no respeta su propia postura.** Un `id_decreto` repetido está en Gold y en Silver, así que los pasos 1 a 3 lo mandan a la clase C; la rama 4 (clase B) cuelga de la raíz sin precedencia, y la pregunta de datos personales va en la última rama, **después** de «aceptar y cerrar». En el diagrama, `A --> Q4` lo conecta mal | Plan B §5 (árbol y mermaid) |
| 2 | Alto | **C-1 es posterior a la aceptación.** La rama «no o sin uso verificado → aceptar» convierte la falta de verificación en aceptación | Plan B §5 rama 4 y §8 C-1 |
| 3 | Alto | **«D vencida pasa a C»** convierte la falta de evidencia en una conclusión sobre la fuente; un silencio de Ingeniería puede terminar en «aceptar el dato» | Plan B §4 fila D y §5 |
| 4 | Alto | **Falta medir la pata «Silver = lo que entrega la fuente».** El plan solo compara Silver Dev con Silver Prod (el mismo origen) y aun así la plantilla de §7 afirma «Silver refleja lo que entrega [endpoint]»; C-3 admite que no se puede afirmar | Plan B §2.2, §3 (última fila), §7, §8 C-3 |
| 5 | Alto | **Exactitud de datos personales sin evaluar.** Los 128 `id_decreto` con dos RUT son el mismo decreto repetido con otra persona (**verificado: en los 128, `numero_decreto`, unidad, fechas, categoría y estado son idénticos; solo cambia el RUT**). Eso no demuestra que ambos RUT sean legítimos, y el Coordinador ya había observado el 31-ago que en el origen aparecía un solo académico por esos identificadores. El principio de calidad de la Ley 21.719 exige datos exactos y actuales (art. 3 letra d), y quien trata el dato es el responsable (art. 3 letra e): «viene de la fuente» no lo exime | Consulta de hoy sobre `gold_dev.academico.decretos`; comentario del Coordinador del 31-08; texto oficial de la ley |
| 6 | Alto | **I-3 (283 RUT distintos entre reporte y Silver) queda como «C o D» y la opción 1 de la plantilla es «aceptar el dato como llega»**, que es el caso más claro de posible persona equivocada | Plan B §6 I-3 y §7 |
| 7 | Alto | **Contradice una petición explícita del Coordinador.** El 31-ago pidió indagar los repetidos con Ingeniería y, «en caso de no poder corregir, calcular el identificador único»; hoy los incluyó entre las inconsistencias a consolidar. Aceptarlos es una decisión suya y su postura previa era distinta | Comentarios de la tarea 86b8trvvp (31-08 y 1-12) |
| 8 | Medio | **Gold = Silver no está contrastado** y la clase A depende de ello. Verificación de hoy: Silver filtrado a «Firmado» y «Aprobado Nivel III» da 95.424 claves; sin los expirados, 95.146; Gold tiene 95.131: **15 de diferencia sin explicar**. Dev = Prod no prueba nada sobre la lógica | Consulta de hoy; Plan B §8 C-4 |
| 9 | Medio | **No hay registro del riesgo aceptado** (dueño, fecha de revisión, vencimiento), ni umbral de reapertura ni monitoreo de nuevos repetidos; la firma del Coordinador sobre 128 hoy no cubre un crecimiento futuro | Plan B §8 C-2 |
| 10 | Medio | **La solicitud de decisión está incompleta:** recomendación «[la que corresponda]», sin costo ni plazo de la opción 2 y sin consecuencia de no decidir; «sin decisión» deja cerrada «nuestra parte» | Plan B §7, §8 Límite, §9.3 |
| 11 | Medio | **C-1 solo mide vistas de Databricks;** no cubre clientes externos (Portafolio Académico en su propia base, SIES, extractos, APIs) | Plan B §3 y §8 |
| 12 | Medio | **Contrato mal comunicado:** las vistas entregan el id como `numero_solicitud`, que sugiere unicidad; la PK es id_decreto + RUT + unidad. No se prevé avisar a los consumidores ni ajustar el diccionario | Plan B §3, decisiones vigentes |
| 13 | Medio | **La evidencia caduca:** I-3, I-4 e I-7 se apoyan en el reporte del 25-09; no hay vigencia máxima ni regla de re-medición | Plan B §6 y §9.4 |
| 14 | Bajo | **Minimización:** I-8 cita ids de decreto individuales y el informe no define qué evidencia se excluye | Plan B §6 I-8 |
| 15 | Bajo | **Cifras:** «9 vistas» eran 8 más una de prueba (ya corregido); 95.019 en la vista contra 95.131 en Gold se explica por el filtro de estados de la vista (6 y 8), pero el plan no lo dice | Plan B §3 |

### Agregados por el hilo principal
| # | Sev. | Hallazgo |
|---|---|---|
| H1 | Informativo | **No hay efecto hoy en `cubo_decreto_pa`.** La vista empareja principal y secundario por RUT, y el agrupador usa solo el id, pero las 256 filas de los 128 ids repetidos son todas primarias sin secundario: **0 filas con unidad secundaria equivocada y 0 secundarias descartadas por error**. El riesgo es latente: aparecería si un id repetido tuviera primario con secundario |
| H2 | Informativo | Los ids repetidos son 210 filas de «Nombramiento simple» y 46 de «Doble nombramiento» |

## 2. Discrepancias y calibración
- **Tres auditores calificaron «crítico» el hecho de que `cubo_decreto_pa` ya causaría daño.** Lo bajo a **alto** (y el daño a «latente»): lo medí y hoy no hay filas afectadas (H1). Lo que sigue siendo cierto es el orden: la verificación debe ser previa.
- **Privacidad dice «crítico: se atribuye un decreto ajeno».** Lo bajo a **alto**: ambos RUT están en el mismo decreto con datos idénticos, lo que es compatible con un decreto compartido legítimo o con un error de ingesta; no hay evidencia de cuál. Por eso hay que confirmarlo con Karina y con el origen, no aceptarlo.
- **Gobierno señala una contradicción** («el Coordinador ya decidió que la unicidad no se exige, pero se pide firma otra vez»). La calibro como **matiz**: decidió que la PK compuesta es válida, pero también pidió resolver los repetidos (hallazgo 7). La firma sigue siendo necesaria.

## 3. Descartados
- **«El daño ya está documentado en `cubo_decreto_pa`»:** refutado con la consulta de hoy (H1).
- **«Faltan base de licitud y responsable del tratamiento»:** es cierto, pero queda fuera de esta incidencia (la ley rige a la institución, no a este plan).
- **«Karina y Patricio no tienen capacidad»:** no verificable desde el paquete; se pregunta en la reunión.
- **Error heredado del paquete:** «9 vistas de `gold_dev.views`» (eran 8 más una de prueba).

## 4. Condiciones para usar el plan B
| # | Condición |
|---|---|
| K-1 | **Invertir C-1:** verificar el uso de `id_decreto` y `numero_solicitud` por los clientes **antes** de proponer la aceptación; sin evidencia de no uso, no se acepta |
| K-2 | **Reordenar el árbol:** datos personales y `id_decreto` repetido primero; la pregunta de nivel A antes de cualquier «aceptar y cerrar» |
| K-3 | **Reemplazar «D vencida pasa a C» por «D vencida se informa como sin evidencia»**, con dueño y fecha, y nunca como conclusión sobre la fuente |
| K-4 | **Medir «Silver = lo que entrega la fuente»** con un artefacto concreto (conteo del endpoint, registro de carga o fecha de corte) y definir «origen» y «fuente» una sola vez |
| K-5 | **Tratar las discrepancias de RUT (I-3 y los 128) como nivel A:** confirmar cuál RUT es el correcto con Karina y con el origen; mientras tanto no aceptarlas como «llega así» |
| K-6 | **Registro del riesgo aceptado:** dueño, fecha, vencimiento, revisión y umbral de reapertura; monitoreo de nuevos repetidos |
| K-7 | **Solicitud de decisión completa:** recomendación, costo y plazo de la opción 2 y consecuencia de no decidir |
| K-8 | **Contrastar Gold con Silver** (15 de diferencia) antes de clasificar como clase A |
| K-9 | **Comunicar a los consumidores:** diccionario y COMMENT de `numero_solicitud`, aviso a Portafolio Académico y a clientes externos |
| K-10 | **Re-medición fechada** y vigencia máxima de la evidencia (el reporte del 25-09 ya caducó) |
| K-11 | **Quitar los ids individuales** de los documentos |

## 5. Reparos, sugerencias y advertencias
**Reparos**
1. Redacté la postura del plan («no es un problema para nosotros») como una conclusión, no como una hipótesis por verificar.
2. Coloqué la verificación de clientes (C-1) como condición posterior a aceptar.
3. La regla «D vencida pasa a C» la escribí yo, y traslada trabajo propio a un tercero por plazo vencido.
4. En el primer paquete había un conteo de vistas inexacto (9 contra 8 más una).

**Sugerencias**
1. Preguntar a Karina o al origen, de los 128 casos, cuál RUT es el correcto (un caso bastaría para ver el patrón).
2. Pedir a Ingeniería un artefacto simple: conteo de lo que entrega el endpoint, con fecha de corte.
3. Como alternativa mínima para los clientes: una columna de llave compuesta en las vistas (queda como opción, no se hace ahora).

**Advertencias**
1. Si se acepta «el id_decreto repetido» sin saber cuál RUT es el correcto, se mantienen datos posiblemente atribuidos a la persona equivocada, con la Ley 21.719 vigente desde hoy salvo postergación.
2. Con la regla actual, un silencio de Ingeniería hace que casi todo quede como «reflejo de la fuente».
3. El riesgo en `cubo_decreto_pa` es latente: depende de que no aparezca un id repetido con secundario.

## 6. Decisiones que son de otra persona
- **Coordinador de Gobierno de Datos:** aceptar o no los `id_decreto` repetidos; tratar las discrepancias de RUT como nivel A; qué hacer si la fuente difiere del origen.
- **Ingeniería:** artefacto de lo que entrega el endpoint; confirmar si Silver coincide con la fuente; extracción del origen si se pide igualar.
- **Karina:** cuál RUT es el correcto en los 128 casos y la corrección de lo que sea del producto.
- **Dueños de los clientes (Portafolio Académico, SIES y otros):** uso de `numero_solicitud`.
- **Victor (Senior):** el orden del árbol, el registro de la decisión y el informe del viernes.

## 7. Chequeos permanentes (aplicados a este caso)
| # | Resultado |
|---|---|
| 1 | La «aprobación» es del Coordinador y debe quedar fuera de este documento editable (K-6) |
| 2 | Comprobación circular: Dev = Prod no verifica la lógica (hallazgo 8) |
| 3 | Degradación: no aplica |
| 4 | Fallo parcial: si Ingeniería no responde, el plan no debe cerrar en C (K-3) |
| 5 | Reversibilidad: la aceptación debe poder revertirse con umbral de reapertura (K-6) |
| 6 a 8 | No aplican (no hay cambios de código ni credenciales) |
| 9 | Escáner de datos personales: el informe no debe llevar RUT ni ids individuales (K-11) |
| 10 | Replicabilidad: el árbol debe poder usarse en otras incidencias (K-2) |
| 11 | Sensibilidad: las discrepancias de RUT se marcan «verificar con Gobierno» (K-5) |
| 12 | Calidad del paquete: un conteo de vistas inexacto (hallazgo 15); el resto se verificó contra Databricks |
