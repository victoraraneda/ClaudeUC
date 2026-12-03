# Cargos unipersonales de gestión (ClickUp 86bae6bx2)

Fuente: lectura de ClickUp el 2026-12-02 (solo lectura). Sin valores de ejemplo, filas ni correos.

## 1. Identificación
- Nombre: Cargos unipersonales de gestión (nombre del producto en la spec: «Cargos Unipersonales»).
- Id: 86bae6bx2. Lista «Productos base». Creada 2026-06-12 por Vicente Quintero; última actualización 2026-12-02 00:39.
- Estado: **xplore silver**. Campo «Etapa del producto»: **Intake**.
- Tags: ninguno. Prioridad: Baja. Asignados de la tarea madre: ninguno. Fecha de vencimiento: ninguna.
- Tipo de producto: «Tabla base» (campo) / «Tabla» (texto de la Introducción). Tipo de trabajo: Producto de datos. Ciclo 5.
- Tabla Gold prevista (en la sección «Definición anterior»): `gold_dev.academico.cargos_unipersonales` y `gold_prod.academico.cargos_unipersonales`.
- Campos: Criticidad Alta; Nivel de gobernanza Sin evaluar; Nivel de calidad Sin evaluar; Formalidad responsable «De facto»; Dominio Académico; Data Owner «Pro Secretario/a General, SG»; Data Steward «Por definir»; Sistema de origen Portafolio Académico; Proyecto «Integración Portafolio Académico».

## 2. Responsables
Por sección de la spec: Introducción y Sección 1 Intake: Coordinador. Sección 2 Exploración Silver: Analista. La descripción no tiene secciones 3 a 8 con la plantilla nueva; solo la «Definición anterior» (flujo previo).

Subtareas (todas creadas 2026-12-01/02 por Vicente Quintero, todas con estado «intake», sin asignado, sin fecha de vencimiento):
| Subtarea | Estado | Asignado | Vencimiento |
|---|---|---|---|
| Intake | intake | nadie | no |
| Exploración Silver | intake | nadie | no |
| Especificación Gold | intake | nadie | no |
| Build | intake | nadie | no |
| QA DEV | intake | nadie | no |
| Documentación | intake | nadie | no |
| Gate GOBD | intake | nadie | no |
| QA PROD | intake | nadie | no |

Data Owner (tabla de la Intake): cargos con decreto: Pro Secretario/a General, SG; cargos sin decreto: «No definido formalmente» (autodeclarado por académicos). Data Steward: «Por definir» en ambos.

## 3. Contenido Intake y Exploración Silver
**Intake (completa en texto):**
- Pregunta de negocio: qué cargos unipersonales de gestión ha desempeñado cada académico UC, con qué decreto, vigencia y unidad asociada.
- Consumidor: DDA. Prioridad: Baja.
- Alcance: `activity_template_id = 89` de Portafolio Académico, solo `is_local = 0`; entra lo ingresado por el académico y por Secretaría General (columna `ingresado_por` derivada de `ownership_status`); fuera copias locales, comisiones UC y cargos externos; un registro por decreto; sin campos choice; unidad asociada es texto libre sin id, su reconciliación queda fuera de alcance; contiene RUT, acceso restringido (clasificación a definir en Spec).
- Hipótesis: granularidad = un decreto de nombramiento de un académico en un cargo; PK candidata `activity_instance_id` (compuesta con `rut_academico` si una instancia se vincula a más de un académico en `user_activity_rels`); supuestos a confirmar: una instancia = un decreto; una instancia = un académico; `ownership_status` solo 0, 1, 3; consistencia suficiente de texto libre; `fecha_termino` puede ser proyectada o nula. Campo candidato `vigencia_cargo` (BOOLEAN) a evaluar en Spec.
- «¿Exploración previa del sistema de origen existente?»: No.

**Exploración Silver (Sección 2): vacía.** Tabla de fuentes exploradas, tabla de columnas, granularidad detectada, cardinalidad relacional, anomalías y preguntas abiertas: todas sin contenido (solo la plantilla).

**Spec Gold (plantilla nueva): no existe.** Existe una «Definición anterior (flujo previo)» marcada «solo referencia histórica», con spec completa:
- Granularidad: un decreto de nombramiento; PK `activity_instance_id` (BIGINT).
- Fuentes Silver listadas (sin exploración): `activity_instances`, `activity_instance_field_values`, `activity_fields`/`fields`, `user_activity_rels`, `users`.
- Columnas: activity_instance_id, rut_academico (BIGINT), dv_academico, cargo, descripcion_cargo, facultad, instituto_o_escuela, departamento, fecha_inicio_cargo, fecha_termino_cargo, numero_decreto, ingresado_por, más cinco columnas de auditoría estándar. No incluye `vigencia_cargo`.
- Vocabulario `ingresado_por`: 0 Sistema institucional, 1 Académico, 3 Gestor de datos.
- QA: QA-01 completitud (lista de campos sin nulos), QA-02 unicidad PK, QA-03 vocabulario, QA-04 ownership_status 0/1/3 (reportar el 2), QA-05 término >= inicio, QA-06 fuente_origen fija, QA-07 varianza de volumen vs Silver <= 5%.
- Clasificación: Confidencial; tags por columna; acceso restringido al equipo DDC.

