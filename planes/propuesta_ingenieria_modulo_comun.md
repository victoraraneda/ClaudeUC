# Propuesta: módulo común versionado para documentar en Unity Catalog desde los VDP

De: Victor Araneda, Dirección de Datos y Cómputo · 2026-11-25

## 1. Qué les pido

Quiero poder documentar las tablas Gold en Unity Catalog (comentarios y tags de gobierno) desde el propio VDP, con una sola copia del código en vez de una copia por producto. Necesito su ayuda en tres frentes: un Volume por ambiente donde viva ese código, un paso del CI que lo publique, y permisos de lectura para la cuenta que ejecuta los Jobs. El detalle está en la sección 5.

Por ahora lo único que les pido decidir es la **Fase 0** (sección 6): una prueba en dev para confirmar que un Job serverless puede importar el código desde un Volume. De su resultado depende todo lo demás. Les pido que me digan si pueden hacerla y en qué plazo.

## 2. Contexto y problema

Cada VDP (notebook de Lakeflow Designer que construye una tabla Gold) puede ahora crear su tabla y documentarla en la misma ejecución, leyendo la ficha desde la tarea de ClickUp del producto. Lo probé en dev con dos productos, `academico.estaciones_regionales` y `funcionario.personas`.

El código que documenta (el "bloque", versión 1.5, unas 450 líneas contando el lector de ClickUp) está hoy pegado dentro del último nodo python de cada VDP. Con dos productos es manejable. Con los 35 VDP de `pcd` que faltan por pasar a producción y el resto de los productos Gold, tiene tres costos:

- Corregir un error implica editar y desplegar cada producto.
- Cada VDP queda con la versión del bloque que tenía al crearse. Cada ejecución registra la versión que corrió, pero eso permite detectar la diferencia, no corregirla.
- Esas líneas viajan dentro del JSON del notebook, donde son difíciles de revisar en un merge request. Ese código escribe comentarios y tags en Unity Catalog, y me interesa que se revise en un solo lugar.

## 3. Propuesta

El módulo vive en el repo y se revisa por merge request. El CI lo copia a un Volume en cada ambiente (dev en cada push, prod en cada tag) y los VDP lo importan desde ahí.

```
repo (rama dev / main)
  doc_uc/
     |  CI: copia en cada push a dev, y en cada tag para prod
     v
Volume de cada ambiente
  /Volumes/gold_dev/gobernanza/codigo/doc_uc/v1_5/
  /Volumes/gold_prod/gobernanza/codigo/doc_uc/v1_5/
     ^
     |  import (versión fija)
VDP (Job ejecutado como git.pcd)
```

El nodo final de cada VDP pasaría de unas 450 líneas a esto:

```python
import sys
sys.path.insert(0, "/Volumes/gold_dev/gobernanza/codigo/doc_uc/v1_5")
from doc_uc import documentar
documentar(tabla=table, task_id="86b8tqvf1", spec=SPEC_APROBADA,
           avisos="gold_dev.gobernanza.documentacion_avisos_v2")
```

Cada VDP conserva solo lo propio del producto: el `task_id` de ClickUp y su `SPEC_APROBADA`, que es la ficha aprobada con la descripción y la clasificación de sensibilidad de cada columna. Las rutas con `gold_dev` las convierte a `gold_prod` el `sed` que ya usa el despliegue a producción. El módulo mismo no lleva ninguna ruta de ambiente: la tabla de avisos se le pasa como parámetro.

Condiciones de diseño que propongo, y que me gustaría que revisen:

