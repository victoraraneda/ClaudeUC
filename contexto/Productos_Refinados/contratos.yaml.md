# contratos  (Productos_Refinados)

id: source_0
template: source
templateVersion: 2.0.0
name: current_job
position:
  x: 1124.5
  y: 406
description:
  text: Load all data from the table current_job.
  hash: c79bcb27
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.buk.current_job
input: []

---
id: source_1
template: source
templateVersion: 2.0.0
name: employees_job
position:
  x: 1122.5
  y: 255
description:
  text: Read all data from the employees_job table.
  hash: 2200a8f3
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.buk.employees_job
input: []

---
id: source_2
template: source
templateVersion: 2.0.0
name: employees
position:
  x: 1125.5
  y: 553
description:
  text: Load all data from the employees table.
  hash: 6c19f155
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.buk.employees
input: []

---
id: source_3
template: source
templateVersion: 2.0.0
name: employees_jobs_by_id
position:
  x: 1119.5
  y: 690
description:
  text: Load all data from the employees_jobs_by_id table.
  hash: a57e8321
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.buk.employees_jobs_by_id
input: []

---
id: source_4
template: source
templateVersion: 2.0.0
name: areas_by_id
position:
  x: 1119.5
  y: 836
description:
  text: Read all data from the 'silver_dev.buk.areas_by_id' table.
  hash: c1f1f27a
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.buk.areas_by_id
input: []

---
id: sql_e7f8a9b0
template: sql
templateVersion: 1.0.0
name: numero_modificacion_contrato
position:
  x: 1612.3158693790792
  y: 635.6963473740146
description:
  text: Count distinct update times per contract ID from employees and current jobs, including jobs not in employees_job.
  hash: f52a45a4
previewCodeHash: 88eb3dc1bcc07646
codegenHash: 93d0fe419523af76
previewMode: "1000"
config:
  query: |
    SELECT
      CAST(id_contrato AS BIGINT) AS id_contrato,
      COUNT(DISTINCT fecha_actualizacion_silver) AS numero_modificacion
    FROM (
      SELECT job_id AS id_contrato, fecha_actualizacion_silver
      FROM employees_job
      WHERE job_id IS NOT NULL

      UNION ALL

      SELECT id AS id_contrato, fecha_actualizacion_silver
      FROM current_job
      WHERE id IS NOT NULL
        AND id NOT IN (
          SELECT DISTINCT job_id
          FROM employees_job
          WHERE job_id IS NOT NULL
        )
    )
    GROUP BY id_contrato
input:
  - node: source_1
    input_port: data
    output_port: data
  - node: source_0
    input_port: data
    output_port: data

---
id: sql_a3b4c5d6
template: sql
templateVersion: 1.0.0
name: contract_list_cont_princ
position:
  x: 1610.695605248446
  y: 450.0932238532045
description:
  text: Combine and deduplicate job and employee data to identify active contracts with priority on main contracts.
  hash: 98033fc8
