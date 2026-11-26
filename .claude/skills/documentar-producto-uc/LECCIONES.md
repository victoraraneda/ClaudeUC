# Lecciones de documentar-producto-uc

Qué se aprendió al documentar productos en Unity Catalog en este proyecto. **Léelo antes del paso 1 del flujo.**

## Cómo se mantiene
- Al terminar de documentar un producto, propón al usuario las lecciones nuevas (una frase de regla, el motivo con su evidencia y la fecha). **No las guardes sin su OK.**
- Solo entran lecciones **verificadas** (con un conteo, una consulta o un archivo que las respalde). Nada que sea una sospecha.
- Sin datos personales: ni RUT, ni nombres, ni correos, ni filas. Solo conteos y nombres de columnas.
- Si una lección deja de ser cierta, se corrige o se borra, no se deja convivir con la nueva. Revisión general cada cierto tiempo (skill `consolidate-memory`).

## Lecciones

### 1. Unity Catalog acepta cualquier carácter razonable en un valor de tag
Acepta `/`, `,` y tildes (`Director/a de Investigación, DINV`, `Académico`, `Especificación`) y se releen sin daño de codificación. No hace falta limpiar ni transliterar los valores. *(2026-11-11, `estaciones_regionales`)*

### 2. `clasificacion_producto` y `sensibilidad_dato` no se cruzan
Una tabla `Interno` puede tener columnas `Personal`: una clasifica la tabla y la otra cada dato. Se levantó como falsa incongruencia al principio. No las corrijas una con la otra. *(2026-11-11, P-18)*

### 3. La spec puede quedar desactualizada: el objeto manda, y el texto nuevo se confirma
Si una columna se quitó o renombró (`secretos_comerciales`), la evidencia está en los comentarios de la tarea. Documenta el objeto real, y si el texto de la definición se reescribe, **confírmalo con el usuario antes de aplicar**. *(2026-11-11, P-19)*

### 4. Una misma spec puede contradecirse
En `secretos_comerciales` el data steward de origen era distinto en la sección Intake y en la sección Spec Gold. Se usó la de Spec Gold y se dejó anotado. Revisa ambas secciones y avisa. *(2026-11-11, P-19)*

### 5. Unifica el formato de los tags de personas y áreas entre productos
`data_steward_producto` aparecía como `Analista QA — DDC` en un producto y `DDC - Analista QA` en otro. Antes de publicar en serie, usa un solo formato (hoy: `DDC - Analista QA`). *(2026-11-17, P-28)*

### 6. `responsable_tecnico` va con correo, y sale de ClickUp por id de miembro
El correo se obtiene del miembro asignado en la tarea (`clickup_get_workspace_members` entrega el `email`), cruzando por id de miembro y no por nombre. Un tag lo ve cualquiera que explore la tabla: no publiques nombres sueltos. *(2026-11-17, P-28)*

### 7. Reporta las columnas de la tarea que no están en la tabla
`funcionario.personas` tenía `id_fondo_pension` e `id_plan_salud` en la tarea y no en la tabla. No las omitas ni las inventes: queda como brecha para decidir si se agregan al producto o se quitan de la tarea. *(2026-11-23, P-32)*

### 8. La prueba de idempotencia es la segunda ejecución
La segunda corrida debe emitir 0 sentencias. Una variable calculada con el estado capturado antes de aplicar no prueba nada: hay que releer el estado real después. *(2026-11-23, consejo, hallazgo H2)*

### 9. Documentar no debería obligar a recargar los datos
En un producto, re-ejecutar el VDP solo para documentar hizo que el `MERGE` normal borrara 3 filas por cambios en Silver (122 a 119). Para solo documentar usa el modo `doc_solo=true`, y avisa **antes** de ejecutar qué cambiaría en los datos. *(2026-11-23, `estaciones_regionales`)*

### 10. El bloque incrustado en un VDP no admite triples comillas dobles
Rompen la cabecera YAML del nodo. El código incrustado debe usar triples comillas simples. *(2026-11-23, README de `herramientas/doc_en_vdp`)*

### 11. Mira qué hay en prod antes de llevar documentación a un commit
`funcionario.personas` ya existía en `gold_prod` con 42 columnas: un VDP con el bloque habría corrido en prod con una spec que nadie firmó. Consulta siempre qué existe en prod y qué viaja en el próximo commit. *(2026-11-23, consejo)*

## Propuestas pendientes de OK
_(ninguna)_
