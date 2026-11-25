# Borrador de tareas para ClickUp (2026-11-25) — no creadas

Todas quedarían asignadas a Víctor, sin fecha ni prioridad. Estados según cada lista:
Productos base (`complete`, `backlog`), Vistas (`entregada`, `backlog`), Políticas y Estándares y Calidad de Datos (`completada`, `en validación`, `en ejecución`, `backlog`).

## Productos base (901414418086)

**1. Renombrar rut y dv de gold_dev.estudiante con el sufijo del dominio** · `complete`
Se aplicó la norma del RUT en las tablas de gold_dev.estudiante: rut_estudiante y dv_estudiante, y rut_docente en secciones porque ahí la persona es el docente. Se hizo en tandas el 16-11 (planes_estudios, graduaciones, notas, estudiantes_en_intercambio, secciones, estados_academicos, planes_periodicos, transferencias externas e internas y secciones_registradas). En cada una se volvió a ejecutar el VDP, se revisó en information_schema que no quedara ninguna columna rut o dv antigua y se comparó el contenido con la versión anterior. En Planes Periodicos además se alineó la columna plan_estudio, que el notebook leía como id_plan_estudios.

**2. Renombrar rut y dv de master_data y general a rut_estudiante y dv_estudiante** · `backlog`
Las dos tablas se renombraron el 16-11 y se devolvieron a rut y dv a pedido, porque la vista estudiantes_vigentes_matematicas de sqlassets las lee con el nombre antiguo. Falta volver a renombrarlas y después aplicar el parche de esa vista, que ya está preparado.

**3. Corregir el cruce con cursos en estudiante.transferencias_externas** · `complete`
El JOIN con cursos perdía los ceros a la izquierda de numero_curso y quedaban fuera 62.426 filas (24 %). Se cambió el cruce a TRY_CAST(numero_curso AS INT) y se volvió a ejecutar en dev: 255.253 filas, 787 de diferencia con prod. Los id_curso duplicados se dejan igual que en el legado.

**4. Repuntar estudiante.general al esquema nuevo** · `complete`
El VDP leía las 10 tablas del esquema antiguo gold_dev.estudiantes. Ahora lee gold_dev.estudiante.* con los nombres normalizados (personas, estados_academicos) y se ajustaron 13 consultas por los cambios de columnas. Re-ejecutado: 11.796.576 filas y 291.015 RUT, igual que antes. El (Clone) Cursos Dictados UC se deja como está.

**5. Pasar estudiante.programas_academicos a producción** · `complete`
Se contrastó con gold_prod.estudiantes.programas_academicos (1.024 filas contra 1.035; 12 programas solo en prod y 1 solo en la nueva) y se probó el cambio de origen a silver_prod con una simulación que no escribe. El paso lo hizo Ingeniería. El 19-11 se verificó en gold_prod que el programa 146102 ya tiene carrera.

**6. Completar columnas de estudiante.personas y estados_academicos respecto del esquema anterior** · `backlog`
En personas faltan dirección y nacionalidad, que deben mantenerse, y apellidos. En estados_academicos falta periodo_academico_sorlfos. Hay que decidir de dónde salen y agregarlas.

**7. Unificar los cursos con dos códigos en estudiante.cursos** · `backlog`
El mismo curso aparece con y sin cero de relleno. Hay que dejar una sola forma y ver cómo afecta a transferencias_externas, que cruza por ese campo.

**8. Convertir a VDP los notebooks Gold de pcd** · `complete`
Se convirtieron 36 notebooks Gold: pcd.* a VDP en /Productos_de_datos/PCD, con una herramienta que arma los nodos source, sql y output (overwrite a gold_dev.pcd.<tabla>). Los 36 compilan. Dos lecturas de silver_prod pasaron a silver_dev y en fact_grado_academico se quitó un nodo, porque su tabla solo aparecía en comentarios. Solo se ha ejecutado fact_decreto.

**9. Pasar pcd.fact_decreto a producción** · `complete`
Se creó el VDP con su job semanal (martes 06:21) y se ejecutó en dev. Los ids id_estado_solicitud_decreto e id_tipo_decreto pasaron a STRING para igualar el tipo de prod, y quedó con 16 columnas, igual que gold_prod. Ingeniería lo pasó a producción y se hizo el merge el 19-11.

**10. Pasar a producción los 35 VDP restantes de pcd** · `backlog`
Falta ejecutarlos en dev, contrastarlos con prod y pedir el paso. Son 27 que leen solo Silver, 6 que dependen de tablas pcd del primer grupo y 2 del segundo nivel. Varias tablas de gold_dev.pcd están desfasadas respecto de su VDP. Cada paso lleva su commit y su job.json.

## Vistas (901414357696)

