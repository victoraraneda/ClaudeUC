# Propuesta del Coordinador para migrar 70 vistas: auditoría del consejo y plan por cargo

3 de diciembre de 2026 (plan con inicio el miércoles 9 de diciembre) · Consejo en modo ligero (5 auditores) + revisión del hilo principal como Analista Senior · Solo lectura en ClickUp; nada se movió ni se comentó

Fuentes: el correo del Coordinador, las 552 tareas de la lista *Vistas* y las 177 tareas abiertas del equipo, leídas de ClickUp el 3-dic. El consejo trabajó sobre un paquete sin datos personales (`paquete_consejo_2026-12-03_plan_vistas.md`). **Es insumo para tu decisión y la del Coordinador; no reemplaza su criterio.**

## Sentencia

**Aprobar con cambios.** El enfoque es bueno: ordenar por dependencias, una cadena de pasos por vista, dueño y fecha por paso, roles separados y un hito de ajuste. Pero **tal como está no alcanza para cumplir el 29 de enero**, por cuatro razones: solo 29 de las 70 vistas tienen plan; los márgenes de 1 día dependen de Ingeniería; la semana del 21 al 23 de diciembre concentra la carga (el 23 solo hasta el mediodía y el 24 y 25 son libres); y varias fechas dependen de productos de datos que aún no están en producción. Se resuelve con las 10 mejoras de la sección 3, la mayoría antes de la reunión del 11 de diciembre.

## 1. Qué va bien enfocado

| Qué | Por qué | Quién lo vio |
|---|---|---|
| **Orden de las etapas y regla de independencia** | Cada vista tiene la misma cadena: construir o corregir, QA DEV, paso a PROD, QA PROD y depósito. Las 29 vistas con plan tienen sus fechas en orden (ningún paso antes del anterior), sin fines de semana ni el 25-dic ni el 1-ene. El QA DEV nunca lo hace quien construyó (0 de 15). | Los 5 auditores y mi verificación |
| **Primero los productos de datos** | El principio es correcto: una vista depende de su producto. Las vistas de Portafolio quedaron en prioridad Alta y 21 de las 22 ya tienen pasos con fecha. | Dependencias, calendario, gestión |
| **Una vista única para el seguimiento y un hito de ajuste el 11-dic** | El correo reconoce que las fechas son provisorias y pide avisar antes de mover una fecha y avisar bloqueos con su causa. Es el mejor mecanismo del plan. | Calendario, gestión |
| **Roles claros** | El paso a PROD lo pide quien construyó; el QA PROD es de una persona independiente (Patricio, 23 de 28); el Senior gestiona el SFTP sin ejecutarlo. | Roles, calidad |

## 2. En qué flaquea

