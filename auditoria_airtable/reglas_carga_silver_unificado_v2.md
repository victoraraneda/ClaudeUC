# Reglas de carga a Silver — esquema de decisión general (incluye el caso Airtable)

Documento para Ingeniería. Define **cómo deben llegar los datos a `silver_dev`** (y luego `silver_prod`).

Es un **capítulo único**: las reglas valen para **todos** los esquemas y sistemas fuente (secciones 1.1 a 1.11). Lo que antes era un capítulo aparte sobre Airtable quedó
integrado en esas mismas secciones como *caso Airtable*; el detalle por tabla y columna de `airtable` y `airtable_vri` está en 1.12 y sus pendientes en 1.13. En 1.14 se registra qué cambió respecto de la versión de dos capítulos.

**Cómo leerlo.** *Norma* (lo que se exige): 1.1 a 1.3, 1.5, 1.7 a 1.10. *Norma con su evidencia y casos medidos*: 1.4, 1.6 y 1.6.2. *Evidencia*: 1.11. *Aplicación y pendientes*: 1.12 y 1.13. Las cifras de evidencia justifican la regla; si una cifra y una regla chocan, manda la regla y la cifra se verifica.

**Estado de cada regla.** Todo lo que no está en esta lista es norma vigente. Estas son **propuestas por confirmar** y no bloquean la carga hasta que se confirmen: R11 (correos con varias direcciones), R12 (alcance a silver), R15 (lista de columnas de auditoría de silver), la lista de nulos disfrazados de 1.5 (en especial `na`), el estándar de teléfono (1.6), el tratamiento de `♀` y `♂` (1.4), el origen de la fecha de ingesta (1.3) y la tabla de rechazos (1.9).

**Glosario.** *VDP*: producto de datos construido en Lakeflow Designer (lee silver, escribe Gold). *SCD2*: tabla que guarda versiones con `__START_AT` y `__END_AT`. *`stg_*`*: tablas de paso. *CORTA, LARGA, LISTA, ENLACE*: clases de columna de texto (1.2). *Cubo*: vista que consume un sistema cliente. *Paso a prod*: puesta en producción que hace Ingeniería.

Evidencia: auditoría de solo lectura (2026-11-11) sobre Airtable (76 tablas) y sobre `buk`, `decretos`, `saturn`, `general`, `portafolio`,
`cddoc_plataforma`, `uc_banner` y `banner_uc` (418 tablas entre bronze_dev y silver_dev). Las tablas de más de 300.000 filas se midieron
con una muestra aleatoria de unas 300.000; los conteos de esas tablas son de la muestra. Lo marcado **(verificar)** es una suposición
o una decisión pendiente.

---

# REGLAS DE CARGA A SILVER

## 1.1 Cómo deben llegar los datos a silver (requisitos)
Cada columna y tabla de silver debe cumplir esto. Es la lista que valida el job de la sección 1.8.

| # | Requisito | Aplica a |
|---|---|---|
| R1 | Sin espacios al inicio ni al final | Todo texto |
| R2 | Sin espacios dobles dentro de una línea | Todo texto |
| R3 | **Sin saltos de línea** (`\n`, `\r`) ni tabulaciones | Columnas CORTA, LISTA y claves |
| R4 | Saltos de línea permitidos solo como `\n` | Columnas LARGA |
| R5 | **Sin caracteres extraños:** sin control, invisibles (ancho cero, BOM, guion suave, marcas bidireccionales), uso privado, sin asignar, `�`, emojis ni pictogramas (`U+1F000–U+1FAFF`, `U+2600–U+27BF`, `U+2B50`, `U+2B55`, `U+FE00–U+FE0F`); sin espacios Unicode raros (NBSP) | Todo texto |
| R6 | Texto en Unicode NFC (tildes compuestas) | Todo texto salvo enlaces |
| R7 | Sin mojibake (`Ã©`, `Ã‘`, `â€`; patrón completo en 1.8) | Todo texto |
| R8 | Ausencia de dato = `NULL`; nunca `''`, `'null'`, `'N/A'`, `'-'` | Todo |
| R9 | Tipo correcto: fechas `DATE`/`TIMESTAMP`, números numéricos, booleanos `BOOLEAN`, años `INT`. **Son `STRING` los códigos con letras** (`numero_curso`, teléfonos) **y los códigos de carrera** (`id_carrera`, `cod_carrera`, que conservan su cero); un código solo de dígitos con ceros de relleno se tipa numérico (ver 1.6.2) | Todo |
| R10 | RUT en `rut` (solo dígitos) + `dv` aparte. **En la transición se publican junto a la columna original, que no se retira hasta migrar los consumidores** (1.9.1) | Toda columna de RUT |
| R11 | Correo en minúsculas y con formato válido, **una dirección por celda**: si el origen trae varias, la primera va en la columna principal y el resto en una columna de arreglo aparte (`<nombre>_adicionales`, JSON, R16). *Propuesta, por confirmar* | Toda columna de correo |
| R12 | Nombres de columna en `snake_case` minúscula, salvo las columnas técnicas de SCD2 `__START_AT` y `__END_AT`. La norma de esquema en singular y tabla en plural es de los productos Gold construidos en VDP y **no se exige a silver**, cuyos esquemas se nombran por sistema fuente | Todo silver |
| R13 | Clave definida, no nula, sin espacios, sin repetirse entre filas vigentes | Toda tabla |
| R14 | Sin columnas de legado ni tablas de paso o prueba mezcladas con las finales | Todo |
| R15 | Columnas de auditoría **de silver** presentes (lista en 1.7). Las de Gold (`fuente_origen`, `fecha_creacion_origen`, `fecha_actualizacion_origen`, `fecha_creacion`, `fecha_actualizacion`) las agrega el VDP, no silver | Toda tabla |
| R16 | Arreglos que llegan como texto: `STRING` con JSON válido (`["a","b"]`) en silver; el VDP los convierte a `ARRAY<STRING>` con `FROM_JSON` (1.6.1) | Columnas de arreglo |
| R17 | **Viñetas unificadas:** una sola forma, `- ` (guion y espacio), al inicio de línea; sin `• ● ▪ ➢ ·` ni glifos de Wingdings | Todo texto |

## 1.2 Árbol de decisión por columna
Para cada columna de bronze, en este orden:

```
¿Está en el contrato de columnas (1.3)?
 ├─ NO  → no se carga a silver.
 └─ SÍ  → ¿qué tipo de dato es?
          ├─ Texto
          │    1. Aplicar la limpieza base (pasos 1–7, sección 1.4).
          │    2. ¿Qué clase de columna es?
          │       ├─ ENLACE / ADJUNTO ........ pasos 1, 2c, 3, 5, 6 y 7 de 1.4 (control, extraños, espacios Unicode, TRIM, vacío y nulos); sin NFC ni colapso interno
          │       ├─ LISTA (ítems por salto) .. saltos → '; ' (absorbe el separador existente)
          │       ├─ LARGA (texto libre) ...... conservar \n; \r\n→\n; tab→espacio; espacios dobles→uno
          │       └─ CORTA (por defecto) ...... \r \n \t → espacio; colapsar espacios; TRIM
          │    3. ¿Tiene formato estándar?
          │       ├─ RUT ..... quitar puntos/espacios; separar dv; validar módulo 11 (1.6)
          │       ├─ Correo .. lower(trim()); separar varios (primero en la columna principal, el resto en arreglo, R11); validar formato
          │       └─ Teléfono  solo dígitos y +
          │    4. ¿Es nulo disfrazado? (lista 1.5) → NULL
          ├─ Fecha o número guardado como texto → convertir con formato explícito (1.6);
          │                                       lo que no convierte → NULL y el valor original va a la tabla de rechazos (1.6.2)
          ├─ Arreglo / JSON como texto ........... STRING con JSON válido en silver; el VDP lo convierte con
          │                                       FROM_JSON(..., 'ARRAY<STRING>') (1.6.1); si no se usa, excluir
          └─ Ya tipado ........................... conservar el tipo; documentar cualquier cambio de tipo
```

**¿Cómo decido la clase de una columna de texto?** (se registra en el contrato)

```
¿Es un enlace, URL o nombre de archivo?            → ENLACE
¿Son ítems que se separan por salto de línea?      → LISTA
¿Es identificador, código, título, nombre, monto,
 correo, programa, estado o cualquier etiqueta?    → CORTA  (un salto de línea aquí es siempre un defecto)
¿Es texto libre de varios párrafos (resumen,
 abstract, descripción, observaciones)?            → LARGA
Si dudas → medir: mediana ≥ 200 o promedio ≥ 250 caracteres → LARGA;
           máximo < 200 y promedio < 100 → CORTA; el resto se decide a mano y se anota.
```

Las columnas de largo intermedio se clasifican **por nombre como propuesta** y requieren revisión de la Dirección de Datos antes de producción (caso Airtable: 56 de 202 columnas, ver 1.12.3).

## 1.3 Contrato de columnas y de tablas
- Cada tabla silver tiene un **contrato escrito**: columnas incluidas, tipo destino, clase (CORTA/LARGA/LISTA/ENLACE) y regla de limpieza.
- Lo que no está en el contrato no se carga; lo que está se carga completo.
- **Excluir:** columnas de legado (`borrar_*`, `old_*`, `test_*`), columnas que no son dato (plantillas, textos de
  correo, URLs temporales) y tablas de prueba (`*_test`, `manual_test`) o de paso (`stg_*`) dentro del esquema final.
- **Las columnas 100% nulas NO se excluyen:** pueden estar en trabajo por los equipos de origen y recibir datos después. Se cargan y
  se informan en el reporte de validación (1.8) como observación, no como defecto.
- Los cambios de tipo entre bronze y silver deben estar en el contrato; un cambio no documentado es un defecto.
- **Toda columna que silver descarta tiene un motivo escrito.** Descartar sin criterio documentado es un defecto (caso Airtable: 85 % de las columnas de texto no llegan a silver, ver 1.12.2).
- **Tablas que no son datos:** las que solo traen contadores del resultado de un `MERGE` (`num_affected_rows`, `num_inserted_rows`), las de prueba y las de paso se separan del esquema final.
- **Columnas técnicas de SCD2:** `__START_AT` y `__END_AT` se agregan en silver; solo `__START_AT` forma parte de la clave (1.7); la fecha de ingesta de bronze se conserva o se deriva de ellas (**por definir**).

