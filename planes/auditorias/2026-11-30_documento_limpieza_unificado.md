# Consejo: documento unificado de reglas de carga a Silver

2026-11-30 · Modo ligero (5 auditores, sin revisión cruzada) · Objeto: `auditoria_airtable/reglas_carga_silver_unificado.md` (v1) → corregido en `reglas_carga_silver_unificado_v2.md`
Insumo para la decisión de Victor y de Ingeniería; no la reemplaza. El paquete era el propio documento (solo nombres de columna y conteos, sin datos personales).

## 0. Sentencia
| Ambiente | Sentencia |
|---|---|
| Documento v1 (como se auditó) | **Aprobar con cambios**: tenía contradicciones reales (RUT, R12, validación de R9, `trim`) |
| Documento v2 (con los cambios aplicados) | **Aprobar para revisión de Ingeniería en dev**, con las 6 condiciones de la sección 4 |
| Aplicar las reglas en `silver_prod` | **Detener** hasta que se confirmen las propuestas (estado de reglas) y se pruebe la limpieza con casos |

## 1. Hallazgos confirmados (verificados por el hilo principal contra el texto)
| # | Sev. | Hallazgo | Evidencia | Qué se hizo en v2 |
|---|---|---|---|---|
| 1 | Alta | Fila RUT de 1.6 con **dos notas "Transición"** y nombres distintos (`rut`/`dv` frente a `rut_numero`/`dv`); el renombre final `rut_numero`→`rut` no estaba planificado (otro cambio rompiente) | v1 línea 185 y 1.9.1 | Una sola nota; paso 5 en 1.9.1; pendiente 12 (nombre final de las 74 columnas de RUT). *Duplicación causada por mi propio parche al unificar* |
| 2 | Alta | R12 (`^[a-z][a-z0-9_]*$`) rechaza `__START_AT/__END_AT`, que R15/1.3 exigen: la validación fallaría siempre en SCD2 | v1 1.1 y 1.8 | Excepción en R12 y en 1.8 |
| 3 | Alta | 1.8 R9 "0 perdidos" contradice R8 (nulos disfrazados→NULL) y la cuarentena de 1.6.2 | v1 1.8 | Descuenta lista 1.5 y rechazos |
| 4 | Alta | `trim()` de Spark solo quita `U+0020`: `"a \n"` o `"\n"` no quedaban limpios y `"n/a\n"` no se reconocía como nulo; en la plantilla el recorte iba antes del colapso | v1 1.4 paso 5 y 1.10 | Recorte con regex; LISTA recorta `;` de borde |
| 5 | Alta | Mojibake: `Ã[\x80-\xBF]` no detecta `Ñ`, `É`, `Ó` (en cp1252 caen en `‘`, `‰`, `"`) | v1 1.8 R7 | Patrón ampliado; "probar con casos" antes de adoptar |
| 6 | Alta | Tabla de rechazos guarda valores originales (RUT, teléfono, `pidm`) sin clasificación, acceso ni retención | v1 1.2/1.6.2 | Propuesta: sin valor para identificadores personales, esquema de gobernanza, retención definida por Gobierno |
| 7 | Alta | "Sin impacto detectado" incluía emojis y limpieza de control, que cambian valores de cruce (`Internacional ✈️`, `gorsdav_pk_parenttab`); la verificación cubre solo 40 VDP, no vistas, cubos ni clientes | v1 1.9.1 | Reescrito; alcance declarado |
| 8 | Alta | 1.9.1: sin aprobador del paso 1, linaje incompleto para el paso 4 (circular), sin reversión, y un cambio de tipo en la misma columna no puede "convivir" | v1 1.9.1 y 1.12.8 | Aprobación, plazo de 30 días con `system.access.table_lineage`, `RESTORE`, columna o vista de compatibilidad |
| 9 | Media | Control `U+0080–U+009F` y saltos `U+0085/2028/2029` validados en R4/R5 pero no limpiados | v1 1.4 paso 1 y 1.10 | Paso previo de normalización de saltos |
| 10 | Media | R2 (`\S\s{2,}\S`) marca `\n\n` permitido en LARGA | v1 1.8 | `[^\S\n]{2,}` |
| 11 | Media | ENLACE omitía los pasos 6 y 7 (incumple R8) | v1 1.2 (mi parche) | Pasos 1, 2c, 3, 5, 6 y 7 |
| 12 | Media | Sin estado por regla (vigente / propuesta), sin criterio falla frente a alerta, sin dueño del job; validación circular (mide contra sus propias reglas) | v1 1.8 | Estado de reglas al inicio; límites y operación en 1.8; muestra leída por una persona |
| 13 | Media | `__END_AT` "parte de la clave" en 1.3 frente a `(id, __START_AT)` en 1.7 | v1 1.3 | Solo `__START_AT` |
| 14 | Media | `fecha_creacion_silver` exigida sin origen (solo 105 de 387 tablas la tienen) | v1 1.7 | Origen "primera carga", por definir |
| 15 | Media | Faltaban guía de lectura, glosario y archivos de respaldo (los `.csv` no acompañan al documento) | v1 intro y 1.13 | Agregados; pendiente 15 |
| 16 | Baja | Referencia "ver 1.2" para comillas (1.2 no las trata); `⚫` es viñeta (2a) y emoji (2c) a la vez | v1 1.4 | Referencia quitada; aclarado el orden (2a rescata antes de 2c) |

