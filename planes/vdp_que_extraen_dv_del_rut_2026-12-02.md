# VDP que extraen el dígito verificador (dv) del texto del RUT

2026-12-02 · Interno (no va en el documento de limpieza) · Lectura del código del workspace, sin datos

## 1. Para qué sirve
La regla de RUT de la limpieza (`rut` solo dígitos y `dv` aparte) cambiaría la columna `rut` de Silver. Estos VDP obtienen el `dv` partiendo el texto `NNNNNNNN-D` (por ejemplo `SPLIT(rut,'-')[1]`): si Silver deja de entregar el RUT con guion, **el `dv` queda en `NULL` sin error**. Esta lista es lo que hay que migrar o proteger antes de cambiar la columna.

## 2. Cómo se obtuvo
Lectura de solo el código de las celdas de **142 notebooks** de estas carpetas: `/Workspace/Productos_de_datos/{Build, Productos_Refinados, Vistas, PCD}` y `designer_data/src/Notebook Designer/GOLD` (rama `dev` del repo). Se buscó: `SPLIT(...rut..., '-')[1]`, `element_at(split(...rut...),2)`, `SUBSTRING_INDEX(...rut..., '-', -1)`, `RIGHT/SUBSTR(...rut..., 1)` y `REGEXP_EXTRACT` sobre el RUT. Se descartaron los resultados guardados. Fecha: 2026-12-02.

## 3. Productos que extraen el dv (13)
| # | Producto | Expresión | Dónde está | Nota |
|---|---|---|---|---|
| 1 | Patentes | `SPLIT(rut,'-')[1]` | Productos_Refinados y repo GOLD | Pasó a producción; hay además una copia de ensayo `Build/Patentes_v2` |
| 2 | Sabáticos | `SPLIT(rut,'-')[1]` | Productos_Refinados y repo GOLD | Hay copias: `VDP - Sabáticos`, una copia con fecha (24-11), `Sabáticos - VDP - Antiguo` y, en Build, dos `Sabaticos TEST fechas` |
| 3 | Acuerdos de transferencia | `SPLIT(rut,'-')[1]` | `VDP - Acuerdos Transferencia` y repo GOLD | |
| 4 | Secretos comerciales | `SPLIT(rut,'-')[1]` | `VDP - Secretos Comerciales` y repo GOLD | |
| 5 | Spin-Offs | `SPLIT(rut,'-')[1]` **y** `SUBSTRING_INDEX(rut,'-',-1)` | `VDP - Spin_Offs` y repo GOLD | Usa dos formas en el mismo VDP |
| 6 | Derechos de autor | `SPLIT(p.rut,'-')[1]` | Productos_Refinados y repo GOLD (dos copias: una con espacio inicial en el nombre) | |
| 7 | Derechos de obtentor | `SPLIT(p.rut,'-')[1]` | Productos_Refinados y repo GOLD | |
| 8 | Estadías postdoctorales | `SPLIT(rut,'-')[1]` | Productos_Refinados y repo GOLD | |
| 9 | Estadías de profesor visitante | `SPLIT(u.rut,'-')[1]` | Productos_Refinados y repo GOLD | |
| 10 | Estadías de investigación | `SPLIT(u.rut,'-')[1]` | Productos_Refinados y repo GOLD | |
| 11 | Formaciones académicas | `SPLIT(u.rut,'-')[1]` | Productos_Refinados y repo GOLD | En el repo hay además `gold_formaciones_academicas_TEST` (`SPLIT(u_rut,'-')[1]`) |
| 12 | Eventos académicos | `SPLIT(u.rut,'-')[1]` | Solo en `Build/VDP - Eventos Academicos` | **No estaba en el análisis anterior** (es nuevo) |
| 13 | Decretos | `SPLIT(r.rut_empleado_con_dv,'-')[1]` y `RIGHT(r.rut_empleado_con_dv,1)` | Productos_Refinados y repo GOLD | Lee `rut_empleado_con_dv`, una columna distinta de `rut`: **compatible** mientras Silver siga entregando `rut_empleado_con_dv` |

## 4. Diferencias con el análisis anterior (`planes/impacto_reglas_silver_en_vdp.md`)
- Aquel análisis hablaba de **15** VDP. Hoy el código muestra **13 productos** (30 notebooks si se cuentan copias de dev, del repo, de ensayo y de respaldo).
- **Proyectos** y **Centros ANID** aparecían como «rompe» entonces y **hoy no coinciden con el patrón**: `Proyectos` valida la estructura del RUT con otra lógica y `Centros ANID` no extrae el `dv` partiendo un texto. Pudieron cambiar desde entonces: **verificar** con su responsable si el `dv` de esos dos viene de otro lado.
- **Eventos académicos** es nuevo.

## 5. Lo que esta lista no cubre
- **Vistas y cubos** (`.sql` del repo `sqlassets` y las de `gold_dev.views`): no se revisaron aquí. Las vistas de Centros ANID leen `dv_academico` ya calculado en Gold, sin partir el texto.
- Consumidores que leen `dv_academico` de las tablas Gold: no se revisaron.
- Código que obtenga el `dv` con otras formas no buscadas (por ejemplo, funciones propias o `regexp_replace` a mano).
- Silver: de qué tablas Silver sale la columna `rut` de cada uno no está en esta lista.

## 6. Qué hacer con la lista
Antes de cambiar `rut` en Silver: (1) mantener la columna original mientras estos VDP no migren, o (2) migrarlos a leer `dv` directamente. Esa decisión **no va en el documento a Ingeniería**; queda aquí para cuando se acuerde la transición.
