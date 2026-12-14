# Pendientes e incongruencias detectadas (archivo único)

Aquí se anota todo lo que falta o no calza, para atenderlo después. Agregar siempre en este archivo
(un ítem nuevo = un `P-xx` nuevo). Estados: `abierto`, `en curso`, `resuelto`.
Última actualización: 2026-11-11. Detalle de contexto en `normalizacion_estudiante.md` y
`consumidores_sensibles_estudiantes.md`.

## A. Migración `estudiantes` → `estudiante`

### P-01 · `personas`: faltan dirección y nacionalidad (debe mantenerse) — abierto
- Decisión (2026-11-11): `estudiante.personas` **debe mantener dirección y nacionalidad**.
- Hoy el legado de prod (`gold_prod.estudiantes.persona`, 41 cols) trae `direccion_1`, `direccion_2`,
  `direccion_3`, `direccion_4`, `id_nacionalidad` y `nacionalidad`. El nuevo (34 cols) **no** los trae.
- El nuevo sí trae otras columnas de dirección: `calle_numerada`, `numero`, `departamento`, `comuna`, `id_comuna`,
  `ciudad`, `region`, `id_region`, `codigo_postal`, `id_tipo_direccion`, `pais_direccion`, `id_pais_direccion`,
  y `pais_origen`/`id_pais_origen`.
- El legado de dev (35 cols) tampoco tiene `direccion_1..4` ni `nacionalidad`: **prod está más adelantado que dev**
  en esta tabla, así que el legado de dev no sirve de referencia para `persona`.
- A verificar: si `pais_origen` equivale a nacionalidad o si `nacionalidad` sale de otra fuente. En el VDP
  `Build/Estudiantes_Personas` se leen `silver_dev.saturn.spraddr`, `stvnatn` y `stvcnty`.
- Acción: definir de dónde salen `direccion_1..4`, `id_nacionalidad` y `nacionalidad`, agregarlos al VDP y validar.

### P-02 · `personas`: falta `apellidos` — abierto
El legado (dev y prod) tiene `apellidos`; el nuevo solo `primer_apellido` y `segundo_apellido`. Confirmar si se
elimina a propósito (se puede reconstruir concatenando) o se agrega.

### P-03 · `estados_academicos`: falta `periodo_academico_sorlfos` — abierto
Está en `estado_academico` (legado, dev y prod) y no en el nuevo. Confirmar si es intencional.

### P-04 · `transferencias_externas`: faltaban 62.426 filas (24 %) — **corregido en dev (2026-11-11); residual bajo**
Comparación por clave (todas las columnas comunes casteadas a texto, sin `ultima_ejecucion`; solo conteos):
- Nuevo 193.613 filas, sin duplicados. Legado prod 256.033; legado dev 255.532.
- **Solo en legado prod: 62.426. Solo en el nuevo: 6.** El nuevo es casi un subconjunto del legado: faltan filas,
  no cambian valores (solo 15 de las faltantes comparten clave `pidm + id_curso + periodo_academico` con una fila nueva).
- Se reparte por **todas** las épocas (1970s a 2020s, ~1.000 por periodo), no es un tema de frescura.
- Se concentra en ciertos programas: `940002` pierde el 76 % (7.078 de 9.331), `380301` el 81 %, `385001` el 79 %,
  `380001` el 82 %, `50004` el 54 %. Esos programas sí existen en `programas_academicos` y `estados_academicos`.
- **Descartado como causa** (probado sobre las faltantes): `pidm` sin persona en el nuevo (0), curso sin match en
  `estudiante.cursos` (1 de 62.426), par `pidm + plan` sin `estados_academicos` (0; el sufijo del plan sí existe),
  nulos en columnas clave (0), `id_calificacion` (misma distribución que el resto).
- El legado de dev (cargado antes) también tenía 255k, así que no parece falta de datos en `silver_dev`.
- **CAUSA ENCONTRADA (2026-11-11, solo lectura): el `JOIN` con `cursos` pierde ceros a la izquierda.** Se reprodujo la
  consulta del VDP (`Build/Transferencias Externas`, nodo `construccion_tabla`) contando filas tras cada `JOIN`:

  | Etapa | Filas |
  |---|---:|
  | `shrtrce` (última versión por clave) | 333.905 |
  | + `shrtrcr` y plan (EXPLODE) / + `shrtrit` / + `personas` | 338.094 |
  | **+ `cursos`** | **197.252 (−140.842)** |
  | + calificación | 193.512 |
  | + inscripción por plan (`estados_academicos`) | 193.626 |
  | Final distinto | 193.504 (≈ las 193.613 del nuevo) |

  - El `JOIN` es `course.numero_curso = CAST(shrtrce.shrtrce_crse_numb AS STRING)`. En silver `shrtrce_crse_numb` es
    **INT** (p. ej. `45`) y `cursos.numero_curso` es **STRING con relleno** (`045`, `0045`): al castear el entero se pierde
    el cero y no calza. Afecta ~57.600 filas de `shrtrce` (en 739 + 572 + 25 pares sigla/número distintos).
  - Otras ~81.900 filas de `shrtrce` tienen sigla o número de curso **NULL**; tampoco están en el legado.
  - **Prueba de la corrección:** cruzando por entero (`TRY_CAST(course.numero_curso AS INT) = shrtrce.shrtrce_crse_numb`) el
    resultado sube a **255.300 filas (255.109 distintas)**, equivalente al legado (dev 255.532; prod 256.033).
  - **Duplicados por ceros:** 180 combinaciones sigla+entero existen en `cursos` con y sin relleno. El legado de prod ya tenía
    5.029 casos con la misma clave y distinto `id_curso`, así que el cruce por entero reproduce su comportamiento. Decidir si se
    deduplica (verificar con el equipo qué `id_curso` debe prevalecer).
  - **SQL completo del nodo corregido, ya probado como conteo (255.253 filas): `planes/transferencias_externas_sql_corregido.sql`.**
    Incluye marcas `-- [RUT]` para el renombre posterior (va en otra tanda, ver P-08).
  - **Corrección propuesta (sin aplicar):** en el nodo `construccion_tabla`, cambiar el `JOIN` de `course` por
    `ON course.sigla_curso = shrtrce.shrtrce_subj_code AND TRY_CAST(course.numero_curso AS INT) = shrtrce.shrtrce_crse_numb`.
    Después re-ejecutar el VDP y comparar con la skill `contraste-tablas` contra el legado de prod.
  - **Revisado (2026-11-11, solo lectura): el patrón NO afecta a otros VDP.** En `silver_dev.saturn` el único
    `*_crse_numb` de tipo INT es `shrtrce_crse_numb`; `scbcrse`, `scrsyln`, `shrtckn` y `ssbsect` son STRING. Por eso
    `Secciones`, `Cursos Dictados UC` y `Estudiantes - Cursos` comparan STRING contra STRING y no pierden ceros.
    Las diferencias de `secciones` (P-05) tienen otra causa (fecha de carga).
  - **Análisis de los `id_curso` duplicados (agregados):** hay 180 combinaciones sigla+número con más de una forma en
    `estudiante.cursos` (370 filas; p. ej. `AGE 0110` y `AGE 110`). En **97 de las 180 ambas formas se usan en
    `secciones`** (se dictan con los dos códigos) y en el legado de prod 140 combinaciones tienen ambas formas en
    `transferencias_externas`. Es decir, la duplicación viene de `cursos` (el mismo curso con dos códigos) y no se puede
    resolver quedándose "con la forma que está en secciones".
  - **DECIDIDO (2026-11-11, usuario): dejarlo igual que el legado** (cruce por entero, ambas formas) para tener paridad con
    prod y no cambiar a quienes ya consumen; la duplicación de `cursos` se trata aparte (P-20).
  - **Cambio exacto a hacer** en `Build/Transferencias Externas - VDP`, nodo SQL `construccion_tabla` (`sql_4`), `JOIN` con
    `gold_dev.estudiante.cursos course` (línea ~366 del export). Una sola línea:
    ```diff
    -        AND course.numero_curso = CAST(shrtrce.shrtrce_crse_numb AS STRING)
    +        AND TRY_CAST(course.numero_curso AS INT) = shrtrce.shrtrce_crse_numb
    ```
    **Hacerlo desde la interfaz de VDP** (no importando el `.ipynb` editado): el archivo guarda la consulta dos veces
    (cabecera y código generado) y trae hashes del diseñador, y editarlo a mano podría desincronizarlos.
  - Después de re-ejecutar: validar con `contraste-tablas` contra `gold_prod.estudiantes.transferencias_externas`
    (esperado ≈ 255.000 filas y "solo en legado" cercano a 0; antes eran 62.426).
  - **APLICADO Y VALIDADO (2026-11-11 ~17:20, con OK del usuario):** se editó el nodo `sql_4` (`construccion_tabla`) del VDP en
    el workspace (2 reemplazos: cabecera y código generado; el objeto sigue siendo `DESIGNER_FILE`) y se ejecutó una corrida
    puntual (`run_id 37973040582274`, serverless, ≈50 s, éxito). La tabla pasó de la versión 0 (193.613 filas) a la
    **versión 1 con 255.253 filas**; el esquema no cambió (13 columnas, aún `rut`/`dv`).
  - **Resultado del contraste** vs `gold_prod.estudiantes.transferencias_externas`: solo en legado **787** (antes 62.426), solo
    en la nueva **7**. Las claves repetidas son las mismas que en el legado (144 en ambos): paridad de comportamiento.
  - **Residual (787 filas, 785 combinaciones; ≈0,3 %), prioridad baja. REVISADO el 2026-11-11 (solo lectura, `silver_dev`):**
    - Solo **17 de las 785** tienen una fila equivalente en `silver_dev.saturn.shrtrce` (mismo `pidm`, curso y periodo; 20 sin
      exigir periodo). **768 no existen en la fuente de dev**, así que no las descarta ningún `JOIN` del VDP: no es un error
      de lógica.
    - `silver_dev.saturn.shrtrce` se cargó por última vez el **2026-10-08** (333.905 filas); el legado de prod se actualiza a
      diario desde `silver_prod`. Consistente con diferencia de carga: 439 combinaciones son de 2025-2 en adelante (431 sin
      fuente en dev) y las otras 346 son periodos antiguos (337 sin fuente en dev), compatibles con convalidaciones
      registradas con posterioridad.
    - **Sin explicar:** 314 de las 785 sí están en el legado de dev (`gold_dev.estudiantes.transferencias_externas`, cargado
      el 11-03) aunque hoy no están en `silver_dev.saturn.shrtrce`; el legado pudo construirse con otra versión de la fuente
      o con otra lógica. Para zanjarlo habría que comparar contra `silver_prod.saturn.shrtrce` (conteos, **requiere OK del
      usuario** por ser `silver_prod`) o revisar el notebook del legado.
    - Conclusión: **residual explicado en su mayor parte por desfase de la fuente; no se corrige nada en el VDP.** Se dejará
      de ver cuando `silver_dev` se refresque.
  - **Reversa:** el respaldo del notebook original estaba en el scratchpad de la sesión del 2026-11-11. **Corrección (2026-11-16):** la versión 0 de la tabla (11-03) **ya no se puede
    restaurar**, porque Delta solo conserva 168 h de historial (`deletedFileRetentionDuration`). Las versiones del 11-11 en adelante sí, hasta 7 días. Dato útil para P-08: esta tabla tiene `delta.columnMapping.mode = id`, así que admite `RENAME COLUMN`.

### P-05 · `secciones`: diferencias concentradas en periodos futuros — abierto, **bajo**
- Nuevo 492.578; legado prod 501.281. Solo en legado prod: 11.749. Solo en nuevo: 3.046.
- **Casi todo es de dos periodos**: `202620` (5.994 faltan) y `202720` (5.400 faltan; 2.886 sobran). Es oferta
  de periodos en curso o futuros, que cambia a diario, así que se explica por diferencia de fecha de carga.
- Fuera de esos periodos quedan unas 350 filas de diferencia (`202624`, `202622` ~166 c/u, y marginales).
- Acción: volver a comparar cuando ambas tablas se refresquen el mismo día; si persiste, revisar `202624`/`202622`.

### P-06 · `graduaciones`: calza con `grados_y_titulos`, no con `graduacion` — abierto, **bajo**
- Las columnas de `estudiante.graduaciones` son **idénticas** a las de `estudiantes.grados_y_titulos` (11), lo que
  confirma ese mapeo. `graduacion` (7 columnas) es un subconjunto distinto.
- Contra `grados_y_titulos` (dev): nuevo 187.539 (sin duplicados), legado 185.412 (185.370 distintas: **42 filas
  duplicadas en el legado**). Solo legado 51; solo nuevo 2.220 (registros más recientes).
- Contra `graduacion` (prod) no calza (58.155 y 69.068 filas distintas): tienen otro contenido y granularidad, no
  comparar fila a fila. `estado_academico` legado depende de `graduacion`, el nuevo lee `estudiante.graduaciones`.
