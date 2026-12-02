# Contraste: «Requisitos de carga a Silver para Ingeniería» (v1) contra el comentario de Ingeniería

2026-12-02 · Interno (no se envía) · Resultado: **Ingeniería tiene razón en lo sustancial; se recortó el documento a limpieza de texto (v2)**

## 1. Lo que dice Ingeniería
La solicitud inicial era aplicar **reglas generales y automatizables de limpieza de texto** (espacios, caracteres extraños, emojis, etc.). El documento las incluye, pero **suma definiciones de pipeline, gobierno y negocio** que exceden ese alcance; piden alinear qué corresponde a Ingeniería y acotar antes de estimar fechas.

## 2. Qué verifiqué
Leí la v1 completa (`auditoria_airtable/requisitos_carga_silver_ingenieria.md`) sección por sección. Lo que **no puedo verificar** es el texto exacto de la solicitud original que se hizo a Ingeniería por Teams: tomo su descripción como dada. Si tienes ese mensaje, sirve de respaldo.

## 3. Veredicto por sección
| Sección de la v1 | Qué es | ¿Dentro del alcance «limpieza de texto»? | Qué se hizo |
|---|---|---|---|
| 1. Contrato por tabla (C1 a C7) | Contrato de columnas, exclusión de tablas y columnas, nombres `snake_case` | **No** (definición de datos y pipeline) | Retirada. Se conservan solo las **clases de texto** (CORTA, LARGA, LISTA, ENLACE), que las reglas necesitan |
| 2. Limpieza del texto | Pasos 0 a 7, según clase, nulos disfrazados, otras reglas | **Sí** (es el núcleo de la solicitud) | Conservada |
| 3. Tipos y formatos | Fechas, números, booleanos, zona horaria, RUT, correo, teléfono, arreglos, códigos que parecen números | **No** (tipado y formato; la regla del RUT además cambia el modelo y rompe consumidores) | Retirada; solo queda que la limpieza se aplica a cada elemento de un arreglo |
| 4. Claves, auditoría e integridad | Claves, SCD2, referencias, columnas de auditoría | **No** (modelo y pipeline) | Retirada |
| 5. Validación posterior a la carga | Job con falla y alerta, promoción a prod | **Parcial**: los criterios de texto sirven para probar la regla; el job, la falla/alerta y la promoción son pipeline | Se conservaron solo las condiciones de texto, como «cómo se comprueba», sin job ni promoción |
| 6. Tabla de rechazos | Tabla, esquema de gobernanza, retención | **No** (pipeline y gobierno) | Retirada |
| 7. Cambios que pueden romper consumidores | Cinco pasos, transición del RUT | **No** (gestión del cambio y negocio) | Retirada |
| 8. Gobierno | Listas versionadas, excepciones, promoción | **No** (gobierno), salvo que las listas las entrega la Dirección de Datos | Reducida a «quién decide qué» en el encabezado y en la sección 6 de la v2 |
| 9. Qué debe entregar Ingeniería | Siete entregables, la mayoría de pipeline | **Parcial**: solo la prueba de casos de borde es de limpieza | Rehecha como la lista de 4 pedidos de la v2 |

**Conclusión:** de las 9 secciones, 1 está completa en el alcance, 3 lo están en parte y 5 quedan fuera. Ingeniería tiene razón en que el documento mezclaba la limpieza con definiciones que no son de la solicitud, y tiene razón en pedir acotar antes de estimar.

## 4. Matiz: lo que sí era de Ingeniería pero no de esta solicitud
Esos temas no son ajenos al proyecto: la tabla de rechazos, la validación y la transición del RUT son trabajo real, pero **de otra conversación** y con otros dueños (Dirección de Datos y Gobierno). Quedan en la v1 como historial y como base para esa conversación; no se borraron.

## 5. Qué se cambió
- **Nuevo:** `auditoria_airtable/requisitos_limpieza_silver_ingenieria_v2.md` (y su PDF). Alcance explícito en el encabezado; reglas de limpieza intactas; una sección «Quién decide qué» (Ingeniería implementa; la Dirección de Datos entrega las listas); una sección «Qué queda fuera».
- **No se tocó** la v1 ni los otros documentos (`reglas_carga_silver_unificado_v2`, informe a Ingeniería v2, impactos en VDP), que siguen como respaldo interno. **Pendiente de revisar:** `planes/informe_ingenieria_reglas_silver_v2.md`, por si Ingeniería recibió también ese resumen con el alcance amplio.

## 6. Borrador de respuesta a Ingeniería (sin enviar)
> Gracias por la alerta, tienen razón: el documento mezclaba la limpieza de texto con definiciones de pipeline, gobierno y negocio que no eran parte de la solicitud. Les dejo la **versión 2**, acotada solo a la limpieza (espacios, saltos de línea, caracteres extraños, emojis y viñetas, NFC y nulos disfrazados), con la prueba de casos de borde y las condiciones para comprobarla. Las listas que usan las reglas (clases de columna y nulos disfrazados) las entrega la Dirección de Datos. Lo demás (contrato, tipos, claves, validación y promoción, rechazos, cambios a consumidores) queda fuera de esta solicitud y lo conversamos aparte. Quedo atento para la reunión y para alinear qué estimar.

## 7. Decisiones tuyas
1. ~~¿Reglas de formato de RUT, correo y teléfono?~~ **Resuelta (2026-12-02): se suman como pedido aparte**: `auditoria_airtable/pedido_aparte_formato_rut_correo_telefono_v1.md/.pdf`, independiente de la v2 de limpieza, con la columna original del RUT conservada durante la transición.
2. ¿Envías tú la respuesta y la v2 por Teams? No envío nada.
3. ¿Lo que Ingeniería recibió fue solo la v1, o también otros documentos?
