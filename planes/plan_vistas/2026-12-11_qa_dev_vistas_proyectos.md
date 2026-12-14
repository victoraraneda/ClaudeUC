# QA DEV de las vistas de proyectos (11-dic-2026) · borrador para revisión, sin publicar en ClickUp

Ejecutado por Claude a pedido de Victor. Solo lectura (ClickUp y Databricks); sin filas de datos personales en este documento. Se usan los mismos criterios del Toolkit Comparación DWH de Patricio (nombre de archivo, volumetría con normalización, estructura) y los tipos se contrastan contra el HTML de DWI adjunto en cada tarea. **Los resultados salen de una réplica local de la lógica del notebook, no de una ejecución del notebook**: ejecutarlo escribe el Excel en un Volume de `gold_dev` y usa el secret de ClickUp, y eso requiere tu OK.

## Dónde están las vistas
| Vista | Estado en ClickUp | `gold_dev.views` | `gold_prod.views` | QA que corresponde |
|---|---|---|---|---|
| `cubo_proyectos_nacionales_pa` | `build` (Ignacio); paso a PROD 14-12 | sí (modificada 09-12) | **no existe** | QA DEV |
| `cubo_proyectos_internacionales_pa` | `build` (Ignacio); paso a PROD 15-12 | sí (modificada 04-12) | **no existe** | QA DEV |
| `cubo_proyectos_internos_pa` | `build` (Ignacio); paso a PROD 15-12 | sí (modificada 09-12) | **no existe** | QA DEV |
| `cubo_proyectos_divulgacion_pa` | `backlog` (Belén); Construir 21-12 | versión antigua de julio | no existe | no aplica (sin construir) |
| `cubo_proyecto_creacion_artistica_pa` | `backlog` (Karina); Construir 29-12 | versión antigua de julio | no existe | no aplica (sin construir) |

Las 5 están **en desarrollo**. El producto base `gold_prod.academico.proyectos` (y sus 4 derivados) sí está en producción.

## Resultado por vista (formato de la sección «Checklist QA Dev» de la tarea)

### cubo_proyectos_nacionales_pa · resultado con los criterios acordados el 11-dic (volumetría 30,9 % sin contar `instrumento` ni fechas)
Excel DWI: 20.684 filas × 31 columnas. DB: **35.055 filas** × 32 columnas (corrección del 11-dic: una primera lectura de DB había quedado incompleta, 12.422 filas, y daba conclusiones equivocadas).

| Criterio | Cumple | % Cumplimiento | Comentarios / registros anómalos |
|---|---|---|---|
| Nombre de archivo | Si | 100 | `cubo_proyectos_nacionales_pa.xlsx` coincide con la vista |
| Volumetría (≥97.5% requerido) | No | 30,9 | 3.702 de 20.684 filas del Excel tienen su información completa en DB tras normalizar. **Los casos sí llegan:** por llave rut + código de proyecto están 20.644 de 20.659 (99,9 %); por rut + título, 99,4 %. DB tiene +14.371 filas (esperable). Lo que cambia son valores: fechas (el Excel de DWI usa la fecha ficticia 1900-01-01 y el texto «NULL» donde no hay fecha, en 12.373 de 20.684 filas, y DB deja NULL: 12.758 de 35.055 filas de DB sin `fecha_de_inicio`; no es un error, pero el toolkit lo cuenta como diferencia; diferencias reales solo en ~670 `fecha_de_termino`: 301 exactamente 365 días antes en DB, 37 con 730 días y 9 con 1 día), `instrumento` (DB usa el nombre oficial completo y el Excel el abreviado: «fondecyt postdoctorado» frente a «fondecyt de postdoctorado», «fondequip mediano» frente a «equipamiento cientifico y tecnologico mediano», «basal» frente a «centros cientificos y tecnologicos de excelencia con financiamiento basal»; 9.874 filas afectadas; no es un error de selección sino de vocabulario), `unidad_academica_de_patrocinio` (4.861 filas), `resumen_del_proyecto` (83 %) y `area_de_conocimiento_ocde` (81 %: formato de numeración «01 ciencias sociales» frente a «7. educacion»). Montos 98 a 99 %. Verificar si las fechas cambiaron en la fuente desde la extracción del Excel (octubre) o si la lógica de fechas de la vista es distinta |
| Estructura (nombre y orden de columnas) | Si, con comentarios | 96,9 | Sobra `id_airtable` en DB (no está en DWI); aprobado por el Coordinador el 23-03-2026. El resto, mismos nombres y mismo orden |
| Tipos de datos | Si | 100 | Las 31 columnas de DWI son `nvarchar` y en DB son STRING (`id_airtable` no figura en el HTML) |

