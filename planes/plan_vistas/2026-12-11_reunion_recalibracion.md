# Reunión de recalibración · viernes 11-dic-2026, 10:00

Plan de las 70 vistas (migración del Data Warehouse a Databricks). Documento de Victor para llevar a la reunión con el Coordinador. Datos de ClickUp leídos hoy ~09:15 (solo lectura; no se movió ni comentó nada). No se pide una línea base nueva: se propone ajustar fechas solo donde no calzan con el avance. Excel de apoyo: `2026-12-11_recomendacion_de_fechas.xlsx`.

## 1. Dónde estamos (una mirada)
- **138 tareas con fecha** (vistas y los productos que ellas necesitan): **46 cerradas** y **78 % de cumplimiento** de lo que ya debía estar hecho (25 de 32). Adelantadas: 21.
- **2 vencidas:** el depósito en SFTP de `cursos_dictados_pa` (plazo 10-dic) y el Build de Evaluaciones de final de semestre (Belén; ese producto no alimenta vistas).
- **Productos que desbloquean vistas:** **Proyectos y Decretos ya están en `complete`** (QA PROD cerrado ayer). Personas y Contratos siguen en `paso a prod`; Patentes volvió a `build` por un ajuste de la huella; Proyectos de creación artística sigue en `build` (Build vence el 14-12).
- **Bloqueos:** 0 tareas con la etiqueta `bloqueada` (el 09-12 eran 5). 11 vistas en `inconsistencia`; la pregunta sobre `funcionario_cddoc` y `contrato_pa` la está viendo Belén.
- **Avance clave de ayer:** se cerró el «Paso a PROD» de las **8 vistas de ciencias_2030** (entre las 17:54 y las 18:02) y de `especialidades_medicas_pa`.

## 2. Fechas: ya hay 45 distintas de la primera carga
45 de las 138 tareas tienen hoy una fecha distinta a la línea base del 03-12 (43 adelantadas y 2 atrasadas); probablemente las movió el Coordinador (confirmar). Casi todas anticipan la semana del 21 al 24-12 (el 24 y 25 son libres): 10 pasaron del 22 al 17-12, 8 del 23 al 21 y 8 del 24 al 22. Los 2 atrasos son los depósitos de `derechos_autor_pa` y `derechos_obtentor_pa` (del 04 al 11-12). **No se propone otra línea base**: se usa la fecha actual de ClickUp como plan del Coordinador y se recomiendan cambios solo donde el avance no calza.

## 2b. Capacidad real desde el lunes 14-12 (3 restricciones nuevas)
1. **Lunes: se trabaja hasta las 16:00** (reunión de dirección): 7 h.
2. **Martes y jueves: unas 4 h de presentaciones de la dirección:** quedan 4,3 h de trabajo.
3. Miércoles 8,3 h y viernes hasta las 14:30 (5,5 h), sin cambio.
**Semana normal: 29,5 h por persona (antes 38,8 h), un 24 % menos.** Del 14-12 al 29-01: 14-18-dic 29,5 h; **21-23-dic 14,3 h**; 28-31-dic 22,7 h; y 29,5 h cada semana de enero (184,5 h en total). Efecto en el plan: **conviene concentrar los pasos de cada persona en lunes, miércoles y viernes** y dejar martes y jueves para pasos cortos; la semana de Navidad tiene menos de la mitad de una semana normal.

## 3. Recomendaciones de fechas según el avance
Regla: una fecha «no calza» si es anterior al día hábil siguiente al paso anterior o si ya pasó. Se recomienda entonces dejarla con holgura de Ingeniería (1 o 2 días para pasar a producción y para depositar, según el correo del Coordinador). Los 24, 25-12 y 1-ene son libres; el 23 y el 31-12 se trabaja hasta el mediodía. Resultado de revisar los 85 pasos pendientes de 30 vistas: **solo 2 no calzan** y **35 quedan justos** (1 día de margen para Ingeniería).

