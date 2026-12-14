# Contraste del Gantt del equipo (12-dic) con nuestro plan y con la capacidad real · 14-dic-2026

Fuentes: `Downloads/2026-12-12_gantt-migracion-dwi.html` (Gantt del equipo), tareas de ClickUp leídas por la daily de hoy (14-dic, 09:18; solo lectura) y `planes/plan_vistas/config.json` (jornada). Cálculo: `herramientas/plan_vistas_capacidad.py`; detalle en `2026-12-14_capacidad_base.xlsx` (y `_ig_extra.xlsx`). No se modificó ClickUp.

## 1. Contraste de fechas y responsables
- **Los 41 pasos con fecha y responsable del Gantt del equipo coinciden al 100 % con ClickUp**, en fecha y en persona (Proyectos, especialidades médicas, decreto_pa, decreto_acceso, centro_anid, patentes, grado_academico, contrato, divulgación, persona_pa, estación regional). Es lo esperado: los ajustes del 12-dic ya están en ClickUp (actualizadas el 12-dic ~19:12). **Nuestro plan ya está acoplado a esos plazos; no hay nada que mover por diferencia.**
- Lote 1 (6 depósitos vencidos, Victor), Ciencia 2030 lote A (QA PROD 14, SFTP 15) y lote B (QA PROD 18, SFTP 21): coinciden con ClickUp.
- **Solo en el Gantt del equipo (fuera de nuestro plan):** Evaluaciones (4 pasos). Está excluido por decisión tuya del 9-dic; sigue vencido en ClickUp (Build 10-dic, Documentación 11-dic, QA DEV 11-dic).
- **Solo en ClickUp (el Gantt solo lo marca como «SFTP fecha»):** pasos posteriores de ciclo 2: divulgación (Paso a PROD 28, QA PROD 29, SFTP 30-dic), persona_pa (QA DEV 28, Paso a PROD 29, QA PROD 30, SFTP 31-dic) y estación regional (Paso a PROD 4-ene, QA PROD 6-ene, SFTP 7-ene). Coinciden con las fechas del Gantt.
- **Faltan fechas** (el Gantt las marca): Patentes (producto) sin fecha de QA DEV, Estaciones sin fecha de QA PROD; Publicación académica: solo Build (Karina, 16-dic) tiene responsable, QA DEV y Documentación quedan «sin responsable».
- **Dos pasos caen en un día libre (24-dic):** SFTP de `contrato_pa` (Victor) y QA DEV de `proyectos_divulgacion_pa` (Karina). El Gantt del equipo los muestra como jueves normal. Propuesta: SFTP de `contrato_pa` el 28-dic y QA DEV de divulgación el 28-dic (o adelantarlos al 23, medio día).

## 2. Capacidad real (supuestos por verificar)
- Hoy lunes: -2 h para todos (queda 5 h). Martes 15 y jueves 17: 4,33 h (ya estaba en la jornada). Ignacio: trabajo extra de ~1 día → sin disponibilidad lunes 14 y martes 15 (9,3 h); escenario alternativo: además -4,2 h el miércoles 16 (~1,5 días).
- Esfuerzo por paso (horas, **supuesto**): construir/corregir 3, QA DEV 1,5, Paso a PROD 0,5, QA PROD 1, SFTP 0,5. Un paso empieza no antes de su fecha de ClickUp ni antes de 1 día hábil después del paso previo de la vista.

## 3. Qué se corre y por qué (primera pasada; la reemplaza la sección 5, con los ajustes de Victor)
| Cadena | Hoy en ClickUp | Con capacidad | Causa |
|---|---|---|---|
| Paso a PROD de las 3 vistas de Proyectos (Ignacio) | lun 14 | **mié 16** | Ignacio fuera lunes y martes |
| QA PROD nacionales / internacionales / internos (Belén) | 15 / 16 / 17 | **17 / 17 / 18** | cascada |
| SFTP nacionales / internacionales / internos (Victor) | 16 / 17 / 18 | **18 / 18 / 21** | cascada |
| QA DEV de Creación artística (producto, Ignacio) | lun 14 | mié 16 | Ignacio fuera |
| QA PROD de `spinoffs_ciencias_2030` (Patricio) y su SFTP | 14 / 15 | 15 / 16 | Patricio queda justo en 5 h el lunes (lote A de 4 + especialidades + Patentes) |
| `contrato_pa`: Corregir, QA DEV, Paso a PROD, SFTP | 17 / 18 / 21 / 24 | 18 / 21 / 22 / **28-dic** | Belén 4,3/4,3 h el jueves 17; el 24 es libre |
| Divulgación: QA DEV → SFTP | 24 → 30 | 28 → 31-dic | el 24 es libre |

Con +0,5 día más de Ignacio (miércoles 16 hasta mediodía) el resultado es el mismo en lo que pasa a depender de él; **si pierde también el miércoles completo, los pasos a PROD de Proyectos pasan al jueves 17** y sus depósitos al 21-dic (todo igual antes del cierre del 22-dic).
Patentes (prioridad y no prioridad) y los demás pasos de Ignacio no se mueven; siguen dependiendo del producto Patentes, que no tiene fecha de QA DEV.