### cubo_proyectos_internacionales_pa · resultado con los criterios acordados el 11-dic
Excel DWI: 2.484 filas × 32 columnas. DB: 1.316 filas × 33 columnas. Criterios acordados: vocabulario de `instrumento` pasable, fechas sin problema de transformación (vienen de Ingeniería; 1900-01-01 y «sin información» tratados como sin fecha), y la estructura aprobada por el Coordinador el 23-03-2026.

| Criterio | Cumple | % Cumplimiento | Comentarios / registros anómalos |
|---|---|---|---|
| Nombre de archivo | Si | 100 | `cubo_proyectos_internacionales_pa.xlsx` coincide con la vista |
| Volumetría (≥97.5% requerido) | No | 0,0 | **Los casos llegan:** 99,8 % por llave rut + título (2.479 de 2.484). Sin contar `instrumento` ni las fechas, ninguna fila coincide en todas las demás columnas. Columnas que difieren: `institucion_que_financia` (definición distinta, ya documentada y aceptada por el Coordinador el 10-12), `rol` (formato «investigador(a) responsable» frente a «investigador responsable»), `pais_institucion_que_financia`, `unidad_academica_de_patrocinio` (49 % de las filas), **montos** (en 868 de 981 filas con monto distinto el cociente DB/Excel está entre 400 y 1.400, mediana 759: parece conversión de moneda a CLP con la tabla de tipo de cambio que agregó Karina; **verificar**), `interdisciplina` (37 %), áreas OCDE y ODS (23 a 26 %). DB tiene 1.316 filas frente a 2.484 del Excel (menos: la vista excluye por diseño proyectos con financiación nacional; verificar) |
| Estructura (nombre y orden de columnas) | Si, con comentarios | 97,0 | Sobra `proyecto_codigo` en DB; el Coordinador lo aprobó el 23-03-2026 «para mantener el mismo formato». El resto, mismos nombres y orden |
| Tipos de datos | Si | 100 | Las 32 columnas de DWI son `nvarchar` y en DB son STRING (por confirmar el criterio de tipos) |

### cubo_proyectos_internos_pa · resultado con los criterios acordados el 11-dic
Excel DWI: 2.204 filas × 31 columnas. DB: 2.253 filas × 32 columnas.

| Criterio | Cumple | % Cumplimiento | Comentarios / registros anómalos |
|---|---|---|---|
| Nombre de archivo | Si | 100 | |
| Volumetría (≥97.5% requerido) | No | 35,8 | **Los casos llegan:** 99,2 % por llave rut + título (2.186 de 2.204). Con las 4 columnas renombradas comparadas por su nombre nuevo y sin contar `instrumento` ni las fechas, 1.416 de 2.204 filas no coinciden. Columnas que difieren (filas con valor distinto entre los pares): `interdisciplina` (52 %), `unidad_academica_de_patrocinio` (44 %), `rol` (41 %: formato «investigador(a)»), áreas OCDE y ODS (25 a 41 %), `palabras_clave_del_proyecto` (17 %), `resumen_del_proyecto` (15 %) y `plazo_de_ejecucion` (4 %). DB tiene +49 filas (esperable) |
| Estructura (nombre y orden de columnas) | Si, con comentarios | 5,4 | DB cambió 4 nombres de columnas de DWI (`titulo_del_proyecto` → `proyecto_titulo`, `rol_del_academico_a` → `rol`, `fecha_inicio_rol` → `fecha_de_inicio_rol`, `fecha_termino_rol` → `fecha_de_termino_rol`), no tiene `id` y agrega `id_airtable` y `proyecto_codigo`; el Coordinador lo aprobó el 23-03-2026 «para mantener el estándar». El porcentaje queda bajo porque el criterio exige el mismo nombre y orden |
| Tipos de datos | Si | 100 | Las 26 columnas comparables de DWI son `nvarchar` y en DB son STRING; las 4 renombradas se cruzan por su nombre nuevo |

