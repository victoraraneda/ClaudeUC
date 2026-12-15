# Paquete para el consejo · Propuesta «sección 3» (tipos de columnas de silver_dev) del 14-12-2026

Sin datos personales: se omitió la columna `ejemplos` del archivo (trae correos reales de funcionarios y estudiantes). Archivo auditado: `propuesta_seccion3_silver_dev_2026-12-14 (1).csv` (350 filas, una por columna).

## 1. Qué es
La **sección 3 («Limpieza de tipos y formatos»)** del documento de requisitos de limpieza para la carga a Silver pide a Ingeniería convertir tipos según «la lista entregada» de columnas por tipo. El archivo es esa **lista propuesta**: para cada columna de texto de `silver_dev`, el tipo que se propone aplicarle. Columnas del archivo: esquema, tabla, columna, clase (CORTA/LARGA), tipo_propuesto, confianza, porcentaje_calza, valores (cantidad de valores distintos), ejemplos (omitidos aquí), nota, decision_data.

### Reglas de la sección 3 (literal, resumido)
- Fechas: `to_date`/`to_timestamp` con formato explícito; una columna no mezcla formatos; lo que no convierte va a NULL y se informa cuántos no convirtieron, por columna.
- Números: `TRY_CAST`, quitando antes `$`, `%` y separador de miles; lo que no convierte va a NULL y se informa igual.
- Zona horaria: `TIMESTAMP` con zona horaria de origen explícita.
- RUT: `rut` solo dígitos sin puntos, guion ni dígito verificador, y `dv` aparte en la misma tabla (`K` mayúscula); validar módulo 11; inválidos con `rut_valido = false`, sin descartarlos; sin DV en la fuente, `dv` queda NULL.
- Correo: `lower(trim())` y formato válido; inválidos con `correo_valido = false`; si hay varios, el primero en la columna principal y los demás en `<nombre>_adicionales` (JSON array válido; arreglo vacío a NULL).
- Teléfono: solo dígitos y `+`, siempre `STRING`.

## 2. Contenido de la propuesta (agregados)
- **350 columnas, 32 tablas, 8 esquemas** (dtd__proyectos 104, dac__concursos 91, dinv__subinter… 42, dinv__subnac__gestion 40, dtd__patentes 38, dtd__spinoff 15, dtd__licencias 12, rcer 8). La lista de clases del 9-dic cubría 4.954 columnas de 29 esquemas: la propuesta es el **7 % de las columnas y 8 de 29 esquemas**.
- **Clase:** CORTA 309, LARGA 7, vacía 34 (esas 34 ya son TIMESTAMP).
- **Tipo propuesto:** NUMERO 114, CORREO 60, RUT 52, REVISAR 50, FECHA_HORA 36, FECHA 32, TELEFONO 4, RUT_DV 2.
- **Confianza:** alta 224, media 83, «Ya tipada (zona horaria)» 34, «baja (solo por nombre)» 9.
- **porcentaje_calza** (qué parte de los valores cumple el formato del tipo; su definición exacta no está en el archivo): mediana 100 %; menos de 95 % en 92 de 316 columnas con dato y menos de 80 % en 48. Por tipo, menos de 95 %: NUMERO 47 de 114, REVISAR 18 de 50, RUT 12 de 52, CORREO 5, FECHA 5, TELEFONO 3, RUT_DV 2. NUMERO tiene 9 columnas con menos de 50 % y un mínimo de 0 %.
- **decision_data: vacía en las 350 filas** (nadie decidió todavía).
- **Notas** (179 filas): «ya es TIMESTAMP en Silver; confirmar zona horaria de origen» 34; «formato yyyy-MM-dd» 17+8; «formato d/M/yyyy (confirmar día/mes)» 7; «numérico pero parece código o año» 14+12+4+...; «contenido parece RUT/número sin guion, pero el nombre no indica RUT (¿código?)» 13+2; «arreglo JSON (hasta N elementos)» unas 70 (hasta 78 elementos); «100 % con $ o %» 6; «16 % con punto de miles; 45 % con coma de miles» 2; «pocos valores; decidido por el nombre» 8; «valores únicos: posible clave» 3; «ISO 8601 (confirmar zona horaria)» 2; «ya es dígito verificador separado» 2.
- RUT: 54 columnas (RUT 52 con confianza alta 40 y media 14; RUT_DV 2: ambas llamadas `dv`). Solo 3 tablas con columnas RUT tienen una columna `dv` aparte. TELEFONO: 4 columnas.

## 3. Pre-chequeos deterministas hechos por el hilo principal (solo lectura)
- Las 350 columnas **existen** en `silver_dev`; 316 son STRING y 34 TIMESTAMP (coinciden con «Ya tipada»).
- La **clase coincide** con la lista del 9-dic en las 316 columnas comparables; 34 columnas no estaban en esa lista.
- Hay **1 conflicto evidente nombre/tipo**: `fecha_cierre_concurso_para_mail` (FECHA, no es correo).
- En las **mismas 32 tablas hay 2.361 columnas más sin propuesta** (sin contar `fecha_*` ni `_*`); 196 con nombre de monto, fecha, correo o teléfono, de las cuales 160 ya son numéricas o fecha y **36 siguen STRING** (por ejemplo, `correo_y_telefono_gerente`, `formato_correo`, columnas «borrar_fecha_…», `valor_agregado`).
- El archivo mismo **contiene correos reales** en la columna `ejemplos` (datos personales) y está en Descargas, fuera de Git.

## 4. Decisiones vigentes del proyecto relevantes
- RUT con el sufijo del dominio en productos Gold (`rut_estudiante`, `rut_academico`…); aquí se trata de Silver.
- Silver no se escribe desde el equipo de análisis: la carga y la limpieza las hace Ingeniería; el análisis solo entrega la lista y verifica.
- No traer datos personales al chat ni guardar exports con datos.

## 5. Pregunta de auditoría
¿Es sólida esta propuesta de tipos como «lista entregada» para la sección 3: cubre lo necesario, es fiel a las reglas y a los datos, es segura en privacidad, no rompe a los consumidores y se puede aplicar y comprobar? ¿Qué hay que resolver antes de entregarla a Ingeniería?

## 6. Chequeos permanentes aplicables
1. ¿Una «aprobación» es real o circular (la lista, los porcentajes y las notas salen de la misma lectura que se compara)?
2. Degradación y fallo parcial: qué pasa con los valores que no convierten (NULL silencioso) y cómo se informa.
3. Reversibilidad: ¿se conserva el valor original?
4. Acople: cambiar el tipo de una columna rompe a quienes la leen en Gold, vistas y jobs (informar antes qué cambia).
5. Escáner de PII y textos libres: cobertura de RUT, correo, teléfono y campos mixtos.
6. Calidad del paquete: lo que el archivo no dice se marca «no definido».