## 1.4 Limpieza base del texto (orden fijo)
| Paso | Qué hace |
|---|---|
| 1 | Eliminar caracteres de **control** (`\p{Cc}`), salvo tabulación, salto de línea y retorno, que se tratan según la clase: `U+0000–U+0008, U+000B, U+000C, U+000E–U+001F, U+007F–U+009F`. **Antes de este paso**, `\r\n`, `\r`, `U+0085`, `U+2028` y `U+2029` se convierten a `\n` |
| 2 | **Rescatar y eliminar caracteres extraños:** 2a unificar viñetas a `- `; 2b traducir los glifos de las fuentes Symbol y Wingdings; 2c eliminar el resto (lista a continuación) |
| 3 | Convertir NBSP y espacios Unicode (`U+00A0, U+2000–U+200A, U+202F, U+3000`) a espacio normal |
| 4 | Normalizar a **NFC** (excepto enlaces y adjuntos) |
| 5 | Quitar espacios y saltos al inicio y al final con `regexp_replace(c, r'^\s+', '')` y `r'\s+$'` (el `trim()` de Spark solo quita el espacio `U+0020`) |
| 6 | `''` → `NULL` |
| 7 | Valores nulos disfrazados → `NULL` (1.5) |

**Paso 2 — qué es un carácter extraño (se elimina):**

| Categoría | Qué incluye | Por qué |
|---|---|---|
| Formato `\p{Cf}` | Ancho cero (`U+200B–U+200D`), word joiner (`U+2060`), BOM (`U+FEFF`), **guion suave** (`U+00AD`), **marcas bidireccionales** (`U+200E, U+200F, U+202A–U+202E, U+2066–U+2069`) | Invisibles: rompen comparaciones, `JOIN` y búsquedas sin verse |
| Uso privado `\p{Co}` y sin asignar `\p{Cn}` | `U+E000–U+F8FF` y similares | Son glifos de las fuentes Symbol y Wingdings de Word. **Antes de eliminarlos se rescatan** las viñetas (2a) y las letras griegas y símbolos matemáticos (2b); lo que queda sin traducción no significa nada fuera de esa fuente |
| Carácter de reemplazo | `U+FFFD` (`�`) | Señal de un error de codificación ya ocurrido; no hay dato que recuperar |
| **Emojis y pictogramas** | `U+1F000–U+1FAFF` (emojis), **`U+2600–U+27BF`** (símbolos varios y dingbats, ver abajo), `U+2B50`, `U+2B55` y los selectores de variación `U+FE00–U+FE0F` | Decoración que llega al copiar desde Word, WhatsApp o correo; no es contenido de un dato institucional |

**Se conservan:** letras con tilde y `ñ`, puntuación, comillas y guiones tipográficos (no se normalizan), y los símbolos de uso normal (`© ® ™ ° ± µ § € £ ¥ % ≤ ≥ → ×`), que están fuera de los rangos eliminados. **A verificar:** `♀` y `♂` (`U+2640`, `U+2642`) caen dentro del rango eliminado y podrían ser un dato válido en una columna de género; no aparecen en los datos medidos.

**Qué hay en `U+2600–U+27BF` (se elimina todo el rango).** Son dos bloques Unicode de símbolos decorativos, muchos con aspecto de emoji:
- **Símbolos varios** (`U+2600–U+26FF`): clima (`☀ ☁ ☔`), teléfono (`☎`), caritas (`☹ ☺`), naipes (`♠ ♥ ♦ ♣`), música (`♪ ♫`), círculos (`⚪`; `⚫` se rescata antes como viñeta, paso 2a),
  advertencia y rayo (`⚠ ⚡`), deportes y objetos (`⚽ ⚓`).
- **Dingbats** (`U+2700–U+27BF`): tijera, avión, sobre y lápiz (`✂ ✈ ✉ ✏`), manos (`✋ ✌`), marcas de verificación (`✓ ✔ ✗ ✘ ✅ ❌`), estrellas y destellos
  (`★ ✦ ✨`), corazón (`❤`), **flechas usadas como viñeta** (`➔ ➜ ➢ ➤`) y números en círculo (`❶ ❷`).

**Medido en todas las columnas de texto de Airtable** (2.704 columnas, 76 tablas, bronze y silver; 2026-11-16), buscando todos los rangos de emojis y pictogramas.
Los emojis reales que existen hoy son:

| Emoji | Veces | Dónde |
|---|---|---|
| `✈️` (`U+2708` + selector `U+FE0F`) | 2.358 | `tipo_fondo` (silver `dtd_proyectos_postulaciones`, 1.260 filas) y sus equivalentes en bronze: `tipo_fondo_`, `tipo_fondo_from_postulaciones_`, `tipo_fondo_proyecto` |
| `🔴` (`U+1F534`) | 54 | `dinv_subnac_gestion_postulaciones_proyectos.etica_observaciones` |
| `⚫` (`U+26AB`) | 16 | `proyecto_abstract` |
| `♣` (`U+2663`) | 15 | `dinv_subinter_consolidado.resumen_del_proyecto` |
| `✏` (`U+270F`) y `☉` (`U+2609`) | 2 y 2 | `proyecto_abstract` |

Casi todos están en `U+2600–U+27BF`; `🔴` está en `U+1F000–U+1FAFF`. Por eso se eliminan **los dos rangos**. (Una primera medición, hecha solo en 6 columnas de
texto largo, no encontró ninguno del rango `U+1F000–U+1FAFF` porque `etica_observaciones` no estaba entre ellas.)

**Emoji dentro de una etiqueta de catálogo.** El único valor con emoji de `tipo_fondo` es `Internacional ✈️` (1.260 filas); los demás son `Público`, `Interno` y
`Privado`. Al eliminar el emoji y aplicar `TRIM` queda `Internacional`. La etiqueta cambia respecto a la fuente: avisar al dueño del catálogo y a los
consumidores que filtren por ese texto (no hay ningún VDP ni cubo de `contexto/` que use `tipo_fondo`).

**No se eliminan, aunque aparezcan en los mismos rangos de búsqueda:** las flechas (`→` 672 veces, `↵`, `↑`, `↓`, `↔`, `⇥`) y las líneas (`⎯`), porque son
tipografía de uso normal (`U+2190–U+21FF`, `U+2300–U+23FF`). Las viñetas y formas (`● ▪ ➢`) **no se eliminan: se unifican** (paso 2a).

**Paso 2a — unificar viñetas (decidido).** Un mismo texto de Airtable mezcla viñetas de distinto tipo (`●`, `▪`, `➢`, `•`, `·` y glifos de Word), lo que impide leer, buscar y partir la lista.
Todas pasan a una sola forma:
- **Qué es una viñeta:** `• ‣ ⁃ ∙ ● ○ ◦ ■ □ ▪ ▫ ⚫ ➢ ➤ ➔ ➜` y los glifos de Wingdings/Symbol `U+F0B7, U+F0A7, U+F0A8, U+F0D8, U+F0FC, U+F739`. El punto medio `·` (`U+00B7`) y las marcas `✓ ✔`
  cuentan como viñeta **solo al inicio de línea** (el punto medio es legítimo dentro de palabras, p. ej. `col·legi`).
- **Forma única:** `- ` (guion y espacio) al inicio de línea. Una viñeta en medio del texto (lista aplanada) pasa a ` - `, y las viñetas seguidas se colapsan en una.
- **Evidencia (Airtable, 2.704 columnas de texto, 2026-11-16):** `·` 31.622 veces (30.486 al inicio de línea, 41 columnas), `•` 12.161 (10.209 al inicio, 29 columnas), `●` 1.160 (872), `▪` 40,
  `⁃` 20, `➢` 8, `∙` 5, y glifos de Word: `U+F0B7` 141, `U+F0D8` 120, `U+F0A7` 84, `U+F0FC` 32, `U+F739` 22.
- **Prueba (7 columnas, solo conteos):** después de la regla quedan 0 viñetas distintas de `- ` y 0 repeticiones `- - `. Por ejemplo, 14.514 de 14.514 valores de
  `dinv_subinter_personas.nombre_y_concursos_de_proyectos_con_if_pendientes` empezaban con `· ` y pasan a empezar con `- `.

**Paso 2b — glifos de Symbol y Wingdings (se traducen, no se borran).** Los caracteres de uso privado `U+F0xx` que llegan de Word son los de las fuentes Symbol y Wingdings. En el texto pegado aparecen
**pegados a letras y dígitos** (por ejemplo `U+F061` va seguido de letra o dígito en 198 de sus 387 apariciones), es decir, son letras griegas y símbolos matemáticos de ecuaciones. Eliminarlos,
como decía la regla anterior, borraba contenido científico (`α`, `β`, `μ`). Se traducen con esta tabla; el resto de los caracteres de uso privado se elimina (paso 2c):

| Carácter privado | Pasa a | Veces en Airtable |
|---|---|---|
| `U+F062`, `U+F061`, `U+F077`, `U+F06D` | `β`, `α`, `ω`, `μ` | 431, 387, 224, 54 |
| `U+F067`, `U+F044`, `U+F06C`, `U+F070` | `γ`, `Δ`, `λ`, `π` | 30, 19, 14, 26 |
| `U+F02D`, `U+F02B`, `U+F03D` | `-`, `+`, `=` | 218, 212, 54 |
| `U+F0A3`, `U+F07E` | `≤`, `~` | 41, 14 |
| `U+F020`, `U+F028`, `U+F029`, `U+F02C`, `U+F02E`, `U+F02F` | espacio, `(`, `)`, `,`, `.`, `/` | 22, 6, 4, 10, 4, 2 |

La tabla sigue la codificación estándar de la fuente Symbol. **(Verificar)** con una muestra de abstracts si se quiere confirmar cada letra; los códigos que no están en la tabla se eliminan.

