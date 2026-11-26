---
name: registro-decision-tecnica
description: Clasifica un caso técnico (¿hay estándar documentado, es primera vez o es gobernanza de datos?) y redacta el registro de la decisión en 3 a 5 líneas, o la consulta al Coordinador cuando corresponde. Úsala cuando el usuario diga "registrar decisión", "¿hay estándar para esto?", "qué hago con este caso" o cuando una revisión presente un caso técnico (RUT nulo, llave primaria que no se cumple, nombres o tipos fuera de estándar). No publica en ClickUp sin OK.
---

# Registro de decisiones técnicas

Regla del traspaso al Analista Senior (2026-11-18): **la primera vez se pregunta; las siguientes se aplica y se registra.**
El Senior decide solo lo que cae dentro de un estándar existente; lo demás se consulta o es del Coordinador.
Biblioteca de estándares y glosario: [`metodologia/estandares.md`](../../../metodologia/estandares.md).

## Lecciones (leer antes y proponer después)
- **Antes de empezar:** lee [`LECCIONES.md`](LECCIONES.md).
- **Al terminar:** si aprendiste algo nuevo y verificable, propónselo al usuario (regla, motivo con evidencia, fecha) y guárdalo
  **solo con su OK**. Sin datos personales.

## Pasos
1. **Entiende el caso** con conteos y nombres de objetos, sin filas ni datos personales: qué ocurre, en qué producto o vista,
   cuántos registros afecta, qué tarea de ClickUp lo contiene. Si algo no queda claro, **pregunta al usuario qué estás asumiendo** antes de seguir.
2. **Clasifica** el caso:

   | Situación | Quién decide | Qué haces |
   |---|---|---|
   | Gobernanza de datos: qué es dato personal o sensible y cuánta protección requiere; definiciones que afectan a otras unidades; estándares nuevos o excepciones; derivaciones a Evaluación de Pertinencia | **Siempre el Coordinador** (nivel A) | No propongas la decisión como tomada. Prepara la consulta (paso 5) |
   | Lógica o modelado dentro de un estándar ya documentado (cómo tratar registros con RUT nulo, qué hacer si la llave primaria no se cumple, nombres o tipos respecto del estándar) | **El Senior**, y lo registra en la tarea | Busca el estándar en `metodologia/estandares.md`, aplícalo y redacta el registro (paso 4) |
   | Caso técnico sin estándar documentado, o que no encaja en uno existente | **El Coordinador fija el estándar**; el Senior lo documenta | Es "primera vez": prepara la consulta (paso 5) |

3. **Busca el estándar**: por ID (E-xx) y por palabras clave en la biblioteca. Si dos estándares parecen aplicar o ninguno calza del todo,
   trátalo como primera vez. **No fuerces un estándar** para evitar la consulta.
4. **Registro de la decisión** (3 a 5 líneas, para pegar como comentario en la tarea):
   ```
   Contexto: <qué ocurre, en qué producto o vista, con conteos>
   Estándar aplicado: <E-xx y su nombre, y dónde está documentado>
   Decisión: <qué se hace>
   Alternativa descartada: <qué se pudo hacer y por qué no>
   ```
   Ejemplo ilustrativo del traspaso (el criterio real lo define el Coordinador): tabla de origen con registros de RUT nulo; se
   conservan marcados de forma explícita; se descartó excluirlos del producto.
5. **Consulta al Coordinador** (primera vez o nivel A), formato fijo y corto:
   ```
   Caso: <una frase>
   Evidencia: <conteos, producto, tarea>
   Opciones: <A, B, y su efecto>
   Recomiendo: <opción y razón>, o "sin recomendación" si es nivel A
   Necesito: <qué estándar o criterio debe fijar y para cuándo>
   ```
   Si el caso tiene riesgo de plazo, bloquea a otra persona o área, o es de nivel A, indícalo arriba. Puede juntarse con otros en la reunión semanal de 30 minutos.
   **Aviso al usuario:** el Coordinador es el administrador de ClickUp y **el usuario levanta el caso personalmente con él**. No crees etiquetas ni comentes en ClickUp para escalar. Dile claramente "este caso hay que levantarlo al Coordinador", con el texto de arriba listo, y ofrece registrarlo en [`metodologia/escalamientos.md`](../../../metodologia/escalamientos.md) (estado `por levantar`); la entrada se agrega cuando él confirme.
6. **Cuando el Coordinador responde** (el usuario te lo cuenta): marca la entrada del registro como `resuelto`, con el resultado, y propón la nueva fila de la biblioteca (siguiente ID E-xx, regla, alcance, origen con fecha y quién lo definió)
   y el registro de la decisión. La fila se agrega **solo con confirmación del usuario**; luego se socializa en la daily o la retro.
7. **Entrega** el texto listo para pegar. **No comentes ni muevas tareas en ClickUp sin confirmación** (regla del proyecto).

## Notas
- El carril rápido (cambios que no vuelven al backlog ni a la exploración Silver) lo define el Coordinador. Si el caso podría calificar,
  menciónalo en la consulta y no lo decidas tú.
- Los comentarios de revisión orientan al analista; no se reescribe su trabajo.
- Sin datos personales en ningún texto que generes.
