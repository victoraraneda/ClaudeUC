# Reglas de carga — esquemas `airtable` y `airtable_vri` (bronze_dev → silver_dev)

Borrador para Ingeniería. Base: auditoría de solo lectura del 2026-11-11 (76 tablas, 2.704 columnas de texto;
718 con al menos un problema). Detalle en `matriz_hallazgos.csv` y `resumen_tablas.csv`.
Todo lo marcado **(verificar)** es una suposición o decisión pendiente.

## 1. Qué se encontró (resumen)
- **Silver conserva solo 344 de las 2.354 columnas de texto de bronze (15%)**; el resto se descarta. Por eso 634 columnas
  con problemas figuran "solo en bronze": no están limpias, están ausentes en silver.
- En las 327 columnas comunes, silver solo corrige parte de los espacios al inicio/final (19 de 31 y 23 de 43). Saltos de línea,
  tabs, NBSP/ancho cero, caracteres de control, `U+FFFD`, comillas tipográficas y NFD pasan **intactos**; silver incluso
  introduce 12 columnas con valores tipo "null"/"N/A" que bronze no tenía.
- Mojibake real solo en bronze (`dinv_subinter_roles`, `dinv_subinter_consolidado`,
  `dtd_proyectos_investigadores_por_proyecto`) → problema de codificación en la ingesta.
- Nulos disfrazados ("N/A", "null", "-", vacío) y cadenas vacías en 21 y 10 tablas respectivamente.
- Silver es SCD2 (`__START_AT`/`__END_AT`): más filas que bronze y IDs repetidos son esperables.
- `auxiliar_email`: nombres en mayúsculas (`ID`, `RUT`, `EMAIL`) y `ID` que no es `rec…`.

## 2. Clasificación de columnas (determina qué regla aplica)
| Clase | Ejemplos | Criterio |
|---|---|---|
| Clave / identificador | `id`, `id_persona`, `id_proyecto`, `rut_*`, `folio_*` | `id`, `id_*`, `rut*`, `folio*` |
| Corta (nombre, título, categoría) | `nombre_completo`, `titulo_del_proyecto`, `programa` | texto de una línea |
| Larga (texto libre) | `resumen_*`, `abstract`, `descripcion`, `observaciones`, `palabras_clave` | texto multilínea |
| Enlace / adjunto | `link_*`, `documento_*`, `sharing_link`, `*_cartas`, `*_propuesta` | URL o JSON de adjuntos |

(verificar) La clasificación se hace por lista explícita de columnas, no por heurística; la matriz sirve de base.

## 3. Reglas

### R1 — Bronze: dato crudo, solo transporte
- No transformar contenido. Guardar tal cual llega, más `_source_type` y `_ingested_at`.
- Forzar lectura **UTF-8** en la ingesta (corrige el mojibake en origen; no corregirlo después).
- Si el conector entrega JSON/arrays, guardarlos como STRING sin tocar.

### R2 — Silver, todas las columnas de texto
Orden de aplicación:
1. Quitar caracteres de control (`U+0000–U+0008, U+000B, U+000C, U+000E–U+001F, U+007F`).
2. Reemplazar espacios Unicode (`U+00A0, U+200B–U+200D, U+2060, U+FEFF, U+2000–U+200A, U+202F, U+3000`) por espacio normal
   (los de ancho cero se eliminan).
3. Normalizar a **NFC** (corrige tildes descompuestas).
4. `TRIM` al inicio y al final.
5. `''` → `NULL`.
6. Valores nulos disfrazados → `NULL` (lista cerrada, ver R5).
7. Si queda `U+FFFD`: dejar el valor y marcar en la tabla de calidad; no inventar el carácter correcto.

### R3 — Silver, columnas cortas y claves
Además de R2: reemplazar `\r`, `\n` y `\t` por espacio y colapsar espacios múltiples a uno.
Claves y RUT: sin espacios internos; RUT en un formato único (**verificar**: con o sin puntos/guion).

### R4 — Silver, columnas largas
Además de R2: `\r\n` y `\r` → `\n`; tabulaciones → espacio; colapsar espacios dobles dentro de cada línea.
**Decisión confirmada (2026-11-11):** conservar `\n` y las comillas/guiones tipográficos, **siempre y cuando el salto
de línea no produzca saltos de línea dentro de la tabla** (una celda que se vea o exporte como varias filas).
Criterio operativo (verificar la interpretación con Ingeniería):
- **Se conserva `\n`** solo en columnas de texto largo explícitamente listadas (resúmenes, abstracts, descripciones,
  observaciones, metodología, objetivos, palabras clave, etc.), y solo si los consumidores las leen sin romper filas.
