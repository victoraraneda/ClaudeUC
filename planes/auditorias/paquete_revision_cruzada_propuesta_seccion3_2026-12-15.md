# Respuestas anónimas de los cinco auditores (orden barajado A-E) · Propuesta «sección 3» de tipos de silver_dev (15-dic-2026)
Paquete original: `planes/auditorias/paquete_consejo_propuesta_seccion3_2026-12-15.md`. Resumen fiel de cada respuesta.

## Auditor A
1. CRÍTICO: `decision_data` vacía en 350/350; sin responsable, criterio, plazo ni aprobador; entregar la lista sin decisiones delega la decisión a Ingeniería.
2. CRÍTICO: aprobación circular y sin criterio: «confianza» y «porcentaje_calza» sin umbral ni definición; sin regla de corte entre aplicar, revisar o excluir; los pre-chequeos salen de la misma lectura.
3. ALTO: alcance parcial sin criterio (350 columnas = 7 % de 4.954; 8 de 29 esquemas; 2.361 columnas sin propuesta en las mismas tablas; 36 siguen como texto con nombre de monto, fecha, correo o teléfono).
4. ALTO: incoherencia con la sección 3: 50 REVISAR sin regla; 15 «parece RUT pero el nombre no lo indica»; `dv` aparte en solo 3 tablas; una columna mal tipada; día/mes «confirmar»; zona horaria sin confirmar en 36 columnas; no hay columna para formato ni zona.
5. MEDIO: trazabilidad y versionado: sin versión, fecha de corte ni autor; archivo fuera de Git con correos reales en `ejemplos`.
6. MEDIO: reversibilidad y comunicación de fallos: no se define el destinatario del informe ni la tolerancia.

## Auditor B
1. CRÍTICO: «lista entregada» sin decisión (`decision_data` vacía): las reglas exigen una lista definitiva y esto es un borrador.
2. CRÍTICO: 50 REVISAR + 9 de confianza baja + 26 «numérico pero parece código o año» + 15 «parece RUT»: tipo no resuelto; aplicar la regla sería inventar; un código con ceros a la izquierda convertido a número pierde información.
3. ALTO: NUMERO: 47/114 con calce bajo 95 %, 9 bajo 50 %, mínimo 0 %; con «lo que no convierte va a NULL» habría NULL masivo; sin umbral de aceptación ni definición de «porcentaje_calza».
4. ALTO: contradicción interna: «100 % con $ o %» (6), «16 % con punto de miles; 45 % con coma de miles» (2) y «d/M/yyyy (confirmar día/mes)» (7) chocan con las reglas (formato explícito, sin mezclar).
5. ALTO: RUT: 54 columnas, solo 3 tablas con `dv`; la regla exige `dv` en la misma tabla y `rut_valido`; no dice cómo se crean ni si se separa por módulo 11; ¿las dos `dv` tienen su RUT asociado?
6. MEDIO: CORREO (60): «arreglo JSON hasta 78 elementos» implica `_adicionales`, pero no se dice qué columna principal ni dónde; no se menciona `correo_valido`.
7. MEDIO: `fecha_cierre_concurso_para_mail` marcada FECHA; otros conflictos nombre/tipo no revisados (solo hubo un chequeo por nombre).
8. MEDIO: 34 TIMESTAMP «ya tipadas» con zona horaria «confirmar».
9. MEDIO: cobertura: 7 %; 36 columnas de texto con nombre de monto, fecha, correo o teléfono sin propuesta; correos mixtos (`correo_y_telefono_gerente`) no cubiertos.
10. BAJO: circularidad: confianza, calce y notas salen de la misma lectura. No se informa el conteo de no convertidos ni se conserva el original.

