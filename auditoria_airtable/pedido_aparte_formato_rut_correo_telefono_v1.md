# Pedido aparte: normalización de formato de RUT, correo y teléfono en Silver

Victor Araneda · Dirección de Datos y Cómputo · 2026-12-02 · Versión 1 · **Independiente** del documento «Requisitos de limpieza de texto para la carga a Silver» (v2)

**Alcance.** Tres reglas de formato, automatizables, para columnas de RUT, correo y teléfono. No define pipeline, contratos, tipos generales ni gobierno. Se entrega como pedido separado para que Ingeniería lo estime por su cuenta: la limpieza de texto de la v2 no depende de este documento ni al revés. Las reglas de este pedido se aplican **después** de los pasos de limpieza de texto (ya recortados y normalizados).

**Quién decide qué.** Ingeniería implementa. La Dirección de Datos entrega la lista de columnas que son RUT, correo o teléfono y el nombre final de cada una.

## 1. RUT
- Dejar `rut` con **solo dígitos**, sin puntos, guion ni dígito verificador, y `dv` en una columna aparte de la misma tabla (`K` en mayúscula).
- Validar el dígito verificador con módulo 11. Los RUT inválidos se marcan con `rut_valido = false` y **no se descartan**.
- Si la fuente no trae el DV, `dv` queda `NULL`.
- **Transición, para no romper consumidores:** hoy hay VDP que obtienen el `dv` con `SPLIT(rut,'-')[1]` sobre la columna original (formato `NNNNNNNN-D`). Silver publica `rut_numero` y `dv` **junto a** la columna original y **no la retira** hasta que la Dirección de Datos confirme que los consumidores migraron. El nombre final de cada columna de RUT lo fija la Dirección de Datos y se aplica en un cambio aparte.

## 2. Correo
- `lower(trim())` y comprobar el formato.
- Si una celda trae varios correos, el primero va en la columna principal y los demás en una columna de arreglo `<nombre>_adicionales` (JSON array válido, comillas dobles, UTF-8; arreglo vacío a `NULL`).
- Un correo con formato inválido **no se descarta**: se marca con `correo_valido = false` (o equivalente definido por la Dirección de Datos).

## 3. Teléfono
- Solo dígitos y `+`, sin letras ni separadores.
- Es siempre `STRING` (no se tipa como número).

## 4. Cómo se comprueba
Condiciones sobre las filas vigentes, por columna; se informan los contadores.
| Requisito | Condición |
|---|---|
| RUT con formato | no coincide `^[0-9]+$` en `rut`; `dv` fuera de `[0-9K]` |
| RUT válido | contador de `rut_valido = false` (se informa; no necesariamente 0) |
| Correo | `c <> lower(trim(c))`; formato inválido (se informa) |
| Teléfono | `c RLIKE '[^0-9+]'` |
| Arreglos de correo | `FROM_JSON(…, 'ARRAY<STRING>')` igual a `NULL` con la columna no nula |

Prueba en dev antes de aplicar, con casos de borde: RUT con puntos y guion, con `k` minúscula, sin DV, con espacios; correo con mayúsculas, con dos correos en la misma celda, con espacios; teléfono con letras, guiones y paréntesis.

## 5. Qué se pide a Ingeniería
1. Aplicar las tres reglas a las columnas que entregue la Dirección de Datos.
2. Mantener la columna original del RUT mientras dure la transición (sección 1).
3. Informar los contadores de la sección 4 y la prueba en dev.

## 6. Qué queda fuera
Tipado de fechas y números, contratos, claves, validación como proceso y promoción a `silver_prod`, tabla de rechazos y gobierno. No se piden aquí.
