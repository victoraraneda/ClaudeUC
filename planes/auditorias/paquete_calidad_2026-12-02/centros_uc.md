# Centros UC (ClickUp 86bae6az1)

Fuente: lectura de ClickUp el 2026-12-02 (solo lectura). Sin valores de ejemplo, filas ni correos.

## 1. Identificación
- Nombre: Centros UC. Id: 86bae6az1. Lista «Productos base». Creada 2026-06-12 por Vicente Quintero; última actualización 2026-11-23 21:44.
- Estado: **xplore silver**. Campo «Etapa del producto»: **Intake**.
- Tags: `ready_for_pull`. Prioridad: Baja. Asignados de la tarea madre: ninguno. Vencimiento: ninguno.
- Tipo de producto: «Tabla base». Tipo de trabajo: Producto de datos. Ciclo 5. Dominio Académico.
- Tabla Gold prevista: **no declarada** (no hay sección de Spec ni nombre técnico).
- Campos: Data Owner «Pro Secretario/a General, SG»; Data Steward «Por definir»; Sistema de origen Portafolio Académico; Proyecto «Integración Portafolio Académico»; Formalidad responsable «De facto»; Nivel de gobernanza y de calidad Sin evaluar. No tiene campo de criticidad con valor.

## 2. Responsables
- Introducción y Sección 1 Intake: Coordinador. Sección 2 Exploración Silver: Analista. La descripción no tiene secciones de Spec ni siguientes.
- Subtarea única: **Exploración Silver**, estado **complete**, asignada a **Karina Oportus Ortega** (también creadora), creada 2026-11-23 20:08, cerrada/actualizada 2026-11-23 21:44, sin fecha de vencimiento.
- No hay subtareas de Intake, Spec, Build, QA, Documentación ni Gate.

## 3. Contenido Intake y Exploración Silver
**Intake:**
- Pregunta: qué académicos participan en algún centro de investigación creado por la universidad y dependiente de la Vicerrectoría de Investigación, y con qué rol.
- Consumidor: DDA. Prioridad: Baja. Data Owner: Pro Secretario/a General, SG; Steward por definir.
- Alcance: 38 centros oficiales; Secretaría General informa solo a los directores; los demás roles los informan los académicos.
- Hipótesis: granularidad = participación (académico + centro + rol); PK candidata `activity_instance_id` + `rut_academico`, alternativa centro + rut + rol; supuestos: template único, un académico puede estar en varios centros y roles, centro en texto abierto con variantes, distinción director/otros reconocible por `ownership_status`, posible superposición de filas por director + rol autodeclarado, filtros fijos `activity_template_id` e `is_local = 0`.

**Exploración Silver (completada, generada 2026-11-23, template 85, 408 registros base, 4 campos):**
- Fuentes: `silver_dev.portafolio.activity_fields` (principal, filtro template 85) más activity_instances, activity_fields_namespaces, activity_groups, activity_instance_field_values, activity_kinds, activity_templates, users, user_activity_rels (complementarias). Nota: son tablas de `silver_dev`.
- Campos perfilados: `centro_uc`, `fecha_de_inicio`, `rol_del_academico_a`, `fecha_de_termino`, todos texto libre; solo término admite nulos (72, 17,65%). Cardinalidades: centro 261, inicio 263, rol 184, término 219. (Se omiten ejemplos.)
- Granularidad detectada: una fila = una participación (académico, centro, rol, periodo). PK `activity_instance_id + rut_academico` confirmada pero el RUT sobra (cada instancia tiene exactamente un usuario). PK alternativa centro + rut + rol descartada (20 combinaciones repetidas, 57 filas; solo 1 con mismas fechas). Hipótesis de template único confirmada, 1 valor por campo.
- Cardinalidad: académico a centro 1:N (169 en 1, 57 en 2, 12 en 3, 7 en 4, 1 en 5); centro a académico 1:N muy disperso (promedio 1,5; máximo 11; 187 de 242 nombres de centro con un solo académico); par académico+centro a rol: 339 con 1 rol, 12 con 2, 1 con 3.
- Origen: 295 registros por académico (1), 108 por gestor de datos (3), ninguno con 0. Los 108 con valor 3 tienen todos rol de dirección; 61 registros del académico también dicen «director» (la distinción no es exclusiva).
- Anomalías: centro en texto libre con 261 valores (242 normalizados) contra 38 oficiales, requiere tabla de equivalencias con el catálogo de la Vicerrectoría de Investigación; entidades que no son Centros UC (ANID/Milenio, externos, otras unidades, valor genérico); roles escritos dentro del campo centro y una descripción larga de proyecto; rol en texto libre (184 valores, 170 normalizados), 3 «No informado», roles que no corresponden a un centro; superposición de origen (1 académico director registrado por ambos orígenes, 1 director de SG con otro rol autodeclarado, repeticiones de periodos sucesivos de dirección); fechas: 86 sin término, 30 con término futuro (116 vigentes), 2 inicios anteriores a 1970 (uno 1900-01-01 aparente relleno), 1 término anterior al inicio, término máximo en 2226 (aparente error de tipeo); 5 copias locales excluidas.
- Preguntas abiertas para la Spec: «no hay».

**Spec Gold:** no existe (la descripción termina en la Sección 2).

## 4. Qué falta para pasar a la etapa siguiente
- La Exploración Silver tiene contenido y subtarea completa; falta que el estado de la tarea madre avance a «spec gold» (sigue en «xplore silver», etapa «Intake»).
- Falta toda la Spec Gold (identificación, fuentes, llaves, campos, vocabularios, clasificación, RLS, QA) y sus subtareas.
- Plantilla de Exploración: las tablas «Fuentes exploradas» y los perfiles existen, pero no hay tabla de «Tipo de dato real / % nulos» en el formato de la plantilla (se pegó un perfil generado).
- Pendientes de decisión de negocio sin registrar: tabla de equivalencias de centros con el catálogo oficial (¿quién la provee?), tratamiento de entidades que no son Centros UC, tratamiento de fechas anómalas.
- Data Steward por definir.

## 5. Comentarios
No hay comentarios en la tarea madre ni en la subtarea «Exploración Silver».

## 6. Hechos de contradicción o vacío (con fuente)
- «Preguntas abiertas para la Spec: no hay», pero la sección de anomalías describe varias decisiones sin resolver (tabla de equivalencias con el catálogo, entidades fuera de alcance, fechas anómalas, superposición director/rol autodeclarado).
- La Intake dice que Secretaría General informa solo a directores; la exploración halló 61 registros ingresados por académicos que también dicen «director» y 108 de SG que son todos de dirección.
- Las fuentes exploradas están en `silver_dev.portafolio`; la tarea no menciona `silver_prod`.
- La tarea tiene el tag `ready_for_pull` pero su estado es «xplore silver», etapa «Intake», y no hay Spec.
- Los 38 centros oficiales se citan en la Intake, pero no hay catálogo adjunto ni referencia al origen del catálogo.
- El perfil indica «Registros base: 408» mientras el análisis de cardinalidad menciona 295 + 108 = 403 por origen, y 5 copias locales excluidas (408 - 5 = 403; coherente solo si los 408 incluyen las copias locales; verificar).
- Karina Oportus Ortega figura como creadora y asignada de la subtarea; la Intake indica que la exploración es del rol Analista (consistente), pero no hay asignado en la tarea madre.
- Sin comentarios que documenten revisión o aprobación de la exploración.
