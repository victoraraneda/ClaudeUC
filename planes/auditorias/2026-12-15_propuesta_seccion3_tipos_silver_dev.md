# Consejo · Propuesta «sección 3» (tipos de columnas de silver_dev) del 14-12-2026

Modo completo: 5 auditores (fidelidad, privacidad, contrato y consumidores, gobierno, operación), 5 revisores cruzados y veredicto del hilo principal, con verificaciones propias en `silver_dev` (solo conteos). Paquetes: `paquete_consejo_propuesta_seccion3_2026-12-15.md` y `paquete_revision_cruzada_propuesta_seccion3_2026-12-15.md`. Sin datos personales (la columna `ejemplos` del archivo, con correos reales, no entró a ningún paquete).

## 0. Sentencia
- **La lista como borrador de primera versión (350 columnas, 32 tablas): aprobar con cambios.** Sus columnas existen en `silver_dev`, los tipos actuales coinciden con lo que declara y la clase coincide con la lista del 9-dic en las 316 comparables.
- **Entregarla a Ingeniería para que la aplique: detener** hasta resolver las condiciones B-1 a B-7. No se puede aplicar tal cual porque faltan decisiones y la regla de la sección 3 no cubre los arreglos JSON.
- **Producción (`silver_prod`): detener.** No se debe aplicar nada en prod hasta haber probado la regla en dev con una muestra por tipo.
- **Higiene inmediata del archivo:** el CSV contiene correos reales en `ejemplos`; hay que borrar esa columna del archivo (ver B-1).

## 1. Hallazgos confirmados (severidad que adopta el hilo principal)
| # | Sev. | Hallazgo | Evidencia |
|---|---|---|---|
| 1 | **Crítico (para entregar)** | **Los arreglos JSON no están resueltos.** Hay arreglos escondidos en la lista: de las 114 columnas NUMERO, **34 son arreglos JSON** (por ejemplo `["1000"]`) y solo 16 lo dicen en la nota; el 85 % de esos arreglos tiene 1 elemento y el 15 % más de 1. En las 52 columnas RUT, **112.387 valores están dentro de un arreglo**. Un `TRY_CAST` escalar sobre `["1000"]` da NULL; la sección 3 solo prevé `_adicionales` para correos | Verificación del hilo principal en `silver_dev`; notas del archivo |
| 2 | **Crítico (para entregar)** | **No hay decisiones**: `decision_data` vacía en 350/350, 50 columnas «REVISAR» y 9 de confianza «baja (solo por nombre)». Sin dueño, criterio ni fecha, entregar la lista delega la decisión a Ingeniería por defecto (un solo hallazgo, que cuatro auditores contaron por separado) | Archivo; auditores A, B, C, D |
| 3 | Alto | **`porcentaje_calza` no tiene definición ni umbral** y no se reproduce con la regla de la sección 3: en 50 de las 114 columnas NUMERO el calce reportado no coincide con «número simple» (34 arreglos, 9 con `$` o `%`, 7 por años de vigencia y tipo de cambio con miles). Sin un corte, no se sabe cuándo aplicar, revisar o excluir | Verificación del hilo principal; auditores A, B, C, D |
| 4 | Alto | **Formatos ambiguos y zona horaria**: `d/M/yyyy` en 7 columnas, miles con coma y con punto mezclados en 2, y 34 columnas TIMESTAMP + 2 ISO 8601 con «confirmar zona horaria» (la sección 3 exige la zona de origen explícita) | Notas del archivo; auditores B, C, D |
| 5 | Alto | **El archivo contiene correos reales** (columna `ejemplos`) en Descargas, fuera de Git, sin finalidad ni retención definidas | Revisión del archivo; auditor E, revisores |
| 6 | Alto | **Valores inválidos y NULL**: los RUT o correos inválidos se conservan con `rut_valido` o `correo_valido` en falso, pero no se define quién los ve ni dónde queda el informe de lo que no convierte (debe informar cuántos, sin valores) ni si se conserva el original | Sección 3; auditores D, E |
| 7 | Medio | **RUT**: la separación de `dv` es posible y barata: de los valores que no son arreglo, **217.733 traen guion y dígito verificador** y solo 632 vienen sin él. Hay que crear `dv` y `rut_valido` en la misma tabla (hoy solo 3 tablas tienen una columna `dv`; las 2 clasificadas RUT_DV se llaman igual en tablas distintas) | Verificación del hilo principal; auditores B, C |
| 8 | Medio | **Ceros a la izquierda**: solo **1 columna** de las 114 NUMERO (`numero_postulacion`, 59 de 16.608 valores) los tiene; no se justifica excluir unas 45 columnas | Verificación del hilo principal |
| 9 | Medio | **Alcance**: 350 columnas (7 % de las 4.954 de la lista del 9-dic), 8 de 29 esquemas, y en las mismas tablas quedan 36 columnas de texto con nombre de monto, fecha, correo o teléfono sin propuesta (por ejemplo, textos mixtos como `correo_y_telefono_gerente`); no se explica el criterio de selección | Pre-chequeos del paquete; auditores A, B, E |
| 10 | Medio | **Faltan decisiones técnicas de tipo**: enteros frente a `BIGINT` (un RUT o ID largo desborda `INT`), `DECIMAL(p,s)` frente a `DOUBLE`, claves y duplicados (3 columnas «valores únicos: posible clave»), distinguir vacío original de fallo de conversión, orden y reejecución sin duplicar | Revisor 3 (**agregado**) |
| 11 | Medio | **Qué le toca a cada quien**: el mecanismo de aplicación, las pruebas posteriores, la columna `_raw` y el informe son de Ingeniería; la lista y su verificación son tuyas; el paquete mezcla ambas | Revisores 2 y 4 |
| 12 | Bajo | 1 conflicto entre nombre y tipo (`fecha_cierre_concurso_para_mail` como FECHA) y pre-chequeos del mismo origen que la lista (no son comprobación independiente) | Pre-chequeos; auditores B, A, C |

