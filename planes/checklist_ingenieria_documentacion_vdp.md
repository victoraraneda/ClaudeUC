# Checklist para Ingeniería: código común de documentación en Unity Catalog

Victor Araneda · Dirección de Datos y Cómputo · 2026-11-30

Para documentar las tablas desde el propio VDP (comentarios y tags de Unity Catalog) quiero que el código viva en un solo lugar, un Volume por ambiente, y que los VDP lo importen en vez de llevar cada uno una copia. Esta lista resume qué necesito de ustedes; el detalle está en la propuesta que les envié aparte.

**Un Volume** es el lugar de Unity Catalog donde se guardan archivos (aquí, el código en Python), con los mismos permisos que una tabla: `READ VOLUME` para leer y `WRITE VOLUME` para escribir. Se accede por una ruta tipo `/Volumes/gold_prod/gobernanza/codigo/...`.

| ☐ | Qué | Ambiente | Quién | Está listo cuando |
|---|---|---|---|---|
| ☐ | Crear el Volume `gobernanza.codigo` (el nombre lo definen ustedes) | dev y prod | Ingeniería | Existe y se puede listar su contenido |
| ☐ | `READ VOLUME` para `git.pcd` (o su grupo), `WRITE VOLUME` solo para la identidad del CI, y los `USE CATALOG` y `USE SCHEMA` que correspondan | dev y prod | Ingeniería | `git.pcd` lee un archivo de prueba y solo el CI puede escribir |
| ☐ | Lectura para `git.pcd` del secret scope del token de ClickUp (`ddc-doc-clickup`, clave `clickup_token`). En prod hay que crear el scope | dev y prod | Ingeniería | Un Job como `git.pcd` lee la clave (sin imprimirla) |
| ☐ | Prueba de import desde `/Volumes/...` con `sys.path` en un Job serverless, con un VDP piloto | dev | Ingeniería y yo | El Job termina en SUCCESS e importa el módulo |
| ☐ | Paso de CI que copie el módulo al Volume, en una carpeta con la versión (`doc_uc/v1_5/`), antes de importar los notebooks. En prod no sobrescribe, y el despliegue falla si falta la versión pedida | dev y prod | Ingeniería | Un cambio al módulo aparece en el Volume sin intervención manual |
| ☐ | Cuenta de ClickUp de solo lectura para esta función, su token guardado en el scope de cada ambiente, y cierre de mi token personal (hoy uso el mío, de forma temporal) | dev y prod | Administrador de ClickUp, Gobierno e Ingeniería | La lectura funciona con la cuenta nueva y mi token está revocado |
| ☐ | Crear `documentacion_avisos_v2` en `gold_prod.gobernanza` con el DDL adjunto, con `SELECT` para Gobierno y `MODIFY` para `git.pcd` | prod | Ingeniería | Existe, y un VDP piloto deja su fila |
| ☐ | Definir cuánto tiempo se conservan las filas de esa tabla (propongo 400 días) | prod | Gobierno de datos | Valor confirmado |

## En qué orden
1. **Prueba en dev:** el Volume, sus permisos, el acceso al scope y la prueba de import. De su resultado depende todo lo demás.
2. **El paso de CI** que publica el módulo.
3. **Producción:** el Volume, los permisos, el scope, la cuenta de ClickUp, la tabla de avisos y la retención.

## Notas
- Quien escribe en el Volume de prod ejecuta código como `git.pcd`: la escritura debe ser solo del CI, desde tags protegidos y sin subidas manuales. Las versiones anteriores no se borran: volver atrás es apuntar el VDP a la carpeta anterior.
- Quien ejecute `put-acl` sobre un scope puede reemplazar su propio permiso `MANAGE`.
- No puedo ver los permisos de `git.pcd`: lo compruebo ejecutando un VDP piloto y mirando su fila en la tabla de avisos (lectura de ClickUp correcta y ejecutado por `git.pcd`).
- De mi lado ya están el DDL de la tabla de avisos (en dev ya existe; se los envío con este checklist), el código del módulo y sus pruebas.
