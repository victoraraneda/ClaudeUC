# Plan de exploración de fuentes: Mapeo de Exposición UC

2026-12-02 · Victor Araneda · Borrador, sin ejecutar nada · Parte de `planes/mapeo_exposicion_uc_2026-12-02.md` (acción de Victor: «explorar las fuentes mapeadas y comunicar cuáles podrían utilizar»)

**Lo que NO sé y debo pedir:** cuáles son las fuentes que el equipo ya mapeó. No están en el repositorio ni en la reunión. Este plan deja la ficha lista; la lista de fuentes la trae Victor o Juan Ignacio. No invento fuentes.

## 1. Qué hay que decidir al final
Para cada fuente: **usar, usar con reparos o descartar**, y comunicarlo al equipo en la reunión del lunes. Se busca poder responder: ¿cuántas personas de la UC (estudiantes) estuvieron en la zona de un evento?

## 2. Ficha por fuente (una por API o fuente de datos)
| Campo | Qué anotar |
|---|---|
| Nombre y dueño | Quién la publica y si es oficial |
| Qué evento mide | Sismo, incendio, inundación, otro |
| Acceso | API, descarga, formato (JSON, CSV, geojson), autenticación, límites de uso |
| Cobertura geográfica | País, regiones, resolución |
| Historia disponible | Desde qué fecha y con qué huecos |
| Frecuencia de actualización | Tiempo real, diaria, manual |
| Campos clave | Fecha y hora, ubicación (punto, polígono o comuna), magnitud o intensidad, identificador del evento |
| Volumen | Filas por año y tamaño del histórico (la reunión supone que es pequeño: **medirlo**) |
| Calidad | Duplicados, nulos, cambios de definición en el tiempo, reglas de revisión |
| Licencia y condiciones | Si se puede almacenar y redistribuir |
| Estabilidad | ¿La API cambia o se cae? ¿Hay documentación? |
| Costo | Gratis o de pago |
| Recomendación | Usar / usar con reparos / descartar, y por qué |

## 3. Pasos de la exploración (en este orden)
1. **Recibir la lista** de fuentes mapeadas y su documentación.
2. **Prueba de contacto** con cada una, solo lectura: pedir una muestra pequeña de eventos y guardar solo el esquema y el conteo, no archivos pesados.
3. **Llenar la ficha** de cada fuente y medir el volumen del histórico.
4. **Cruzar entre fuentes:** ¿un mismo evento aparece en varias y con qué diferencias (fecha, magnitud, ubicación)? Definir cuál es la fuente de verdad por tipo de evento.
5. **Comparar con la necesidad de negocio:** ¿alcanzan para el producto que pida la solicitante (mapa o entregable puntual)?
6. **Informe breve** con la recomendación por fuente y las dudas abiertas.

## 4. La parte de estudiantes (cruce con Databricks)
- **Qué se necesitaría:** una ubicación por estudiante (la dirección, a nivel de comuna o zona) y la fecha en que estaba vigente. Hay que **verificar** qué tablas Gold traen dirección y cuál es la vigente (existe el pendiente P-01: `personas` debe mantener dirección y nacionalidad). No se consultó nada todavía.
- **Regla propuesta (por confirmar con Gobierno):** al local solo se descargan **agregados**, por ejemplo cantidad de estudiantes por comuna o zona y fecha de corte, **sin RUT, nombre ni dirección exacta**. Para zonas con pocas personas, suprimir o agrupar (umbral mínimo propuesto: 5, **verificar** con la política de la UC).
- **Dónde se guardan** los agregados y quién accede: pregunta abierta para Gobierno de datos y la Ley 21.719.
- El cruce y las agregaciones se hacen en Databricks, con tu usuario y en solo lectura, y solo los conteos salen del workspace.

## 4b. Base local de eventos (con Juan Ignacio)
- La reunión mencionó una base local liviana para el histórico; **la tecnología (por ejemplo DuckDB) la decide el equipo**.
- Qué debería tener la tabla de eventos: identificador, fuente, tipo, fecha y hora, ubicación o polígono simplificado, magnitud, fecha de descarga y versión de la fuente.
- El código y los datos viven en el GitHub que creará Juan Ignacio. Los datos de estudiantes no van al repositorio.

## 5. Pipeline propuesto (etapas, entradas y salidas, responsables)
| Etapa | Entrada | Salida | Responsable |
|---|---|---|---|
| 1. Explorar fuentes | Lista de fuentes mapeadas | Fichas y recomendación por fuente | Victor |
| 2. Definir esquema de eventos | Fichas | Esquema de la base local | Victor y Juan Ignacio |
| 3. Construir la base local | Fuentes elegidas | Base con el histórico | Juan Ignacio y Victor |
| 4. Definir el cruce | Esquema y política de agregación | Consulta de agregados en Databricks | Victor (con Gobierno) |
| 5. Prototipo | Base local y agregados | Primer resultado: personas por evento y zona | Equipo |
| 6. Producto final | Lo que pida la solicitante | Mapa o entregable puntual | Por definir |
| 7. Paso a ingesta oficial | Producto validado | Ingesta en Databricks por Ingeniería (marzo o después) | Ingeniería |

## 6. Registro de decisiones (para dejar respaldo)
Por cada decisión: qué se decidió, por qué y quién. Las seis de la reunión ya están en `planes/mapeo_exposicion_uc_2026-12-02.md`. Las nuevas se agregan ahí.

## 7. Lo que necesito de ti
1. **La lista de fuentes mapeadas** y su documentación (¿dónde está?).
2. ¿Quién es la solicitante y qué producto pidió, si ya se sabe?
3. ¿Quieres que consulte en Databricks, solo lectura, qué tablas tienen dirección de los estudiantes y su cobertura?
4. ¿Consultamos con Gobierno el umbral de agregación antes de cruzar?