| # | Gravedad | Hallazgo | Evidencia | Fuente |
|---|---|---|---|---|
| A-1 | Crítico | **Solo 29 de las 70 vistas tienen plan (41 %).** | 41 vistas no tienen pasos, fechas ni responsable; ningún paso pasa del 7-ene y la meta es el 29-ene. De las 41, 25 están bloqueadas, 14 en `inconsistencia` y solo 2 (SIPA) libres. El correo dice que las fechas «ya están cargadas». | Los 5. Medido por mí: 29 con plan, 41 sin plan (26 de otros clientes, 14 ciencias_2030, 1 de Portafolio) |
| A-2 | Crítico | **Márgenes de 1 día hábil donde interviene Ingeniería.** | Paso a PROD → QA PROD: 1 día en 17 de 27. QA PROD → depósito: 1 día en 26 de 28. El correo supone 1 o 2 días de Ingeniería para depositar y el paso a producción exige deploy manual. Un atraso de un día se propaga a todo lo que sigue. | Calendario, dependencias, QA, roles. Medido por mí |
| A-3 | Alto | **Pico de carga justo antes de Navidad.** | Semana del 14-dic: 31 pasos; del 21-dic: 44 (frente a 8 a 10 por semana antes). 22, 23 y 24-dic tienen 11, 13 y 11 pasos; 9 depósitos caen el 24 (hoy día libre)-dic. Victor concentra 22 pasos esa semana y Patricio 10. | Calendario, roles. Medido por mí |
| A-4 | Alto | **Hay vistas con fecha sobre productos que todavía no están listos.** | Construir ocurre sobre `gold_dev` y puede adelantarse al producto, pero el **paso a PROD y el QA PROD de la vista no pueden ir antes de que el producto esté en producción**. Hoy: Proyectos (build, QA formal sin hacer, no está en `gold_prod`) con 5 vistas; Estaciones (gobd gate, no está en prod) con 1; Creación artística (sin VDP) con 1; Personas con smoke test sin veredicto; Decretos con la incidencia abierta. Las 7 vistas planificadas que están `bloqueada` son justamente estas. | Dependencias, calendario, gestión. Calibrado por mí (los auditores lo pusieron crítico) |
| A-5 | Alto | **32 vistas `bloqueada` y 22 en `inconsistencia`, sin causa en ClickUp.** | El correo pide avisar el bloqueo con su causa, pero hoy ninguna tiene causa escrita. 8 vistas de Portafolio en `inconsistencia` ya tienen fechas: se agenda trabajo que no puede avanzar. | Los 5. Medido por mí |
| A-6 | Alto | **No hay criterio de QA para vistas.** | Ni el correo ni ClickUp dicen qué se revisa en QA DEV y en QA PROD ni con qué tolerancia se aprueba (por ejemplo, el conteo contra el Data Warehouse de origen). En Proyectos faltan 462, 609 y 581 registros frente a DWI y nadie tiene esa tarea. | Calidad, roles. Calibrado por mí (los auditores lo pusieron crítico: existen normas de QA para productos, falta la de vistas) |
| A-7 | Alto | **El flujo nuevo no tiene paso de documentación ni de gobierno, y convive con el antiguo.** | Las subtareas plantilla antiguas (Validar en DEV, Corregir en DEV, Solicitar paso a PROD, Validar en PROD, Documentar; unas 60 de cada una, sin asignar, en `backlog`) siguen abiertas junto a las 117 tareas nuevas. «Documentar» (Catálogo de Datos y MDI) no está en el flujo nuevo. | Calidad, gestión. Medido por mí |
| A-8 | Alto | **Carga concentrada en pocas personas.** | Victor tiene 43 pasos (29 depósitos, 11 pasos a PROD, 3 correcciones) y además es el revisor de nivel B. Patricio hace el 82 % del QA PROD. 43 de las 70 vistas no tienen responsable. | Roles, calendario |
| A-9 | Medio | **La prioridad no distingue.** | El correo describe cuatro niveles; las 70 vistas están en Alta (22 de Portafolio) o Baja (48). No hay Urgente ni Normal: «trabajar de arriba hacia abajo» ordena por cliente, no por lo que desbloquea. | Gestión. Medido por mí |
| A-10 | Medio | **«Entregada» y el éxito no están medidos.** | Según el correo, «entregada» es después del depósito. No exige QA aprobado ni confirmación del cliente. Tampoco hay un indicador de avance (vistas entregadas sobre 70). Hay 81 tareas `entregada` de ciclos anteriores que pueden confundir el conteo. | Calidad, gestión |
| A-11 | Medio | **Las tareas del flujo dicen «Depositar en SFTP» pero el rol es gestionar.** | Las 29 tareas están asignadas a Victor con el nombre «Depositar», aunque el correo dice que él no deposita. Conviene llamarlas «Gestionar depósito en SFTP» y dejar a Ingeniería como ejecutor. | Roles, gestión |
| A-12 | Por verificar | **Datos personales en el depósito SFTP y comunicación a clientes.** | El paquete no dice qué vistas llevan datos personales ni cómo se verifica lo depositado; tampoco hay aviso a los clientes (Portafolio, SAGA, CDDOC, EG, SIPA, Educación, Agronomía, ciencias_2030). La protección de los datos personales (RUT) la implementa Ingeniería. | Calidad, gestión |

## 3. Qué mejorar

