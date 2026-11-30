# Pauta: reunión con Vicente Quintero

2026-11-30 · 14:30 · Victor Araneda · Dos temas: origen del reporte de decretos y tags con sus niveles

## Qué quiero que salga de la reunión
- Saber **de dónde y cuándo** se extrae el reporte de decretos, para cerrar las 459 solicitudes que están solo en silver.
- Tener **nombre oficial y valores permitidos** para los tags de documentación, y quién los aprueba.

## 1. Origen del reporte de decretos (sugiero 15 minutos)
**Lo que ya sé.** Comparé el reporte (95.603 solicitudes, última solicitud del 25-09) con `silver_prod.decretos.decrees_requests`. Silver es casi igual, pero 240 solicitudes del reporte no llegan a silver (215 de ellas, Rectificaciones firmadas), 283 tienen otro RUT en silver y 2.724 figuran Firmadas en el reporte y Aprobado Nivel III en silver. Silver tiene además 459 solicitudes que el reporte no trae. Detalle en `planes/decretos_planteamiento_y_pauta_ingenieria.md`.

**Lo que no sé y le pregunto a él.**
1. ¿De qué sistema o consulta sale el reporte, y es el mismo origen que alimenta el endpoint que lee la ingesta?
2. ¿En qué fecha se extrajo? Si es el 25-09, las 459 solicitudes de silver (creadas en octubre y noviembre) son posteriores y se cierra el punto; las 271 filas Firmadas o Aprobado Nivel III hay que mirarlas igual.
3. ¿Las 258 Rectificaciones del reporte deberían estar en el endpoint? ¿Hay otra vía para obtenerlas?
4. ¿Cómo se asigna la persona a la solicitud cuando hay más de una? (cinco RUT concentran cientos de filas en silver)
5. ¿Quién del área de origen puede responder lo que él no sepa? (también quiero hablar con Benja)

**Acuerdo que busco:** una fecha de extracción, la fuente del reporte y un responsable para volver a correr la comparación con un reporte nuevo.
**Cuidado:** si se comparten listas de casos, solo números de solicitud; no RUT, nombres ni correos.

## 2. Tags y niveles institucionales (sugiero 20 minutos)
**Contexto.** Documentar las tablas en Unity Catalog usa tags de vocabulario controlado. Hoy son tags libres: el catálogo acepta cualquier valor y solo mi script valida los vocabularios. Hay dos nombres distintos para lo mismo y una lista de estándares sin confirmar (`metodologia/estandares.md`, 16 entradas, todas «por confirmar»).

| # | Qué hay que definir | Mi propuesta |
|---|---|---|
| 1 | Nombre oficial de los tags de responsable | `data_steward_producto` y `data_steward_origen` (los del sincronizador de ClickUp); el manual dice `steward_producto` y `steward_origen` y ya están aplicados en `estaciones_regionales`. Se unifica uno solo y se corrige el otro |
| 2 | Niveles de `clasificacion_producto` (tabla) | `publico`, `interno`, `confidencial` |
| 3 | Niveles de `sensibilidad_dato` (columna) | `normal`, `personal`, `sensible`. Es una dimensión distinta de la anterior: no se cruzan |
| 4 | `origen_descripcion` | `especificacion`, `generada_por_ia`, `curada_manualmente`; `Generada por IA` solo para Silver y Bronze |
| 5 | `dominio` y `subdominio` | `dominio` ya existe; `subdominio` está sin definir (hoy su ausencia es solo una advertencia). ¿Quién lo define y con qué vocabulario? |
| 6 | Tags de protección de datos (`pii_clase`, `finalidad`, `base_licitud`) | ¿Conviven con los del manual o se reemplazan? Definir su alcance (Ley 21.719) |
| 7 | **Governed tags** | ¿Se crean con los valores permitidos para que el catálogo valide, y no solo mi script? Quién tiene permiso para crearlos |
| 8 | Quién aprueba los niveles y los cambios | Hoy un cambio que toca clasificación o vocabulario vuelve a Spec Gold y pide re-aprobación (E-13) |

**Para llevar impreso o abierto:** `planes/pendientes_e_incongruencias.md` (P-17 y P-34) y `metodologia/estandares.md`.

**Acuerdo que busco:** nombres y valores cerrados para los puntos 1 a 4, un responsable para los puntos 5 a 7 y una fecha para confirmar los 16 estándares.

## 3. Cierre (5 minutos)
Quién hace qué y para cuándo, y cómo me avisan. Yo anoto los acuerdos en la bitácora y en la tarea de ClickUp que corresponda.
