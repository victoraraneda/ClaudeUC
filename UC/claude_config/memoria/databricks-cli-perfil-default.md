---
name: databricks-cli-perfil-default
description: "El perfil del Databricks CLI se llama DEFAULT (mayúsculas), no `default`; cómo correr SQL en el warehouse desde la CLI"
metadata:
  node_type: memory
  type: reference
  originSessionId: 9f3ff064-f35c-4f45-ba0b-c2a2c20c5cac
  modified: 2026-11-11T14:14:46.332Z
---

En `~/.databrickscfg` el perfil es `[DEFAULT]`; usar `-p DEFAULT` (con `-p default` falla: "no default profile configured").
Aun así CLAUDE.md dice `default`: corregir al usarlo.

Para correr SQL: `databricks api post /api/2.0/sql/statements --json @archivo.json` con el cuerpo en archivo
(pasarlo en la línea de comandos revienta con WinError 206 si la consulta es larga). Warehouse que estaba RUNNING:
`df8d6251c0eb71da` (gobd_mdi_analyst_sql_compute); `61e808405628d319` (Starter Warehouse) estaba detenido.

**Why:** costó dos intentos fallidos en la auditoría de airtable (2026-11-11).
**How to apply:** usar siempre `-p DEFAULT` y `--json @archivo` para consultas largas.
