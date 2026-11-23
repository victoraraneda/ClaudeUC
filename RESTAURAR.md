# Restaurar el entorno de trabajo en otro computador

Respaldo creado el 2026-11-23. Contiene todo `C:\Users\Victor\Downloads\Claude`:
`CLAUDE.md` (contexto del proyecto), `planes/` (bitácora, pendientes, auditorías), `documentacion/`,
`herramientas/`, `contexto/`, `auditoria_airtable/`, los cubos `.html` y `.claude/skills/` (las 5 skills del proyecto).
No contiene credenciales ni filas de datos (revisado: solo esquema, conteos y metadatos).

## Pasos
1. Clonar/copiar esta carpeta a `C:\Users\<usuario>\Downloads\Claude` (misma ruta idealmente).
2. Abrir Claude Code en esa carpeta: lee `CLAUDE.md` y carga las skills de `.claude/skills/` solo.
3. Memoria de Claude: copiar `_respaldo_memoria_claude\*.md` a
   `C:\Users\<usuario>\.claude\projects\<ruta-con-guiones>\memory\` (la ruta es la de la carpeta con `\` y `:` → `-`,
   p. ej. `C--Users-Victor-Downloads-Claude`; si la carpeta cambia de ruta, el nombre cambia).
4. Databricks CLI v0.272 en `C:\databricks_cli\databricks.exe` y `databricks auth login -p DEFAULT`
   (host `https://adb-1193445751689943.3.azuredatabricks.net`). Definir `DATABRICKS_CLI_DO_NOT_EXECUTE_NEWER_VERSION=1`.
5. Reconectar los conectores (ClickUp, etc.) en la app. Python 3.12 para las herramientas de `herramientas/`.
6. Primer mensaje en la sesión nueva: «Lee planes/bitacora.md y retoma» (ver CLAUDE.md, "Bitácora de retoma").

## Qué NO viaja
Autenticación OAuth de Databricks, tokens/secretos, conectores y el historial de conversaciones.
Lo aplicado en Databricks (tablas `*_dev`) vive en el workspace, no en este respaldo.