- `grados_y_titulos` **no existe en prod**; `gold_prod.estudiantes.graduaciones` (5 columnas, sin actualizar desde
  2025-01) es otra cosa: no confundirla.
- Acción: confirmar con el equipo que `graduacion` pasa a ser reemplazada por `graduaciones` (con `grados_y_titulos`).

### P-07 · Cambios de tipo de columna — abierto (intencionales; revisar impacto)
- `secciones_registradas`: `id_inscripcion` e `id_seccion` INT→LONG; `id_calificacion` STRING→LONG.
- `transferencias_externas`: `id_calificacion` STRING→LONG.
- `general`: `creditos` STRING→DOUBLE.
- Revisar quién consume estas columnas (ver `consumidores_sensibles_estudiantes.md`) y avisarles.

### P-08 · Aplicar la norma `rut_<dominio>` / `dv_<dominio>` — abierto
**Norma definida (2026-11-11):** el RUT lleva el sufijo del dominio. `estudiante` → `rut_estudiante`,
`academico` → `rut_academico`, `funcionario` → `rut_funcionario`, y así. Lo mismo para `dv_<dominio>`.
Ya está en CLAUDE.md. Estado actual en `gold_dev` (solo nombres de columna):

| Esquema | Ya cumple | Aún con `rut` / `dv` sin sufijo |
|---|---|---|
| `estudiante` | `personas`, `secciones_registradas` (solo estas 2 con `rut_estudiante`; `dv_estudiante` solo en `personas`) | **11 tablas con `rut`**: `estados_academicos`, `estudiantes_en_intercambio`, `general`, `graduaciones`, `master_data`, `notas`, `planes_estudios`, `planes_periodicos`, `secciones`, `transferencias_externas`, `transferencias_internas`. **3 con `dv`**: `estados_academicos`, `general`, `transferencias_externas` |
| `funcionario` | `contratos`, `personas` (`rut_funcionario`, `dv_funcionario`; además `rut_supervisor`, `dv_supervisor`) | ninguna |
| `academico` (solo tablas hechas en VDP: `cursos_uc`, `decretos`, `derechos_autor`, `derechos_obtentor`, `estaciones_regionales`, `estadias_investigacion`, `estadias_profesor_visitante`, `formaciones_academicas`, `patentes`, `proyectos`, `secretos_comerciales`, `spin_offs`) | **las 12 ya cumplen** (`rut_academico`, `dv_academico`) | ninguna |
| `academico` legado, no VDP (`persona`, `cursos`, `formacion_academica_*`, `cargos_unipersonales`, `creaciones_artisticas`, `patente`, `estacion_regional`, ...) y `pcd` | **fuera de alcance** | conservan `rut` / `dv`; no se tocan |

Consecuencias:
- En `estudiante`, `general` y `master_data` pasan a `rut_estudiante` (y `dv` → `dv_estudiante`), y **las vistas
  que unen por `rut` se rompen**. Ejemplo: `estudiantes_vigentes_matematicas` une `general` y `master_data` por `rut`
  y usa `g.rut` y `g.dv` (ver `consumidores_sensibles_estudiantes.md`).
- **Alcance (decidido 2026-11-11): solo se normaliza lo que está en VDP.** Las tablas `pcd` y el legado no VDP
  (p. ej. `academico.persona`) no se normalizan. Verificado: todo lo VDP de `academico` y `funcionario` ya cumple,
  así que el trabajo pendiente se reduce a las 11 tablas de `estudiante` indicadas arriba.
- **Revisado de nuevo el 2026-11-11 (solo lectura):** el estado de columnas coincide con la tabla de arriba.
  Productores VDP de las 11 tablas (cada uno escribe su `rut`/`dv`): `Estado Academico`, `Estudiantes en Intercambio`,
  `Graduaciones`, `Notas`, `Planes de Estudios`, `Planes Periodicos`, `Secciones`, `Transferencias Externas`
  (en `Build`), y `estudiantes.general`, `master_data`, `transferencias_internas` (en `Productos_Refinados`).
- **Cadena de dependencias dentro de `estudiante`** (afecta el orden de los renombres, de arriba hacia abajo):
  `planes_estudios` → `planes_periodicos` → `estados_academicos` → `transferencias_externas` y `transferencias_internas`
  (esta también lee `personas`, `secciones`, `secciones_registradas` y `notas`); `Estado Academico` además lee
  `graduaciones` y `personas`. Renombrar primero lo que no depende de otras tablas del esquema y ajustar enseguida a
  quienes lo leen, para no romper la lectura de `rut`/`dv`.
- **Plan de renombres por notebook (borrador, 2026-11-11; basado en la exportación `contexto/` del 2026-11-10, hay que
  re-exportar antes de editar):**

  | Orden | VDP (carpeta) | Dónde se produce o lee `rut`/`dv` | Cambio |
  |---|---|---|---|
  | 1 | `Planes de Estudios` (Build) | línea 116: `substr(spriden_id…) as rut` | `as rut_estudiante` |
  | 1 | `Graduaciones` (Build) | línea 148: `… as rut` | `as rut_estudiante` |
  | 1 | `Notas` (Build) | línea 106: `… AS rut` | `AS rut_estudiante` |
  | 1 | `Secciones` (Build) | línea 755: `… as rut`; **es el RUT del docente** (viene de `sirasgn`, no hay estudiante en la tabla) | **no** `rut_estudiante`: **`rut_docente`** (decidido 2026-11-11; excepción a la norma por rol de la persona). Ver `planes/rut_tanda1_cambios.md` |
  | 1 | `Estudiantes en Intercambio` (Build) | línea 167: `student.rut AS rut` (ya lee `person.rut_estudiante`) | `student.rut_estudiante`… alias `rut_estudiante`; hoy la tabla aún dice `rut` |
  | 2 | `Planes Periodicos` (Build) | línea 689 **ya** dice `AS rut_estudiante`, pero la tabla en `gold_dev` aún tiene `rut` | verificar: el notebook cambió y falta re-ejecutarlo |
  | 3 | `Estado Academico` (Build) | líneas 271 y 273: `person.rut`, `person.dv`, y `person` es `estudiante.personas`, que **ya** es `rut_estudiante`/`dv_estudiante` | `person.rut_estudiante`, `person.dv_estudiante`; **hoy fallaría al re-ejecutar** |
  | 4 | `Transferencias Externas` (Build) | `current_situation.rut/dv` y `enrollment.rut/dv` (lee `estados_academicos`) | `rut_estudiante`/`dv_estudiante` (marcas `-- [RUT]` en el SQL) |
  | 4 | `transferencias_internas` (Productos_Refinados) | líneas 149, 151, 279 (lee `estados_academicos`) | `rut_estudiante`/`dv_estudiante` |
  | 4 | `Gold: estudiantes.secciones_registradas` (Productos_Refinados; **no estaba en `contexto/`**, se agregó el 2026-11-11) | línea 123: `current_situation.rut` (lee `estados_academicos`); ya produce `rut_estudiante` desde `personas` | solo ajustar la lectura de `estados_academicos` a `rut_estudiante` |
  | 5 | `estudiantes.general` (Productos_Refinados) | ~23 usos, incl. `JOIN … ON gen.rut = per.rut AND gen.dv = per.dv`; **lee el legado `estudiantes.*`** | primero repuntar a `estudiante.*` (P-11) y renombrar a la vez |
  | 5 | `master_data` (Productos_Refinados) | línea 734 `… AS RUT` (de `spriden`) y 1658 `per.rut` | verificar de dónde viene `per`; renombrar a `rut_estudiante` |

  - Solo cambia el **alias de salida** de la columna; las tablas se reescriben con `write_mode: overwrite`. Verificar que el
    nodo `output` permite cambiar el esquema al sobrescribir (equivalente a `overwriteSchema`); si no, hay que borrar y
    recrear la tabla (DDL, requiere OK). No usar `ALTER TABLE … RENAME COLUMN` salvo que la tabla tenga column mapping.
  - Tras cada tanda: re-ejecutar el VDP, comprobar el nombre de columnas y avisar a quienes leen esa tabla (en dev:
    los VDP de la tanda siguiente y `consumidores_sensibles_estudiantes.md`).
  - **Re-exportado el 2026-11-11** (`Build` y `Productos_Refinados`, 38 notebooks, solo el encabezado YAML de cada nodo,
    sin outputs): 31 idénticos a la exportación del 10-11; 5 con cambios solo cosméticos (posición de nodos y hashes:
    `estudiantes.general`, `personas`, `Patentes - VDP`, `Sabáticos - VDP`, `Sabaticos TEST fechas huella ampliada`);
    1 notebook que faltaba (`Gold: estudiantes.secciones_registradas`, ya incluido). **Ningún notebook de `estudiante` cambió
    su SQL**, así que el plan sigue vigente.
  - Queda confirmado que los notebooks van por delante de las tablas: `Planes Periodicos` ya dice `AS rut_estudiante` y la
    tabla en `gold_dev` aún tiene `rut` (falta re-ejecutarlo), y `Estado Academico` sigue leyendo `person.rut`/`person.dv`
    de `personas`, que ya no existen.
- Las vistas (`cubo_*`) exponen `rut`/`dv` como nombre de salida hacia el cliente (p. ej. `d.rut_academico AS rut`):
  al renombrar la tabla origen se cambia la columna leída, **no** el nombre de salida, salvo decisión contraria.
- **TANDA 1 APLICADA el 2026-11-16 (con OK del usuario):** `planes_estudios`, `graduaciones`, `notas` y `estudiantes_en_intercambio` → `rut_estudiante`; `secciones` → `rut_docente`. VDP editados
  en `Build` y re-ejecutados; contenido idéntico antes/después en las 5 (ver `bitacora.md`, sección 3). Pendiente: Tanda 2 (`Planes Periodicos`, solo re-ejecutar), Tanda 3 (`Estado Academico`,
  que hoy no compila por `person.rut`), Tanda 4 (`Transferencias Externas`, `transferencias_internas`, `secciones_registradas`) y Tanda 5 (`general`, `master_data`, con P-11).
- **TANDA 3 APLICADA el 2026-11-16 (con OK del usuario):** `Estado Academico` → `estados_academicos` con `rut_estudiante` y `dv_estudiante` (v2, 2.520.864 filas). **TANDA 2 BLOQUEADA** por P-26. Consecuencia:
  `Transferencias Externas`, `transferencias_internas` y `Gold: secciones_registradas` no compilan hasta aplicar la Tanda 4 (`current_situation.rut`/`dv`). Sobre el contenido de `estados_academicos`: la versión anterior era del 15-oct y
  el `dv` pasó de `K` a `k` en 226.320 filas por la reconstrucción de `personas` (28-oct; coincide con la convención `dv ∈ {0-9, k}` de los QA); no es efecto del renombre.
- **REVERSIÓN PARCIAL de la Tanda 5 (2026-11-16, a pedido del usuario):** `master_data` (`rut`) y `general` (`rut`, `dv`) volvieron a los nombres antiguos; **pendiente renombrarlas a `rut_estudiante`/`dv_estudiante`** (cambios ya conocidos: master_data `,per.rut AS rut_estudiante`; general `gen.rut AS rut_estudiante`, `gen.dv AS dv_estudiante`, `md.rut_estudiante`; más el parche de la vista sqlassets). Mientras tanto son la excepción a la norma.
- **TANDA 5 APLICADA el 2026-11-16 (con OK del usuario): RENOMBRE DEL RUT COMPLETO.** `master_data` y `general` → `rut_estudiante` (y `dv_estudiante` en `general`). La vista `estudiantes_vigentes_matematicas`
  de sqlassets queda rota hasta aplicar `planes/estudiantes_vigentes_matematicas_tanda5.sql` (verificado equivalente; el usuario decidió no tocar sqlassets). Pendiente: P-11 y consumidores en dev (P-12).
- **TANDA 2 APLICADA el 2026-11-16 (opción A, decisión del usuario):** `Planes Periodicos` alineado a `plan_estudio` (lectura y salida) y re-ejecutado; `planes_periodicos` con `rut_estudiante` (v1, 2.792.307 filas). Ver P-26.
- **TANDA 4 APLICADA el 2026-11-16 (con OK del usuario):** `Transferencias Externas` (`rut_estudiante`, `dv_estudiante`), `Gold: estudiantes.secciones_registradas` (lee `rut_estudiante`) y `transferencias_internas` (`rut_estudiante`). Contenido idéntico (salvo `dv` `K`→`k` en 22.448 filas de `transferencias_externas`). Los 9 notebooks del esquema compilan. **Queda la Tanda 5:** `general` (`rut`, `dv`) y `master_data` (`rut`), junto con P-11.
- **Tanda 1, preparación (2026-11-11, solo lectura):** el linaje por columna muestra notebooks que leen `rut` de
  `planes_estudios`, `graduaciones`, `notas`, `estudiantes_en_intercambio` y `secciones` (ver `bitacora.md`, sección 1).
  **Discrepancia pendiente:** `transferencias_internas` y `Gold: estudiantes.secciones_registradas` figuran como lectores de
  `secciones.rut` y `notas.rut` aunque `rut_tanda1_cambios.md` dice que no los usan; revisar su código antes de renombrar.
