# Solicitud de paso a PROD · `estudiante.programas_academicos` (BORRADOR, no enviado)

Redactado el 2026-11-12 con la skill `redactar-commit-paso-prod`. **No se hizo push, merge ni cambio de rama.** Los datos salen de P-21 y
P-22 (`planes/pendientes_e_incongruencias.md`) y de lecturas del 2026-11-12. Lo marcado **(verificar)** no se pudo comprobar.

## 1. Mensaje de commit

```
migrate(estudiante): programas_academicos — pasa de gold.estudiantes a gold.estudiante como VDP, con las mismas columnas

Producto
- Tabla destino: gold_dev.estudiante.programas_academicos  (prod: gold_prod.estudiante.programas_academicos)
- Archivos: Programas Academicos - VDP.designer.ipynb, Programas Academicos - VDP.job.json  (verificar: el .job.json aún no existe;
  hoy el VDP está solo en /Workspace/Productos_de_datos/Build)
- Tarea ClickUp: https://app.clickup.com/t/86bb5jyqu  (lista Intake y Priorización, estado intake, sin descripción ni spec; verificar si
  hay otra tarea definitiva en Productos base)

Fuentes
- silver_dev.saturn.smrprle, silver_dev.baninst1.govsdav, silver_dev.saturn.stvlevl, silver_dev.saturn.stvcoll, silver_dev.saturn.stvdegc
  (en PROD deben leerse las mismas tablas de silver_prod)

Cambios
- Producto nuevo en el esquema gold `estudiante` (norma: esquema en singular, tabla en plural). Reemplaza en la práctica a
  gold.estudiantes.programas_academicos (legado), que no se modifica ni se retira en este paso.
- Mismas 11 columnas de negocio y mismos tipos que el legado (id_programa_academico INT, programa_academico, cantidad_semestres INT,
  id_nivel_academico, nivel_academico, id_unidad_academica INT, unidad_academica, id_grado_academico INT, grado_academico, id_carrera,
  carrera) más fecha_ultima_ejecucion. Sin columnas de RUT.
- Lógica: toma el último registro (por last_updated) de smrprle, stvlevl, stvcoll y stvdegc, y de govsdav los atributos DURACION,
  NOM_PROGRAMA y la carrera (STVDRES_CODE -> NOM_CARRERA) con LEFT JOIN; SELECT DISTINCT. Salida con write_mode overwrite.
- nivel_academico viene con tilde (Magíster, Postítulo); en el legado de PROD ya es así.

Validaciones
- QA: NO realizado, por decisión del usuario en esta ocasión (excepción). No existe QA gold_dev.estudiante.programas_academicos en
  /Productos_de_datos/QA Dev.
- Contraste vs gold_prod.estudiantes.programas_academicos: mismas columnas y tipos; 1.024 filas contra 1.035; 12 solo en prod y 1 solo en
  dev, explicado por el desfase de silver_dev (silver_prod tiene 11 programas más).
- Simulación del VDP leyendo silver_prod (solo SELECT): 1.035 programas; 0 NULL en carrera, id_carrera, programa, nivel, unidad y
  grado; 0 textos vacíos. Es el mismo resultado que la tabla de PROD, salvo el programa 146102 (NULL en la tabla de PROD, que está
  desactualizada).
- Vista estudiantes_vigentes_matematicas usando la tabla nueva (cruce por id_programa_academico, 1:1): PROD 252.993 filas contra 252.993,
  0 diferencias en ambos sentidos y 0 NULL; DEV 268.540 filas contra 268.540, con diferencias explicadas (tildes y 26 carrera NULL
  completadas). Mismas 41 columnas de salida, nombres y tipos.

Impacto y dependencias
- Aditivo en PROD: el legado gold_prod.estudiantes.programas_academicos sigue alimentando gold_prod.estudiantes.general a diario
  (121 ejecuciones en 120 días). Nada existente cambia.
- gold_prod.estudiante NO existe: hay que crear el esquema y sus permisos antes del primer despliegue.
- Consumidores de la tabla nueva: en dev, gold_dev.views.cubo_academico_eg ya la lee; y la vista estudiantes_vigentes_matematicas
  (versión propuesta en planes/estudiantes_vigentes_matematicas_con_programas.sql) pasará a usarla. No cambiar esa vista hasta que la
  tabla exista y esté validada en PROD.
- Sin dependencias de otras tablas de estudiante: lee solo silver. Puede desplegarse antes que el resto del esquema.

Pendientes conocidos
- Spec en ClickUp vacía (la tarea está en intake). QA y documentación en Unity Catalog (0 de 12 columnas con comentario, sin tags)
  quedan fuera de este pedido por decisión del usuario, solo por esta vez; son requisitos del Gate de Gobernanza (P-15, P-16, P-23) y
  se cerrarán después.
- Job: semanal, martes 06:00:14 (America/Santiago), aviso de falla a victor.araneda@uc.cl. Acceso (ver y ejecutar) para ignacio.marin, koportuso,
  patricio.alarcon y belen.zelada @uc.cl, a configurar por Ingeniería al crear el job.
```