previewCodeHash: 6360314022878d79
codegenHash: 93d0fe419523af76
updatedAt: 1793803506726
previewMode: "1000"
config:
  query: |
    WITH dedup_current_job AS (
      SELECT *
      FROM (
        SELECT
          *,
          ROW_NUMBER() OVER (PARTITION BY id ORDER BY fecha_actualizacion_silver DESC) AS rn
        FROM current_job
      )
      WHERE rn = 1
    ),

    dedup_employees AS (
      SELECT *
      FROM (
        SELECT
          *,
          ROW_NUMBER() OVER (PARTITION BY employee_id ORDER BY fecha_actualizacion_silver DESC) AS rn
        FROM employees
      )
      WHERE rn = 1
    ),

    contract AS (
      SELECT
        ejob.employee_rut,
        e.active_since,
        ejob.active_until,
        ejob.start_date,
        ejob.end_date,
        e.code_sheet,
        e.status,
        ejob.fecha_actualizacion_silver,
        ejob.id
      FROM dedup_current_job ejob
      LEFT JOIN dedup_employees e
        ON ejob.employee_id = e.employee_id
    ),

    contract_2 AS (
      SELECT
        COALESCE(ejobid.employee_rut, ejob.employee_rut) AS employee_rut,
        e.code_sheet,
        COALESCE(ejobid.job_id, ejob.id) AS id,
        CASE
          WHEN ejobid.contract_type IS NOT NULL AND ejob.contract_type IS NOT NULL
            THEN CASE
              WHEN ejobid.fecha_actualizacion_silver >= ejob.fecha_actualizacion_silver THEN ejobid.contract_type
              ELSE ejob.contract_type
            END
          ELSE COALESCE(ejobid.contract_type, ejob.contract_type)
        END AS tipo_contrato,
        COALESCE(ejobid.fecha_actualizacion_silver, ejob.fecha_actualizacion_silver) AS fecha_actualizacion_1,
        CASE
          WHEN LEAST(
            COALESCE(CAST(
              CASE
                WHEN tipo_contrato IN ('Fijo', 'Indefinido')
                  AND COALESCE(ejobid.end_date, ejob.end_date) IS NOT NULL
                THEN COALESCE(ejobid.end_date, ejob.end_date)
                ELSE COALESCE(ejobid.active_until, ejob.active_until, e.active_until)
              END AS DATE), DATE '2999-12-31'),
            COALESCE(CAST(
              CASE
                WHEN tipo_contrato = 'Indefinido' THEN '2999-12-31'
                WHEN tipo_contrato = 'Fijo'
                THEN COALESCE(ejobid.contract_finishing_date_1, ejob.contract_finishing_date_1)
                WHEN tipo_contrato = 'A honorarios'
                THEN COALESCE(ejobid.contract_finishing_date_1, ejob.contract_finishing_date_1, ejobid.end_date, ejob.end_date)
                ELSE COALESCE(ejobid.end_date, ejob.end_date)
              END AS DATE), DATE '2999-12-31')
          ) < GETDATE() THEN 0
          ELSE 1
        END AS es_vigente,
        COALESCE(ejobid.start_date, ejob.start_date) AS start_date,
        COALESCE(ejobid.end_date, ejob.end_date) AS end_date,
        COALESCE(ejobid.contract_finishing_date_1, ejob.contract_finishing_date_1) AS contract_finishing_date_1
      FROM employees_job ejobid
      FULL OUTER JOIN dedup_current_job ejob
        ON ejobid.job_id = ejob.id
        AND ejobid.employee_id = ejob.employee_id
      LEFT JOIN dedup_employees e
        ON COALESCE(ejobid.employee_id, ejob.employee_id) = e.employee_id
      QUALIFY ROW_NUMBER() OVER (
        PARTITION BY COALESCE(ejobid.job_id, ejob.id), COALESCE(ejob.employee_rut, e.employee_rut)
        ORDER BY COALESCE(ejobid.fecha_actualizacion_silver, ejob.fecha_actualizacion_silver) DESC
      ) = 1
    ),

    list_cont_princ AS (
      SELECT employee_rut, code_sheet, id, es_vigente, 1 AS def_contrato
      FROM (
        SELECT
          employee_rut,
          code_sheet,
          id,
          es_vigente,
          fecha_actualizacion_1,
          start_date,
          end_date,
          contract_finishing_date_1,
          ROW_NUMBER() OVER (
            PARTITION BY employee_rut
            ORDER BY
              CASE WHEN code_sheet = 'F1' THEN 1 WHEN code_sheet LIKE 'H%' THEN 2 END ASC,
              CASE WHEN code_sheet = 'F1' THEN fecha_actualizacion_1 END DESC,
              CASE WHEN code_sheet LIKE 'H%' THEN start_date END ASC,
              CASE WHEN code_sheet LIKE 'H%' THEN COALESCE(contract_finishing_date_1, end_date) END DESC
          ) AS rn
        FROM contract_2
        WHERE es_vigente = 1
          AND (code_sheet = 'F1' OR code_sheet LIKE 'H%')
      )
      WHERE rn = 1
    )

    SELECT * FROM contract