## Propuesta de filas para la bitácora de cada tarea (mismo formato de las tareas anteriores)
| Fecha | Etapa | Autor | Nota |
|---|---|---|---|
| 11/12/2026 | QA-DEV | Victor Araneda | `nacionales`: Rechazada por volumetría estricta (17,9 %) y estructura (sobra `id_airtable`). Los casos llegan (99,9 % por rut + código; DB 35.055 filas frente a 20.684 del Excel); los valores difieren sobre todo en fechas e `instrumento`. Revisar si cambiaron en la fuente o si la lógica es distinta |
| 11/12/2026 | QA-DEV | Victor Araneda | `internacionales`: Rechazada por estructura (sobra `proyecto_codigo`) y volumetría estricta (0 %), pero el 99,8 % de las llaves rut + título llega. Confirmar con el Coordinador qué columnas con definición distinta se aceptan (hoy solo `institucion_que_financia`) |
| 11/12/2026 | QA-DEV | Victor Araneda | `internos`: Rechazada por estructura (4 columnas con otro nombre, sin `id`, 2 columnas extra) y volumetría 21,8 % (99,2 % por llave rut + título). Resolver nombres de columnas y vocabulario de áreas OCDE y ODS |

## Contexto que cambia la lectura
- **Los Excel de DWI son de la tarea, no de hoy:** se adjuntaron en octubre y los HTML de tipos son del 09-07. Parte de la diferencia puede ser que DWI cambió o que la vista nueva incluye 2025 y 2026 (requisito del Coordinador); con solo el Excel no se puede separar.
- **Comentarios previos de Ignacio:** `nacionales`: se pierde 1 caso (09-12), coherente con esta medición (99,9 % de las llaves llegan; 15 de 20.659 filas del Excel sin pareja); `internacionales`: se pierde 1 proyecto y la definición de `institucion_que_financia` es distinta; `internos`: se pierde 1 caso.
- **Patricio** dejó en julio comentarios del tipo «estructura aprobada, queda verificar el número de casos, en este caso se pierden muchos» y «pérdida de casos de DWI a DB: ~800». Con la medición actual, en `nacionales` no se pierden casos: llegan casi todos.
- **Criterio de estructura:** en `derechos_autor_pa` Patricio marcó «Si» con el comentario «Se elimina id_airtable». Si prefieres ese criterio para el `id_airtable` de `nacionales` y el `proyecto_codigo` de `internacionales`, la estructura de esas dos pasaría a «Si, con comentarios».

## Ajustes tras tus comentarios (11-dic)
- **Vocabulario de `instrumento` (nacionales): pasable.** Victor indica que la diferencia es de nombre y refiere a lo mismo (el Excel usa el nombre abreviado de DWI y la vista el oficial). Se anota como diferencia aceptada y no como falla.
- **¿Hay una condición de que las fechas 1900-01-01 queden NULL?** No: ni la descripción de las tareas de las tres vistas, ni sus comentarios, ni los comentarios del producto Proyectos lo piden. Lo único que piden las tareas es incluir los proyectos 2025 y 2026 (comentario del Coordinador del 29-nov). **Origen del 1900-01-01:** el SQL original de DWI (`pa_proyectos_nacionales.sql`) convierte las fechas con año 0001 en 1900 (`replace(..., '0001-', '1900-')`) y escribe «SIN INFORMACION» (proyecto finalizado sin fecha) o «NO APLICA» (adjudicado no ejecutado) en las columnas de fecha. Es decir, 1900-01-01 es un residuo de fechas vacías en DWI y la vista deja NULL. **Por confirmar con el Coordinador o con Portafolio Académico** si el consumidor necesita el valor ficticio o prefiere vacío; si prefiere vacío, el QA debería tratar 1900-01-01 como nulo.
- **Estructura: ya aprobada antes con las mismas diferencias.** En la revisión del Coordinador del 23-03-2026 (comentario en el producto Proyectos) las tres vistas quedaron «[APROBADO]» en estructura con las mismas diferencias: `nacionales` con `id_airtable` y nombres renombrados, `internacionales` con `proyecto_codigo` extra («para mantener el mismo formato») e `internos` con columnas renombradas «para mantener el estándar». Con ese criterio, la fila de estructura pasa a **«Si, con comentarios»** (los porcentajes de 96,9 %, 97,0 % y 5,4 % se mantienen en el comentario).
- **Tipos de datos:** el manual de Patricio dice que los tipos correctos son los del HTML de DWI (todo `nvarchar`, es decir STRING en DB), pero la misma revisión del 23-03 pedía tipos específicos (DATE, INT, DECIMAL, BOOLEAN) para el producto Proyectos. Se deja «Si» según el manual; **por confirmar** cuál criterio rige para las vistas.

