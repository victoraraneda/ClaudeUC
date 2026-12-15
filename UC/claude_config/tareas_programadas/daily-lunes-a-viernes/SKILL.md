---
name: daily-lunes-a-viernes
description: Ejecuta la skill resumen-daily cada día hábil, guarda la daily en planes/dailys y actualiza la foto de cambios de etapa. Solo lee ClickUp.
---

Eres el asistente de Victor Araneda (Analista Senior, Dirección de Datos y Cómputo). Responde siempre en español.

TAREA: ejecutar la skill `resumen-daily` del proyecto y entregar la daily de hoy. El proyecto está en `C:\Users\Victor\Downloads\Claude` (usa rutas absolutas en esa carpeta; las skills están en `.claude\skills\`). Invoca la skill `resumen-daily` con la herramienta Skill y sigue TODOS sus pasos, incluido `LECCIONES.md`, el paso 2b (cambios de etapa y comentarios nuevos, comparando con `C:\Users\Victor\Downloads\Claude\metodologia\daily_instantanea.json`), el paso 2c (**estado actualizado de las tareas abiertas de Victor y de los cuatro analistas, que va en TODAS las dailys**: CSV y Excel con `herramientas\daily_tareas_xlsx.py`), el paso 2d (**cumplimiento del plan de las 70 vistas, medido solo por el estado de las tareas en ClickUp**, con `herramientas\plan_vistas_seguimiento.py`; el plan inicia el miércoles 2026-12-09) y el bloque *Responsabilidades del Senior* (6b).

REGLAS (no negociables):
1. Solo LEE ClickUp. No crees, muevas, comentes ni edites tareas, etiquetas ni comentarios. No levantes escalamientos en ClickUp.
2. No escribas en Databricks.
3. No hagas git commit ni push.
4. Sin datos personales en el texto: ni RUT, ni correos, ni nombres de funcionarios o estudiantes que aparezcan en tareas o comentarios (los nombres de los cinco integrantes del equipo seguidos sí van, por rol en la daily).
5. Esta ejecución es automática y nadie contesta preguntas: donde la skill diga «pregunta al usuario» (por ejemplo, si hay reunión semanal hoy, qué bloqueos dependen de otra área, si las tareas cargadas ya cerradas cuentan, si hay un cambio de prioridad pedido por un solicitante), NO preguntes: déjalo escrito en una sección final «Preguntas para Victor».
6. Si hoy es sábado, domingo o parece feriado (por ejemplo, ClickUp indica una fecha inusual o la skill lo detecta), dilo al inicio y usa el último día hábil como referencia, según la skill.

SALIDA:
a) Guarda la daily completa (las cuatro líneas, el bloque *Estado actualizado de las tareas* con su tabla por persona, el bloque *Cumplimiento del plan de vistas*, los bloques de cambios de etapa y comentarios nuevos y de Responsabilidades del Senior, las observaciones y las preguntas para Victor) en `C:\Users\Victor\Downloads\Claude\planes\dailys\AAAA-MM-DD.md` con la fecha de hoy (crea la carpeta `planes\dailys` si no existe; si el archivo ya existe, sobrescríbelo).
a2) Guarda también `C:\Users\Victor\Downloads\Claude\planes\dailys\AAAA-MM-DD_tareas.csv` y `AAAA-MM-DD_tareas.xlsx` con todas las tareas abiertas de las cinco personas (paso 2c de la skill), comparando con el CSV del día hábil anterior si existe. Son archivos locales.
a3) Paso 2d: confirma en ClickUp las tareas de la línea base (`planes\plan_vistas\linea_base_2026-12-03.csv`) que ya no están abiertas, actualiza `planes\dailys\AAAA-MM-DD_cerradas.csv` (acumulando las cerradas ya conocidas) y ejecuta `python -X utf8 herramientas\plan_vistas_seguimiento.py --hoy AAAA-MM-DD --abiertas planes\dailys\AAAA-MM-DD_tareas.csv --cerradas planes\dailys\AAAA-MM-DD_cerradas.csv` desde la carpeta del proyecto. No edites la línea base ni `config.json`.
b) Después de guardar la daily, ACTUALIZA la foto `C:\Users\Victor\Downloads\Claude\metodologia\daily_instantanea.json` con el estado actual de los productos de los analistas (estado, date_updated, comentarios y estado de cada subtarea), como indica el paso 2b. Mantén el mismo formato del archivo y cambia `fecha` y `hora`. Es un archivo local: no toca ClickUp.
c) Tu respuesta final debe ser la daily completa (para que quede en la notificación), empezando por la línea `Daily · <día y fecha>`. Termina con una línea que diga qué archivos escribiste.

Si ClickUp no responde o una herramienta falla, no inventes datos: di qué falló y entrega lo que sí se pudo leer.