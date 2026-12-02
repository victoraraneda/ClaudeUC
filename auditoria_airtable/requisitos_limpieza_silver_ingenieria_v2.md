# Requisitos de limpieza de datos para la carga a Silver

Victor Araneda · Dirección de Datos y Cómputo · 2026-12-02 · Versión 2 (reemplaza a la v1 del 2026-11-30)

## 1. Clases de columna de texto
Las reglas dependen de la clase de la columna.
- **CORTA** (por defecto: identificadores, códigos, títulos, nombres, correos, estados): un salto de línea es siempre un defecto.
- **LARGA** (texto libre de varios párrafos: resumen, descripción, observaciones): conserva los saltos de línea.
- **LISTA** (ítems separados por salto de línea).
- **ENLACE** (URL o nombre de archivo).

Si hay duda, definimos las columnas de la siguiente manera. Si la columna mide: mediana ≥ 200 o promedio ≥ 250 caracteres es LARGA; máximo < 200 y promedio < 100 es CORTA; el resto se decide a mano y se anota. Ingeniería no clasifica: aplica la clase que le entrega la lista.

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

**Nulos disfrazados.** Después del recorte (paso 5), si el valor **completo** es igual a uno de estos, sin distinguir mayúsculas, pasa a `NULL` (no basta con que lo contenga):
| Valor | Se identifica como |
|---|---|
| `n/a` | no aplica |
| `na` | no aplica |
| `null` | la palabra «null» escrita como texto |
| `none` | la palabra «none» |
| `nan` | «not a number» escrito como texto |
| `undefined` | la palabra «undefined» |
| `-` | un solo guion |
| `--` | dos guiones |
| `.` | un solo punto |
| `sin dato` | sin dato |
| `sin datos` | sin datos |
| `s/i` | sin información |
| `nd` | no disponible |
| `n/d` | no disponible |
| `#n/a` | error de planilla «#N/A» |

En SQL: `CASE WHEN lower(c) IN ('n/a','na','null','none','nan','undefined','-','--','.','sin dato','sin datos','s/i','nd','n/d','#n/a') THEN NULL ELSE c END`. La lista es versionada y la entrega la Dirección de Datos. Si en una columna `na` es un dato real (por ejemplo, un nombre), se declara como excepción en la lista, con tabla, columna y motivo.

**Otras reglas del texto**
- Los identificadores técnicos de origen no se normalizan con `lower()` ni `upper()`.
- El mojibake se corrige al ingresar a bronze (UTF-8); si llega a silver, no se elimina: se reporta.
- Eliminar no es silencioso: la limpieza informa cuántos valores tenían caracteres eliminados, por paso y columna, medido sobre el valor de bronze.
- Las viñetas quedan en una sola forma: `- ` al inicio de línea.
- Si una columna guarda un arreglo como texto (JSON), la limpieza se aplica a cada elemento.

## 3. Limpieza de tipos y formatos
Se aplica después de los pasos de la sección 2 y a las columnas de cada tipo según la lista entregada.
| Caso | Requisito |
|---|---|
| Fechas | `to_date` o `to_timestamp` con formato explícito; una columna no mezcla formatos. Lo que no convierte va a `NULL` y se informa cuántos valores no convirtieron, por columna |
| Números | `TRY_CAST`, quitando antes `$`, `%` y separador de miles. Lo que no convierte va a `NULL` y se informa igual que las fechas |
| Zona horaria | `TIMESTAMP` con la zona horaria de origen explícita |
| RUT | `rut` solo dígitos, sin puntos, guion ni dígito verificador, y `dv` aparte en la misma tabla (`K` mayúscula); validar módulo 11; los inválidos con `rut_valido = false`, sin descartarlos; si la fuente no trae DV, `dv` queda `NULL`. |
| Correo | `lower(trim())` y formato válido; los inválidos con `correo_valido = false`, sin descartarlos. Si hay varios, el primero en la columna principal y los demás en una columna de arreglo `<nombre>_adicionales` (JSON array válido, comillas dobles, UTF-8; arreglo vacío a `NULL`) |
| Teléfono | Solo dígitos y `+`, sin letras ni separadores; siempre `STRING` |

## 4. Cómo se comprueba que la limpieza funciona
Condiciones que deben dar **0** filas sobre las filas vigentes, por columna, salvo las que dicen «se informa». Son los mismos criterios de la limpieza; sirven para probar la regla, no definen un proceso de carga.
| Requisito | Condición |
|---|---|
| Espacios | `c RLIKE '^\\s'`; `c RLIKE '\\s$'`; `c RLIKE '\\S[^\\S\\n]{2,}\\S'` |
| Saltos | `\n`, `\r`, `\t` en CORTA, LISTA y claves; `\r`, `U+0085`, `U+2028` y `U+2029` en cualquier columna |
| Caracteres extraños | control, `\p{Cf}`, `\p{Co}`, `\p{Cn}`, `U+FFFD`, emojis y pictogramas (rangos del paso 2), espacios Unicode raros |
| NFC | `c <> normalize(c, NFC)` (con UDF) |
| Mojibake | `Ã` seguida de `U+0080–U+00BF` o de `‘ ’ “ ” • † ‡ ˆ ‰ Š Œ Ž Ÿ ™`; `Â` más espacio o NBSP; `â€`. Probar con `Ñ`, `É`, `Ó`, `í` y `à` antes de adoptarlo. Se reporta; no necesariamente 0 |
| Vacíos y nulos | `''` y valores de la lista de nulos disfrazados |
| Viñetas | viñetas distintas de `- ` al inicio de línea y repeticiones `- - ` |
| Fechas y números | valores que no convierten (se informa el contador por columna); columnas con formatos mezclados |
| RUT | `rut` que no cumple `^[0-9]+$`; `dv` fuera de `[0-9K]`; contador de `rut_valido = false` (se informa) |
| Correo | `c <> lower(trim(c))`; formato inválido (se informa); `FROM_JSON(…, 'ARRAY<STRING>')` igual a `NULL` en `<nombre>_adicionales` no nula |
| Teléfono | `c RLIKE '[^0-9+]'` |

Además de las condiciones, cada tabla nueva se revisa con una muestra de valores cambiados que lee una persona: las condiciones miden contra las mismas reglas que aplica la limpieza.

## 5. Prueba antes de aplicar
La limpieza se prueba en dev con casos de borde, antes de aplicarla a `silver_dev`: `"\n"`, `"a \n"`, `"n/a\n"`, mojibake de `Ñ`, `É` y `Ó`, `U+0085`, `U+2028`, y LISTA con `;` en el borde; una fecha en otro formato; un número con `$` y separador de miles; un RUT con puntos y guion, con `k` minúscula, sin DV y con espacios; un correo en mayúsculas y otro con dos direcciones; un teléfono con letras y guiones.

## 6. Qué se pide a Ingeniería
1. Aplicar los pasos 0 a 7 de la sección 2 según la clase de cada columna, con las listas que se entregaron.
2. Informar cuántos valores se modificaron por paso y columna (sección 2, «Otras reglas»).
3. Aplicar las reglas de tipos y formatos de la sección 3 (fechas, números, zona horaria, RUT, correo y teléfono) e informar los contadores.
4. Ejecutar la prueba de la sección 5 y compartir el resultado.
5. Revisar las condiciones de la sección 4 sobre las tablas limpiadas y avisar de las que no den 0.
