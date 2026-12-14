# QA DEV · gold_dev.academico.patentes · 14-dic-2026

Tarea: producto Patentes `86b8tqurj` (estado `qa dev`); subtarea QA DEV `86bcd5g44` (`intake`, sin responsable). Solo lectura (SELECT agregados, sin filas). Spec: Sección 3 de la tarea (QA-01 a QA-13). Reutiliza las reglas de la spec y el notebook `QA gold_dev.academico.patentes v4` (solo su código); los números salen de consultas propias de hoy.

**Veredicto: SÍ, aprobado con comentarios (sin bloqueantes).**

Granularidad: una fila por patente y académico inventor. PK `id_patente + rut_academico`. 3.345 filas, 1.280 patentes.

| Check | Resultado | Estado |
|---|---|---|
| QA-01 PK sin nulos | 0 nulos en `id_patente` y `rut_academico` (4 filas con RUT nulo en origen se filtran por diseño) | ✓ |
| QA-02 `dv_academico` sin nulos; formato | 0 nulos; dv ∈ {0-9,k} en el 100 %; RUT/DV nulos siempre juntos | ✓ |
| QA-03 obligatorias sin nulos | `id_airtable`, `titulo_solicitud`, `publicada`: 0. **`tipo_proteccion` 3 nulos y `estado_patentamiento` 4 nulos** (7 filas, 2 patentes; vienen nulos de Silver) | ⚠️ (umbral 100 % no se cumple: 0,2 % de las filas) |
| QA-04 `tipo_prioridad` | 0 nulos (el caso nulo de Silver eran las «No presentadas», que se filtran) | ✓ |
| QA-05 unicidad PK | 3.345 pares únicos de 3.345 filas | ✓ |
| QA-06 volumen vs Silver | Silver: 4.040 filas tras explotar inventores − 691 sin fecha de solicitud − 4 sin RUT = **3.345 esperadas = 3.345 en Gold** (residual 0; 1.280 patentes esperadas = 1.280) | ✓ |
| QA-07/08/09 vocabularios | `tipo_proteccion` (3 valores, +3 nulos), `tipo_prioridad` (Prioridad / No prioridad), `estado_patentamiento` (No vigente, Concedida, En tramitación, +4 nulos): todos dentro del vocabulario. «No presentada» no aparece en Gold (se excluye con la fecha de solicitud nula, decisión Retrabajo-QA-03) | ✓ / ℹ️ |
| QA-10 `fuente_origen` | solo «Airtable VRIP» (100 %) | ✓ |
| QA-11 fechas DATE | tipos correctos; solicitud 1984-09-06 a 2026-12-01; concesión 1985-07-29 a 2026-10-13; ninguna futura | ✓ |
| QA-12 nulos explicados por «No presentada» | 0 nulos en `numero_solicitud`, `fecha_solicitud`, `pais_solicitud` | ✓ |
| QA-13 `fecha_concesion` nula explicada por estado ≠ Concedida | 2.217 nulos: 2.206 explicados (**99,5 %**, mínimo 95 %); 7 «Concedida» sin fecha de concesión | ✓ (7 por revisar) |

Otros hallazgos
- ⚠️ **137 filas con `fecha_concesion` anterior a `fecha_solicitud`** (igual desde la 1.ª revisión; viene del origen).
- ⚠️ **`id_patente` (parte de la PK) con espacios al inicio o final en 21 filas** y **`unidad_academica` con espacio al final en 8 filas** («Ciencias Sociales »). No rompe la unicidad (1.280 con y sin trim), pero puede romper uniones. Origen pendiente de Ingeniería desde la 3.ª revisión.
- ⚠️ **`fecha_creacion_origen` y `fecha_actualizacion_origen` están 100 % nulas** (3.345 de 3.345; la spec las da como «generadas por pipeline»). `fecha_creacion` y `fecha_actualizacion` sí vienen (27-nov a 13-dic).
- ℹ️ 335 filas con fecha de concesión pero estado distinto de «Concedida» (322 «No vigente»; plausible: patente concedida que luego dejó de estar vigente). 700 filas con `publicada` = NO se mantienen (decisión pendiente con el Data Owner, ya documentada).
- ✓ Norma de nombres: esquema singular, tabla plural, `rut_academico`/`dv_academico`, auditoría al final. Esquema (23 columnas, nombres, tipos y orden) idéntico a prod.
- ✓ Frescura: última actualización 13-dic 01:01 (domingo, la ventana de la spec; menos de 5 días). `huella_registro` válida (SHA-256, 64 hex) y estable por patente (1.280 valores).

**Dev contra prod (relevante para el QA PROD, no bloquea el QA DEV)**
- Mismo conteo (3.345) y misma PK. Pero **en prod `unidad_academica` viene vacía en 3.322 de 3.345 filas y `huella_registro` difiere en todas las filas** (prod no tiene aún los Retrabajos 05 y 06). Además 8 filas difieren en `publicada`.
- Consecuencia: las vistas que leen `unidad_academica` (`cubo_patentes_no_prioridad_pa`, `cubo_patentes_*_ciencias_2030`) y el QA PROD de Patentes (vencido el 11-dic) tienen que esperar un nuevo pase del producto a PROD.

## Motivos para el «con comentarios» y sugerencias
1. Las 7 filas con nulos en `tipo_proteccion`/`estado_patentamiento` (2 patentes) no son un error del producto sino de Airtable: pedir a DTD que las complete o aceptar el 99,8 % de completitud por escrito (registro de decisión).
2. Los 21 `id_patente` y 8 `unidad_academica` con espacios: aplicar `TRIM` en el VDP (cambio chico, nivel C) en lugar de esperar a Ingeniería; es la parte de la PK.
3. `fecha_creacion_origen`/`fecha_actualizacion_origen`: decidir si se rellenan con las fechas de Silver o se retiran de la spec.
4. Las 137 concesiones antes de la solicitud y las 7 «Concedida» sin fecha: reportar a DTD como hallazgo de calidad del origen.
5. Pedir el nuevo pase a PROD y después repetir el QA PROD (Patricio).

Registro: nada se escribió en ClickUp ni en Databricks. Para cerrar la subtarea QA DEV falta que Victor (o quien corresponda) la tome y publique el resultado.
