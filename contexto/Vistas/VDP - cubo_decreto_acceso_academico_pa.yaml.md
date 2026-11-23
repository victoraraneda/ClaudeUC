# VDP - cubo_decreto_acceso_academico_pa  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: cubo_decreto_pa
position:
  x: -193.9000244140625
  y: 90.30000305175781
description:
  text: Read data from a table named 'gold_dev.views.cubo_decreto_pa'.
  hash: af2292db
previewCodeHash: ec865ea2365737d6
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793385441265
config:
  table_source:
    tableName: gold_dev.views.cubo_decreto_pa
checkpoint:
  mode: auto
input: []

---
id: sql_1
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 70.0999755859375
  y: 86.30000305175781
description:
  text: Combine main and secondary units with valid decree numbers.
  hash: e773b12b
previewCodeHash: 5132a1e9031ecf62
codegenHash: 93d0fe419523af76
updatedAt: 1793385464774
config:
  query: "with primaria as (\r

    select \r

    rut,\r

    numero_decreto,\r

    fecha_inicio,\r

    fecha_fin,\r

    unidad_principal as unidad\r

    from cubo_decreto_pa\r

    where \r

    numero_decreto is not null),\r

    secundaria as (\r

    select \r

    sec.rut,\r

    sec.numero_decreto,\r

    sec.fecha_inicio,\r

    sec.fecha_fin,\r

    unidad_secundaria as unidad\r

    from cubo_decreto_pa sec\r

    where unidad_secundaria is not null\r

    and numero_decreto is not null)\r

    select * from primaria\r

    union \r

    select * from secundaria"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
