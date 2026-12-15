# Respuestas anónimas de los cinco auditores (orden barajado A-E) · Propuesta de flujo del modelo (15-dic-2026)
Paquete original: `planes/auditorias/paquete_consejo_propuesta_modelo_2026-12-15.md`. Resumen fiel de cada respuesta.

## Auditor A
1. CRÍTICO: sin versionado de ningún artefacto (audios, scores, embeddings, etiquetas, filtro de ocurrencia, parámetros de histéresis, partición); solo se versiona el clasificador promovido.
2. CRÍTICO: si cambia BirdNET (V2.4), embeddings, scores y comparaciones quedan inválidos y no hay plan de regeneración.
3. ALTO: partición «por archivo o día» sin semilla ni criterio de sitio o micrófono ni registro; riesgo de fuga.
4. ALTO: reversibilidad parcial: «Mantener BirdNET» solo como salida de decisión; volver a una versión previa no está definido.
5. ALTO: sin monitoreo posterior a la promoción, reentrenamiento ni deriva; el filtro de ocurrencia sin fuente ni versión.
6. MEDIO: costo y almacenamiento de los embeddings de 1.024 dimensiones por ventana de 3 s sin estimación.
7. MEDIO: responsables, calendario, «soporte suficiente» y métricas no definidos; el diagrama 1 es ilegible.

## Auditor B
1. CRÍTICO: unidad de separación ambigua («archivo o día»); dos archivos del mismo sitio y día o ventanas contiguas caen en train y test; no se menciona sitio, grabadora ni época.
2. CRÍTICO: fecha de fijación del test «reservado» no definida; la separación ocurre después de la selección de clips con scores de BirdNET, así que el test podría salir de los mismos clips sesgados.
3. ALTO: comparación con BirdNET no demostrablemente justa (etiquetas nacidas de clips sugeridos por BirdNET); «Calibrar y comparar» no dice si usa val o test ni si BirdNET se calibra igual.
4. ALTO: los clips «con contexto» pueden cruzar límites de ventana y de partición.
5. MEDIO: embeddings en «inferencia única»: sin fuga en sí, pero no se dice si el filtro o la selección usan estadísticas de todo el conjunto.
6. MEDIO: «soporte suficiente» y «mejora» no definidos; se puede ajustar hasta aprobar.
7. BAJO: anotadores y acuerdo entre ellos no definidos.

## Auditor C
1. CRÍTICO: términos operativos no definidos (histéresis, episodios, filtros de ocurrencia, soporte suficiente).
2. CRÍTICO: etiquetado sesgado por selección: los clips salen de BirdNET; los falsos negativos quedan subrepresentados; los fragmentos aleatorios sin tamaño ni estratificación.
3. ALTO: el filtro de ocurrencia por sitio y época, aplicado antes de anotar, elimina las detecciones fuera de rango esperado (especies raras o nuevas); sin fuente ni versión del filtro; no verificable si BirdNET usa el mismo filtro.
4. ALTO: separación «por archivo o día» ambigua; sin cuándo se fija el test; riesgo de circularidad.
5. ALTO: diagrama 1 ilegible; los bloques «desarrollo… por dataset» y «test independiente» sugieren una separación que el texto no explica.
6. MEDIO: ventanas de 3 s y 1.024 dimensiones coherentes entre texto y diagrama; una detección que cruza ventanas no tiene tratamiento.
7. MEDIO: faltan datasets, especies, métricas, umbrales de promoción, calibración y versionado.
8. BAJO: «Inferencia única» sin plan al cambiar BirdNET o los parámetros.

## Auditor D
1. CRÍTICO: sesgo de selección hacia BirdNET: el clasificador aprende a imitarlo y la comparación favorece a BirdNET en recall; el test debe incluir muestreo independiente de BirdNET.
2. CRÍTICO: falsos negativos no cubiertos; con especies raras, un muestreo aleatorio simple no contiene positivos ni estima recall; falta peso muestral.
3. ALTO: el filtro de ocurrencia excluye antes de revisar a las especies fuera de rango; verificar si también se aplica en la evaluación.
4. ALTO: ausencias no etiquetadas; lo no revisado se trata como negativo o queda sin definir.
5. ALTO: acuerdo entre anotadores, protocolo, número de expertos, doble anotación y adjudicación no definidos.
6. MEDIO: nivel de etiqueta inconsistente (intervalos frente a ventanas de 3 s y episodios).
7. MEDIO: los clips con contexto pueden contaminar train y test.
8. MEDIO: sin mínimo de ejemplos por especie; «soporte suficiente» sin definir.
9. BAJO: diagrama 1 ilegible.

## Auditor E
1. CRÍTICO: métrica de «mejora» no definida (AP, F1, recall a precisión fija; agregación macro o micro; margen mínimo).
2. CRÍTICO: «soporte suficiente» no cuantificado; sin mínimo de positivos por especie ni por partición; regla para especies sin soporte.
3. ALTO: sin intervalos de confianza ni prueba pareada; las ventanas están correlacionadas dentro del archivo, día y sitio (usar bootstrap por bloques).
4. ALTO: sesgo de muestreo de las etiquetas que afecta la métrica; el recall solo se estima con los fragmentos aleatorios, de tamaño no definido; usar ponderación inversa.
5. ALTO: circularidad no excluida: «Calibrar y comparar» no dice sobre qué partición; fijar el test antes de seleccionar clips, calibrar o elegir umbrales y evaluarlo una sola vez; separar por sitio.
6. MEDIO: dos decisiones secuenciales sobre los mismos datos (comparaciones múltiples por especie).
7. MEDIO: «incierto» no definido.
8. MEDIO: calibración y umbrales por especie no definidos; BirdNET debería recibir el mismo ajuste.
9. BAJO: desbalance y anotadores múltiples no definidos.
