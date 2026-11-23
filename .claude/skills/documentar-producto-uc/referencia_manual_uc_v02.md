# Manual de Documentación en Unity Catalog, borrador v0.2 (julio 2026): resumen operativo

Fuente: `/Workspace/Shared/Documentacion Gold/Manual_Documentacion_Unity_Catalog_DDC_v0.2.pdf`
(Línea Analítica y QA, DDC). Es un **borrador**: confirmar cambios de versión antes de apoyarse en detalles.

## Decisiones locales que difieren del manual (2026-11-11)
- Registro en **`gold_dev`** (`gold_dev.gobernanza.productos`/`columnas`), no en un catálogo `gobernanza` aparte.
- Tags **`data_steward_producto`** y **`data_steward_origen`** (el manual dice `steward_producto`/`steward_origen`;
  donde abajo aparezcan los nombres del manual, leer los nuevos).
- Los CSV los genera el Coordinador; la carga se hace con el producto terminado (en pruebas, desde `doc`).
- Los tags de vocabulario controlado se crearán como tags gobernados (aún no creados; ver P-17).

## Principios
1. Fuente única de verdad: un registro único de definiciones; el catálogo es su destino, no su origen.
2. Las definiciones **se construyen, no se redactan**: se acuerdan entre Gobierno de Datos y Data Owner y llegan
   al catálogo tal como se acordaron.
3. Un producto no está terminado si no está documentado (no es una etapa posterior).
4. La IA se usa solo en ambientes no expuestos a usuarios (Silver y Bronze), nunca para inventar definiciones Gold.
5. Toda definición tiene historia (registro append-only).

## Registro (destino previsto)
Catálogo `gobernanza`, esquema `documentacion`: tablas `productos` (grano objeto) y `columnas` (grano objeto-columna),
clave lógica `esquema + objeto` (+ `columna`). Append-only, sin columna de catálogo (misma fila aplica a dev y prod).
Vigencia = `ROW_NUMBER() OVER (PARTITION BY esquema, objeto [, columna] ORDER BY fecha_registro DESC) = 1`,
calculada en un solo módulo de código. **Hoy ese catálogo no existe** (ver P-15 en pendientes).

## Campos
`productos`: esquema, objeto | descripcion, objetivo, granularidad, detalle_fuentes (se componen en el COMMENT) |
tags: dominio, data_owner, steward_producto, steward_origen, responsable_tecnico, clasificacion_producto,
origen_descripcion, fecha_validacion_descripcion, tarea_origen | fecha_registro (no se publica).

`columnas`: esquema, objeto, columna | descripcion (COMMENT) | tags: sensibilidad_dato, origen_descripcion |
fecha_registro (no se publica).

## Vocabularios controlados
- `clasificacion_producto`: Público · Interno · Confidencial
- `sensibilidad_dato`: Normal · Personal · Sensible
- `origen_descripcion`: Especificación · Generada por IA · Curada manualmente
- `data_owner` se asigna por producto. `steward_origen` en objetos multi-fuente = `Múltiples fuentes`, y el
  desglose por sistema va en `detalle_fuentes` (obligatorio en ese caso).

## COMMENT del objeto (Anexo B): un solo COMMENT, orden fijo
```
{descripcion}
Objetivo: {objetivo}
Granularidad: {granularidad}
Fuentes: {detalle_fuentes}
```

## Condición de escritura (Anexo C)
Por atributo: vacío o nulo → escribe; distinto del texto vigente → escribe; idéntico → no hace nada
(evita `ALTER` innecesarios que pueden interrumpir procesos).

## Etapas y responsables
| Etapa | Responsable | Qué ocurre |
|---|---|---|
| Spec Gold | Coordinador de Gobierno de Datos con el Data Owner | Se construye la definición; sale en 2 CSV (ficha y columnas) en la tarea ClickUp |
| Build | Analista de datos | Carga los CSV al registro antes de construir; aplica la documentación en modo desarrollo y lee el reporte de brechas |
| QA DEV | Analista QA | Ejecuta reglas de calidad y registra diferencias de definición en la tarea |
| Documentación | Analista de datos | Versión definitiva de los CSV con lo que cambió en Build y QA; carga al registro |
| Gate de Gobernanza | Coordinador de Gobierno de Datos | Verifica (5 puntos, abajo) |
| Despliegue PROD | Service principal | Aplica la documentación en `gold_prod` (modo producción) |

**Regla de retorno:** un cambio de granularidad, llave primaria, vocabulario controlado o clasificación vuelve a
Spec Gold y no avanza hasta ser re-aprobado.

## Modo desarrollo vs producción de la función de aplicación
- Desarrollo: advierte brechas (columnas sin definición) y continúa.
- Producción: **falla el despliegue** si hay columnas sin definición registrada.

## Gate de Gobernanza (5 verificaciones)
1. Cobertura de definiciones al 100 % respecto del registro vigente.
2. Tags de gobierno presentes y dentro de los vocabularios.
3. La primera versión registrada tiene `origen_descripcion = 'Especificación'` y fecha anterior al inicio de Build.
4. Sin registros posteriores a la fecha de aplicación.
5. Muestreo de 3 a 5 columnas críticas: llave primaria, campos con RUT y campos con vocabulario controlado.

## Permisos
Analistas escriben en el registro y aplican en `gold_dev` (autoservicio). `gold_prod` solo el service principal.
Ninguna persona escribe en producción. Asignar tags requiere `APPLY TAG`.

## Silver y Bronze (referencia)
Documentación asistida por modelo, por lote: el prompt incluye valores de muestra, sistema de origen y vocabulario;
el modelo responde `NO_INFERIBLE` si no puede inferir; **no se envían valores de muestra de columnas con datos
personales o sensibles** (solo nombre y tipo); se registra `origen_descripcion = 'Generada por IA'`.
