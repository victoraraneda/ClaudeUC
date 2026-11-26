# Decretos: diferencias entre el reporte de origen y silver_prod.decretos.decrees_requests

Planteamiento y pauta para conversarlo con Ingeniería · Victor Araneda · 2026-11-25

## 1. Resumen

Comparé el reporte de decretos del sistema de origen (95.603 solicitudes) con `silver_prod.decretos.decrees_requests` (107.864 filas, 95.822 solicitudes distintas). Silver es casi igual al origen, pero hay cuatro problemas que no son de gold y que conviene resolver en la ingesta:

1. **240 solicitudes del origen no llegan a silver.** 231 están Firmadas y 9 en Aprobado Nivel I. De las 258 Rectificaciones del origen, solo 34 están en silver.
2. **283 solicitudes tienen en silver otro RUT** que el del origen. No parece azar: unos pocos RUT concentran cientos de filas.
3. **El estado no se actualiza al firmar.** 2.724 solicitudes figuran Firmadas en el origen y Aprobado Nivel III en silver.
4. **En 7 casos el mismo decreto aparece en silver con otro id,** y en 5 de ellos ese id es el de otro decreto del origen (sección 3.7).

Según el resumen que preparó el equipo, esto deja fuera de gold 387 decretos reales (231 que no están en silver y 156 con otro RUT), y gold carga el 99,3 % de lo que debería. El resto del documento explica cómo llegué a estas cifras y qué quiero preguntarles.

## 2. Qué comparé y cómo

- Reporte de origen: archivo con una fila por solicitud, 24 columnas, 95.603 solicitudes sin repetidas. Su fecha de solicitud más reciente es el 25-09-2026.
- Silver: lectura de solo agregados en `silver_prod.decretos.decrees_requests` el 25-11-2026. Última carga registrada ese mismo día a las 12:01 (hora UTC).
- Cruce por número de solicitud, que equivale a `codigo_decreto` en silver y a `id_decreto` en gold. Verifiqué que ese cruce es el correcto: los 94.978 `id_decreto` distintos de `gold_prod.academico.decretos` existen todos como `codigo_decreto` en silver, y al cruzar fila a fila (más la unidad académica) coinciden el número de decreto en el 99,6 %, el RUT en el 99,1 % y el estado en el 99,6 %. Probando con otro campo (`numero_decreto`) coincide el RUT en 2 de 15.738 casos, así que no hay duda de cuál es la llave. Entre el reporte y silver, 95.363 de las 95.603 solicitudes del origen aparecen por ese número. Para comparar RUT los transformé en códigos irreversibles en mi equipo; no traje ni guardé RUT, nombres ni correos.
- Además revisé el resumen de faltantes que preparó el equipo (231 y 156 casos) y contrasté sus cifras.

Limitación: no sé en qué fecha se extrajo el reporte de origen. Pido ese dato más abajo, porque cambia la lectura de un punto.

## 3. Hallazgos

### 3.1 Solicitudes que no llegan a silver (240)

| | Solicitudes |
|---|---|
| Firmadas (230 con estado de solicitud Finalizado, 1 Rechazado) | 231 |
| En Aprobado Nivel I (en proceso) | 9 |
| Total que no está en silver | 240 |

De las 231 firmadas, 215 son Rectificaciones. Mirando el tipo completo: el origen tiene 258 Rectificaciones (232 normales y 26 de tipo "R") y en silver solo aparecen 34 de ellas. Las otras firmadas son 8 de tipo "Primer nombramiento (R)" con años antiguos (la columna dice 1979, el resumen las llama de 1973: hay que revisarlo), 5 de 2024, 2 de 1968 y un caso de 2025 que aparece Firmado y Rechazado a la vez.

Son solicitudes cerradas, no en curso. Por eso no parece un desfase de carga sino algo que el endpoint no entrega.

### 3.2 Solicitudes con otro RUT en silver (283)

283 solicitudes (todas Firmadas o en Aprobado Nivel III) tienen en silver un RUT distinto del que trae el origen. El resumen del equipo cuenta 156 que impiden que el decreto llegue a gold. Probablemente el resto son casos que gold excluye igual por la regla de nombramiento compartido Expirado, pero eso no lo verifiqué.

Lo llamativo es que los RUT de silver no están repartidos: cinco RUT absorben la mayor parte.