**11. Actualizar la vista estudiantes_vigentes_matematicas al esquema estudiante** · `entregada`
La vista lee de gold_dev.estudiante en vez del legado y toma las columnas de programa de programas_academicos, cruzada por id_programa_academico (1:1, no duplica filas). La salida no cambia: 41 columnas con los mismos nombres, orden y tipos. Ya está en producción (informado el 19-11).

**12. Revisar el efecto de los renombres de estudiante en vistas y consumidores de dev** · `backlog`
Quedó para el final. Hay que ver qué vistas de gold_dev.views y qué jobs leen rut o dv de las tablas renombradas y dejar la lista de cambios.

## Políticas y Estándares (901414357385)

**13. Documentar en Unity Catalog estaciones_regionales y secretos_comerciales (dev)** · `completada`
Se aplicaron los comentarios y tags de la tabla y de las columnas a partir de la ficha de cada tarea: estaciones_regionales (tabla y 14 columnas) y secretos_comerciales (tabla y 11 columnas), con tags en snake_case y responsable_tecnico como correo. Se verificó que repetir el script no genera cambios.

**14. Crear el registro de documentación de Unity Catalog en gobernanza** · `completada`
Se crearon gold_dev.gobernanza.productos y gold_dev.gobernanza.columnas, con una fila por producto y por columna, y los notebooks para cargar el registro y aplicarlo en dev. Probado con los dos productos: repetir la carga no inserta filas y la aplicación no genera sentencias.

**15. Documentar la tabla dentro del propio VDP** · `en validación`
El último nodo del VDP crea la tabla y la documenta en la misma ejecución, leyendo la ficha de la tarea de ClickUp. Está en dev en estaciones_regionales y funcionario.personas (versión 1.5). No baja una clasificación de sensibilidad por una edición de la tarea, guarda el valor anterior para poder revertir y registra cada ejecución en documentacion_avisos_v2. Hay 16 pruebas de casos de falla. Producción no se toca hasta cerrar la tarea de condiciones.

**16. Proponer a Ingeniería un módulo común para el código de documentación** · `en ejecución`
Hoy ese código va copiado en cada VDP. Se redactó una propuesta (un Volume por ambiente publicado por el CI, con versión fija por directorio), con las solicitudes y un plan por fases. Falta enviarla y que Ingeniería haga la Fase 0, una prueba de import en dev.

**17. Cerrar las condiciones para llevar la documentación en VDP a producción** · `backlog`
Faltan la firma de Gobierno de la ficha aprobada de cada producto, una cuenta de servicio de ClickUp (hoy se usa un token personal temporal que hay que cerrar), la tabla de avisos de prod con permisos y la retención (se propone 400 días).

**18. Definir el tag subdominio y los vocabularios de tags** · `backlog`
Falta que Gobierno defina subdominio y deje los vocabularios de sensibilidad y clasificación como tags gobernados. Mientras tanto el bloque avisa que falta subdominio.

## Calidad de Datos (901414357409)

**19. Auditar bronze y silver y definir las reglas de carga a Silver** · `completada`
Se midieron 76 tablas de Airtable y 418 entre bronze_dev y silver_dev (buk, decretos, saturn, general, portafolio, cddoc_plataforma, uc_banner y banner_uc). Con eso se redactó el documento de reglas de carga: espacios, saltos de línea, caracteres raros y emojis, NULL en vez de vacío, RUT y códigos, con una lista de 82 columnas de código y el tratamiento de cada una.

**20. Medir el efecto de las reglas de carga a Silver en los VDP** · `completada`
Se revisaron 40 VDP y 111 tablas silver. La regla del RUT, si deja solo rut y dv sin la columna combinada, rompe en silencio 15 VDP que sacan el dv con SPLIT; se propuso publicar rut y dv sin quitar la combinada. La regla de códigos como STRING necesitó un umbral de 0,01 % y una lista explícita, porque por ejemplo pidm tiene 10 valores no numéricos entre 515.663.

**21. Acordar con Ingeniería cómo se aplican las reglas de carga en Silver** · `backlog`
Falta acordar la transición de la regla del RUT y confirmar las columnas de código. Tres VDP necesitan ajustar su salida (Planes de Estudios, Transferencias Externas y Estudiantes_Personas) y hay que avisar los cambios de valores en Notas y master_data.

## Dudas antes de crear
- Savia y los audios de aves (Ciencia de Datos / Proyectos): no hay nada de eso en esta carpeta ni en la bitácora, así que no armé tareas. Si lo trabajaste en otra sesión, dime qué hay que registrar.
- Skills del proyecto (contraste de tablas, QA, commit de paso a prod, documentar en UC, auditoría multiagente) y la herramienta de PDF: no calzan en ninguna de las listas que indicaste. ¿Las registro en Mejora Continua o las dejo fuera?
