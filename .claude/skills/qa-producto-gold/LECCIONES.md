# Lecciones de qa-producto-gold

Qué se aprendió al hacer QA de productos Gold en este proyecto. **Léelo antes de empezar el QA.**

## Cómo se mantiene
- Al terminar un QA, propón al usuario las lecciones nuevas (una frase de regla, el motivo con su evidencia y la fecha). **No las guardes sin su OK.**
- Solo entran lecciones **verificadas** (con un conteo, una consulta o un archivo que las respalde). Nada que sea una sospecha.
- Sin datos personales: ni RUT, ni nombres, ni correos, ni filas. Solo conteos y nombres de columnas.
- Si una lección deja de ser cierta, se corrige o se borra, no se deja convivir con la nueva. Revisión general cada cierto tiempo (skill `consolidate-memory`).

## Lecciones

### 1. La spec de la tarea puede estar desactualizada: el objeto real manda
Antes de dar una columna por faltante o sobrante, lee los **comentarios de la tarea** de ClickUp. En `secretos_comerciales` la spec traía una columna que se quitó a propósito y otra que se renombró (`sexo_…` a `genero_…`), con evidencia en los comentarios de la tarea; el objeto era lo correcto y la spec la desactualizada. *(2026-11-11, P-19)*

### 2. La prueba válida de un VDP es correr el Job real
Una validación por SQL no detecta el fallo de pasar el resultado de un nodo `source` a uno `sql` por vista temporal en un Job serverless (`TABLE_OR_VIEW_NOT_FOUND`). Los nodos `sql` deben leer las tablas por nombre completo, y la comprobación final es ejecutar el Job. *(Fuente: README de `designer_data`, sección de notas técnicas, leído el 2026-11-24)*

### 3. Después de renombrar columnas, verifica que no quede la antigua
Tras cada re-ejecución que renombra una columna, consulta `information_schema.columns` para comprobar que la columna antigua (`rut`, `dv`) ya no existe en la tabla. *(2026-11-16, decisión del usuario, verificado en `gold_dev.estudiante`)*

### 4. Diferencias en periodos recientes o futuros suelen ser desfase de carga
Si lo que falta o sobra se concentra en los periodos futuros, es fecha de carga, no un error de lógica (`estudiante.secciones`). Antes de levantar un hallazgo crítico, reparte la diferencia por periodo. *(2026-11-11, P-05)*

### 5. Compara los tipos de columna contra prod
Una columna puede ser `BIGINT` en dev y `STRING` en prod con el mismo contenido (`id_estado_solicitud_decreto`, `id_tipo_decreto`). Incluye en el QA un check de tipos contra `gold_prod`. *(2026-11-19, P-30)*

### 6. Para la unicidad, define la clave completa
Un id puede repetirse legítimamente (en `decrees_requests`, 10.581 solicitudes con más de una fila por nombramientos compartidos). Verifica la unicidad sobre la clave completa, no solo sobre el id, o saldrán falsos duplicados. *(2026-11-25, decretos)*

### 7. Silver no siempre es la verdad al reconciliar
Al reconciliar contra Silver, silver puede estar atrasado respecto del origen: 2.724 solicitudes Firmadas en el origen figuraban en Aprobado Nivel III en silver. Si hay una fuente de origen disponible, contrasta también los estados. *(2026-11-25, decretos)*

## Propuestas pendientes de OK
_(ninguna)_
