# VDP - cubo_acuerdos_transferencia_pa  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: acuerdos_transferencia
position:
  x: 0
  y: 0
description:
  text: "Load data from a single configured source: file, table, or managed cloud service."
  hash: 4fa05253
previewCodeHash: 3d591bd59c9df1a3
codegenHash: f836ccce6b5bf6bc
updatedAt: 1793380996300
config:
  table_source:
    tableName: gold_dev.academico.acuerdos_transferencia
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
  text: Retrieve selected columns renamed for clarity from transfer agreements.
  hash: 1e0e5de3
previewCodeHash: 918aef2088e617f9
codegenHash: 93d0fe419523af76
updatedAt: 1793381035492
config:
  query: "SELECT\r

    \  rut_academico AS rut,\r

    \  nombre_tecnologia AS tecnologia,\r

    \  fecha_contrato,\r

    \  organizacion_licenciataria AS licenciatario,\r

    \  animo_retribucion_comercial AS animo_de_retribucion_comercial,\r

    \  exclusividad_acuerdo AS licencia_exclusiva,\r

    \  genero_investigador_principal AS genero_lider,\r

    \  tipo_propiedad_intelectual_licenciada AS activos_propiedad_intelectual_incluidos,\r

    \  fecha_vigente_hasta AS fecha_vigencia,\r

    \  vigencia,\r

    \  cantidad_patente_licenciada AS n_patentes,\r

    \  cantidad_derecho_autor_software_licenciado AS n_da_software,\r

    \  cantidad_knowhow_licenciado AS n_knowhow,\r

    \  cantidad_derecho_autor_licenciado AS cantidad_da,\r

    \  cantidad_variedad_vegetal_licenciada AS n_variedades_vegetales,\r

    \  cantidad_secreto_industrial_licenciado AS n_secreto_industrial,\r

    \  unidad_asociada AS facultad_1\r

    FROM acuerdos_transferencia"
checkpoint:
  mode: auto
input:
  - node: source_0
    input_port: data
    output_port: data
