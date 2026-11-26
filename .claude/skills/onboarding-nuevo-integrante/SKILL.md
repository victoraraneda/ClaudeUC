---
name: onboarding-nuevo-integrante
description: Arma el plan de onboarding de un nuevo integrante del equipo de analistas con cuatro módulos (cultura UC y políticas, cómo abordar las tareas asignadas, cuándo escalar al Analista Senior y la metodología de trabajo), con primeras tareas, material y preguntas de comprobación. Úsala cuando el usuario diga "onboarding", "llega alguien nuevo", "prepara la bienvenida" o "plan para el nuevo analista". No gestiona accesos ni crea tareas en ClickUp.
---

# Onboarding de un nuevo integrante

Del traspaso al Analista Senior (2026-11-18): el Senior prepara el onboarding de los nuevos integrantes, con **acceso a la metodología, acompañamiento inicial y primeras tareas**.
Esta skill arma ese plan. Solo escribes el plan y el material; **no gestionas accesos, no creas ni comentas tareas en ClickUp, no escribes en Databricks.**
Nada de datos personales del nuevo integrante en archivos que se respalden: usa el rol o un código (por ejemplo, "analista nuevo, ingreso de diciembre"), no su nombre completo ni datos de contacto.

## Contenido del onboarding (definido por el usuario, 2026-11-26)
1. **Cultura UC, leve:** las políticas UC, a nivel de comprensión general, no de memorizar.
2. **Cómo abordar las tareas que se le asignen.**
3. **Cuándo escalar al Senior** (al usuario), con los criterios del módulo 3, confirmados.
4. **La metodología de trabajo.**

## Lecciones (leer antes y proponer después)
- **Antes de empezar:** lee [`LECCIONES.md`](LECCIONES.md).
- **Al terminar:** si aprendiste algo nuevo y verificable, propónselo al usuario y guárdalo **solo con su OK**.

## Pasos
1. **Pregunta lo que no está definido** (una sola ronda, corta): ¿perfil y experiencia previa de la persona (por ejemplo, SQL, Databricks, gobernanza)? ¿Fecha estimada de ingreso? ¿En qué dominio trabajará primero? ¿Quién lo acompaña además del Senior?
   **No supongas** estas respuestas (regla del usuario: si la orden no queda clara, confirma lo que estás asumiendo).
2. **Arma el plan** con los cuatro módulos de abajo. Las duraciones son una propuesta inicial; ajústalas según el perfil.
3. **Elige las primeras tareas** con la regla de abajo y muéstraselas al usuario antes de asignarlas (la asignación en ClickUp la hace él).
4. **Entrega** el plan como checklist y las preguntas de comprobación. Pregunta si quiere guardarlo como archivo; si lo guardas, que no lleve datos personales.
5. **Cierre de semana:** propón qué debe revisar el Senior con el nuevo (qué entendió, dónde dudó, qué escaló) y ajusta el plan.

## Módulos

### Módulo 1. Cultura UC y políticas (leve; propuesta: 1 hora, en la primera semana)
- Objetivo: que entienda **por qué** se protege la información, no que memorice documentos. Tres ideas: los datos personales y sensibles se protegen, el acceso se pide y se justifica (Evaluación de Pertinencia), y la clasificación de los datos manda.
- Políticas de referencia que aparecen en la lista *Políticas y Estándares* de ClickUp: privacidad, tratamiento y protección de datos, clasificación de datos, administración de accesos a la plataforma central de datos, interoperabilidad, consumo o tributación de datos al MDI, seguridad de la información y correo masivo.
  **Por verificar con el usuario: cuáles están vigentes y dónde están los documentos oficiales** (en ClickUp aparecen como tareas de revisión, no necesariamente como documentos finales).
- Ley 21.719 (protección de datos personales): contexto de por qué `gobernanza` tiene un modelo de protección de datos. Solo a nivel de idea general.
- Qué ve el nuevo y qué no: lo de nivel A (gobernanza) no lo decide un analista.

### Módulo 2. Cómo abordar las tareas asignadas (propuesta: 2 sesiones y una tarea piloto acompañada)
- **El recorrido de una tarea** en *Productos base*: intake, backlog, xplore silver, spec gold, build, qa dev, doc, gobd gate, paso a prod, qa prod, complete. Las vistas tienen su propio flujo (backlog, build, qa dev, paso a prod, entregada).
  El **carril rápido** (cambios que no vuelven al backlog ni a la exploración Silver, y retoman antes del QA de dev) lo define el Coordinador.