| # | Quién | Cuándo | Qué |
|---|---|---|---|
| M-1 | Coordinador | Antes del 11-dic | Fechar las 41 vistas restantes o decir explícitamente que la meta del 29-ene es para las 29 con plan y fijar la fecha de las demás. Poner dueño a las 43 vistas sin responsable. |
| M-2 | Coordinador con Ingeniería (gestiona Victor) | 9 y 10-dic | Acordar por escrito el tiempo real de Ingeniería para pasos a PROD y depósitos, el máximo por día, ventanas fijas en lotes y su calendario entre el 21-dic y el 2-ene. Ampliar a 2 días hábiles los márgenes QA PROD → depósito y paso a PROD → QA PROD, o declarar que 1 día es el compromiso. |
| M-3 | Coordinador y Senior | Antes del 11-dic | Armar la matriz vista → producto → estado del producto → causa del bloqueo, y escribir la causa en las 32 vistas bloqueadas y las 22 en `inconsistencia`. No fechar el paso a PROD de una vista hasta que su producto esté en producción; Construir y QA DEV pueden avanzar en dev. |
| M-4 | Coordinador y Analista QA | Antes del 14-dic | Aplanar la semana del 21 al 23-dic (el 24 y 25 son libres): adelantar al 14-18 lo que ya está listo (por ejemplo el QA DEV de las vistas `ciencias_2030` en `qa dev listo`), pasar los 9 depósitos del 24-dic (día libre) al 22-dic y dejar el 23-dic, que se trabaja hasta el mediodía, solo como contingencia. |
| M-5 | Analista Senior | 9-dic | Redactar un checklist único de QA para vistas (esquema contra el contrato, llave sin nulos ni repetidos, conteo contra el Data Warehouse con tolerancia, nulos, filtros y formato del archivo del depósito). Lo usan los analistas en QA DEV y Patricio en QA PROD. Fijar máximo 2 ciclos de corrección y escalar al Coordinador al tercero. |
| M-6 | Coordinador y Senior | Antes del 11-dic | Definir «entregada» en una línea (QA PROD aprobado, documentación hecha y depósito verificado), agregar «Documentar» al flujo nuevo y cerrar o marcar como obsoletas las subtareas plantilla antiguas. |
| M-7 | Coordinador | Antes del 11-dic | Usar Urgente para los productos que desbloquean vistas, Alta para Portafolio con producto listo, Normal para otros clientes y Baja para lo demás, o aclarar que la vista se ordena por secuencia de entrega y no por prioridad. |
| M-8 | Analista QA y Senior | Semanas del 14 y 21-dic | Respaldo del QA PROD: ninguna persona con más del 60 % de los QA PROD. El Senior toma hasta 4 QA PROD de vistas que no solicitó él (regla: nadie revisa su propio trabajo). |
| M-9 | Coordinador | Antes del 11-dic | Aclarar con una nota breve que hay 29 vistas con plan y 41 pendientes de fecha, y definir un indicador semanal: vistas entregadas sobre 70, por cliente, con bloqueadas con causa y pasos vencidos. |
| M-10 | Coordinador | Antes del 11-dic | Avisar a los clientes (al menos Portafolio y SAGA) la ventana de entrega y quién confirma la recepción. |

## 4. Cómo calibré lo que dijeron los auditores

| Tema | Lo que dijeron | Mi calibración |
|---|---|---|
| Gravedad de «no hay criterio de QA» | Los auditores de calidad lo pusieron crítico. | Lo bajo a alto: ya existen normas de QA para los productos de datos; lo que falta es la de las vistas. |
| Gravedad de «Construir antes que el producto» | Dos auditores lo dejaron crítico. | Lo bajo a alto: construir y probar en dev no es un error; lo que no puede ocurrir es el paso a PROD y el QA PROD de la vista antes de que el producto esté en producción. |
| Victor como punto único de falla | Un auditor lo puso crítico. | Lo dejo en alto: parte de la carga es nominal (las 29 tareas de depósito son de coordinación) y el correo ya dice que Ingeniería ejecuta. |
| Personas «no está en producción» | Aparece así en alguna lectura. | Es falso: `funcionario.personas` ya está en `gold_prod` (26.241 filas); lo pendiente es el veredicto del smoke test. |
| Margen del 11-dic | Un auditor habló de 8 días hábiles para recalibrar. | Con el 7-dic sin trabajo y el 8-dic feriado, desde el inicio del plan el 9-dic quedan solo 3 días (9, 10 y 11) de trabajo del plan antes de la reunión: hay que preparar la reunión con lo ya medido. |

