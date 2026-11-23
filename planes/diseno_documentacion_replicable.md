# Diseño: documentación en Unity Catalog replicable y pasable a producción

Estado: **DISEÑO (2026-11-17). Nada creado ni ejecutado.** Base: Manual UC v0.2 (`referencia_manual_uc_v02.md`),
decisiones P-15/P-17/P-28 y la lógica ya probada de `.claude/skills/documentar-producto-uc/documentar.py`.

## 1. Problema
Hoy el flujo depende de mí y de archivos locales: leo la tarea ClickUp, armo los CSV a mano, corro `documentar.py` en el
computador de Victor y ejecuto el SQL por la CLI. Nadie más puede repetirlo y Ingeniería no puede ejecutarlo en `gold_prod`.
El manual exige otra cosa: registro único de definiciones + función de aplicación en dos modos (dev: advierte; prod: falla),
ejecutada en prod solo por el service principal. Ninguna persona escribe en producción.

## 2. Arquitectura (4 piezas)
```
Tarea ClickUp (spec)  →  [1] CSV (Coordinador)  →  [2] Notebook CARGA  →  [3] REGISTRO (gold_dev.gobernanza.*)
                                                                                  │ vigente = última fila por clave
                                                                                  ▼
                                                    [4] Notebook APLICACIÓN (modo dev | prod) → Unity Catalog
                                                         gold_dev (analista, autoservicio)  /  gold_prod (service principal)
```
1. **CSV de definiciones.** Los genera el Coordinador de Gobierno de Datos en Spec Gold (decisión del 11-nov). Mientras no
   existan, el analista arma un borrador **marcado como no oficial**. Formato: el de `documentar.py` (ficha y columnas).
2. **Notebook de carga** (`doc_uc_01_cargar_registro`). Lee los CSV (desde un Volume de UC o la ruta que se defina),
   **normaliza** (snake_case de vocabularios, `multiples_fuentes`), **valida** (obligatorios, vocabularios, correo en
   `responsable_tecnico`, `subdominio` opcional con advertencia) e **inserta** filas nuevas. Append-only: nunca UPDATE/DELETE.
3. **Registro.** `gold_dev.gobernanza.productos` y `.columnas` (DDL v2: `planes/ddl_registro_documentacion.sql`). Sin columna
   de catálogo: la misma fila aplica a dev y a prod. Vigencia = `ROW_NUMBER() … ORDER BY fecha_registro DESC = 1`,
   calculada en un solo módulo.
4. **Notebook de aplicación** (`doc_uc_02_aplicar`). Es `documentar.py` portado, leyendo el registro en vez de CSV.

## 3. Notebook de aplicación: contrato
- **Parámetros (widgets):** `esquema`, `objeto`, `modo` (`dev`|`prod`), `ejecutar` (`false` = solo reporte y SQL; `true` = aplica).
  El catálogo no es parámetro: `dev` → `gold_dev`, `prod` → `gold_prod`. Rechaza cualquier otro catálogo y, en `modo=dev`,
  cualquier `*_prod` (misma regla que hoy).
- **Pasos:** (1) lee la fila vigente de la ficha y de las columnas; (2) contrasta con `information_schema` del catálogo de
  destino: columna declarada que no existe = error; columna sin declarar = brecha; (3) compone el COMMENT (Anexo B);
  (4) calcula solo las sentencias necesarias (Anexo C: escribe si está vacío o difiere); (5) `UNSET` de tags antiguos si
  cambió el nombre; (6) si `ejecutar=true`, ejecuta; (7) vuelve a calcular y exige **0 sentencias** (idempotencia).
- **Salida:** reporte de cobertura/brechas/advertencias + SQL generado (siempre visible) y, si aplica, resultado.
- **Modo prod:** **falla** si hay columnas sin definición registrada o errores de forma. Modo dev: advierte y sigue.
- **Verificaciones del Gate de Gobernanza** (5 puntos del manual) pueden salir como sección opcional del reporte
  (cobertura 100 %, vocabularios, primera versión = `especificacion` anterior a Build, sin registros posteriores a la
  aplicación, muestreo de columnas críticas).
- **Permisos:** analistas: escriben registro + `APPLY TAG`/`COMMENT` en `gold_dev`. `gold_prod`: solo el service principal.

