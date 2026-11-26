# Registro interno de escalamientos al Coordinador

Decisión del usuario (2026-11-26): **no se crean etiquetas en ClickUp** para escalar (el Coordinador es el administrador del espacio). Cuando un caso hay que llevarlo al Coordinador,
la skill **avisa al usuario** y **el usuario lo levanta personalmente** con él. Este archivo es la memoria interna de esos avisos: qué hay por levantar, qué se levantó y qué se resolvió.

Reglas:
- Solo un resumen del caso, **sin datos personales** (nada de RUT, nombres de estudiantes o funcionarios, correos ni filas). Referencia la tarea de ClickUp por su id.
- Una entrada se agrega **cuando el usuario confirma** que la va a levantar. Las skills nunca comentan ni crean nada en ClickUp para escalar.
- La daily lee las entradas "por levantar" y "levantado" para armar la línea "Para el Coordinador".
- Tipos de escalamiento (del traspaso del 2026-11-18): decisión de nivel A; caso técnico sin estándar; solicitud en riesgo de incumplir el SLA; cambio de prioridad pedido por un solicitante o jefatura; bloqueo de otra área de más de 3 días hábiles.

## Entradas

| ID | Fecha | Tipo | Caso (una frase) | Tarea ClickUp | Estado | Resultado (estándar E-xx o decisión) |
|---|---|---|---|---|---|---|
| _(sin entradas todavía)_ | | | | | | |

Estados: `por levantar` (avisado, el usuario aún no lo conversa con el Coordinador) · `levantado` (conversado, sin respuesta) · `resuelto` (con resultado) · `descartado` (no correspondía escalar; anota por qué).
Numeración: ESC-01, ESC-02… en orden de creación.