## 2. Discrepancias
- Auditor de coherencia calificó "alto" los chequeos R9/1.6.2; el de técnica también. Adopto **alta** solo para el criterio de 1.8 (sí se contradice) y **no** para R9 de 1.1, que es coherente con 1.6.2.
- Privacidad calificó "alto" las columnas `_adicionales` y el RUT duplicado en transición. Adopto **media**: es una propuesta marcada "por confirmar" y la duplicación del RUT es transitoria; queda en pendiente 14 con la decisión de retención.
- Cuatro de cinco auditores marcaron el RUT como contradicción; es el hallazgo con más acuerdo.

## 3. Descartados o sin verificar
| Hallazgo | Causa |
|---|---|
| "1.9 apunta a 1.12.8 pero el caso prod→dev está en 1.13 #6" (coherencia) | Descartado: 1.12.8 sí menciona `vista_prueba_notificaciones`; 1.13 #6 repite el aviso |
| "Pasar arreglos a JSON dejaría `FROM_JSON` en NULL en `Proyectos`" (coherencia) | Sin verificar; la lógica es al revés (hoy lee texto plano). Queda "verificar `Proyectos`" en 1.9.1 |
| Sumas 13.029 + 29.992 ≠ 43.068; 32.179 ≠ 32.177; 2.704 ≠ 2.698 | **Verificar contra datos**; no se corrigieron porque no se pueden dar por erróneas desde el texto (pendiente 13). 36 frente a 37 tablas SCD2 también |
| Rangos Unicode no cubiertos (`U+203C`, `U+231A`, `U+25AA–25FE`, keycap `U+20E3`), `\p{Cn}` dependiente de la versión del JDK | Sin verificar en datos; queda como riesgo (advertencia) |
| `U+F06C` traducido a `λ` siendo viñeta en Wingdings; limpiar `U+001C–001F` en claves delimitadas | Sin verificar; probar con casos antes de adoptar |
| La plantilla devuelve `[]` pero la regla 1.6.1 dice NULL | Sin verificar en el texto completo de 1.6.1 |
| "1.14 enumera 11 cambios; el contexto dice 13" | Error del paquete de contexto, no del documento |

## 4. Condiciones para pasar de ambiente (dev → prod)
1. Ingeniería confirma las propuestas de la lista "Estado de cada regla" (R11, R12, R15, nulos `na`, teléfono, `♀/♂`, tabla de rechazos).
2. La plantilla 1.10 se prueba con casos: `"\n"`, `"a \n"`, `"n/a\n"`, `Ñ/É/Ó/í/à` en mojibake, `U+0085`, `U+2028`, y LISTA con `;` en borde.
3. Se verifican las cifras de 1.13 #13.
4. Análisis de impacto del paso 1 de 1.9.1 sobre vistas, cubos y clientes externos (hoy solo cubre 40 VDP).
5. Se define cómo se promueve una tabla de `silver_dev` a `silver_prod` y con qué versión de las reglas.
6. Se entregan los `.csv` de respaldo y el informe de impacto junto al documento.

## 5. Reparos / sugerencias / advertencias
**Reparos (de proceso mío):**
- Mi parche de unificación **introdujo** dos defectos (nota de RUT duplicada; ENLACE sin pasos 6 y 7) por añadir texto sin releer la fila entera. Regla: tras un parche automático, releer la fila o sección modificada.
- Afirmé en la unificación que se aplicaban 13 correcciones; el registro 1.14 lista 11. Contar y citar la misma cifra.

**Sugerencias:**
- Si Ingeniería prefiere un documento más corto, separar 1.4, 1.6.2 y 1.11 en un anexo de evidencia (el auditor de aplicabilidad lo pide; en v2 solo se agregó la guía de lectura).
- Una prueba automática con las 10 o 12 cadenas de borde de la condición 2 evitaría repetir errores de regex.

**Advertencias:**
- La validación de 1.8 mide contra las mismas reglas que aplica la limpieza: un rango mal definido borra datos y pasa la validación. La muestra leída por una persona es la única defensa.
- Sin la decisión de retención, la tabla de rechazos puede volverse un duplicado permanente de datos personales.
- Mismo modelo en los cinco auditores: errores correlacionados posibles.

## 6. Decisiones que son de otra persona
- **Ingeniería:** columnas de auditoría de silver, tabla de rechazos, operación del job, promoción dev→prod, zona horaria de `TIMESTAMP`, nombre final de las columnas de RUT.
- **Gobierno de Datos / Coordinador:** retención y clasificación de la tabla de rechazos; lista de nulos disfrazados (`na`); tratamiento de `♀/♂`.
- **Victor:** enviar el documento a Vicente Farías (qué versión) y si se reemplazan el `.md`, `.pdf` y `.docx` originales por la v2.

## 7. Chequeos permanentes (aplicados)
1 aprobación real: n/a. 2 circularidad: hallazgo 12. 3 degradación: hallazgos 4 y 9. 4 fallo parcial: 1.8 (no detiene otras tablas). 5 reversibilidad: hallazgo 8. 6 acople datos/documentación: n/a. 7 ambientes: condición 5. 8 credenciales: n/a. 9 PII: hallazgo 6. 10 replicabilidad: condición 2. 11 sensibilidad: el documento solo trae nombres de columna y conteos. 12 calidad del paquete: el paquete era el documento, pero la v1 traía defectos propios (hallazgos 1, 11).
