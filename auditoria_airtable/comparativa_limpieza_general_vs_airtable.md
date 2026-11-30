# Limpieza general frente a limpieza de Airtable

Comparativa de los dos capítulos de `reglas_carga_silver_airtable.md` · 2026-11-30

El **capítulo 1** fija las reglas para todos los esquemas. El **capítulo 2** aplica esas mismas reglas a `airtable` y `airtable_vri`, y agrega el diagnóstico con cifras, las decisiones por columna y los pendientes. El capítulo 2 no cambia las reglas: las lleva a casos concretos.

| Tema | Regla general (capítulo 1) | Lo propio de Airtable (capítulo 2) |
|---|---|---|
| Alcance | Todos los esquemas | `airtable` y `airtable_vri`: 36 tablas por catálogo, con SCD2 y tablas internas que se excluyen |
| Limpieza del texto | 8 requisitos de texto (espacios, saltos de línea, caracteres extraños, NFC, mojibake, vacíos) y un orden fijo de 7 pasos | 718 de 2.704 columnas de texto con hallazgos. Silver solo corrige parte de los espacios; el resto pasa intacto |
| Saltos de línea | Columnas CORTA, LARGA, LISTA y ENLACE, cada una con su tratamiento | 202 columnas clasificadas (102 cortas, 95 largas, 5 listas). **56 quedaron "propuesta por nombre"**, pendientes de revisión |
| Emojis y viñetas | Se eliminan los emojis; las viñetas se unifican a `- `; los glifos de Word se traducen | Casos reales: `✈️` en `tipo_fondo` (2.358 valores), `🔴` en 54; viñetas de Word en 19 tablas. La etiqueta `Internacional ✈️` pasa a `Internacional` |
| Nulos disfrazados | Lista cerrada de valores que pasan a `NULL` | Silver *introduce* `null` o `N/A` en 12 columnas donde bronze no los tenía; hay casos propios en bronze |
| Codificación | El mojibake se corrige al ingresar a bronze | Solo hay mojibake en bronze, en 3 tablas |
| Tipos y formatos | Fechas, números, RUT (`rut` más `dv`), correo y teléfono con regla única | RUT mezclado en 19 de 74 columnas; solo 22 de 70 columnas de correo válidas en 90 % o más; 20 fechas y 7 números guardados como texto |
| Arreglos | `STRING` con JSON válido en silver, el VDP lo parsea | 587 columnas serializadas; en `airtable_vri` llegan **sin corchetes** (por ejemplo, 8.214 de 8.214 filas en `instrumento`) |
| Contrato de columnas | Cada tabla tiene un contrato escrito | **No hay contrato**: silver descarta columnas sin criterio escrito (una tabla pasa de 314 columnas a 8). Hay columnas `borrar_*` y tablas de prueba que excluir |
| Claves y duplicados | Clave definida; en SCD2 es `(id, __START_AT)` | Ids con formato `rec…`; bronze repite ids en 4 tablas; `auxiliar_email` no tiene ids de Airtable; se compara sobre `__END_AT IS NULL` |
| Integridad referencial | Se valida y las huérfanas no se eliminan | 1,35 millones de referencias huérfanas (20 %), en 316 columnas de 30 tablas, por tablas de Airtable que no se ingieren |
| Consumo aguas abajo | Análisis de impacto en cuatro pasos antes de cambiar una columna | Los cubos no leen Airtable directo, sino tablas gold con `id_airtable`. `gold_prod.views.vista_prueba_notificaciones` lee `silver_dev.airtable.auxiliar_email` (producción apuntando a desarrollo) |
| Pendientes | Gobierno de las reglas: listas versionadas y excepciones registradas | Ocho pendientes antes de pasar a producción |

## Lo que está en el capítulo 1 pero en realidad es de Airtable
Aunque el capítulo 1 se presenta como general, varias de sus secciones traen evidencia y decisiones que salen solo de Airtable:
- **1.4:** la medición de emojis y viñetas en las 2.704 columnas de Airtable.
- **1.6.1:** la evidencia de arreglos, tomada de los esquemas `dtd__*` y `dinv__*`.
- **1.6.2:** la lista de 82 columnas de código.
- **1.9.1:** la verificación sobre los 40 VDP actuales.

Eso es útil como respaldo, pero difumina la frontera entre los dos capítulos.
