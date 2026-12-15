# Paquete para el consejo · Propuesta de Ingeniería: flujo del modelo, entrenamiento y evaluación (15-dic-2026)

Sin datos personales. Fuente: el documento «Propuesta flujo del modelo, entrenamiento y evaluacion.docx» (6 líneas de texto y 2 diagramas), enviado por Ingeniería. Esta es una propuesta de **diseño de un flujo de aprendizaje automático para detección de especies en audios** (no es un producto Gold de la UC).

## 1. Texto del documento (literal)
- Título: «Propuesta: flujo del modelo, entrenamiento y evaluación».
- Subtítulo: «Idea de separación de dataset de entrenamiento, validación y evaluación».
- «Flujo completo: uso de BirdNET y re-entrenamiento de nuestro modelo».
- «BirdNET V2.4 – Genera embeddings de 1.024 dimensiones.»
- «Clasificador local desplegado – Utiliza esos embeddings para generar nuevos scores por especie.»
- «Postprocesamiento – Histéresis, episodios y filtros de ocurrencia.»
No hay más texto: no define datasets, especies, tamaños, métricas, umbrales, responsables ni calendario.

## 2. Diagrama 2 (legible; transcripción)
**Etapa 1 · Inferencia única.** «Audios originales» → «BirdNET V2.4 – ventanas de 3 s» → dos almacenes: «Scores por especie» y «Embeddings – 1.024 dimensiones».
**Etapa 2 · Postprocesamiento y selección.** Desde los scores: «Histéresis – episodios» → «Filtro de ocurrencia – sitio y época»; y en paralelo «Fragmentos aleatorios – fuera de detección» (con la nota «para detectar falsos negativos»). Ambos desembocan en «Clips con contexto para revisar».
**Etapa 3 · Validación experta.** «Escuchar audio original» → «Anotar especies e intervalos» → almacén «Etiquetas verificadas y segmentos».
**Etapa 4 · Entrenamiento y evaluación.** «Separar por archivo o día: train, val y test» → «Entrenar con embeddings y etiquetas» (los embeddings de la etapa 1 entran con una línea punteada) → «Calibrar y comparar con BirdNET» → decisión «¿Mejora con soporte suficiente?» (No o incierto → «Mantener BirdNET»; Sí → decisión «¿Confirma mejora en test reservado?»: No → «Mantener BirdNET»; Sí → «Promover y versionar clasificador»).

## 3. Diagrama 1 (resolución insuficiente: NO verificable)
Es un diagrama más pequeño y no se puede leer (texto ilegible). Se distinguen solo su estructura: un nodo de inicio, un bloque rojo y una decisión; un bloque morado («desarrollo/…del clasificador por dataset», con una decisión y nodos verdes); y un bloque azul («test independiente…») que termina en una decisión y un nodo final. Se debe pedir una versión de mayor resolución. Ningún hallazgo puede apoyarse en el texto de este diagrama.

## 4. Hechos externos que el hilo principal verificará (no asumir)
- BirdNET V2.4: ventanas de 3 s, embeddings de 1.024 dimensiones, scores por especie y filtro geográfico/semanal propio.
- Qué significa «histéresis» y «episodios» en este flujo (no están definidos en el documento).

## 5. Pregunta de auditoría
¿Es metodológicamente sólida esta propuesta, en particular (a) la separación de datos para entrenar, validar y evaluar, (b) la forma de generar las etiquetas, (c) la regla para promover el clasificador y (d) su operación y versionado? ¿Qué falta definir antes de aceptarla?

## 6. Chequeos permanentes adaptados a esta propuesta
1. ¿La «confirmación en test reservado» es real y no circular (el test reservado se define y se protege antes del entrenamiento y la calibración)?
2. Toda comparación con BirdNET debe hacerse sobre el mismo conjunto, con el mismo criterio de etiqueta y sin haber usado ese conjunto para elegir clips, umbrales o parámetros.
3. Reversibilidad: ¿se puede volver a BirdNET o a la versión anterior del clasificador?
4. Fallo parcial y replicabilidad: qué pasa si cambia BirdNET, el filtro de ocurrencia o los parámetros de postprocesamiento.
5. Calidad del paquete: lo que el documento no dice se marca «no definido», no se inventa.
