# Contexto de trabajo: productos de datos Gold (UC) en Databricks

Soy analista de datos. Construyo productos Gold y vistas ("cubos") en Databricks, y mantengo
la documentación en Unity Catalog a partir de las tareas de ClickUp. Trabajo en paralelo con
un equipo de ciencia de datos. Responde siempre en español.

## Reglas de oro (no negociables)
- **Nada de escritura en `*_prod`** (`gold_prod`, `silver_prod`, `bronze_prod`, `metadata_prod`,
  `arquitectura_prod`). Tengo permiso de **lectura sobre `gold_prod`** (tablas productivas): puedo consultarlas
  en solo lectura para comparar contra dev. Para los demás `_prod`, preguntar antes de leer.
  Escribo solo en `*_dev`. El paso a PROD lo hace el equipo de Ingeniería (ver "Paso a producción").
- **Solo lectura por defecto** en Databricks. Para DDL/DML (COMMENT, SET TAGS, CREATE, MERGE,
  DROP...) primero muestra el SQL y espera mi OK.
- No traer filas de datos reales al chat: trabajar con esquema, conteos y agregados. Hay datos
  personales (estudiantes, funcionarios). Los exports de notebooks pueden traer outputs con datos:
  no guardarlos; usar solo el código/config.
- En ClickUp: leer libremente; **no crear, mover ni comentar tareas sin confirmación**.

## Acceso
- Databricks CLI v0.272 en `C:\databricks_cli\databricks.exe`, perfil `DEFAULT` (usar `-p DEFAULT`), auth `databricks-cli`
  (OAuth, usuario victor.araneda@uc.cl). Hay otro CLI v0.18 en el PATH: usar siempre el nuevo y
  definir `DATABRICKS_CLI_DO_NOT_EXECUTE_NEWER_VERSION=1`.
- Workspace: `https://adb-1193445751689943.3.azuredatabricks.net`
- Rutas útiles: `/Workspace/Productos_de_datos/{Build,Productos_Refinados,Vistas,Documentación,QA Dev}`,
  `/Workspace/Shared/Documentacion Gold` (manual de documentación UC v0.2), `/Workspace/Migración/{Silver,Gold}`.
- Los nombres con `:` rompen `workspace export-dir` en Windows: exportar de a uno y reemplazar `:` por `-`.

## Arquitectura (medallion)
- Catálogos: `bronze_*`, `silver_*`, `gold_*` con sufijo `_dev` / `_prod`.
- Silver por sistema fuente: `saturn` y `banner_uc` (Banner/estudiantes), `buk` (RRHH), `portafolio`
  (Portafolio Académico), `dtd__*` (patentes, spinoff, licencias, proyectos), `dinv__*`, `decretos`, `general`.
- Gold por dominio: `academico`, `funcionario`, `pcd`, `estudiante`, `estudiantes`, `gobernanza`, `views`.
  - **Migración a VDP (Visual Data Prep) en curso:** `estudiantes` es el esquema antiguo y `estudiante` el nuevo
    (construido en la carpeta Build). **Norma definida por el equipo: esquema en singular, tablas en plural**
    (ej. `gold_dev.estudiante.personas`, `.cursos`, `.secciones`). Las tablas nuevas de `estudiante` deben
    calzar con las de `estudiantes` (mismo contenido/columnas) pero con los nombres normalizados
    (`persona` → `personas`, `plan_de_estudios` → `planes_estudios`, `graduacion` y `grados_y_titulos` →
    `graduaciones`, `estado_academico` → `estados_academicos`, `plan_periodico` → `planes_periodicos`).
    Los cambios de columnas del esquema nuevo (sufijo `_estudiante`, tipos LONG) son **intencionales**.
    **Norma del RUT:** la columna lleva el sufijo del dominio, siempre: `rut_estudiante`/`dv_estudiante` en
    `estudiante`, `rut_academico`/`dv_academico` en `academico`, `rut_funcionario`/`dv_funcionario` en `funcionario`,
    y así en los demás dominios. Nunca `rut` ni `dv` a secas en productos Gold nuevos.
    **Excepción por rol (decidida 2026-11-11):** si la persona de esa columna no es la persona del producto, el sufijo sigue
    su **rol**. Ej.: `gold_dev.estudiante.secciones` lleva `rut_docente` (el docente de la sección; `dv_docente` si se agrega),
    no `rut_estudiante`. Ya existen otros casos con rol propio (`rut_supervisor`, `dv_supervisor` en `funcionario`).
    **Alcance de toda esta normalización: solo lo que está construido en VDP.** Las tablas `pcd` y el legado
    que no es VDP no se normalizan ni se renombran.
    Al crear o revisar productos nuevos aplicar esa norma; los esquemas en plural son legado.
  - `gobernanza` NO es solo `ref_pais`: tiene el modelo de protección de datos (Ley 21.719: consentimientos,
    EIPD, incidentes, solicitudes_titular, responsables...) y el sincronizador ClickUp
    (`productos_clickup`, `clasificacion_clickup`, `hallazgos_clickup`). No tocar sin preguntar.