**Mojibake** (`Ã©`, `â€`): no se "elimina" porque dejaría el texto roto. Se corrige en la ingesta (UTF-8, ver 1.6); si llega a silver, la validación (1.8) lo reporta. Reparación de emergencia, solo si el valor completo se reconoce como mojibake: `decode(encode(c, 'ISO-8859-1'), 'UTF-8')` (**verificar**).

**Eliminar no es silencioso:** como borrar `�` o un carácter privado oculta un problema de origen, el job de validación (1.8) reporta cuántos valores tenían caracteres eliminados, por paso y columna, **antes** de limpiarlos.

Las claves técnicas (IDs de origen) **no** se normalizan con `lower()`/`upper()`: son sensibles a mayúsculas.

## 1.5 Nulos disfrazados
Tras `TRIM`, sin distinguir mayúsculas, pasan a `NULL`: `n/a, na, null, none, nan, undefined, -, --, ., sin dato, sin datos, s/i, nd, n/d, #n/a`.
- Silver nunca debe **introducir** estos valores (una transformación que los genera es un defecto). Caso Airtable: silver introduce `null` o `N/A` en 12 columnas donde bronze no los tenía (ver 1.12.4).
- **Verificar** con negocio antes de aplicarlo a columnas de nombres (`na` podría ser un dato real). La lista es versionada (1.9).

## 1.6 Tipos y formatos estándar
| Caso | Regla |
|---|---|
| Fechas como texto | `to_date`/`to_timestamp` con formato explícito; una columna no mezcla formatos (`yyyy-MM-dd` y `dd/MM/yyyy`) |
| Números como texto | `TRY_CAST`; quitar `$`, `%` y separador de miles antes |
| Booleanos | `true/false`; mapear `Sí/No/x/1/0` con lista cerrada |
| Años | `INT` |
| **Códigos que parecen números** | `STRING` si algún valor trae letras y siempre para `numero_curso` y los códigos de carrera; numérico si solo trae ceros de relleno (ver 1.6.2) |
| **RUT (convención confirmada)** | `rut` sin puntos, sin guion y **sin dígito verificador** (solo dígitos, 7–8) y **`dv` aparte, en la misma tabla** (`K` mayúscula). Quitar puntos y espacios; separar el último carácter como `dv`; validar módulo 11; inválidos → `rut_valido = false`, no se descartan. Si la fuente no trae DV, `dv` queda `NULL` (no se calcula sin confirmación). Varios RUT en un campo se separan en filas o arreglo. **Transición:** silver publica `rut_numero` y `dv` **sin quitar** la columna original `rut` (`NNNNNNNN-D`), porque 15 VDP obtienen el `dv` partiéndola con `SPLIT(rut,'-')[1]` y quedarían en `NULL` sin error (R10 y 1.9.1). El nombre final es `rut` (solo dígitos); el renombre de `rut_numero` a `rut` es un cambio rompiente más y se hace como paso aparte (1.9.1, paso 5). |
| Correo | `lower(trim())`; si hay varios en un campo, el primero queda en la columna principal y los demás en una columna de arreglo (R11); validar formato y marcar inválidos |
| Teléfono | Solo dígitos y `+`, sin letras. Estándar deseado: **verificar** |
| Zona horaria | `TIMESTAMP` con la zona horaria de origen explícita en el contrato (**verificar** con Ingeniería cuál se usa hoy) |
| Codificación | UTF-8 desde la ingesta; el mojibake se corrige al ingresar a bronze, no en silver |
| Arreglos como texto | `STRING` con JSON válido en silver; `FROM_JSON(…, 'ARRAY<STRING>')` en el VDP (ver 1.6.1) |

### 1.6.1 Arreglos que llegan como texto (transformación documentada)
**Verificado el 2026-11-16 (solo lectura):** los arreglos de Airtable (lookups, multiselect, registros vinculados) se guardan en silver como
`STRING` con texto JSON (`["rec…","rec…"]`). En las tablas `stg_*` esas mismas columnas son `ARRAY`, y la tabla final las publica como
`STRING`. **Los VDP las usan como `STRING` y las convierten al construir el producto Gold**: 24 columnas distintas en 11 VDP.

**Evidencia en silver** (tablas finales que alimentan los VDP; todas las filas con valor empiezan con `[` y **0** tienen JSON inválido):

| Columna (tabla silver) | Filas con valor / con JSON válido |
|---|---|
| `dtd__patentes.patentes.inventores_agrupados_link` | 1.720 / 1.720 |
| `dinv__subinter__gesti_n_de_proyectos_internacionales.consolidado.unidad_academica_de_patrocinio` | 4.983 / 4.983 |
| `dinv__subnac__gestion.postulaciones_proyectos.proyecto_area_ocde` | 17.204 / 17.204 |
| `dinv__subnac__gestion.roles.pa_rut` | 38.124 / 38.124 |
| `dtd__spinoff.spinoffs_uc.personas_para_dtd_final` | 34 / 34 |

**Inconsistencia a corregir:** una columna del mismo origen llega como arreglo JSON en una tabla y como texto plano sin corchetes en otra
(p. ej. `dtd__proyectos.adjudicados.institucion_que_financia` es JSON en 1.470 de 1.470 filas, pero `…adjudicados.instrumento` y
`…area_de_conocimiento_ocde` son texto plano; en `airtable_vri` casi todas llegan sin corchetes, p. ej. 8.214 de 8.214 en
`dac_concursos_concursos.instrumento`).

**Transformaciones que hacen hoy los VDP:**

| # | Patrón | Dónde | Resultado |
|---|---|---|---|
| 1 | `FROM_JSON(col, 'ARRAY<STRING>')` | `Proyectos`, `Derechos_autor`, `Derechos de obtentor`, `Spin-Offs`, `Patentes` (`unidades_academicas_secundarias`) | `ARRAY<STRING>` en gold (38 columnas `ARRAY` en `gold_dev.academico`, p. ej. `patentes.unidades_academicas_secundarias`, `proyectos.area_conocimiento_ocde`, `spin_offs.tecnologia_spin_off`) |
| 2 | `EXPLODE(TRANSFORM(SPLIT(REGEXP_REPLACE(col, '[\\[\\]"]', ''), ','), x -> TRIM(x)))` | `Patentes` (`inventores_agrupados_link`), `Spin-Offs` (`personas_para_dtd_final`), `Secretos Comerciales` (`investigadores_academicos_agrupados`) | Una fila por elemento |
| 3 | `GET(FROM_JSON(col, 'ARRAY<STRING>'), 0)` o `…[0]` | `Proyectos` (`ir_nombre_completo`, `estado_del_proyecto`, `instrumento`, `pa_rut` → `rut_academico`/`dv_academico`) | Primer elemento (columnas que en la práctica son de un valor) |
| 4 | `REGEXP_REPLACE(col, '[\\[\\]"]', '')` | `Patentes` (`genero_inventor_principal`) | Texto sin corchetes |
| 5 | `ARRAY_CONTAINS(FROM_JSON(col, 'ARRAY<STRING>'), id)` | `Derechos_autor`, `Proyectos` (`roles_2`) | Pertenencia, para unir por ID |
| 6 | `ARRAY_JOIN(arr, sep)` | Cubos (`cubo_acuerdos_transferencia_*`, `cubo_academico_sipa`, `cubo_patentes_*`) | Texto plano para el cliente; separadores distintos: `'; '`, doble barra vertical entre espacios (`cubo_academico_sipa`) y `','` |

**Reglas (a aplicar de aquí en adelante):**
1. **Silver:** la columna de arreglo es `STRING` con **JSON array válido** (comillas dobles, UTF-8), igual en todas las tablas. Nunca texto plano
   con separadores. La limpieza de texto (1.4) se aplica a cada elemento, no al texto JSON completo.
2. **VDP, parseo único:** `FROM_JSON(NULLIF(TRIM(col), ''), 'ARRAY<STRING>')`. No usar `REGEXP_REPLACE` + `SPLIT` por coma (patrón 2): hoy da el mismo
   resultado que `FROM_JSON` (4.016, 40 y 15 elementos en las 3 columnas donde se usa) porque ningún ítem contiene comas, pero falla si un nombre
   trae coma o comillas.
3. **Texto plano mezclado:** `CASE WHEN TRIM(col) LIKE '[%' THEN FROM_JSON(TRIM(col), 'ARRAY<STRING>') ELSE ARRAY(TRIM(col)) END` (ya se usa en
   `Spin-Offs`, columna `tecnologia`). Mientras silver no esté unificado, es el patrón seguro. **Es transitorio:** la regla 1 es la que rige y el patrón de esta regla no es una alternativa permanente (caso `airtable_vri`: ver 1.12.5).
4. **Elementos:** `TRANSFORM(arr, x -> TRIM(x))` y `FILTER(arr, x -> x <> '')`; arreglo vacío → `NULL`.
5. **Un solo valor (`[0]`):** documentar en el contrato que la columna es de un valor y contar cuántas filas tienen más de un elemento
   (esas pierden información).
6. **Gold:** el producto publica `ARRAY<STRING>`. Se aplana solo en la capa de entrega (cubos) con `ARRAY_JOIN(arr, '; ')`; separador estándar `'; '`
   (el mismo de las columnas LISTA, 1.2). Quitar los corchetes después de `ARRAY_JOIN` (`regexp_replace(…, '\\[|\\]|\"', '')`, como hacen los cubos de
   patentes) indica que algún elemento aún trae JSON anidado: corregir en el origen.
7. **Validación (1.8):** filas con la columna no nula y `FROM_JSON(…)` igual a `NULL` = 0.

```sql
-- Parseo estándar en un VDP (arreglo -> ARRAY<STRING> limpio)
SELECT FILTER(
         TRANSFORM(
           CASE WHEN TRIM(col) LIKE '[%' THEN FROM_JSON(TRIM(col), 'ARRAY<STRING>')
                ELSE ARRAY(NULLIF(TRIM(col), '')) END,
           x -> TRIM(x)),
         x -> x IS NOT NULL AND x <> '') AS col_arreglo
FROM silver_tabla;
```

