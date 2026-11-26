---
name: redactar-commit-paso-prod
description: Redacta el mensaje de commit detallado y la solicitud de paso a producción para el equipo de Ingeniería cuando un producto de datos Gold (VDP) queda listo en la rama dev de designer_data. Úsala cuando el usuario diga "pedir paso a prod", "redacta el commit", "entrega a Ingeniería" o termine el QA de un producto. No hace push ni modifica ramas.
---

# Commit y solicitud de paso a producción

Ingeniería hace el push y el paso a PROD. Tu trabajo es que reciban **el mayor detalle posible**.
**Nunca hagas push, merge ni cambies de rama**; solo redacta el texto y deja listo el checklist.

## Lecciones (leer antes y proponer después)
- **Antes de reunir la información:** lee [`LECCIONES.md`](LECCIONES.md); recoge errores que ya cometimos en pedidos de paso a prod.
- **Al terminar:** si aprendiste algo nuevo y verificable, propónselo al usuario (regla, motivo con evidencia, fecha) y guárdalo
  **solo con su OK**. Sin datos personales. Detalle de las reglas en el propio archivo.

## Qué reunir (pregunta solo lo que no puedas leer tú)
1. **Producto**: tabla destino `gold_dev.<esquema>.<tabla>` y archivos entregados en
   `/Workspace/Users/victor.araneda@uc.cl/designer_data/src/Notebook Designer/GOLD` (rama `dev`):
   `<nombre> - VDP.designer.ipynb` y `<nombre> - VDP.job.json`. Verifica con
   `databricks workspace list` (`-p DEFAULT`) que ambos existen.
2. **Tarea ClickUp** del producto (lista *Productos base* `901414418086`): enlace, estado y spec. Léela con las
   herramientas de ClickUp; no la modifiques.
3. **Fuentes**: tablas de entrada (lee la cabecera YAML de los nodos `source` del notebook).
4. **Cambios**: qué se agrega, cambia o elimina respecto de la versión anterior (columnas, filtros, `JOIN`, tipos,
   renombres). Si es una migración, cita el mapeo de `planes/normalizacion_estudiante.md`.
5. **Validaciones**: resultado del QA (score y hallazgos abiertos, ver skill `qa-producto-gold`), contrastes contra
   el legado (skill `contraste-tablas`) y los `P-xx` abiertos que afecten al producto.
6. **Dependencias e impacto**: consumidores conocidos (vistas `.sql`, jobs, dashboards) y qué les afecta
   (cambio de nombre o tipo de columna). Usa `planes/consumidores_sensibles_estudiantes.md` si aplica.
7. **Orden y riesgos**: si debe salir antes o después de otro producto, y qué hacer si falla (rollback).

## Formato del commit
```
<tipo>(<dominio>): <producto> — <resumen en una línea>

Producto
- Tabla destino: gold_dev.<esquema>.<tabla>  (prod: gold_prod.<esquema>.<tabla>)
- Archivos: <nombre> - VDP.designer.ipynb, <nombre> - VDP.job.json
- Tarea ClickUp: <enlace>

Fuentes
- <tabla 1>, <tabla 2>, ...

Cambios
- <cambio 1>
- <cambio 2>

Validaciones
- QA: <score y hallazgos abiertos>
- Contraste vs <referencia>: <conteos resumidos>

Impacto y dependencias
- <consumidores afectados / ninguno conocido>

Pendientes conocidos
- <P-xx y descripción breve, o "ninguno">
```
`<tipo>`: `feat` producto nuevo, `fix` corrección, `refactor` cambio de lógica sin cambiar el resultado,
`migrate` cambio de esquema o de nombres. (Formato propuesto: confirmar con Ingeniería si tienen otro estándar.)

## Entrega
- Muestra el commit y un mensaje corto para Ingeniería (qué pedir, para cuándo, riesgos) y espera el OK del usuario.
- No incluyas datos personales ni filas; solo conteos y nombres de objetos.
- Si falta algo para completar un bloque, márcalo como "verificar" en vez de inventarlo.