- Las vistas/cubos viven en `gold_dev.views` (~120 vistas), se nombran `cubo_<entidad>_<cliente>` y los consumen
  sistemas cliente: `pa` (Portafolio Académico), `saga`, `sipa`, `cddoc`, `ciencias_2030`, `eg`, `fadeuc`,
  `educacion`, `scholars`, `agronomia`. Normalmente leen de `gold_*.academico|funcionario|estudiante`.
  Ignorar `old_*`, `prueba_*`, `test_*` y sufijos `_dev`/`_lab` salvo que lo pida.

## Cómo se construye un producto
1. Se explora Silver (`xplore slvr`) y se especifica (`spec gold`).
2. Se construye en **Lakeflow Designer** (notebooks `*.designer.ipynb`): nodos `source` → `sql` → `output`.
   La cabecera YAML de cada nodo (tablas, SQL, destino) es lo que importa; el resto es código generado.
3. Convención de SQL: columnas tipadas con `CAST(x AS STRING)` / `TRY_CAST(x AS INT|DATE|TIMESTAMP)`,
   nombres en `snake_case`, estados traducidos con `CASE` ("Vigente"/"No vigente").
4. Columnas de auditoría estándar al final: `fuente_origen`, `fecha_creacion_origen`,
   `fecha_actualizacion_origen`, `fecha_creacion`, `fecha_actualizacion`.
5. Salida: `write_mode: overwrite` a una tabla `gold_dev.<dominio>.<producto>`.
6. Estados de la lista ClickUp *Productos base*: `intake → backlog → xplore slvr → spec gold → build →
   qa dev → doc → gobd gate → paso a prod → qa prod → complete`.

## Paso a producción (lo hace Ingeniería, no yo)
1. Los **productos de datos (tablas Gold)** se dejan como VDP en
   `/Workspace/Users/victor.araneda@uc.cl/designer_data/src/Notebook Designer/GOLD` (repo `designer_data`),
   **en la rama `dev`**. Cada producto trae su `<nombre> - VDP.designer.ipynb` y su `<nombre> - VDP.job.json`.
2. Se solicita a Ingeniería el push/paso a PROD con un **mensaje de commit lo más detallado posible**
   (qué producto, tablas fuente, cambios, validaciones hechas, tarea ClickUp). Yo redacto el commit; no hago push.
3. Las **Vistas/cubos** son un flujo aparte y no se mezclan con los productos de datos: su SQL vive en
   `/Workspace/Users/victor.araneda@uc.cl/sqlassets/resources/sql` (repo `sqlassets`) como archivos `.sql`.
   **Vistas en VDP = exploratorio**: se está probando y se espera confirmación de Ingeniería para adoptarlo.
   Mientras tanto las vistas siguen siendo `.sql`; no crear vistas nuevas como VDP sin que lo pida.

