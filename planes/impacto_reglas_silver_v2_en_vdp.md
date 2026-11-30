# Impacto de la versión 2 de las reglas de carga a Silver en los productos de `gold_dev`

2026-11-30 · Solo lectura (conteos; no se escribió nada ni se ejecutó ningún VDP) · Complementa `planes/impacto_reglas_silver_en_vdp.md` (2026-11-16/17), que ya cubría RUT, códigos, nulos disfrazados, fechas, arreglos, saltos de línea, viñetas, emojis y NFC.

## 1. Respuesta corta
**No se encontró ningún cambio que rompa un VDP, una vista o una tabla `pcd` actual.** Lo que agrega la v2 respecto de la versión analizada el 16-nov es limpieza de caracteres de control `U+0080–U+009F`, saltos `U+0085/2028/2029`, recorte de bordes con tabulación o salto de línea (no solo espacio) y un patrón de mojibake más amplio. Se midió en las **108 tablas `silver_dev`** que leen los VDP de `Build`, `Productos_Refinados` y las vistas (`contexto/INDICE.md`).

| Resultado | Detalle |
|---|---|
| Rompe | Nada |
| Cambia valores | Solo texto de columnas que pasan sin filtrar (nombres, resúmenes, títulos, observaciones) y **6 correos** que hoy no se excluyen en `Estudiantes_Personas` |
| Sin efecto en filtros ni cruces | Todas las columnas usadas como filtro, clave o cruce que tenían hallazgos: 0 filas cambian de resultado (sección 3) |

## 2. Qué se midió
Por tabla y columna de texto, filas con: borde con `\t`, `\n`, `\r`, `\x0B` o `\f`; `U+0080–U+009F`; `U+0085`, `U+2028`, `U+2029`; mojibake extendido (`Ã` + `‘ ’ “ ” • † ‡ ˆ ‰ Š Œ Ž Ÿ ™`). Las tablas grandes se midieron completas (por ejemplo, 19,5 millones de filas en `activity_instance_field_values`). Dos tablas están vacías (`curric_continuidad_traspaso`, `decrees_dn_current`); el resto se midió sin error.

Columnas con hallazgos, por VDP que las lee (solo conteos):
- **Texto que pasa sin filtrar (el valor cambia, nada más):** `Proyectos` y `Centros ANID` (títulos, resúmenes, palabras clave; hasta 445 filas con `U+0080–U+009F`), `Estudiantes_Personas` y `master_data` (nombres: 7 a 11 filas), sabáticos y estadías (`value`: 2.556 filas con control `U+0080–U+009F` y 70 con borde de 19,5 millones), `Patentes` y los 3 cubos de patentes (1 título), `Decretos` (`solicitud_descripcion_rechazo`: 86 con borde).
- **Columnas usadas en filtro, clave o cruce:** se midieron una por una (sección 3).

## 3. Filtros y cruces probados con conteos
| Columna (VDP que la usa) | Uso | Filas con borde | Efecto tras limpiar |
|---|---|---:|---|
| `spriden_change_ind` (6 VDP) | `WHERE … IS NULL` | 1 | Ninguno: el valor tiene contenido, no queda `NULL`; 0 `pidm` con más de un vigente, igual que hoy |
| `gtvsdax_external_code` (`Periodos Academicos`, `master_data`) | `JOIN stvterm_code = …` | 3 | Ninguno: las 3 filas no cruzan hoy ni después |
| `govsdav_value_as_char` (`Planes de Estudios`, `Programas Academicos`, `master_data`, `estudiantes.general`) | `IN ('N','S')`, `id_carrera`, `cod_carrera` | 17 | Ninguno: 0 pasan el filtro hoy y 0 después |
| `gorsdav_value` (`Graduaciones`, `Cursos Dictados UC`, `formaciones academicas`) | `DISTINCT` y `PARTITION BY` | 17 | Ninguno: 0 colisiones con otra fila ya limpia |
| `codigo_proyecto` de `postulaciones` (`Proyectos`) | cruce con `adjudicados.id` | 232 | Ninguno: 0 cruzan hoy y 0 después |
| `goremal_email_address` (`Estudiantes_Personas`) | `NOT LIKE '%@uc.cl'` | 82 | **6 correos cambian**: de 81 "no UC" hoy a 75 tras limpiar. Es una corrección (la misma que ya se había identificado con los 42 con espacio) |

