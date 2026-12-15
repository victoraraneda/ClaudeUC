# Consejo · Propuesta de Ingeniería: flujo del modelo, entrenamiento y evaluación (15-dic-2026)

Modo completo: 5 auditores y 5 revisores cruzados (mismo modelo, sin herramientas, solo el paquete) y veredicto del hilo principal. Paquete y resúmenes: `paquete_consejo_propuesta_modelo_2026-12-15.md` y `paquete_revision_cruzada_propuesta_modelo_2026-12-15.md`. Sin datos personales. **Límite:** el documento tiene 6 líneas y 2 diagramas, y el **diagrama 1 es ilegible** (no se usó para ningún hallazgo).

## 0. Sentencia
- **Como propuesta de dirección (usar BirdNET V2.4 para embeddings, clasificador local, validación experta y decisión «mantener o promover»): aprobar con cambios.** La idea es razonable y el flujo es el habitual.
- **Para ejecutarla (anotar, entrenar, comparar y promover un clasificador): detener hasta cerrar las condiciones C-1 a C-6.** Hoy faltan las definiciones que hacen válida la comparación con BirdNET.

## 1. Hallazgos confirmados (severidad que adopta el hilo principal)
| # | Sev. | Hallazgo | Evidencia |
|---|---|---|---|
| 1 | **Crítico (para ejecutar)** | **El test «reservado» no se fija antes de seleccionar y anotar.** La separación train/val/test está en la etapa 4, *después* de elegir los clips con scores de BirdNET (etapa 2) y anotarlos (etapa 3); la regla es «por archivo o día» (ambigua) y no menciona sitio, grabadora ni época. «Calibrar y comparar» no dice sobre qué partición. Riesgo de fuga espacial y de circularidad | Diagrama 2, etapas 2 a 4; texto de §1. Auditores A, B, C, E |
| 2 | **Crítico (para ejecutar)** | **Las etiquetas nacen de lo que BirdNET propone**: los clips para el experto salen de sus scores (histéresis y filtro de sitio y época). El clasificador aprende a imitarlo y la comparación favorece a BirdNET en recall. Los «fragmentos aleatorios» son **solo «fuera de detección»**, sin tamaño, estratificación ni ponderación definidos, por lo que no estiman recall ni prevalencia | Diagrama 2, etapa 2 («para detectar falsos negativos»). Auditores B, C, D, E |
| 3 | **Crítico (para ejecutar)** | **La regla de promoción no está definida**: «¿mejora con soporte suficiente?» (sin métrica, agregación por especie, margen ni mínimo de positivos) y «incierto» (sin criterio) | Diagrama 2, etapa 4. Auditores E, B, D, C |
| 4 | Alto | Sin intervalos de confianza ni prueba pareada; las ventanas de 3 s están correlacionadas dentro de archivo, día y sitio (usar remuestreo por bloques) y dos decisiones seguidas sobre los mismos datos (comparaciones múltiples por especie) | Ausente en §1 y §2. Auditor E |
| 5 | Alto | Falta el protocolo de anotación: quién anota, si ve los scores de BirdNET (sesgo de anclaje), doble anotación y acuerdo, y regla de negativos (ausencias no revisadas) | Etapa 3. Auditores D, B; revisor 4 (**agregado**) |
| 6 | Alto | Calibración y umbrales: no se dice sobre qué partición ni si BirdNET recibe el mismo ajuste; calibración con pocos positivos | Etapa 4. Auditores B, E |
| 7 | Alto | **El filtro de ocurrencia por sitio y época** (rama de detecciones) deja fuera a especies fuera de rango esperado; los fragmentos aleatorios lo evitan, pero con muy baja probabilidad de contener positivos. Sin fuente ni versión del filtro | Etapa 2. Auditores C, D. Hecho externo verificado: BirdNET filtra por ubicación y semana y actúa sobre las predicciones |
| 8 | Alto | **Riesgos de ciencia de datos que ningún auditor vio** (agregados por los revisores): deriva de dominio (sitio, época, micrófono, ruido de fondo), varias especies por ventana (multietiqueta), clase «otro» o sonido no objetivo, **línea base simple** (por ejemplo, regresión sobre los embeddings) y evaluación por episodio además de por ventana | Revisores 3, 4, 5 |
| 9 | Medio | Versionado y reversibilidad: el documento versiona el clasificador promovido y los almacenes (scores, embeddings, etiquetas) están dibujados, pero no dice versionar el filtro, los parámetros de histéresis ni la partición, ni qué pasa si cambia BirdNET. «Mantener BirdNET» da la reversión para la primera promoción; revertir una promoción está sin definir | Etapa 4. Auditor A (severidad rebajada) |
| 10 | Medio | Términos sin definir: histéresis, episodios y filtros de ocurrencia; nivel de etiqueta (intervalos frente a ventanas de 3 s) | §1. Auditores C, D |
| 11 | Medio | Costo de la anotación experta (horas), tamaño mínimo del test, responsable y calendario | §1. Revisores 1 y 5 (**agregado**) |
| 12 | Medio (**hilo principal**) | **Licencia:** el código de BirdNET es MIT, pero los modelos son CC BY-NC-SA 4.0 (no comercial; el uso de investigación y educación cuenta como no comercial) y, según su FAQ, los modelos entrenados con BirdNET quedan con los mismos términos. Confirmar que el uso en la UC es de investigación | Búsqueda del 15-dic; ver fuentes abajo |
| 13 | Bajo | Costo de almacenar los embeddings de 1.024 dimensiones por ventana de 3 s | Auditor A |