## Pendientes
- **Normalizar nombres de `gold_dev.estudiante` (singular/plural)**: los mapeos `persona→personas`,
  `plan_de_estudios→planes_estudios`, `graduacion→graduaciones` son correctos, pero aún no se aplican todos
  porque otros productos de estudiantes dependen de ellos. Tarea planificada para el 2026-11-11: primero mapear
  dependencias (notebooks Build/Productos_Refinados, vistas `.sql`, jobs) y proponer un orden de cambios que no
  rompa nada, sin ejecutar renombres hasta tener el OK.
  **Análisis hecho el 2026-11-11: ver `planes/normalizacion_estudiante.md`** (dependencias, diferencias de
  columnas, contraste de volúmenes y orden aprobado) y `planes/consumidores_sensibles_estudiantes.md`.
  **Estado al 2026-11-11 (tarde):** comparación por clave hecha (P-04 a P-06). Causa de `transferencias_externas`
  corregida **y aplicada en dev** (el `JOIN` con `cursos` perdía ceros a la izquierda; VDP editado y re-ejecutado,
  255.253 filas, solo 787 de diferencia con prod; los `id_curso` duplicados se dejan como el legado). Ver P-04 y
  `planes/bitacora.md`.
  **Renombre del RUT, Tanda 1 APLICADA el 2026-11-16** (`planes_estudios`, `graduaciones`, `notas`, `estudiantes_en_intercambio` → `rut_estudiante`; `secciones` → `rut_docente`).
  **Tanda 3 aplicada** (`estados_academicos` → `rut_estudiante`/`dv_estudiante`); **Tanda 2 aplicada** (`Planes Periodicos` alineado a `plan_estudio`, P-26 resuelto); **Tanda 4 aplicada** (`Transferencias Externas`, `transferencias_internas`, `Gold: secciones_registradas`);
  **Tanda 5 aplicada (16-nov): renombre del RUT completo en `gold_dev.estudiante`**; la vista sqlassets `estudiantes_vigentes_matematicas` queda rota hasta aplicar `planes/estudiantes_vigentes_matematicas_tanda5.sql`.
  **Reversión temporal (16-nov, pedido del usuario): `master_data` (`rut`) y `general` (`rut`, `dv`) volvieron a los nombres antiguos; pendiente renombrarlas a `rut_estudiante`/`dv_estudiante` después** (la vista sqlassets original vuelve a funcionar; el parche solo aplica tras ese renombre).
  **P-11 aplicado en `estudiante.general` (16-nov; lee `estudiante.*`)**; P-11 cerrado el 17-nov (el `(Clone) Cursos Dictados UC` se deja como está) (ver `planes/bitacora.md`, sección 1, y P-08). Herramienta (no abre notebooks con espacio inicial vía jobs: usar copia temporal): `herramientas/renombrar_columna_vdp.py`. Consumidores en dev se revisan al final. Sin ejecutar nada sin OK.
- **Archivo único de pendientes e incongruencias: `planes/pendientes_e_incongruencias.md`.** Todo lo que falte o
  no calce se agrega ahí (ítems `P-xx`), no en archivos nuevos. Ej.: `personas` debe mantener dirección y
  nacionalidad (P-01).
- `sqlassets` solo tiene 2 vistas porque las demás aún no se han pedido a producción: las vistas en desarrollo
  viven en los notebooks de `/Productos_de_datos/Vistas` y en `gold_dev.views`. `gold_prod` se usa como
  referencia de lectura (qué hay y cómo se consume), no como foco del trabajo.
- Para correr SQL desde la CLI: `databricks api post /api/2.0/sql/statements -p DEFAULT --json @archivo.json`
  (cuerpo en archivo) con el warehouse `df8d6251c0eb71da`.

## Proyectos de ciencia de datos (equipo en paralelo)
- Mi rol: al inicio de cada proyecto, a partir de las reuniones de arranque, definir el **pipeline de trabajo**
  (etapas, entradas/salidas, responsables) dejando **respaldo de cada decisión** (qué se decidió, por qué, quién).
- Luego, durante el desarrollo, generar y mantener la **documentación del proyecto**.
- Insumo típico: transcripciones o notas de reunión. Salida: documento de pipeline + registro de decisiones.

## QA y documentación en el workspace
- `/Workspace/Productos_de_datos/QA Dev/`: un notebook por producto, nombrado `QA gold_dev.<schema>.<tabla>`
  (+ carpeta `Reportes QA`). Leído `QA gold_dev.academico.decretos`: checks `QA-xx`, scorecard por 5 dimensiones
  y reconciliación vs Silver. Es el modelo de la skill `qa-producto-gold`.
- `/Workspace/Productos_de_datos/Documentación/{Portafolio Académico, BUK, Exploración de datos en Silver}`
  y el manual UC v0.2: definen el formato de documentación. Aún no leídos.

## ClickUp (workspace 31049585)
- Lista de producto base: `901414418086` (Dirección de Datos y Cómputo > Operación Continua).
- Otras listas: Vistas `901414357696`, Servicios API `901414357691`, Pipelines `901414357700`,
  Revisiones `901414381313`, Soporte y Mantenciones `901414357708`.