## Auditor C
1. CRÍTICO: ceros a la izquierda y códigos como número (114 NUMERO; notas «parece código o año» y «parece RUT sin guion»); TRY_CAST a número destruye ceros y códigos; excluir esas ~45 columnas de NUMERO hasta decidir.
2. CRÍTICO: `decision_data` vacía; las notas «confirmar» sin resolver; la propuesta se entregaría como «lista» sin decisiones.
3. ALTO: NULL silencioso y no reversible; NUMERO con 47/114 bajo 95 %; sin definición de «porcentaje_calza»; sin conservar el valor original.
4. ALTO: ningún lector (Gold, vistas, jobs) identificado ni plan de aviso; STRING→número o fecha rompe uniones, CASE y comparaciones con texto.
5. ALTO: RUT: 54 columnas, solo 3 tablas con `dv`; dos columnas `dv` ambiguas entre tablas; verificar los 14 de confianza media y los 12 bajo 95 %.
6. MEDIO: fechas d/M/yyyy ambiguas (7); FECHA con 5 bajo 95 %.
7. MEDIO: arreglos JSON (~70 columnas, hasta 78 elementos): no se define su tipo; riesgo de clasificarlas como CORREO o REVISAR.
8. MEDIO: TELEFONO solo 4 columnas; `correo_y_telefono_gerente` sin propuesta; un conflicto nombre/tipo.
9. MEDIO: cobertura 7 % y 8 de 29 esquemas; pre-chequeos de la misma lectura.
10. BAJO: «100 % con $ o %» (6) y miles con coma/punto mezclados (2): separador ambiguo.

## Auditor D
1. CRÍTICO: no hay mecanismo de aplicación ni de comprobación: el paquete solo cubre la lista; sin prueba posterior por tipo ni criterio de aceptación (cuántos NULL nuevos son tolerables).
2. CRÍTICO: `decision_data` vacía; 50 REVISAR y 9 de confianza baja no son aplicables tal cual.
3. ALTO: pérdida silenciosa por NULL: calce bajo 95 % en 92 de 316 columnas; NUMERO con mínimo 0 %; sin definición ni destino del informe.
4. ALTO: reversibilidad: la regla no pide conservar el valor original ni cuarentena; convertir a NULL destruye el dato.
5. ALTO: formatos mezclados y ambigüedad: d/M/yyyy (7) y miles mixtos (2); un TRY_CAST fijo corrompe o anula cifras.
6. ALTO: zona horaria: 34 columnas tipadas «confirmar zona» y 2 ISO 8601; sin zona confirmada no se cumple la regla.
7. MEDIO: orden e idempotencia no definidos (limpieza de `$`, `%` y miles antes del cast; separar el RUT antes o después; recargar columnas ya tipadas).
8. MEDIO: sin detección de cambio de formato de la fuente ni pruebas negativas.
9. MEDIO: cobertura: 2.361 columnas sin propuesta; la lista no sirve como criterio general.
10. BAJO: los pre-chequeos son del mismo origen que la propuesta.

## Auditor E
1. CRÍTICO: el archivo fuente contiene correos reales de funcionarios y estudiantes, en Descargas y fuera de Git: tratamiento sin salvaguarda (finalidad, acceso, retención y borrado no definidos).
2. ALTO: los inválidos se conservan con `rut_valido` o `correo_valido` en falso; no se define quién los ve ni si el original inválido queda en claro; NULL silencioso: se informa «cuántos», no «cuáles».
3. ALTO: arreglos JSON de hasta 78 elementos (~70 notas) en `<nombre>_adicionales`: sin control de acceso ni enmascaramiento definidos; se multiplican correos de terceros.
4. ALTO: textos mixtos con correo y teléfono: 36 columnas de texto sin propuesta (`correo_y_telefono_gerente`, `formato_correo`) quedan fuera de limpieza y de enmascaramiento; cobertura de datos personales incompleta (350 de ~2.700 columnas de las mismas tablas).
5. MEDIO: RUT sin sufijo de dominio y `dv` en solo 3 tablas; 15 columnas «parece RUT, el nombre no lo indica» pueden contener RUT sin tratar.
6. MEDIO: sin etiquetado de sensibilidad (tags UC, Ley 21.719) por columna.
7. BAJO: `decision_data` vacía: nadie aprobó el tratamiento.

## Verificaciones del hilo principal (hechas antes de la revisión cruzada)
- De las 114 columnas NUMERO, **solo 1** (`numero_postulacion`) tiene valores con ceros a la izquierda (59 de 16.608); ninguna tiene forma de RUT en más del 90 % de sus valores.
- En 50 de las 114 columnas NUMERO, el calce reportado no coincide con «numérico simple»: **34 son arreglos JSON** (por ejemplo, `["1000"]`), 9 traen `$` o `%` y 7 otras (años de vigencia, tipo de cambio con miles).
