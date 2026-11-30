# Requisitos de carga a Silver para Ingeniería

Victor Araneda · Dirección de Datos y Cómputo · 2026-11-30 · Versión 1

Este documento reúne **solo lo que se le pide a Ingeniería** para cargar `silver_dev` y, más adelante, `silver_prod`. Las mediciones, los casos (Airtable) y el análisis de impacto están en los documentos *Reglas de carga a Silver (unificado, v2)* y *Impacto de la v2 en `gold_dev`*.

## 1. Contrato por tabla
| # | Requisito |
|---|---|
| C1 | Cada tabla de silver tiene un contrato escrito: columnas incluidas, tipo de destino, clase (CORTA, LARGA, LISTA o ENLACE) y regla de limpieza |
| C2 | Lo que no está en el contrato no se carga; lo que está se carga completo |
| C3 | Toda columna que silver descarta tiene un motivo escrito |
| C4 | Se excluyen las columnas de legado (`borrar_*`, `old_*`, `test_*`), las que no son dato (plantillas, textos de correo, URLs temporales) y las tablas de prueba (`*_test`), de paso (`stg_*`) o que solo traen contadores de un `MERGE` |
| C5 | Las columnas 100 % nulas **se cargan** y se informan como observación, no como defecto |
| C6 | Un cambio de tipo entre bronze y silver debe estar en el contrato; si no está, es un defecto |
| C7 | Los nombres de columna van en `snake_case` minúscula, salvo `__START_AT` y `__END_AT` |

**Clases de columna de texto.** CORTA (por defecto: identificadores, códigos, títulos, nombres, correos, estados): un salto de línea es siempre un defecto. LARGA (texto libre de varios párrafos: resumen, descripción, observaciones). LISTA (ítems separados por salto de línea). ENLACE (URL o nombre de archivo). Si hay duda, se mide: mediana ≥ 200 o promedio ≥ 250 caracteres es LARGA; máximo < 200 y promedio < 100 es CORTA; el resto se decide a mano y se anota. Las de largo intermedio se clasifican por nombre y las revisa la Dirección de Datos antes de producción.

## 2. Limpieza del texto (orden fijo)
| Paso | Qué hace |
|---|---|
| 0 | Convertir `\r\n`, `\r`, `U+0085`, `U+2028` y `U+2029` a `\n` |
| 1 | Eliminar caracteres de control: `U+0000–U+0008`, `U+000B`, `U+000C`, `U+000E–U+001F`, `U+007F–U+009F` |
| 2 | Unificar viñetas a `- `; traducir los glifos de las fuentes Symbol y Wingdings; eliminar el resto de los caracteres extraños: formato `\p{Cf}` (ancho cero, BOM, guion suave, marcas bidireccionales), uso privado `\p{Co}`, sin asignar `\p{Cn}`, `U+FFFD`, emojis y pictogramas (`U+1F000–U+1FAFF`, `U+2600–U+27BF`, `U+2B50`, `U+2B55`, `U+FE00–U+FE0F`) |
| 3 | Convertir NBSP y espacios Unicode (`U+00A0`, `U+2000–U+200A`, `U+202F`, `U+3000`) a espacio |
| 4 | Normalizar a NFC (excepto enlaces y adjuntos) |
| 5 | Quitar espacios y saltos al inicio y al final con `regexp_replace(c, r'^\s+', '')` y `r'\s+$'`; el `trim()` de Spark solo quita el espacio |
| 6 | Cadena vacía a `NULL` |
| 7 | Nulos disfrazados a `NULL` |

**Según la clase:** CORTA convierte `\n` y `\t` en espacio y colapsa los espacios; LARGA conserva `\n`, convierte la tabulación en espacio y colapsa los espacios dobles; LISTA reemplaza los saltos por `; ` y absorbe el separador existente; ENLACE aplica solo los pasos 1, 2 (eliminar extraños), 3, 5, 6 y 7.

**Nulos disfrazados** (sin distinguir mayúsculas, después del recorte): `n/a`, `na`, `null`, `none`, `nan`, `undefined`, `-`, `--`, `.`, `sin dato`, `sin datos`, `s/i`, `nd`, `n/d`, `#n/a`. La lista es versionada. La lista aplica a toda columna de texto; si en una columna `na` es un dato real (por ejemplo, un nombre), se registra como excepción con tabla, columna, motivo y quién la aprobó.

**Otras reglas del texto**
- Los identificadores técnicos de origen no se normalizan con `lower()` ni `upper()`.
- El mojibake se corrige al ingresar a bronze (UTF-8); si llega a silver, la validación lo reporta, no se elimina.
- Eliminar no es silencioso: el job informa cuántos valores tenían caracteres eliminados, por paso y columna, medido sobre el valor de bronze.
- Las viñetas quedan en una sola forma: `- ` al inicio de línea.