- Tag `sin_doc` = producto sin documentar en Unity Catalog (backlog de metadata).
- La tarea de producto contiene el nombre técnico `gold_dev.<schema>.<tabla>`: se usa el `task_id`,
  nunca se busca por nombre. Ya existe un proyecto de sincronización en
  `C:\Users\Victor\Downloads\clickup_databricks_sync` (leer su README antes de rehacer nada).

## Material de referencia local
- `contexto/INDICE.md`: índice de 66 notebooks (Build, Productos_Refinados, Vistas) con tablas fuente.
- `contexto/<carpeta>/*.yaml.md`: nodos de cada notebook sin outputs ni código generado.

## Bitácora de retoma (leer primero al empezar o tras un cierre brusco)
- **`planes/bitacora.md`**: estado actual y siguiente paso, libro de lo que se aplicó en Databricks (y de lo que solo
  está preparado), decisiones vigentes y registro cronológico. Al iniciar una sesión: leerla, ordenar por fecha los
  archivos de `planes/`, `documentacion/` y `.claude/skills/`, contrastar con Databricks solo con lecturas y resumir al
  usuario qué se encontró. **Actualizarla después de cada escritura en Databricks, decisión o archivo nuevo.**
- Los archivos mandan sobre la memoria de la conversación.

## Skills del proyecto (`.claude/skills/`)
- `contraste-tablas`: compara tabla nueva vs legado por clave completa, solo conteos (`contraste.py`); y simula un VDP con
  otro origen (p. ej. `silver_dev`→`silver_prod`) contando NULL sin escribir nada (`simular_origen.py`).
- `qa-producto-gold`: QA con checks `QA-xx` y scorecard, formato de los notebooks de `QA Dev`.
- `redactar-commit-paso-prod`: commit detallado y solicitud a Ingeniería (no hace push).
- `documentar-producto-uc`: spec ClickUp + objeto real → 2 CSV → SQL de COMMENT/tags para `gold_dev` (incluye
  `documentar.py` y el resumen del manual UC v0.2). Decisiones (P-15/P-17): registro en `gold_dev.gobernanza.productos`
  y `.columnas` (creadas en dev el 2026-11-17, verificado 2026-11-24: 2 productos y 27 columnas; DDL en `planes/ddl_registro_documentacion.sql`), CSV los genera el Coordinador, tags
  `data_steward_producto`/`data_steward_origen`, vocabularios como tags gobernados (pendiente). Ya aplicado en dev:
  `academico.estaciones_regionales`.