- `rut_supervisor` y `rut_roles` tienen otro sentido (no son el RUT de la persona del producto): se mantienen.
- Cuidado con confundir un `dv` de la persona del producto con el de otra entidad al renombrar en tablas que
  tengan más de un RUT.

### P-09 · Legado de dev inflado o duplicado — abierto
`gold_dev.estudiantes.estado_academico` (3,2 M filas, contra 2,5 M en prod) y `plan_de_estudios` (961.786, contra
476.820 en prod) parecen duplicados. No usarlos como referencia: comparar contra el legado de prod.

### P-10 · Objetos sueltos / de prueba — abierto
`gold_dev.estudiantes.cursos_test01`, `programas_academicos_1`, `master_data_apis_redacted`, `master_data_xunid`;
`gold_prod.estudiantes.general_`, `master_data_bak`, `notas_bak`, `secciones_bak`, `secciones_registradas_bak`,
`transferencias_internas_bak`. Decidir con el equipo cuáles se retiran.

### P-11 · Productores VDP que aún leen el legado — **cerrado (2026-11-17)**: `estudiante.general` repuntado; `Cursos Dictados UC` lee solo Silver (verificado en vivo); el `(Clone)` queda como está por decisión del usuario
- `Productos_Refinados/estudiantes.general` lee `gold_dev.estudiantes.*` pero escribe `gold_dev.estudiante.general`.
- `Productos_Refinados/(Clone) Cursos Dictados UC` lee `gold_dev.estudiantes.general`.
Repuntar a `estudiante.*` cuando las tablas nuevas estén validadas.
- **Análisis 2026-11-16 (solo lectura):** `general` lee 10 tablas del legado: `cursos`, `master_data`, `estudiantes_en_intercambio`, `programas_academicos`, `secciones`, `secciones_registradas`, `transferencias_externas`, `transferencias_internas` (mismo nombre en `estudiante`), `estado_academico` → `estados_academicos` y `persona` → `personas`. Diferencias de columnas que exigen editar el SQL:
  `estados_academicos` (`rut`,`dv` → `*_estudiante`; sin `periodo_academico_sorlfos`), `personas` (`rut`,`dv`,`nombres`,`apellidos`,`sexo`,`fecha_nacimiento`,`fecha_defuncion` → `*_estudiante`; `sexo` → `genero_estudiante`),
  `master_data`, `estudiantes_en_intercambio`, `secciones_registradas`, `transferencias_internas` (`rut` → `rut_estudiante`), `transferencias_externas` (`rut`,`dv`), `secciones` (`rut` → `rut_docente`).
  **Riesgo:** `id_calificacion`/`id_inscripcion`/`id_seccion` pasaron de STRING/INT a LONG (puede cambiar joins con `grade_id`, ceros a la izquierda). `(Clone) Cursos Dictados UC` lee `estudiantes.general` (1 referencia).
  **Aislamiento hecho (11-16, solo lectura):** repuntando una tabla a la vez cambian filas `estados_academicos` (−3.174; +57 RUT netos: 67 RUT nuevos que sí están en `gold_prod.estudiantes.estado_academico` y 10 que ya no; el legado dev está desfasado),
  `secciones_registradas` (−1.130), `transferencias_externas` (−306), `transferencias_internas` (+22); mismas filas con otro contenido: `cursos` (250 `nombre_curso`), `personas` (`dv` K→k en 43.991, `fecha_nacimiento` con formato `yyyy-MM-dd HH:mm:ss.SSSSSSS` en vez de `…ss`, direcciones/teléfono más recientes),
  `master_data` (solo `ID_PERSONA` 2 y `ID_SITUACION_ACADEMICA` 40 + columnas de carga). `secciones`, `programas_academicos` y `estudiantes_en_intercambio`: idénticas. Todo es refresco de datos salvo el **formato de `fecha_nacimiento`** (decisión pendiente: conservar `…ss` con `substr`, o aceptar el nuevo).
  Edición preparada en el scratchpad (`p11/query_nueva.sql`, 13 reemplazos + 10 `tableName`), no aplicada.
  El export en `contexto/` es previo al renombre: re-exportar el notebook vivo antes de editar. Validar con huella/EXCEPT contra la `general` actual (11.800.652 filas).

### P-12 · Consumidores en dev a revisar al final — abierto (acordado: se ve al final)
`gobernanza.filtro_estudiante`, `comunidad.personas_fuente` (último evento 2026-10-13),
`security_prueba.estudiantes`, `bronze_dev.poc_test_oficial.estudiantes_persona` y las vistas `cubo_*` del legado:
`cubo_alumno_curso_nota_saga`, `cubo_cursos_cddoc`, `cubo_persona_pa`, `cubo_persona_ciencias_2030`,
`cubo_personas_ciencias_2030`, `cubo_cursos_dictados_historico_uc_pa`, `cubo_cursos_dictados_historico_uc_ciencias_2030`,
`cubo_cursos_dictados_pa`.

## B. Vistas

### P-13 · Dónde vive la fuente de las vistas en desarrollo — abierto
`sqlassets` solo tiene 2 `.sql` (`estudiantes_vigentes_matematicas`, `vista_prueba_notificaciones`) porque el resto
no se ha pedido a producción. Las demás existen en `gold_dev.views` y en notebooks VDP de `/Productos_de_datos/Vistas`
(exploratorio, a la espera de confirmación de Ingeniería). Cuando se pida el paso a prod, exportarlas a `.sql`.

### P-14 · Vista `cubo_academico_saga` duplicada en Vistas — abierto
Hay dos notebooks: `VDP - cubo_academico_saga` y `VDP - cubo_academico_saga 2026-11-06 16:55:32` (copia con fecha).
Confirmar cuál es la vigente.

## C. Documentación en Unity Catalog

### P-15 · El registro de documentación del manual no existe y hay dos diseños distintos — abierto
- El **Manual UC v0.2** (borrador, julio 2026) define un registro append-only en el catálogo `gobernanza`, esquema
  `documentacion` (`productos`, `columnas`), alimentado por CSV, con una función `aplicar` por producto.
- El proyecto previo `C:\Users\Victor\Downloads\clickup_databricks_sync` diseñó otro: `gold_dev.gobernanza.productos`
  y `columnas` con `MERGE` (no append-only) alimentadas directo desde ClickUp por webhook en el estado `gobd gate`.
- **Estado real (2026-11-11):** no existe el catálogo `gobernanza` ni `gold_dev.gobernanza.productos`/`columnas`
  (solo `gold_dev.gobernanza.productos_clickup`). Ninguno de los dos diseños está desplegado.
- Acción: decidir con Gobierno de Datos cuál prevalece (el manual parece el vigente). Mientras, la skill
  `documentar-producto-uc` aplica CSV → SQL revisado sobre `gold_dev`.
- **Qué falta (todo depende de Gobierno de Datos; consultas a llevarles):**
  1. ¿Qué diseño prevalece: el registro append-only del manual v0.2 o el sync directo ClickUp → tablas del proyecto
     previo? (el manual parece el vigente; hay que confirmarlo).
  2. Si prevalece el manual: crear el catálogo `gobernanza` y el esquema `documentacion` con `productos` y `columnas`
     (¿quién lo crea y con qué permisos? el service principal de despliegue y `APPLY TAG` delegado), y el repo con
     `/gobernanza/` (`vigencia.py`, `aplicar_documentacion.py`, `cargar_documentacion.py`) apuntado por el job.
  3. ¿Quién exporta los dos CSV en Spec Gold? El manual dice que lo hace el Coordinador; hoy los generamos
     nosotros desde la spec de la tarea.
  4. ¿Qué se hace con lo ya aplicado directo en `gold_dev` (p. ej. `academico.estaciones_regionales`)? Hay que
     cargarlo al registro cuando exista; ojo con el punto 3 del Gate (la primera versión debe tener fecha anterior
     al inicio de Build), que lo aplicado a posteriori no cumpliría.
  5. ¿Se mantiene el webhook en `gobd gate` del proyecto previo o se descarta?
- **Respuestas del usuario (2026-11-11):**
  1. Guardar la metadata en una **tabla** (registro).
  2. Se crearía en **`gold_dev`**, no en un catálogo `gobernanza` aparte. Borrador del DDL (no ejecutado):
     `planes/ddl_registro_documentacion.sql`, con `gold_dev.gobernanza.productos` y `.columnas`, append-only.
  3. Los CSV **los genera el Coordinador** de Gobierno de Datos. La skill solo arma un borrador no oficial si aún
     no existen.
  4. La carga al registro se hace **cuando el producto está terminado**; para pruebas basta con que esté desde la
     etapa `doc` en adelante.
  5. **No se usa el webhook, pero no se toca** (no borrar ni modificar `clickup_databricks_sync`). Si algún día se
     necesita, Victor avisa. Para lo demás se siguen las recomendaciones de abajo (registro en tabla, `campos_parser.py`
     conservado para validar CSV, regla de retorno a Spec Gold).
  6. **Tercer enfoque (notebooks `clickup_gobernanza`): se ignora.** Se sigue con el flujo de este proyecto (A).
- **Hay tres enfoques, no dos** (verificado): (A) registro del manual; (B) proyecto `Downloads\clickup_databricks_sync`
  (webhook + job); (C) notebooks `clickup_gobernanza` (00 a 04, batch) en el workspace de Victor, que ya pobló
  parcialmente `gold_dev.gobernanza.productos_clickup` (1 fila), `clasificacion_clickup` (5) y
  `hallazgos_clasificacion` (25).
- **Estado del webhook (B):** no está desplegado. Hay 22 jobs en el workspace y ninguno de sync/ClickUp/gobernanza;
  tampoco existen `gold_dev.gobernanza.productos`, `columnas` ni `_sync_*`.
- **Qué pasaría si se descarta (B):**
  - Hoy no se rompe nada, porque no está en operación.
  - Se pierde el disparo automático al llegar a `gobd gate` y la reconciliación nocturna. El manual lo reemplaza con:
    el analista aplica en `gold_dev` (función/skill), el service principal aplica en prod al desplegar y el
    Coordinador verifica el Gate. Pasa a depender de disciplina humana (que alguien cargue el CSV).
  - Se pierde la detección de ediciones de la spec hechas después del Gate; el manual lo cubre con la regla de
    retorno (los cambios de granularidad, PK, vocabulario o clasificación vuelven a Spec Gold).
  - Riesgo de **dos fuentes**: si el Coordinador exporta CSV y la tarea ClickUp se sigue editando, pueden divergir.
  - El parser `campos_parser.py` (probado con una tarea real) conviene conservarlo aunque se descarte el webhook:
    sirve para validar los CSV contra la spec.
  - Decidir también el destino de (C) y de las tablas `*_clickup`, que se superponen con (A) y (B).

### P-16 · Cobertura de documentación casi nula en `gold_dev` — abierto
Tablas sin COMMENT: `academico` 47 de 51, `estudiante` 16 de 16, `estudiantes` 23 de 23, `funcionario` 2 de 2,
`pcd` 42 de 44. Columnas sin COMMENT: `academico` 1.069 de 1.124, `estudiante` 277 de 293, `funcionario` 76 de 76.
Los únicos tags son de prueba (p. ej. `pii_clase`, `base_licitud`), no los del manual. Priorizar los productos VDP
(alcance acordado) y los que están en `gobd gate`/`doc`.

### P-17 · Nombres de tags que no coinciden entre fuentes — abierto
`gold_dev.gobernanza.productos_clickup` usa `data_steward_producto` y `data_steward_origen`; el manual define
`steward_producto` y `steward_origen`. Además los tags de prueba existentes (`pii_clase`, `finalidad`,
`base_licitud`...) pertenecen al modelo de protección de datos (Ley 21.719) y no al manual. Definir el nombre
oficial de cada tag antes de aplicar en serie, y verificar los caracteres permitidos en valores de tag
(p. ej. tildes en `Público`, `Especificación`). **Verificado:** los valores con tildes, `/` y `,` se aceptan (ver P-18).
- **Qué falta (decisión de Gobierno de Datos):**
  1. Nombre oficial de los tags: `steward_producto`/`steward_origen` (manual, ya aplicados en `estaciones_regionales`)
     o `data_steward_producto`/`data_steward_origen` (`productos_clickup`). Se unifica uno solo.
  2. ¿Los tags de prueba del modelo de protección de datos (`pii_clase`, `finalidad`, `base_licitud`...) conviven
     con los del manual o se reemplazan? Definir su alcance.
  3. ¿Se crean como **governed tags** con los valores permitidos de los vocabularios (clasificacion_producto,
     sensibilidad_dato, origen_descripcion)? Hoy son tags libres y aceptan cualquier valor, así que el vocabulario
     solo lo valida nuestro script, no el catálogo.
