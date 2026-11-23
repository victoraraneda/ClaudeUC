# Documentación en Unity Catalog: registro + notebooks (P-29)

Diseño completo: `planes/diseno_documentacion_replicable.md`. Estado: **construido y probado en `gold_dev` (2026-11-17)**;
**falta el paso a producción por Ingeniería** (carpeta/repo, job y service principal; ver sección 7 del diseño).

## Piezas
| Pieza | Dónde (dev, hoy) | Archivo local |
|---|---|---|
| Registro append-only | `gold_dev.gobernanza.productos` y `.columnas` | `planes/ddl_registro_documentacion.sql` (v2) |
| Librería común | `/Workspace/Users/victor.araneda@uc.cl/documentacion_uc/doc_uc_lib` | `doc_uc_lib.py` |
| 1. Carga de CSV al registro | `…/documentacion_uc/doc_uc_01_cargar_registro` | `doc_uc_01_cargar_registro.py` |
| 2. Aplicación a Unity Catalog | `…/documentacion_uc/doc_uc_02_aplicar` | `doc_uc_02_aplicar.py` |
| CSV de entrada (ejemplos) | `…/documentacion_uc/entradas/academico.<tabla>_{productos,columnas}.csv` | `documentacion/academico.<tabla>/` |

Los notebooks se importan con `databricks workspace import <ruta> --file <py> --language PYTHON --format SOURCE --overwrite`.

## Cómo se usa (analista, `gold_dev`)
1. Con los 2 CSV de la spec (los genera el Coordinador de Gobierno; si no existen, un borrador marcado como no oficial),
   dejarlos en `…/documentacion_uc/entradas/` (o en un Volume).
2. **Cargar** (primero de prueba): `doc_uc_01_cargar_registro` con `ruta_productos`, `ruta_columnas` y `ejecutar=false`;
   revisar errores/advertencias; repetir con `ejecutar=true`. Vuelve a cargar igual → inserta 0 filas (idempotente).
3. **Aplicar** (primero de prueba): `doc_uc_02_aplicar` con `esquema`, `objeto`, `modo=dev`, `ejecutar=false`; revisar el SQL
   propuesto; luego `ejecutar=true`. Al terminar debe informar 0 pendientes.
4. Repetir el paso 3 cuando cambie la definición (cargar el CSV nuevo → aplicar). Un cambio de granularidad, llave,
   vocabulario o clasificación vuelve a Spec Gold (manual UC v0.2).

## Reglas que aplican los notebooks
- Vocabularios y `dominio` en snake_case (se convierten al cargar y se avisa); `multiples_fuentes` exige `detalle_fuentes`.
- `responsable_tecnico` debe ser un correo. `subdominio`: advertencia si falta (aún no definido); si viene, snake_case y
  sin variantes de uno ya usado (vocabulario abierto: se alimenta del propio registro).
- Solo se escribe lo vacío o distinto (no se hacen `ALTER` innecesarios). No toca datos, solo COMMENT y tags.
- **`modo=prod`** usa `gold_prod`, **falla** si hay columnas sin definición o errores y está pensado para el service
  principal. El catálogo no es parámetro (dev → `gold_dev`, prod → `gold_prod`).
- Los notebooks nunca borran ni actualizan filas del registro.

## Ejecución por job (ejemplo, una tarea de notebook con parámetros)
`notebook_task.base_parameters = {"esquema": "academico", "objeto": "<tabla>", "modo": "dev", "ejecutar": "false"}`.
El resultado (JSON con cobertura, sentencias, errores, avisos) sale con `dbutils.notebook.exit` y se lee con `jobs get-run-output`.

## Pruebas hechas (2026-11-17)
- Carga de `estaciones_regionales` y `secretos_comerciales`: 1 ficha + 14 y 11 columnas; repetir la carga inserta 0.
- Aplicación `modo=dev` sobre ambos: **0 sentencias** (coincide con lo aplicado antes a mano).
- `modo=prod` en solo lectura sobre `estaciones_regionales`: falla (el objeto aún no existe en `gold_prod`), sin escribir nada.

- Prueba positiva (2026-11-17): se cambió 1 descripción en el CSV → la carga insertó 1 fila → la aplicación generó exactamente 1 sentencia y quedó en 0 pendientes; se restauró el texto original y la comprobación final dio 0.

## Pendiente
- Decisiones de Ingeniería/Gobierno (sección 7 del diseño): carpeta del repo, CSV en Volume, tags gobernados (P-17), cómo lee
  prod el registro (vive en `gold_dev`), `subdominio`.
- Commit detallado para Ingeniería (skill `redactar-commit-paso-prod`) cuando el diseño esté aprobado.
