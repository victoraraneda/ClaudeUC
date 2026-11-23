# v_nombramientos_historico  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: decretos
position:
  x: -370.92118072509766
  y: 81.30554962158203
description:
  text: Read data from a table named 'gold_dev.academico.decretos'.
  hash: f6ef40ab
previewCodeHash: 1ed45fc9112651b3
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793279848483
config:
  table_source:
    tableName: gold_dev.academico.decretos
checkpoint:
  mode: auto
input: []

---
id: sql_1
template: sql
templateVersion: 1.0.0
name: v_nombramientos_historico
position:
  x: 67.4105224609375
  y: 266.82984924316406
description:
  text: Select distinct approved or signed records with specified columns and create a unique key by combining three fields.
  hash: e059468d
previewCodeHash: a21989c32a3dd7a1
codegenHash: 93d0fe419523af76
updatedAt: 1793279892967
config:
  query: "select distinct\r

    cast(rut_academico as string) as rut_academico,\r

    cast(dv_academico as string   ) as dv_academico,\r

    cast(id_decreto as string) as id_decreto,\r

    cast(clase_nombramiento as string ) as clase_nombramiento,\r

    cast(estado_nombramiento as string) as estado_aprobacion_nombramiento,\r

    cast(categoria_academica as string) as categoria_academica,\r

    cast(planta_academica as string) as planta_academica,\r

    cast(unidad_academica as string ) as unidad_academica,\r

    cast(jerarquia_unidad_academica as string) as jerarquia_unidad_academica,\r

    cast(fecha_inicio_decreto as date) as fecha_inicio_decreto,\r

    cast(fecha_fin_decreto as date) as fecha_termino_decreto,\r

    cast(vigencia_por_fecha as string) as vigencia_decreto,\r

    --------llave----\r

    concat(rut_academico,'_',id_decreto,'_',unidad_academica) as id_Nombramientos_historico\r

    from decretos\r

    where estado_nombramiento in ('Aprobado Nivel III', 'Firmado') and (id_estado_nombramiento_compartido <> 3 or id_estado_nombramiento_compartido is null)"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