### 3.1 Cambios necesarios (2)
| Vista | Paso | Fecha actual | Recomendada | Motivo |
|---|---|---|---|---|
| `cubo_cursos_dictados_pa` | Depositar en SFTP (Victor) | 10-dic (vencida) | **lunes 14-dic** | Ya pasó; hoy hay 5 depósitos más y el producto Cursos dictados UC sigue en `qa dev` con las 8 subtareas completas: confirmar con Ingeniería que la vista está en producción. |
| `cubo_contrato_pa` | Depositar en SFTP (Victor) | 24-dic (**día libre**) | **martes 29-dic** | El QA PROD está el 23-dic (medio día): el depósito no puede ser el 24 ni el 25; con 2 días de Ingeniería queda el 29-12. |

### 3.2 Propuesta para repartir la carga previa a Navidad (con la capacidad nueva)
Hoy hay **13 pasos el 21-dic (lunes) y 10 el 22-dic (martes, día de presentaciones)**: 8 QA PROD de Patricio el 21 y 8 depósitos de Victor el 22, justo antes del medio día del 23. Las **8 vistas de ciencias_2030 ya tienen su «Paso a PROD» cerrado** (10-dic), así que su QA PROD puede empezar el lunes 14-12 (2 días hábiles de Ingeniería). Se propone adelantarlas usando lunes, miércoles y viernes y dejando martes y jueves libres de pasos nuevos:

| Vistas ciencias_2030 | QA PROD (Patricio) | Depositar en SFTP |
|---|---|---|
| `patentes_prioridad`, `patentes_no_prioridad`, `centro_anid` | **lunes 14-dic** (hoy 21-dic) | **miércoles 16-dic** (hoy 22-dic) |
| `derechos_autor`, `acuerdos_transferencia`, `spinoffs` | **miércoles 16-dic** | **viernes 18-dic** |
| `derechos_obtentor`, `secretos_comerciales` | **viernes 18-dic** | **lunes 21-dic** |

Con esto el 21-dic queda con 2 depósitos de estas vistas y el 22 con ninguno; Patricio no recibe QA PROD nuevos en martes ni jueves. Los lotes de depósito quedan en tres días fijos (miércoles 16, viernes 18 y lunes 21) para pedirlos a Ingeniería. **Condición:** que Ingeniería confirme que las 8 vistas ya están en producción (si tarda más, esa fecha se corre). Es una propuesta; el Coordinador decide.

**Otros pasos que caen en martes o jueves** (15, 17, 22 y 29-dic y 5-ene) quedan con la capacidad reducida: la revisión pide mirar cuántos pasos de una misma persona caen esos días (hoja «Todas las vistas»). En particular Victor tiene 3 depósitos el jueves 17-12 y 8 el martes 22-12 (que esta propuesta vacía).

### 3.3 Pasos justos (35): lo que hay que acordar
24 depósitos y 11 QA PROD están con exactamente 1 día hábil de margen. No se mueven: sirven si Ingeniería cumple en 1 día. **Pedirle a Ingeniería una confirmación de plazo (1 o 2 días) y las ventanas de entrega del 21 al 23-dic**; si el plazo es 2 días, esos pasos hay que correrlos 1 día (la lista está en la hoja «Todas las vistas», columna *Observación*).

### 3.4 Dependencias de productos
- **Proyectos y Decretos (`complete`):** desbloquean las 5 vistas de proyectos y `decreto_pa` / `decreto_acceso_academico_pa`.
- **Personas** (`paso a prod`, con Gate GOBD y QA PROD en `backlog`): `persona_pa` no debe pedir su paso a producción antes de que el producto esté en producción.
- **Contratos** (`paso a prod`) para `contrato_pa`; **Proyectos de creación artística** (`build`, Build el 14-12) para `proyecto_creacion_artistica_pa`; **Estaciones Regionales** sin tareas en ClickUp para `pa_estacion_regional_pa`.
- **Patentes** (volvió a `build` el 10-dic por la huella): las vistas `patentes_prioridad_pa` y `patentes_no_prioridad_pa` (en `build` de Ignacio) leen la tabla; hay que verificar que el cambio de huella no las afecte antes de pasar a QA.