- **Se reemplaza `\n` por espacio** (R3) en cualquier otra columna: títulos, nombres, códigos, IDs, montos,
  correos, programas, modalidades. Auditoría: 136 de las 202 columnas con saltos de línea no son texto largo
  (ej. `titulo_proyecto_` 100% de las filas, `id_proyecto`, `codigo_proyecto`, `codigo_agencia`,
  `monto_subsidio_recibido_total`, `formato_correo`).
- Las comillas y guiones tipográficos se dejan tal cual en todo el texto largo; en claves y columnas cortas
  se normalizan a rectas (verificar si algún cubo hace joins por título).
- Exportes (CSV/Excel) y vistas/cubos que consuman columnas largas deben citar el campo o aplanar `\n` en la capa
  de entrega, no en silver. Verificar los cubos que leen estas tablas.

### R5 — Nulos disfrazados (lista cerrada, sin distinguir mayúsculas)
`n/a, na, null, none, nan, undefined, -, --, ., sin dato, sin datos, s/i, nd, n/d, #n/a`
(verificar con el negocio antes de aplicarla a columnas de nombres, donde "na" podría ser un dato real).

### R6 — Enlaces y adjuntos
Solo `TRIM`. No aplicar NFC ni limpieza de espacios internos (rompen URLs y nombres de archivo).
Excluir estas columnas de los checks `qmark` y `nfd` (falsos positivos).

### R7 — Estructura y nombres
- Nombres de columna en `snake_case` minúscula (`ID/RUT/EMAIL` → `id/rut/email`).
- Mantener `__START_AT/__END_AT` (SCD2); las comparaciones bronze vs silver se hacen sobre `__END_AT IS NULL`.
- Las tablas de resultado de MERGE (`airtable.proyectos`, `dinv__subnac__gestion_roles`, `dtd__licencias_organizaciones`)
  no deben vivir como tablas de datos (verificar con Ingeniería qué son).
- Validar formato `rec[A-Za-z0-9]{14}` en IDs de Airtable; `auxiliar_email.ID` queda fuera (no es ID de Airtable).

### R8 — Validación posterior a la carga
Un job que, por tabla y columna de texto, cuente filas que incumplen R2–R6 **en silver** y falle (o alerte) si > 0.
Los checks y el script de la auditoría (`prof.py`) sirven como base.

## 4. Plantilla SQL para silver (revisable, no ejecutada)
```sql
-- Limpieza base R2 aplicada a una columna `c` (texto genérico)
NULLIF(
  TRIM(
    normalize(                                   -- NFC (verificar disponibilidad en el runtime; si no, hacerlo en Python)
      regexp_replace(
        regexp_replace(c, r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F\x{200B}-\x{200D}\x{2060}\x{FEFF}]', ''),
        r'[\x{00A0}\x{2000}-\x{200A}\x{202F}\x{3000}]', ' ')
    )
  ), '') AS c_limpio

-- Columna corta (R3): sumar
regexp_replace(c_limpio, r'\s+', ' ')

-- Columna larga (R4): sumar
regexp_replace(regexp_replace(regexp_replace(c_limpio, r'\r\n?', '\n'), r'\t', ' '), r'[ ]{2,}', ' ')

-- Nulo disfrazado (R5)
CASE WHEN lower(c_limpio) IN ('n/a','na','null','none','nan','undefined','-','--','.','sin dato','sin datos','s/i','nd','n/d','#n/a')
     THEN NULL ELSE c_limpio END
```
Nota: `normalize()` no existe en Spark SQL estándar (**verificar**); NFC probablemente deba hacerse con una UDF de Python
(`unicodedata.normalize('NFC', s)`).

## 5. Reglas adicionales (checks D, E y F)

### R9 — RUT
- 74 columnas de RUT con datos; **19 mezclan formatos** (con guion, con puntos, sin guion, `k` minúscula). Casos grandes:
  `dac_concursos_postulaciones.rut_er` (1.322 con puntos, 286 sin guion, 536 con `k`), `rut_c_1`, `dinv_subinter_consolidado.rut_ir`
  (696 sin guion), `dtd_proyectos_postulaciones.rut_director_alterno` (solo 4.170 de 48.202 con formato estándar).