### 1.6.2 Códigos que parecen números: cuándo son `STRING` (verificado)
**Regla:** un código con letras (`numero_curso`, NRC, teléfonos, notas con letra) es `STRING`. Tipar un código con letras como número **pierde información sin avisar**: esos valores pasan a `NULL`.
Los ceros iniciales, en cambio, son relleno de ancho fijo en todos los casos medidos (ver abajo) y su pérdida es inofensiva si el consumidor trabaja con números.
**Excepción decidida el 2026-11-17:** los **códigos de carrera** (`id_carrera` y `cod_carrera`) y `numero_curso` son siempre `STRING` y conservan su cero, aunque pasen la prueba de abajo.

**Decisión por columna** (sobre bronze, antes de tipar). Sea `n` los valores no nulos, `L` los que contienen algo distinto de dígitos, `.`, `,`, `-` y espacios
(`count_if(col RLIKE r'[^0-9.,\-\s]')`) y `Z` los que empiezan con cero (`count_if(col RLIKE r'^0[0-9]+')`):

| Caso | Decisión |
|---|---|
| `L = 0` (con o sin `Z`) | **Numérica**, salvo los códigos de carrera y `numero_curso` (siempre `STRING`). Si hay ceros iniciales (`Z > 0`) son relleno de ancho fijo: se pierden al tipar y, si algún consumidor los necesita, el texto se reconstruye con `lpad(col, ancho, '0')` |
| `L > 0` y (`L / n ≤ 0,01 %` o `L ≤ 5`) | **Numérica con cuarentena:** se tipa numérica y los `L` valores no numéricos **no se pierden en silencio**: se registran en una tabla de rechazos (tabla, columna, clave, valor) y se informan en la validación (1.8). Suelen ser dato sucio del origen |
| `L > 5` y `L / n > 0,01 %` | `STRING` (es un código) |
| Monto con `$` o separador de miles | Limpiar y tipar numérica (R9) |
| RUT con dígito verificador (`K`) | `rut` y `dv` (R10); no es un número |
| Teléfono | `STRING` |

**Antes de tipar numérica una columna con ceros** se comprueba que no hay colisiones: `count(DISTINCT col)` igual a `count(DISTINCT try_cast(trim(col) AS BIGINT))`. Si son distintos, `1`, `01` y `001` representan
el mismo número: la columna se tipa numérica igual, pero se informa para corregir el origen.

**Ceros de relleno (revisadas el 2026-11-16 las 41 columnas con ceros y sin letras):** 37 no tienen colisiones y miden un ancho fijo (`camp_code` 3, `degc_code` 6, `program` 6, `coll_code` 2, `term_code` 6);
4 mezclan formatos para el mismo número (`shrtckn_seq_numb`: 101 textos → 87 números; `ssbsect_seq_numb`: 116 → 100; `cod_param_230_tipo_salud` y `cod_param_356_bloqueo_bm`). En `gold_dev.estudiante` los identificadores
equivalentes (`numero_seccion`, `id_programa_academico`, `id_unidad_academica`, `id_campus`, `periodo_academico`) ya son `INT`, así que tiparlas `STRING` obligaría a cambiar gold sin aportar nada. **40 quedan numéricas.** La columna `saturn.stvdres.stvdres_code` (ancho 4) es el **código de carrera** y queda `STRING` con su cero. En los VDP el código llega por `govsdav` (`govsdav_pk_parenttab` y `govsdav_value_as_char`, que ya son `STRING` en silver): `Programas Academicos` lo publica como `id_carrera` y `master_data` publica `ID_CARRERA` convertido con `TRY_CAST(… AS INT)` y `COD_CARRERA` como texto, así que **no cambia nada**. **Verificado el 2026-11-17:** hoy `stvdres_code` es `INT` en silver y **pierde el cero** (107 de sus 532 códigos lo llevan, sin colisiones), mientras que `id_carrera` ya es `STRING` con el cero en `gold_dev.estudiante` (`general`, `programas_academicos`), en el legado y en `gold_prod`, y en `govsdav` 108 de 537 códigos de carrera empiezan con cero; un `stvdres_code` numérico no calzaría con `id_carrera`. Las columnas de programa (`sorlcur_program`, `shrdgmr_program`, `smrprle_program`…) no son códigos de carrera: quedan numéricas.

**Por qué el umbral.** En `spriden`, `pidm` tiene 10 valores no numéricos de 515.663 (0,0019 %). Sin umbral, «cualquier letra → `STRING`» convertiría la clave `pidm` en `STRING` en todo Saturn
(lo mismo con `spbpers_pidm`, `spraddr_pidm`, `sprtele_pidm`, `goremal_pidm` y `uc_banner.pers.cod_pers`) y cambiaría el esquema de casi todos los productos Gold. Con el umbral siguen numéricas
y esos pocos valores quedan registrados como rechazos. En tablas chicas un solo valor raro supera el 0,01 % (`smrprle_program`: 1 de 1.025, y es el id del programa, `INT` en gold); por eso también se acepta `L ≤ 5`.

**Lista explícita.** La decisión se registra por columna en el contrato. Lista inicial propuesta: `columnas_codigo_propuesta.csv` (82 columnas: 40 numéricas con ceros de relleno, 15 `STRING` —14 con letras y el código de carrera—, 14 de RUT,
12 numéricas con cuarentena y 1 monto), con el motivo y los VDP que hoy las leen.

**Evidencia (2026-11-16, solo lectura):** de 464 columnas que bronze guarda como texto y silver como número (`saturn`, `buk`, `uc_banner`, `general`, `banner_uc`), **82 tienen letras (41, pierden valores) o ceros iniciales de relleno (41, pierden solo el relleno)**:
`saturn` 55, `buk` 13, `uc_banner` 9, `general` 3 y `banner_uc` 2. Valores perdidos confirmados al comparar no nulos de bronze contra silver (mismo número de filas):

| Columna (silver) | Tipo en silver | No nulos en bronze | No nulos en silver | Perdidos |
|---|---|---|---|---|
| `saturn.sprtele.sprtele_phone_number` | INT | 990.836 | **0** | 990.836 (todos los teléfonos) |
| `saturn.shrtckn.shrtckn_ptrm_code` | INT | 3.809.014 | 3.018.433 | 790.581 |
| `saturn.sfrstcr.sfrstcr_grde_code` | DOUBLE | 3.856.941 | 3.405.581 | 451.360 (notas con letra) |
| `saturn.spraddr.spraddr_street_line3` | INT | 317.191 | 145.133 | 172.058 |
| `saturn.shrtrce.shrtrce_crse_numb` | INT | 333.905 | 251.998 | 81.907 |

Los ceros iniciales se pierden sin dejar `NULL`: `sfrstcr_camp_code` (4.326.584 filas con cero inicial), `sorlcur_camp_code` y `sorlcur_degc_code` (2.120.086), `shrdgmr_degc_code` (626.037),
`sorlcur_program` (893.935) y `shrtrce_crse_numb` (77.426).

**Caso `numero_curso` (decidido: `STRING`).** Es `STRING` en `gold_dev.estudiante.cursos`, en el legado (dev y prod) y en 4 de las 5 fuentes silver (`scbcrse`, `scrsyln`, `shrtckn`, `ssbsect`).
En `cursos`, 9.299 de 43.068 valores (22%) tienen letras, 4.213 empiezan con cero y el resto va rellenado a 3 o 4 dígitos (13.029 y 29.992). La excepción es `shrtrce_crse_numb`,
`INT` en silver: 81.907 valores con letras quedaron `NULL` y los menores de 100 perdieron el relleno. Efecto en `gold_dev.estudiante.transferencias_externas`: el cruce con `cursos` descartaba filas;
el parche actual del VDP (`TRY_CAST(course.numero_curso AS INT) = shrtrce.shrtrce_crse_numb`) da 255.253 filas, equivalentes al legado, pero **sigue sin incluir los cursos con letras**.
Cruzando con el texto original de bronze el resultado sería de unas **331.450 filas**. **Corrección de fondo:** que silver guarde `shrtrce_crse_numb` como `STRING` y que el VDP vuelva
al cruce exacto por texto; el volumen de la tabla subirá, así que hay que avisar a quienes la consumen.

## 1.7 Claves, duplicados e integridad
- Toda tabla silver define su **clave** (en SCD2: `(id, __START_AT)`); no nula, con el formato del origen, sin repetirse entre filas vigentes.
- Si la tabla es SCD2, toda comparación contra bronze se hace sobre `__END_AT IS NULL`; un conteo mayor que bronze es esperable.
- Claves compuestas con `CONCAT`: devuelve `NULL` si una parte es `NULL`. Silver entrega las partes limpias; los consumidores usan
  `concat_ws` o `COALESCE`.
- **Integridad referencial:** las columnas que apuntan a otra tabla se validan; el resultado se informa y las huérfanas no se eliminan.
- **Tablas referenciadas que no se ingieren:** antes de validar se inventarían las tablas a las que apuntan las referencias y se decide si se cargan; una referencia 100 % huérfana suele indicar una tabla de origen no ingerida (caso Airtable: 20 % de referencias huérfanas, ver 1.12.7).
- **Ids repetidos en bronze:** si bronze repite un id, se confirma con Ingeniería si son versiones o duplicados reales antes de cargar (caso Airtable: 4 tablas, ver 1.12.6).
- **Columnas de auditoría de silver.** Hoy son heterogéneas (medido el 2026-11-30 en las 387 tablas de `silver_dev` que no son `stg_*`: `fecha_actualizacion_silver` en 273, `fecha_ingesta_silver` en 168, `fecha_creacion_silver` en 105, `fecha_sync` en 39, y `__START_AT`/`__END_AT` en 36 tablas; **verificar**: solo Airtable tiene 37 tablas SCD2 en silver); **ninguna tiene `fuente_origen` ni fechas de origen**. Propuesta (**por confirmar con Ingeniería**): toda tabla de silver trae `fecha_creacion_silver` (fecha de la primera carga a silver; origen **por definir**; en SCD2 equivale al `__START_AT` de la primera versión) y `fecha_actualizacion_silver`, y las SCD2 además `__START_AT` y `__END_AT`; la fecha de ingesta de bronze (hoy `_ingested_at` en 48 y `fecha_ingesta_bronze` en 168 de 395 tablas) se conserva en bronze. Las columnas `fuente_origen`, `fecha_creacion_origen`, `fecha_actualizacion_origen`, `fecha_creacion` y `fecha_actualizacion` son **de Gold**: las agrega el VDP.