## 4. Qué falta para pasar a la etapa siguiente
- Para salir de «xplore silver» hacia «spec gold»: completar la Sección 2 (fuentes, columnas, granularidad, cardinalidad, anomalías, preguntas abiertas). Hoy está en blanco y sin analista asignado.
- Spec Gold con la plantilla nueva (identificación, fuentes, llaves, campos con clasificación de sensibilidad, vocabularios, RLS, column masking, QA): no existe; solo la definición del flujo previo.
- Data Steward por definir; Data Owner de cargos sin decreto no definido formalmente.
- Subtareas sin asignado ni fechas; todas en «intake».

## 5. Comentarios (tarea madre; las 8 subtareas no tienen comentarios)
Roles inferidos: Vicente Quintero = Coordinador (creador de la tarea); Ignacio Marín Rojas = analista que construyó; Patricio Alarcón Cozano = revisor/QA (rol inferido por el contenido; verificar). Ninguno de los comentarios tiene respuestas (reply_count 0).
1. 2026-07-02 13:50, Ignacio Marín Rojas: sube tabla a gold_dev para validación de Patricio Alarcón; `fecha_creacion_origen` y `fecha_actualizacion_origen` no están en las tablas originales; `fecha_creacion` y `fecha_actualizacion` pendientes. Sin asignar; sin resolver (no aplica).
2. 2026-07-02 21:36, Patricio Alarcón Cozano: revisión. Observaciones: rut es bigint y debería ser string; duplicados en PK, propone incorporar rut; `descripcion_cargo` y `departamento` con más de 80% de nulos, corroborar; corroborar mismatch entre `ownership_status` (silver) e `ingresado_por` (gold). Pendientes: solicitar todas las fechas; revisar término menor que inicio; consultar mínimos y máximos de `fecha_termino_cargo` como placeholders (1900-01-01 y 3000-12-31), dirigido a Vicente Quintero. Incluye link a un notebook. Sin asignar.
3. 2026-07-02 21:40, Vicente Quintero (Coordinador): responde: error suyo, el estándar del RUT es BIGINT; de acuerdo en rut como PK en muchas tablas de Portafolio pero aquí (cargos unipersonales) no tiene sentido más de un académico por registro, pide enviar casos para revisar; campos opcionales poco utilizados; pregunta cuál es el mismatch. Sin asignar.
4. 2026-07-02 22:09, Ignacio Marín Rojas: corrige observaciones. RUT queda BIGINT. 9 casos donde el mismo id apunta a 2 rut distintos; se acepta según comentario de Vicente. Mismatch: en 10 casos (13 originales, 3 eliminados por filtro) un `ownership_status` 0 pasaba a Académico por duplicados con 0 y 1; last_updated muestra al académico como fuente más reciente; decide dejar al Académico como owner en esos 10. Sin asignar.
5. 2026-07-02 22:49, Vicente Quintero: «Modifiqué ligeramente el orden de las columnas», pide atender. **Asignado a Ignacio Marín Rojas; resuelto (sí).**
6. 2026-07-03 13:40, Ignacio Marín Rojas: modificó el orden de columnas; pendiente validación de Patricio Alarcón. Sin asignar.
7. 2026-07-03 13:59, Patricio Alarcón Cozano: verifica correcciones; solo queda solicitar fechas a ingeniería e incorporar (las cuatro fechas), menciona a Victor Araneda e Ignacio Marín. Sin asignar.
8. 2026-07-13 14:22, Ignacio Marín Rojas: añade datos para `fecha_creacion_origen` y `fecha_actualizacion_origen`; `fecha_creacion` y `fecha_actualizacion` siguen pendientes; menciona a Vicente Quintero. Sin asignar.
9. 2026-07-13 20:04, Ignacio Marín Rojas: «Se solicita paso a prod». Sin asignar.

## 6. Hechos de contradicción o vacío (con fuente)
- La tarea está en estado «xplore silver» y etapa «Intake», pero los comentarios (2026-07-02 a 2026-07-13) describen una tabla ya subida a gold_dev, revisada y con paso a prod solicitado. Las subtareas fueron creadas el 2026-12-01/02, todas en «intake».
- La Sección 2 (Exploración Silver) está vacía, pese a que la tabla Gold fue construida y revisada en julio.
- No existe Spec Gold en la plantilla nueva; solo la definición del flujo previo.
- La definición anterior fija `rut_academico` BIGINT y PK solo `activity_instance_id`; la Intake admite PK compuesta si hay más de un académico por instancia; el comentario 4 reporta 9 casos donde el mismo id apunta a 2 rut distintos y «se acepta». La QA-02 de la definición anterior (sin duplicados en `activity_instance_id`) no se menciona como verificada en los comentarios.
- Comentario 2 dice que rut «debería ser string»; el comentario 3 aclara BIGINT; la definición anterior ya decía BIGINT.
- El campo candidato `vigencia_cargo` de la Intake no está en la lista de columnas de la definición anterior.
- La definición anterior lista Data Owner «No definido formalmente» y exige Data Steward asignado; el campo Data Steward dice «Por definir».
- Dos de las cuatro fechas de auditoría (`fecha_creacion`, `fecha_actualizacion`) figuran pendientes en el último comentario de estado (2026-07-13 14:22); no hay comentario posterior que lo cierre, salvo la solicitud de paso a prod 6 horas después.
- Los valores placeholder de fechas (1900-01-01, 3000-12-31) y los casos de término menor que inicio, consultados el 2026-07-02, no tienen respuesta registrada en los comentarios.
- Nivel de criticidad «Alta» con prioridad «Baja».
- Sin Data Steward ni analista asignado en la tarea madre ni en subtareas.