- Regla: **alinear con la convención de gold**: `rut` solo con dígitos (7-8, sin puntos ni guion ni dígito verificador) y `dv` en
  columna aparte (`K` mayúscula). Así lo usan 19 de las 20 tablas gold revisadas (`gold_dev.academico.*`); la excepción es
  `academico.patente`, con 2.218 de 2.220 RUT como `NNNNNNNN-D`, que hay que corregir porque los cubos cruzan por `rut`.
  Validar dígito verificador (módulo 11) y marcar los inválidos sin descartarlos. Columnas con más de un RUT (separador o espacio) se separan o se marcan (verificar:
  `pa_rut_from_roles` en silver tiene 10.835 de 16.468 filas con separador).
- Usar `rut_estandar` como fuente cuando exista (ya viene casi limpio).

### R10 — Correos
- 70 columnas con datos; solo 22 cumplen formato en ≥90% de sus filas. Hallazgos: mayúsculas (`email` en `dac_concursos_personas`: 192;
  `verificacion_correo`: 22.003), varios correos en un campo (`e_mail_c_1`: 506) y columnas que **no son correos** pero se llaman así
  (`fecha_cierre_concurso_para_mail`, `formato_correo`, `formato_correo_concedida`, `verificacion_correo`).
- Regla: `lower(trim())`, separar múltiples correos en filas o arreglo, validar formato y marcar los inválidos.
  Quitar de los checks las columnas que son plantillas o fechas. 28 columnas con arroba no calzan con el formato porque son
  arreglos o lookups serializados (ver R13).

### R11 — Teléfonos
10 columnas; formato de dígitos mayoritariamente válido, con algunos casos con letras (`telefono_de_contraparte`: 132).
Regla: solo dígitos y `+`, sin letras; marcar el resto (verificar el estándar deseado).

### R12 — Fechas y números guardados como texto
- 20 columnas de fecha en texto: `dd/mm/aaaa` en las `borrar_*` y `texto_fecha_cierre_real`, y `aaaa-mm-dd` en las `*_ano_mes_dia_`.
  `fecha_de_publicacion_final_ano_mes_dia_` mezcla ambos formatos (5.441 ISO y 1 `dmy`).
- 7 columnas numéricas como texto (años, `duracion`, `monto_total_uc_pecuniario_aprobado_del_proyecto`) y varias con símbolos `$`/`%`
  o separador de miles (ej. `monto_subsidio_recibido_total`, `aporte_del_fondo_para_uc_desarrollador_`; el resto de las 144 marcadas
  son falsos positivos de textos largos).
- Regla: convertir con `TRY_CAST`/`to_date` con formato explícito; lo que no convierte se guarda en una columna de rechazo, no se pierde.
  Las columnas `borrar_*` parecen legado: confirmar con negocio si se cargan.

### R13 — Listas y estructuras serializadas
- 587 columnas guardan arreglos o JSON como texto (ej. `created_by`, `multiples_postulaciones`, lookups `*_from_*`). Conservar el
  texto en bronze; en silver convertir a `ARRAY<STRING>` o excluir si no se usa.
- Las 5 columnas LISTA ya traen comas o `;` en muchas filas (p. ej. `palabras_clave`: 10.020 de 11.230 con separador y salto) y
  solo una minoría tiene el separador pegado al salto. Regla de aplanado: `regexp_replace(c, r'\s*[,;]?\s*[\r\n]+\s*', '; ')`,
  que absorbe el separador existente y evita `; ;`. En silver solo existe `proyecto_palabras_claves` (las otras 4 no pasan a silver).

### R14 — Qué pasa de bronze a silver
- Silver descarta el 85% de las columnas de texto (2.602 columnas de bronze sin equivalente). Definir con Ingeniería un **contrato
  explícito de columnas** por tabla; hoy no hay evidencia escrita de qué se descarta ni por qué.
- Bronze tiene `_ingested_at`; silver no (tiene `__START_AT/__END_AT`). Las 36 tablas tienen `last_updated` y `_source_type`.
- `silver_dev.airtable_vri.roles_rcer_manual_test` es una tabla de prueba dentro del esquema: mover o eliminar.
- Hay 11 columnas 100% nulas (2 en `auxiliar_email` de silver, y una en varias tablas como `dac_concursos_roles_por_proyecto`,
  `dtd_patentes_secretos_comerciales`, `dtd_spinoff_spinoffs_uc`, `rcer_*`): **se conservan**; pueden estar en trabajo por los
  equipos de origen y recibir datos después. Solo se informan.
- Cambio de tipo bronze → silver (`DOUBLE` → `STRING`) en `dinv_subnac_gestion_postulaciones_proyectos`: revisar.

