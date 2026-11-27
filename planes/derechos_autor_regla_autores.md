# Derechos de autor: regla para asignar a las personas UC y datos de la revisión

Revisión sobre `silver_dev.dtd__patentes.registros_ddaa` · 2026-11-27 · solo lectura y solo conteos

## 1. Resumen

El producto `academico.derechos_autor` hoy genera filas únicamente para las personas que están en la columna `autores_internos`. Pero la tabla de origen guarda más autores en `autor_principal` y en `autor_a_2` a `autor_a_18`, y esas personas no aparecen en el producto.

Revisé esas columnas contra `autores_internos` y contra la tabla `personas` (siempre `silver_dev.dtd__patentes.personas`, la misma que ya usa el VDP; no es la tabla de académicos ni la de funcionarios de Gold) y definí una regla que incluye a todas las personas del Grupo 1 y del Grupo 2 que se pueden identificar por su RUT. Con esa regla el producto pasa de **1.461 a 2.090 filas** (629 nuevas, ninguna se pierde) y de **464 a 569 registros** con al menos una fila. La llave `id_interno-rut` no tiene duplicados.

La regla no está aplicada a ningún VDP. Cambia lo que "entra" al producto, así que antes hay que actualizar su especificación.

## 2. Cómo está armada la tabla

- `registros_ddaa` tiene 580 registros. Hay 580 `id` distintos y 578 `id_interno` distintos; **2 registros no tienen `id_interno`** (y tampoco autores).
- Todas las columnas de autores son listas JSON de ids de la tabla `personas` (`["rec…"]`), no nombres. Los 2.185 elementos del Grupo 1 y los 1.461 del Grupo 2 se leen bien y todos tienen la forma de un id (prefijo `rec`, 17 caracteres). Por eso los dos grupos se pueden cruzar por id sin ambigüedad.
- **Grupo 1:** `autor_principal` (siempre contiene exactamente 1 id) más `autor_a_2` a `autor_a_18`.
- **Grupo 2:** `autores_internos` (1 a 13 ids por registro).

| Columna | Registros con valor |
|---|---|
| `autor_principal` | 569 |
| `autor_a_2` · `autor_a_3` · `autor_a_4` · `autor_a_5` | 470 · 307 · 203 · 160 |
| `autor_a_6` · `autor_a_7` · `autor_a_8` · `autor_a_9` · `autor_a_10` | 101 · 68 · 46 · 22 · 18 |
| `autor_a_11` · `autor_a_12` · `autor_a_13` · `autor_a_14` | 91 · 54 · 28 · 16 |
| `autor_a_15` · `autor_a_16` · `autor_a_17` · `autor_a_18` | 10 · 11 · 5 · 4 |
| `autores_internos` | 464 |

Una rareza que anoto sin explicarla: `autor_a_11` tiene 91 registros, bastante más que `autor_a_10` (18) o `autor_a_9` (22), cuando el resto de las columnas baja de forma continua.

Tamaño de `autores_internos` por registro: 1 id en 90 registros, 2 en 160, 3 en 67, 4 en 37, 5 en 46, 6 en 19, 7 en 14, 8 en 25, 9 en 3, 10 en 2 y 13 en 1.

## 3. Hallazgos

### 3.1 Tamaño de cada grupo

| | Elementos | Pares registro-persona distintos | Personas distintas | Registros |
|---|---|---|---|---|
| Grupo 1 | 2.185 | 2.181 | 877 | 569 |
| Grupo 2 | 1.461 | 1.461 | 550 | 464 |

### 3.2 Duplicados
- **Dentro del Grupo 1:** 4 pares repetidos en 2 registros. En los cuatro casos la misma persona está en dos columnas `autor_a_k` distintas del mismo registro; ninguno dentro de una misma columna. Ningún `autor_principal` se repite en otra columna.
- **Dentro del Grupo 2:** ninguno.
- **Entre grupos:** 1.334 pares aparecen en los dos grupos.