## 1.8 Validación posterior a la carga (criterios de aceptación)
Un job por tabla y columna de texto de silver, sobre filas vigentes, que cuente las filas que incumplen y falle o alerte si > 0:

| Requisito | Condición medible (debe ser 0) |
|---|---|
| R1, R2 | `c RLIKE '^\\s'`; `c RLIKE '\\s$'`; `c RLIKE '\\S[^\\S\\n]{2,}\\S'` (no marca saltos de línea dobles permitidos en LARGA) |
| R3 | `\n`, `\r`, `\t` en CORTA, LISTA y claves; `\r` en cualquier columna |
| R4 | en columnas LARGA, saltos de línea distintos de `\n` (`\r`, `U+0085`, `U+2028`, `U+2029`) |
| R5 | caracteres de control, caracteres extraños (`\p{Cf}`, `\p{Co}`, `\p{Cn}`, `U+FFFD`, emojis y pictogramas (`U+1F000–U+1FAFF`, `U+2600–U+27BF`, `U+2B50`, `U+2B55`, `U+FE00–U+FE0F`)), espacios Unicode raros |
| R6 | `c <> normalize(c, NFC)` (UDF) |
| R7 | mojibake: `Ã` seguida de un carácter `U+0080–U+00BF` o de los que cp1252 pone en esa zona (`‘ ’ “ ” • † ‡ ˆ ‰ Š Œ Ž Ÿ ™`, caso `Ã‘` por `Ñ`), `Â` más espacio o `U+00A0`, y `â€`. **Probar con casos de `Ñ`, `É`, `Ó`, `í`, `à` antes de adoptarlo** |
| R8 | `''` y valores de la lista 1.5 |
| R9 | fechas y números que no convierten (con contador de rechazos); **columna tipada como número cuyos no nulos en silver son menos que los de bronze, descontando los valores de la lista 1.5 y los que están en la tabla de rechazos** (el resto debe ser 0; el valor que pierde un `TRY_CAST` y no está en rechazos es un defecto) |
| R10, R11 | formato inválido (contador, no necesariamente 0); R11 solo si se adopta la propuesta |
| R13 | clave nula, sin formato de origen o repetida entre filas vigentes |
| R14 | tablas `stg_*`/`*_test` y columnas de legado en el esquema final (las columnas 100% nulas solo se informan) |
| R12 | nombres de columna que no cumplen `^[a-z][a-z0-9_]*$`, salvo `__START_AT` y `__END_AT` |
| R15 | tablas sin las columnas de auditoría de silver (1.7) |
| R17 | viñetas distintas de `- ` (`• ● ▪ ➢ ·` al inicio de línea, glifos `U+F0B7`, `U+F0D8`, `U+F0A7`, `U+F0FC`) y repeticiones `- - ` |
| R16 | columna de arreglo no nula con `FROM_JSON(…, 'ARRAY<STRING>')` igual a `NULL`; columnas de arreglo con texto plano sin corchetes |

Reportar además por tabla: filas en bronze vs filas vigentes en silver, y columnas cargadas vs contrato. **Contadores de limpieza:**
por tabla y columna, cuántos valores cambiaron en cada paso de 1.4 (en especial el paso 2, caracteres extraños eliminados), medidos sobre el valor de bronze.

**Límites de esta validación y quién la opera (propuesta, por confirmar con Ingeniería):**
- Estos criterios miden contra las mismas reglas que aplica la limpieza, así que no detectan una regla mal definida (por ejemplo un rango Unicode que borra un dato legítimo). Por eso, además, cada tabla nueva se revisa con una **muestra de valores cambiados leída por una persona** (sin llevarla al chat ni a documentos).
- **Falla** = la tabla no se promueve a `silver_prod` (R1 a R9, R12 a R14, R16, R17 distinto de 0). **Alerta** = se registra y se informa sin bloquear (R10, R11, columnas 100 % nulas, referencias huérfanas).
- Dueño del job y frecuencia: Ingeniería, en cada carga. El job es idempotente (recalcula sobre las filas vigentes) y un fallo en una tabla no detiene las demás.

## 1.9 Gobierno de las reglas
- Las listas (nulos disfrazados, columnas LARGA/LISTA, columnas excluidas) viven en archivos versionados junto al contrato.
- Toda excepción a una regla se registra con tabla, columna, motivo y quién la aprobó.
- Cambios a estas reglas pasan por revisión de Ingeniería y de la Dirección de Datos.
- **Producción no lee de desarrollo:** se revisa el linaje y se avisa cuando un objeto de `_prod` lee de `_dev` (caso: ver 1.12.8). Cómo se promueve una tabla de `silver_dev` a `silver_prod` y qué versión de las reglas lleva: **por definir con Ingeniería**; mientras tanto las listas de 1.9 deben ser iguales en ambos ambientes.
- **Tabla de rechazos (propuesta):** guarda tabla, columna, clave y **motivo**; el valor original solo se guarda en columnas que no son identificadores personales. Para RUT, teléfonos, correos y nombres no se guarda el valor (se puede recuperar desde bronze con la clave). Vive en un esquema de gobernanza, con acceso restringido y una retención definida por Gobierno de Datos.
- **Versión de las reglas:** este documento lleva fecha y las listas llevan versión; una carga registra con qué versión corrió.

### 1.9.1 Transición: cambios de silver que pueden romper consumidores
Todo cambio de tipo, formato o nombre en una columna de silver que ya consumen VDP, vistas o cubos se hace en cuatro pasos, no en uno:
1. **Análisis de impacto previo** (solo lectura): qué VDP, vistas y cubos leen la columna y cómo (`CAST`, `SPLIT`, `COALESCE`, comparaciones con literales). Es obligatorio antes de aplicar la regla. Lo aprueba Ingeniería junto con el dueño de cada consumidor; sin esa aprobación no se pasa al paso 2.
2. **Publicar lo nuevo sin quitar lo antiguo:** la columna o el tipo nuevo convive con el original. Un cambio de **tipo en la misma columna** no puede convivir: se publica una columna con otro nombre, o una vista de compatibilidad con el tipo anterior.
3. **Migrar los consumidores** y validarlos con conteos contra la versión anterior (`contraste-tablas`).
4. **Retirar lo antiguo** solo cuando no haya lecturas en `system.access.table_lineage` ni en el historial de consultas durante 30 días (plazo propuesto). El linaje de Unity Catalog puede estar incompleto (1.12.8): se avisa además a los dueños de los consumidores. **Reversión:** mientras no se retire, volver atrás es apuntar de nuevo al original; después del retiro, restaurar con `RESTORE` de Delta.
5. **Renombre final** (solo cuando una columna nueva toma el nombre de la original, como `rut_numero` → `rut`): es un cambio rompiente aparte, con su propio análisis de impacto, porque un consumidor rezagado que siga partiendo `rut` por `-` recibiría `NULL` sin error.

**Verificado el 2026-11-16 sobre los 40 VDP actuales de `Build` y `Productos_Refinados`** (111 tablas silver, 1.601 referencias a columnas):
- **RUT (R10):** 15 VDP obtienen el `dv` con `SPLIT(rut,'-')[1]` (o `SUBSTRING_INDEX`). Si silver reemplaza la columna combinada por `rut` y `dv`, `dv_academico` queda en `NULL` **sin error**. Por eso silver publica el RUT separado junto a la
  columna original hasta migrar esos VDP. Como la combinada ya se llama `rut`, las columnas nuevas se llaman `rut_numero` y `dv` durante la transición; al retirar la original se renombra `rut_numero` a `rut`. Fuentes: `dtd__patentes.personas.rut` (19.442 filas), `dtd__licencias.personas.rut`, `dtd__proyectos.personas.rut` y `dtd__spinoff.personas.rut` (10.930 c/u),
  `portafolio.users.rut` (32.179) y los arreglos `pa_rut` de `dinv__subnac__gestion` (38.124 y 15.086).
- **Códigos (1.6.2):** con la decisión revisada (ceros de relleno → numérica) solo cambian los códigos con letras: `Notas` (`calificacion` gana 451.360 notas con letra), `Estudiantes_Personas` (teléfono y dirección dejan de perderse)
  y `Transferencias Externas` (vuelve al cruce por texto). `master_data` y `Planes de Estudios` no cambian porque sus códigos de programa y facultad siguen numéricos. Los códigos de carrera (`id_carrera`, `cod_carrera`) siguen como hoy: `STRING` en silver (`govsdav`), e `id_carrera` se convierte con `TRY_CAST` solo al publicar; ningún VDP cambia por ellos.
- **Nulos disfrazados (1.5):** cambian resultados en pocas filas (9.345 valores de Portafolio en 4 VDP; 31 filas en `Proyectos`; 42 correos).
- **Sin impacto detectado en los 40 VDP:** fechas como `DATE` (todos los VDP usan `TRY_CAST(… AS DATE)`), arreglos JSON (`FROM_JSON`; verificar `Proyectos`, que usa `FROM_JSON` sobre `instrumento` en texto plano), saltos de línea, viñetas, NFC y tablas `stg_*`.
- **Emojis y claves de cruce:** quitar emojis cambia valores que sirven de filtro o de unión (`Internacional ✈️` pasa a `Internacional`) y la limpieza de caracteres de control puede cambiar claves con delimitadores (`gorsdav_pk_parenttab`): se tratan con los pasos 1 y 3, no como cambio sin impacto.
- **Alcance de esta verificación:** cubre los 40 VDP de `Build` y `Productos_Refinados`; **no** cubre vistas, cubos ni clientes externos (`pa`, `saga`, `sipa`), que se revisan en el paso 1 antes de aplicar.
- **Verificación con datos de las definiciones revisadas (2026-11-17):** se ejecutaron con valores reales de bronze las expresiones de los VDP que dependen de columnas cuyo tipo cambia. **Ninguna falla: las definiciones de este documento no rompen la ejecución de ningún VDP actual de `Build` ni de `Productos_Refinados`.**
  Los únicos cambios son de tipo de salida (`id_tipo_admision`, `telefono`, `departamento`) y de valores (notas con letra en `Notas`/`secciones_registradas`: +451.360; `ST` en `master_data`: 8.297 filas de `-1` a `0`), todos identificados y detallados en el informe de impacto.

