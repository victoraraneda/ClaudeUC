# Revisión de coherencia: capítulo 1 y capítulo 2 de las reglas de carga a Silver

Sobre `auditoria_airtable/reglas_carga_silver_airtable.md` · 2026-11-30

Revisé que los dos capítulos no se contradigan entre sí y que el capítulo 1 sea coherente consigo mismo. Es una lectura del texto: **no comprobé las cifras contra los datos** (salvo el hallazgo 4, que sí revisé en una tabla de silver). **No modifiqué el documento ni sus versiones en PDF y Word**; abajo propongo las correcciones.

## Hallazgos

| # | Hallazgo | Dónde | Corrección propuesta | Importancia |
|---|---|---|---|---|
| 1 | **El capítulo de Airtable omite la transición del RUT.** El capítulo 1 dice que en la transición se publican `rut_numero` y `dv` **junto a la columna original**, que no se retira hasta migrar los consumidores. La sección A5 dice solo que todas las columnas de RUT "deben terminar en `rut` (solo dígitos) más `dv`". Quien lea solo Airtable podría retirar la original y dejar en `NULL` el `dv` de 15 VDP, sin error | R10 y 1.9.1 contra A5 | En A5 agregar: "Durante la transición se publican `rut_numero` y `dv` junto a la columna original; el estado final (`rut` más `dv`) se alcanza al migrar los consumidores (ver R10 y 1.9.1)" | Alta |
| 2 | **La validación de emojis no cubre lo que la limpieza elimina.** R5 y la fila R5 de 1.8 hablan solo del rango `U+2600–U+27BF`. La limpieza (1.4) elimina además `U+1F000–U+1FAFF`, `U+2B50`, `U+2B55` y `U+FE00–U+FE0F`. El único emoji de ese rango que existe hoy (`🔴`, 54 valores) no lo detectaría el job de validación | R5 y 1.8 contra 1.4 | Igualar los rangos de R5 y de la validación 1.8 con los de 1.4 | Alta |
| 3 | **Los arreglos tienen dos soluciones distintas.** La regla 1 de 1.6.1 exige JSON válido en silver, "nunca texto plano". La regla 3 es un patrón para el texto plano mezclado, solo "mientras silver no esté unificado". A5 ofrece "unificar al formato JSON **o** usar el patrón de texto plano", como si fueran alternativas | 1.6.1 contra A5 | En A5: "unificar a JSON en silver (regla 1); el patrón de la regla 3 es solo transitorio" | Media |
| 4 | **Las columnas de auditoría de silver no coinciden con las listadas.** R15 y 1.7 piden `fuente_origen`, `fecha_creacion_origen`, `fecha_actualizacion_origen`, `fecha_creacion` y `fecha_actualizacion`, que son las de **Gold**. Una tabla de silver revisada (`registros_ddaa`) trae `fecha_creacion_silver` y `fecha_actualizacion_silver`, y no tiene `fuente_origen`. A2 además habla de `_ingested_at` y `__START_AT` | R15 y 1.7 contra A2 y el esquema real | Definir la lista de auditoría **de silver** y separarla de la de Gold | Media a alta |
| 5 | **R12 pide "esquema en singular, tabla en plural" para "Todo".** Esa norma es de los productos Gold construidos en VDP. Los esquemas de silver se nombran por sistema fuente (`dtd__patentes`, `airtable_vri`, `banner_uc`) y la sección de Airtable no la aplica ni la menciona | R12 | Limitar el alcance de R12 a Gold/VDP, o quitar la segunda mitad para silver. Por confirmar contigo | Media |
| 6 | **Correos: "uno por celda" frente a "varios en un campo, pasan a arreglo".** R11 dice una por celda; la tabla de 1.6 dice que si hay varios se pasan a arreglo. A5 reporta 506 casos en `e_mail_c_1` sin definir qué hacer | R11, 1.6 y A5 | Decidir una regla (por ejemplo, el primero en `email` y los demás en una columna de arreglo) y escribirla en un solo lugar | Media |
| 7 | **Requisitos sin criterio de validación.** La tabla de 1.8 no tiene filas para R12 ni para R15, así que esos dos requisitos no se pueden comprobar. R4 solo queda cubierto de forma indirecta por la regla de `\r` de R3. Además, en la tabla de requisitos R17 aparece antes de R16, y en la de validación R7 antes de R6 | 1.1 y 1.8 | Agregar las filas que faltan y ordenar la numeración | Media |
| 8 | **Cifras de A1 que no cuadran a simple vista.** Dice que silver "descarta 2.602 columnas", pero bronze tiene 2.354 columnas de texto en total. Y "2.704 columnas de texto" no coincide con 2.354 más 344 (2.698). Probablemente cuentan cosas distintas | A1 | Aclarar qué se cuenta en cada cifra; verificar | Baja a media |
| 9 | **Mojibake: "en la ingesta" frente a "en origen".** 1.6 dice que se corrige al ingresar a bronze; A9 pide corregirlo en origen. Son compatibles, pero conviene decir quién corrige qué | 1.6 y A9 | Unificar la redacción | Baja |
| 10 | **El capítulo "general" contiene evidencia de Airtable** (emojis y viñetas en 1.4, arreglos en 1.6.1, códigos en 1.6.2, impacto en 40 VDP en 1.9.1). Eso difumina la frontera entre capítulos | Estructura | Mover la evidencia al capítulo 2, o separar el documento en uno general y uno de Airtable | Baja |

## Lo que sí está coherente
- La correspondencia entre las referencias `G…` del capítulo 2 y las secciones del capítulo 1.
- La clave de SCD2 `(id, __START_AT)`, y comparar sobre `__END_AT IS NULL`.
- Los saltos de línea: 202 columnas son 102 más 95 más 5, y 146 por largo medido más 56 por nombre también suman 202.
- Las viñetas (R17, 1.4 y A4), los nulos disfrazados (R8, 1.5 y A4) y que los ids no se normalizan con `lower()`.

## Qué recomiendo corregir primero
Los hallazgos **1 y 2**: uno puede romper VDP sin error y el otro hace que la validación no detecte algo que la limpieza sí elimina. Los demás pueden ir juntos en una revisión del documento. Si me das el visto bueno, aplico las correcciones al `.md` y regenero el PDF y el Word.