### 3.3 Personas que están en un grupo y no en el otro

| | Pares | Registros afectados |
|---|---|---|
| Solo en el Grupo 1 | 847 | 275 |
| Solo en el Grupo 2 | 127 | 66 |
| Registros con diferencias en ambos sentidos | | 36 |

`autor_principal` frente a `autores_internos` (mismo registro): de 569 autores principales, **438 están en `autores_internos` y 131 no**. Además, **105 registros** tienen autor principal y `autores_internos` vacío o nulo.

Los 847 pares que solo están en el Grupo 1 vienen así:

| Origen | Clase de persona | Pares |
|---|---|---|
| `autor_principal` (131) | UC con estamento claro | 120 |
| | Estamento vacío o "Sin información" | 5 |
| | Solo Persona Externa | 6 |
| Solo `autor_a_k` (716) | UC con estamento claro | 354 |
| | Estamento vacío o "Sin información" | 69 |
| | Solo Persona Externa | 75 |
| | No existe en `personas` | 218 |

Todos los `autor_principal` existen en `personas`; las personas que no existen aparecen solo como coautores.

### 3.4 Personas del Grupo 1 que no son UC
Se consideró "no UC" a quien **no existe en `personas`** o existe solo como "Persona Externa".

| Clase | Personas | Pares registro-persona |
|---|---|---|
| No existe en `personas` | 152 | 218 |
| Solo Persona Externa | 27 | 81 |
| **Total no UC** | **179** | **299** |
| Con RUT y estamento vacío o "Sin información" (zona gris) | 95 | 206 |
| Con RUT y estamento UC claro | 603 | 1.676 |
| **Total del Grupo 1** | **877** | **2.181** |

- Ninguno de los 299 pares no UC está en `autores_internos`: esa columna solo tiene personas internas, lo que respalda la definición.
- La zona gris sí aparece en `autores_internos`: 132 de sus 206 pares y 76 de sus 95 personas.
- No hay personas del Grupo 1 sin RUT dentro de las que existen en `personas`.

El detalle de **cuáles** son esas 179 personas no está en este documento (son datos personales): se obtiene con la consulta 1 de `planes/ddaa_verificacion_autores.sql`.

### 3.5 La tabla `personas`
20.561 filas con id único; 19.445 tienen RUT y hay 19.385 RUT distintos. **58 RUT se repiten en 118 filas** (la misma persona con más de un id). Estamentos más frecuentes: Académico(a) 9.460, Estudiante de Doctorado 5.250, vacío 3.393, combinación Académico(a) y Estudiante de Doctorado 747, solo Persona Externa 335, Estudiante de Pregrado 287 y "Sin Información" 84, entre otros.

## 4. Cómo funciona hoy el producto
El nodo `derechos_autor` del VDP cruza `registros_ddaa` con `personas` así: `ARRAY_CONTAINS(FROM_JSON(r.autores_internos, 'ARRAY<STRING>'), p.id)`. Genera una fila por registro y persona con RUT, con la llave `llave_derecho_autor = id_interno-rut` y el RUT tomado de `personas`. No usa ninguna columna del Grupo 1.

## 5. Qué personas entran
"Persona" y `personas` se refieren siempre a **`silver_dev.dtd__patentes.personas`**.

**No se usa ningún filtro por estamento** (decisión del usuario, 2026-11-27). Entra toda persona que:
1. Existe en `personas` (su id aparece en cualquiera de los dos grupos), y
2. Tiene RUT.

Quedan fuera solo las que no existen en `personas` (152 personas, 218 pares) o no tienen RUT. Por eso la regla ya no usa la distinción UC / no UC de la sección 3.4: esa clasificación sigue siendo útil para entender los datos, pero no decide quién entra.

**Lo que esto implica:** entran personas que con un filtro por estamento habrían quedado fuera.
- **27 personas "solo Persona Externa"**, que aportan **81 filas** (filas que no existirían si no fuera por ellas). Sus RUT quedarían en la columna `rut_academico`.
- **74 filas** de personas con estamento vacío o "Sin información" que aparecen únicamente como coautores (no están en `autores_internos`).