- **Respuestas del usuario (2026-11-11):**
  1. Nombre oficial: **`data_steward_producto`** (y por coherencia `data_steward_origen`).
     El script y el CSV ya usan esos nombres (acepta los antiguos como alias y emite `UNSET` de los viejos).
     **Hecho el 2026-11-11 (con OK del usuario):** en `gold_dev.academico.estaciones_regionales` se quitaron
     `steward_producto`/`steward_origen` y se pusieron `data_steward_producto`/`data_steward_origen`
     (SQL en `documentacion/academico.estaciones_regionales/renombrar_tags.sql`). Verificado: sin tags antiguos y el
     generador no emite sentencias pendientes.
  2. ¿Son distintos los tags de prueba y los del manual? **Distintos en propósito, pero con solapes.** Los de prueba
     están todos en una sola tabla sandbox, `gold_dev.gobernanza.prueba_academicos` (más `estado=produccion` en
     `estudiantes.cursos`), y pertenecen al prototipo de protección de datos (Ley 21.719): `base_licitud`,
     `finalidad`, `retencion_meses`, `evaluacion_impacto`, `decisiones_automatizadas`, `contiene_datos_personales`,
     `pii_clase`, `rol_columna`. Los del manual describen el producto (dueño, steward, clasificación, origen de la
     definición). Solapes a resolver: `pii_clase` (ninguno/identificador/personal) vs `sensibilidad_dato`
     (Normal/Personal/Sensible), `dueno_producto` vs `data_owner`, `custodio_tecnico` vs `responsable_tecnico`,
     `responsable` (columna) vs `data_owner`.
     **Decisión (2026-11-11): en los solapes prevalecen los tags del manual** (`sensibilidad_dato`, `data_owner`,
     `responsable_tecnico`). Se descartan para el flujo de documentación `pii_clase`, `dueno_producto`,
     `custodio_tecnico` y `responsable` (columna). Los tags de prueba **no se tocan** (siguen en la tabla sandbox
     `gobernanza.prueba_academicos`); si el modelo de la Ley 21.719 necesita el resto (`base_licitud`, `finalidad`,
     `retencion_meses`...), se define aparte.
  3. **Crear como tags gobernados.** Ya existen políticas en el workspace (CLI `tag-policies`, 126 en total; las
     propias son `classification`, `uc_classification`, `pii_categoria`, `uc_data_type`, `particion_por`).
     **Ojo:** `classification` y `uc_classification` ya definen la clasificación institucional con valores
     `publico`, `interno_uc` y `confidencial_uc`, que se superponen con `clasificacion_producto`
     (Público/Interno/Confidencial). Además, un tag gobernado solo acepta sus valores permitidos, y estos van en
     minúsculas sin tildes. Antes de crear `clasificacion_producto`, `sensibilidad_dato` y `origen_descripcion`,
     decidir si se reutiliza `uc_classification` y qué formato de valores se usará (p. ej. `interno` en vez de
     `Interno`). Crearlos exige privilegios sobre tag policies; no se ha intentado.

### P-18 · Hallazgos de la prueba con `academico.estaciones_regionales` (2026-11-11) — abierto
Prueba de la skill `documentar-producto-uc` con la tarea `86b8tqvf1` (estado `doc`). Archivos en
`documentacion/academico.estaciones_regionales/` (CSV y `aplicar.sql`, 30 sentencias, **aún no ejecutado**).
- La spec cubrió el 100 % de las columnas (14 de 14), con clasificación de sensibilidad por columna.
- ~~Posible incongruencia de clasificación~~ **Resuelto (2026-11-11): no es incongruencia.** `clasificacion_producto`
  (Interno) clasifica la **tabla**; `sensibilidad_dato` (Normal/Personal/Sensible) clasifica cada **dato**. Son dos
  dimensiones distintas: una tabla `Interno` puede tener columnas `Personal`.
- `fecha_validacion_descripcion` queda vacío: la spec no trae esa fecha y no se inventa.
- `detalle_fuentes` se compuso a partir de las tablas de "Fuentes de datos" de la spec (no estaba como texto único).
- **Aplicado en `gold_dev` el 2026-11-11 (con OK del usuario):** 15 `COMMENT` y 15 `SET TAGS`, 0 errores.
  Unity Catalog **aceptó** valores de tag con `/`, `,` y tildes (`Director/a de Investigación, DINV`, `Académico`,
  `Especificación`); se releyeron del catálogo sin daño de codificación. Segunda corrida del generador: 0 sentencias
  (idempotente). Cobertura final: 14/14 columnas con comentario.
- Pasar la tarea al Gate de Gobernanza es **decisión de Gobierno de Datos**, no una tarea pendiente nuestra.
  Nuestra parte (etapa `doc`) quedó cerrada.
- La spec indica `Data Steward del producto = DDC - Analista QA` y `Responsable técnico = Belén Zelada`: verificar
  que son los valores vigentes, porque se publican como tags.

### P-19 · Segunda prueba: `academico.secretos_comerciales` (2026-11-11) — columnas resueltas; SQL **sin ejecutar**
Tarea `86b8tqvgd` (estado `complete`, tags `sin_doc` y `sin_protec`). Archivos en
`documentacion/academico.secretos_comerciales/` (`productos.csv`, `columnas.csv`, `aplicar.sql` de 22 sentencias).
La spec está completa (12 campos con clasificación de sensibilidad por columna), pero el objeto real tiene 11:
- **Resuelto (2026-11-11), con evidencia en los comentarios de la tarea ClickUp:** `id_persona_origen` se quitó a
  propósito (Ignacio Marín preguntó por qué se incluía si las demás tablas de Airtable no la tienen) y
  `sexo_investigador_principal_secreto` se renombró a **`genero_investigador_principal`** por la misma coherencia con las
  demás tablas de Airtable. QA aprobó ("se comprueba validez de hash y corrección de la columna de género") y se aprobó
  el paso a PROD con la deuda técnica "Documentar en Unity Catalog", "Proteger datos" y "Fechas de auditoría".
  La spec quedó desactualizada en esos dos puntos; el objeto es lo correcto.
- Definición de `genero_investigador_principal` en el CSV: texto de la spec cambiando "Sexo" por "Género"
  ("Género del investigador principal del secreto; se replica en todas las filas del mismo secreto."), sensibilidad
  `Personal`, origen `Curada manualmente`. **Pendiente de confirmar el texto con el usuario** antes de aplicar.
  **EN ESPERA por decisión del usuario (2026-11-11): se deja en la lista de pendientes; no aplicar hasta nuevo aviso.**
  Cobertura con ella: 11/11. Queda por revisar si el vocabulario Masculino/Femenino de la spec sigue vigente.
- La spec de `huella_registro` aún cita el nombre antiguo (`sexo_investigador_principal_secreto`).
- **Data steward de origen distinto dentro de la misma spec:** la sección Intake dice "Subdirector/a Alianzas de I+D,
  DTD" y la sección Spec Gold "Subdirector/a de Transferencia y Propiedad Intelectual, DTD". Se usó la de Spec Gold.
- **Formato de `data_steward_producto` inconsistente entre productos:** aquí "Analista QA — DDC" (con raya),
  en `estaciones_regionales` "DDC - Analista QA". Conviene unificar antes de publicar en serie.
- **`responsable_tecnico` es un correo** (`ignacio.marin@uc.cl`), mientras que en `estaciones_regionales` es un
  nombre. Un tag lo ve cualquiera que explore la tabla: decidir si se publican correos o nombres.
- La spec de seguridad menciona RLS por unidad académica y column masking: no es parte de esta documentación.
- Lección para la skill: el contraste spec vs objeto detecta renombres y columnas eliminadas durante Build, que es
  justo lo que el manual asigna a la etapa Documentación.

## D. Calidad de datos en dimensiones

### P-20 · `estudiante.cursos`: el mismo curso con dos códigos (con y sin cero de relleno) — abierto
Hallado al corregir P-04 (2026-11-11). 180 combinaciones sigla+número existen con más de una forma (`AGE 0110` y
`AGE 110`; largos de 2 a 4 caracteres): 370 filas en `cursos`, 210 formas distintas. En 97 de las 180 ambas formas
aparecen en `secciones`, así que **ambos códigos se usan de verdad**. Efecto: cualquier cruce por entero duplica filas
(en `transferencias_externas` del legado de prod, ~5.029 casos). Pendiente: averiguar el origen en Silver (`scbcrse`)
y decidir con el equipo si se unifica el formato, qué código prevalece o si se mantiene como hoy.

### P-21 · `programas_academicos`: contraste con prod y prueba de cambiar el origen a `silver_prod` (2026-11-12) — sin acción pendiente
Pedido del usuario. Solo lectura; se leyó `silver_prod` con agregados porque el usuario lo pidió expresamente para esta prueba.
- **Contraste `gold_dev.estudiante.programas_academicos` vs `gold_prod.estudiantes.programas_academicos`:** mismas 11 columnas
  y tipos. 1.024 filas contra 1.035; solo en prod 12 (PR 6, MG 2, PT 2, DT 2) y solo en la nueva 1 (PT).
- **Prueba de cambio de origen:** se ejecutó la consulta del nodo `construccion_tabla` como SELECT con las 5 fuentes
  (`smrprle`, `govsdav`, `stvlevl`, `stvcoll`, `stvdegc`) en `silver_dev` y en `silver_prod`. La simulación es fiel: con
  `silver_dev` reproduce la tabla actual (0 y 0 diferencias).
- **Resultado con `silver_prod`: 1.035 programas, 0 NULL en `carrera` y 0 en `id_carrera`** (tampoco en `programa_academico`,
  `nivel_academico`, `unidad_academica` ni `grado_academico`), sin textos vacíos ni espacios en los bordes. Frente a `silver_dev`
  solo aparecen **11 programas más** (niveles DT, PR, MG y PT), todos con carrera, y no desaparece ninguno.
- **La tabla `gold_prod` actual tiene 1 NULL** (programa `146102`): con `silver_prod` de hoy ese programa sí resuelve su carrera
  (`id_carrera 1461`). Es la única diferencia entre la simulación y la tabla de prod (1 y 1): esa tabla está desactualizada.
- No se editó ningún VDP ni se escribió nada. Para el cambio real basta con repuntar las 5 fuentes del VDP.
- Herramienta nueva: `.claude/skills/contraste-tablas/simular_origen.py` (reutilizable en otros VDP).
- **Lección de método:** una medición de "espacios en los bordes" con expresión regular dio 139 falsos casos porque el escape
  `\s` se degradó a `s` (coincidía con "termina en s"). Medir con `trim` o `char(9)`, sin regex; ya corregido en la herramienta.

### P-22 · Vista `estudiantes_vigentes_matematicas` con `estudiante.programas_academicos` (prueba del 2026-11-12) — **cerrado (2026-11-19)**: el usuario informa que el cambio ya pasó a producción
Solo lectura. Archivo con la vista modificada: `planes/estudiantes_vigentes_matematicas_con_programas.sql` (no aplicada en `sqlassets`).
- **Cambio:** las columnas de programa pasan de `general` a `programas_academicos`, cruzada por `id_programa_academico` (INT en ambas,
  llave única, relación 1:1, no duplica filas). `programa_academico`, `id_unidad_academica_programa`, `unidad_academica_programa` y
  `nivel_academico_programa` salen de `pa_ea` (cruce con el plan más reciente); `id_carrera` y `carrera` de `pa_g` (cruce con el
  registro del curso). **Supuesto mío a confirmar:** que ambos cruces son los deseados.
- **Esquema de salida idéntico:** 41 columnas, mismos nombres, orden y tipos (`DESCRIBE QUERY`).
- **PROD** (`gold_prod.estudiantes.general` y `master_data` + `gold_prod.estudiantes.programas_academicos`, el legado, como sustituto
  porque `gold_prod.estudiante.programas_academicos` aún no existe): **252.993 filas en ambas versiones, 0 diferencias en los dos
  sentidos, 0 NULL en `carrera`, 0 programas sin match.** Además `general` de prod coincide 100 % con `programas_academicos`.
- **DEV** (`gold_dev.estudiantes.general` y `master_data` + `gold_dev.estudiante.programas_academicos`): **268.540 filas en ambas**,
  0 programas sin match, `carrera` NULL **26 → 0** (180 → 182 carreras distintas). 19.258 filas difieren, todas explicadas: excluyendo
  `programa_academico`, `nivel_academico_programa`, `id_carrera` y `carrera` quedan 0 diferencias; la mayor parte es de **tildes**
  (`Magister`→`Magíster` en 18.315 filas y `Postitulo`→`Postítulo` en 919) y 26 filas con `carrera` antes NULL.
- **Causa de las diferencias en dev:** el `general` de dev está desactualizado (última ejecución 2026-09-01; el de prod es de hoy 06:24),
  y la tabla nueva ya trae tildes y `carrera` completada. En prod `general` coincide con `programas_academicos`; por eso no hay cambio.
