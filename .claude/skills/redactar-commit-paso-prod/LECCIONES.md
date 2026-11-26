# Lecciones de redactar-commit-paso-prod

Qué se aprendió al preparar pasos a producción en este proyecto. **Léelo antes de reunir la información del commit.**

## Cómo se mantiene
- Al terminar un pedido de paso a prod, propón al usuario las lecciones nuevas (una frase de regla, el motivo con su evidencia y la fecha). **No las guardes sin su OK.**
- Solo entran lecciones **verificadas** (con un conteo, una consulta o un archivo que las respalde). Nada que sea una sospecha.
- Sin datos personales: ni RUT, ni nombres, ni correos, ni filas. Solo conteos y nombres de objetos.
- Si una lección deja de ser cierta, se corrige o se borra, no se deja convivir con la nueva. Revisión general cada cierto tiempo (skill `consolidate-memory`).

## Lecciones

### 1. El despliegue a prod importa solo el notebook y cambia `_dev` por `_prod`
El CI importa el `.designer.ipynb`, reemplaza `_dev` por `_prod` con `sed` y verifica que no quede ningún `_dev`. El Job corre como `git.pcd`. No dejes cadenas `_dev` fuera de las que se convierten, y no asumas que un archivo extra del repo (un `.py`, un SQL) llega a prod. *(Fuente: README y CI de `designer_data`, leídos el 2026-11-24)*

### 2. Entrega el VDP correcto y su `job.json`, sin copias con fecha
En `pcd.fact_decreto` el job debía apuntar a `pcd.fact_decreto - VDP.designer.ipynb`; la copia con fecha en el nombre no debía subirse. Verifica con `workspace list` que están exactamente los dos archivos esperados. *(2026-11-19, P-30)*

### 3. Iguala los tipos con prod antes de pedir, y muestra el esquema
Para `pcd.fact_decreto` se agregó `CAST(... AS STRING)` a dos ids para igualar el tipo de prod, y se comprobó que el esquema quedaba idéntico al de `gold_prod` (16 columnas). Incluye esa comparación en la sección de validaciones. *(2026-11-19, P-30)*

### 4. Las filas de dev y prod pueden diferir sin que haya error
Prod lee `silver_prod` y dev `silver_dev`: `pcd.fact_decreto` tuvo 92.901 filas en dev y 94.252 en prod. Dilo en el commit para que no lo lean como un fallo. *(2026-11-19, P-30)*

### 5. Los nombres en prod pueden cambiar sin aviso: relee prod el mismo día
El 12-11 el esquema `gold_prod.estudiantes` pasó a llamarse `estudiante` en el mismo lugar y rompió una vista con dashboard. Antes de redactar, consulta en `gold_prod` (solo lectura) qué esquemas y tablas existen hoy. *(2026-11-12, P-24)*

### 6. Si dos pedidos tocan el mismo objeto de prod, aclara el orden
El pedido de `programas_academicos` se solapó con el cambio de nombre del esquema en prod. Indica en el commit si el pedido debe salir antes o después de otro y qué pasa si falla. *(2026-11-12, P-24)*

### 7. No incluyas en un commit de prod un VDP con cambios sin firma
`funcionario.personas` ya existía en `gold_prod`; un VDP con el bloque de documentación habría aplicado una spec sin firma de Gobierno. Si el producto existe en prod, verifica qué cambia y qué falta de aprobación antes de pedir el paso. *(2026-11-23, consejo)*

### 8. Cuando adjuntes casos a Ingeniería, envía solo los ids
Los listados con RUT, nombre y correo son datos personales. Para pedir revisión de casos, manda únicamente los identificadores (como el número de solicitud) y el motivo, y comparte lo demás por un canal seguro. *(2026-11-25, decretos)*

## Propuestas pendientes de OK
_(ninguna)_
