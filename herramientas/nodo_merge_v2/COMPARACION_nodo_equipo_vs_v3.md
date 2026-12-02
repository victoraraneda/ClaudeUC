# Comparación: nodo del equipo y nodo v3, con `Patentes_v2` para revisar (2026-12-01)

Para Ignacio Marín (verificación del 2026-12-02). Solo lecturas para la comparación; lo único que se escribió en Databricks fue el notebook `Patentes_v2` (ver sección 4).

## 1. Qué hay y dónde
| Pieza | Dónde | Qué es |
|---|---|---|
| Patentes tal como pasó a prod | `/Workspace/Users/victor.araneda@uc.cl/designer_data_victor/src/Notebook Designer/GOLD/Patentes - VDP` | Nodo de MERGE **antiguo** (solo agrega columnas) |
| **Patentes_v2** | `/Workspace/Productos_de_datos/Build/Patentes_v2` | Copia de Patentes con el nodo **v3 en su versión base** (no elimina nada). Escribe en `gold_dev.security_prueba.patentes_v2`, no en la tabla real de dev |
| Nodo del equipo (referencia) | `contratos`, `estadias_investigacion`, `personas` y `ref_personas` (carpeta `GOLD`) y `Build/estaciones_regionales` | Nodo **más nuevo** con `RENOMBRES` y `COLUMNAS_A_ELIMINAR`; los cinco tienen las mismas piezas, con pequeñas variaciones |
| Código v3, pruebas y notas | `herramientas/nodo_merge_v2/` en el repositorio del proyecto (`README.md`, `CASOS.md`, `prueba_dev_v3.py`) | 130 comprobaciones locales y 37 casos reales en dev |

## 2. Comparación de funciones
| Función | Nodo antiguo (Patentes y otros 4 VDP) | Nodo del equipo | Nodo v3 (Patentes_v2) |
|---|---|---|---|
| La vista previa no escribe en Gold | No tiene la protección (**verificar** si la vista previa del nodo antiguo escribe) | **Sí** (`is_preview`, `ESCRIBIR`) | No (hereda del antiguo): **brecha** |
| Agrega columnas nuevas | Sí | Sí | Sí |
| Elimina columnas | No | Sí, las de `COLUMNAS_A_ELIMINAR` en la carga real | Solo con `DROP_EXTRA = True` y la lista aprobada (por defecto no elimina) |
| Columnas sobrantes que nadie declaró | Las ignora | **Detiene la carga real** antes de escribir | Avisa y no las toca |
| Column mapping | No lo mira | Lo exige; si falta, detiene la carga | Parámetro explícito `ACTIVAR_COLUMN_MAPPING` |
| Borrado con un solo `ALTER` | No aplica | Sí (un solo `DROP COLUMNS` dentro de varios `ALTER`) | Sí |
| Renombrar columnas | No | Sí (`RENOMBRES`) | No |
| Reordenar columnas | No | Sí (salvo `personas`) | No |
| Resumen de `DRY_RUN` y vista previa | Nuevos, cambiados, eliminados | Por acción: nuevo, cambiado, solo fechas, sin cambios, eliminados | Igual al antiguo |
| La fila se actualiza cuando cambia | La huella | La huella | **La huella o cualquier columna de negocio** (arreglos comparados ordenados; sin contar las dos fechas) |
| Columnas nuevas fuera de la huella (caso `unidad_academica`) | No se rellenan | No se rellenan | **Se rellenan** |
| Probado | En producción | En producción (`contratos`, estructura el 18-11) | 130 comprobaciones locales y **37 casos en dev con los cinco VDP** |

## 3. Qué recomiendo (a decidir con Ignacio)
- **No importar la v3 tal cual a los cinco VDP.** El nodo del equipo ya cubre la parte de seguridad (vista previa, columnas declaradas, column mapping) y ya está en producción.
- **Llevar los cinco VDP (Patentes, Sabáticos, Acuerdos, Secretos, Spin-Offs) al nodo del equipo** y portarle una sola mejora, probada en la v3: actualizar por cualquier columna de negocio, con arreglos comparados ordenados y sin contar `fecha_creacion` y `fecha_actualizacion`. En Secretos Comerciales esas dos fechas van dentro de `COLUMNAS_GOLD` y el VDP las entrega en NULL: sin esa exclusión, una condición por cualquier columna actualizaría todas las filas en cada corrida (reproducido en la prueba).
- **Con el nodo del equipo, la primera corrida de Patentes en prod se detendría** hasta que (1) la tabla tenga column mapping y (2) se declare en `COLUMNAS_A_ELIMINAR` la lista aprobada (245 columnas; propuesta en `limpieza_prod_propuesta_2026-12-01.json`). Es lo que se busca, pero hay que saberlo.
- Sigue pendiente, sea cual sea el nodo: aprobación escrita del Coordinador y de Ingeniería para eliminar columnas con datos personales, purga física (`REORG ... APPLY (PURGE)` y `VACUUM`), aviso a los consumidores y verificar lectores externos de Patentes.

## 4. Patentes_v2: qué es y cómo compararla
- **Es** una copia de `Patentes - VDP` donde solo cambia el nodo `python_10` (mismos 11 nodos; verificado) y la tabla de salida: `gold_dev.security_prueba.patentes_v2`. Sin resultados guardados en las celdas. **No se ha ejecutado**: el notebook crea esa tabla en su primera corrida (la tabla real de dev no se toca). Con la versión base no elimina nada aunque haya sobrantes.
- **Comparar el código con el original** (solo lectura; desde Git Bash definir antes `MSYS_NO_PATHCONV=1`):
  `python comparar_nodos.py "<ruta de Patentes - VDP>" "/Workspace/Productos_de_datos/Build/Patentes_v2.designer.ipynb"`
  (las 86 líneas de diferencia son los tres parámetros nuevos, el bloque de columnas sobrantes y la condición del MERGE).
- **Comparar la lógica con el nodo del equipo:**
  `python comparar_nodos.py "<ruta de Build/estaciones_regionales>" "<ruta de Patentes_v2>" --sin-parametros`
- **Qué conviene verificar:**
  1. Que el diff entre `Patentes - VDP` y `Patentes_v2` sea solo el descrito.
  2. Ejecutar `Patentes_v2` y comparar su tabla con `gold_dev.academico.patentes` (mismas filas y columnas).
  3. Para ver la limpieza sobre una tabla como la de prod (245 sobrantes, sin column mapping), usar `prueba_dev_v3.py` (casos P0 a P8), que arma tablas de ensayo y las borra.
  4. Revisar si conviene portar la mejora de actualización al nodo del equipo.
  5. Confirmar si la vista previa del nodo antiguo escribe en Gold (no está verificado).

## 5. Resultado de las pruebas de la v3 (resumen)
37 de 37 casos OK en dev con el código de los cinco VDP: versión base sin eliminar; limpieza con lista aprobada y un solo `ALTER` (245, 2, 126, 108 y 130 sobrantes); falla antes de escribir si falta el column mapping o si la lista incluye una columna del contrato; segunda corrida sin cambios; relleno de columnas fuera de la huella; arreglos con otro orden sin actualizar; guardias existentes. Detalle en `CASOS.md`. El nodo del equipo se revisó leyendo su código; no se ejecutó en esta prueba.