- **Impacto a avisar en dev:** los valores de `nivel_academico_programa` pasan a llevar tilde. En prod el valor ya la tiene.
- **Para el pase a producción de `programas_academicos`:** `Programas Academicos - VDP` aún **no está** en
  `designer_data/src/Notebook Designer/GOLD` (rama `dev`); allí hay que dejar el `.designer.ipynb` y su `.job.json` (los de ejemplo
  traen cron semanal, correo de falla y ruta del notebook; no se inventan, hay que confirmar la frecuencia y el destinatario). Los VDP
  que ya están en `GOLD` siguen leyendo `silver_dev` y escribiendo `gold_dev`: el cambio de ambiente lo hace Ingeniería al desplegar.
  La prueba de `silver_prod` (P-21) mostró 0 NULL en `carrera` y 11 programas más. Redactar el commit con la skill `redactar-commit-paso-prod`.

### P-23 · Paso a producción de `estudiante.programas_academicos` — **cerrado (2026-11-19)**: ya está en producción (`gold_prod.estudiante.programas_academicos`, 12 columnas, modificada el 2026-11-17)
Borrador del commit y del mensaje a Ingeniería en `planes/commit_programas_academicos.md` (no enviado; sin push).
Hallazgos al prepararlo (solo lectura):
- **Tarea ClickUp vacía:** "Programas académicos" (`86bb5jyqu`) está en la lista *Intake y Priorización*, estado `intake`, sin descripción,
  comentarios ni spec. No hay tarea en *Productos base* para este producto (hay una para "Estudiantes" y otra para "Personas", también en intake).
  El flujo definido (`spec gold → build → qa dev → doc → gobd gate`) no se ha recorrido para este producto.
- **QA:** no existe `QA gold_dev.estudiante.programas_academicos` en `/Productos_de_datos/QA Dev`.
- **Documentación UC:** 0 de 12 columnas con comentario y sin tags (P-16); el manual exige 100 % de cobertura en el Gate.
- **`gold_prod.estudiante` no existe:** Ingeniería debe crear el esquema y permisos.
- **VDP y job:** `Programas Academicos - VDP` está solo en `Build`; falta copiarlo a `designer_data/.../GOLD` (rama `dev`) y crear su
  `.job.json` (frecuencia, horario y destinatario por confirmar).
- **Impacto:** aditivo; el legado en PROD sigue alimentando `gold_prod.estudiantes.general` (121 ejecuciones en 120 días).
- **Decisión del usuario (2026-11-12): enviar el pedido SIN QA ni documentación, solo por esta vez.** Quedan pendientes para después.
- **Hecho el 2026-11-12 (con OK del usuario):** el VDP se copió a `designer_data/.../GOLD` y se creó su `.job.json` (semanal, martes
  06:00:14, falla a victor.araneda@uc.cl). Sin commit ni push. Acceso al job (lista dada por el usuario): ignacio.marin, koportuso (Karina Oportus),
  patricio.alarcon y belen.zelada @uc.cl (Belén Zelada confirmada por el usuario), nivel propuesto `CAN_MANAGE_RUN` (confirmar). Falta que Ingeniería cree el esquema `gold_prod.estudiante` y el job con esos permisos.

### P-24 · PROD: el esquema `gold_prod.estudiantes` desapareció y la vista de matemáticas se rompió (2026-11-12) — **resuelto de hecho (verificado 2026-11-19)**: `gold_prod.estudiantes` existe de nuevo y la vista da 252.993 filas, 0 NULL de carrera; no hubo que avisar a Ingeniería
Detectado al investigar el problema de carrera del programa `146102`. Solo lectura.
- **Hecho:** esta mañana (~11:00) `gold_prod` tenía `estudiantes` y no `estudiante`; hoy ~14:00 tiene `estudiante` y no `estudiantes`. Fue un
  **cambio de nombre del esquema en el mismo lugar**: las 23 tablas conservan sus fechas de creación (2024-2025) y **sus nombres antiguos**
  (`persona`, `plan_de_estudios`, `graduacion`, `estado_academico`, `plan_periodico`, además de `general_` y los `*_bak`), no los nombres
  normalizados del esquema de dev (`personas`, `planes_estudios`...). Quién lo hizo y cuándo: **por confirmar** (no consta aquí).
- **Efecto confirmado:** `gold_prod.views.estudiantes_vigentes_matematicas` falla con `UC_DEPENDENCY_DOES_NOT_EXIST` (apuntaba a
  `gold_prod.estudiantes.general` y `master_data`). Es la vista con dashboard y ~210 consultas (ver `consumidores_sensibles_estudiantes.md`).
  Otra vista de prod, `old_cubo_estudiantes_agronomia_prod`, también referencia el esquema viejo (con prefijo `old_`).
- **Reparación probada (solo SELECT):** cambiar `gold_prod.estudiantes.` por `gold_prod.estudiante.` en la vista. Resultado: 252.993 filas (las
  mismas de antes), 0 NULL. Versión lista en `planes/estudiantes_vigentes_matematicas_prod_reparada.sql`. **La aplica Ingeniería** (escritura en PROD).
- **Riesgo a confirmar con Ingeniería:** los jobs y notebooks de PROD que leen o escriben `gold_prod.estudiantes.*` (la cadena diaria que refresca
  `general`, `estado_academico`, etc.; 121 ejecuciones en 120 días) fallarían en la próxima corrida si no se actualizaron. Hoy las tablas se
  refrescaron antes del cambio (`general` 06:24, `programas_academicos` 06:08). También cualquier dashboard, API o consulta guardada que use el nombre viejo.
- Este cambio **solapa con la solicitud de paso a PROD de `programas_academicos`** (P-23): el esquema `gold_prod.estudiante` ya existe y ya contiene
  una tabla `programas_academicos` (la antigua, renombrada). Hay que aclarar con Ingeniería cómo queda ese pedido (reemplazar el contenido de esa
  tabla en lugar de crear una nueva).

### P-25 · PROD: el programa `146102` salía sin `carrera` (2026-11-12) — **resuelto (verificado 2026-11-19)**: tras el paso a producción de `programas_academicos`, el programa `146102` ya tiene carrera en `gold_prod.estudiante`
- **Hecho:** en `gold_prod.estudiante.programas_academicos` (ejecución 06:08 de hoy) el programa `146102` (nivel PT) tiene `id_carrera` y `carrera` en
  NULL; es el único de 1.035. En `gold_prod.estudiante.general` afecta a **239 filas** (todas las del programa; es el único programa con `carrera`
  NULL en `general`). En dev (`gold_dev.estudiante`, ejecución 13:01 de hoy) tiene `id_carrera 1461` y "Subespecialidad Médica en Cirugía de Cabeza
  y Cuello, Oncológica y Maxilofacial".
- **Ya sabíamos** (P-21): al simular el VDP nuevo con `silver_prod` (~09:30) el programa sí resolvía su carrera. La tabla de prod, en cambio, la
  produjo el job de las 06:08. O `silver_prod` se completó entre las 06:08 y las 09:30 (se arreglaría solo en la próxima corrida), o la lógica del
  job de prod difiere de la del VDP.
- **Descartado (solo `silver_dev`):** que el `JOIN` de carrera sea frágil. El nombre de la carrera sale de `govsdav` exigiendo que la fila `NOM_CARRERA` sea
  la más reciente de su llave entre todos los atributos; en `silver_dev` eso se cumple en las 537 carreras (0 excepciones) y en la `1461`.
