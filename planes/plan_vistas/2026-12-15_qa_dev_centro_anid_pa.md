# QA DEV · cubo_centro_anid_pa · 15-dic-2026 (borrador; sin publicar en ClickUp)

Vista `gold_dev.views.cubo_centro_anid_pa` (tarea `86bax32wu`, en `build`; subtarea QA DEV `1k59w4vgh9c`, Belén, vence hoy). Contra el Excel de DWI adjunto (933 filas × 10 columnas), el HTML de tipos y el SQL original. Solo lectura y agregados; el Excel se borró del scratchpad.

**Veredicto propuesto: SÍ, aprobada con comentarios.**

| Criterio | Cumple | % | Comentarios |
|---|---|---|---|
| Nombre de archivo | Si | 100 | `cubo_centro_anid_pa.xlsx` corresponde a la vista |
| Volumetría (≥97.5 %) | Si, con comentarios | 99,2 | 926 de 933 filas del Excel tienen su información exacta en la vista **sin contar `folio`**, que viene 100 % «NULL» en el Excel (933 de 933). La vista tiene 4.300 filas |
| Estructura | Si | 100 | Mismas 10 columnas, nombres y orden |
| Tipos | Si | 100 | DWI: las 10 son `nvarchar`; la vista: las 10 son `STRING` (el reparo del Coordinador del 17-nov, «no pueden existir diferencias de tipos», quedó resuelto) |

## Qué explica el 0,8 % sin pareja (7 filas)
- 1 fila de un rut no numérico en el Excel (el caso «SN-04» de la bitácora): la vista lo filtra por diseño. Ignacio confirmó que en DWI llega igual y el Coordinador pidió seguir con la vista.
- 6 filas con el mismo rut, proyecto y rol pero con otra fecha de término (y 2 de ellas también de inicio): cambios del origen.

## Comentarios de la revisión
1. **El Excel está desactualizado:** `folio` completo en NULL y solo 933 filas (460 ruts y 39 proyectos) frente a 4.300 filas (2.438 ruts, 180 proyectos y 209 folios) en la vista; el HTML de DWI sí trae folios. Los 3.367 de más son participaciones y centros nuevos (por ejemplo, Institutos Milenio de Ciencias Naturales y Exactas, 1.185 filas frente a 131 en el Excel). Para validar `folio` hace falta un Excel actualizado de DWI.
2. **Dos instrumentos nuevos que no existen en DWI:** «Centro de Investigación de Interés Nacional» (768 filas) y «Centro de Investigación Aplicada» (295). Los otros 5 instrumentos del Excel están en la vista con el mismo nombre. Avisar a Portafolio Académico por si filtra por instrumento.
3. **Una fila con `fecha_termino_rol` anterior a `fecha_inicio_rol`** en la vista; no hay nulos en rut, dv, título ni rol.
4. **`base` y `resultado_de_postulacion` son valores fijos** («DINV» y «ADJUDICADO»), como pide el diseño (el SQL de DWI trae un texto provisorio, y el Excel trae «ADJUDICADO»).
5. **La vista de dev lee `gold_dev.academico.centros_anid`** (4.300 filas, actualizada hoy), y en `gold_prod` el producto tiene 4.299 filas, actualizadas el 18-nov. Para el QA PROD: la vista, al pasar a prod, leerá la tabla de prod y habrá 1 fila menos hasta que el producto se actualice.
6. **Tarea madre:** sigue en `build` con `ready_for_pull`; al cerrar el QA DEV debería pasar a `qa dev listo`, como se hizo con las otras vistas.
