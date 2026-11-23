# Impacto de las reglas de carga a Silver en los VDP actuales (Build y Productos_Refinados)

Fecha: 2026-11-16 · Solo lectura (no se escribió nada en Databricks; no se ejecutó ningún VDP).
Reglas evaluadas: `auditoria_airtable/reglas_carga_silver_airtable.md` (capítulo 1 + Airtable).

## 1. Respuesta corta
**Sí: dos reglas, tal como están escritas, romperían o cambiarían VDP actuales; el resto no.**

| Regla | Efecto en los VDP | Gravedad |
|---|---|---|
| **R10 — RUT: `rut` solo dígitos y `dv` en columna aparte** | **15 VDP** obtienen el `dv` partiendo un texto `NNNNNNNN-D` con `SPLIT(rut,'-')[1]` (o `SUBSTRING_INDEX`). Si silver reemplaza esa columna, **`dv_academico` queda en `NULL` sin error** | **Rompe (silencioso)** |
| **1.6.2 — Códigos como `STRING`** | Con la regla **original** cambiaba tipo y valor en `master_data`, `Planes de Estudios`, `Notas`, `Estudiantes_Personas` y convertía `pidm` a `STRING`. **Revisada** (ceros de relleno → numérica; umbral para valores raros; códigos de carrera como texto, que ya lo son): solo cambian los códigos con letras (`Notas`, `Estudiantes_Personas`, `Transferencias Externas`) | Cambia valores (solo códigos con letras) |
| Nulos disfrazados → `NULL` (1.5) | `value IS NOT NULL` en 4 VDP de Portafolio excluiría 9.345 valores; `COALESCE(instrumento,'')` en `Proyectos` cambia 31 filas; 42 correos | Cambia resultados (leve) |
| Fechas como `DATE`, arreglos como JSON, saltos de línea, viñetas, emojis, NFC, `stg_*` | Sin impacto detectado (sección 4) | — |

## 2. Qué se revisó
- **40 VDP** exportados hoy (17 en `Build`, 23 en `Productos_Refinados`), solo el encabezado YAML/SQL de cada nodo.
- **111 tablas silver** que esos VDP leen y **1.601 referencias** a columnas (884 columnas distintas).
- Por cada columna referenciada se midió en `silver_dev` (solo conteos): vacíos, nulos disfrazados, espacios, saltos de línea, caracteres extraños, forma de fecha, forma de arreglo y, si el tipo es numérico, cuántos valores de bronze traen letras o ceros iniciales.
- En el código de cada VDP se buscó cómo se usa la columna (`COALESCE`, `''`, literales, `TRY_CAST`, funciones de fecha, comparaciones numéricas, partes del RUT).
- **Límite:** es análisis estático más mediciones; no se re-ejecutó ningún VDP con las reglas aplicadas. Las referencias a columnas se detectan por nombre dentro de las tablas que lee cada VDP (puede haber algún falso positivo).

## 3. Lo que rompe o cambia

### 3.1 RUT (R10): 15 VDP derivan el `dv` del texto con guion — rompe en silencio
Código típico (se repite en 15 VDP): `CAST(REPLACE(SPLIT(rut, '-')[0], '.', '') AS BIGINT) AS rut_academico` y `LOWER(SPLIT(rut, '-')[1]) AS dv_academico`.
Hoy las fuentes silver guardan el RUT junto con el DV:

| Columna silver | No nulos | Formato hoy |
|---|---:|---|
| `dtd__patentes.personas.rut` | 19.442 | `NNNNNNNN-D` (19.199) |
| `dtd__licencias.personas.rut`, `dtd__proyectos.personas.rut`, `dtd__spinoff.personas.rut` | 10.930 c/u | `NNNNNNNN-D` (10.870) |
| `portafolio.users.rut` | 32.179 | con puntos y guion (32.177) |
| `dinv__subnac__gestion.roles.pa_rut`, `…postulaciones_proyectos.pa_rut_from_roles` | 38.124 y 15.086 | arreglo JSON de `NNNNNNNN-D` |
| `dtd__proyectos.investigadores_por_proyecto.rut_investigador_uc`, `rcer.roles_rcer.rut_rol` | 2.191 y 127 | `NNNNNNNN-D` |