**Lo que no se puede concluir con los datos (verificar):**
- Si Ingeniería aceptó el plazo de 1 a 2 días y cuántos pasos y depósitos puede hacer por día; su calendario del 21-dic al 2-ene.
- Qué significa `inconsistencia` en el estado de una vista y qué la libera.
- Cuántas vistas llevan datos personales y qué controles tiene hoy el depósito SFTP.
- El esfuerzo estimado por vista y la dedicación real de cada persona a vistas frente a productos e incidencias.
- Si existe una fecha acordada con los clientes distinta del 29-ene.
- Qué configura exactamente la vista «Prioridades Analítica» y si muestra Urgente y Normal.

**Participación del hilo principal como Analista Senior.** Medí en ClickUp la cobertura (29 de 70), los márgenes entre pasos, la carga semanal, las vistas bloqueadas y la dependencia con los productos; contrasté con mi auditoría de productos del 2-dic (Proyectos, Estaciones y Creación artística no están listos para pasar a producción); y bajé o corregí la gravedad de cuatro hallazgos que los auditores sobrestimaron (sección 4). Lo que más pesa desde mi cargo: **no comprometer el 29-ene para las 41 vistas hasta conocer la causa de cada bloqueo**, y **no pedir el paso a PROD de una vista antes que el de su producto**.

## 5. Plan para abordarlo con el equipo, por cargo

Lo que hace cada cargo:

| Cargo | Qué hace en este plan |
|---|---|
| **Analistas** (Ignacio, Karina, Belén) | Construyen o corrigen sus vistas, piden el paso a PROD, hacen el QA DEV cruzado (nunca de lo que construyeron), cierran los pendientes de sus productos y escriben la causa de cada bloqueo. Cada uno toma las vistas sin plan de un grupo de clientes. |
| **Analista QA** (Patricio) | QA PROD de las vistas, con el checklist único; reporta cada día la cola; asume QA DEV si se atrasa un analista. Ninguna persona hace más del 60 % del QA PROD. |
| **Analista Senior** (Victor) | Checklist de QA, revisión técnica de nivel B, gestión con Ingeniería (plazo, ventanas, lotes, calendario) y de los depósitos, matriz de dependencias y bloqueos, propuesta de fechas para las 41 vistas y respaldo de QA PROD. **No ejecuta los depósitos ni los pasos a PROD de vistas ajenas.** |
| **Coordinador** (Vicente) | Decide las mejoras de la sección 3, da dueño a las 43 vistas sin responsable y fechas a las 41 sin plan, define «entregada» y las prioridades, y comunica a los clientes. |
| **Ingeniería de datos** | Hace pasos a producción y depósitos en lotes acordados y confirma su calendario de fin de año. |

### 5.1 Las 41 vistas sin plan, por grupo de clientes (propuesta de dueño, por confirmar con el Coordinador)

Solo **2 de las 41** están libres (SIPA, en `backlog`); **25 están bloqueadas y 14 en `inconsistencia`**. Primero hay que saber la causa y recién después fechar.