## 3. Tipos y formatos
| Caso | Requisito |
|---|---|
| Fechas | `to_date` o `to_timestamp` con formato explícito; una columna no mezcla formatos. Lo que no convierte va a `NULL` y su valor original a la tabla de rechazos |
| Números | `TRY_CAST`, quitando antes `$`, `%` y separador de miles |
| Booleanos y años | `BOOLEAN` con lista cerrada (`Sí/No/x/1/0`); años `INT` |
| Zona horaria | `TIMESTAMP` con la zona horaria de origen explícita en el contrato |
| RUT | `rut` solo dígitos, sin puntos, guion ni dígito verificador, y `dv` aparte en la misma tabla (`K` mayúscula); validar módulo 11; inválidos con `rut_valido = false`, sin descartarlos; si la fuente no trae DV, `dv` queda `NULL` |
| Correo | `lower(trim())` y formato válido; si hay varios, el primero en la columna principal y los demás en una columna de arreglo `<nombre>_adicionales` |
| Teléfono | Solo dígitos y `+`, sin letras |
| Arreglos | `STRING` con JSON array válido (comillas dobles, UTF-8), igual en todas las tablas, nunca texto plano con separadores; la limpieza del texto se aplica a cada elemento; arreglo vacío a `NULL`. Los VDP los convierten con `FROM_JSON` |

**Códigos que parecen números.** Se decide por columna sobre bronze, antes de tipar. Sea `n` los valores no nulos y `L` los que traen algo distinto de dígitos, `.`, `,`, `-` y espacios:
| Caso | Decisión |
|---|---|
| `L = 0` | Numérica. Los ceros iniciales son relleno de ancho fijo y se pierden al tipar |
| `L > 0` y (`L / n ≤ 0,01 %` o `L ≤ 5`) | Numérica con cuarentena: los valores no numéricos van a la tabla de rechazos y se informan |
| `L > 5` y `L / n > 0,01 %` | `STRING` |
Excepción: `numero_curso` y los códigos de carrera (`id_carrera`, `cod_carrera`) son siempre `STRING` y conservan su cero. Teléfonos son `STRING`. Antes de tipar numérica una columna con ceros, comprobar que `count(DISTINCT col)` es igual a `count(DISTINCT try_cast(trim(col) AS BIGINT))`; si difieren, tipar igual e informar. La decisión se registra por columna en el contrato (lista inicial de 82 columnas en `columnas_codigo_propuesta.csv`).

## 4. Claves, columnas de auditoría e integridad
| # | Requisito |
|---|---|
| K1 | Toda tabla define su clave: no nula, con el formato del origen, sin repetirse entre filas vigentes. En SCD2 la clave es `(id, __START_AT)` |
| K2 | En SCD2, toda comparación contra bronze se hace sobre `__END_AT IS NULL` |
| K3 | Silver entrega las partes de una clave compuesta limpias; los consumidores usan `concat_ws` o `COALESCE` |
| K4 | Las columnas que apuntan a otra tabla se validan; el resultado se informa y las huérfanas no se eliminan |
| K5 | Antes de validar referencias, se inventarían las tablas referenciadas que no se ingieren y se decide si se cargan |
| K6 | Si bronze repite un id, se confirma si son versiones o duplicados antes de cargar |
| K7 | Toda tabla trae `fecha_creacion_silver` (primera carga a silver) y `fecha_actualizacion_silver`; las SCD2, además, `__START_AT` y `__END_AT`. `fuente_origen`, `fecha_creacion_origen`, `fecha_actualizacion_origen`, `fecha_creacion` y `fecha_actualizacion` son de Gold y no se piden a silver |

## 5. Validación posterior a la carga
Un job por tabla y columna de texto, sobre filas vigentes, que cuente las filas que incumplen. **Falla** (la tabla no se promueve a `silver_prod`): todo salvo lo marcado como alerta. **Alerta** (se registra sin bloquear): formato de RUT y correo, columnas 100 % nulas y referencias huérfanas.
| Requisito | Condición (debe ser 0 salvo indicación) |
|---|---|
| Espacios | `c RLIKE '^\\s'`; `c RLIKE '\\s$'`; `c RLIKE '\\S[^\\S\\n]{2,}\\S'` |
| Saltos | `\n`, `\r`, `\t` en CORTA, LISTA y claves; `\r`, `U+0085`, `U+2028` y `U+2029` en cualquier columna |
| Caracteres extraños | control, `\p{Cf}`, `\p{Co}`, `\p{Cn}`, `U+FFFD`, emojis y pictogramas (rangos del paso 2), espacios Unicode raros |
| NFC | `c <> normalize(c, NFC)` (con UDF) |
| Mojibake | `Ã` seguida de `U+0080–U+00BF` o de `‘ ’ “ ” • † ‡ ˆ ‰ Š Œ Ž Ÿ ™`; `Â` más espacio o NBSP; `â€`. Probar con `Ñ`, `É`, `Ó`, `í` y `à` antes de adoptarlo |
| Vacíos y nulos | `''` y valores de la lista de nulos disfrazados |
| Tipos | fechas y números que no convierten (con contador de rechazos); columna numérica con menos no nulos que bronze, descontando nulos disfrazados y rechazos |
| Formatos | RUT y correo inválidos (contador, no necesariamente 0) |
| Claves | clave nula o repetida entre filas vigentes |
| Contrato | tablas `stg_*` o `*_test` y columnas de legado en el esquema final; nombres que no cumplen `^[a-z][a-z0-9_]*$` (salvo `__START_AT` y `__END_AT`); tablas sin las columnas de auditoría |
| Viñetas | viñetas distintas de `- ` al inicio de línea y repeticiones `- - ` |
| Arreglos | columna de arreglo no nula con `FROM_JSON(…, 'ARRAY<STRING>')` igual a `NULL`; arreglos con texto plano sin corchetes |