Si silver adopta R10 y **elimina** la columna combinada, `SPLIT(rut,'-')[1]` devuelve `NULL` en todas esas filas: **`dv_academico` queda vacío en las tablas `academico.*` correspondientes** (`patentes`, `derechos_autor`, `derechos_obtentor`, `secretos_comerciales`, `spin_offs`, `proyectos`, `estadias_*`, `sabaticos`, `formaciones_academicas`, `acuerdos_transferencia`, `centros_anid`). `rut_academico` seguiría bien.
VDP afectados: `Proyectos`, `Sabaticos TEST fechas`, `Sabaticos TEST fechas huella ampliada`, `Acuerdos Transferencia - VDP`, `Centros ANID - VDP`, `Derechos de obtentor`, `Derechos_autor`, `Estadias_profesor_visitante`, `Estadías Postdoctorales - VDP`, `Patentes - VDP`, `Secretos Comerciales - VDP`, `Spin-Offs - VDP`, `VDP - Sabáticos`, `estadias_investigacion`, `formaciones academicas`.
`Decretos` es compatible: ya lee `rut_empleado` (dígitos) y `rut_empleado_con_dv`.
**Otro caso de BUK:** `employee_rut` es `INT` en silver y bronze trae letras (`K`) en 12.108, 10.624 y 2.580 filas de `employees_job`, `employees` y `current_job`: hoy esos RUT quedan `NULL` en silver; `contratos`, `personas` y `ref_personas` los leen.

### 3.2 Códigos como `STRING` (1.6.2): corregida el 2026-11-16
**Con la regla original** («cualquier letra o cero inicial → `STRING`») cambiaban de tipo y valor `master_data` (`ID_PROGRAMA`, `ID_UNIDAD_ACADEMICA`), `Planes de Estudios`, `Graduaciones`, `Estado Academico` y `Planes Periodicos`,
y `pidm` pasaba a `STRING` en todo Saturn (10 valores no numéricos de 515.663 en `spriden`).
**Corrección aplicada al documento de reglas** (revisadas las 41 columnas con ceros y sin letras):
- Los ceros iniciales son **relleno de ancho fijo** (37 sin colisiones; 4 mezclan `1`, `01`, `001` para el mismo número) y en `gold_dev.estudiante` los identificadores equivalentes ya son `INT`. **37 columnas quedan numéricas** (campus, facultad, grado, período).
- **Excepción decidida el 2026-11-17:** los **códigos de carrera** (`id_carrera` y `cod_carrera`; en silver `stvdres_code` y los valores de `govsdav`) y `numero_curso` son `STRING` con su cero. **No cambia ningún VDP:** el código de carrera llega por `govsdav` (`govsdav_pk_parenttab`, `govsdav_value_as_char`), que ya es `STRING` en silver; `Programas Academicos` lo publica como `id_carrera` y `master_data` publica `ID_CARRERA` con `TRY_CAST(… AS INT)` y `COD_CARRERA` como texto. Ningún VDP lee `stvdres_code` directamente. Las columnas de programa (`sorlcur_program`, `shrdgmr_program`, `smrprle_program`…) **no** son códigos de carrera y quedan numéricas.
- Umbral: los valores no numéricos ≤ 0,01 % (o ≤ 5) van a cuarentena y la columna sigue numérica (`pidm`, `cod_pers`, `smrprle_program`...).
- Además pasan a `STRING` los códigos con letras (14 columnas). Efecto en VDP:
  - **`Notas`:** `sfrstcr_grde_code` (DOUBLE hoy, 451.360 notas con letra en `NULL`) llega como texto: `calificacion` gana valores.
  - **`Estudiantes_Personas`:** `sprtele_phone_number` (100% `NULL` en silver hoy, 990.836 teléfonos) y `spraddr_street_line3` (172.058 perdidos) se recuperan.
  - **`Transferencias Externas`:** `shrtrce_crse_numb` a `STRING`; el parche `TRY_CAST(... AS INT) = ...` debe volver al cruce exacto por texto (unas 331.450 filas en vez de 255.253).
  - **`Secciones`:** lee `shrtckn_ptrm_code` (790.581 valores con letra hoy en `NULL`); verificar si lo usa para filtrar.
  - **`Planes de Estudios` y `master_data`:** `sorlcur_admt_code` (8.297 con letra) se convierte con `TRY_CAST(... AS INT)` en el VDP, así que el resultado no cambia.