### R15 — Integridad referencial
- 670 columnas de linked records en bronze: de 6,78 millones de referencias, 1,35 millones (20%) apuntan a un `rec…` que no existe
  en las tablas cargadas; 316 columnas y 30 tablas afectadas. Varias son 100% huérfanas (`dtd_proyectos_postulaciones.convocatorias`,
  `categoria_ocde`, `dac_concursos_postulaciones.disciplina`, `unidad_academica_er`, `facultad_er`, `dtd_proyectos_adjudicados.convocatoria`).
- Lo más probable (**verificar**) es que apunten a tablas de la base Airtable que **no se cargan** al lago (convocatorias, disciplinas,
  unidades académicas, personas externas), no a datos corruptos. Regla: inventariar las tablas de Airtable que se referencian y
  decidir si se cargan o si los linked se resuelven en la fuente. Ver `integridad_referencial_bronze.csv`.

### Falsos positivos y límites de la auditoría
- Las variantes por mayúsculas/tildes en `id` y otras claves `rec…` son artefactos del check (los IDs de Airtable distinguen mayúsculas).
- No se validó el dígito verificador del RUT (solo el formato) ni los catálogos contra valores permitidos del negocio
  (hay 848 columnas de baja cardinalidad, ≤15 valores, como candidatas, sin catálogo oficial contra el cual comparar).
- Los checks de silver incluyen todas las versiones (SCD2), no solo las vigentes.
- No se revisaron los cubos `.sql` del repo `sqlassets`; en `contexto/` solo hay un uso de `proyecto_titulo` (`Centros ANID - VDP`)
  como expresión `TRIM`, no como clave de join.
- En un mensaje anterior conté 38 tablas por catálogo en `airtable_vri`; son 36 (más 3 auxiliares en `airtable`).

## 5b. Consumo en vistas y cubos (revisión de definiciones en Unity Catalog, solo código)
- Se revisaron las definiciones de las vistas que mencionan "airtable" (20, en `gold_dev.views` y `silver_dev.vinculacion_territorial`).
  El repo `sqlassets` solo tiene 2 `.sql` (`estudiantes_vigentes_matematicas`, `vista_prueba_notificaciones`); el resto de las vistas
  vive en Unity Catalog.
- **Ningún cubo lee `airtable`/`airtable_vri` directamente.** Leen tablas gold de `gold_dev.academico` que traen una columna `id_airtable`.
  Por linaje (`system.access.table_lineage`, puede estar incompleto), los consumidores directos de `airtable_vri` son pocos:
  `gold_dev.vri_test.estamentos_*` (desde `dac_concursos_aux`), `reporte_vri.reporte_roles_por_centro` y
  `reporte_roles_por_centro` (desde `roles_rcer`).
- **Hallazgo:** `gold_prod.views.vista_prueba_notificaciones` hace `select * from silver_dev.airtable.auxiliar_email`: una vista de
  **producción lee un esquema de desarrollo**. Reportar a Ingeniería (no se modificó nada).
- **Claves de join:** los cubos cruzan por RUT (`sp.rut = rt.rut`, `df.rut = do.rut`, `pro.rut = fd.rut`) y por `id_airtable`
  (`p.id_airtable = sil.id`, hoy comentado), no por título ni nombre. `proyecto_titulo` solo se selecciona. Por tanto aplanar títulos
  no rompe joins; el riesgo real es el formato del RUT (R9) y los espacios en `id`.
- **Claves compuestas con `CONCAT`:** varios cubos arman `CONCAT(id, rut, id_airtable)` o `CONCAT(referencia_interna, rut, id_airtable)`
  como identificador. `CONCAT` devuelve `NULL` si cualquier parte es `NULL` y cambia con cualquier espacio o salto de línea sobrante.
  Regla: limpiar (R2) y aplicar `COALESCE` o `concat_ws` antes de construir la clave, y no hacerlo sobre columnas con espacios.
- Pendiente: los cubos de `cubo_proyectos_*` y `cubo_patentes_*` dependen de `silver_dev.dtd__*`, no de `airtable_vri`; si la migración
  los mueve a `airtable_vri`, repetir esta revisión.

## 6. Pendientes
- Revisar las 56 columnas aún marcadas "propuesta por nombre" en `columnas_texto_largo.csv`.
- Confirmar con Ingeniería: R14 (contrato de columnas), R15 (tablas Airtable no cargadas) y los IDs repetidos en 4 tablas de bronze.
- Confirmar con negocio: lista de nulos disfrazados (R5), estándar de teléfono y destino de las columnas `borrar_*`.
- Revisar en el repo `sqlassets` si algún cubo usa títulos, nombres o RUT como clave.