| RUT de silver (de mayor a menor) | Filas que tiene en silver | Solicitudes que tiene en el origen |
|---|---|---|
| 1.º | 648 | 2 |
| 2.º | 437 | 8 |
| 3.º | 235 | 5 |
| 4.º | 120 | 11 |
| 5.º | 14 | 5 |

Una persona con 2 solicitudes en el origen y 648 filas en silver no es un error aislado. En 151 de los 156 casos el nombre en silver tampoco coincide con el del origen. Además, en 58 casos silver guarda dos RUT para el mismo decreto y unidad.

No sé la causa. Hipótesis: que el cruce que asigna la persona a la solicitud use una clave que no es única, o que en algunos casos tome el RUT de quien tramita en vez del titular.

### 3.3 Estado desactualizado

| Origen | Silver | Solicitudes |
|---|---|---|
| Firmado | Aprobado Nivel III | 2.724 |
| Aprobado Nivel I | Aprobado Nivel III | 25 |
| Aprobado Nivel I | Aprobado Nivel II y III (dos filas) | 12 |
| Aprobado Nivel II | Aprobado Nivel III | 12 |
| Otras combinaciones | | 8 |

Otro dato que apunta en la misma dirección: en silver, 2.803 de las 6.323 filas en Aprobado Nivel III tienen fecha de firma, mientras que solo 109 de las 100.508 filas Firmadas la tienen. Es decir, la fecha de firma aparece casi solo en filas cuyo estado no dice Firmado.

Para gold esto no excluye el decreto (carga estados 6 y 8) pero deja mal el estado. Si el reporte es más antiguo que silver (ver 3.5), no se explica porque el origen esté más adelantado: silver sería el que va atrás.

### 3.4 Columna `last_updated`

Está vacía en las 107.864 filas, pero equivale a `fecha_actualizacion_silver`, que sí tiene valor (la última es del 25-11 a las 12:01). No la trato como un problema; solo queda como columna redundante que podrían retirar.

### 3.5 Lo que silver tiene y el reporte no (459 solicitudes)

Silver tiene 459 solicitudes (916 filas) que no están en el reporte: la mayoría en Aprobado Nivel I, II o III, creadas en silver en octubre y noviembre, con año de decreto vacío en 675 de las 916 filas. Probablemente son posteriores al corte del reporte (su última solicitud es del 25-09), pero 271 de las 916 filas están en Firmado o Aprobado Nivel III, así que conviene confirmarlo con la fecha de extracción.

### 3.6 Más de una fila por solicitud

10.581 solicitudes tienen más de una fila en silver (85.241 tienen una, 10.217 dos, y hasta seis). Es esperable con nombramientos compartidos, pero hay que definir cuál es la clave de la tabla: hoy `codigo_decreto` solo no la identifica.

### 3.7 Ids que no se corresponden entre origen y silver

Revisé si, además de los RUT, hay decretos cuyo id cambia entre origen y silver. La conclusión es que **no es un problema general, pero hay casos concretos**.

**Lo general está consistente.** En las 95.363 solicitudes presentes en ambos lados, el mismo id corresponde al mismo decreto: coinciden el tipo, la unidad académica, la fecha de solicitud y la categoría en el 100 % de los casos, incluso en las 283 con otro RUT. Es decir, en esas 283 silver tiene el decreto correcto con la persona equivocada, y buscando por las características del decreto solo en 1 de ellas aparece la persona correcta bajo otro id.

**Los casos concretos son 7.** Son solicitudes del origen que no existen en silver, pero cuya misma persona y mismas características (unidad, tipo y fecha) sí aparecen en silver bajo otro id:

| Id en origen | Id en silver | Tipo | Qué pasa con el id de silver en el origen |
|---|---|---|---|
| 118674 | 97275 | Primer nombramiento | Es el id de otra persona, con el mismo tipo, unidad y fecha |
| 118675 | 98860 | Renovación | Ídem |
| 118676 | 108786 | Renovación | Ídem |
| 118677 | 111029 | Cambio de categoría | Ídem |
| 118678 | 118236 | Renovación | Ídem |
| 216260 | 216263 | Rectificación | Es la misma persona |
| 216264 | 216263 | Rectificación | Es la misma persona: dos ids del origen terminan en uno solo |

Los cinco primeros son los cinco ids consecutivos de una misma persona (2024), que en el origen aparece con 5 solicitudes y en silver con 14 filas. Ninguno de sus 5 ids existe en silver. En su lugar, el RUT de esa persona aparece sobre cinco ids que en el origen son decretos de otras personas del mismo lote (igual tipo, unidad y fecha). Esto encaja con la idea de que, al asignar la persona a un decreto, la ingesta puede mezclar decretos de un mismo lote.