- Detalle por columna: `auditoria_airtable/columnas_codigo_propuesta.csv`.

### 3.3 Nulos disfrazados → `NULL` (1.5): cambia resultados de forma leve
| VDP | Dónde | Efecto |
|---|---|---|
| `VDP - Sabáticos`, `Estadías Postdoctorales`, `Sabaticos TEST fechas` y `Sabaticos TEST fechas huella ampliada` | `AND aifv.value IS NOT NULL` y `AND c.value IS NOT NULL` sobre `portafolio.activity_instance_field_values.value` y `choices.value` | 9.206 valores tipo `null`/`N/A` y 139 vacíos (de 7.773.037) hoy pasan el filtro; con la regla quedan fuera. Cambia qué respuestas llegan a los sabáticos |
| `Proyectos` | `COALESCE(instrumento, '')` sobre `dtd__proyectos.adjudicados.instrumento` | 31 valores tipo `N/A` pasan a `''` |
| `Estudiantes_Personas` | `lower(goremal_email_address) NOT LIKE '%@uc.cl'` | 42 correos `@uc.cl` con espacio sobrante hoy no se excluyen (cuentan como no UC); con `TRIM` se excluyen (corrección) |

## 4. Lo que se verificó y no rompe
- **Fechas como `DATE`:** 65 combinaciones VDP-columna con forma de fecha (29 con alguna función de fecha en el código); **todas** usan `TRY_CAST(x AS DATE)`; 0 usos de `substr`, `to_date` con formato ni comparaciones de texto. `TRY_CAST(DATE AS DATE)` funciona igual. Todas las fechas son ISO (`yyyy-MM-dd`).
- **Arreglos como JSON:** los VDP ya usan `FROM_JSON(…, 'ARRAY<STRING>')` (25 VDP usan funciones de arreglo) y en las tablas silver finales hay 0 JSON inválidos. En las 4 columnas con mezcla JSON/texto plano solo 1 a 146 valores empiezan con `[` (p. ej. un título de proyecto). **Precaución:** la regla de arreglos debe aplicarse solo a columnas listadas, no a cualquier texto que empiece con `[`.
- **Saltos de línea (aplanar):** ningún VDP usa `\n`, `CHR(10)` ni `SPLIT` por salto de línea sobre columnas silver (los 8 aciertos del buscador son cadenas de código Python o fin de línea del YAML).
- **Comparaciones con literales y espacios (`TRIM`, doble espacio):** de 9 filtros por literal medidos (`gorsdav_value = 'AYU1'`, `gorsdav_table_name = 'STVMAJR'`, `govsdav_value_as_char IN ('N','S')`, `choices.value IN (…)`, etc.) **8 no cambian ninguna fila**; el noveno es el de los 42 correos.
- **Tablas de paso y de prueba (`stg_*`, `*_test`):** ningún VDP las lee, así que sacarlas del esquema final no rompe nada.
- **Emojis, viñetas, caracteres de uso privado, NFC:** ningún VDP procesa esos caracteres; solo cambia el texto de las columnas largas.
- **Nombres de columna en minúscula:** Spark no distingue mayúsculas; los VDP que escriben `SORLCUR_PROGRAM` siguen funcionando.

## 5. Recomendaciones
1. **RUT:** que silver conserve la columna combinada (`rut` con `NNNNNNNN-D`) hasta migrar los 15 VDP, o publicar `rut` y `dv` **además** de ella. Migrar cada VDP a leer `dv` directamente (cambio chico: reemplazar el `SPLIT(…)[1]`). No eliminar la columna original en el mismo paso.
2. **Códigos como `STRING`:** ya corregida la regla 1.6.2 (umbral, ceros de relleno → numérica, `id_carrera`/`cod_carrera` y `numero_curso` como texto, lista explícita de 82 columnas). Falta que Ingeniería la aplique y que `Notas`, `Estudiantes_Personas`, `Secciones` y `Transferencias Externas` se ajusten a los códigos con letras.
3. **Nulos disfrazados:** confirmar con el equipo de Portafolio si los 9.345 valores de `value` que hoy pasan el filtro deben seguir contando. Es un cambio de resultado, no un error.
4. **Orden sugerido:** (a) Ingeniería publica las columnas nuevas de silver sin quitar las antiguas; (b) se migran los VDP y se validan con `contraste-tablas`; (c) recién después se retiran las columnas antiguas.
5. **Pendiente de medir:** el efecto sobre las **vistas** (`gold_dev.views`), que no entraron en este análisis, y sobre los consumidores de `gold_dev.academico` que usan `dv_academico`.