## 1.10 Plantilla SQL de limpieza (referencia, no ejecutada)
```sql
-- c = columna de texto cualquiera
WITH paso1 AS (
  SELECT regexp_replace(                                                              -- paso 3: espacios Unicode -> espacio
           regexp_replace(                                                            -- paso 2c: eliminar el resto de extraños
             regexp_replace(                                                          -- paso 2a: colapsar viñetas seguidas
               translate(                                                             -- paso 2b: glifos Symbol -> Unicode
                 regexp_replace(                                                      -- paso 2a: viñetas en medio del texto -> ' - '
                   regexp_replace(                                                    -- paso 2a: viñetas al inicio de línea -> '- '
                     regexp_replace(regexp_replace(c, r'\r\n?|[\x{0085}\x{2028}\x{2029}]', '\n'), r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F-\x9F]', ''),  -- saltos a \n y paso 1: control
                     r'(?m)^[ \t\x{00A0}]*[\x{2022}\x{2023}\x{2043}\x{2219}\x{25CF}\x{25CB}\x{25E6}\x{25A0}\x{25A1}\x{25AA}\x{25AB}\x{26AB}\x{27A2}\x{27A4}\x{2794}\x{279C}\x{2713}\x{2714}\x{00B7}\x{F0B7}\x{F0A7}\x{F0A8}\x{F0D8}\x{F0FC}\x{F739}][ \t\x{00A0}]*', '- '),
                   r'[ \t\x{00A0}]*[\x{2022}\x{2023}\x{2043}\x{2219}\x{25CF}\x{25CB}\x{25E6}\x{25A0}\x{25A1}\x{25AA}\x{25AB}\x{26AB}\x{27A2}\x{27A4}\x{2794}\x{279C}\x{F0B7}\x{F0A7}\x{F0A8}\x{F0D8}\x{F739}][ \t\x{00A0}]*', ' - '),
                 '\uF061\uF062\uF067\uF044\uF06C\uF06D\uF070\uF077\uF02D\uF02B\uF03D\uF0A3\uF07E\uF020\uF028\uF029\uF02C\uF02E\uF02F',
                 'αβγΔλμπω-+=≤~ (),./'),
               r'(- ){2,}', '- '),
             r'[\p{Cf}\p{Co}\p{Cn}\x{FFFD}\x{FE00}-\x{FE0F}\x{1F000}-\x{1FAFF}\x{2600}-\x{27BF}\x{2B50}\x{2B55}]', ''),
           r'[\x{00A0}\x{2000}-\x{200A}\x{202F}\x{3000}]', ' ') AS c1
  FROM bronze_tabla
)
SELECT
  CASE WHEN lower(nullif(regexp_replace(c1, r'^\s+|\s+$', ''), '')) IN
         ('n/a','na','null','none','nan','undefined','-','--','.','sin dato','sin datos','s/i','nd','n/d','#n/a')
       THEN NULL ELSE nullif(regexp_replace(c1, r'^\s+|\s+$', ''), '') END AS c_limpio
FROM paso1;

-- CORTA, sobre c_limpio
regexp_replace(c_limpio, r'\s+', ' ')
-- LARGA, sobre c_limpio
regexp_replace(regexp_replace(regexp_replace(c_limpio, r'\r\n?', '\n'), r'\t', ' '), r'[ ]{2,}', ' ')
-- LISTA
regexp_replace(regexp_replace(c_limpio, r'\s*[,;]?\s*[\r\n]+\s*', '; '), r'^(;\s*)+|(;\s*)+$', '')
```
La plantilla no aplica NFC (paso 4) ni RUT, correo o teléfono (1.6). NFC no existe como función nativa de Spark SQL (**verificar**): aplicarlo con una UDF de Python (`unicodedata.normalize('NFC', s)`).

## 1.11 Evidencia: qué muestra la revisión de los demás esquemas
Medido sobre `silver_dev` (columnas de texto con datos que tienen al menos un problema de limpieza):

| Esquema | Columnas de texto en silver | Con problemas | % |
|---|---|---|---|
| `uc_banner` | 134 | 71 | 53% |
| `portafolio` | 54 | 21 | 39% |
| `buk` | 844 | 150 | 18% |
| `general` | 66 | 11 | 17% |
| `cddoc_plataforma` | 132 | 21 | 16% |
| `decretos` | 126 | 11 | 9% |
| `saturn` | 485 | 34 | 7% |
| `banner_uc` | 27 | 1 | 4% |

Conclusiones que justifican un esquema general:
1. **Silver no limpia hoy en ningún esquema.** En `uc_banner`, `portafolio`, `buk`, `general` y `decretos` hay más columnas con problemas en
   silver que en bronze. Los problemas son los mismos en todos: espacios, saltos de línea, espacios Unicode, nulos disfrazados, mojibake.
2. **Los problemas son transversales:** espacios al final en 145 columnas de silver; al inicio en 106; saltos de línea en 46; espacios
   Unicode en 81; valores tipo "null" en 105; cadenas vacías en 76; mojibake en 21; caracteres de control en 14.
3. **RUT sin convención única:** `decretos` trae `rut_empleado` más `rut_empleado_con_dv` (sin columna `dv` aparte);
   `buk.decrees_requests.rut_empleado` mezcla 41.830 con guion y 104.730 solo dígitos; `portafolio.users.rut` viene con puntos en 32.175
   de 32.177 filas y 2.897 con `k` minúscula; `cddoc_plataforma.asesorias_ua.contraparte_rut` viene con guion.
4. **Correos con mayúsculas:** `buk.employees.email` (39.844 de 278.268), `general.goremal.goremal_email_address` (4.757 de 299.568).
5. **Fechas como texto:** `buk` 103 columnas, `decretos` 19, `saturn` 18; algunas mezclan formatos (`buk.current_job.project`,
   `portafolio.activity_instance_field_values.value`). **Números como texto:** `saturn` 57, `buk` 46, `banner_uc` 16, `uc_banner` 10, `decretos` 9
   (años, `sfrstcr_crn`, `nota_titul`...).
6. **Tablas de paso dentro de silver:** 64 de las 65 tablas que existen en silver y no en bronze son `stg_*` (`buk` 29, `portafolio` 13,
   `uc_banner` 12, `general` 6, `banner_uc` 2, `decretos` 2). Duplican columnas y filas; separarlas del esquema final.
7. **Columnas 100% nulas** (solo informativo; se conservan, ver 1.3; incluye duplicados `stg_*`): `saturn` 372, `buk` 244, `uc_banner` 108, `general` 38, `decretos` 22, `portafolio` 17, `cddoc_plataforma` 11.
8. **Casos de cadena vacía y nulos disfrazados al 100%:** `buk.employees_job.role_requirements` (231.637 filas con `''`),
   `buk.employees.certificado_escolaridad`, `certificado_fonasa_isapre`, `cv` (≈100% con valor tipo "null").
9. **Mojibake presente en silver:** `buk.decrees_dn_current.glosa_decreto` (4%), nombres y apellidos de empleados (1%), `buk.licence.medic_name`.
10. **Caracteres de control:** `general.gorsdav.gorsdav_pk_parenttab` (88% de la muestra; probable clave con delimitador), `saturn.spraddr`.
11. **Bronze vs silver:** de 155 tablas con pareja, 127 tienen el mismo número de filas. `saturn` descarta 344 de 1.457 columnas de
    bronze (24%), `cddoc_plataforma` 68 de 342 (20%), `general` 38 de 105 (36%); Airtable descarta el 85 % de las columnas de texto (ver 1.12.1).
12. **Arreglos como texto (verificado 2026-11-16):** 24 columnas de arreglo usadas por 11 VDP; en silver son `STRING` con JSON válido (0 inválidos
    en las tablas finales) y los VDP las convierten con `FROM_JSON`, salvo 3 columnas que usan `REGEXP_REPLACE` + `SPLIT` (ver 1.6.1). El mismo
    campo llega como JSON en una tabla y como texto plano en otra.
13. **Caracteres extraños que la limpieza anterior no cubría** (guion suave, marcas bidireccionales, uso privado y `�` medidos en 6 columnas de texto largo; emojis medidos en las 2.704 columnas de Airtable): guion suave en 99 filas de
    `buk.decrees_dn_current.glosa_decreto`; marcas bidireccionales en 22 filas de `dac_concursos_postulaciones.referencias_bibliograficas`;
    uso privado (viñetas de Word) en 44 filas de `dtd_proyectos_adjudicados.resumen_del_proyecto`, 101 de `dinv_subnac_gestion_postulaciones_proyectos.proyecto_abstract`
    y 6 de `cddoc_plataforma.sesiones_asesorias.descripcion`; `�` en 10 y 1 filas; emojis en Airtable: `✈️` 2.358 veces en `tipo_fondo` y `🔴` 54 en `etica_observaciones` (ver 1.4).
14. **Viñetas inconsistentes y glifos de Word (Airtable, 2026-11-16):** se mezclan `·` (31.622), `•` (12.161), `●` (1.160), `▪`, `⁃`, `➢`, `∙` y glifos de Wingdings (`U+F0B7`, `U+F0D8`,
    `U+F0A7`, `U+F0FC`); además `U+F061`, `U+F062`, `U+F077` y similares son letras griegas y símbolos de la fuente Symbol, no basura (ver 1.4, pasos 2a y 2b).
15. **Códigos tipados como número en silver (verificado 2026-11-16):** 82 columnas (`saturn` 55, `buk` 13, `uc_banner` 9, `general` 3, `banner_uc` 2) pierden letras (41) o ceros iniciales de relleno (41, inofensivos); `sprtele_phone_number` queda
    100% nulo en silver (990.836 teléfonos) y `shrtrce_crse_numb` pierde 81.907 valores (ver 1.6.2).

