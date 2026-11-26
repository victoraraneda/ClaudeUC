---
name: revision-tecnica-nivel-b
description: Revisa técnicamente un producto Gold o una vista (nivel B del traspaso al Analista Senior): lógica SQL, estructura y tipos, consistencia entre la vista y su origen y operación del VDP, y entrega comentarios que orientan al analista sin reescribir su trabajo. Úsala cuando el usuario diga "revisa este producto", "revisión nivel B", "revisa esta vista", o cuando un analista entregue un producto para revisión. Solo lee; clasifica antes si el caso es nivel A o C y avisa si hay que escalar.
---

# Revisión técnica de nivel B

Del traspaso al Analista Senior (2026-11-18): las revisiones técnicas que no son de gobernanza pasan al Senior. **Nivel A** (gobernanza de datos: datos personales o sensibles,
definiciones que afectan a otras unidades, estándares nuevos) lo revisa siempre el Coordinador. **Nivel B** (revisión técnica de productos y vistas estándar, incluidos cambios de lógica o modelado
dentro de estándares) lo revisa el Senior; el Coordinador muestrea. **Nivel C** (cambios menores sin tocar la lógica, hotfix) se resuelve con verificaciones automáticas y el autochequeo del analista.
Regla de oro de la revisión: **tus comentarios orientan al analista; no reescribes su trabajo.**

Solo lectura (`SELECT`, lectura de notebooks sin outputs). Nada de filas con datos personales: conteos, esquemas y agregados. No comentes ni muevas tareas en ClickUp sin confirmación.

## Lecciones (leer antes y proponer después)
- **Antes de empezar:** lee [`LECCIONES.md`](LECCIONES.md) y las de `qa-producto-gold` y `contraste-tablas`, que esta revisión reutiliza.
- **Al terminar:** si aprendiste algo nuevo y verificable, propónselo al usuario y guárdalo **solo con su OK**.

## Estado del checklist
El checklist de abajo es un **punto de partida** armado con lo que ya sabemos del proyecto. El traspaso prevé que los criterios se acuerden con el Coordinador en la sesión de arranque (revisan tres piezas por separado y comparan);
cuando exista esa lista, se ajusta aquí. Las **verificaciones automáticas** que ya hicieron los analistas junior (nivel C) están **por inventariar**: cuando se conozcan, esta revisión debe partir por ellas y no repetirlas.

## Pasos
1. **Clasifica el nivel** con la tabla del paso 2 de `registro-decision-tecnica`:
   - Si toca qué es dato personal o sensible, una definición que afecta a otras unidades, un estándar nuevo o una derivación a Evaluación de Pertinencia → **nivel A: no lo revises tú.** Avisa al usuario para que lo levante al Coordinador (ver esa skill).
   - Si es un cambio menor sin tocar la lógica o un hotfix → **nivel C:** confirma que pasó las verificaciones automáticas y el autochequeo; revisa solo lo que no cubren.
   - Si no, es **nivel B**: sigue.
2. **Reúne el material** (lectura): la tarea de ClickUp (spec, granularidad, qué entra y qué no, comentarios), el objeto en `gold_dev` (`information_schema`), el VDP en `contexto/<carpeta>/<producto>.yaml.md`
   (o el SQL de la vista) y, si existe, la versión de `gold_prod` para comparar.
3. **Recorre el checklist** y anota cada hallazgo con evidencia (conteo, consulta o archivo):

   **A. Estructura y tipos**
   - Nombres según la biblioteca de estándares (`metodologia/estandares.md`): esquema singular y tablas plural (E-01), RUT y DV con sufijo del dominio o del rol (E-02, E-03), columnas de auditoría al final y en orden (E-04).
   - Tipos coherentes con la spec y con prod si existe (`CAST` y `TRY_CAST`, E-05); compara tipos contra `gold_prod`, que pueden diferir con el mismo contenido.
   - Llave primaria única sobre la **clave completa** (un id puede repetirse legítimamente).
   - Columnas declaradas en la spec contra las del objeto; ojo con una spec desactualizada: léelo en los comentarios de la tarea antes de dar una columna por faltante.

   **B. Lógica SQL**
   - Los `JOIN`: ¿pierden filas (por ejemplo, ceros a la izquierda en cruces por texto) o las multiplican?
   - Los filtros contra lo que la spec dice que SÍ y NO entra.
   - Tratamiento de nulos, de duplicados y de identificadores nulos (si hay estándar, aplícalo y avisa que debe registrarse; si no, es "primera vez": ver `registro-decision-tecnica`).
   - Estados traducidos con `CASE` ("Vigente" y "No vigente") y fechas con `TRY_CAST`.
   - Reconciliación contra Silver hasta dejar un residual explicado (usa `qa-producto-gold` y `contraste-tablas`).

   **C. Consistencia entre vista y origen** (solo vistas)
   - Columnas expuestas ⊆ columnas del origen (`gold_*.academico|funcionario|estudiante`), con nombres y tipos iguales.
   - Cambios de nombre o tipo del origen que rompan la vista (lección: un renombre de esquema en prod rompió una vista con dashboard).
   - Si la vista expone datos personales aún sin clasificar → **sube a nivel A**.

   **D. Operación**
   - El VDP reproduce el resultado (idempotente) y su `job.json` existe y apunta al notebook correcto.
   - Nada con `_dev` fuera de las rutas que el despliegue convierte a `_prod`.
   - Los nodos `sql` leen por nombre completo de tabla (los puentes por vista temporal fallan en Job serverless).

   **E. Documentación**
   - La documentación de Unity Catalog coincide con el objeto real (ver `documentar-producto-uc`).
4. **Clasifica cada hallazgo:** `bloquea` (no puede pasar así), `ajustar` (debe corregirse, no bloquea el resto) o `sugerencia`. Marca aparte lo que sube a **nivel A** o es **caso sin estándar**.
5. **Entrega** (para pegar como comentario de revisión en la tarea, si el usuario lo aprueba):
   ```
   Revisión técnica (nivel B) · <producto o vista> · <fecha>
   Veredicto: aprobado / aprobado con ajustes / devolver
   Bloquea: <hallazgo, evidencia, qué se espera>
   Ajustar: <...>
   Sugerencias: <...>
   Para el Coordinador: <casos de nivel A o sin estándar, o "nada">
   ```
   Cada comentario dice **qué está mal, por qué y qué se espera**, sin dar el código resuelto. Ofrece ejemplos del estándar, no reescribas el SQL del analista.
6. **Aviso al usuario** si algo requiere escalar (nivel A o caso sin estándar): el usuario lo levanta personalmente al Coordinador; ofrece registrarlo en `metodologia/escalamientos.md`.
7. Si el producto cae en el muestreo del Coordinador, anótalo con la skill `muestreo-calibracion`.
