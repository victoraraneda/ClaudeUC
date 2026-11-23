# Estadias_profesor_visitante  (Productos_Refinados)

id: source_7
template: source
templateVersion: 2.0.0
name: ref_pais
position:
  x: 780
  y: 900
description:
  text: Read all data from the table gold_dev.gobernanza.ref_pais.
  hash: 9a792c5b
previewCodeHash: 43fc766e046bb833
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: gold_dev.gobernanza.ref_pais
input: []

---
id: source_activity_instance_field_values
template: source
templateVersion: 2.0.0
name: activity_instance_field_values
position:
  x: 780
  y: 480
previewCodeHash: 4a2baa3516a5a510
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.portafolio.activity_instance_field_values
input: []

---
id: source_activity_instances
template: source
templateVersion: 2.0.0
name: activity_instances
position:
  x: 780
  y: 60
previewCodeHash: 6d56570513c0e128
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.portafolio.activity_instances
input: []

---
id: source_choice_rels
template: source
templateVersion: 2.0.0
name: choice_rels
position:
  x: 780
  y: 620
previewCodeHash: 6f40689b3d9de334
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.portafolio.choice_rels
input: []

---
id: source_choices
template: source
templateVersion: 2.0.0
name: choices
position:
  x: 780
  y: 760
previewCodeHash: 08c257b8ee2e6b1d
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.portafolio.choices
input: []

---
id: source_user_activity_rels
template: source
templateVersion: 2.0.0
name: user_activity_rels
position:
  x: 780
  y: 200
previewCodeHash: f8cbfea92bb71262
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.portafolio.user_activity_rels
input: []

---
id: source_users
template: source
templateVersion: 2.0.0
name: users
position:
  x: 780
  y: 340
previewCodeHash: da9f16f1871690a4
codegenHash: f9bd80fc93b51b62
config:
  table_source:
    tableName: silver_dev.portafolio.users
input: []

---
id: sql_0
template: sql
templateVersion: 1.0.0
name: Estadías como Profesor Visitante
position:
  x: 1085
  y: 460.5
description:
  text: Extract and transform academic activity data with associated user and institution details into a summarized portfolio view.
  hash: 3d831cbf