input:
  - node: source_0
    input_port: data
    output_port: data
  - node: source_1
    input_port: data
    output_port: data
  - node: source_2
    input_port: data
    output_port: data

---
id: sql_c1d2e3f4
template: sql
templateVersion: 1.0.0
name: contract_2
position:
  x: 2042.3386389043824
  y: 560.378741124862
description:
  text: Keep only the most recent job and employee records, combine contract information, select active contracts with specific codes, and keep the primary contract for each employee.
  hash: e2035e8e
previewCodeHash: 767317abbe6ac307
codegenHash: 93d0fe419523af76
updatedAt: 1793892613211
previewMode: "1000"
config:
  query: |
    WITH dedup_current_job AS (
      SELECT *
      FROM (
        SELECT
          *,
          ROW_NUMBER() OVER (PARTITION BY id ORDER BY fecha_actualizacion_silver DESC) AS rn
        FROM current_job
      )
      WHERE rn = 1
    ),

    dedup_employees AS (
      SELECT *
      FROM (
        SELECT
          *,
          ROW_NUMBER() OVER (PARTITION BY employee_id ORDER BY fecha_actualizacion_silver DESC) AS rn
        FROM employees
      )
      WHERE rn = 1
    ),

    contract_2 AS (
      SELECT
        COALESCE(ejobid.employee_rut, ejob.employee_rut) AS employee_rut,
        e.code_sheet,
        COALESCE(ejobid.job_id, ejob.id) AS id,
        CASE
          WHEN ejobid.contract_type IS NOT NULL AND ejob.contract_type IS NOT NULL
            THEN CASE
              WHEN ejobid.fecha_actualizacion_silver>= ejob.fecha_actualizacion_silver THEN ejobid.contract_type
              ELSE ejob.contract_type
            END
          ELSE COALESCE(ejobid.contract_type, ejob.contract_type)
        END AS tipo_contrato,
        COALESCE(ejobid.fecha_actualizacion_silver, ejob.fecha_actualizacion_silver) AS fecha_actualizacion_1,
        CASE
          WHEN LEAST(
            COALESCE(CAST(
              CASE
                WHEN tipo_contrato IN ('Fijo', 'Indefinido')
                  AND COALESCE(ejobid.end_date, ejob.end_date) IS NOT NULL
                THEN COALESCE(ejobid.end_date, ejob.end_date)
                ELSE COALESCE(ejobid.active_until, ejob.active_until, e.active_until)
              END AS DATE), DATE '2999-12-31'),
            COALESCE(CAST(
              CASE
                WHEN tipo_contrato = 'Indefinido' THEN '2999-12-31'
                WHEN tipo_contrato = 'Fijo'
                THEN COALESCE(ejobid.contract_finishing_date_1, ejob.contract_finishing_date_1)
                WHEN tipo_contrato = 'A honorarios'
                THEN COALESCE(ejobid.contract_finishing_date_1, ejob.contract_finishing_date_1, ejobid.end_date, ejob.end_date)
                ELSE COALESCE(ejobid.end_date, ejob.end_date)
              END AS DATE), DATE '2999-12-31')
          ) < GETDATE() THEN 0
          ELSE 1
        END AS es_vigente,
        COALESCE(ejobid.start_date, ejob.start_date) AS start_date,
        COALESCE(ejobid.end_date, ejob.end_date) AS end_date,
        COALESCE(ejobid.contract_finishing_date_1, ejob.contract_finishing_date_1) AS contract_finishing_date_1
      FROM employees_job ejobid
      FULL OUTER JOIN dedup_current_job ejob
        ON ejobid.job_id = ejob.id
        AND ejobid.employee_id = ejob.employee_id
      LEFT JOIN dedup_employees e
        ON COALESCE(ejobid.employee_id, ejob.employee_id) = e.employee_id
      QUALIFY ROW_NUMBER() OVER (
        PARTITION BY COALESCE(ejobid.job_id, ejob.id), COALESCE(ejob.employee_rut, e.employee_rut)
        ORDER BY COALESCE(ejobid.fecha_actualizacion_silver, ejob.fecha_actualizacion_silver) DESC
      ) = 1
    ),

    list_cont_princ AS (
      SELECT employee_rut, code_sheet, id, es_vigente, 1 AS def_contrato
      FROM (
        SELECT
          employee_rut,
          code_sheet,
          id,
          es_vigente,
          fecha_actualizacion_1,
          start_date,
          end_date,
          contract_finishing_date_1,
          ROW_NUMBER() OVER (
            PARTITION BY employee_rut
            ORDER BY
              CASE WHEN code_sheet = 'F1' THEN 1 WHEN code_sheet LIKE 'H%' THEN 2 END ASC,
              CASE WHEN code_sheet = 'F1' THEN fecha_actualizacion_1 END DESC,
              CASE WHEN code_sheet LIKE 'H%' THEN start_date END ASC,
              CASE WHEN code_sheet LIKE 'H%' THEN COALESCE(contract_finishing_date_1, end_date) END DESC
          ) AS rn
        FROM contract_2
        WHERE es_vigente = 1
          AND (code_sheet = 'F1' OR code_sheet LIKE 'H%')
      )
      WHERE rn = 1
    )

    SELECT * FROM list_cont_princ