## 4. Cómo se ejecuta cada actor
| Quién | Qué hace | Dónde |
|---|---|---|
| Coordinador de Gobierno | Entrega los 2 CSV con la spec aprobada (en la tarea ClickUp) | ClickUp |
| Analista de datos | Corre CARGA y luego APLICACIÓN `modo=dev` (primero `ejecutar=false`, revisa, luego `true`) | Databricks, `gold_dev` |
| Analista QA | Registra diferencias de definición en la tarea | ClickUp |
| Coordinador de Gobierno | Gate de Gobernanza (5 verificaciones) | Reporte del notebook |
| Service principal (Ingeniería) | APLICACIÓN `modo=prod` como job | Databricks, `gold_prod` |

## 5. Dónde vive el código (propuesta, a confirmar con Ingeniería)
- Notebooks en el repo que Ingeniería promueve (por ejemplo una carpeta `GOBERNANZA/` junto a `GOLD/` en `designer_data`),
  con su `.job.json` para el job de prod. Cada cambio se pide a Ingeniería con commit detallado (skill `redactar-commit-paso-prod`).
- `documentar.py` se mantiene como **referencia/prueba local** hasta que el notebook lo reemplace; la lógica debe ser la misma
  (un solo módulo de vigencia y de generación de sentencias, importado por ambos notebooks).
- Los CSV de ejemplo y los `aplicar*.sql` de `documentacion/` quedan como historial.

## 6. Reglas ya decididas que el diseño conserva
- snake_case en todos los tags de vocabulario controlado (no aplica a correos, URL, fechas, nombres de personas/áreas);
  `Múltiples fuentes` → `multiples_fuentes` (exige `detalle_fuentes`).
- `responsable_tecnico` = correo (se obtiene de ClickUp por miembro; si hay ambigüedad se pregunta).
- `subdominio`: advertencia mientras no esté definido; obligatorio después; vocabulario abierto (`vocab_subdominio.txt`
  pasaría a una tabla/archivo del repo para que Gobierno lo mantenga).
- Tags oficiales `data_steward_producto` / `data_steward_origen`; en solapes prevalecen los del manual.
- Sin filas de datos en el chat; nada en `*_prod` desde dev; DDL/DML solo con OK explícito.
- La aplicación no debe interrumpir procesos: solo `ALTER` cuando algo difiere.

## 7. Decisiones y dudas para Ingeniería / Gobierno
1. **Carpeta y repo** del notebook (¿`GOBERNANZA/` en `designer_data`?) y quién crea el job de prod y el service principal.
2. **Dónde viven los CSV** de entrada: ¿Volume de UC, adjuntos de ClickUp o carpeta del workspace?
3. **Tags gobernados (P-17):** ¿se crean antes de producción? Con ellos el vocabulario deja de ser texto libre.
4. **Registro en `gold_dev`** (decidido): ¿cómo lo ve `gold_prod`? El manual dice "misma fila para dev y prod"; si prod no
   lee `gold_dev`, hay que decidir si el job de prod lee el registro desde `gold_dev` o se replica.
5. **Estado de ClickUp**: ¿el job de prod se dispara en `paso a prod` o lo lanza Ingeniería a mano?
6. Origen de `subdominio` cuando se defina (campo de la tarea) y vocabulario inicial: `investigacion`,
   `productividad_academica`, `docencia`.

## 8. Plan de construcción (en `gold_dev`, cada paso con tu OK)
1. Crear las 2 tablas del registro (DDL v2). *Escritura en dev: se muestra antes.*
2. Notebook de carga + cargar los CSV de `estaciones_regionales` y `secretos_comerciales`.
3. Notebook de aplicación portado de `documentar.py`; prueba: sobre esos dos productos debe dar **0 sentencias**; prueba
   negativa: una columna sin definir en `modo=prod` simulado (sobre `gold_dev`, sin tocar prod) debe fallar.
4. Documentar el uso (README corto en la carpeta) y redactar el commit para Ingeniería.
5. Pedir a Ingeniería el paso a producción: job con service principal, parámetros por producto.

## 9. Riesgos
- Aplicar sobre tablas con `CREATE OR REPLACE` por VDP: verificado que COMMENT y tags sobreviven (estaciones_regionales,
  2026-11-17); repetir la prueba tras el paso a prod.
- `COMMENT` multilínea y comillas: el ejecutor debe enviar cada sentencia completa (fallo real del 17-nov al separar por línea).
- Permisos `APPLY TAG` del service principal en `gold_prod`.
- Cambio de nombre de columnas por un VDP: el contraste lo detecta como error/brecha; en prod, falla el job (intencional).