previewCodeHash: 6bf8830283b62dd0
codegenHash: 93d0fe419523af76
updatedAt: 1792430088436
config:
  query: "with portafolio_uar AS (\r

    \    SELECT *, ROW_NUMBER() OVER (PARTITION BY activity_instance_id ORDER BY updated_at DESC) AS rn\r

    \    FROM user_activity_rels\r

    \    WHERE discarded_at IS NULL\r

    ),\r

    portafolio_campos AS (\r

    \    SELECT\r

    \        activity_instance_id,\r

    \        MAX(CASE WHEN activity_field_id IN (177) THEN value END) AS nombre_actividad,\r

    \        MAX(CASE WHEN activity_field_id IN (178) THEN value END) AS id_institucion_receptora,\r

    \        MAX(CASE WHEN activity_field_id IN (180) THEN value END) AS fecha_inicio_estadia,\r

    \        MAX(CASE WHEN activity_field_id in(181) THEN value END) AS fecha_termino_estadia\r

    \    FROM activity_instance_field_values\r

    \    WHERE activity_field_id IN (177,178,180,181)\r

    \    GROUP BY activity_instance_id\r

    ),\r

    portafolio_pais AS (\r

    \    SELECT \r

    \        CAST(cr.primary_choice_id AS STRING) AS id_institucion_receptora,\r

    \        CAST(ch.id AS INT) AS pais_id,\r

    \        ch.value AS pais_institucion_receptora\r

    \    FROM choice_rels cr\r

    \    INNER JOIN choices ch \r

    \        ON cr.secondary_choice_id = ch.id\r

    \    WHERE ch.namespace_id = 37\r

    ),  \r

    pais_ref_portafolio AS (\r

    \    SELECT DISTINCT pais_id, pais_espanol, codigo_portafolio_academico\r

    \    FROM ref_pais\r

    \    WHERE codigo_portafolio_academico IS NOT NULL\r

    ),\r

    portafolio as (\r

    \    select distinct\r

    \    cast(ai.id as bigint) as activity_instance_id,\r

    \    \r

    \    REPLACE(SPLIT(u.rut, '-')[0], '.', '') AS rut_academico,\r

    \    REPLACE(SPLIT(u.rut, '-')[1], '.', '') AS dv_academico,\r

    \    cast(campos.nombre_actividad as string) as nombre_actividad,\r

    \    cast(c_inst.value as string) as institucion_receptora,\r

    \    COALESCE(prp.pais_espanol, CAST(rpi.pais_institucion_receptora AS STRING)) AS pais_institucion_receptora,\r

    \    cast(campos.fecha_inicio_estadia as date) as fecha_inicio_estadia,\r

    \    cast(campos.fecha_termino_estadia as date) as  fecha_termino_estadia,\r

    \    CAST(CASE\r

    \        WHEN campos.fecha_termino_estadia IS NULL THEN NULL\r

    \        ELSE DATEDIFF(campos.fecha_termino_estadia, campos.fecha_inicio_estadia)\r

    \        END AS INT) AS duracion_dias_estadia,\r

    \    CAST(case\r

    \        when ai.ownership_status = 0 THEN 'Sistema institucional'\r

    \        WHEN ai.ownership_status =1 THEN 'Académico'\r

    \        WHEN ai.ownership_status = 2 THEN 'DEPRECADO'\r

    \        WHEN ai.ownership_status = 3 THEN 'Gestor de datos' END AS STRING)\r

    \        AS ingresado_por,\r

    \    'Portafolio Académico' as fuente_origen,\r

    \    null AS fecha_creacion,\r

    \    null AS fecha_actualizacion,\r

    \    ai.created_at AS fecha_creacion_origen,\r

    \    ai.updated_at AS fecha_actualizacion_origen\r

    \    \r

    \    \r

    from activity_instances ai\r

    inner join portafolio_uar uar\r

    \    on ai.id = uar.activity_instance_id AND uar.rn = 1\r

    INNER JOIN users u \r

    \        ON uar.user_id = u.id\r

    INNER JOIN portafolio_campos campos \r

    \        ON campos.activity_instance_id = ai.id\r

    LEFT JOIN choices c_inst \r

    \        ON CAST(campos.id_institucion_receptora AS STRING) = CAST(c_inst.id AS STRING)\r

    \r

    LEFT JOIN portafolio_pais rpi\r

    \    ON CAST(campos.id_institucion_receptora AS STRING) = rpi.id_institucion_receptora\r

    LEFT JOIN pais_ref_portafolio prp\r

    \    ON rpi.pais_id = prp.codigo_portafolio_academico\r

    WHERE ai.activity_template_id IN (22)\r

    AND ai.is_local = 'false'\r

    )\r

    \r

    select\r

    activity_instance_id,\r

    sha2(concat_ws('|',nombre_actividad, institucion_receptora, pais_institucion_receptora,\r

    fecha_inicio_estadia, fecha_termino_estadia),256) AS huella_registro,\r

    rut_academico,\r

    dv_academico,\r

    nombre_actividad,\r

    institucion_receptora,\r

    pais_institucion_receptora,\r

    fecha_inicio_estadia,\r

    fecha_termino_estadia,\r

    duracion_dias_estadia,\r

    ingresado_por,\r

    fuente_origen,\r

    fecha_creacion,\r

    fecha_actualizacion,\r

    fecha_creacion_origen,\r

    fecha_actualizacion_origen\r

    from portafolio\r\n"
input:
  - node: source_activity_instances
    input_port: data
    output_port: data
  - node: source_user_activity_rels
    input_port: data
    output_port: data
  - node: source_users
    input_port: data
    output_port: data
  - node: source_activity_instance_field_values
    input_port: data
    output_port: data
  - node: source_choice_rels
    input_port: data
    output_port: data
  - node: source_choices
    input_port: data
    output_port: data
  - node: source_7
    input_port: data
    output_port: data

---
id: output_8
template: output
templateVersion: 4.0.0
name: gold_dev.academico.estadias_profesor_visitante
position:
  x: 1345
  y: 460.5
previewCodeHash: d45a53255b8fcf39
codegenHash: 3ffb65aedbea9b19
config:
  output_type: table
  catalog: gold_dev
  schema: academico
  table_name: estadias_profesor_visitante
  write_mode: overwrite
input:
  - node: sql_0
    input_port: data
    output_port: result
