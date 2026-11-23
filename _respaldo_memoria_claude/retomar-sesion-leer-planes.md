---
name: retomar-sesion-leer-planes
description: "Al retomar este proyecto (sesión nueva o tras un cierre brusco), releer CLAUDE.md y planes/ antes de asumir contexto; otras sesiones pueden haber avanzado"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e44d0d7c-512c-4dec-be6b-f40fa4d64c6d
  modified: 2026-11-11T19:54:02.140Z
---

El trabajo de este proyecto (productos Gold, normalización `estudiante`, documentación UC) se reparte en varias sesiones y
la app se ha cerrado de forma abrupta. El contexto de la conversación no es fiable; el estado real está en archivos.

**Why:** el 2026-11-11 una sesión avanzó (causa de P-04, plan de RUT por tandas, decisión `rut_docente`) sin que yo lo
supiera, y el usuario tuvo que avisarme de que había perdido contexto.
**How to apply:** empezar por `planes/bitacora.md` (estado actual y libro de escrituras en Databricks) y mantenerla al
día tras cada acción. Luego, al empezar o retomar, ordenar archivos por fecha de modificación (`planes/`, `documentacion/`,
`.claude/skills/`, `CLAUDE.md`), leer lo que cambió y resumir al usuario qué encontré antes de seguir. Registrar todo
en `planes/pendientes_e_incongruencias.md` (ítems `P-xx`), no en archivos nuevos. Ver [[databricks-cli-perfil-default]]
para el acceso por CLI.