## 2. Discrepancias y calibración
- **`decision_data` vacía:** cuatro auditores la ponen crítica y uno baja. Se adopta **crítico para entregar y esperado en un borrador**: es el siguiente paso, no un fallo de la lista.
- **Circularidad de los pre-chequeos:** unos la ponen crítica y otros baja. Se adopta **bajo**, pero con una acción: recalcular el calce con la regla real (hallazgo 3).
- **Cobertura del 7 %:** es alcance declarado y no un defecto de la lista; se baja a **medio** y pasa a decisión.
- **Correos en `ejemplos`:** un auditor lo pone crítico; los revisores lo ven como higiene del archivo local. Adopto **alto** por ser lo único con riesgo legal inmediato y de solución inmediata (borrar la columna).

## 3. Descartados o rebajados
- **«TRY_CAST destruye ceros y códigos en ~45 columnas» (auditor C1, B2):** refutado por la medición (1 columna).
- **«NULL masivo en NUMERO»:** mal enfocado; el calce bajo viene sobre todo de arreglos y de `$`/`%` mal clasificados, no de datos malos.
- **«Los arreglos son de correos» (E3, B6, C7):** el archivo no lo dice; los arreglos medidos son de números y de RUT.
- **Sufijo de dominio del RUT y tags UC (E5, E6):** son normas de Gold; el paquete trata Silver.
- **«Sin mecanismo de aplicación» (D1) como defecto de la lista:** es de Ingeniería; queda como pregunta.
- **Idempotencia y cambio de formato (D7, D8):** sin base en el paquete; se conservan como preguntas.

## 4. Condiciones para entregar a Ingeniería (B-1 a B-7)
- **B-1:** borrar o enmascarar la columna `ejemplos` del archivo y no copiarlo a otras rutas; entregar solo la lista sin valores.
- **B-2:** definir `porcentaje_calza` (qué cuenta como calce, si es antes o después de limpiar `$`, `%` y miles) y el umbral para aplicar, revisar o excluir.
- **B-3:** decidir cómo se tratan los arreglos JSON (tipo `ARRAY<…>`, aplanar o columna principal más `_adicionales`) y corregir la nota en las 18 columnas NUMERO que son arreglos sin avisarlo.
- **B-4:** resolver o excluir de esta entrega las 50 REVISAR y las 9 de confianza baja, con responsable y fecha.
- **B-5:** fijar formato único por columna para las fechas `d/M/yyyy` y los números con miles, y la zona horaria de origen.
- **B-6:** pedir la creación de `dv` y `rut_valido` según los valores con guion, y aclarar las dos columnas `dv`.
- **B-7:** prueba en dev con una muestra por tipo (conteo de NULL antes y después, sin valores) antes de cualquier aplicación y mantener `silver_prod` fuera hasta aprobar.

## 5. Reparos, sugerencias y advertencias
- **Reparos:** el archivo con correos reales quedó en Descargas; la lista se presentó sin definir su indicador principal (`porcentaje_calza`); la nota «arreglo JSON» está incompleta.
- **Sugerencias:** entregar la lista en dos tandas (las columnas de alta confianza y sin arreglos primero); sumar al archivo una columna con el formato y otra con la zona horaria; revisar las 36 columnas de texto omitidas; agregar una prueba de que ningún tipo desborda.
- **Advertencias:** aplicar la regla escalar sobre los 34 arreglos produce NULL silencioso; sin umbral de calce, una columna mal tipada puede llegar a Gold.

## 6. Decisiones que son de otra persona
- **Coordinador/Data Owner:** alcance de esquemas y columnas, uso de los datos inválidos y retención.
- **Ingeniería:** tipo de los arreglos, `_raw`, informe de no convertidos, prueba en dev y orden de las limpiezas.
- **Victor:** borrar la columna `ejemplos` del archivo y cuándo entregar la lista.