## 6. La regla
**Una fila por (registro, RUT) sobre la unión de ambos grupos** (`autor_principal`, `autor_a_2` a `autor_a_18` y `autores_internos`), para toda persona con RUT que exista en `personas`. Se mantienen la llave y el resto de las columnas actuales.

En el VDP el cambio es reemplazar el `JOIN` por la unión de autores:

```sql
-- autores = unión de los dos grupos (ids de personas por registro)
SELECT DISTINCT ...
FROM registros_ddaa r
JOIN autores a ON a.reg = r.id
JOIN personas p ON p.id = a.pid
WHERE p.rut IS NOT NULL
```

La consulta completa (con la lectura de las 18 columnas) está en el bloque 5 de `planes/ddaa_verificacion_autores.sql`.

## 7. Efecto medido
Todas las variantes con la misma base de datos (`silver_dev`):

| Variante | Filas | Filas nuevas frente a hoy |
|---|---|---|
| Hoy (solo `autores_internos`) | 1.461 | |
| **Regla final: toda persona con RUT de ambos grupos, sin filtro por estamento** | **2.090** | **629** |
| Con filtro: sin las "solo Persona Externa" (zona gris incluida) | 2.009 | 548 |
| Con filtro: zona gris solo si está en `autores_internos` | 1.935 | 474 |

Con la regla final: 0 filas actuales se pierden, 569 registros tienen al menos una fila (hoy 464) y no hay llaves `id_interno-rut` duplicadas.

Quedan **11 registros sin ninguna fila**: 2 no tienen `id_interno` ni autores, y 9 no tienen ninguna persona con RUT.

## 8. Decisiones tomadas
- **Sin filtro por estamento** (decisión del usuario, 2026-11-27). Antes se había decidido incluir la zona gris solo si la persona estaba en `autores_internos` (1.935 filas); después se quitó el filtro por completo.
- La regla no se agrega a las tareas de ClickUp (pedido del usuario).

## 9. Pendientes y puntos a decidir
- **Aplicar al VDP:** agrega coautores y cambia lo que "entra" al producto, por lo que probablemente hay que actualizar la especificación antes. No se aplicó nada.
- **Personas externas en `rut_academico`:** sin filtro por estamento entran 27 personas "solo Persona Externa" (81 filas). La columna se llama `rut_academico`; conviene confirmar que es lo deseado.
- **152 personas no existen en `personas`** (218 pares, todas como coautores): no se pueden asignar porque no hay RUT. Si son UC, la solución está en cargarlas a `personas`, no en la regla. La lista está en la consulta 1.
- **131 autores principales no están en `autores_internos`** (120 son UC) y hay 105 registros con `autores_internos` vacío: es un tema de calidad del dato de origen que quizás convenga informar a quien lo mantiene.
- **Rol del autor:** el producto no distingue autor principal de coautor. Si se quiere, se puede agregar una columna de rol; no está hecho.
- **58 RUT repetidos en `personas`:** la regla ya los colapsa por RUT, pero conviene saberlo si se usa `personas` en otros productos.

## 10. Alcance y límites
- La revisión se hizo sobre `silver_dev`, no sobre producción, con los datos del 2026-11-27.
- Sin el filtro por estamento, entra toda persona con RUT en `personas`; no se validó contra otro registro institucional (por ejemplo, las tablas de académicos o de funcionarios) ni se consideraron `vigencia` ni `fallecido`.
- No se muestra ningún nombre ni RUT: todo son conteos. Las listas se obtienen con `planes/ddaa_verificacion_autores.sql` (solo `SELECT`, para correr en Databricks).
- Cifras comprobadas con consultas ejecutadas el mismo día; las consultas 1 a 4 del archivo SQL dieron 179, 4, 974 (847 + 127) y 131, y la regla final dio 2.090 filas.