También lo miré al revés: de los 459 ids que solo existen en silver, 4 son decretos que el origen tiene con otro id (diferencias de entre 160 y 5.360).

**Lo que descarté.** Los 394 casos en que el número de decreto difiere entre origen y silver con el mismo RUT no son una inconsistencia: son solicitudes sin número de decreto en el origen (rechazadas o en proceso). Y la búsqueda por unidad, tipo y fecha sin considerar a la persona no sirve como prueba, porque muchos decretos comparten esos tres datos.

**Hipótesis (por confirmar con ellos):** cuando varios decretos comparten unidad, tipo y fecha, la ingesta asigna persona e id por orden de llegada en vez de por una clave propia, y el orden cambia entre cargas.

### 3.8 Contraste con el resumen del equipo

Mis cifras coinciden con el resumen en: 95.603 solicitudes, 231 que no están en silver, 240 en total tras sumar las 9 en proceso, y los 156 con otro RUT. Difieren o quedan por revisar en:

- 283 con otro RUT en mi cruce contra 156 en el resumen: creo que la diferencia son casos excluidos por la regla de negocio, pero no lo verifiqué.
- "8 solicitudes de 1973" contra año de decreto 1979 en la columna.
- "Silver es igual en DEV y PROD": yo solo leí PROD, no lo comprobé.
- "Gold PROD no se ejecuta desde el 24/11": no lo verifiqué.
- No miré `decrees_current`, la otra tabla que cita el resumen.

## 4. Pauta de la reunión (45 minutos)

**Objetivo:** salir con una explicación de por qué se pierden estos casos en la ingesta, un responsable y una fecha para cada uno.

| Min | Tema | Qué quiero que quede claro |
|---|---|---|
| 5 | Contexto y cifras | Que ven los números del punto 1 y de dónde salen |
| 10 | Solicitudes que no llegan (3.1) | Por qué el endpoint no entrega las Rectificaciones firmadas y las de "R" antiguas |
| 10 | RUT distinto e ids que no se corresponden (3.2 y 3.7) | Cómo se asigna la persona a la solicitud y por qué unos pocos RUT concentran tantas filas |
| 8 | Estado y fechas de firma (3.3) | En qué momento se actualiza el estado y por qué la fecha de firma casi no aparece en filas Firmadas |
| 5 | Clave de la tabla (3.6) | Cuál es la clave única de `decrees_requests` |
| 7 | Acuerdos | Responsable y fecha por cada punto, y cómo vamos a verificar que quedó resuelto |

### Preguntas para Ingeniería

1. ¿El endpoint de origen entrega las Rectificaciones? Si no, ¿se pueden pedir por otra vía, o hay otra fuente?
2. De las 240 solicitudes, ¿cuáles reconocen como pérdida de la ingesta y cuáles como un criterio del endpoint?
3. ¿Cómo se determina el RUT que va en cada fila de `decrees_requests`? ¿Qué pasa cuando hay más de una persona asociada al decreto?
4. ¿Por qué aparecen cinco RUT con cientos de filas? ¿Son cuentas de tramitación, usuarios genéricos u otra cosa?
   Y para los 7 casos de la sección 3.7: ¿cómo se asigna el id de decreto cuando varios decretos comparten unidad, tipo y fecha? ¿Puede cambiar entre cargas?
5. ¿Cuándo y cómo se actualiza el estado cuando una solicitud se firma? ¿Y la fecha de firma?
6. ¿Cuál es la clave única de la tabla?
7. ¿Silver DEV y PROD son idénticos y siguen la misma lógica? ¿Hay una carga que explique las 2.371 filas creadas el 24-11?

### Preguntas para el área de origen

1. ¿En qué fecha se extrajo el reporte? (para cerrar el punto 3.5)
2. ¿Las 258 Rectificaciones deberían estar en el endpoint?

### Qué pido como salida

- Un responsable y una fecha por cada hallazgo.
- Que me avisen cuando la ingesta quede corregida para volver a correr esta comparación y confirmar que las diferencias bajaron.
- Acordar cómo compartimos las listas de casos: propongo enviar solo los números de solicitud y no las listas con RUT, nombre y correo.

## 5. Qué puedo repetir

La comparación se puede volver a correr en minutos contra silver. Si me indican la fecha de extracción del reporte o un reporte nuevo, actualizo las cifras.
