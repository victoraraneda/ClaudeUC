# Mapeo de Exposición UC: registro de la reunión de arranque (2026-12-02)

Fuente: resumen y transcripción automática de la reunión (guardados en `reuniones/`, carpeta que no sube a GitHub). Este documento solo lleva el resumen, sin la transcripción. Es el primer insumo del proyecto de ciencia de datos del mapeo de exposición (ver `CLAUDE.md`, sección Proyectos de ciencia de datos). **Esta reunión no es la del lunes 30-11 sobre tags.**

## 1. De qué trata
Estimar a cuántas personas afectaría un evento catastrófico (el producto responde ante incidentes) cruzando eventos de fuentes externas (APIs mapeadas) con datos de estudiantes de Databricks. El producto concreto lo pide una solicitante del lado de negocio; el tipo de producto (un mapa accesible en Databricks o un entregable puntual) **está por consultar**.

## 2. Decisiones
| # | Decisión | Motivo dicho en la reunión | Quién |
|---|---|---|---|
| D-1 | Desarrollo **local** por ahora; la integración con Databricks se pospone | La iniciativa quedó en la siguiente tanda de priorización normal de Ingeniería; la ingesta oficial se prevé para marzo o después (la fecha puede variar, pero está dentro del plan) | Equipo; Ingeniería lo confirmó |
| D-2 | **No** reconstruir polígonos complejos: que las direcciones generen el polígono | Reducir complejidad y costos | Propuesta de Juan Ignacio; aceptada |
| D-3 | **Sin ingesta continua** de las APIs por ahora: base local de eventos con el histórico y volumen acotado | Los eventos son puntuales y no un flujo masivo; no se necesita ingesta constante para responder a incidentes | Juan Ignacio y Victor coinciden |
| D-4 | De Databricks solo se usa el **cruce con estudiantes**, con agregaciones; se descarga una tabla de datos agregados para cuantificar afectados | Con agregados basta para estimar personas | Juan Ignacio |
| D-5 | Trabajar en **GitHub**, revisar semana a semana las fuentes mapeadas y armar después un prototipo | Plazo estimado de menos de un mes | Equipo |
| D-6 | La participación de Ingeniería pasa a **opcional** hasta la etapa de ingesta | Priorización | Juan Ignacio; Ingeniería de acuerdo |

## 3. Acciones
| Quién | Acción | Estado |
|---|---|---|
| Ingeniería | Consultar a la jefatura si la ingesta debe hacerla necesariamente Ingeniería o si se puede avanzar con una alternativa local (limitación: la herramienta estándar de ingesta, sin cuenta del equipo; hay prueba gratuita de 7 días) | Por hacer |
| Juan Ignacio y **Victor** | Construir la base de datos local de eventos | Por hacer (durante este mes) |
| Juan Ignacio | Consultar a la solicitante qué producto necesita y comunicar la priorización y el plan en la reunión del lunes | Por hacer |
| Juan Ignacio | Crear el repositorio de GitHub y compartirlo | Por hacer |
| **Victor** | Explorar las fuentes de datos mapeadas y comunicar cuáles podrían usar | Por hacer |

## 4. Preguntas abiertas
1. ¿Qué producto necesita la solicitante: un mapa en Databricks accesible para cualquiera o un entregable puntual?
2. ¿Ingeniería exige que la ingesta pase por ellos, o se acepta la alternativa local?
3. **Gobierno de datos (no se habló en la reunión):** el cruce con datos de estudiantes y direcciones usa datos personales. Los agregados que se descarguen deben ser sin identificadores (sin RUT ni direcciones individuales); hay que acordar el nivel mínimo de agregación y dónde se guardan. Verificar con la clasificación de datos y la Ley 21.719 antes del prototipo.
4. ¿Qué se reutiliza del trabajo local cuando llegue la ingesta oficial (esquema, formatos)?

## 5. Lo que me toca a mí como apoyo de Victor
- Sin ejecutar nada: es un registro. Si quieres, preparo el plan de exploración de las fuentes mapeadas (qué evaluar de cada API: cobertura, historia, formato, licencia, frecuencia) y la lista de qué columnas del cruce con estudiantes se usarían, solo agregadas.
- Falta el pipeline de trabajo (etapas, entradas y salidas, responsables). Hay que armarlo con los acuerdos de arriba cuando me digas.