## Resultado final con los criterios acordados (11-dic, 12:45)
Criterios aceptados por Victor: vocabulario de `instrumento`, `rol` y áreas OCDE y ODS (nombres distintos, mismo significado); fechas sin problema de transformación (vienen de Ingeniería; 1900-01-01 y «sin información» como sin fecha); estructura aprobada por el Coordinador el 23-03-2026. La volumetría se calcula sin esas columnas.

| Vista | Casos que llegan (llave) | Volumetría | Volumetría sin `plazo_de_ejecucion` (derivado de las fechas) | Qué falta para llegar a 97,5 % |
|---|---|---|---|---|
| `nacionales` | 99,9 % | 30,9 % | 77,8 % (88,7 % sin el resumen) | `plazo_de_ejecucion` (59 % de las filas), `resumen_del_proyecto` (12 %), `unidad_academica_de_patrocinio` (24 % de las filas) |
| `internacionales` | 99,8 % | 0,1 % | 0,1 % (14,6 % sin institución ni país; 34 % sin montos y unidad patrocinante) | `institucion_que_financia` y `pais_institucion_que_financia` (definición distinta, ya aceptada por el Coordinador), montos (conversión a CLP por tipo de cambio: por verificar), `unidad_academica_de_patrocinio`, `interdisciplina` |
| `internos` | 99,2 % | 81,0 % | 82,4 % (86,3 % sin el resumen) | `resumen_del_proyecto` (15 % de las filas), `interdisciplina` y `unidad_academica_de_patrocinio` en las filas con valor en el Excel |

En las tres, nombre de archivo «Si», estructura «Si, con comentarios» y tipos «Si». Ninguna alcanza 97,5 % de volumetría: se propone «No» con el detalle de columnas, o «Si, con comentarios» si el Coordinador acepta las diferencias restantes.

## `internacionales` con el Excel actualizado (Escritorio, `cubo_proyectos_internacionales.xlsx`, 11-dic 13:39)
Excel: 928 filas × 33 columnas (antes 2.484 × 32). DB: 1.316 filas × 33 columnas. Archivo leído en su lugar, sin copias.

| Criterio | Cumple | % | Comentarios |
|---|---|---|---|
| Nombre de archivo | No (solo el nombre local) | 0 | El archivo se llama `cubo_proyectos_internacionales.xlsx`, sin el `_pa` de la vista; si se renombra, cumple |
| Volumetría (≥97.5% requerido) | No | 4,1 (criterios acordados) | Los casos llegan: 917 de 928 llaves id_airtable + rut (98,8 %). Con los criterios acordados (sin instrumento, fechas, roles ni áreas) la coincidencia fila a fila es 4,1 %, y se explica casi toda por diferencias de formato o transformación, no de datos faltantes: país (idioma), código (ceros a la izquierda), montos (CLP) y unidad patrocinante |
| Estructura | Si | 100 | Mismas 33 columnas, mismos nombres y mismo orden (incluye `proyecto_codigo`) |
| Tipos de datos | Si | 100 | |

Qué explica la diferencia (volumetría al ir sumando cada causa): sin país ni código 36,3 %; + montos 62,1 %; + unidad patrocinante 85,6 %; + institución 93,8 %; + título, resumen y palabras clave 97,3 %.
- **`pais_institucion_que_financia`:** el Excel viene en inglés («United States», «Spain», «Switzerland») y la vista en español («Estados Unidos», «España», «Suiza»); 564 filas con ambos valores distintos solo por idioma. Además 227 filas con país en el Excel y vacío en DB (por ejemplo «European Union» y «World», que `ref_pais` no tiene; ya documentado por Karina).
- **`proyecto_codigo`:** el Excel perdió los ceros a la izquierda («171» frente a «0171», «213» frente a «0000000213»); la vista conserva el código completo. Solo 4 filas difieren.
- **Montos:** en 316 de 323 filas con monto distinto la vista vale entre 400 y 1.400 veces el Excel (mediana 759): conversión a CLP. Confirmar que es lo esperado.
- **`unidad_academica_de_patrocinio`:** 248 filas con ambos valores y distintos (el Excel a veces trae varias unidades separadas por coma y la vista una sola o una unidad distinta) y 195 filas vacías en el Excel. **Pendiente de explicar.**
- **`institucion_que_financia`:** 79 filas (8,6 %) distintas; el resto coincide (antes 6,7 % de valores comunes).
- **`interdisciplina`:** 331 filas vacías en el Excel con valor en DB (DB completa el dato; no es falla) y 8 al revés.