Límites: las tablas de más de 300.000 filas (p. ej. `saturn`, `portafolio.activity_instance_field_values`) se midieron en muestra;
los conteos incluyen las tablas `stg_*`; no se revisó `_prod`; no se validó el dígito verificador ni catálogos contra valores del negocio;
2 tablas de `portafolio` (`eventos_academicos_con_valores_multiples` y `sin_valores_multiples`) no se pudieron leer por permisos.

---

## 1.12 Aplicación a Airtable (`airtable`, `airtable_vri`)
Detalle por tabla y columna del caso Airtable, con su evidencia y sus excepciones. Las reglas son las de 1.1 a 1.9.

### 1.12.1 Alcance y estado actual (Airtable)
- `bronze_dev.airtable_vri` y `silver_dev.airtable_vri`: 36 tablas en bronze y 37 en silver (medido el 2026-11-30; la de más sería `roles_rcer_manual_test`, **verificar**) (streaming tables, con tablas `__materialization_*` y
  `event_log_*` internas que se excluyen). `airtable` (en ambos catálogos): `auxiliar_email` y tablas auxiliares.
- Bronze: 2.354 columnas de texto. Silver: **344** (15%); descarta 2.010 columnas de texto (85 %) sin criterio documentado (ver 1.12.2). Contando columnas de todos los tipos, bronze tiene 3.024 y silver 529 (medido el 2026-11-30).
- Hallazgos en 718 de 2.704 columnas de texto. En las 327 columnas presentes en ambos lados, silver solo corrige parte de los espacios al
  inicio y al final (19 de 31 y 23 de 43); el resto pasa intacto: saltos de línea, tabs, espacios Unicode, caracteres de control,
  comillas tipográficas, `U+FFFD` y tildes descompuestas.

| Problema | Columnas afectadas (total / en silver) |
|---|---|
| Espacios al final | 421 / 20 |
| Espacios dobles | 413 / 32 |
| Espacios al inicio | 257 / 12 |
| Saltos de línea | 226 / 24 |
| Espacios Unicode raros | 207 / 36 |
| Comillas y guiones tipográficos | 188 / 22 |
| Tildes descompuestas (NFD) | 165 / 20 |
| Tabulaciones | 92 / 14 |
| Nulos disfrazados | 90 / 17 |
| Caracteres de control | 35 / 8 |
| Cadena vacía | 36 / 1 |
| Carácter de reemplazo `�` | 13 / 2 |
| Mojibake | 10 / 0 |

### 1.12.2 Contrato de columnas (Airtable)
- Definir el contrato por tabla: hoy no hay evidencia escrita de qué se descarta ni por qué. Casos extremos:
  `dac_concursos_postulaciones` (314 columnas en bronze, 8 en silver), `dtd_proyectos_adjudicados` (241 → 30),
  `dinv_subinter_consolidado` (244 → 38), `dac_concursos_proyectos` (213 → 24).
- Las 11 columnas 100% nulas de Airtable (incl. 2 en `auxiliar_email`) **se conservan** (ver 1.3): pueden recibir datos después.
- Excluir: las columnas `borrar_*` / `_borrar_*` (legado; **verificar** con negocio),
  y las que no son dato: `formato_correo`, `formato_correo_concedida`, `verificacion_correo`, `fecha_cierre_concurso_para_mail`,
  `link_nueva_evaluacion`, `link_nuevo_miembro_de_equipo`, `link_nueva_postulacion`.
- Tablas que no son datos o son de prueba: `silver_dev.airtable_vri.roles_rcer_manual_test`, y en `silver_dev.airtable`:
  `proyectos`, `dinv__subnac__gestion_roles` y `dtd__licencias_organizaciones` (solo traen `num_affected_rows` y `num_inserted_rows`).
  **Verificar** con Ingeniería qué son; `stg_auxiliar_email` es una tabla de paso.
- Silver agrega `__START_AT`/`__END_AT` (SCD2) y no tiene `_ingested_at` (bronze sí). **Verificar** si se agrega o se deriva de `__START_AT`.
- Un cambio de tipo bronze → silver hoy: `DOUBLE` → `STRING` en `dinv_subnac_gestion_postulaciones_proyectos`. Revisar.

### 1.12.3 Clasificación de columnas con saltos de línea (Airtable)
Archivo: `columnas_texto_largo.csv` (202 columnas con saltos de línea).

| Clase | Columnas | Criterio |
|---|---|---|
| CORTA | 102 | Aplanar con espacio |
| LARGA | 95 | Conservar `\n` |
| LISTA | 5 | `; ` (ver abajo) |

- 146 columnas se clasificaron por largo medido; **56 quedaron "propuesta por nombre"** (31 LARGA y 25 CORTA) y requieren revisión
  de la Dirección de Datos antes de producción. Son columnas con largo intermedio; el riesgo es dejar `\n` en una etiqueta (rompe
  joins y exportes) o aplanar un texto que sí tenía párrafos.
- Decisiones ya tomadas sobre casos dispares: 4 títulos con máximo muy alto → CORTA (`titulo_del_proyecto` y `proyecto_nombres_er` en
  `dac_concursos_postulaciones`, `ie_nombre`, `proyecto_titulo`); 3 observaciones con mediana baja → LARGA (`observacion`, `_royalty`,
  `costos_proxima_accion`).
- **LISTA:** `palabras_clave`, `proyecto_palabras_claves`, `etica_observaciones`, `proyecto_observaciones`,
  `tipos_de_reportes_a_solicitar`. Ya traen comas o `;` en muchas filas (ej. `palabras_clave`: 10.020 de 11.230 con separador y salto);
  por eso el aplanado absorbe el separador. En silver solo existe `proyecto_palabras_claves`.
- Columnas que deben ser CORTA aunque hoy tengan `\n` (ejemplos): `titulo_proyecto_` (100% de las filas), `id_proyecto`,
  `codigo_proyecto`, `codigo_agencia`, `monto_subsidio_recibido_total`, `formato_correo`.
- ENLACE: `link_*`, `documento_*`, `sharing_link`, `*_cartas`, `*_propuesta`; excluirlos de los checks de `?` entre letras y de NFD
  (falsos positivos).

### 1.12.4 Nulos y codificación (Airtable)
- Silver introduce valores tipo "null"/"N/A" en 12 columnas donde bronze no los tenía (ej. `marca_from_postulacion_proyecto_asociado_`:
  52.554 de 59.321 filas): corregir la transformación que los genera.
- En bronze: `rut_director_alterno` (43.592 de 48.202 filas) y `apellido_nombre_director_alterno` (35.409 de 55.756) con valores de
  este tipo; `dtd_proyectos_investigadores_por_proyecto.nombre_completo` vacío en 1.696 de 2.265 filas.
- Mojibake solo en bronze, en 3 tablas: `dinv_subinter_roles` (`proyecto_propuesta`: 68 filas), `dinv_subinter_consolidado`
  (`proyecto_propuesta`, `proyecto_cartas`) y `dtd_proyectos_investigadores_por_proyecto` (`nombre_completo`, 1 fila). Señal de un
  problema de codificación en la ingesta.
- **Emojis (verificado en las 2.704 columnas de texto, 2026-11-16):** `✈️` en 2.358 valores de 4 columnas de `tipo_fondo` (el valor `Internacional ✈️`, 1.260 filas en silver),
  `🔴` en 54 de `etica_observaciones`, y `⚫ ♣ ✏ ☉` en `proyecto_abstract` y `resumen_del_proyecto`. Se eliminan (regla 1.4); la etiqueta de `tipo_fondo` pasa a `Internacional`.
- **Viñetas y glifos de Word (verificado en las 2.704 columnas, 2026-11-16):** 19 tablas con viñetas o caracteres de uso privado. Las columnas con más casos son
  `dinv_subinter_personas.nombre_y_concursos_de_proyectos_con_if_pendientes` (14.514), `dac_concursos_postulaciones.referencias_bibliograficas` (2.684) y `objetivos_especificos` (1.628),
  y `dinv_subnac_gestion_postulaciones_proyectos.proyecto_abstract` (1.592, donde además hay letras griegas de la fuente Symbol). Se unifican a `- ` y se traducen según 1.4 (pasos 2a y 2b).

### 1.12.5 Formatos estándar (Airtable)
- **RUT:** 74 columnas con datos; 19 mezclan formatos (con guion, con puntos, sin guion, `k` minúscula). Casos grandes:
  `dac_concursos_postulaciones.rut_er` (1.322 con puntos, 286 sin guion, 536 con `k`), `rut_c_1`, `dinv_subinter_consolidado.rut_ir`
  (696 sin guion), `dtd_proyectos_postulaciones.rut_director_alterno` (solo 4.170 de 48.202 con formato estándar). Todas deben
  terminar en `rut` (solo dígitos) + `dv` aparte, **siguiendo la transición de R10 y 1.9.1**: se publican `rut_numero` y `dv` junto a la columna original y esta no se retira hasta migrar los consumidores. Usar `rut_estandar` como fuente cuando exista; en bronze viene casi siempre como
  `NNNNNNNN-D`, así que basta separar en el guion. `pa_rut_from_roles` (silver) tiene 10.835 de 16.468 filas con más de un RUT.
- **Correos:** 70 columnas con datos; solo 22 cumplen formato en ≥90% de sus filas. Mayúsculas (`dac_concursos_personas.email`: 192;
  `verificacion_correo`: 22.003), varios correos en un campo (`e_mail_c_1`: 506; con R11, el primero va en la columna principal y los demás en un arreglo, por confirmar). 28 columnas con arroba no calzan porque son
  arreglos o lookups serializados.
- **Teléfonos:** 10 columnas, mayoritariamente válidas; `telefono_de_contraparte` tiene 132 casos con letras.
- **Fechas en texto (20 columnas):** `dd/MM/yyyy` en `texto_fecha_cierre_real` y las `borrar_*`; `yyyy-MM-dd` en las `*_ano_mes_dia_`.
  `fecha_de_publicacion_final_ano_mes_dia_` mezcla ambos formatos (5.441 ISO y 1 `dmy`).
