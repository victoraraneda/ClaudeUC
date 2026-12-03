# Paquete del consejo: propuesta del Coordinador para migrar 70 vistas del Data Warehouse (2026-12-03)

Sin RUT, nombres de estudiantes o funcionarios ni correos. Los miembros del equipo aparecen por nombre y cargo. Datos leídos de ClickUp (solo lectura) el 2026-12-03 ~13:30 y calculados por el hilo principal.

## 1. Pregunta de auditoría
¿Qué tan sólida es la propuesta (plan, fechas, orden de trabajo y roles)? ¿Qué va bien enfocado, en qué flaquea y cómo se mejora, de modo que se pueda cumplir la meta del 29 de enero con el equipo disponible?

## 2. El equipo y los cargos
- **Coordinador** (Vicente Quintero): define el plan, los plazos y la prioridad; decide spec y Gate; hará el seguimiento con la vista «Prioridades Analítica».
- **Analistas** (construyen, corrigen, piden el paso a PROD y también hacen QA DEV entre pares): Ignacio Marín, Karina Oportus y Belén Zelada.
- **Analista QA:** Patricio Alarcón.
- **Analista Senior:** Victor Araneda: revisión técnica de nivel B, y según el correo «gestiona el depósito en el SFTP, sin hacerlo él directamente», coordinándose con Ingeniería de datos. Puede apoyar el QA si hace falta.
- **Ingeniería de datos:** hace los pasos a producción (deploy manual desde dev a prod) y los depósitos en SFTP; el correo supone 1 o 2 días para depositar.

## 3. El correo del Coordinador (texto íntegro, sin enlaces)
> Estuve ordenando el trabajo para migrar las 70 vistas del Data Warehouse a la Plataforma Central de Datos. Les comparto el plan y las fechas, que ya están cargados en ClickUp.
> La meta es dejar las vistas entregadas a cada proyecto el 29 de enero. Es ambiciosa, pero es alcanzable si seguimos el orden y desbloqueamos rápido lo que aparezca. Yo daré prioridad a eso para que no se repitan los bloqueos de antes.
> **Cómo está ordenado el trabajo.** Algunas vistas dependen de productos de datos que todavía están en construcción. Por eso las fechas consideran primero esos productos, para desbloquear las vistas que vienen después. El orden de prioridad es: 1. Los productos de datos que liberan vistas. 2. El grupo de vistas prioritarias para Portafolio Académico. 3. El resto de las vistas.
> **Qué cambia para ustedes.** Cada vista tiene un paso por etapa: construir o corregir, QA DEV, paso a PROD, QA PROD y depositar en el SFTP. Cada paso tiene responsable y fecha, y aparece en ClickUp asignado a su nombre. Si una fecha no les calza, avísenme antes de moverla. El paso a PROD lo solicita quien construyó la vista. Víctor está a cargo de gestionar el depósito en el SFTP, pero no de hacerlo él directamente. Debe coordinarse con ingeniería de datos, de quienes esperamos que depositen en 1 o 2 días. Después de eso la vista pasa a «entregada».
> **Dónde ver en qué trabajar:** vista «Prioridades Analítica», que agrupa por prioridad (Urgente, Alta, Normal y Baja). Se filtra por nombre y se trabaja de arriba hacia abajo, en el orden de la lista (secuencia de entrega y fecha de término). Es la misma vista que usará para el seguimiento.
> **Qué necesita de nosotros:** actualizar el estado de las tareas a medida que avancen; avisar apenas aparezca un bloqueo, indicando la causa. **Revisarán el avance y recalibrarán fechas el 11 de diciembre.**

## 4. Lo que hay hoy en ClickUp (hechos medidos)
**Estructura.** La lista *Vistas* tiene 552 tareas. Hay **70 tareas «Vistas DB …», una por vista** (48 de ellas son de clientes distintos de Portafolio). Cada una tiene subtareas plantilla (Validar en DEV, Corregir en DEV, Solicitar paso a PROD, Validar en PROD, Documentar: unas 60 de cada una, todas en `backlog`, sin asignar). Además hay **117 tareas del flujo nuevo** (Construir, Corregir, QA DEV, Paso a PROD, QA PROD, Depositar en SFTP) y 81 tareas `entregada` de ciclos anteriores (sobre todo «Corregir en DEV»).

**Cobertura del plan nuevo.** Las 117 tareas del flujo cubren **29 de las 70 vistas** (41 %): 21 de las 22 vistas de Portafolio (`_pa`) y 8 de las 22 `ciencias_2030`. **41 vistas (59 %) no tienen ningún paso con fecha ni responsable**: 26 de otros clientes (SAGA, CDDOC, EG, SIPA, Educación, Agronomía), 14 `ciencias_2030` y 1 de Portafolio (`publicaciones_pa`). Ningún paso del plan nuevo vence después del 7 de enero; la meta es el 29 de enero.

**Asignación de las 70 vistas (tarea madre).** 43 sin asignar (61 %); 10 Ignacio, 7 Victor, 5 Belén, 5 Karina. De las 370 filas sin asignado en toda la lista, la mayoría son subtareas plantilla.

**Prioridad.** Las 22 vistas de Portafolio están en Alta y las otras 48 en Baja. Las tareas del flujo solo usan Alta y Baja: no aparecen Urgente ni Normal.

**Estado de las 70 vistas.** 34 `backlog`, 22 `inconsistencia`, 6 `paso a prod`, 6 `qa dev listo`, 2 `qa dev`. **32 llevan la etiqueta `bloqueada`** (8 de Portafolio, 7 `ciencias_2030`, 17 de otros clientes); el motivo no está en ClickUp. 8 de las 22 vistas de Portafolio están en `inconsistencia` y, aun así, tienen pasos con fecha (centro_anid, contrato, decreto, decreto_acceso_academico, especialidades_medicas, grado_academico_uc, patentes_prioridad y no_prioridad).