## Excel actualizados de `nacionales` e `internos` (Escritorio, 11-dic 13:48 y 13:49)
Leídos en su lugar, sin copias. Los nombres de archivo son `cubo_proyectos_nacionales.xlsx` y `cubo_proyectos_internos.xlsx` (sin el `_pa`).

| Criterio | `nacionales` | `internos` |
|---|---|---|
| Excel | 22.934 filas × 33 columnas (antes 20.684 × 31) | 2.225 filas × 33 columnas (antes 2.204 × 31) |
| DB | 35.055 filas | 2.253 filas |
| Nombre de archivo | 0 % solo por el nombre local | 0 % solo por el nombre local |
| Volumetría (criterios acordados) | 35,6 % (78,0 % sin `plazo_de_ejecucion`; 89,8 % sin plazo ni resumen) | 80,8 % (84,7 % sin el resumen) |
| Casos que llegan (llave) | 99,9 % (22.889 de 22.908 rut + código) | 99,2 % (2.181 de 2.199 rut + título) |
| Estructura | **88,2 %**: el Excel usa `proyecto_titulo` y `rol`, la vista usa `titulo_del_proyecto` y `rol_del_academico_a` | **100 %**: mismas 33 columnas, nombres y orden |
| Tipos | 100 % | 100 % |

- **`nacionales`:** el Excel actualizado trae los nombres estándar (`proyecto_titulo`, `rol`) y la vista `gold_dev.views.cubo_proyectos_nacionales_pa` conserva los nombres originales de DWI (`titulo_del_proyecto`, `rol_del_academico_a`). Conviene renombrarlas en la vista (el Coordinador aprobó el 23-03 los nombres estándar). Las diferencias de volumetría son `plazo_de_ejecucion` (en 53 % de las filas, derivado de las fechas), `resumen_del_proyecto` (13 %) y `unidad_academica_de_patrocinio`.
- **`internos`:** estructura ya igual (el Excel se actualizó a los nombres de la vista). Queda `resumen_del_proyecto` (15 % de las filas) y `palabras_clave_del_proyecto` (17 %).

### `internos`: qué explica el 80,8 % de volumetría (análisis del 11-dic, 14:00)
Al quitar una columna a la vez de la comparación fila a fila, estas son las que más pesan: `interdisciplina` (+5,2 puntos), `resumen_del_proyecto` (+3,9), `plazo_de_ejecucion` (+1,4), `proyecto_titulo` (+0,4) y `genero_investigador_principal` (+0,2). Corrección: `palabras_clave_del_proyecto` casi no difiere (3 filas), la cifra de 17 % del análisis anterior venía de un método de pares que no respeta que un Excel vacío acepta cualquier valor.
- **`interdisciplina`:** el Excel de DWI trae el campo vacío en 902 filas y la vista tiene valor (en 891 casos «true»): la vista completa el dato, y eso no es falla. **Real:** 253 proyectos que el Excel marca «true» y la vista «false». DB tiene 1.037 «true» y 1.214 «false»; el Excel 394 «true» y 929 «false».
- **`resumen_del_proyecto`:** de 2.039 filas comparables, 171 distintas (8 %): 60 solo por signos, tildes o espacios (mismo largo) y 111 de texto distinto (algunas con largos muy diferentes, por ejemplo 15 caracteres en el Excel frente a 507 en la vista).
- **`plazo_de_ejecucion`:** 4 % de las filas; derivado de las fechas.

