# QA DEV · cubo_decreto_acceso_academico_pa · 14-dic-2026 (borrador; sin publicar en ClickUp)

Vista `gold_dev.views.cubo_decreto_acceso_academico_pa` (tarea `86bbw4zkq`; subtarea QA DEV `1k59w4vgha3`, Belén, `backlog`). Contra el Excel de DWI adjunto (93.221 filas × 5 columnas), el HTML de tipos y el SQL original de DWI (unión de unidad principal y secundaria de `cubo_decreto_pa`). Solo lectura y agregados; los archivos con RUT se borraron. Réplica local del toolkit de Patricio (`herramientas/qa_vista_dev.py`) más un análisis propio.

**Veredicto propuesto: SÍ, aprobada con comentarios.**

| Criterio | Cumple | % | Comentarios |
|---|---|---|---|
| Nombre de archivo | Si | 100 | `cubo_decreto_acceso_academico_pa.xlsx` corresponde a la vista |
| Volumetría (≥97.5 %) | Si, con comentarios | 98,6 | 91.927 de 93.221 filas del Excel tienen su información exacta en la vista (1.294 sin pareja = 1,4 %). Vista: 95.116 filas (+1.895); sin duplicados exactos en ninguno |
| Estructura | Si | 100 | Mismas 5 columnas (`rut`, `numero_decreto`, `fecha_inicio`, `fecha_fin`, `unidad`), mismos nombres y orden |
| Tipos | Si | 100 | DWI `int, int, date, date, nvarchar(max)` frente a DB `INT, INT, DATE, DATE, STRING` (comprobado a mano: el HTML trae una columna de numeración y el script no lo leyó) |

## Qué explica el 1,4 % (1.294 filas del Excel sin pareja exacta)
- **815 (63 %): mismo rut, decreto y fechas; cambia el nombre de la unidad.** 799 «Campus Villarrica» en DWI y «Sede Villarrica» en la vista; 16 «College UC» en DWI y «College» en la vista (más una unidad secundaria). Es renombre de origen (ya anotado en la tarea: «hay cambios en el nombre que reciben algunas unidades»).
- **370 (29 %): decreto del Excel que no está en la vista**, con el rut presente (repartidos entre 2008 y 2026: 111 de 2025, 103 de 2024, 95 de 2023…). Coincide con lo ya conocido de decretos (casos que no llegan desde Silver o con otra clasificación).
- **86 (7 %): mismo rut y decreto pero con otras fechas** de inicio o término.
- **23 (2 %): 7 ruts del Excel que no están en la vista** (7 de 18.114, 0,04 %).
- En sentido contrario, 3.189 filas de la vista no están en el Excel: 512 con inicio en 2026 (decretos posteriores a la extracción de DWI, 19-oct) y 925 que son la misma llave con otro nombre de unidad.

## Comentarios de la revisión
1. **La cifra de la tarea está desactualizada:** el checklist dice «575 ruts menos en DB (3,2 %)» y la bitácora «95.064 vs 93.221». Hoy faltan **7 ruts (0,04 %)** y la vista tiene 95.116 filas. Conviene actualizar el checklist con estas cifras.
2. **Unidad:** aprobado el renombre «Campus Villarrica» → «Sede Villarrica» y «College UC» → «College» como vocabulario de origen (confirmar con el Coordinador, como se hizo con los vocabularios de Proyectos). Si Portafolio Académico filtra por el nombre antiguo, se rompe.
3. **132 filas con `fecha_fin` anterior a `fecha_inicio`** en la vista (0 en el Excel). Vienen de `gold_prod.academico.decretos`: revisar si es un error del producto o una corrección de la vista. Hay además el marcador `2999-12-31` en ambos (heredado de DWI, igual que `1900-01-01` en Proyectos).
4. **Dependencia de prod:** la vista en `gold_dev` lee `gold_prod.academico.decretos` y no la tabla de dev. Es consistente con la intención (comparar con lo productivo), pero hay que tenerlo presente si el producto Decretos cambia.
5. **Descripción de la tarea:** «Producto Gold de origen» dice `gold_pro.academico.decretos` (falta la «d»); la tarea madre sigue en `build` con el tag `ready_for_pull` aunque «Corregir» está `entregada`; las fechas de la cadena no son coherentes (Corregir vence el 23-12, después del QA DEV del 14-12). Sugerencia: Karina mueve la madre a `qa dev`.
6. **SQL:** el `.sql` de la vista en `gold_dev` tiene una construcción rara (`decreto_acceso_academico_pa ( SELECT … )` sin `AS`) que Databricks acepta; conviene normalizarla antes de pasar la vista a un archivo `.sql` de producción.

## Si se publica
Comentario con las cuatro líneas de checklist («Si», «Si, con comentarios», «Si», «Si») y fila de bitácora `14/12/2026 | QA-DEV | Victor Araneda | Aprobada con comentarios…`; no se cambió ningún estado ni se publicó nada (a la espera de tu OK).