Además: reportar por tabla las filas de bronze frente a las vigentes de silver y las columnas cargadas frente al contrato. Estos criterios miden contra las mismas reglas que aplica la limpieza; por eso cada tabla nueva se revisa también con una muestra de valores cambiados que lee una persona. El job lo opera Ingeniería en cada carga; es idempotente y un fallo en una tabla no detiene las demás.

## 6. Tabla de rechazos
Guarda tabla, columna, clave y **motivo**; el valor original solo se guarda en columnas que no son identificadores personales (RUT, teléfono, correo y nombre no se guardan; se recuperan de bronze con la clave). Vive en un esquema de gobernanza, con acceso restringido y una retención que define Gobierno de Datos.

## 7. Cambios que pueden romper consumidores
Todo cambio de tipo, formato o nombre en una columna que ya consumen VDP, vistas o cubos se hace en cinco pasos:
1. **Análisis de impacto** (solo lectura) de los VDP, vistas y cubos que la leen. Lo aprueban Ingeniería y el dueño del consumidor.
2. **Publicar lo nuevo sin quitar lo antiguo.** Un cambio de tipo en la misma columna no puede convivir: se publica una columna con otro nombre o una vista de compatibilidad.
3. **Migrar los consumidores** y validarlos con conteos contra la versión anterior.
4. **Retirar lo antiguo** cuando no haya lecturas en `system.access.table_lineage` ni en el historial de consultas durante 30 días (plazo propuesto). Antes del retiro, volver atrás es apuntar al original; después, `RESTORE` de Delta.
5. **Renombre final**, si una columna nueva toma el nombre de la original: es un cambio aparte, con su propio análisis.

**RUT, caso obligatorio:** 15 VDP obtienen el `dv` con `SPLIT(rut,'-')[1]`. Silver publica `rut_numero` y `dv` **junto a** la columna original `rut` (`NNNNNNNN-D`), y no la retira hasta que esos VDP migren. El nombre final es `rut` (solo dígitos).

## 8. Gobierno
- Las listas (nulos disfrazados, columnas LARGA y LISTA, columnas excluidas) viven en archivos versionados junto al contrato.
- Toda excepción a una regla se registra con tabla, columna, motivo y quién la aprobó.
- Los cambios a estos requisitos pasan por revisión de Ingeniería y de la Dirección de Datos.
- Producción no lee de desarrollo: se revisa el linaje y se avisa cuando un objeto de `_prod` lee de `_dev`.
- Una tabla se promueve de `silver_dev` a `silver_prod` solo si el job de validación no tiene fallas, y la carga registra con qué versión de estos requisitos corrió.

## 9. Qué debe entregar Ingeniería
1. La lista de columnas de auditoría de silver aplicada a todas las tablas (K7) y la regla que fija `fecha_creacion_silver` en la primera carga.
2. La tabla de rechazos creada en el esquema de gobernanza, con acceso restringido y la retención que fije Gobierno de Datos (sección 6).
3. El job de validación operando en cada carga, con falla y alerta según la sección 5.
4. La promoción de `silver_dev` a `silver_prod` condicionada al resultado del job (sección 8).
5. La transición del RUT: `rut_numero` y `dv` junto a la columna original, con el nombre final de cada columna de RUT definido en el contrato (sección 7).
6. Las reglas de correos, teléfono y zona horaria de los `TIMESTAMP` aplicadas en el contrato (sección 3).
7. La prueba de la limpieza en dev con casos de borde: `"
"`, `"a 
"`, `"n/a
"`, mojibake de `Ñ`, `É`, `Ó`, `U+0085`, `U+2028`, y LISTA con `;` en el borde, antes de cargar `silver_dev`.
