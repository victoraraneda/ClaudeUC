# Requisitos de limpieza de texto para la carga a Silver

Victor Araneda · Dirección de Datos y Cómputo · 2026-12-02 · Versión 2 (reemplaza a la v1 del 2026-11-30)

**Alcance.** Este documento pide a Ingeniería **solo reglas generales y automatizables de limpieza de texto**: espacios, saltos de línea, caracteres extraños, emojis y viñetas, normalización Unicode y nulos disfrazados. No define pipeline, contratos por tabla, tipos, claves, gobierno ni reglas de negocio: esos temas se conversan aparte (ver sección 7) y no se piden aquí. Esta versión recorta la v1 a pedido del comentario de Ingeniería del 2026-12-02.

**Quién decide qué.** Ingeniería implementa las reglas de este documento. La **Dirección de Datos** define las listas que las reglas usan (qué columnas son LARGA o LISTA, cuáles son excepciones, la lista de nulos disfrazados) y las entrega a Ingeniería en archivos versionados.

## 1. Clases de columna de texto
Las reglas dependen de la clase de la columna. Las columnas son CORTA salvo que la lista de la Dirección de Datos diga otra cosa.
- **CORTA** (por defecto: identificadores, códigos, títulos, nombres, correos, estados): un salto de línea es siempre un defecto.
- **LARGA** (texto libre de varios párrafos: resumen, descripción, observaciones): conserva los saltos de línea.
- **LISTA** (ítems separados por salto de línea).
- **ENLACE** (URL o nombre de archivo).

Si hay duda, la Dirección de Datos mide la columna: mediana ≥ 200 o promedio ≥ 250 caracteres es LARGA; máximo < 200 y promedio < 100 es CORTA; el resto se decide a mano y se anota. Ingeniería no clasifica: aplica la clase que le entrega la lista.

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

**Nulos disfrazados** (sin distinguir mayúsculas, después del recorte): `n/a`, `na`, `null`, `none`, `nan`, `undefined`, `-`, `--`, `.`, `sin dato`, `sin datos`, `s/i`, `nd`, `n/d`, `#n/a`. La lista es versionada y la entrega la Dirección de Datos. Si en una columna `na` es un dato real (por ejemplo, un nombre), la Dirección de Datos la declara como excepción en la lista, con tabla, columna y motivo.

**Otras reglas del texto**
- Los identificadores técnicos de origen no se normalizan con `lower()` ni `upper()`.
- El mojibake se corrige al ingresar a bronze (UTF-8); si llega a silver, no se elimina: se reporta.
- Eliminar no es silencioso: la limpieza informa cuántos valores tenían caracteres eliminados, por paso y columna, medido sobre el valor de bronze.
- Las viñetas quedan en una sola forma: `- ` al inicio de línea.
- Si una columna guarda un arreglo como texto (JSON), la limpieza se aplica a cada elemento.

## 3. Cómo se comprueba que la limpieza funciona
Condiciones que deben dar **0** filas sobre las filas vigentes, por columna de texto. Son los mismos criterios de la limpieza; sirven para probar la regla, no definen un proceso de carga.
| Requisito | Condición |
|---|---|
| Espacios | `c RLIKE '^\\s'`; `c RLIKE '\\s$'`; `c RLIKE '\\S[^\\S\\n]{2,}\\S'` |
| Saltos | `\n`, `\r`, `\t` en CORTA, LISTA y claves; `\r`, `U+0085`, `U+2028` y `U+2029` en cualquier columna |
| Caracteres extraños | control, `\p{Cf}`, `\p{Co}`, `\p{Cn}`, `U+FFFD`, emojis y pictogramas (rangos del paso 2), espacios Unicode raros |
| NFC | `c <> normalize(c, NFC)` (con UDF) |
| Mojibake | `Ã` seguida de `U+0080–U+00BF` o de `‘ ’ “ ” • † ‡ ˆ ‰ Š Œ Ž Ÿ ™`; `Â` más espacio o NBSP; `â€`. Probar con `Ñ`, `É`, `Ó`, `í` y `à` antes de adoptarlo. Se reporta; no necesariamente 0 |
| Vacíos y nulos | `''` y valores de la lista de nulos disfrazados |
| Viñetas | viñetas distintas de `- ` al inicio de línea y repeticiones `- - ` |

Además de las condiciones, cada tabla nueva se revisa con una muestra de valores cambiados que lee una persona: las condiciones miden contra las mismas reglas que aplica la limpieza.

## 4. Prueba antes de aplicar
La limpieza se prueba en dev con casos de borde, antes de aplicarla a `silver_dev`: `"\n"`, `"a \n"`, `"n/a\n"`, mojibake de `Ñ`, `É` y `Ó`, `U+0085`, `U+2028`, y LISTA con `;` en el borde.

## 5. Qué se pide a Ingeniería
1. Aplicar los pasos 0 a 7 de la sección 2 según la clase de cada columna, con las listas que entrega la Dirección de Datos.
2. Informar cuántos valores se modificaron por paso y columna (sección 2, «Otras reglas»).
3. Ejecutar la prueba de la sección 4 y compartir el resultado.
4. Revisar las condiciones de la sección 3 sobre las tablas limpiadas y avisar de las que no den 0.

## 6. Lo que se pide a la Dirección de Datos (no a Ingeniería)
La lista de clases LARGA, LISTA y ENLACE; la lista de nulos disfrazados y sus excepciones; y la revisión de la muestra de valores cambiados.

## 7. Qué queda fuera de este documento
Se retiró de la v1 y se tratará en una conversación aparte con Ingeniería: contrato por tabla, tipos y formatos (fechas, números, RUT, correo, teléfono, zona horaria), claves y columnas de auditoría, job de validación y promoción a `silver_prod`, tabla de rechazos, cambios que pueden romper consumidores y gobierno. **No forman parte de esta solicitud ni se estiman aquí.**
