# VDP - cubo_acuerdos_transferencia_ciencias_2030  (Vistas)

id: source_0
template: source
templateVersion: 3.0.0
name: decretos
position:
  x: 764
  y: 366
description:
  text: Read the entire 'gold_dev.academico.decretos' table.
  hash: ebb2d987
previewCodeHash: 722a1e4417800a13
codegenHash: d4320a4d29458ff7
updatedAt: 1794314686768
config:
  table_source:
    tableName: gold_dev.academico.decretos
checkpoint:
  mode: auto
input: []

---
id: source_1
template: source
templateVersion: 3.0.0
name: acuerdos_transferencia
position:
  x: 764
  y: 511
description:
  text: Read data from the specified table 'gold_dev.academico.acuerdos_transferencia'.
  hash: b0867fb3
previewCodeHash: c30fac260309cada
codegenHash: d4320a4d29458ff7
updatedAt: 1794314698057
config:
  table_source:
    tableName: gold_dev.academico.acuerdos_transferencia
checkpoint:
  mode: auto
input: []

---
id: sql_2
template: sql
templateVersion: 1.0.0
name: construccion_vista
position:
  x: 1086.0732938082213
  y: 434.7385247498995
description:
  text: Retrieve all records from the acuerdos_transferencia table.
  hash: dbbd578f
previewCodeHash: 3049a2c5a90f6fab
codegenHash: 93d0fe419523af76
updatedAt: 1794314719642
config:
  query: "SELECT\r

    act.rut_academico AS rut,\r

    act.nombre_tecnologia AS tecnologia,\r

    act.fecha_contrato,\r

    EXPLODE(act.organizacion_licenciataria) AS licenciatario,\r

    LOWER(act.animo_retribucion_comercial) AS animo_de_retribucion_comercial,\r

    LOWER(act.exclusividad_acuerdo) AS licencia_exclusiva,\r

    act.genero_investigador_principal AS genero_lider,\r

    ARRAY_JOIN(act.tipo_propiedad_intelectual_licenciada, '; ') AS tipo_propiedad_intelectual,\r

    act.fecha_vigente_hasta AS fecha_vigencia,\r

    act.vigencia,\r

    CASE\r

    \    WHEN act.tipo_propiedad_intelectual_licenciada IS NULL THEN 0\r

    \    WHEN ARRAY_CONTAINS(act.tipo_propiedad_intelectual_licenciada, 'Sin Regsitro PI') AND SIZE(act.tipo_propiedad_intelectual_licenciada) = 1 THEN 0\r

    \    ELSE SIZE(FILTER(act.tipo_propiedad_intelectual_licenciada, x -> x != 'Sin Regsitro PI'))\r

    \  END AS n_patentes,\r

    act.cantidad_derecho_autor_software_licenciado AS n_da_software,\r

    act.cantidad_knowhow_licenciado AS n_knowhow,\r

    act.cantidad_derecho_autor_licenciado AS cantidad_da,\r

    act.cantidad_variedad_vegetal_licenciada AS n_variedades_vegetales,\r

    act.cantidad_secreto_industrial_licenciado AS n_secreto_industrial,\r

    ARRAY_JOIN(act.unidad_asociada, '; ') AS facultad_1\r

    FROM gold_dev.academico.acuerdos_transferencia act\r

    WHERE act.rut_academico IN (\r

    \    SELECT d.rut_academico\r

    \    FROM gold_dev.academico.decretos d\r

    \    WHERE d.fecha_fin_decreto > GETDATE() AND d.id_unidad_academica IN (11, 12, 2, 3, 6, 8, 10, 23)\r

    )"
checkpoint:
  mode: auto
input:
  - node: source_1
    input_port: data
    output_port: data
  - node: source_0
    input_port: data
    output_port: data
