# Reglas de carga a Silver (versión 2): resumen para Ingeniería

Victor Araneda · Dirección de Datos y Cómputo · 2026-11-30

Les envío la versión 2 de las reglas de limpieza de silver, con la verificación de que no rompe los productos de `gold_dev` y las decisiones que necesito de ustedes. Este resumen es lo único que hace falta leer para decidir; el detalle está en los dos documentos adjuntos.

## Qué se pide
Que silver cargue los datos según el documento **Reglas de carga a Silver (unificado, v2)**. Es un solo capítulo para todos los esquemas; el caso de Airtable quedó dentro como aplicación (secciones 1.12 y 1.13). Lo principal:
- Limpieza de texto en un orden fijo: caracteres de control, caracteres extraños y emojis, espacios Unicode, NFC, recorte de bordes, vacío a `NULL` y nulos disfrazados a `NULL`.
- Tipos y formatos: fechas, números, códigos como texto cuando traen letras, RUT con `rut` y `dv` separados, arreglos como JSON válido.
- Contrato de columnas por tabla: toda columna que silver descarta tiene un motivo escrito.
- Un job de validación posterior a la carga, con criterios medibles (sección 1.8).

## Qué verifiqué
Todo en solo lectura y con conteos; no ejecuté ningún VDP.
- **No encontré ningún cambio que rompa** un VDP, una vista o una tabla `pcd` actual. Medí 140 tablas de `silver_dev` (108 que leen los VDP y 32 más de vistas y PCD).
- Los filtros y cruces que usan columnas con hallazgos (`spriden_change_ind`, `gtvsdax_external_code`, `govsdav_value_as_char`, `gorsdav_value`, `codigo_proyecto`, `cod_pais`) no cambian de resultado.
- **Cambia solo:** el texto de columnas que pasan sin filtrar (nombres, títulos, resúmenes, observaciones, direcciones) y **6 correos** de `Estudiantes_Personas` que hoy no se excluyen y pasarían a excluirse (corrección).
- **Lo único que rompe en silencio** si se retira la columna original es el RUT: 15 VDP obtienen el `dv` con `SPLIT(rut,'-')[1]`. Por eso la regla pide publicar `rut_numero` y `dv` **junto a** la columna original y retirarla solo después de migrar esos VDP (sección 1.9.1).
- Los cambios de tipo ya conocidos (calificaciones con letra, `telefono`, `ST` en `master_data`, `Transferencias Externas`) están identificados en el informe de impacto anterior y siguen vigentes.

**Lo que no cubre:** no se re-ejecutó ningún VDP con las reglas aplicadas, el linaje de Unity Catalog puede estar incompleto, y no revisé consumidores fuera de Databricks ni la vista que lee `silver_prod.buk.employees`.

## Qué necesito de ustedes
| # | Decisión o acción | Dónde está |
|---|---|---|
| 1 | Confirmar la lista de columnas de auditoría de silver (hoy hay cinco nombres distintos; propongo `fecha_creacion_silver` y `fecha_actualizacion_silver`, más `__START_AT` y `__END_AT` en las SCD2) | 1.7 |
| 2 | Aprobar la tabla de rechazos: qué guarda (propongo no guardar el valor de RUT, teléfono, correo ni nombre), dónde vive, quién accede y cuánto se retiene | 1.9 |
| 3 | Decidir quién opera el job de validación, con qué frecuencia y qué bloquea (falla) frente a qué solo avisa (alerta) | 1.8 |
| 4 | Definir cómo se promueve una tabla de `silver_dev` a `silver_prod` y con qué versión de las reglas | 1.9 |
| 5 | Confirmar el nombre final de las columnas de RUT (en Airtable hay 74) y la transición `rut_numero` y `dv` junto a la original | 1.9.1 y 1.13 |
| 6 | Confirmar la regla de correos con varias direcciones por celda y el tratamiento de `♀` y `♂` | R11 y 1.4 |
| 7 | Indicar qué zona horaria usan hoy los `TIMESTAMP` | 1.6 |
| 8 | Aplicar en silver los cambios de tipo de 1.6.2 (códigos con letras) con el orden de 1.9.1: publicar lo nuevo, migrar consumidores y recién entonces retirar lo antiguo | 1.6.2 y 1.9.1 |

## En qué orden
1. Ustedes responden las decisiones 1 a 7 (la 3 y la 4 pueden ir juntas).
2. Prueba de la plantilla de limpieza en dev con casos de borde (`"\n"`, `"a \n"`, `"n/a\n"`, mojibake de `Ñ`, `É`, `Ó`, saltos `U+0085` y `U+2028`). El documento lista los casos.
3. Carga en `silver_dev` con el contrato por tabla y validación de la sección 1.8.
4. Migración de los 15 VDP con RUT y de los VDP con cambios de tipo (esto lo hago yo).
5. Retiro de las columnas antiguas, con la regla de 1.9.1 (sin lecturas durante 30 días).
6. Producción: solo cuando las propuestas estén confirmadas.

## Qué reviso yo en cada paso
Conteos contra la versión anterior con `contraste-tablas`, QA de cada producto afectado y aviso a los dueños de los consumidores antes de retirar nada.

## Adjuntos
- **Reglas de carga a Silver (unificado, v2)**, PDF.
- **Impacto de la v2 de las reglas en `gold_dev`**, PDF (detalle por columna y por VDP).
- Archivos de respaldo que acompañan al documento: `columnas_codigo_propuesta.csv`, `columnas_texto_largo.csv`, `integridad_referencial_bronze.csv` y el informe de impacto del 17 de noviembre.