**Carga del flujo por persona y paso.**
| Persona | Pasos del flujo |
|---|---|
| Victor | 29 Depositar en SFTP, 11 Paso a PROD, 3 Corregir (43) |
| Ignacio | 9 Paso a PROD, 4 Construir, 3 QA DEV, 2 Corregir, 1 QA PROD (19) |
| Belén | 7 QA DEV, 3 Paso a PROD, 3 QA PROD, 2 Construir, 1 Corregir (16) |
| Karina | 7 QA DEV, 3 Paso a PROD, 2 Corregir, 1 Construir, 1 QA PROD (14) |
| Patricio | 23 QA PROD (23) |
| Sin asignar | 2 (de otro tipo) |

El QA DEV lo hacen analistas, **nunca quien construyó o corrigió la vista** (0 de 15 casos con la misma persona). El QA PROD lo hace casi siempre Patricio (23 de 28).

**Pasos con fecha por semana (flujo).** semana del 30-nov: 8; 7-dic: 10; **14-dic: 31; 21-dic: 44**; 28-dic: 14; 4-ene: 8. Por persona en la semana del 21-dic: Victor 22, Patricio 10, Karina 5, Belén 4, Ignacio 3. Los días con más pasos: 23-dic (13), 22-dic (11), 24-dic (11), 18-dic (10). **9 depósitos en SFTP vencen el 24-dic**; hay 29 depósitos en 13 fechas distintas. No hay pasos en fin de semana ni el 25-dic ni el 1-ene.

**Márgenes entre pasos (días hábiles entre las fechas).** Construir → QA DEV: 1 día en 2 de 7, 3 días en 4, 5 en 1. QA DEV → Paso a PROD: 1 día en 13 de 17. **Paso a PROD → QA PROD: 1 día hábil en 17 de 27.** **QA PROD → Depositar en SFTP: 1 día hábil en 26 de 28.** El correo supone 1 o 2 días de Ingeniería para depositar. Las fechas de las 29 vistas están en el orden correcto (ninguna tiene un paso antes que el anterior).

**Dependencias con productos de datos (estado del producto el 3-dic).**
- **Proyectos** (`academico.proyectos`): en `build`; QA formal sin hacer; faltan 462, 609 y 581 registros frente a DWI; no existe en `gold_prod`; sus fechas propias: QA DEV 9-dic, Documentación y Gate 10-dic, QA PROD 11-dic. Las 5 vistas de proyectos (nacionales, internacionales, internos, divulgación y creación artística) están planificadas así: Construir 4-dic (nacionales), 9-dic (internacionales), 10-dic (internos), 21-dic (divulgación) y 29-dic (creación artística); Paso a PROD 14 a 28-dic.
- **Proyectos de creación artística:** producto en `build` y **sin VDP** en el workspace; la vista `proyecto_creacion_artistica_pa` tiene Construir el 29-dic.
- **Estaciones Regionales:** en `gobd gate`, no existe en `gold_prod`; la vista `pa_estacion_regional_pa` tiene Construir el 29-dic.
- **Personas:** en `paso a prod` con smoke test sin veredicto (3.382 diferencias); la vista `persona_pa` tiene Construir el 23-dic.
- **Decretos:** en `qa prod`, con la incidencia de datos faltantes en producción abierta; vistas `decreto_pa` (Corregir 15-dic, SFTP 21-dic) y `decreto_acceso_academico_pa` (Corregir 23-dic, SFTP 5-ene).
- **Contratos:** opera en producción, con Gate y Documentación pendientes; `contrato_pa` tiene Corregir 17-dic y SFTP 24-dic.
- **Cursos dictados UC:** en `paso a prod`, con Gate vacío; `cursos_dictados_pa` solo tiene Depositar en SFTP el 10-dic.
- Patentes, derechos de autor y de obtentor, secretos comerciales, spin-offs y acuerdos de transferencia son productos cerrados (en producción).

**Pendientes del equipo hoy.** Ignacio tiene 3 pasos a producción con fecha de hoy (secretos, spin-offs y acuerdos); Patricio, 2 QA PROD de hoy; Victor, 2 depósitos en SFTP mañana. Los depósitos dependen de que antes pasen a producción las vistas (comentado en ClickUp hoy). Varias tareas del flujo tienen fecha hoy o mañana aunque sus pasos previos aún figuran en `backlog`.

## 5. Contexto que ya se conoce (de la auditoría de productos de datos del 2-dic)
Ningún producto de datos construido en VDP puede pasar a producción como está: falta cerrar QA posterior a los cambios, smoke test, Gate y coherencia entre spec, Build y documentación. El flujo de paso a producción exige push a `dev`, merge a `main`, tag y deploy manual de Ingeniería.

## 6. Instrucciones para los auditores
Responde SOLO con este archivo (no abras otros ni uses herramientas). Lo que no esté aquí es «no verificable». Trabaja con evidencia (sección y cifra). Busca activamente qué está mal; no halagues. Estructura de la respuesta (máximo 600 palabras, español, sin preámbulo):
1. **Va bien enfocado** (2 a 4 puntos con evidencia).
2. **Flaquea** (hallazgos con severidad crítico/alto/medio/bajo, evidencia y consecuencia).
3. **Mejorar** (acciones concretas, con quién y cuándo, ajustadas a los cargos: analistas, Analista QA, Analista Senior, Coordinador, Ingeniería).
4. **Qué verificar** (lo que no se puede concluir con el paquete).