### `internos`: `interdisciplina` queda como diferencia de definición (Victor, 11-dic 14:30)
La diferencia entre el `interdisciplina` del Excel y el de la vista se debe a que se calculan de forma distinta; la forma de la vista está definida en la propia tarea y se prioriza esa definición. La columna sale de la comparación fila a fila (junto con instrumento, roles, áreas y fechas). Con eso, la volumetría de `internos` queda en **86,0 %** (311 filas del Excel sin coincidencia de 2.225); 88,1 % sin `plazo_de_ejecucion`, 92,0 % sin el resumen, 94,4 % sin plazo ni resumen y 96,6 % si además se dejan fuera el título y el género.

### `internos`: resumen aceptado y qué es `plazo_de_ejecucion` (Victor, 11-dic 15:00)
- **Resumen:** Victor da el OK: el resumen es la información que llega del origen, sin transformación en la vista. Volumetría de `internos` sin `interdisciplina` ni `resumen_del_proyecto`: **92,0 %**.
- **`plazo_de_ejecucion`:** es la duración del proyecto en meses (cuadra con fecha de término menos fecha de inicio en el 97 % de las filas del Excel y el 96 % de las de la vista). Difiere en 94 de 2.224 filas (4 %): 30 casos con 5 en el Excel y 6 en la vista, 20 con 11 y 12, 10 con 2 y 3 (la vista cuenta un mes más, por ejemplo de 31-may a 30-nov), y 23 casos con 0 en el Excel y «NO APLICA» o «SIN INFORMACION» en la vista. Es una diferencia de redondeo y de cómo se marca la falta de plazo, no de datos. Si se acepta, la volumetría sube a 94,4 %.

### `internos`: criterio de aceptación «solo lo que llega tal cual, no transformaciones nuestras» (Victor, 11-dic 15:20)
Revisada la definición de `gold_dev.views.cubo_proyectos_internos_pa` (solo lectura):
- **Pasa tal cual desde el origen:** `plazo_de_ejecucion` cuando hay plazo (la vista solo lo convierte a texto; la diferencia de un mes, 5 frente a 6, viene del valor de origen, no de un cálculo de la vista), `palabras_clave`, `rol`, `instrumento`.
- **La vista sí transforma (por confirmar si es intencional):** `resumen_del_proyecto` y `proyecto_titulo` reemplazan saltos de línea por espacio, y el resumen vacío pasa a «SIN INFORMACION»; `genero_investigador_principal` quita los corchetes y recorta espacios; `plazo_de_ejecucion` pasa a «NO APLICA» o «Sin Informacion» cuando falta plazo o fechas y a «Plazo indefinido» si pasa de 480 meses; las fechas faltantes pasan a texto («Sin Informacion», «NO APLICA»); `interdisciplina` se calcula con una regla sobre `proyecto_interdisciplinario` (DTD siempre «FALSE»), definida en la tarea (aceptada).
- **Efecto en la comparación:** los saltos de línea explican los 60 resúmenes que difieren solo por signos o espacios; en varios casos el Excel de DWI trae «SIN INFORMACION» donde la vista trae el texto real (la vista completa el dato).
- Estas reglas parecen replicar el SQL original de DWI (que en `nacionales` usa «SIN INFORMACION» y «NO APLICA» según el estado del proyecto): **verificar**.

## Resultado final de `cubo_proyectos_internos_pa` (11-dic 15:45): propuesta lista para publicar
Transformaciones de la vista aceptadas por Victor como parte del diseño (saltos de línea a espacio en resumen y título, «SIN INFORMACION», «NO APLICA» y «Plazo indefinido», corchetes del género, `interdisciplina` según la definición de la tarea). Excel actualizado del Escritorio (2.225 filas × 33 columnas); vista con 2.253 filas.

| Criterio | Cumple | % Cumplimiento | Comentarios / registros anómalos |
|---|---|---|---|
| Nombre de archivo | Si | 100 | `cubo_proyectos_internos` corresponde a la vista `cubo_proyectos_internos_pa` (el archivo local no lleva el sufijo `_pa`) |
| Volumetría (≥97.5% requerido) | Si, con comentarios | 99,1 | 2.205 de 2.225 filas del Excel tienen su información en la vista. Los casos llegan (99,2 % por llave rut + título). Diferencias aceptadas: vocabulario de instrumento, roles y áreas OCDE y ODS; `interdisciplina` según la definición de la tarea; resumen, título, género, plazo y fechas con las marcas y limpiezas del diseño de la vista. La vista tiene +28 filas (esperable) |
| Estructura (nombre y orden de columnas) | Si | 100 | Mismas 33 columnas, mismos nombres y mismo orden |
| Tipos de datos | Si | 100 | Las columnas de DWI son `nvarchar` y en DB son STRING |

