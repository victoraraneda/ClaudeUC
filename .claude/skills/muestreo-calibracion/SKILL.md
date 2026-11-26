---
name: muestreo-calibracion
description: Decide qué revisiones de nivel B muestrea el Coordinador, registra el resultado de cada muestreo y calcula la tasa de coincidencia para saber cuándo bajar de 1 de cada 2 a 1 de cada 5 y pasar de etapa, según el plan de implementación del traspaso al Analista Senior. Úsala cuando el usuario termine una revisión de nivel B, cuente el feedback del Coordinador, o pida el estado de la calibración o la agenda de la reunión semanal. No publica nada en ClickUp.
---

# Muestreo y calibración de las revisiones

Del traspaso al Analista Senior (2026-11-18): el Senior revisa **todo** el nivel B antes de que llegue al Coordinador, y el Coordinador **muestrea**: al inicio **1 de cada 2** productos, con feedback breve como comentario en la tarea y sin reuniones;
baja a **1 de cada 5** cuando las revisiones coinciden. El porcentaje es una propuesta inicial que se ajusta aquí. Registro: [`metodologia/muestreo.md`](../../../metodologia/muestreo.md).
Solo lees y editas ese archivo local; **no comentes ni muevas tareas en ClickUp**. Sin datos personales.

## Lecciones (leer antes y proponer después)
- **Antes de empezar:** lee [`LECCIONES.md`](LECCIONES.md).
- **Al terminar:** si aprendiste algo nuevo y verificable, propónselo al usuario y guárdalo **solo con su OK**.

## Pasos
1. **Lee el registro** y confirma con el usuario la etapa vigente, la fecha de inicio y la tasa de muestreo. Si están en "por definir", **pregúntaselos** antes de seguir (no los supongas).
2. **Cuando termina una revisión de nivel B** (ver `revision-tecnica-nivel-b`): propón una fila nueva con el siguiente número correlativo.
   - Solo cuentan las revisiones de **nivel B**. Un caso de nivel A no se muestrea: lo revisa siempre el Coordinador. El nivel C no se muestrea, salvo excepciones.
   - **Regla de selección (propuesta):** sistemática y mecánica, para que el Senior no elija qué mostrar. Con tasa 1 de cada 2 se muestrea **cada revisión par** (2.ª, 4.ª, 6.ª…); con 1 de cada 5, **cada quinta**
     (5.ª, 10.ª…), contando desde el inicio de la etapa vigente. Si el Coordinador pide ver otra, se muestrea además y no cambia la cuenta.
   - Si toca muestreo, **avísale al usuario**: "este producto va al muestreo del Coordinador". El usuario se lo hace llegar; tú no comentas en ClickUp.
3. **Cuando el usuario cuenta el feedback del Coordinador:** clasifica el resultado (`coincide`, `difiere (menor)`, `difiere (importante)`) y anota, en una frase, los problemas que el Senior **debió haber visto**. Una fila se completa solo con la confirmación del usuario.
4. **Calcula el estado** y preséntalo en una tabla corta: revisiones de nivel B realizadas, muestreadas, % que coincide, cuántos problemas importantes se escaparon y la tendencia de las últimas muestras.
5. **Recomendación de cambio de tasa o etapa**, solo como recomendación (la decisión es del Coordinador):
   - De 1 de cada 2 a 1 de cada 5: cuando las revisiones muestreadas **coinciden**. El traspaso no da un número; propuesta inicial: las **últimas 5 muestras** sin problemas importantes que el Senior debió ver (**verificar** con el Coordinador).
   - Salida de la revisión delegada: cuando el muestreo **no detecta problemas que el Senior debió ver**.
   - Entrada al régimen: cuando el Coordinador solo muestrea el nivel B. Desde ahí, además hay reunión semanal de 30 minutos para bloqueos y pendientes.
6. **Reunión semanal con el Coordinador** (desde el régimen): arma la agenda con los casos `por levantar` o `levantado` de [`metodologia/escalamientos.md`](../../../metodologia/escalamientos.md), el estado de la calibración y los bloqueos de la daily.
7. **Sesión de arranque** (etapa 1): ayúdale a registrar las 3 piezas revisadas por separado, si coinciden en el veredicto y los criterios nuevos acordados. Esos criterios se proponen como cambios al checklist de `revision-tecnica-nivel-b`, que se aplican **solo con el OK del usuario**.

## Límites
- La tasa de coincidencia con pocas muestras es una cifra frágil: dilo cuando haya menos de 5 muestreadas.
- Los umbrales de este archivo son propuestas mías, no del traspaso, y están marcados "verificar".