| Grupo | Vistas | Bloqueadas | En inconsistencia | Libres | Dueño propuesto | Vistas |
|---|---|---|---|---|---|---|
| ciencias_2030 | 14 | 7 | 7 | 0 | Karina Oportus | academico_ciencias_2030_sin_grados, contrato_ciencias_2030, cursos_dictados_historico_uc_ciencias_2030, decreto_ciencias_2030, estacion_regional_ciencias_2030, grado_academ_ciencias_2030, grado_academico_no_uc_ciencias_2030, persona_ciencias_2030, proyectos_divulgacion_ciencias_2030, proyectos_internacionales_ciencias_2030, proyectos_internos_ciencias_2030, proyectos_nacionales_ciencias_2030, publicaciones_ciencias_2030, grados_ciencia_2030 |
| SAGA | 9 | 6 | 3 | 0 | Belén Zelada | alumno_curso_nota_saga, academico_saga, contrato_saga, cursos_saga, decreto_saga, estudiantes_programas_doctorado_ingenieria_saga, estudiantes_saga, persona_saga, semestres_suspendidos_saga |
| CDDOC | 6 | 4 | 2 | 0 | Ignacio Marín | academico_cddoc, cursos_cddoc, estudiantes_cddoc, funcionario_cddoc, unidad_contractual_cddoc, unidad_facultad_cddoc |
| EG | 3 | 2 | 1 | 0 | Belén Zelada | academico_eg, becas_beneficios_eg, hitos_eg |
| Educación | 3 | 2 | 1 | 0 | Ignacio Marín | academico_educacion, proyectos_investigacion_educacion, publicaciones_educacion |
| SIPA | 2 | 0 | 0 | 2 | Belén Zelada | academico_sipa, funcionario_sipa |
| Agronomía | 2 | 2 | 0 | 0 | Ignacio Marín | estudiantes_agronomia, lista_programas_agronomia |
| Portafolio y otros | 2 | 2 | 0 | 0 | Ignacio Marín | estudiantes, publicaciones_pa |

### 5.2 Calendario de trabajo por semana y por persona

**Calendario laboral considerado (definido por Victor el 9-dic):** el lunes 7-dic no se trabajó y el martes 8-dic es feriado; la semana de Navidad se trabaja el 21 y 22-dic completos y el 23-dic hasta el mediodía (el 24 y 25 son libres); el 28, 29 y 30-dic completos y el 31-dic hasta el mediodía; el 1-ene es feriado. **Jornada:** lunes a jueves de 9:00 a 17:20 (8,3 h) y viernes de 9:00 a 14:30 (5,5 h); los medios días cuentan 3 h (9:00 a 12:00). Entre el 9-dic y el 29-ene quedan **33 días completos y 2 medios días (34 días de capacidad, unas 264 horas por persona)**; por semana: 9 al 11-dic 22 h, 14 al 18-dic 39 h, **21 al 23-dic 20 h**, 28 al 31-dic 28 h y 39 h cada una de las 4 semanas de enero (hasta el 29). La semana de Navidad tiene la mitad de capacidad que una normal. Las tareas de ClickUp con fecha el 24-dic caen hoy en un día libre y las del 23 en medio día: **hay que moverlas, con el OK del Coordinador** (él pidió avisar antes de mover una fecha); no se movió nada.

#### Semana 0 · Antes del inicio, 3 al 8 dic (solo lo ya comprometido en ClickUp; 7-dic sin trabajo y 8-dic feriado)
| Quién | Qué hace | Entregable |
|---|---|---|
| Ignacio Marín (Analista) | Pedir a Ingeniería el paso a PROD de secretos_comerciales_pa, spinoffs_pa y acuerdos_transferencia_pa (vencen hoy), en un solo pedido. | Solicitud enviada; confirmar fecha de paso con Ingeniería. |
| Patricio Alarcón (Analista QA) | QA PROD de derechos_autor_pa y derechos_obtentor_pa cuando estén en producción (vencen hoy). Si no están en prod, avisar a Victor la cola y la fecha esperada. | QA con el checklist; o aviso de cola. |
| Ignacio Marín (Analista) | Construir proyectos_nacionales_pa (vence el 4-dic) contra gold_dev; dejar anotado que el producto Proyectos aún cambia (riesgo de retrabajo). | Vista construida en dev; nota de riesgo. |

