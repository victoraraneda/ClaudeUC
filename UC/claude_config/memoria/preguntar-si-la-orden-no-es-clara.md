---
name: preguntar-si-la-orden-no-es-clara
description: "Si una orden es ambigua, preguntar al usuario si se está asumiendo bien antes de actuar"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 7526a090-6ff7-4be1-be36-0c4e78722848
  modified: 2026-11-25T17:21:47.282Z
---

Cuando una orden no queda clara, preguntar al usuario si estoy asumiendo bien antes de actuar, sobre todo con acciones que escriben o mueven cosas fuera (ClickUp, Databricks, GitHub).

**Why:** el 2026-11-25 tuve que mover las tareas de ClickUp tres veces porque asumí mal a cuáles se refería («las que quedaron en productos base», «las completadas de la lista»). Dos de mis intentos los interrumpió el usuario. Lo dijo expresamente: «de ahora en adelante si no te queda clara la orden pregúntame si estás asumiendo bien».

**How to apply:** con una frase ambigua («todas las tareas», «las de la lista»), decir qué entiendo y pedir confirmación en una sola pregunta corta, con las opciones concretas. Si la orden es clara, actuar sin preguntar de más. Ver [[databricks-cli-perfil-default]] para las reglas de escritura en Databricks, que siguen vigentes.