## 6. Veredicto por VDP
| VDP | Veredicto | Detalle |
|---|---|---|
| Build/Estado Academico - VDP | Sin impacto detectado (regla revisada) | `sorlcur_program` queda numérico (el cero es relleno de ancho 6) |
| Build/Estudiantes - Cursos - VDP | Sin impacto detectado | Códigos a STRING: `scbcrse_coll_code`, `stvcoll_code` (con `CAST` explícito o solo como clave; verificar) |
| Build/Estudiantes en Intercambio - VDP | Sin impacto detectado | — |
| Build/Estudiantes_Personas - VDP | Cambia tipos o valores | Tipos: `sprtele_phone_number` (100% NULL en silver hoy) y `spraddr_street_line3` (172.058 perdidos) se recuperan: cambian los datos de `personas`; Texto: 42 correos con espacio que hoy no se excluyen |
| Build/Graduaciones - VDP | Sin impacto detectado (regla revisada) | `sorlcur_program` queda numérico (el cero es relleno de ancho 6) |
| Build/Notas - VDP | Cambia tipos o valores | Tipos: `sfrstcr_grde_code` (DOUBLE hoy, 451.360 notas con letra en NULL) llegaría como texto: `calificacion` gana valores |
| Build/Periodos Academicos - VDP | Cambia resultados (leve) | Códigos a STRING: `stvterm_code` (con `CAST` explícito o solo como clave; verificar); Nulos: `gtvsdax_external_code` (filtro/`COALESCE` cambia de resultado) |
| Build/Planes Periodicos - VDP | Sin impacto detectado (regla revisada) | `sorlcur_program` queda numérico (el cero es relleno de ancho 6) |
| Build/Planes de Estudios - VDP | Sin impacto detectado (regla revisada) | `sorlcur_program` queda numérico (el cero es relleno de ancho 6) |
| Build/Programas Academicos - VDP | Sin impacto detectado (regla revisada) | `smrprle_program`, campus, facultad y grado siguen numéricos; `id_carrera` ya viene como texto de `govsdav` |
| Build/Proyectos | **ROMPE** (silencioso) | RUT: `dv` sale de `SPLIT(rut,'-')[1]`; Nulos: `instrumento` (filtro/`COALESCE` cambia de resultado) |
| Build/Sabaticos TEST fechas | **ROMPE** (silencioso) | RUT: `dv` sale de `SPLIT(rut,'-')[1]`; Nulos: `value` (filtro/`COALESCE` cambia de resultado) |
| Build/Sabaticos TEST fechas huella ampliada | **ROMPE** (silencioso) | RUT: `dv` sale de `SPLIT(rut,'-')[1]`; Nulos: `value` (filtro/`COALESCE` cambia de resultado) |
| Build/Secciones - VDP | Sin impacto detectado | Códigos a STRING: `shrtckn_coll_code`, `shrtckn_ptrm_code`, `shrtckn_seq_numb`, `ssbsect_camp_code` (con `CAST` explícito o solo como clave; verificar) |
| Build/Transferencias Externas - VDP | Cambia tipos o valores | Tipos: `shrtrce_crse_numb` pasa a STRING: el parche actual `TRY_CAST(... AS INT) = ...` debe volver al cruce por texto (+75.000 filas) |
| Build/estaciones_regionales | Sin impacto detectado | — |
| Build/ref_personas | Sin impacto detectado | — |
| Productos_Refinados/(Clone) Cursos Dictados UC | Sin impacto detectado | — |
| Productos_Refinados/Acuerdos Transferencia - VDP | **ROMPE** (silencioso) | RUT: `dv` sale de `SPLIT(rut,'-')[1]` |
| Productos_Refinados/Centros ANID - VDP | **ROMPE** (silencioso) | RUT: `dv` sale de `SPLIT(rut,'-')[1]` |
| Productos_Refinados/Cursos Dictados UC | Sin impacto detectado | Códigos a STRING: `scbcrse_coll_code`, `ssbsect_seq_numb`, `stvcoll_code` (con `CAST` explícito o solo como clave; verificar) |
| Productos_Refinados/Decretos | Sin impacto detectado | RUT: ya trae `rut_empleado` (dígitos) y `rut_empleado_con_dv`; compatible |
| Productos_Refinados/Derechos de obtentor | **ROMPE** (silencioso) | RUT: `dv` sale de `SPLIT(rut,'-')[1]` |
| Productos_Refinados/Derechos_autor | **ROMPE** (silencioso) | RUT: `dv` sale de `SPLIT(rut,'-')[1]` |
| Productos_Refinados/Estadias_profesor_visitante | **ROMPE** (silencioso) | RUT: `dv` sale de `SPLIT(rut,'-')[1]` |
| Productos_Refinados/Estadías Postdoctorales - VDP | **ROMPE** (silencioso) | RUT: `dv` sale de `SPLIT(rut,'-')[1]`; Nulos: `value` (filtro/`COALESCE` cambia de resultado) |
| Productos_Refinados/Gold- estudiantes.secciones_registradas | Sin impacto detectado | — |
| Productos_Refinados/Patentes - VDP | **ROMPE** (silencioso) | RUT: `dv` sale de `SPLIT(rut,'-')[1]` |
| Productos_Refinados/Ref_Pais - VDP | Sin impacto detectado | — |
| Productos_Refinados/Secretos Comerciales - VDP | **ROMPE** (silencioso) | RUT: `dv` sale de `SPLIT(rut,'-')[1]` |
| Productos_Refinados/Spin-Offs - VDP | **ROMPE** (silencioso) | RUT: `dv` sale de `SPLIT(rut,'-')[1]` |
| Productos_Refinados/VDP - Centros ANID | Sin impacto detectado | — |
| Productos_Refinados/VDP - Sabáticos | **ROMPE** (silencioso) | RUT: `dv` sale de `SPLIT(rut,'-')[1]`; Nulos: `value` (filtro/`COALESCE` cambia de resultado) |
| Productos_Refinados/contratos | Sin impacto detectado | — |
| Productos_Refinados/estadias_investigacion | **ROMPE** (silencioso) | RUT: `dv` sale de `SPLIT(rut,'-')[1]` |
| Productos_Refinados/estudiantes.general | Sin impacto detectado | — |
| Productos_Refinados/formaciones academicas | **ROMPE** (silencioso) | RUT: `dv` sale de `SPLIT(rut,'-')[1]`; Códigos de programa, grado y facultad (`shrdgmr_program`, `smrprle_program`, `shrdgmr_degc_code`…) siguen numéricos |
| Productos_Refinados/master_data | Sin impacto detectado (regla revisada) | `sorlcur_program` y `sorlcur_coll_code` quedan numéricos; `ID_CARRERA` (`TRY_CAST`) y `COD_CARRERA` (texto) salen de `govsdav`, ya `STRING` |
| Productos_Refinados/personas | Sin impacto detectado | — |
| Productos_Refinados/transferencias_internas | Sin impacto detectado | Códigos a STRING: `shrtckn_seq_numb` (con `CAST` explícito o solo como clave; verificar) |

