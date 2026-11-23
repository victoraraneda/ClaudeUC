# Guía: token de ClickUp para que el VDP lea la tarea del producto (P-32)

**Regla:** el valor del token lo crea y lo guarda **una persona** (tú o quien administre el scope). **No se pega en el chat** ni en archivos del proyecto; yo no lo veo ni lo ingreso.
Estado (2026-11-23, solo lectura): en el workspace ya existe un scope llamado `clickup` (backend Databricks), pero tu usuario **no tiene permiso para listar sus claves ni sus permisos**
(`secrets/list` y `ruleSets/get` denegados); por eso no sé qué hay dentro ni quién lo administra. No lo toqué.

## Decisión previa: ¿qué scope usar?
- **Opción 1 (recomendada): un scope propio**, por ejemplo `ddc-documentacion-uc`, con la clave `clickup_token`. Así no dependes del scope ajeno ni mezclas usos.
- **Opción 2:** pedir a quien administra `clickup` que te dé `READ` y confirmar que la clave contiene un token de **cuenta de servicio** (no personal) y que su uso para esto está permitido.
El bloque acepta cualquiera: `agregar_bloque.py --secret-scope <scope> --secret-key <clave>` (por defecto `clickup` / `token`).

## Paso 1. Token de ClickUp (lo haces tú o el dueño de la cuenta)
1. Usar una **cuenta de servicio dedicada** (en el workspace existe el miembro compartido "Catálogo de Datos UC": confirmar con el DDC si se puede usar para esto), no el usuario personal de un analista.
2. Esa cuenta debe tener acceso de **solo vista** a la lista *Productos base* (y sus tareas). ClickUp no ofrece tokens de solo lectura: el límite lo ponen los permisos de la cuenta.
3. ClickUp → avatar → *Settings* → *Apps* → *API Token* → *Generate*. Copiarlo solo para el paso 2.
Nota: si la cuenta es *Guest*, la lista de miembros del workspace puede no estar disponible; en ese caso `responsable_tecnico` quedaría vacío y el bloque lo avisa como brecha.

## Paso 2. Guardarlo en Databricks (lo haces tú, en tu terminal)
```bash
# crea el scope (una vez)
databricks secrets create-scope ddc-documentacion-uc -p DEFAULT
# guarda el token: el comando lo pide por teclado, no queda en el historial ni en la pantalla
databricks secrets put-secret ddc-documentacion-uc clickup_token -p DEFAULT
# NO ejecutar put-acl sobre tu propio usuario: quien crea el scope ya tiene MANAGE (incluye leer y escribir) y ese comando lo REEMPLAZA por READ
# (error mío en la primera versión de esta guía). Solo se usa para otras identidades, p. ej. el service principal de Ingeniería en prod.
```
(Usar el CLI nuevo `C:\databricks_cli\databricks.exe` y `DATABRICKS_CLI_DO_NOT_EXECUTE_NEWER_VERSION=1`.) En producción, Ingeniería crea su propio scope/clave y da `READ` al service principal.

## Paso 3. Verificación de punta a punta (la hago yo cuando me avises el nombre del scope y de la clave)
Una ejecución única en dev, sin imprimir el token ni el contenido de la tarea: lee la tarea `86b8tqvf1` con el lector, compara el **hash** con el de la spec aprobada y muestra solo conteos
(columnas leídas, campos vacíos, estado de la tarea, si resolvió el correo del responsable). Si falla, el mensaje dice la causa sin exponer datos.

## Higiene del token
- Rotarlo si alguien con acceso al scope se va del equipo; revocarlo en ClickUp si hay sospecha de fuga.
- Nada de loguear cabeceras ni respuestas crudas (el bloque no lo hace).
- Cualquiera con `READ` sobre el scope puede leer el valor: mantener la lista corta (usuario/servicio que ejecuta el VDP).

## Uso TEMPORAL con el token personal del usuario (decisión del 2026-11-23, solo para la prueba en dev)
- El usuario decide probar con su token personal y cambiarlo después por el de una cuenta de servicio. Riesgo asumido: el token personal puede **modificar** en ClickUp todo lo que el usuario puede editar (no existe token de solo lectura); el código del bloque solo hace GET.
- Condiciones: scope **solo con READ para el propio usuario**; uso únicamente en dev; **no se programa ningún job con él** (solo ejecuciones puntuales); no se usa en producción.
- Cierre de la prueba (obligatorio): (1) borrar la clave: `databricks secrets delete-secret ddc-documentacion-uc clickup_token -p DEFAULT`; (2) en ClickUp regenerar el token personal (invalida el anterior); (3) cargar el token de la cuenta de servicio en el mismo scope/clave y dar READ al service principal que corresponda.
- Registrar el cambio en la bitácora cuando se haga.

## Si el terminal no deja escribir/pegar el token (PowerShell, sin teclear el token)
Copiar el token en ClickUp (Ctrl+C) y, en PowerShell, sin pegarlo en la terminal:
```powershell
$env:DATABRICKS_CLI_DO_NOT_EXECUTE_NEWER_VERSION = "1"
$t = (Get-Clipboard -Raw).Trim()
& "C:\databricks_cli\databricks.exe" secrets put-secret ddc-documentacion-uc clickup_token --string-value $t -p DEFAULT
Remove-Variable t; Set-Clipboard -Value " "
```
El token solo pasa por el portapapeles y una variable; en el historial queda solo el nombre `$t`. Después, comprobar que existe (solo nombres): `databricks secrets list-secrets ddc-documentacion-uc -p DEFAULT`.
El bloque hace `.strip()` del token por si se guardó con un salto de línea.

## Corrección (2026-11-23): el scope `ddc-documentacion-uc` quedó con el usuario solo en READ
Síntoma: `secrets/put permission` denegado al guardar el token; `list-secrets` sí funciona y `list-acls` no. Causa más probable (verificar con un administrador): se ejecutó
`put-acl ddc-documentacion-uc victor.araneda@uc.cl READ`, que **reemplazó** el MANAGE del creador por READ; así ya no puede escribir ni cambiar permisos. La instrucción de dar READ al propio usuario era innecesaria y mi guía la incluía por error.
Salida sin administrador: crear un scope nuevo, **guardar el token primero y no ejecutar `put-acl` sobre el propio usuario**: scope `ddc-doc-clickup`, clave `clickup_token`.
El scope huérfano `ddc-documentacion-uc` (vacío) lo puede borrar un administrador del workspace cuando convenga.