Hechos verificados: BirdNET V2.4 usa ventanas de 3 s y embeddings de 1.024 dimensiones; el filtro geográfico y semanal actúa sobre las predicciones (no se encontró fuente de que cambie los embeddings).

## 2. Discrepancias y calibración
- **Versionado y cambio de BirdNET (A1, A2: críticos):** los cuatro revisores lo ven exagerado (es ausencia de texto, no un defecto; el documento sí dibuja almacenes y versiona el clasificador). Se rebaja a **medio**.
- **Términos sin definir (C1: crítico):** es falta de definición en un borrador de 6 líneas, no un error metodológico. Se baja a **medio**, salvo «soporte suficiente», que pasa al hallazgo 3.
- **Circularidad y sesgo de selección (B2, E5, D1):** los revisores 2 y 3 los consideran los riesgos centrales. Se confirman como **críticos para ejecutar**.
- **Métrica y soporte (E1, E2):** hay desacuerdo (algunos revisores dicen que se definen en la especificación, no en la propuesta). Calibración adoptada: **alto para aceptar la idea, crítico para ejecutar**.

## 3. Descartados o rebajados
- **C5 (separación sugerida por el diagrama 1):** descartado: se basa en un diagrama ilegible, contra la regla del paquete.
- **«Sin versionado de ningún artefacto» (A1), «sin monitoreo» (A5) y costo de embeddings (A6):** inferencia por silencio; se mantienen solo como preguntas (hallazgos 9 y 13).
- **«Lo no revisado se trata como negativo» (D4):** el documento no lo dice; queda como pregunta (la regla de negativos no está definida).
- **«Los clips con contexto cruzan particiones» (B4, D7):** el diagrama separa por archivo o día y el documento no dice cómo se cortan los clips; queda como verificación, no como hecho.
- **E3 y E6 (bootstrap por bloques, comparaciones múltiples):** son buenas prácticas añadidas, no defectos del texto; se conservan como sugerencia en el hallazgo 4.

## 4. Condiciones para pasar a ejecución
- **C-1:** fijar el test antes de seleccionar y anotar (por sitio y grabadora, con zona de guarda entre particiones), con semilla y archivo de partición congelado.
- **C-2:** definir el muestreo de los clips a revisar (porción aleatoria **no condicionada a BirdNET**, estratificada por sitio, hora y época, con ponderación al estimar precisión y recall).
- **C-3:** definir métrica primaria (por especie y su agregación), margen mínimo de mejora, mínimo de positivos y de sitios o días independientes, y criterio de «incierto».
- **C-4:** protocolo de anotación (quién, cuántas personas, si ven los scores, acuerdo entre anotadores, regla de negativos y nivel de etiqueta).
- **C-5:** comparación justa: misma partición, mismo filtro y mismo ajuste de calibración para BirdNET y el clasificador, con intervalos de confianza por bloques.
- **C-6:** versión legible del diagrama 1 y definición de histéresis, episodios y filtro de ocurrencia, más un manifiesto de versiones (BirdNET, filtro, parámetros, partición, etiquetas).

## 5. Reparos, sugerencias y advertencias
- **Reparos:** el documento mezcla «propuesta» y «protocolo»; el diagrama 1 es ilegible; no hay responsables ni calendario.
- **Sugerencias:** empezar con una línea base simple sobre los embeddings; evaluar también por episodio; pedir un piloto pequeño con un test fijado antes de anotar; incluir una clase «otro»; decidir la política de especies sin soporte (por especie o en bloque).
- **Advertencias:** si se avanza sin C-1 y C-2, una «mejora» frente a BirdNET puede ser un artefacto de cómo se eligieron los clips; la licencia no comercial de los modelos debe confirmarse antes de cualquier uso fuera de investigación.

## 6. Decisiones que son de otra persona
- **Ingeniería:** cuándo y cómo se fija el test; métrica y umbrales; filtro de ocurrencia (¿también en la evaluación y en BirdNET?); cuántos fragmentos aleatorios y cómo se ponderan; qué significan histéresis y episodios; cómo se revierte una promoción; versión legible del diagrama 1.
- **Quien dirija el proyecto (Coordinador o Data Owner):** uso permitido por la licencia y presupuesto de horas de anotación experta.
- **Victor:** si se envían estas preguntas a Ingeniería.

*Fuentes: documentación de BirdNET-Analyzer (modelos, FAQ, README y PyPI); revisión del 15-dic.*