input:
  - node: source_0
    input_port: data
    output_port: data
  - node: source_1
    input_port: data
    output_port: data
  - node: source_2
    input_port: data
    output_port: data
  - node: sql_e7f8a9b0
    input_port: data
    output_port: result
  - node: sql_a3b4c5d6
    input_port: data
    output_port: result

---
id: sql_f5a6b7c8
template: sql
templateVersion: 1.0.0
name: contrato
position:
  x: 2632.06851301687
  y: 564.1592191197974
description:
  text: Get the latest version of each employee's contract details, removing duplicates and filtering for active employees with valid IDs.
  hash: 66f51c6c
previewCodeHash: 87e02da36564a5f4
codegenHash: 93d0fe419523af76
updatedAt: 1792418463557
config:
  query: |
    WITH dedup_current_job AS (
      SELECT *
      FROM (
        SELECT *, ROW_NUMBER() OVER (PARTITION BY id ORDER BY fecha_actualizacion_silver DESC) AS rn
        FROM current_job
      )
      WHERE rn = 1
    ),

    dedup_employees AS (
      SELECT *
      FROM (
        SELECT *, ROW_NUMBER() OVER (PARTITION BY employee_id ORDER BY fecha_actualizacion_silver DESC) AS rn
        FROM employees
      )
      WHERE rn = 1
    ),

    dedup_boss AS (
      SELECT document_number, employee_id, employee_rut, fecha_actualizacion_silver
      FROM (
        SELECT *, ROW_NUMBER() OVER (PARTITION BY employee_id ORDER BY fecha_actualizacion_silver DESC) AS rn
        FROM employees
      )
      WHERE rn = 1
    ),

    dedup_areas AS (
      SELECT *
      FROM (
        SELECT *, ROW_NUMBER() OVER (PARTITION BY id ORDER BY fecha_actualizacion_silver DESC) AS rn
        FROM areas_by_id
      )
      WHERE rn = 1
    ),

    dedup_jobs_by_id AS (
      SELECT *
      FROM (
        SELECT *, ROW_NUMBER() OVER (PARTITION BY id ORDER BY fecha_actualizacion_silver DESC) AS rn
        FROM employees_jobs_by_id
      )
      WHERE rn = 1
    ),

    base AS (
      SELECT DISTINCT
        CAST(e.employee_id AS BIGINT) AS id_funcionario,
        CAST(
          CASE
            WHEN e.document_type = 'otro' THEN e.document_number
            WHEN e.document_type = 'rut' THEN e.employee_rut
          END AS BIGINT
        ) AS rut_funcionario,
        CASE
          WHEN e.document_type = 'otro' THEN NULL
          WHEN e.document_type = 'rut' THEN CAST(RIGHT(e.document_number, 1) AS STRING)
        END AS dv_funcionario,
        CAST(COALESCE(ejobid.job_id, ejob.id) AS BIGINT) AS id_contrato,
        CASE
          WHEN ejobid.contract_type IS NOT NULL AND ejob.contract_type IS NOT NULL
            THEN CASE
              WHEN ejobid.fecha_actualizacion_silver >= ejob.fecha_actualizacion_silver THEN ejobid.contract_type
              ELSE ejob.contract_type
            END
          ELSE COALESCE(ejobid.contract_type, ejob.contract_type)
        END AS tipo_contrato,
        COALESCE(
          SUBSTRING_INDEX(ejobid.estamento, '-', 1),
          SUBSTRING_INDEX(ejob.custom_estamento, '-', 1)
        ) AS id_estamento,
        COALESCE(
          SUBSTRING_INDEX(ejobid.estamento, '-', -1),
          SUBSTRING_INDEX(ejob.custom_estamento, '-', -1)
        ) AS estamento,
        CAST(COALESCE(ejobid.role_id, ejob.role_id) AS BIGINT) AS id_posicion_trabajo,
        CAST(COALESCE(ejobid.role_name, ejob.role_name) AS STRING) AS posicion_trabajo,
        CAST(COALESCE(ejobid.nivel, ejob.custom_nivel) AS STRING) AS nivel_posicion,
        CAST(COALESCE(ejobid.weekly_hours, ejob.weekly_hours) AS DECIMAL) AS jornada_laboral,
        CAST(COALESCE(ejobid.start_date, ejob.start_date) AS DATE) AS fecha_inicio_contrato,
        CAST(
          CASE
            WHEN tipo_contrato = 'Indefinido' THEN '2999-12-31'
            WHEN tipo_contrato = 'Fijo'
              THEN COALESCE(ejobid.contract_finishing_date_1, ejob.contract_finishing_date_1)
            WHEN tipo_contrato = 'A honorarios'
              THEN COALESCE(ejobid.contract_finishing_date_1, ejob.contract_finishing_date_1, ejobid.end_date, ejob.end_date)
            ELSE COALESCE(ejobid.end_date, ejob.end_date)
          END AS DATE
        ) AS fecha_termino_contrato_firmada,
        CAST(
          CASE
            WHEN tipo_contrato = 'Fijo'
              AND COALESCE(ejobid.end_date, ejob.end_date) IS NOT NULL
              THEN COALESCE(ejobid.end_date, ejob.end_date)
            WHEN tipo_contrato = 'Indefinido'
              AND COALESCE(ejobid.end_date, ejob.end_date) IS NOT NULL
              THEN COALESCE(ejobid.end_date, ejob.end_date)
            ELSE COALESCE(ejobid.active_until, ejob.active_until, e.active_until)
          END AS DATE
        ) AS fecha_termino_contrato_efectiva,
        CAST(COALESCE(ejobid.area_id, ejob.area_id) AS BIGINT) AS id_unidad_contractual,
        CAST(abid.name AS STRING) AS unidad_contractual,
        CAST(jobsid.cost_center_name AS STRING) AS centro_costo,
        CAST(
          COALESCE(
            SUBSTRING_INDEX(ejobid.actividad, '-', 1),
            SUBSTRING_INDEX(ejob.custom_actividad, '-', 1)
          ) AS INT
        ) AS id_tipo_actividad_contractual,
        CAST(
          COALESCE(
            SUBSTRING_INDEX(ejobid.actividad, '-', -1),
            SUBSTRING_INDEX(ejob.custom_actividad, '-', -1)
          ) AS STRING
        ) AS tipo_actividad_contractual,
        CAST(
          COALESCE(
            SUBSTRING_INDEX(ejobid.ubicacion, '-', 1),
            SUBSTRING_INDEX(ejob.custom_ubicacion, '-', 1)
          ) AS INT
        ) AS id_campus,
        CAST(
          COALESCE(
            SUBSTRING_INDEX(ejobid.ubicacion, '-', -1),
            SUBSTRING_INDEX(ejob.custom_ubicacion, '-', -1)
          ) AS STRING
        ) AS campus,
        CAST(COALESCE(ejobid.boss_rut, ejob.boss_rut) AS BIGINT) AS rut_supervisor,
        CAST(RIGHT(boss.document_number, 1) AS STRING) AS dv_supervisor,
        CAST(
          COALESCE(
            SUBSTRING_INDEX(ejobid.convenio_laboral, '-', 1),
            SUBSTRING_INDEX(ejob.custom_convenio_laboral, '-', 1)
          ) AS STRING
        ) AS id_convenio_laboral,
        CAST(
          COALESCE(
            SUBSTRING_INDEX(ejobid.convenio_laboral, '-', -1),
            SUBSTRING_INDEX(ejob.custom_convenio_laboral, '-', -1)
          ) AS STRING
        ) AS convenio_laboral,
        CAST(
          CASE
            WHEN e.afc = 'no_cotiza' THEN 0
            ELSE 1
          END AS BOOLEAN
        ) AS seguro_de_desempleo,
        CAST(
          CASE
            WHEN LEAST(
              COALESCE(fecha_termino_contrato_efectiva, DATE '2999-12-31'),
              COALESCE(fecha_termino_contrato_firmada, DATE '2999-12-31')
            ) < GETDATE() THEN 0
            ELSE 1
          END AS INT
        ) AS id_vigencia_contrato,
        CAST(
          CASE
            WHEN LEAST(
              COALESCE(fecha_termino_contrato_efectiva, DATE '2999-12-31'),
              COALESCE(fecha_termino_contrato_firmada, DATE '2999-12-31')
            ) < GETDATE() THEN 'No Vigente'
            ELSE 'Vigente'
          END AS STRING
        ) AS vigencia_contrato,
        CAST(COALESCE(l.def_contrato, 0) AS BOOLEAN) AS es_contrato_principal,
        CAST('Sistema de Gestión de Personas' AS STRING) AS fuente_origen,
        CAST(NULL AS TIMESTAMP) AS fecha_creacion,
        CAST(NULL AS TIMESTAMP) AS fecha_actualizacion,
        CAST(COALESCE(ejobid.fecha_actualizacion_silver, ejob.fecha_actualizacion_silver) AS TIMESTAMP) AS fecha_actualizacion_silver
      FROM employees_job ejobid
      FULL OUTER JOIN dedup_current_job ejob
        ON ejobid.job_id = ejob.id
        AND ejobid.employee_id = ejob.employee_id
      LEFT JOIN dedup_employees e
        ON COALESCE(ejobid.employee_id, ejob.employee_id) = e.employee_id
      LEFT JOIN dedup_boss boss
        ON COALESCE(ejobid.boss_rut, ejob.boss_rut) = boss.employee_rut
      LEFT JOIN dedup_areas abid
        ON COALESCE(ejobid.area_id, ejob.area_id) = abid.id
      LEFT JOIN contract_2 l
        ON COALESCE(ejobid.job_id, ejob.id) = l.id
      LEFT JOIN dedup_jobs_by_id jobsid
        ON COALESCE(ejobid.job_id, ejob.id) = jobsid.id
      WHERE e.active_since < GETDATE()
    ),

    contrato AS (
      SELECT
        a.id_funcionario,
          sha2(concat_ws('|',
        a.tipo_contrato,
        CAST(a.id_estamento AS STRING),
        CAST(a.id_posicion_trabajo AS STRING),
        a.nivel_posicion, 
        CAST(a.jornada_laboral AS STRING),
        CAST(a.fecha_inicio_contrato AS STRING),
        CAST(a.fecha_termino_contrato_firmada AS STRING), 
        CAST(a.fecha_termino_contrato_efectiva AS STRING), 
        CAST(a.id_unidad_contractual AS STRING), 
        a.centro_costo, 
        CAST(a.id_tipo_actividad_contractual AS STRING), 
        CAST(a.id_campus AS STRING), 
        CAST(a.rut_supervisor AS STRING), 
        a.id_convenio_laboral, 
        CAST(a.seguro_de_desempleo AS STRING), 
        CAST(a.id_vigencia_contrato AS STRING), 
        CAST(a.es_contrato_principal AS STRING)
        ),256) 
        AS huella_registro,
        a.rut_funcionario,
        a.dv_funcionario,
        a.id_contrato,
        CAST(COALESCE(m.numero_modificacion, 1) AS INT) AS numero_modificacion,
        CONCAT(
          CAST(a.id_contrato AS STRING), '-',
          CAST(COALESCE(m.numero_modificacion, 1) AS STRING)
        ) AS primary_key,
        a.tipo_contrato,
        a.id_estamento,
        a.estamento,
        a.id_posicion_trabajo,
        a.posicion_trabajo,
        a.nivel_posicion,
        a.jornada_laboral,
        a.fecha_inicio_contrato,
        a.fecha_termino_contrato_firmada,
        a.fecha_termino_contrato_efectiva,
        a.id_unidad_contractual,
        a.unidad_contractual,
        a.centro_costo,
        a.id_tipo_actividad_contractual,
        a.tipo_actividad_contractual,
        a.id_campus,
        a.campus,
        a.rut_supervisor,
        a.dv_supervisor,
        a.id_convenio_laboral,
        a.convenio_laboral,
        a.seguro_de_desempleo,
        a.id_vigencia_contrato,
        a.vigencia_contrato,
        a.es_contrato_principal,
        a.fuente_origen,
        a.fecha_creacion,
        a.fecha_actualizacion,
        a.fecha_actualizacion_silver
      FROM base a
      LEFT JOIN numero_modificacion_contrato m
        ON a.id_contrato = m.id_contrato
      QUALIFY ROW_NUMBER() OVER (
        PARTITION BY a.id_contrato, a.rut_funcionario
        ORDER BY a.fecha_actualizacion_silver DESC
      ) = 1
    )

    SELECT * EXCEPT (primary_key, fecha_actualizacion_silver)
    FROM contrato
    WHERE rut_funcionario IS NOT NULL and id_contrato IS NOT NULL
input:
  - node: source_0
    input_port: data
    output_port: data
  - node: source_1
    input_port: data
    output_port: data
  - node: source_2
    input_port: data
    output_port: data
  - node: source_3
    input_port: data
    output_port: data
  - node: source_4
    input_port: data
    output_port: data
  - node: sql_c1d2e3f4
    input_port: data
    output_port: result

---
id: output_10
template: output
templateVersion: 4.0.0
name: gold_dev.funcionario.contratos
position:
  x: 3199.6303511633787
  y: 569.3994415305863
description:
  text: Save data to a table in the specified catalog and schema, overwriting any existing data.
  hash: 534be353
previewCodeHash: 574c6be2fcc10990
codegenHash: 3ffb65aedbea9b19
config:
  output_type: table
  catalog: gold_dev
  schema: funcionario
  table_name: contratos
  write_mode: overwrite
input:
  - node: sql_f5a6b7c8
    input_port: data
    output_port: result