- **Números en texto:** 7 columnas (años, `duracion`, `monto_total_uc_pecuniario_aprobado_del_proyecto`) y montos con `$`/`%` o separador
  de miles (`monto_subsidio_recibido_total`, `aporte_del_fondo_para_uc_desarrollador_`).
- **Arreglos y JSON serializados:** 587 columnas (`created_by`, `multiples_postulaciones`, lookups `*_from_*`). Conservar el texto en
  bronze. En silver quedan como `STRING` con JSON válido y el VDP las convierte con `FROM_JSON` (regla 1.6.1); ya es así en las tablas
  `dtd__*` y `dinv__*` que usan los VDP. En `airtable_vri` esas columnas llegan sin corchetes (p. ej. `dac_concursos_concursos.instrumento`,
  8.214 de 8.214 filas): unificar al formato JSON (regla 1 de 1.6.1); el patrón de la regla 3 solo vale mientras tanto.

### 1.12.6 Claves, duplicados y SCD2 (Airtable)
- Todas las tablas `airtable_vri` tienen `id` con formato `rec[A-Za-z0-9]{14}`, sin nulos. Excepción: `auxiliar_email.id` no es un
  ID de Airtable (8 de 8 sin formato `rec`).
- Silver es SCD2, por eso tiene más filas que bronze (ej. `dac_concursos_proyectos`: 921 en bronze, 7.874 en silver) y los IDs se
  repiten: es esperable. Solo 5 de las 36 tablas con pareja tienen igual número de filas; comparar sobre `__END_AT IS NULL`.
- **Bronze repite IDs** en 4 tablas (`dac_concursos_aux`, `dinv_subinter_aux`, `dinv_subinter_categorias`,
  `dinv_subinter_instrumentos`; ej. 205 filas para 71 IDs). Confirmar con Ingeniería si son versiones o duplicados reales antes de cargar.
- Los checks de variantes por mayúsculas en `id` son falsos positivos (los IDs de Airtable distinguen mayúsculas).
- `auxiliar_email`: nombres de columna en mayúsculas (`ID`, `RUT`, `EMAIL`) en bronze y silver, minúsculas en `stg_auxiliar_email`;
  unificar a minúscula.

### 1.12.7 Integridad referencial (Airtable)
De 6,78 millones de referencias a otros registros (linked records) en bronze, **1,35 millones (20%)** apuntan a un `rec…` que no existe
en las tablas cargadas: 316 columnas y 30 tablas. Varias están 100% huérfanas (`dtd_proyectos_postulaciones.convocatorias`,
`categoria_ocde`, `dac_concursos_postulaciones.disciplina`, `unidad_academica_er`, `facultad_er`, `dtd_proyectos_adjudicados.convocatoria`).
Causa probable (**verificar**): tablas de la base Airtable que no se ingieren (convocatorias, disciplinas, unidades académicas,
personas externas). Regla: inventariar las tablas de Airtable referenciadas y decidir si se cargan. Detalle:
`integridad_referencial_bronze.csv`.

### 1.12.8 Consumo aguas abajo (cubos y vistas) (Airtable)
- Revisadas las definiciones de 20 vistas que mencionan "airtable". **Ningún cubo lee `airtable` ni `airtable_vri` directamente**: leen
  tablas gold de `gold_dev.academico` con una columna `id_airtable`. Por linaje (puede estar incompleto), los consumidores directos de
  `airtable_vri` son `gold_dev.vri_test.estamentos_*`, `reporte_vri.reporte_roles_por_centro` y `reporte_roles_por_centro`.
- Los cubos cruzan por `rut` y por `id_airtable`, **no por título ni nombre**; `proyecto_titulo` solo se selecciona. Aplanar títulos no
  rompe joins; el riesgo es el formato del RUT y los espacios en `id`.
- Varios cubos arman claves con `CONCAT(id, rut, id_airtable)`: limpiar antes y usar `concat_ws`.
- El repo `sqlassets` solo tiene 2 `.sql` (`estudiantes_vigentes_matematicas`, `vista_prueba_notificaciones`); el resto de las vistas
  vive en Unity Catalog. Los cubos de proyectos y patentes dependen de `silver_dev.dtd__*`: si la migración los mueve a
  `airtable_vri`, repetir esta revisión.

## 1.13 Pendientes antes de pasar a producción
1. Contrato de columnas por tabla (1.12.2) y definir si se agrega `_ingested_at` a silver.
2. Revisar las 56 columnas "propuesta por nombre" de `columnas_texto_largo.csv`.
3. Confirmar con negocio: lista de nulos disfrazados, estándar de teléfono, destino de las columnas `borrar_*`.
4. Aclarar con Ingeniería: tablas de resultado de MERGE y de prueba (1.12.2), IDs repetidos en bronze (1.12.6), tablas de Airtable no
   ingeridas (1.12.7).
5. Corregir el mojibake de las 3 tablas (1.12.4): se corrige en la ingesta a bronze (1.6) o, si el dato ya viene roto, en el origen; y corregir los nulos que silver introduce en 12 columnas.
6. Avisar: `gold_prod.views.vista_prueba_notificaciones` lee `silver_dev.airtable.auxiliar_email` (producción apuntando a desarrollo).
7. Corregir en gold el RUT de `academico.patente`, que guarda `NNNNNNNN-D` en vez de la convención de dígitos más `dv` aparte.
8. Límites de la auditoría: no se validó el dígito verificador del RUT (solo formato) ni catálogos contra valores del negocio; los
   conteos de silver incluyen todas las versiones SCD2.

**Pendientes generales que salen de unificar el documento:**
9. Confirmar con Ingeniería la lista de columnas de auditoría de silver (1.7).
10. Decidir la regla de correos con varias direcciones por celda (R11).
11. Confirmar que la norma de esquema en singular y tabla en plural queda limitada a Gold (R12).
12. Definir el nombre final de cada columna de RUT (hay 74 en Airtable, con nombres como `rut_er` o `rut_c_1`) y cómo se empareja su `dv`; y confirmar la transición del RUT (`rut_numero` y `dv` junto a la original) con los 15 VDP que hoy sacan el `dv` con `SPLIT` (1.9.1).
13. Verificar cifras que no cuadran a simple vista: 2.704 columnas de texto frente a 2.354 + 344 = 2.698 (1.12.1); `13.029 + 29.992` frente a los 43.068 de `cursos` (1.6.2); 32.179 frente a 32.177 filas (1.9.1 y 1.11); 36 contra 37 tablas SCD2 (1.7).
14. Aprobar la tabla de rechazos (qué guarda, acceso y retención), la regla de que `fecha_creacion_silver` nace de la primera carga y quién opera el job de 1.8.
15. Archivos de respaldo que acompañan a este documento y que Ingeniería necesita: `columnas_codigo_propuesta.csv`, `columnas_texto_largo.csv`, `integridad_referencial_bronze.csv` y el informe de impacto sobre los VDP.

## 1.14 Registro de cambios de la versión unificada (2026-11-30)
Esta versión reemplaza la estructura de dos capítulos por un capítulo único. Qué cambió:
- **Unificación:** lo que era el capítulo 2 (Airtable) pasó a 1.12 (detalle por tabla y columna) y 1.13 (pendientes); las reglas generalizables se integraron en 1.1 a 1.9 como *caso Airtable*. Se eliminaron las referencias internas del capítulo anterior.
- **RUT:** la fila de 1.6 y la sección 1.12.5 ahora recogen la transición de R10 y 1.9.1 (antes solo estaba en el capítulo 1).
- **Emojis:** R5 y la validación de 1.8 usan los mismos rangos que la limpieza de 1.4.
- **Arreglos:** el patrón de texto plano de 1.6.1 (regla 3) queda como transitorio; ya no se ofrece como alternativa en 1.12.5.
- **Auditoría:** R15 y 1.7 distinguen las columnas de auditoría de silver de las de Gold; se agrega la medición del 2026-11-30.
- **R12:** la norma de esquema en singular y tabla en plural se limita a Gold.
- **Correos (R11):** una dirección por celda; las demás en un arreglo aparte (propuesta por confirmar).
- **Validación (1.8):** se agregan R4, R12 y R15 y se ordenan R6 y R7; R16 y R17 quedan en orden en 1.1.
- **ENLACE (1.2):** se aclara qué pasos de 1.4 se aplican a enlaces y adjuntos.
- **Valores que no convierten (1.2):** van a la tabla de rechazos de 1.6.2, no a "valor original aparte".
- **Cifras de 1.12.1:** se corrigieron con la medición del 2026-11-30 (2.010 columnas de texto descartadas; 36 tablas en bronze y 37 en silver).

### Cambios de la versión 2 (después de la auditoría del consejo, 2026-11-30)
Informe: `planes/auditorias/2026-11-30_documento_limpieza_unificado.md`.
- **RUT:** una sola nota de transición en 1.6 (había dos, con nombres distintos) y un paso 5 en 1.9.1 para el renombre final.
- **R12:** excepción de `__START_AT` y `__END_AT`, que antes la validación rechazaba siempre en las tablas SCD2. `__END_AT` ya no figura en la clave (1.3).
- **Limpieza:** control `U+0080–U+009F`, saltos `U+0085`, `U+2028` y `U+2029` pasan a `\n` antes del paso 1; el recorte de bordes usa expresión regular porque `trim()` solo quita el espacio; ENLACE incluye los pasos 6 y 7.
- **Validación (1.8):** R1 y R2 ajustadas (R2 ya no marca saltos dobles de LARGA), R7 cubre `Ñ`, `É` y `Ó`, R9 descuenta nulos disfrazados y rechazos, y se define falla frente a alerta, dueño del job y una muestra leída por una persona.
- **Privacidad:** tabla de rechazos sin valores de identificadores personales (propuesta); R11 solo se valida si se adopta.
- **Transición (1.9.1):** aprobación y responsable del paso 1, cambio de tipo en la misma columna, criterio de retiro con plazo y reversión; emojis y claves de cruce ya no figuran como "sin impacto", y se declara que la verificación no cubre vistas, cubos ni clientes externos.
- **Lectura:** guía de lectura, estado de cada regla (vigente o propuesta) y glosario al inicio; pendientes 13 a 15 en 1.13.