#### Semana 1 · 9 al 11 dic (inicio del plan)
| Quién | Qué hace | Entregable |
|---|---|---|
| Victor Araneda (Analista Senior) | Un solo mensaje a Ingeniería el 9-dic: confirmar plazo (1 a 2 días), máximo de pasos y depósitos por día, ventanas en lote y calendario del 21-dic al 2-ene. Los 2 depósitos del 4-dic (derechos_autor y derechos_obtentor) siguen su curso en ClickUp antes del inicio y dependen de que las vistas estén en producción. | Respuesta escrita de Ingeniería (o fecha de respuesta). |
| Victor Araneda (Analista Senior) | Avisar al Coordinador qué fechas de los días previos al inicio dependen de pasos a producción en curso (él pidió avisar antes de mover una fecha) y pedirle el OK para moverlas si hace falta. | Mensaje enviado; no se mueve ninguna fecha sin su OK. |
| Los tres analistas | Escribir en una línea la causa de cada vista `bloqueada` que tienen asignada (Ignacio 4, Belén 2, Karina 1) y avisar al Coordinador. | Causa en cada tarea o comentario. |
| Victor Araneda (Analista Senior) | Abrir la matriz vista → producto → estado del producto → causa del bloqueo con las 70 vistas (32 bloqueadas y 22 en `inconsistencia`); versión 1 el 10-dic y completa el 16-dic. | Excel con la columna de producto y de causa por completar. |
| Victor Araneda (Analista Senior) | Checklist único de QA para vistas (versión 1), basado en `qa-producto-gold`: esquema contra contrato, llave sin nulos ni repetidos, conteo contra el DWI con tolerancia, nulos, filtros, formato y nombre del archivo del depósito, máximo 2 ciclos de corrección. | Documento de una página, entregado el 9-dic a los analistas y a Patricio. |
| Victor Araneda (Analista Senior) | Revisión técnica de nivel B de la Documentación de Proyectos (Karina la dejó en `doc`, vence el 9-dic). | Comentarios en la tarea antes del 10-dic. |
| Los tres analistas | Estimar en horas o días el esfuerzo por vista de su grupo y su disponibilidad semanal real para vistas (frente a productos e incidencias). | Una tabla por persona, el 10-dic. |
| Ignacio Marín (Analista) | Construir proyectos_internacionales_pa (9-dic) y proyectos_internos_pa (10-dic); pedir el QA DEV cruzado a Belén. | Vistas construidas; QA DEV pedido. |
| Belén Zelada (Analista) | QA DEV de proyectos_nacionales_pa (11-dic) y estimación de su grupo. | QA con el checklist. |
| Karina Oportus (Analista) | Cerrar las respuestas pendientes de Proyectos (columna `institucion_financiadora`, orden de columnas según la spec) antes de que se haga el QA PROD del producto (11-dic). | Spec y tabla alineadas. |
| Patricio Alarcón (Analista QA) | Reportar cada día la cola de QA PROD (cuántos y qué espera) y decir qué QA DEV puede asumir si hace falta. QA DEV de Proyectos el 9-dic. | Mensaje diario corto a Victor. |
| Victor Araneda (Analista Senior) | Preparar la reunión del 11-dic: matriz de dependencias y bloqueos, propuesta de fechas para las 41 vistas, definición de «entregada», plazo y ventanas acordadas con Ingeniería, estimaciones de los analistas. | Documento de 2 páginas para el Coordinador. |
| Victor Araneda (Analista Senior) | Gestionar con Ingeniería un solo lote de depósitos (cursos_dictados_pa el 10-dic; acuerdos, secretos y spinoffs el 11-dic). | Lote acordado y registrado. |
| Vicente Quintero (Coordinador) | Reunión del 11-dic: decidir las 10 mejoras de la sección 3, dar dueño a las 43 vistas sin responsable y fechas a las 41. | Plan recalibrado en ClickUp. |

#### Semana 3 · 14 al 18 dic
| Quién | Qué hace | Entregable |
|---|---|---|
| Victor Araneda (Analista Senior) | Un pedido consolidado a Ingeniería el lunes 14 con todos los pasos a PROD y depósitos de la semana y una actualización diaria. Anticipar al 14-18 lo que se pueda del pico del 21-24. | Pedido del lunes; tabla de lotes. |
| Karina Oportus (Analista) | QA DEV cruzado de las vistas ciencias_2030 que ya están en `qa dev listo` (adelantarlo de la semana del 21); corregir decreto_pa (15-dic). | QA DEV hecho antes del 18-dic. |
| Belén Zelada (Analista) | QA DEV de proyectos_internacionales_pa y proyectos_internos_pa; construir y corregir lo que le toca (contrato_pa, 17-dic). | QA con el checklist. |
| Ignacio Marín (Analista) | Paso a PROD de proyectos_nacionales, internacionales e internos (14, 15 y 16-dic), solo si el producto Proyectos ya está en producción; si no, avisar y proponer la nueva fecha. | Solicitud enviada o aviso con causa. |
| Patricio Alarcón (Analista QA) | QA PROD de decreto_pa (18-dic) y de las vistas de proyectos que entren; avisar con 1 día de anticipación si un paso se atrasa. | QA con el checklist. |