- **Cómo se construye un producto:** leer la spec de la tarea, explorar Silver, construirlo en Lakeflow Designer (nodos `source`, `sql` y `output`), con las convenciones de SQL, las columnas de auditoría al final y la salida en `gold_dev`.
- **Autochequeo antes de entregar:** nombres según la biblioteca de estándares, tipos, llave única, comparación contra la referencia, y que el VDP se pueda volver a ejecutar. Material: `contexto/INDICE.md`, `metodologia/estandares.md` y las skills `qa-producto-gold` y `contraste-tablas`.
- **Qué no hace jamás:** escribir en `*_prod`, traer filas con datos personales a un chat o a un archivo, ni ejecutar cambios sin confirmación (estándares E-07 y E-15).
- **Documentación y paso a producción:** quién hace qué (el paso a prod lo hace Ingeniería; el analista deja el VDP y su `job.json` y redacta el commit; la documentación se llena en Unity Catalog).

### Módulo 3. Cuándo escalar al Senior (se enseña el primer día y se practica en cada tarea)
**Criterios confirmados por el usuario el 2026-11-26** (el traspaso define qué escala el Senior al Coordinador, pero no qué escala el analista al Senior; estos son un reflejo de esos):
- No encuentra un estándar para el caso, o no está seguro de que aplique: **es "primera vez"; pregunta antes de decidir.**
- El caso toca datos personales o sensibles, una definición que afecta a otras unidades, una excepción o un estándar nuevo (nivel A): **no lo decide; lo lleva al Senior**, que lo levanta al Coordinador.
- Siente que no llegará al plazo, o la tarea se atrasa: avisa **apenas lo note**, no al vencer.
- Un bloqueo que depende de otra área y lleva más de 3 días hábiles.
- Un solicitante o una jefatura le pide cambiar la prioridad o el alcance: **no lo negocia; lo deriva al Senior.**
- Un "cambio menor" que termina tocando la lógica: pasa a nivel B y se revisa.
- Cualquier cosa que implique escribir en producción o compartir datos personales: **se detiene y consulta.**
**Regla de apoyo:** la primera vez se pregunta; las siguientes se aplica el estándar y se **registra la decisión en la tarea, en 3 a 5 líneas** (contexto, estándar aplicado, decisión, alternativa descartada). Ver `registro-decision-tecnica`.
No se espera que el nuevo adivine: escalar a tiempo es parte del trabajo bien hecho.

### Módulo 4. Metodología de trabajo (propuesta: lectura guiada de 1 hora y una sesión de preguntas, en la primera semana)
- **Biblioteca de estándares y glosario:** `metodologia/estandares.md` (carril rápido, Evaluación de Pertinencia, niveles A, B y C, y los estándares E-01 a E-16).
- **Niveles de revisión:** A la revisa el Coordinador, B el Senior (con muestreo del Coordinador) y C se resuelve con verificaciones automáticas y el autochequeo.
- **La daily:** formato fijo de cuatro líneas (avances, bloqueos, riesgos de plazo, para el Coordinador) y cómo se prepara su parte del seguimiento.
- **La regla de decisiones técnicas** y el registro en la tarea.
- **Cómo se agrega un estándar nuevo** y quién lo define (el Coordinador define el qué y el Senior el cómo).

## Accesos (por definir con el usuario)
No sé qué accesos se piden ni quién los gestiona. Pregúntalo y deja la lista solo cuando el usuario la confirme. Candidatos a verificar, **sin asumir**: ClickUp (listas y permisos), Databricks (acceso a `*_dev` y lectura de `gold_prod`; nunca escritura en `_prod`), el repositorio de VDP y sus carpetas de trabajo, y la carpeta de documentación.

## Primeras tareas
- Empieza con trabajo de **nivel C** (cambios menores sin tocar la lógica, un hotfix pequeño) bajo revisión del Senior, y avanza a nivel B cuando la persona maneje el autochequeo.
- Prefiere una tarea cuyo estándar esté documentado, para que practique "aplicar y registrar" antes de enfrentar una "primera vez".
- Una tarea piloto **acompañada**: el Senior revisa con comentarios que orientan, sin reescribir.

## Preguntas de comprobación (para cerrar cada módulo, no para evaluar)
1. ¿Qué datos de una tabla se consideran personales y quién decide qué nivel de protección requieren? *(módulo 1)*
2. ¿Qué etapas pasa una tarea de producto y quién hace el paso a producción? *(módulo 2)*
3. Una tabla de origen trae registros con identificador nulo. ¿Qué haces primero? *(módulo 3: buscar si hay estándar; si no, "primera vez")*
4. Un solicitante te pide agregar una columna con datos personales. ¿Qué haces? *(módulo 3: nivel A, no lo decides)*
5. ¿Cuál es el formato de la daily y qué va en cada línea? *(módulo 4)*