## 2. Mensaje corto para Ingeniería
> Hola. Dejo para revisión el paso a PROD de **`estudiante.programas_academicos`** (VDP + job, rama `dev`). Es una tabla **nueva y aditiva**: el legado
> `estudiantes.programas_academicos` sigue funcionando y no se toca. Lee solo de silver (`smrprle`, `govsdav`, `stvlevl`, `stvcoll`, `stvdegc`) y no
> depende de otras tablas. Para desplegarla hace falta **crear el esquema `gold_prod.estudiante`** y sus permisos, y apuntar las fuentes a `silver_prod`.
> Probé el resultado leyendo `silver_prod`: 1.035 programas y 0 NULL en `carrera`. **Riesgo bajo; reversa:** borrar la tabla nueva (no hay consumidores en
> PROD todavía). **Este paso va sin QA ni documentación en Unity Catalog (excepción acordada solo por esta vez);** quedan pendientes para después.
> **Job:** semanal, martes 06:00 (America/Santiago), como los otros VDP de GOLD; aviso de falla a victor.araneda@uc.cl. **Permisos:** por favor dar acceso al job
> (ver y ejecutar manualmente, `CAN_MANAGE_RUN`) a estos analistas del equipo: ignacio.marin@uc.cl, koportuso@uc.cl, patricio.alarcon@uc.cl y
> belen.zelada@uc.cl (Belén Zelada Alzamora).

## 3. Checklist antes de enviar (nada de esto está hecho)
- [x] VDP copiado a `designer_data/src/Notebook Designer/GOLD` (2026-11-12): copia idéntica a la de `Build`. **Sin commit ni push** (quedan como cambios sin confirmar en tu Git folder).
- [x] `Programas Academicos - VDP.job.json` creado (copia en `planes/programas_academicos_job.json`): semanal, martes 06:00:14 America/Santiago; aviso de falla a victor.araneda@uc.cl. El `notebook_path` apunta a tu carpeta; Ingeniería lo reemplaza por su ruta de despliegue.
- [x] Permisos del job: lista definida por el usuario (Ignacio Marín, Koportuso/Karina Oportus, Patricio Alarcón y Belén Zelada), incluida en el mensaje a Ingeniería. El job aún no existe; lo crea el despliegue, que debe aplicar los permisos. **Nivel `CAN_MANAGE_RUN` propuesto por mí: confirmar.**
- [x] Confirmado por el usuario (2026-11-12): la persona es Belén Zelada Alzamora (belen.zelada@uc.cl).
- [x] QA y documentación UC: **fuera de este pedido por decisión del usuario (2026-11-12, solo esta vez)**. Quedan pendientes para después.
- [ ] Avisar a Ingeniería/Gobierno de que el pedido va sin QA ni documentación, por si el Gate los exige antes de PROD.
- [ ] Ingeniería: crear `gold_prod.estudiante` y permisos; apuntar el job a `silver_prod`.
