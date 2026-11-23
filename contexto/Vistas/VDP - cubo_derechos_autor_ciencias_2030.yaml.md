# VDP - cubo_derechos_autor_ciencias_2030  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: derechos_autor
position:
  x: 764
  y: 366
description:
  text: Read data from a specified table.
  hash: 68a9e917
previewCodeHash: b868eb5c30e43cba
codegenHash: d4320a4d29458ff7
updatedAt: 1794335242929
config:
  table_source:
    tableName: gold_dev.academico.derechos_autor
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: decretos
position:
  x: 764
  y: 511
description:
  text: Read data from the gold_dev.academico.decretos table.
  hash: ad7bc363
previewCodeHash: 8a0fd9bd1ba60e31
codegenHash: d4320a4d29458ff7
updatedAt: 1794335247584
config:
  table_source:
    tableName: gold_dev.academico.decretos
checkpoint:
  mode: auto
input: []

---
id: sql_2
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 1024
  y: 440
description:
  text: Combine academic rights data with decrees for specific academic units with active decrees.
  hash: 93f4655f
previewCodeHash: 7f40df86de2ac9ae
codegenHash: 93d0fe419523af76
updatedAt: 1794335264385
config:
  query: "SELECT\r

    da.rut_academico AS rut,\r

    da.titulo_obra AS titulo_de_la_obra,\r

    da.categoria_producto_protegido AS categoria,\r

    da.numero_registro_derecho_autor AS n_registro,\r

    da.fecha_registro_derecho_autor AS fecha_de_registro,\r

    da.unidad_principal AS facultad_principal,\r

    da.unidades_instituciones_secundarias AS facultades_instituciones_secundarias\r

    FROM gold_dev.academico.derechos_autor da\r

    INNER JOIN gold_dev.academico.decretos d\r

    ON da.rut_academico = d.rut_academico\r

    WHERE d.id_unidad_academica IN (11, 12, 2, 3, 6, 8, 10, 23) AND d.fecha_fin_decreto > GETDATE()"
checkpoint:
  mode: auto
input:
  - node: source_1
    input_port: data
    output_port: data
  - node: source_0
    input_port: data
    output_port: data
