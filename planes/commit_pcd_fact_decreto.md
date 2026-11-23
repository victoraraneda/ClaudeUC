# Paso a producción: `pcd.fact_decreto` (VDP) — commit y solicitud a Ingeniería

Estado: **borrador (2026-11-19). No se ha hecho push. El VDP se ejecutó en dev el 2026-11-19 (ver Validaciones).** Archivos ya dejados en la carpeta GOLD del repo
(rama `dev`, sin commit): `/Workspace/Users/victor.araneda@uc.cl/designer_data/src/Notebook Designer/GOLD/`
`pcd.fact_decreto - VDP.designer.ipynb` y `pcd.fact_decreto - VDP.job.json` (copia local: scratchpad `pcd/entrega_fact_decreto/`).

## Mensaje de commit

```
migrate(pcd): fact_decreto — pasa de notebook Gold (framework YAML/Scala) a VDP y usa fecha_actualizacion_silver

Producto
- Tabla destino: gold_dev.pcd.fact_decreto  (prod: gold_prod.pcd.fact_decreto)
- Archivos: pcd.fact_decreto - VDP.designer.ipynb, pcd.fact_decreto - VDP.job.json
- Origen: notebook "Gold: pcd.fact_decreto" (/Workspace/Migración/Gold)
- Tarea ClickUp: https://app.clickup.com/t/1k59w4vcqmq  ("Decreto de académico no llega actualizado a pcd.fact_decreto",
  lista Soporte y Mantenciones, estado intake) [verificar que es la tarea correcta para este paso]

Fuentes
- silver_dev.decretos.decrees_requests   (en prod: silver_prod.decretos.decrees_requests; verificar el cambio de ambiente
  como en los demás VDP del repo)

Cambios
- Conversión a VDP: nodos source (decrees_requests) -> sql -> output; escritura overwrite sobre pcd.fact_decreto.
- La lógica SQL no cambia, salvo la columna de control de versión: last_updated -> fecha_actualizacion_silver (las tablas
  Silver ya no tienen last_updated; con el SQL anterior la consulta falla por columna no resuelta).
- Mismas 16 columnas, mismos nombres, orden y tipos que gold_prod.pcd.fact_decreto (verificado contra information_schema).
  id_estado_solicitud_decreto e id_tipo_decreto llevan CAST(... AS STRING) para conservar el tipo de prod (sin el CAST, en un notebook
  con ANSI salían BIGINT porque el SQL hace COALESCE(codigo_..., -1) sobre columnas Silver STRING). Mismos valores que antes.
- Job semanal: martes 06:21 America/Santiago, aviso por correo en caso de falla (patrón de los demás jobs del repo; ajustar si
  Ingeniería usa otra frecuencia).
- No se replican los metadatos del pipeline antiguo (dueño, linaje a metadata_*.bind_lineage, jar de configuración).

Validaciones
- SQL del VDP compila sobre silver_dev. **Ejecutado en dev** (runs 725872527698176 y, con el CAST a STRING, 195275663564258; serverless, éxito): gold_dev.pcd.fact_decreto v84 -> v85 -> v86.
- Resultado idéntico a la versión previa de dev (también tras el CAST, comparando como texto): 92.901 filas, 17.747 RUT distintos, misma huella de contenido de todas las columnas, EXCEPT 0 y 0;
  sin NULL en rut ni en numero_solicitud (33 numero_solicitud repetidos, como en la versión previa).
- QA formal (skill qa-producto-gold): no realizado (verificar si se requiere antes del paso).
- Contraste contra prod: por hacer tras la primera ejecución en prod (la tabla de prod es de abril y puede tener otro número de filas).
- El VDP aún no se ha ejecutado en prod.

Impacto y dependencias
- La tabla de prod fue modificada por última vez el 2026-04-28: no se está actualizando (origen del reporte de la tarea).
  La primera ejecución del job la reemplazará por completo (CREATE OR REPLACE): el número de filas puede cambiar.
- Consumidores conocidos en dev (linaje, 90 días): gold_dev.views.cubo_decreto_ciencias_2030, cubo_contrato_ciencias_2030,
  cubo_spinoffs_ciencias_2030, cubo_academico_cddoc. Mismas columnas y tipos que prod: no se esperan roturas.
- Rollback: Delta time travel / RESTORE sobre gold_prod.pcd.fact_decreto (ventana de unos 7 días) o volver al notebook anterior.

Pendientes conocidos
- ninguno propio del producto (el tipo de los 2 ids se resolvió con CAST a STRING).
- Resto de los 35 VDP de pcd (carpeta /Workspace/Productos_de_datos/PCD): no forman parte de este paso (P-30).
```

## Mensaje corto para Ingeniería

> Hola. Solicito paso a producción de `pcd.fact_decreto` como VDP. Dejé el notebook y su job en la rama `dev` de `designer_data`
> (carpeta GOLD): `pcd.fact_decreto - VDP.designer.ipynb` y `pcd.fact_decreto - VDP.job.json` (semanal, martes 06:21).
> La tabla de prod no se actualiza desde el 2026-04-28; el VDP usa `fecha_actualizacion_silver` en vez de `last_updated` (ya no
> existe en Silver). Mismo esquema que la tabla actual (16 columnas, mismos tipos). Es solo esta tabla; las demás de `pcd` irán
> después. Detalle en el commit. Gracias.

## Checklist (lo hace Ingeniería)
- [ ] Confirmar el cambio de ambiente (silver_prod / gold_prod) del VDP, igual que en los demás VDP del repo.
- [ ] Crear el job desde el `.job.json` (ajustar frecuencia/notificaciones si corresponde).
- [ ] Primera ejecución y contraste de filas contra la tabla anterior (guardar la versión Delta previa).
- [ ] Avisar a los dueños de los cubos `ciencias_2030` y `cddoc` si cambia el número de filas.