#### Semana 4 · 21 al 23 dic (el 23 hasta mediodía; 24 y 25 libres)
| Quién | Qué hace | Entregable |
|---|---|---|
| Ingeniería de datos | Lote de pasos a PROD el 21-dic y lote de depósitos el 22-dic; el 23-dic (solo hasta el mediodía) queda de contingencia y el 24 y 25 no hay trabajo; calendario confirmado por escrito. | Ventanas acordadas por la semana del 14. |
| Victor Araneda (Analista Senior) | Hacer él el QA PROD de hasta 4 vistas que no solicitó (se avisa el 16-dic cuáles) para aliviar a Patricio, que tiene 10 esa semana. Seguir gestionando los depósitos con Ingeniería. | 4 QA PROD; depósitos en el lote del 23-dic. |
| Los tres analistas | Terminar los pasos críticos el 22-dic; el 23-dic (hasta el mediodía) es solo contingencia y el 24 y 25 no se trabaja. Avisar un día antes cualquier atraso. | Pasos cerrados el 22-dic. |

#### Semana 5 · 28 al 31 dic (el 31 hasta mediodía; 1-ene feriado)
| Quién | Qué hace | Entregable |
|---|---|---|
| Los tres analistas | Cerrar pendientes de las 29 vistas con plan (decreto_acceso_academico_pa, persona_pa, proyectos_divulgacion_pa, estación regional y creación artística) y empezar la fase de las 41 vistas por las que ya tengan causa de bloqueo resuelta. | Vistas del plan actual entregadas. |

#### Semana 6 a 9 · 4 al 29 ene
| Quién | Qué hace | Entregable |
|---|---|---|
| Karina Oportus (Analista) | Dueña de las vistas ciencias_2030 sin plan (13 + grados_ciencia_2030). Reutiliza lo ya hecho en las vistas de Portafolio y en las ocho ciencias_2030 del plan. | Vistas entregadas por oleadas semanales. |
| Belén Zelada (Analista) | Dueña de las vistas SAGA (9), EG (3) y SIPA (2). | Vistas entregadas por oleadas semanales. |
| Ignacio Marín (Analista) | Dueño de las vistas CDDOC (6), Educación (3), Agronomía (2) y de publicaciones_pa y estudiantes. | Vistas entregadas por oleadas semanales. |
| Patricio Alarcón (Analista QA) | QA PROD de todas las oleadas con el checklist; el Senior cubre hasta el 40 % de los QA PROD de cada semana. | Cola diaria visible. |
| Victor Araneda (Analista Senior) | Gestionar los depósitos por lote con Ingeniería (2 por semana), revisar nivel B cada vez que un analista deje una vista o un producto en `doc` o `qa dev`, informar cada lunes el indicador (vistas entregadas sobre 70, por cliente; bloqueadas con causa; pasos vencidos). | Informe semanal al Coordinador. |

### 5.3 Reglas de trabajo

- Nadie hace QA de lo que construyó. El QA DEV es cruzado entre analistas y el QA PROD es de Patricio, con el Senior de respaldo.
- Una vista no pide su paso a PROD hasta que su producto esté en producción. Construir y QA DEV sí pueden avanzar en dev.
- Todo paso atrasado se avisa un día antes, con causa, al Coordinador; no se mueve una fecha sin su OK (lo pidió en el correo).
- Los pasos a PROD y los depósitos se piden a Ingeniería en lotes (2 ventanas por semana, por acordar) y en un solo mensaje consolidado que envía Victor.
- Un máximo de 2 ciclos de corrección por vista; al tercero se escala al Coordinador.
- El estado de la tarea refleja la realidad cada día: es lo que el Coordinador usa para el seguimiento.
- Cada lunes, Victor informa: vistas entregadas sobre 70 (por cliente), vistas con plan, bloqueadas con causa y pasos vencidos.

