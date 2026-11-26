---
name: contraste-tablas
description: Compara dos tablas de Databricks (por ejemplo una tabla nueva de gold_dev.estudiante contra su legado en gold_dev.estudiantes o gold_prod.estudiantes) por clave completa y entrega solo conteos de diferencias. Úsala cuando haya que validar una migración, un rebuild de un producto Gold o una reconciliación entre dev y prod, o cuando el usuario diga "contrasta", "compara estas tablas" o "faltan filas".
---

# Contraste de tablas (solo conteos)

Valida que una tabla nueva calza con su referencia. **Nunca traigas filas al chat**: solo conteos y agregados
(CLAUDE.md, reglas de oro). Solo `SELECT`. Lectura de `gold_prod` permitida; otros `_prod`, preguntar primero.

## Lecciones (leer antes y proponer después)
- **Antes del paso 1:** lee [`LECCIONES.md`](LECCIONES.md); recoge errores que ya cometimos con estos contrastes.
- **Al terminar:** si aprendiste algo nuevo y verificable, propónselo al usuario (regla, motivo con evidencia, fecha) y guárdalo
  **solo con su OK**. Sin datos personales. Detalle de las reglas en el propio archivo.

## Pasos
1. **Identifica el par** (nueva, referencia). Usa el mapeo de `planes/normalizacion_estudiante.md` para los nombres
   (`persona→personas`, `estado_academico→estados_academicos`, `grados_y_titulos→graduaciones`, etc.).
   Prefiere como referencia el legado de **prod** (se actualiza a diario); el legado de dev puede estar desactualizado
   o duplicado (ver P-09 en `planes/pendientes_e_incongruencias.md`).
2. **Corre el script** (usa el CLI nuevo con `-p DEFAULT` y el warehouse del CLAUDE.md; si está detenido, avisa):
   ```bash
   python -I .claude/skills/contraste-tablas/contraste.py <nueva> <referencia> [--por periodo_academico] \
          [--excluir col1,col2] [--mapear rut_estudiante=rut,...]
   ```
   - Compara las columnas comunes casteadas a texto (tolera INT/LONG/STRING) y excluye las de auditoría de carga.
   - `--mapear` empareja columnas renombradas (norma `rut_<dominio>`: `rut_estudiante=rut`, `dv_estudiante=dv`).
   - `--por` reparte por una columna (típicamente `periodo_academico`) lo que falta y lo que sobra.
3. **Interpreta** con esta guía:
   - `solo_referencia` alto y repartido en todas las épocas → un filtro o `JOIN` del VDP descarta filas (no es frescura).
   - Diferencias concentradas en periodos recientes o futuros → desfase de fecha de carga; repetir el mismo día.
   - `distintas < filas` en un lado → duplicados en esa tabla.
   - `solo_nueva` pequeño → registros nuevos; `solo_nueva` grande → revisar duplicados o cambios de lógica.
4. **Si hay desvío, busca la causa con agregados**: perfila las filas que faltan (nulos por columna, distribución por
   programa o periodo, existencia de su clave en las tablas de las que depende) y descarta hipótesis una a una.
   Lee el nodo SQL del VDP en `contexto/<carpeta>/<producto>.yaml.md` para ver qué `JOIN`/`WHERE` aplican.
   Cuidado: no cruces columnas con el mismo nombre pero distinto significado (p. ej. `plan_estudio` en
   `estados_academicos` es un número de secuencia, en `transferencias_externas` es `plan-secuencia`).
5. **Registra** el resultado en `planes/pendientes_e_incongruencias.md` (ítem `P-xx`, estado y siguiente paso).
   No crees archivos nuevos para pendientes.

## Salida esperada
Tabla breve: filas y distintas de cada lado, solo-referencia, solo-nueva, y una lectura en una línea
(ok / explicado por frescura / requiere revisión) con el `P-xx` correspondiente.

## Simular un VDP con otro origen (sin escribir nada)
Cuando pregunten "¿qué pasa con los NULL o con los datos si cambiamos el origen de `silver_dev` a `silver_prod`?":
```bash
python -I .claude/skills/contraste-tablas/simular_origen.py "contexto/<carpeta>/<VDP>.yaml.md" --reemplazar silver_dev=silver_prod        --actual gold_dev.<esquema>.<tabla> --referencia gold_prod.<esquema>.<tabla> --nulos col1,col2
```
- Ejecuta la consulta del nodo SQL del VDP como `SELECT` (fuentes como CTE) con el origen actual y con el nuevo; no escribe.
- Entrega NULL por columna, textos vacíos y con espacios en los bordes, y diferencias por clave (variante nueva vs actual y vs
  la referencia). La fidelidad (variante actual vs `--actual`) debe dar 0 y 0; si no, la simulación no es confiable.
- Leer `silver_prod` (o cualquier `_prod` que no sea `gold_prod`) requiere OK del usuario; solo agregados.
- No medir espacios con expresiones regulares (`\s` se degrada a `s` en los escapes): usar `trim`/`char()`, como la herramienta.
- Soporta VDP `source` → `sql` (en cadena) → `output`; los nodos de otro tipo no se simulan. Verificado con `Programas Académicos`.