Veredicto: **ROMPE** = el resultado queda con valores vacíos sin error; **Cambia tipos o valores** = la salida cambia de tipo o de contenido; **Cambia resultados (leve)** = cambia un filtro o un reemplazo en pocas filas; **Sin impacto detectado** = no se encontró uso de columnas afectadas.

## 7. Verificación con datos de las definiciones revisadas (2026-11-17)
Solo lectura: se ejecutó, con los valores reales de bronze (que es como llegarían con el tipo nuevo), cada expresión de los VDP que depende de una columna cuyo tipo cambia. **Resultado: ninguna consulta falla**; cambian 3 tipos de salida y 3 conjuntos de valores, todos identificados.

| VDP | Columna (silver) | Qué pasa con el tipo nuevo | Resultado de la prueba | Qué hace falta |
|---|---|---|---|---|
| `Estudiantes_Personas` | `spraddr_stat_code` (INT → STRING) | El `JOIN … ON spraddr_stat_code = stvstat_code` compara texto con entero | **Sin error**: 777.122 filas, igual que hoy | Nada |
| `Secciones` | `shrtckn_ptrm_code` (INT → STRING) | `CASE … = '1' → 1 … = 'nr' → 0` sobre `descartable` | **Sin cambio**: 3.018.433 filas con `1`; los 790.581 `NR` siguen en `NULL`, porque el `CASE` compara con `'nr'` en minúscula y no coincide ni hoy ni después | Nada por las reglas. Defecto previo: usar `upper(…) = 'NR'` haría que esas filas den `0` |
| `Notas` y `secciones_registradas` | `sfrstcr_grde_code` (DOUBLE → STRING) | `calificacion` (ya `STRING`) gana 451.360 notas con letra: `A` 298.244, `R` 98.359, `P` 37.924, `D` 10.434, `I` 6.399 | **Sin error.** `secciones_registradas` las une con `LEFT JOIN` a una tabla que ya tiene `D, A, R, P, I, C`: no cambia el volumen; `id_calificacion` deja de ser `NULL` en esas filas (hoy 469.733 sin calificación en dev y 468.013 en prod). `general.calificacion` (DOUBLE) sale de esa tabla de notas, no de `notas.calificacion` | Avisar del cambio de valores |
| `master_data` | `sorlcur_admt_code` (INT → STRING) | `WHEN CAST(… AS STRING) = 'ST' THEN 0` | Se activa por primera vez: **8.297 filas `ST`** (el único código con letras) pasan de `-1` a `0` en `ID_TIPO_ADMISION`, como el `CASE` pretendía | Avisar del cambio de valores |
| `Planes de Estudios` | `sorlcur_admt_code` (INT → STRING) | `sorlcurfos.sorlcur_admt_code as id_tipo_admision` va sin conversión | La salida `id_tipo_admision` pasaría de `INT` a `STRING` (con `ST`) y lo heredan `estados_academicos` y `general` | **Editar el VDP:** `TRY_CAST(sorlcurfos.sorlcur_admt_code AS INT) AS id_tipo_admision` (las 8.297 filas `ST` siguen en `NULL`, como hoy) |
| `Estudiantes_Personas` | `sprtele_phone_number` y `spraddr_street_line3` (INT → STRING) | `telefono` (hoy `INT`, **100 % `NULL`**) y `departamento` (`INT`) pasarían a `STRING` | Sin error; cambia el tipo de salida de `personas.telefono` y `personas.departamento` (y de `general`) | **Decisión:** `telefono` como `STRING` en gold (cambio intencional de tipo, hoy no tiene datos) y `departamento` con `TRY_CAST(… AS INT)` para no cambiar o como `STRING` |
| `Transferencias Externas` | `shrtrce_crse_numb` (INT → STRING) | El cruce vuelve a ser por texto con `numero_curso` | Probado antes con el VDP completo: **331.450 filas** (255.253 con el parche actual) | **Editar el VDP:** quitar el `TRY_CAST(… AS INT)` y cruzar por texto |
| 15 VDP con RUT | `rut` (combinada `NNNNNNNN-D`) | Silver publica `rut` y `dv` sin quitar la original | **Ningún VDP usa `alias.*` ni `SELECT *` sobre las tablas con RUT**, así que columnas nuevas no los afectan | Ver nota de nombres abajo |

**Nota de nombres para la transición del RUT:** la columna combinada ya se llama `rut`, así que las columnas nuevas **no pueden llamarse `rut`** mientras la original exista. Propuesta: publicar `rut_numero` (dígitos) y `dv`, dejar `rut` intacta hasta migrar los 15 VDP, y recién entonces renombrar a `rut` (dígitos) y retirar la combinada.

**Conclusión:** con las definiciones revisadas **no se encontró nada que rompa la ejecución de un VDP**. Para que no cambien los tipos de gold hay que editar 2 VDP (`Planes de Estudios` y `Transferencias Externas`) y decidir `telefono`/`departamento` en `Estudiantes_Personas`; los cambios de valores (calificaciones con letra, `ST` en `master_data`) son correcciones que conviene avisar. Ningún VDP se editó ni se ejecutó.
