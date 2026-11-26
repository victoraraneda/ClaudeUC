# Lecciones de contraste-tablas

Qué se aprendió al comparar tablas en este proyecto. **Léelo antes del paso 1 de la skill.**

## Cómo se mantiene
- Al terminar un contraste, propón al usuario las lecciones nuevas (una frase de regla, el motivo con su evidencia y la fecha). **No las guardes sin su OK.**
- Solo entran lecciones **verificadas** (con un conteo, una consulta o un archivo que las respalde). Nada que sea una sospecha.
- Sin datos personales: ni RUT, ni nombres, ni correos, ni filas. Solo conteos y nombres de columnas.
- Si una lección deja de ser cierta, se corrige o se borra, no se deja convivir con la nueva. Revisión general cada cierto tiempo (skill `consolidate-memory`).

## Lecciones

### 1. Un cruce por texto pierde los ceros a la izquierda
Al cruzar un campo que en una tabla es entero y en otra texto con relleno (`45` contra `045`), usa `TRY_CAST(... AS INT)` en ambos lados. Un `JOIN` con `CAST(... AS STRING)` descartó 62.426 filas (24 %) de `estudiante.transferencias_externas` con `numero_curso`. *(2026-11-11, P-04)*

### 2. Valida una re-ejecución con la huella de contenido, sin la marca de tiempo
Para confirmar que un cambio no alteró los datos, compara filas, distintos de la clave y `EXCEPT` en ambos sentidos (debe dar 0 y 0), **excluyendo las columnas de fecha de la corrida** (p. ej. `fecha_ultima_actualizacion`). Si no, siempre habrá diferencias. *(2026-11-16, tandas del renombre del RUT)*

### 3. El viaje en el tiempo de Delta tiene un límite cercano a 168 horas
Para comparar contra la versión anterior de la tabla, primero mira cuánto hace que se creó. Pasado ese plazo no se puede: valida re-ejecutando la lógica original sobre las fuentes actuales y comparando contra la tabla nueva (0 y 0). *(2026-11-16, `master_data`)*

### 4. Dev y prod pueden leer de Silver distinto
Un gold de dev lee `silver_dev` y el de prod `silver_prod`, así que los conteos pueden diferir sin que haya error (`pcd.fact_decreto`: 92.901 en dev y 94.252 en prod). Antes de dar una diferencia por mala, compara también los orígenes. *(2026-11-19, P-30)*

### 5. Compara los tipos de columna, no solo el contenido
Una columna puede ser `BIGINT` en dev y `STRING` en prod con el mismo contenido (`id_estado_solicitud_decreto` e `id_tipo_decreto`). Revisa `information_schema.columns` además del conteo. *(2026-11-19, P-30)*

### 6. Define la clave completa antes de comparar por id
Un id puede tener varias filas (en `decrees_requests`, 10.581 solicitudes con más de una fila por nombramientos compartidos). Compara por id más la columna que lo hace único (p. ej. unidad académica) o los conteos saldrán inflados. *(2026-11-25, decretos)*

### 7. Valida una llave con una contraprueba
Para confirmar que dos campos son la misma llave, cruza también con un campo candidato distinto: si da casi cero coincidencias, la llave elegida es la correcta (id de decreto contra número de decreto: 2 de 15.738 coincidencias de RUT, contra el 99,1 % con la llave correcta). *(2026-11-26, decretos)*

### 8. Normaliza fechas y RUT antes de comparar entre sistemas
Los formatos pueden diferir (`dd/mm/aaaa` en el origen y `aaaa-mm-dd` en silver). Compara fechas ya convertidas y RUT sin puntos ni guion. Cuando el listado trae datos personales, transforma el RUT en un código irreversible en el equipo y compara con eso; nunca lo muestres. *(2026-11-25, decretos)*

### 9. Buscar por características sin la persona no discrimina
Muchos decretos comparten unidad, tipo y fecha (se emiten en lotes). Una búsqueda que no incluya a la persona devuelve coincidencias que no prueban nada. Inclúyela en la clave. *(2026-11-26, decretos)*

### 10. Un archivo `.csv` puede ser en realidad un Excel
Antes de leerlo, mira los primeros bytes: si empieza con `PK`, es un `.xlsx` (abrir con `openpyxl`), aunque la extensión diga `.csv`. *(2026-11-25, reporte de decretos)*

## Propuestas pendientes de OK
_(ninguna)_