- `auditoria-multiagente`: audita con varios agentes decisiones **de proceso o de diseño** (5 auditores con ángulos distintos + revisión cruzada opcional + veredicto con evidencia). **No forma parte del ciclo del VDP** (decisión del usuario, 2026-11-23): se usa a pedido. Caso de uso principal: el proceso de llenado de tags/COMMENT de Unity Catalog desde las tareas de ClickUp. Nunca se pegan filas con RUT o nombres; los agentes reciben solo material sin datos. Informe en `planes/auditorias/`. Cada invocación termina con sentencia + reparos/sugerencias/advertencias + 12 chequeos permanentes (primera sentencia: 2026-11-23, `planes/auditorias/2026-11-23_consejo_documentacion_en_vdp_dos_casos.md`: dev aprobar con cambios, prod detener). Adaptada del patrón "LLM Council" (repo revisado el 2026-11-23: archivo seguro, no se usa tal cual).
- **Documentar en UC dentro del VDP (P-32):** manual en `documentacion/manual_documentacion_en_vdp.html`; herramientas y pruebas en `herramientas/doc_en_vdp/` (README). Solo dev; prod detenido hasta B-1…B-6 (consejo 2026-11-23).
- **Nuevo rol (traspaso de responsabilidades al Analista Senior, 2026-11-18):** el Coordinador define el qué y yo el cómo; la primera vez que aparece un caso técnico se pregunta, las siguientes se aplica el estándar y se registra la decisión en la tarea (3 a 5 líneas). Niveles de revisión A (gobernanza, Coordinador), B (técnica, yo; el Coordinador muestrea) y C (cambios menores y hotfix, verificaciones automáticas). Glosario y biblioteca de estándares: `metodologia/estandares.md` (todas las entradas "por confirmar" con el Coordinador).
- `registro-decision-tecnica`: clasifica un caso (estándar existente, primera vez o nivel A) y redacta el registro o la consulta al Coordinador. Sin publicar en ClickUp sin OK.
- `resumen-daily`: arma desde ClickUp las 4 líneas fijas de la daily y chequea los 5 casos que se escalan. Solo lectura. Sigue las tareas **asignadas** a Victor Araneda, Ignacio Marín, Karina Oportus, Belén Zelada y Patricio Alarcón (por id de ClickUp, de lunes a viernes; umbral de 3 días hábiles confirmado). Incluye las listas del orden anterior (vigentes, por id, hay nombres repetidos) y cuenta aparte las tareas estancadas (más de 60 días sin actualizar). Los escalamientos **no usan etiquetas de ClickUp** (decisión del usuario, 2026-11-26): se avisa al usuario, que los levanta personalmente con el Coordinador, y se anotan en `metodologia/escalamientos.md`. Desde el 2026-11-30 la daily agrega, fuera de las cuatro líneas, un bloque *Responsabilidades del Senior* (revisiones de nivel B por atender, frentes de Senior, reunión semanal y SLA (el muestreo es del Coordinador y no va en el bloque)). Desde el 2026-12-01 la línea *Avances* y un bloque aparte incluyen los **cambios de etapa** de los productos de los analistas (comparando con la foto `metodologia/daily_instantanea.json`, porque ClickUp no da el historial de estados) y los **comentarios nuevos**. Cada daily además arrastra lo abierto de la anterior (bloque *Continuidad*: sigue igual, resuelto o nuevo), leyendo `planes/dailys/`.
- `revision-tecnica-nivel-b`: revisión técnica (nivel B) de productos y vistas con checklist (estructura y tipos, lógica SQL, vista contra origen, operación, documentación); comentarios que orientan, sin reescribir; clasifica antes si es nivel A o C. Checklist de partida: se ajusta tras la sesión de arranque con el Coordinador; verificaciones automáticas de los junior por inventariar.
- `muestreo-calibracion`: regla de selección del muestreo del Coordinador (1 de cada 2, luego 1 de cada 5), registro de coincidencias y recomendación de cambio de tasa o etapa; registro en `metodologia/muestreo.md`. Umbrales propuestos, por verificar con el Coordinador.
- `onboarding-nuevo-integrante`: plan de onboarding con cuatro módulos definidos por el usuario (cultura UC y políticas, cómo abordar las tareas, cuándo escalar al Senior, metodología), primeras tareas de nivel C y preguntas de comprobación. Criterios de escalamiento analista→Senior confirmados por el usuario (2026-11-26, también en `metodologia/estandares.md`); accesos y documentos de políticas vigentes por definir.
- Registro interno de escalamientos: `metodologia/escalamientos.md` (ver arriba).
- **Todas las skills de uso repetido** (`contraste-tablas`, `qa-producto-gold`, `documentar-producto-uc`, `redactar-commit-paso-prod`, `registro-decision-tecnica`, `resumen-daily`, `revision-tecnica-nivel-b`, `muestreo-calibracion`, `onboarding-nuevo-integrante`) tienen un `LECCIONES.md`: se lee antes de empezar y las lecciones nuevas se proponen al terminar; se guardan solo con OK del usuario, solo verificadas y sin datos personales.
- Por crear: `pipeline-ciencia-de-datos` (reuniones de arranque → pipeline + registro de decisiones).

- **PCD en VDP (19-nov):** 36 VDP `pcd.<tabla> - VDP` en `/Workspace/Productos_de_datos/PCD`, creados desde `Gold: pcd.*` con `herramientas/convertir_gold_a_vdp.py` (ver P-30). **`pcd.fact_decreto` ya pasó a producción (merge hecho)**; faltan los otros 35, sin ejecutar ni `job.json`.

## Estilo de trabajo conmigo
- Plan breve antes de cambios grandes. Pregunta si falta un dato que cambia el resultado.
- Entrega SQL listo para correr y revisable; no ejecutes sin mi OK.
- Cuando algo es una suposición, márcala como "verificar".
- Para tareas repetidas (documentar, QA, paso a PROD) usa o propone una skill en vez de improvisar.