- **Versión inmutable.** Cada versión vive en su propio directorio (`v1_5/`). En prod el CI debería publicar solo si el directorio no existe y fallar si existe, para que una versión publicada no cambie. En dev se podría permitir sobrescribir mientras una versión está en desarrollo. Cambiar de versión es cambiar una línea en cada VDP; es más trabajo que tener el código en un solo lugar, pero hace explícito cuándo cambia lo que corre en producción.
- **Si el módulo no se encuentra,** el VDP sigue cargando sus datos (la documentación ocurre después de la carga). El nodo capturaría el error de import y dejaría una fila en la tabla de avisos con el estado `MODULO_NO_ENCONTRADO`, para no dejar una tabla sin documentar sin ningún rastro. Si prefieren que el Job falle en ese caso, es una decisión de ustedes; lo pregunto en la sección 9.
- **Quién escribe en el Volume.** El código del Volume se ejecuta como `git.pcd` y puede escribir metadatos en prod, así que `WRITE VOLUME` en el Volume de prod debería tenerlo solo la identidad del CI, ejecutada desde tags protegidos, sin subidas manuales. Las subidas a mano que menciono en la Fase 0 son solo para dev.
- **Rollback.** Volver atrás es apuntar el VDP al directorio de la versión anterior, por lo que las versiones anteriores no se borran. La política de retiro de versiones antiguas la definirían ustedes.

## 4. Lo que sé del despliegue y lo que no pude verificar

Lo que sé viene del `README.md` y del `.gitlab-ci.yml` de `designer_data`; si algo está desactualizado, corríjanme:

- En dev, el push a `dev` ejecuta `deploy_designer_dev`, que corre el Job de cada notebook cambiado como `git.pcd`.
- En prod, un tag sobre `main` ejecuta `deploy_designer_prod`, que importa solo el notebook, cambia `_dev` por `_prod` con `sed` y hace upsert del Job como `git.pcd`.
- Por eso un `.py` común dentro del repo no llegaría a prod sin modificar el CI, y por eso propongo el Volume.

Lo que no pude verificar con mis permisos:

- Si el CI puede publicar a un Volume: los jobs vienen de `pcd_uc/platform` (`ci/elt_designer_visual/` y `cd/elt_designer_visual/`), que no puedo leer.
- Si `git.pcd` puede leer un Volume: `git.pcd` es el usuario `git.pcd@uc.cl` y no tengo `READ METADATA` sobre `gold_dev` ni `gold_prod`, así que no veo sus permisos.
- Si un Job serverless puede importar código desde `/Volumes/...` en un nodo de Designer. Es el objetivo de la Fase 0.

Hoy `gold_prod` no tiene ningún Volume y `gold_dev` tiene seis, ninguno relacionado con esto.

## 5. Solicitudes

Las filas 1 a 3 son requisito de la Fase 0 (solo en dev); la fila 4 es la Fase 0 misma. El resto va después.

| # | Qué | Quién | Ambiente |
|---|---|---|---|
| 1 | Crear el Volume `gobernanza.codigo` (el nombre lo definen ustedes) | Ingeniería | dev y prod |
| 2 | Permisos: `READ VOLUME` para `git.pcd@uc.cl` (o su grupo), `WRITE VOLUME` solo para la identidad del CI, y los permisos de uso de catálogo y esquema que correspondan | Ingeniería | dev y prod |
| 3 | Lectura para `git.pcd@uc.cl` del secret scope del token de ClickUp (hoy `ddc-doc-clickup`, clave `clickup_token`) | Ingeniería | dev y prod |
| 4 | Confirmar que un Job serverless importa desde `/Volumes/...` con `sys.path` (Fase 0) | Ingeniería, con una prueba | dev |
| 5 | Crear `documentacion_avisos_v2` en cada ambiente (ya existe en `gold_dev`; el DDL lo envío aparte) con permisos para Gobierno de datos y para `git.pcd` | Ingeniería | prod |
| 6 | Paso de CI que copie `doc_uc/` al Volume en una ruta con versión, antes de importar los notebooks y sin sobrescribir en prod; que el despliegue falle si el VDP pide una versión que no está publicada | Ingeniería | dev (push) y prod (tag) |
| 7 | Cuenta de servicio de ClickUp con alcance mínimo, y cierre del token personal que hoy está en el secret scope de forma temporal | Ingeniería y Gobierno de datos | dev y prod |
| 8 | Retención de la tabla de avisos. Propongo 400 días; hay que validarlo con Gobierno de datos | Gobierno de datos | prod |

## 6. Plan por fases