## 3b. Ampliación: vistas de `gold_dev.views` y tablas `gold_dev.pcd` (2026-11-30, tarde)
Fuentes: definición de las 119 vistas de `gold_dev.views` y `gold_dev.pcd` (`information_schema.views`) más el linaje de Unity Catalog (`system.access.table_lineage`, 758 relaciones) hacia `gold_dev.pcd.*` y `gold_dev.views.*`. Resultaron **62 tablas `silver_dev`**; 30 ya estaban en la sección 2 y se midieron las **32 restantes**, con las mismas 4 condiciones.
- **26 de las 32 no tienen hallazgos.** Las 6 con hallazgos (`admision.pers_admis`, `admision.pers_admis_otros_anteced`, `admision.pers_direccion_admis`, `histacademico.institucion_investig`, `histacademico.otro_dato_ha`, `uc_banner.pers_direccion`) alimentan solo `pcd.fact_persona` y `pcd.fact_grado_academico`.
- **Qué cambia:** texto de nombres, calles, villas, teléfonos, direcciones de internet y áreas de investigación (de 1 a 169 filas por columna, en tablas de 160.000 a 820.000 filas). Es limpieza de bordes y 9 filas de nombres con `U+0080–U+009F`.
- **Cruce probado:** `uc_banner.pers_direccion.cod_pais` (5 filas con borde) contra `uc_banner.pais.cod_pais`: 0 cruzan hoy y 0 después. Sin efecto.
- **Las vistas** de `gold_dev.views` no leen directamente tablas con hallazgos distintas de patentes (1 título); el resto lee `gold_dev` (que no cambia con las reglas de silver) o tablas sin hallazgos.
- **Una vista lee de producción:** una de las 119 referencia `silver_prod.buk.employees`. No se leyó ese catálogo (regla de oro: otro `_prod` pide permiso); queda como dato a revisar con 1.9 ("producción no lee de desarrollo", aquí es desarrollo que lee de producción).
- **Límite:** el linaje de Unity Catalog puede estar incompleto (1.12.8); los VDP de PCD se midieron por sus tablas fuente, no ejecutándolos.

## 4. Lo que no cubre esta verificación
- **No se re-ejecutó ningún VDP** con las reglas aplicadas: es análisis estático más conteos sobre silver.
- **Vistas y PCD:** cubiertos en la sección 3b por definición de vistas y linaje; el linaje puede estar incompleto y no se ejecutó ningún VDP.
- **Valores de `activity_instance_field_values.value`** que se convierten a fecha o número: no se midió cuántos de los 2.556 con control `U+0080–U+009F` hoy fallan al convertir y pasarían a convertir (sería una mejora, no una rotura).
- **Consumidores fuera de Databricks** (clientes `pa`, `saga`, `sipa`) y `gold_prod`.
- Las verificaciones del 16 y 17-nov siguen vigentes para RUT (15 VDP con `SPLIT`), códigos y nulos disfrazados; la v2 mantiene esas reglas con la transición de 1.9.1.

## 5. Recomendaciones
1. Mantener la transición del RUT (`rut_numero` y `dv` junto a la original): sigue siendo lo único que rompe en silencio si se retira la original.
2. Avisar a Estudiantes de los 6 correos que dejan de contarse como no UC.
3. Revisar la vista que lee `silver_prod.buk.employees` (con permiso para mirar ese catálogo) y la lectura de `silver_dev` desde `gold_prod.views.vista_prueba_notificaciones`.