- **CAUSA (con OK del usuario para leer `silver_prod`; solo metadatos de las llaves `146102` y `1461` y agregados):**
  - Hasta la corrida del 2026-11-07 06:11 (versión Delta 539) la tabla de prod **sí tenía** carrera para el `146102` (`1461`, "Subespecialidad Médica en
    Cirugía de Cabeza y Cuello…"). Desde la del 11-08 06:07 (versión 540) quedó en NULL, y sigue así. Siempre 1.035 programas.
  - El 2026-11-08 01:16 `silver_prod.baninst1.govsdav` recibió un `MERGE` de 26.712 filas (20.423 llaves, 10 tablas). Entre ellas, una fila **nueva**
    de `SMRPRLE` para el programa `146102` (`NOM_PROGRAMA_ABREV`, "Sub Med Cirug Oncolo", 11-08 01:16) con fecha posterior al resto de sus filas (10-26).
  - Con esa fila, el `STVDRES_CODE` del programa **deja de ser la fila más reciente de su llave**. Una lógica del tipo "última fila por programa y luego
    filtrar por atributo" lo pierde y deja la carrera en NULL.
  - **Reproducción exacta (solo SELECT):** modificando en el nodo del VDP únicamente ese criterio (de "más reciente por registro, `govsdav_rowid`" a "más
    reciente por programa, `govsdav_pk_parenttab`") el resultado es **1 NULL (programa 146102) con `silver_prod` y 0 con `silver_dev`**. Por eso dev "sí
    lo tiene" y prod no: `silver_dev` no recibió esa fila. En `silver_prod`, de 1.037 programas con `STVDRES_CODE`, **exactamente 1** tiene ese patrón.
  - **La lógica actual del VDP de `Build` no se rompe:** da 0 NULL en `silver_prod` y en `silver_dev`, porque toma la fila más reciente por registro. Su otro
    criterio (el `NOM_CARRERA` más reciente de la carrera) se cumple en las 537 carreras de `silver_prod`, pero es frágil si alguna carrera recibe una fila nueva.
  - **Limitación:** no se puede ver el job de prod (la definición del job `525435159394428` no es visible para Victor; lo ejecuta `art.gonzalez@uc.cl`, lee las
    mismas 5 tablas de `silver_prod`). Que su lógica sea la variante frágil es una **inferencia muy fuerte** (la reproducción coincide en el programa, la fecha y el
    conteo), no una lectura directa del código.
  - **Solución:** que el job de prod use la lógica del VDP de `Build` (ya probada). Eso es exactamente el pedido de paso a PROD de P-23, que además pasa a tener
    una razón concreta para priorizarse. Mientras tanto no hay arreglo posible desde aquí (PROD solo lo escribe Ingeniería).
  - Riesgo a futuro de la lógica del VDP: que una carrera reciba una fila nueva de otro atributo posterior a su `NOM_CARRERA`. Hoy 0 de 537; conviene revisarlo
    en el QA futuro.
- Mientras tanto, la vista de matemáticas no se ve afectada (0 NULL en su salida): los estudiantes de ese programa no son de matemáticas.

### P-26 · `Planes Periodicos` (VDP) desfasado respecto de `planes_estudios`: usa `id_plan_estudios` (2026-11-16) — **resuelto con la opción A (2026-11-16)**
- **Síntoma:** al ejecutar el VDP (Tanda 2, `run_id 967704524962516`) falla con `UNRESOLVED_COLUMN banner_study_plan.id_plan_estudios`. La tabla `planes_periodicos` **no se modificó** (v0, 2.792.331 filas; columnas `plan_estudio`,
  `fecha_ultima_ejecucion`, `rut`, `pidm`, `periodo_academico`, `secuencia`).
- **Causa:** el notebook lee `gold_dev.estudiante.planes_estudios` (alias `banner_study_plan`) pidiendo `id_plan_estudios` (líneas 5 y 6 de la consulta) y publica `plan_estudio AS id_plan_estudios` (línea 244), pero `planes_estudios` produce
  `plan_estudio` (así era antes de la Tanda 1). El notebook está escrito para otro nombre y el desajuste es **previo** a esta tanda. Ya usa `rut_estudiante` (línea 242).
- **Opciones:** **(A, recomendada)** alinear el notebook con las tablas actuales: leer `plan_estudio` (líneas 5-6) y publicar `plan_estudio` (línea 244); mantiene `estados_academicos.plan_estudio` y a los demás consumidores tal como están.
  **(B)** si el equipo quiere `id_plan_estudios`, habría que cambiar `planes_estudios` y `planes_periodicos` y a quienes los leen (`Estado Academico`, etc.), un cambio mayor. **Pendiente de decidir.**
- **Lección de método:** mi comprobación de compilación del 2026-11-16 ~11:50 dio "OK" para este notebook por un error de búsqueda de archivo (compiló otro). Corregida: las comprobaciones ahora usan el nombre de archivo exacto y verifican que existe.
- **Resolución (2026-11-16):** el usuario eligió **A**. Se cambió en `Planes Periodicos`: `banner_study_plan.id_plan_estudios AS plan_estudio` → `banner_study_plan.plan_estudio AS plan_estudio`;
  `banner_study_plan_antecede.id_plan_estudios AS plan_estudio_antecede` → `banner_study_plan_antecede.plan_estudio AS plan_estudio_antecede`; y la salida `plan_estudio AS id_plan_estudios` → `plan_estudio`
  (2 copias de cada una). Re-ejecutado (`run_id 708357301255310`, éxito). La tabla ya no depende de `id_plan_estudios`; todo el esquema `estudiante` usa `plan_estudio`.
### P-27 · Reglas de carga a Silver: efecto en los VDP actuales (2026-11-16) — abierto, **antes de aplicar las reglas en silver**
Análisis de solo lectura de 40 VDP (`Build` y `Productos_Refinados`) y 111 tablas silver; detalle y veredicto por VDP en `planes/impacto_reglas_silver_en_vdp.md`.
- **R10 (RUT = `rut` dígitos + `dv` aparte) rompe en silencio 15 VDP:** obtienen el `dv` con `SPLIT(rut,'-')[1]`; si silver elimina la columna combinada, `dv_academico` queda `NULL`. Recomendación: silver publica `rut` y `dv` **sin** quitar la columna combinada; migrar los VDP; retirar la antigua al final.
- **Regla 1.6.2 (códigos como `STRING`) necesita umbral y lista explícita:** aplicada mecánicamente convertiría `pidm` en `STRING` (10 valores no numéricos de 515.663 en `spriden`); y cambia tipo y valor de `master_data` (`ID_PROGRAMA`, `ID_UNIDAD_ACADEMICA`), `Notas`, `Estudiantes_Personas`, `Planes de Estudios`.
- **Cambios leves de resultado:** `value IS NOT NULL` en 4 VDP de Portafolio (9.345 valores), `COALESCE(instrumento,'')` en `Proyectos` (31 filas), 42 correos en `Estudiantes_Personas`.
- **Sin impacto verificado:** fechas (todas con `TRY_CAST`), arreglos (`FROM_JSON`), saltos de línea, viñetas/emojis, NFC, `stg_*`.
- Acción: corregir 1.6.2 (umbral) y acordar la transición de R10 con Ingeniería; medir el efecto en las vistas `gold_dev.views` y en los consumidores de `dv_academico`.
- **Actualización 2026-11-16 (tarde): reglas corregidas en `auditoria_airtable/reglas_carga_silver_airtable.md`.** (a) 1.6.2 ahora tiene **umbral** (0,01 %: numérica con cuarentena, con rechazos registrados) y una **lista explícita** de columnas: `auditoria_airtable/columnas_codigo_propuesta.csv` (82 columnas: 41 `STRING` por defecto a confirmar con consumidores, 15 `STRING`, 14 RUT, 11 numéricas con cuarentena —`pidm` entre ellas—, 1 monto; con los VDP que las leen). (b) R10 y la fila de RUT en 1.6 incorporan la **transición** (publicar `rut` y `dv` sin quitar la columna original) y nueva sección 1.9.1 con el protocolo de 4 pasos. **Corrección de cifras:** el escaneo de tipos anterior estaba incompleto; el completo mide 464 columnas y encuentra **82** (no 65) con letras o ceros iniciales: `saturn` 55, `buk` 13, `uc_banner` 9, `general` 3, `banner_uc` 2. **Sigue abierto:** acordar la transición de R10 con Ingeniería, confirmar con los consumidores las 41 columnas «STRING por defecto», migrar los 15 VDP y medir el efecto en las vistas `gold_dev.views`.
- **Actualización 2026-11-16 (revisión de las 41 columnas «a confirmar»):** los ceros iniciales son **relleno de ancho fijo** (37 sin colisiones; 4 mezclan `1`/`01`/`001` para el mismo número) y los identificadores equivalentes de `gold_dev.estudiante` (`numero_seccion`, `id_programa_academico`, `id_unidad_academica`, `id_campus`, `periodo_academico`) ya son `INT`. **Decisión propuesta e incorporada al documento de reglas (1.6.2): esas 41 columnas quedan numéricas** (el texto se reconstruye con `lpad` si hace falta); solo pasan a `STRING` los códigos con letras (14). El umbral gana la cláusula «o ≤ 5 valores» para tablas chicas (`smrprle_program`: 1 de 1.025). Con esto `master_data`, `Planes de Estudios`, `Graduaciones`, `Estado Academico` y `Planes Periodicos` **dejan de estar afectados** por la regla de códigos; siguen `Notas`, `Estudiantes_Personas`, `Secciones` y `Transferencias Externas` (códigos con letras). Lista actualizada: `auditoria_airtable/columnas_codigo_propuesta.csv` (82 columnas: 41 numéricas con ceros de relleno, 14 `STRING`, 14 RUT, 12 numéricas con cuarentena, 1 monto). **Falta tu OK a esta decisión.**
- **(Superado por la corrección de abajo: la interpretación «código de carrera = `*_program`» era errónea.) Decisión del usuario 2026-11-17 sobre las 41 columnas de ceros de relleno:** «mientras no sean códigos de carrera o `numero_curso`, está bien que queden numéricas». Resultado: **37 quedan numéricas** (campus, facultad, grado, período) y los **códigos de carrera o programa** (`sorlcur_program` en `saturn` y en `banner_uc.r_sorlfos_alumno`, `shrdgmr_program`, `sgbstdn_program_1`, `smrprle_program`) son `STRING` con su cero (ancho 6), igual que `numero_curso`. Lista final (`columnas_codigo_propuesta.csv`, 82 columnas): 37 numéricas con ceros de relleno, 19 `STRING` (14 con letras + 5 de carrera), 14 RUT, 11 numéricas con cuarentena, 1 monto. **Consecuencia:** 7 VDP leen esos códigos y hoy publican `id_programa_academico` sin conversión (`Estado Academico`, `Graduaciones`, `Planes Periodicos`, `Planes de Estudios`, `master_data`, `formaciones academicas`, `Programas Academicos`); deben convertir con `TRY_CAST(… AS INT)` al publicar para que gold siga `INT` (en `master_data`: `NVL(TRY_CAST(c.SORLCUR_PROGRAM AS INT), -1)`). **Interpretación a confirmar:** se tomó «código de carrera» = columnas `*_program` (las que alimentan `id_programa_academico`); `id_carrera`/`COD_CARRERA` (de `govsdav`) ya salen como texto/entero en `master_data`.
- **Corrección 2026-11-17 (tarde): «código de carrera» = `id_carrera` y `cod_carrera`, no las columnas `*_program`.** El código de carrera nace en `STVDRES` (`saturn.stvdres.stvdres_code`, ancho 4, 20 % con cero inicial) y los VDP lo leen por `govsdav` (`govsdav_pk_parenttab` y `govsdav_value_as_char`, ya `STRING` en silver): `Programas Academicos` lo publica como `id_carrera` y `master_data` publica `ID_CARRERA` con `TRY_CAST(… AS INT)` y `COD_CARRERA` como texto. Resultado: las 5 columnas `*_program` vuelven a **numéricas**; solo `stvdres_code` pasa a `STRING` (con `numero_curso`). Lista final (`columnas_codigo_propuesta.csv`, 82 columnas): 40 numéricas con ceros de relleno, 15 `STRING` (14 con letras + el código de carrera), 14 RUT, 12 numéricas con cuarentena, 1 monto. **Ningún VDP cambia por el código de carrera** (se retira el requisito de `TRY_CAST` en 7 VDP). **Verificado el 2026-11-17 (solo lectura):** `id_carrera` es `STRING` en `gold_dev.estudiante` (`general`, `programas_academicos`), en el legado y en `gold_prod`; `govsdav_pk_parenttab` y `govsdav_value_as_char` son `STRING` en silver (108 de 537 códigos de carrera con cero inicial); `saturn.stvdres.stvdres_code` es hoy `INT` en silver y pierde el cero en 107 de 532 códigos (sin colisiones), por lo que debe pasar a `STRING`.
- **Verificación con datos de las definiciones revisadas (2026-11-17, solo lectura):** ningún VDP falla; detalle en `planes/impacto_reglas_silver_en_vdp.md`, sección 7. Cambios de tipo de salida a resolver: `Planes de Estudios` (`id_tipo_admision`: usar `TRY_CAST(… AS INT)`), `Transferencias Externas` (volver al cruce por texto de `numero_curso`; 331.450 filas) y `Estudiantes_Personas` (`telefono` hoy 100 % `NULL` y `departamento`: decidir `STRING` o `TRY_CAST`). Cambios de valores a avisar: `Notas`/`secciones_registradas` (+451.360 notas con letra A/R/P/D/I) y `master_data` (8.297 filas `ST`: `ID_TIPO_ADMISION` de -1 a 0). `Secciones` no cambia (defecto previo: `'nr'` en minúscula no coincide con `NR`). Transición del RUT: columnas nuevas `rut_numero` y `dv` (la original se llama `rut`). **Ningún VDP se editó.**

### P-28 · Documentación UC: `responsable_tecnico` con correo y nuevo tag `subdominio` (2026-11-17) — script listo, falta aplicar a lo ya documentado
- Decisión de Victor: `responsable_tecnico` va con el **correo** (no el nombre) y se agrega el tag **`subdominio`** (obligatorio, vocabulario **abierto** que crece: Investigación, Productividad académica, Docencia…; alimenta los indicadores del plan estratégico). La tarea ClickUp traerá el subdominio.
- Hecho (solo archivos locales): `documentar.py` valida correo (error) y `subdominio` (obligatorio; valor nuevo = advertencia; variante de uno existente = error) y emite el tag; vocabulario en `.claude/skills/documentar-producto-uc/vocab_subdominio.txt`; SKILL.md actualizado. Probado con CSV de prueba (sin escribir en Databricks).
- **Aclaraciones del usuario (2026-11-17):** el `subdominio` aún no está definido y **ninguna tarea lo trae todavía** (solo se tiene en cuenta; mientras tanto el script lo reporta como brecha). El correo del `responsable_tecnico` se toma de ClickUp: `clickup_get_workspace_members` entrega `email` por miembro (verificado 2026-11-17); se cruza por **id del miembro asignado** o, si solo hay nombre en la ficha, por coincidencia exacta con el nombre del miembro; si hay ambigüedad o no hay coincidencia (p. ej. nombres cortos o cuentas de servicio como "Catálogo de Datos UC"), se pregunta. Fallback: lista nombre→correo que pase el usuario.
- Pendiente: (a) `academico.estaciones_regionales` ya tiene `responsable_tecnico` con nombre y no tiene `subdominio`: preparar SQL de actualización (requiere el correo y el subdominio) y mostrarlo antes de ejecutar; (b) `academico.secretos_comerciales` (en espera) debe regenerarse con ambos; (c) confirmar con Victor cómo se llama exactamente la línea `Subdominio` en la ficha de la tarea para el parser; (d) cuando existan los tags gobernados (P-17), decidir si `subdominio` se gobierna con lista cerrada.
- **Actualización 2026-11-17 (P-28):** `subdominio` pasa a **ADVERTENCIA** (no error) mientras no esté definido; cuando haya tareas con subdominio se vuelve obligatorio. **Estándar de texto: snake_case** (minúsculas, sin tildes, separado por `_`); `documentar.py` rechaza otros formatos y sugiere el valor convertido; vocabulario inicial `investigacion`, `productividad_academica`, `docencia`. **Por definir (usuario):** si el estándar snake_case se extiende a otros valores de tags (`dominio`, `clasificacion_producto`: hoy `Público/Interno/Confidencial`; `sensibilidad_dato`: `Normal/Personal/Sensible`; `origen_descripcion`), lo que obligaría a reaplicar los tags de `estaciones_regionales`.
- **Decisión 2026-11-17 (P-28): snake_case en TODOS los tags de vocabulario controlado** (`clasificacion_producto`: `publico/interno/confidencial`; `sensibilidad_dato`: `normal/personal/sensible`; `origen_descripcion`: `especificacion/generada_por_ia/curada_manualmente`; `dominio`; `subdominio`). `documentar.py` convierte los valores de los CSV y avisa; no aplica a correos, URL, fechas ni a nombres de personas/áreas. **Efecto en lo ya aplicado:** `academico.estaciones_regionales` tiene `Interno`, `Académico`, `Especificación` (tabla) y `Especificación`/`Normal`/`Personal` en sus 14 columnas, además de `responsable_tecnico` con nombre: hay que reaplicar 1 `SET TAGS` de tabla y 14 de columnas (necesito el correo del responsable técnico); SQL se muestra antes de ejecutar. **Abierto:** el valor especial `Múltiples fuentes` de `data_steward_origen` (¿`multiples_fuentes`?) y si `P-17` (tags gobernados) usará estos valores en snake_case.
- **P-28 · avance 2026-11-17:** `academico.estaciones_regionales` ya quedó con tags en snake_case y `responsable_tecnico` = correo (aplicado en `gold_dev`, verificado). Falta: `subdominio` (sin definir), regenerar `secretos_comerciales` (en espera), decidir `Múltiples fuentes` → `multiples_fuentes`.
- **Decisión 2026-11-17 (P-28):** `Múltiples fuentes` (valor reservado de `data_steward_origen`) pasa a `multiples_fuentes`; `documentar.py` lo convierte y sigue exigiendo `detalle_fuentes`. Ningún producto documentado lo usaba aún.
- **P-19 / P-28 · 2026-11-17:** `academico.secretos_comerciales` **documentado en `gold_dev`** (11/11 columnas, 24 sentencias, snake_case, correo del responsable técnico; `data_steward_producto` unificado a `DDC - Analista QA`). Salió de espera por decisión del usuario. Falta solo `subdominio` (sin definir) en ambos productos.

### P-29 · Documentación UC replicable y pasable a producción (2026-11-17) — **construido y probado en dev**; falta paso a producción
Ver `planes/diseno_documentacion_replicable.md`: registro (`gold_dev.gobernanza.productos`/`columnas`, DDL v2 sin crear) + notebook de carga + notebook de aplicación con modos dev/prod (prod = service principal, falla si faltan definiciones). Pendiente: OK para construir en `gold_dev`; confirmar con Ingeniería carpeta/repo, dónde viven los CSV, tags gobernados (P-17) y cómo lee prod el registro.
- **P-29 · avance 2026-11-17:** creadas las tablas del registro y los notebooks (`herramientas/doc_uc/`, copia en `/Workspace/Users/victor.araneda@uc.cl/documentacion_uc/`); cargados 2 productos; aplicación `modo=dev` = 0 sentencias. Pendiente: prueba positiva con un cambio real, decisiones para Ingeniería/Gobierno (sección 7 del diseño) y el commit.

- **Actualización 2026-11-19 (usuario):** (1) P-22/P-23 cerrados: el cambio de `programas_academicos` ya está en producción. Verificado en solo lectura: `gold_prod.estudiante.programas_academicos` (12 columnas, modificada 2026-11-17), el programa `146102` ya no tiene la carrera en NULL (P-25 resuelto), `gold_prod.estudiantes` existe de nuevo y `gold_prod.views.estudiantes_vigentes_matematicas` funciona (252.993 filas, 0 NULL de carrera; P-24 resuelto de hecho). (2) **P-08, renombre de `master_data` y `general` a `rut_estudiante`/`dv_estudiante`: se deja pendiente, hay otras prioridades.** (3) **`subdominio` y su vocabulario los define el Coordinador de Gobierno de Datos** (P-28): no es una tarea de Victor.

### P-30 · Conversión de los notebooks `Gold: pcd.*` a VDP en `/Workspace/Productos_de_datos/PCD` (2026-11-19) — creados, sin ejecutar
- **Hecho:** 36 notebooks `Gold: pcd.*` (origen `/Workspace/Migración/Gold`; el usuario escribió "pdc", es `pcd`; se excluyeron `pcd_access.emails` y `pcd_access.job`) → 36 VDP `pcd.<tabla> - VDP.designer.ipynb` (nombre según el notebook origen). Cada uno: un nodo `source` por tabla leída (nodo = nombre de la tabla), un nodo `sql` y un `output` overwrite a `gold_dev.pcd.<tabla>`. `last_updated` → `fecha_actualizacion_silver` (solo la palabra completa; los alias `max_last_updated` no cambian). Herramienta: `herramientas/convertir_gold_a_vdp.py`. **Ninguno se ejecutó.** El pipeline YAML/Scala original (metadatos de negocio, linaje a `metadata_*.bind_lineage`, frecuencia semanal, jar de configuración) no se replica en el VDP (el job de producción se define aparte).
- **Verificado:** 35 de 36 compilan (SELECT con CTE; las 2 lecturas de `silver_prod` se validaron con `silver_dev` por no leer prod sin OK). Con el SQL original, 9 notebooks ya no compilan porque `last_updated` no existe en esas tablas Silver (por eso el cambio); donde el original aún compila, el resultado es idéntico salvo `dicc_nivel_educacional`, `dim_acuerdo_laboral`, `dim_tipo_contrato`, `dim_unidad_contractual` y `fact_persona` (diferencias por la otra columna de fecha; ver `planes/pcd_vdp_comparacion.txt`). Las tablas actuales de `gold_dev.pcd` están desfasadas en varios casos (p. ej. `fact_acuerdo` 1 fila vs 70, `dim_tipo_decreto` 1 vs 5, `mdiuc_persona`, `fact_contrato` con otro esquema).
- **Ajuste al SQL origen:** `dim_estado_solicitud_decreto` terminaba con una línea suelta no-SQL (`F,H,I,F-inactiva, H-inactiva,I-inactiva`); se quitó en el VDP.
- **Pendiente / decisiones:** (1) `fact_grado_academico` no compila: lee `gold_dev.homologacion.dicc_tipo_grado_academico`, que no existe en dev (existe el notebook `Gold: homologacion.dicc_tipo_grado_academico` en Migración/Gold, no convertido). (2) `dim_estado_empleado` y `mdiuc_persona` leen `silver_prod.buk.employees` en el origen: se dejó igual; ¿pasar a `silver_dev`? (3) Abrir un VDP en el Designer para confirmar que carga bien (los hashes `previewCodeHash/codegenHash` vienen de la plantilla). (4) Decidir cuándo ejecutarlos (sobrescriben `gold_dev.pcd.*`), y si se piden `.job.json`/paso a producción.
- **Actualización P-30 (2026-11-19, a pedido del usuario):** (1) `dim_estado_empleado` y `mdiuc_persona` ahora leen `silver_dev.buk.employees` (antes `silver_prod`); reimportados. (2) **No hay tablas inexistentes:** la única que aparecía, `gold_dev.homologacion.dicc_tipo_grado_academico`, solo se mencionaba en líneas comentadas (`--LEFT JOIN …`) de `fact_grado_academico`; el conversor la tomó como fuente por error. Se corrigió (ahora ignora comentarios), se quitó ese nodo y el VDP compila (13 fuentes; 240.803 filas vs 232.187 de la tabla actual, desfasada). Resultado: **36 de 36 compilan**, las 58 fuentes existen en dev.
- **P-30 · verificación de ids de `fact_grado_academico` (2026-11-19, solo lectura):** quitar el nodo fantasma no cambia ningún id: `id_tipo_grado_academico` sale de un `CASE` del propio SQL (los mismos 8 ids en la tabla actual y en el VDP, 0 nulos, 0 fuera de `dim_tipo_grado_academico`, que tiene 9: -1 a 8) y `id_pais` de la lógica original. **Hallazgo previo a la conversión (no causado por ella):** la rama Saturn fija `id_pais = 56` (Chile) en ~219.000 de 232.000 filas y `gold_dev.pcd.dim_paises` no tiene el id 56 (248 filas, ids de -1 a 1670); en la tabla actual solo 5.419 filas tienen un `id_pais` presente en la dim. Pendiente de decidir (¿Chile en `dim_paises` con otro id o corregir el 56?). Orden de ejecución recomendado: dims (`dim_paises`, `dim_tipo_grado_academico`) antes de las facts.
- **P-30 · paso a producción de `pcd.fact_decreto` (2026-11-19):** VDP y job.json dejados en la carpeta GOLD del repo (rama dev, sin commit); commit/solicitud en `planes/commit_pcd_fact_decreto.md`. Pendiente: ejecutar en dev y contrastar (recomendado), enviar la solicitud a Ingeniería (lo hace el usuario), revisar la tarea ClickUp `1k59w4vcqmq` (intake) como origen. En prod la tabla no se actualiza desde 2026-04-28.
- **P-30 · `pcd.fact_decreto` ejecutado en dev (2026-11-19):** contenido idéntico a la versión previa (92.901 filas). **Diferencia de tipo con prod:** `id_estado_solicitud_decreto` e `id_tipo_decreto` son BIGINT en dev (VDP y tabla previa) y STRING en prod; decidir si se castea a STRING en el VDP antes del paso a producción. Consumidores dev: 4 cubos (`ciencias_2030` ×3, `cddoc`).
- **P-30 · `pcd.fact_decreto` (2026-11-19, actualización):** resuelta la diferencia de tipo: los 2 ids llevan `CAST(... AS STRING)`; esquema de dev idéntico al de prod y contenido igual (92.901 filas). Listo para que el usuario envíe la solicitud a Ingeniería.
- **P-30 · paso a producción de PCD, pendientes (2026-11-19):** pasa primero solo `pcd.fact_decreto` (el job apunta a su VDP individual). Faltan los otros 35 VDP de `/Workspace/Productos_de_datos/PCD` (por nivel de dependencia en `planes/bitacora.md`, sección 1). Cada uno requiere ejecución en dev + contraste con prod, VDP y `job.json` en GOLD, commit y solicitud a Ingeniería.
- **P-30 · `pcd.fact_decreto` (2026-11-19):** el usuario informa que la solicitud de paso a producción **ya fue enviada** a Ingeniería. Pendiente: su respuesta y verificar en `gold_prod` (tipos, filas, primera corrida del job). Siguen pendientes los otros 35 VDP de PCD.
- **P-30 · `pcd.fact_decreto` CERRADO (2026-11-19):** pasó a producción y se hizo el merge (informado por el usuario). Esquema de prod idéntico a dev. Quedan los 35 VDP restantes de PCD.

### P-31 · Skill `auditoria-multiagente` para auditar decisiones de proceso o de diseño (2026-11-23) — creada; **no es parte del ciclo del VDP**
- **Aclaración del usuario (2026-11-23):** la auditoría NO pasa a ser un paso del ciclo del VDP ni un punto de control de los estados de ClickUp. Es una herramienta a pedido para decisiones de proceso o de diseño, sin pegar filas con RUT ni nombres.
- **Hecho:** skill `.claude/skills/auditoria-multiagente/` (`SKILL.md`, `armar_paquete.py` opcional); se quitó de `CLAUDE.md` la integración como puntos de control A/B/C. Repo externo revisado (bitácora 2026-11-23): benigno, no se instaló.
- **Uso principal pedido:** auditar el **proceso de llenado de tags y COMMENT de Unity Catalog desde las tareas ClickUp** (ver P-32).
- **Pendiente:** primera corrida real, modo ligero (5 agentes), sobre el borrador `planes/diseno_llenado_tags_en_vdp.md`; con OK del usuario.

### P-32 · Llenado de tags/COMMENT de UC desde ClickUp ejecutado junto a los VDP (2026-11-23) — diseño en borrador, sin implementar
- Borrador: `planes/diseno_llenado_tags_en_vdp.md` (opciones A: 2.ª tarea en el `job.json` del VDP, recomendada; B: celda final; C: job aparte; fuente: registro vs API de ClickUp). Base ya construida: P-29 (`doc_uc_01_cargar_registro`, `doc_uc_02_aplicar`).
- **Decisiones del usuario (2026-11-23):** el llenado de UC se integra al proceso de creación de cada producto (VDP + job con 2 tareas, parametrizado con el `task_id` de ClickUp); la información se lee **desde la tarea de ClickUp**; en producción, **solo avisar** si faltan definiciones. Abiertas: canal del aviso, token y salida de red a ClickUp, restricción por estado de la tarea, ubicación de los notebooks comunes.
- **Siguientes pasos:** (1) auditar el diseño con la skill (modo ligero); (2) con el veredicto y las respuestas del usuario, implementar en dev sobre un producto piloto (`pcd.fact_decreto` o `estaciones_regionales`); (3) preparar el commit para Ingeniería (notebooks al repo, `job.json` con 2 tareas).
- **P-32 · auditoría hecha (2026-11-23):** veredicto *aprobar con cambios* (`planes/auditorias/2026-11-23_proceso_llenado_tags_uc.md`; v3 en la sección 8 del diseño). Falta: que el usuario responda D1 y D5, que Gobierno/Ingeniería resuelvan D2-D4, y luego implementar el piloto (`estaciones_regionales`, tarea `86b8tqvf1`) con casos de brecha, tarea cambiada y ClickUp caído.
- **P-32 · corrección del usuario (2026-11-23):** el llenado de UC NO es una segunda tarea del job: **la creación y la documentación del producto son una sola tarea dentro del VDP** (nodo python final que crea la tabla y la documenta en la misma ejecución; precedente: nodo `creacion_tabla` de `Acuerdos Transferencia`). Diseño en la sección 9 de `planes/diseno_llenado_tags_en_vdp.md`. Pendiente: OK para el piloto con tabla de prueba en `gold_dev` (copia del VDP de `estaciones_regionales`), y volver a auditar la v3 si el usuario lo pide.
- **P-32 · ajustes propuestos v4 (2026-11-23):** sección 10 de `planes/diseno_llenado_tags_en_vdp.md` (10 ajustes). Decisiones del usuario: A1 (en prod se aplica la spec aprobada embebida en el VDP y ClickUp solo avisa de cambios) y A2 (aviso reforzado para columnas sensibles sin clasificar vs valor provisional).
- **P-32 · decisión A1 (2026-11-23): APROBADA** (en prod se aplica la spec aprobada embebida en el VDP; ClickUp solo avisa cambios). A2 pendiente (por defecto: aviso reforzado). Siguiente: piloto en `gold_dev` con tabla de prueba (pendiente de OK).
- **P-32 · piloto hecho (2026-11-23):** el patrón de documentar dentro del nodo python final del VDP funciona en `gold_dev` (crea y documenta en una ejecución; documentación idéntica a la real; 8 casos OK; hay salida de red a ClickUp). Herramientas: `herramientas/doc_en_vdp/`. Pendiente: borrar objetos de prueba (OK del usuario), lector de ClickUp + token, módulo común con Ingeniería, retirar `doc_caso`, `subdominio`, aplicar a un producto real.
- **P-32 · limpieza (2026-11-23):** borrados los objetos del piloto con OK del usuario (2 tablas `zz_prueba*` y el notebook de Drafts); el producto real intacto. Pendiente de P-32: lector de ClickUp + token, módulo común con Ingeniería, tabla de avisos por ambiente, retirar `doc_caso`, `subdominio`, aplicar a un producto real.
- **P-32 · lector de ClickUp (2026-11-23):** escrito e integrado al bloque, 34 pruebas OK (`herramientas/doc_en_vdp/`). Pendiente: token de cuenta de servicio en un secret scope y corrida en dev; generar `SPEC_APROBADA` con el mismo parser (cambia el texto de "Fuentes" del COMMENT de la tabla respecto de lo aprobado a mano: revisar con Gobierno); módulo común con Ingeniería; tabla de avisos por ambiente; `subdominio`; aplicar a un producto real.
- **P-32 · token de ClickUp (2026-11-23):** el usuario elige resolver primero el token. Guía en `planes/guia_token_clickup.md`. Hallazgo (solo lectura): ya existe un scope `clickup` en el workspace, pero el usuario no tiene permiso para listar sus claves ni ACL (administra otra persona/servicio); no se tocó. El valor del token lo guarda una persona (no yo). Pendiente: token de cuenta de servicio, scope y clave a usar (propuesta: `ddc-documentacion-uc`/`clickup_token`), luego la verificación de punta a punta.
- **P-32 · token temporal (2026-11-23):** el usuario probará la lectura de ClickUp con su token personal y luego lo cambiará por el de una cuenta de servicio. **Pendiente obligatorio al cerrar la prueba:** borrar la clave del scope, regenerar el token personal en ClickUp y cargar el de la cuenta de servicio (ver `planes/guia_token_clickup.md`). El token personal no debe usarse en jobs programados ni en producción.
- **P-32 · error de permisos en el scope (2026-11-23):** el scope `ddc-documentacion-uc` quedó con el usuario en READ (probable `put-acl` sobre sí mismo, que reemplaza MANAGE; mi guía lo incluía por error y ya se corrigió). Se usará un scope nuevo `ddc-doc-clickup` (clave `clickup_token`) sin `put-acl` propio. Pendiente: que un administrador borre el scope `ddc-documentacion-uc` (vacío).
- **P-32 · prueba de punta a punta OK (2026-11-23):** la lectura de ClickUp con token funciona (14/14 columnas y 11 campos de la ficha idénticos; 2 diferencias de texto explicadas; hash leído 78e9014aa777ddfa). Scope vigente `ddc-doc-clickup`/`clickup_token` con el token PERSONAL del usuario (temporal; cierre obligatorio pendiente). Siguiente: generar `SPEC_APROBADA` con el parser desde la tarea y aplicar el bloque al VDP real de `estaciones_regionales` en dev (pendiente de OK).
- **P-32 · aplicado al VDP real (2026-11-23):** `Build/estaciones_regionales` ya documenta su tabla en la misma ejecución (dev). Respaldo del VDP original en el scratchpad. Pendiente: que Gobierno revise el cambio de texto del COMMENT (granularidad y fuentes), `subdominio`, token de cuenta de servicio y cierre del token personal, módulo común con Ingeniería, tabla de avisos de prod, y extender el patrón a otros productos con nodo python (p. ej. `secretos_comerciales`, `Acuerdos Transferencia`).

- **P-32 · segundo producto aplicado (2026-11-23):** `funcionario.personas` documenta su tabla dentro del VDP en dev (42/42 columnas, 7 tags, 0 sentencias en la repetición, filas sin cambio). Brechas a resolver con el Coordinador: `subdominio`; `id_fondo_pension` e `id_plan_salud` están en la tarea pero no en la tabla (¿se agregan al producto o se quitan de la tarea?). Pendiente de P-32 sin cambios: revisión de Gobierno de los COMMENT, módulo común con Ingeniería, tabla de avisos de prod, retirar `doc_caso`, token de cuenta de servicio.
- **P-32 · consejo 2026-11-23:** dev aprobado con cambios; producción detenida hasta B-1…B-6 (ver `planes/auditorias/2026-11-23_consejo_documentacion_en_vdp_dos_casos.md`). Pendientes técnicos (míos): H2 `pendientes_tras_aplicar`, H8 estado `SIN_LECTURA`/`estado_tarea`, H9 `try` por sentencia y comillas invertidas, H3 freno a rebajas, H5 valor previo, H12 retirar simulación, versión del bloque, modo solo-documentar. De otros: firma de Gobierno, `subdominio`, columnas `normal` de Personas (`id_buk`, `huella_registro`, ...), `id_fondo_pension`/`id_plan_salud`, qué hay hoy en prod para `personas`.
- **P-32 · bloque v1.1 (2026-11-23):** corregidos H2/H8/H9 del consejo en la herramienta (`bloque_doc.py`, prueba `tests/test_bloque_doc.py`). Falta reaplicarlo a los 2 VDP en dev (import + corrida; pendiente de OK) y los demás B del consejo (B-1 firma, B-3 freno de rebajas y valor previo, B-4 retirar simulación y módulo común, B-5 cuenta de servicio y avisos de prod, B-6 modo solo-documentar).
- **P-32 · v1.2 (2026-11-23):** H3 (freno de rebajas) y H5 (valor previo + reversa) hechos en la herramienta y probados con `spark` simulado; falta reaplicar a los 2 VDP en dev (crea `gold_dev.gobernanza.documentacion_previo`; pendiente de OK). Siguen abiertos del consejo: H12 retirar simulación, módulo común, modo solo-documentar, B-1 (firma de Gobierno), B-5 (cuenta de servicio, avisos y previo de prod con permisos y retención).
- **P-32 · H3/H5 probados en vivo (2026-11-23):** copia vacía en `gold_dev`, objetos de prueba borrados. Siguen abiertos: H12 (retirar simulación), módulo común, modo solo-documentar, B-1 firma de Gobierno, B-5 cuenta de servicio y avisos/previo de prod.
- **P-32 · H12 hecho (2026-11-23):** simulación retirada en v1.3 (herramienta); falta reaplicar a los 2 VDP en dev. Siguen abiertos: módulo común, modo solo-documentar, B-1 firma de Gobierno, B-5 cuenta de servicio y avisos/previo de prod.
- **P-32 · v1.3 desplegada en dev (2026-11-23)** en personas y estaciones_regionales. Abiertos: módulo común, modo solo-documentar, B-1 firma de Gobierno, B-5 cuenta de servicio y avisos/previo de prod, cierre del token temporal.
- **P-32 · modo solo-documentar (2026-11-23):** hecho en la herramienta (v1.4) y probado con nodo sintético; falta desplegar y probar en vivo en dev. Siguen abiertos: módulo común, B-1 firma de Gobierno, B-5 cuenta de servicio y avisos/previo de prod, cierre del token.
- **P-32 · H6 resuelto (2026-11-23):** modo solo-documentar (v1.4) desplegado y probado en vivo en dev en los 2 VDP. Siguen abiertos: módulo común con Ingeniería, B-1 firma de Gobierno, B-5 cuenta de servicio y avisos/previo de prod, cierre del token temporal.
- **P-32 · 2026-11-24 a 26:** tabla `gold_dev.gobernanza.documentacion_avisos_v2` creada y bloque v1.5 desplegado en dev (estaciones_regionales y personas). Propuesta a Ingeniería del módulo común redactada y auditada (`planes/propuesta_ingenieria_modulo_comun.md`, informe `planes/auditorias/2026-11-25_propuesta_modulo_comun.md`), **sin enviar**. Siguen abiertos: Fase 0 (prueba de import desde un Volume en dev), `GRANT` y retención de la v2 (nombres reales del grupo de Gobierno y de la cuenta de servicio), cuenta de servicio de ClickUp y cierre del token personal, firma de Gobierno de la spec, `subdominio`, y la decisión de Ingeniería sobre qué hacer si el módulo no se encuentra.

## E. Herramientas de trabajo

### P-33 · Usar esta sesión también desde el celular (Remote Control) — pendiente, para más adelante (2026-11-25)
- **2026-12-02 Intento de activarlo: bloqueado.** El interruptor Remote Control falló con «Remote Control is disabled by your organization's policy. Contact your organization admin for access». No es un problema de configuración local: hay que pedir el acceso al administrador de la organización. Hasta entonces la sesión solo se usa en el PC.
- Idea del usuario: poder consultar y trabajar desde el celular manteniendo la misma sesión. La app tiene el interruptor Remote Control en la barra de la sesión; al activarlo la sesión se puede seguir y dirigir desde claude.ai/code o desde la app móvil de Claude.
- La sesión sigue corriendo en este PC (CLI de Databricks, archivos, conectores): el PC debe estar encendido, con la app abierta y con internet. Se puede pedir a la app que lo mantenga despierto (no evita la suspensión por cerrar la tapa).
- Si se cambia de computador, la sesión no se traslada: la continuidad pasa por el respaldo de GitHub, `CLAUDE.md` y `planes/bitacora.md`.
- Por verificar: si la cuenta u organización tiene Remote Control habilitado; cómo se responden las aprobaciones de permisos desde el celular (probar con algo inocuo).
- Regla que se mantiene: el SQL se muestra y se espera el OK explícito antes de ejecutar, también desde el celular.
- Cuando el usuario lo pida: activar Remote Control (la app pide aprobar) y confirmar en la app móvil que se ve la conversación.

### P-34 · Nuevo rol (traspaso al Analista Senior, 2026-11-18): definiciones y skills pendientes — abierto
- **Por definir con el usuario o el Coordinador:** qué accesos se piden a un nuevo integrante y quién los gestiona; qué políticas UC están vigentes y dónde están sus documentos oficiales; inventario de las verificaciones automáticas de los analistas junior (nivel C); SLA de entrega (el traspaso lo nombra sin valores); principios y límites del carril rápido; confirmación de cada uno de los 16 estándares de `metodologia/estandares.md`; etapa vigente, fecha de inicio y tasa de muestreo (`metodologia/muestreo.md`).
- **Skills aún no creadas:** tablas de referencia (diseño, carga y mantenimiento) y protección de datos (depende de definiciones del Coordinador, nivel A).
- Hecho: `registro-decision-tecnica`, `resumen-daily`, `revision-tecnica-nivel-b`, `muestreo-calibracion`, `onboarding-nuevo-integrante`; criterios de escalamiento analista→Senior confirmados; escalamiento sin etiquetas (se avisa al usuario).

### P-35 · Decretos: diferencias entre el reporte de origen y `silver_prod.decretos.decrees_requests` (2026-11-25/26) — abierto
- Documento y pauta listos (`planes/decretos_planteamiento_y_pauta_ingenieria.md` y su PDF `_v2`; el PDF sin sufijo está desactualizado), **sin enviar**. Hallazgos: 240 solicitudes que no llegan a silver (231 Firmadas, 9 en Aprobado Nivel I), 283 con otro RUT en silver (cinco RUT concentran cientos de filas), 2.724 Firmadas en origen que silver deja en Aprobado Nivel III, y 7 casos de ids que no se corresponden.
- Pendiente: elegir el canal y enviar (a Ingeniería solo ids, no listados con RUT); la fecha de extracción del reporte de origen (cierra el punto de las 459 solicitudes que solo están en silver); leer `decrees_current` (no se leyó); reunión con Ingeniería; borrar o reemplazar el PDF antiguo.

### P-36 · ClickUp: tareas estancadas y vencidas del seguimiento de la daily (2026-11-26) — abierto
- 21 tareas abiertas de Victor están en listas del orden anterior (Migración PCD, Hotfixs y correcciones, Rectificaciones y copias antiguas de Productos base y Revisiones): ninguna tiene fecha y llevan entre 6 y 24 meses sin actualizarse; 14 están en "en revisión". Revisar con el usuario cuáles retomar, cerrar o archivar (cualquier cambio con su OK).
- `Revisión Víctor` (`1k59w4vek4f`, Productos base) venció el 2026-11-25.
- Para medir el tiempo en estado haría falta que un administrador habilite el ClickApp "Total time in Status".

### P-37 · Patentes (QA DEV 14-12): prod desfasado y limpiezas pendientes — abierto
- `gold_prod.academico.patentes` tiene `unidad_academica` vacía en 3.322 de 3.345 filas y `huella_registro` distinta en todas (faltan los Retrabajos QA 05 y 06); 8 filas difieren en `publicada`. Hasta un nuevo pase a PROD, las vistas que leen `unidad_academica` y el QA PROD no son comparables.
- `id_patente` con espacios en 21 filas y `unidad_academica` con espacio final en 8; `fecha_creacion_origen` y `fecha_actualizacion_origen` 100 % nulas; 7 filas con `tipo_proteccion`/`estado_patentamiento` nulos; 137 concesiones anteriores a la solicitud. Detalle en `planes/qa_dev_patentes_2026-12-14.md`.