| Fase | Qué se hace | Quién | Cuándo termina |
|---|---|---|---|
| 0. Prueba en dev | Crear el Volume de dev, subir el módulo a mano y correr un VDP piloto (`estaciones_regionales`) que lo importe, ejecutado como `git.pcd` | Ingeniería y yo | El Job termina en SUCCESS, importa el módulo y deja su fila en la tabla de avisos. También se prueba el caso de versión inexistente |
| 1. CI en dev | El CI publica el módulo en cada push a `dev` | Ingeniería | Un cambio al módulo aparece en el Volume sin intervención manual, y un VDP que lo usa corre como `git.pcd` |
| 2. Producción | Volume de prod, permisos, tabla de avisos de prod, cuenta de servicio de ClickUp y publicación por tag | Ingeniería | Un VDP piloto corre en prod y deja su fila de avisos |
| 3. Extensión | Pasar los demás productos al módulo, empezando por las tablas `pcd` que no dependen de otras | Yo | Cada VDP llama al módulo con su versión fija |

Antes de producción también falta, y no depende de esta propuesta, que el Coordinador de Gobierno firme la spec aprobada de cada producto. En prod el bloque aplica esa spec tal como viaja en el commit del VDP, y en una revisión interna del diseño acordamos no pasar a producción sin esa firma.

## 7. Alternativas que consideré

1. `.py` común dentro del repo, importado con `sys.path`. El CI de prod importa solo notebooks, así que de todos modos habría que modificarlo, y en dev la ruta del Git folder está ligada al home de un usuario.
2. Paquete `.whl` instalado vía `environment` o `libraries` del Job. Resuelve el versionado y las dependencias, pero exige un pipeline de build y cambiar el `.job.json`, que el CI hoy limpia. Puede ser el destino a largo plazo.
3. Notebook común con `%run`. No sé si un `.designer.ipynb` lo admite, y me parece lo menos robusto para producción.
4. Seguir copiando el bloque en cada VDP. Es lo que hay hoy y no escala.

## 8. Riesgos

- **Ejecución de código desde un Volume.** Quien pueda escribir en el Volume de prod ejecuta código como `git.pcd`. Por eso propongo escritura solo para el CI, desde tags protegidos, y que el módulo pase siempre por merge request.
- **Orden de despliegue en prod.** Si el tag despliega un VDP antes de que exista el módulo, el VDP carga pero no documenta. La solicitud 6 pide que el CI publique el módulo primero y falle si falta.
- **Cambio del módulo sobre productos ya aprobados.** Lo cubre la versión fija por directorio.
- **Token personal de ClickUp.** Sigue en el secret scope de forma temporal. La solicitud 7 lo cierra antes de prod.
- **Verificación del `sed`.** El CI comprueba que no quede ningún `_dev` en el notebook. El módulo no lleva rutas de ambiente, así que no debería afectarlo.
- **Documento con nombres internos.** Este texto menciona nombres de scope, rutas del repo de plataforma y cuentas. Les pido tratarlo como interno.

## 9. Qué está hecho

El bloque v1.5 está desplegado en dev en los dos productos y probado en vivo en el modo que documenta sin recargar los datos. Existe la tabla de avisos v2 en dev, con 16 columnas (ambiente, versión del bloque, estado de la tarea, quién ejecutó, avisos críticos, entre otras). Tengo 16 pruebas de casos de falla con un `spark` simulado: ClickUp caído, tarea cambiada, columna sensible sin clasificar, dato personal en una descripción y tabla de avisos sin permiso, entre otras. El bloque no permite bajar una clasificación de sensibilidad por una edición de la tarea de ClickUp y guarda el valor anterior de cada comentario y tag para poder revertir. La prueba del caso "módulo no encontrado" falta, porque el módulo aún no existe.

De Gobierno faltan la firma de la spec de cada producto y la definición de una etiqueta de gobierno llamada `subdominio`.

## 10. Preguntas

1. ¿Pueden hacer la Fase 0, y en qué plazo? Es independiente de las demás.
2. ¿Les parece razonable el enfoque general (repo, CI y Volume por ambiente), o prefieren otra de las alternativas de la sección 7?
3. Si el import del módulo falla en prod, ¿prefieren que el Job continúe y deje el aviso, o que falle?
4. ¿Quién asume cada solicitud de la sección 5 y con qué plazo?
5. ¿Ya existe un lugar para código compartido que debería usar en vez de esto?