### 5.4 Riesgos del plan y cómo se manejan

| Riesgo | Qué se hace |
|---|---|
| Con el inicio el 9-dic solo hay 3 días de trabajo (9, 10 y 11) antes de la reunión del Coordinador | Priorizar la matriz de bloqueos (versión 1 el 10-dic), el mensaje a Ingeniería y la propuesta de fechas; lo que no alcance se presenta como pendiente el 11-dic. |
| Ingeniería no puede cumplir 1 a 2 días | Confirmar por escrito el 9 y 10-dic; si es más, mover fechas con el OK del Coordinador el 11-dic. |
| Los productos (Proyectos, Estaciones, Creación artística) no llegan a producción a tiempo | Cerrar primero lo que bloquea sus vistas; no fechar el paso a PROD de la vista hasta tener la fecha del producto. |
| La semana del 21 al 23-dic se atrasa (el 23 solo hasta el mediodía y el 24 y 25 son libres) | Anticipar al 14-18, lotes de depósito el 22-dic y el Senior de respaldo en QA PROD. |
| Las 25 vistas bloqueadas siguen sin causa | Matriz de bloqueos (versión 1 el 10-dic); lo que siga bloqueado el 11-dic queda fuera de la meta del 29-ene y se avisa. |
| Una persona enferma o ausente (Victor, Patricio) | Respaldo nombrado: Belén o Karina en QA PROD de vistas ajenas; Ingeniería con la lista consolidada de depósitos. |
| Retrabajo por cambios en los productos | Anotar el riesgo en cada vista y repetir el QA DEV si el producto cambia. |

### 5.5 Gantt por persona

Las páginas siguientes de este documento traen el Gantt del equipo y el de cada persona (Victor, Ignacio, Karina, Belén y Patricio), del 9 de diciembre al 29 de enero (inicio del plan: miércoles 9 de diciembre; lo anterior va en gris), solo con días hábiles. Cada persona tiene su color y cada tarea de ClickUp su propia fila (paso y vista), con las horas de jornada disponibles por día; verde o color claro con ✓ = cerrada y rojo con ! = vencida, según el estado de ClickUp al 9-dic. Las barras son el trabajo propuesto en este plan. Hitos: inicio el 9-dic, reunión del 11-dic, cierre de pasos críticos el 22-dic y meta del 29-ene. Estado de ClickUp al 9-dic: de las 143 tareas con fecha del plan hay 21 cerradas; 16 de las 20 que ya debían estar hechas (80 %); 4 abiertas y vencidas (Victor 3, Belén 1); Ignacio, Karina y Patricio al día. El Excel `2026-12-03_gantt_por_persona.xlsx` trae lo mismo, una hoja por persona, más la lista de tareas con fecha y su enlace.

## 6. Qué decide cada uno

| Quién | Decisión |
|---|---|
| Coordinador | Las 10 mejoras de la sección 3; dueño de las 43 vistas sin responsable; fechas de las 41 vistas o recorte de la meta; definición de «entregada»; prioridades; comunicación a clientes |
| Ingeniería | Plazo, máximo diario, ventanas en lote y calendario del 21-dic al 2-ene |
| Victor | Checklist de QA, matriz de bloqueos, propuesta de fechas, gestión de lotes y QA PROD de respaldo |
| Analistas | Estimaciones, causas de bloqueo, QA DEV cruzado y vistas de su grupo |
| Patricio | Cola de QA PROD diaria y QA PROD de las vistas del plan |

## 7. Qué no se hizo

No se movió ni comentó nada en ClickUp, no se envió nada al Coordinador y no se asignó ninguna vista: todo lo de esta propuesta queda para tu revisión y para la reunión del 11 de diciembre. Los dueños propuestos para las 41 vistas son una propuesta, no una asignación.