## 4. Las vistas de los depósitos de hoy (11-dic)
Los 5 depósitos de hoy son de Victor y dependen de que Ingeniería haya pasado antes cada vista a producción:
| Vista | QA PROD |
|---|---|
| `derechos_autor_pa` | cerrado el 04-12 |
| `derechos_obtentor_pa` | cerrado el 04-12 |
| `acuerdos_tranferencia_pa` | cerrado el 04-12 |
| `secretos_comerciales_pa` | cerrado el 10-12 |
| `spinoffs_pa` | cerrado el 10-12 |

Los dos últimos están justos (1 día de margen). A esto se suma el depósito vencido de `cursos_dictados_pa`. **Pregunta a Ingeniería:** ¿están las 6 vistas en producción y se puede depositar hoy?

## 5. Subtareas de las tareas abiertas
Se revisaron las **48 tareas madre abiertas** de los cinco (27 «Vistas DB» y 21 de otras listas). **Solo 2 tienen todas sus subtareas cerradas** y podrían cerrarse: «Acordar con Ingeniería cómo se aplican las reglas de carga en Silver» (Victor, Calidad de Datos; su única subtarea está completada; ojo: hay que decidir si realmente está resuelta) y el «Build» de Proyectos de creación artística de Karina (su subtarea «Desbloquear Build» está en `complete`; el Build sigue en curso hasta el 14-12). **Las 27 «Vistas DB» tienen entre 3 y 10 subtareas abiertas** (13 en `inconsistencia`, 8 en `build`, 5 en `backlog`, `decreto_pa` en `qa dev listo` y `especialidades_medicas_pa` en `paso a prod`).
- **Hay dos esquemas de subtareas en las «Vistas DB»:** 14 madres tienen 5 subtareas genéricas (Corregir en DEV, Validar en DEV, Documentar, Solicitar paso a PROD, Validar en PROD), casi todas en `backlog` sin responsable y con solo «Corregir en DEV» cerrada; otras 13 tienen las subtareas por etapa del plan (Construir/Corregir, QA DEV, Paso a PROD, QA PROD, Depositar en SFTP) con 1 a 3 cerradas; 4 madres tienen ambos.
- **Recomendación:** usar solo el esquema por etapa y cerrar o retirar las 5 subtareas genéricas antiguas de las vistas con plan, para que el estado de la madre refleje la realidad. Verificar con el Coordinador que «entregada» sea un estado cerrado en esas listas.

## 6. Qué se le pide al Coordinador
1. **Confirmar las fechas de ClickUp como el plan vigente** (45 movidas) y quién las movió.
2. **Aprobar los 2 cambios necesarios** (3.1) y la **propuesta de adelantar las 8 vistas de ciencias_2030** (3.2), sujeta a que Ingeniería confirme que ya están en producción.
3. **Fecha de respuesta de Ingeniería** sobre plazo (1 o 2 días) y ventanas del 21 al 23-dic y del 28 al 30-dic; y **tener presente la capacidad nueva** (lunes hasta las 16:00 y 4 h de presentaciones los martes y jueves).
4. **Dueño y fecha** de las vistas sin plan (41 de las 70) o ajustar la meta del 29-ene para las 29 con plan; hoy Proyectos y Decretos desbloqueados dan margen.
5. **Qué significa «entregada»** (QA PROD aprobado, documentación y depósito verificado) y qué hacer con las subtareas genéricas antiguas.
6. Prioridades: Urgente para los productos que desbloquean vistas (Personas, Contratos y Patentes).
7. Responder a Belén sobre `funcionario_cddoc` y `contrato_pa` (el Coordinador preguntó el 10-12; Belén lo está viendo).

## 7. Lo que no se alcanzó a verificar (por confirmar)
- Si las 8 vistas de ciencias_2030 y las 6 de los depósitos de hoy **están realmente en producción** (ClickUp solo dice que el «Paso a PROD» está cerrado).
- Quién movió las 45 fechas (probablemente el Coordinador).
- Las subtareas de las vistas ciencias_2030 cuelgan de madres que no están asignadas a los cinco; no se revisaron.