Fila para la bitácora: `11/12/2026 | QA-DEV | Victor Araneda | Aprobada. Volumetría 99,1 % tras aceptar como diseño las limpiezas y marcas de la vista (saltos de línea, SIN INFORMACION, NO APLICA) y la definición de interdisciplina de la tarea; estructura 100 %; tipos 100 %.`

### Mismo criterio aplicado a las otras dos (mismo día)
- **`nacionales`:** 92,8 % (faltan 1.643 de 22.934 filas). Pesan casi todo los montos: `monto_total_pecuniario_aprobado_del_proyecto` (1.250 filas) y el promedio anual (258). Estructura 88,2 % hasta renombrar `titulo_del_proyecto` y `rol_del_academico_a` en la vista.
- **`internacionales`:** 4,5 % (faltan 886 de 928 filas). Pesan el país (idioma inglés y español, 313 filas), montos y unidad patrocinante.

### `nacionales`: 3 casos de montos (11-dic 16:00)
De 1.312 filas con `monto_total_pecuniario_aprobado_del_proyecto` distinto entre el Excel y la vista: **1.247 (95 %)** la vista trae «SIN INFORMACION» y el Excel un número; 19 con la vista mayor; 37 con la vista menor; 9 otros.
- **Caso 1** (`ICS2025_003`, Institutos Milenio Ciencias Sociales, 2025): Excel 8.000.000.000, vista «SIN INFORMACION»; en ambos el subsidio es 8.000.000.000. La vista pone «SIN INFORMACION» cuando `monto_total_aprobado_proyecto` es nulo en el producto base; en DWI el total estaba completado. 2.464 filas de la vista (7 %) están así: 1.108 «No aplica», 956 «Vigente» y 400 «Finalizado».
- **Caso 2** (`EQY250029`, FONDEQUIP Mayor, 2025): Excel 950.000.000 y vista 1.119.200.000. La vista suma subsidio 950 M + UC 119,2 M + otros 50 M; el Excel trae UC y otros aportantes en 0 (datos que llegaron después de la extracción).
- **Caso 3** (`1230217`, FONDECYT Regular, 2023): Excel 334.900.000 y vista 275.230.000. Ambos suman subsidio + otros + UC; el subsidio es 268,6 M en el Excel y 208,9 M en la vista (cambio en el origen).
Por tanto, los casos con valor distinto (56 filas) vienen del origen, no de una transformación de la vista; el caso grande es que el producto trae el total nulo en 7 % de las filas donde DWI lo tenía.

### Nota publicada en ClickUp (11-dic, por indicación de Victor)
Comentario en la tarea `Vistas DB cubo_proyectos_internacionales_pa` (86bavwp6u): los montos van en CLP porque la conversión por tipo de cambio es una decisión del producto Proyectos y no de la vista; la tarea no pide una moneda en particular; se deja como nota y no se considera falla de la vista. Es lo único publicado hasta ahora: el resto del QA sigue como borrador.

## Publicado en ClickUp para `nacionales` (11-dic, instrucción de Victor)
- Comentario 1800240000096938 con el resultado: Aprobada con comentarios. Nombre de archivo 100, volumetría 99,7 % (73 filas sin coincidencia de 22.934; montos aceptados como la información que llega del producto), estructura 88,2 % con comentarios (nombres de DWI conservados, opción A), tipos 100.
- Checklist y bitácora de la descripción completados con el formato de las QA_dev anteriores. No se tocó el estado ni las subtareas.

## Publicado para `internacionales` y subtareas (11-dic, instrucción de Victor)
- Aprobada con comentarios: nombre 100, volumetría 98,0 % (con limpieza del resumen aceptada; 94,5 % sin ella), estructura 100, tipos 100. Columnas que dependen del producto de datos (país, institución, unidad patrocinante, montos, código) fuera de la comparación fila a fila. Comentario 1800240000096977; checklist y bitácora completados.
- Subtareas QA DEV de nacionales, internos e internacionales marcadas `entregada`.