## 4. Recomendación (para decidir, no aplicado)
1. **Hoy:** que **Victor pida los 3 pasos a PROD de Proyectos** a Ingeniería (0,5 h cada uno; Victor tiene ~2 h libres hoy) y evitar así toda la cascada: Belén y Patricio mantienen 15, 16 y 17, y los depósitos quedan 16, 17 y 18. Es la única forma de mantener hoy las fechas del Coordinador sin cargar a Ignacio. Pide su visto bueno y que quede dicho en el comentario de la tarea.
2. Si no, **mover** los pasos de la tabla (sección 3) y avisar al Coordinador: el efecto es de 1 a 3 días hábiles y todo cierra antes del 22-dic.
3. Mover a **28-dic** el SFTP de `contrato_pa` y el QA DEV de divulgación (24-dic es libre).
4. Pedir al Coordinador fecha de QA DEV de **Patentes** y responsable de QA DEV y Documentación de **Publicación académica**.
5. Hoy Patricio queda al 100 % (5 de 5 h): si surge otra tarea, el lote A de Ciencia 2030 se corre.

## 5. Ajustes de Victor (14-dic) y resultado actualizado
Ajustes al modelo: **QA DEV hasta 1 día** (7 h en el peor caso; también 3,5 h como caso medio); **viernes con la jornada oficial, 5,5 h** (Victor descartó aplicar el día completo); **el SFTP es solo la solicitud** (0,25 h; el tiempo real lo pone Ingeniería); **construir según complejidad del producto y si el sistema ya se exploró**: 1 día para divulgación y `persona_pa` (Proyectos y Personas ya explorados), 4 h para corregir `contrato_pa` y `grado_academico_uc_pa` (algo ya construido) y 2 días para el Build de Publicación académica (sistema nuevo). Estas clasificaciones son mías: **verificar con cada analista**.

| Escenario | Pasos que se corren (de 88) | Depósitos más afectados |
|---|---|---|
| QA DEV 1 día + Ignacio fuera lun-mar (peor caso) | 55 | `grado_academico_uc` 23 → **31-dic**; `persona_pa` 31-dic → **5-ene**; `proyectos_divulgacion` 30-dic → **4-ene**; `contrato_pa` 24 → **29-dic**; creación artística 6 → **11-ene**; nacionales 16 → 21, internacionales 17 → 21, internos 18 → 22; patentes 18 y 21 → 22 |
| QA DEV 3,5 h + Ignacio fuera (caso medio) | 40 | `grado_academico_uc` → 28-dic; `persona_pa` → 4-ene; `contrato_pa` → 28-dic; nacionales e internacionales → 18 |
| Peor caso + Victor pide los 3 pasos a PROD de Proyectos | 52 | nacionales solo 1 día (17-dic); el resto igual que el peor caso |
| Caso medio + Victor pide los pasos a PROD | 35 | casi todo 1 día; `grado_academico_uc` y `contrato_pa` → 28-dic, `persona_pa` → 4-ene |

Lectura:
- **El plan del Coordinador no tiene margen**: con esa jornada casi todo se corre al menos 1 día aunque Ignacio estuviera disponible, porque cada paso ya estaba pegado al anterior. Proyectos y patentes se quedan dentro del 22-dic (internos justo el 22); en el peor caso salen del cierre del 22-dic `grado_academico_uc`, `contrato_pa`, `persona_pa`, divulgación y creación artística.
- **Karina y Belén quedan saturadas** buena parte del 15 al 31-dic. **Patricio tiene holgura**: probé que **tome el QA DEV de `patentes_prioridad_pa` y `patentes_no_prioridad_pa`** (15-16-dic, cuando él está libre; hoy son de Karina y Belén). Efecto (peor caso con Victor pidiendo los pasos a PROD): `contrato_pa` 29 → 28-dic, `grado_academico_uc` 31 → 30-dic, divulgación 4-ene → 31-dic, creación artística 11 → 7-ene; `decreto_pa` se corre 1 día. **Mejora parcial, no una solución**: pasar más QA DEV a Patricio (grado_academico, contrato, centro_anid) empeora porque choca con sus QA PROD de fechas fijas (lotes de Ciencia 2030 el 18-dic) y porque un QA DEV de 1 día ocupa su jornada. El modelo es sensible al orden en que reparte las horas: tomarlo como orientación. Los patentes además esperan el producto Patentes, que no tiene fecha de QA DEV.
- Que Victor pida los pasos a PROD de Proyectos sigue siendo útil (nacionales pasa de 3 días de atraso a 1), pero ya no basta por sí solo.
- Detalle por paso: `2026-12-14_capacidad_peor_caso.xlsx`, `_qa_dev_medio.xlsx`, `_peor_caso_victor_pide_P.xlsx`, `_medio_victor_pide_P.xlsx` (los `_base` e `_ig_extra` son la primera pasada).
- Límite del modelo: reparte las horas en orden de fecha y no considera el trabajo de Victor fuera de este plan ni la espera de Ingeniería entre pasos (se asume 1 día hábil).
