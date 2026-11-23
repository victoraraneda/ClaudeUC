# VDP - cubo_spinoffs_pa  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: spinoff_uc
position:
  x: 0
  y: 0
description:
  text: Load data from a specified source, either a file, a table, or a managed cloud provider, into a Spark table.
  hash: 354953a2
previewCodeHash: 7c8e22fb744c883d
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793628099425
config:
  table_source:
    tableName: gold_dev.academico.spinoff_uc
checkpoint:
  mode: auto
input: []

---
id: sql_1
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 300
  y: 0
description:
  text: Select academic number, spin-off name, each associated technology, and year of constitution from spin-offs.
  hash: 3f36cde6
codegenHash: 93d0fe419523af76
updatedAt: 1793628152216
config:
  query: "SELECT\r

    rut_academico AS numero,\r

    nombre_spin_off AS nombre,\r

    explode(tecnologia_spin_off) AS tecnologia_asociada,\r

    anio_constitucion AS a_constitucion\r

    FROM gold_dev.academico.spin_offs"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
