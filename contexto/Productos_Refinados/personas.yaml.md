# personas  (Productos_Refinados)

id: source_0
template: source
templateVersion: 2.0.0
name: employees
position:
  x: 0
  y: -286
description:
  text: Load all data from the table silver_dev.buk.employees.
  hash: bdb3d740
codegenHash: de548a262352a340
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.buk.employees
input: []

---
id: source_1
template: source
templateVersion: 2.0.0
name: employees_job
position:
  x: 0
  y: -68
description:
  text: Load all data from the employees_job table.
  hash: bcd8d991
codegenHash: de548a262352a340
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.buk.employees_job
input: []

---
id: source_2
template: source
templateVersion: 2.0.0
name: tra_fondo_pensiones
position:
  x: 0
  y: 77
description:
  text: Load all data from the pension fund contract table.
  hash: 1d7844e4
codegenHash: de548a262352a340
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.contrato.tra_fondo_pensiones
input: []

---
id: source_3
template: source
templateVersion: 2.0.0
name: tra_plan_salud
position:
  x: 0
  y: 222
description:
  text: Load all data from the specified table.
  hash: 6607708e
codegenHash: de548a262352a340
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.contrato.tra_plan_salud
input: []

---
id: source_a2b3c4d5
template: source
templateVersion: 2.0.0
name: current_job
position:
  x: 0
  y: -493
description:
  text: Read all data from the silver_dev.buk.current_job table.
  hash: 970be253
codegenHash: de548a262352a340
config:
  table_source:
    tableName: silver_dev.buk.current_job
input: []

---
id: sql_e5f6a7b8
template: sql
templateVersion: 1.0.0
name: employees_dedup
position:
  x: 300
  y: -213
previewCodeHash: 0201437a34034197
codegenHash: 93d0fe419523af76
previewMode: "1000"
config:
  query: |
    -- Paso 1: una fila por ficha (employee_id) con todas sus columnas
    WITH deduped AS (
      SELECT * FROM (
        SELECT *,
          ROW_NUMBER() OVER (
            PARTITION BY employee_id
            ORDER BY
              -- carga más reciente en silver
              fecha_actualizacion_silver DESC,
              -- empate en la misma carga: primero el registro abierto (end_date vacío)
              CASE WHEN end_date IS NULL OR TRIM(CAST(end_date AS STRING)) = '' THEN 1 ELSE 2 END ASC,
              -- luego el período con fecha de inicio más reciente
              TRY_CAST(start_date AS DATE) DESC NULLS LAST,
              -- luego el registro familiar más reciente
              family_id DESC
          ) AS rn
        FROM employees
      ) WHERE rn = 1
    ),

    -- Paso 2: fecha de ingreso por RUT (sin elegir filas, solo agregación)
    -- usa todo el historial de active_since y el tipo de ficha ACTUAL de cada employee_id (desde deduped)
    fecha_ingreso AS (
      SELECT
        h.employee_rut,
        CASE
          WHEN MAX(CASE WHEN d.code_sheet = 'F1' THEN 1 ELSE 0 END) = 1
            THEN MIN(CASE WHEN d.code_sheet = 'F1' THEN h.active_since END)
          WHEN MAX(CASE WHEN d.code_sheet LIKE 'H%' THEN 1 ELSE 0 END) = 1
            THEN MIN(CASE WHEN d.code_sheet LIKE 'H%' THEN h.active_since END)
          ELSE MIN(h.active_since)
        END AS active_since_corregido
      FROM employees h
      LEFT JOIN deduped d
        ON d.employee_id = h.employee_id
      GROUP BY h.employee_rut
    )

    -- Paso 3: ficha seleccionada + fecha de ingreso de su RUT
    SELECT d.*, f.active_since_corregido
    FROM deduped d
    LEFT JOIN fecha_ingreso f
      ON d.employee_rut = f.employee_rut
input:
  - node: source_0
    input_port: data
    output_port: data

---
id: sql_a3b4c5d6
template: sql
templateVersion: 1.0.0
name: pension_lookup
position:
  x: 300
  y: 77
codegenHash: 93d0fe419523af76
previewMode: "1000"
config:
  query: |
    SELECT
      ROW_NUMBER() OVER (ORDER BY fondo_pension_homologado) AS id_fondo_pension,
      fondo_pension_homologado AS fondo_pension
    FROM (
      SELECT DISTINCT fondo_pension_homologado
      FROM tra_fondo_pensiones
    )
input:
  - node: source_2
    input_port: data
    output_port: data

---
id: sql_e7f8a9b0
template: sql
templateVersion: 1.0.0
name: plan_lookup
position:
  x: 300
  y: 319.24745013065353
codegenHash: 93d0fe419523af76
previewMode: "1000"
config:
  query: |
    SELECT
      ROW_NUMBER() OVER (ORDER BY plan_salud_homologado) AS id_plan_salud,
      plan_salud_homologado AS plan_salud
    FROM (
      SELECT DISTINCT plan_salud_homologado
      FROM tra_plan_salud
    )
input:
  - node: source_3
    input_port: data
    output_port: data

---
id: sql_b1c2d3e4
template: sql
templateVersion: 1.0.0
name: vigencia_contrato
position:
  x: 338.73475749372807
  y: -379.0725534984597
description:
  text: Identify employees with a current active contract from two job sources.
  hash: 9bc247c7
codegenHash: 93d0fe419523af76
updatedAt: 1793734078431
config:
  query: |-
    -- Vigencia de contrato por ficha (employee_id) con las mismas condiciones de es_vigente del contrato principal:
    -- un contrato es vigente si su fecha de término (según tipo de contrato) no es anterior a hoy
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

    contratos AS (
      SELECT
        COALESCE(ejobid.employee_id, ejob.employee_id) AS employee_id,
        CASE
          WHEN ejobid.contract_type IS NOT NULL AND ejob.contract_type IS NOT NULL
            THEN CASE
              WHEN ejobid.fecha_actualizacion_silver >= ejob.fecha_actualizacion_silver THEN ejobid.contract_type
              ELSE ejob.contract_type
            END
          ELSE COALESCE(ejobid.contract_type, ejob.contract_type)
        END AS tipo_contrato,
        CASE
          WHEN LEAST(
            -- fecha 1: si no viene informada se mantiene nula (como en origen)
            CAST(
              CASE
                WHEN tipo_contrato IN ('Fijo', 'Indefinido')
                  AND COALESCE(ejobid.end_date, ejob.end_date) IS NOT NULL
                THEN COALESCE(ejobid.end_date, ejob.end_date)
                ELSE COALESCE(ejobid.active_until, ejob.active_until, e.active_until)
              END AS DATE),
            -- fecha 2: solo Indefinido se fija en 2999-12-31; en los demás tipos se mantiene nula si no viene informada
            CAST(
              CASE
                WHEN tipo_contrato = 'Indefinido' THEN '2999-12-31'
                WHEN tipo_contrato = 'Fijo'
                THEN COALESCE(ejobid.contract_finishing_date_1, ejob.contract_finishing_date_1)
                WHEN tipo_contrato = 'A honorarios'
                THEN COALESCE(ejobid.contract_finishing_date_1, ejob.contract_finishing_date_1, ejobid.end_date, ejob.end_date)
                ELSE COALESCE(ejobid.end_date, ejob.end_date)
              END AS DATE)
          ) < GETDATE() THEN 0
          ELSE 1
        END AS es_vigente
      FROM employees_job ejobid
      FULL OUTER JOIN dedup_current_job ejob
        ON ejobid.job_id = ejob.id
        AND ejobid.employee_id = ejob.employee_id
      LEFT JOIN dedup_employees e
        ON COALESCE(ejobid.employee_id, ejob.employee_id) = e.employee_id
      -- se excluyen filas sin cargo
      WHERE COALESCE(ejobid.job_id, ejob.id) IS NOT NULL
      -- última versión de cada contrato; si hay empate en fecha_actualizacion_silver, prevalece la versión de employees_job
      QUALIFY ROW_NUMBER() OVER (
        PARTITION BY COALESCE(ejobid.job_id, ejob.id), COALESCE(ejob.employee_rut, e.employee_rut)
        ORDER BY
          COALESCE(ejobid.fecha_actualizacion_silver, ejob.fecha_actualizacion_silver) DESC,
          CASE WHEN ejobid.job_id IS NOT NULL THEN 1 ELSE 2 END ASC
      ) = 1
    )

    SELECT
      employee_id,
      MAX(es_vigente) AS vigencia_contrato
    FROM contratos
    GROUP BY employee_id
input:
  - node: source_a2b3c4d5
    input_port: data
    output_port: data
  - node: source_1
    input_port: data
    output_port: data
  - node: source_0
    input_port: data
    output_port: data

---
id: sql_c9d0e1f2
template: sql
templateVersion: 1.0.0
name: employees_job_dedup
position:
  x: 300
  y: -66.61661580379543
description:
  text: Select the union of each employee based on their main or current contract, with logic to choose the most relevant contract.
  hash: ed43f1ad
codegenHash: 93d0fe419523af76
updatedAt: 1793796185910
previewMode: "1000"
config:
  query: |
    -- Selección del contrato que define el sindicato de cada ficha (employee_id)
    -- 1) contrato principal (lógica de contratos, con fecha_actualizacion_silver en vez de last_updated)
    -- 2) si no hay contrato principal: contrato vigente (regla vigencia_contrato = es_vigente)
    -- 3) si no hay vigente: último que fue vigente según sus fechas de término más actuales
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
        COALESCE(ejobid.employee_id, ejob.employee_id) AS employee_id,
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
            -- fecha 1: si no viene informada se mantiene nula (como en origen)
            CAST(
              CASE
                WHEN tipo_contrato IN ('Fijo', 'Indefinido')
                  AND COALESCE(ejobid.end_date, ejob.end_date) IS NOT NULL
                THEN COALESCE(ejobid.end_date, ejob.end_date)
                ELSE COALESCE(ejobid.active_until, ejob.active_until, e.active_until)
              END AS DATE),
            -- fecha 2: solo Indefinido se fija en 2999-12-31; en los demás tipos se mantiene nula si no viene informada
            CAST(
              CASE
                WHEN tipo_contrato = 'Indefinido' THEN '2999-12-31'
                WHEN tipo_contrato = 'Fijo'
                THEN COALESCE(ejobid.contract_finishing_date_1, ejob.contract_finishing_date_1)
                WHEN tipo_contrato = 'A honorarios'
                THEN COALESCE(ejobid.contract_finishing_date_1, ejob.contract_finishing_date_1, ejobid.end_date, ejob.end_date)
                ELSE COALESCE(ejobid.end_date, ejob.end_date)
              END AS DATE)
          ) < GETDATE() THEN 0
          ELSE 1
        END AS es_vigente,
        COALESCE(ejobid.start_date, ejob.start_date) AS start_date,
        COALESCE(ejobid.end_date, ejob.end_date) AS end_date,
        COALESCE(ejobid.contract_finishing_date_1, ejob.contract_finishing_date_1) AS contract_finishing_date_1,
        COALESCE(ejobid.`union`, ejob.`union`) AS `union`,
        COALESCE(ejobid.fecha_antiguedad_sindicato, ejob.custom_fecha_antiguedad_sindicato) AS fecha_antiguedad_sindicato
      FROM employees_job ejobid
      FULL OUTER JOIN dedup_current_job ejob
        ON ejobid.job_id = ejob.id
        AND ejobid.employee_id = ejob.employee_id
      LEFT JOIN dedup_employees e
        ON COALESCE(ejobid.employee_id, ejob.employee_id) = e.employee_id
      -- se excluyen filas sin cargo (igual que en vigencia_contrato)
      WHERE COALESCE(ejobid.job_id, ejob.id) IS NOT NULL
      -- última versión de cada contrato; si hay empate en fecha_actualizacion_silver, prevalece la versión de employees_job
      QUALIFY ROW_NUMBER() OVER (
        PARTITION BY COALESCE(ejobid.job_id, ejob.id), COALESCE(ejob.employee_rut, e.employee_rut)
        ORDER BY
          COALESCE(ejobid.fecha_actualizacion_silver, ejob.fecha_actualizacion_silver) DESC,
          CASE WHEN ejobid.job_id IS NOT NULL THEN 1 ELSE 2 END ASC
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
    ),

    contratos_evaluados AS (
      SELECT
        c.*,
        CASE WHEN p.id IS NOT NULL THEN 1 ELSE 0 END AS es_contrato_principal,
        -- misma regla de vigencia_contrato (= es_vigente del contrato principal)
        c.es_vigente AS vigencia_contrato,
        -- fecha de término más actual del contrato
        GREATEST(TRY_CAST(c.end_date AS DATE), TRY_CAST(c.contract_finishing_date_1 AS DATE)) AS fecha_termino
      FROM contract_2 c
      LEFT JOIN list_cont_princ p
        ON p.id = c.id
        AND p.employee_rut = c.employee_rut
    ),

    -- Contrato propio de cada ficha: principal > vigente > último vigente
    seleccion_ficha AS (
      SELECT
        employee_id,
        employee_rut,
        code_sheet,
        id,
        `union`,
        fecha_antiguedad_sindicato,
        es_vigente,
        vigencia_contrato,
        CASE
          WHEN es_contrato_principal = 1 THEN 'contrato_principal'
          WHEN vigencia_contrato = 1 THEN 'contrato_vigente'
          ELSE 'ultimo_vigente'
        END AS criterio_ficha
      FROM contratos_evaluados
      QUALIFY ROW_NUMBER() OVER (
        PARTITION BY employee_id
        ORDER BY
          es_contrato_principal DESC,
          vigencia_contrato DESC,
          fecha_termino DESC NULLS LAST,
          id DESC
      ) = 1
    ),

    -- Contrato principal de cada RUT (uno por persona)
    principal_rut AS (
      SELECT
        employee_rut,
        employee_id AS id_buk_principal,
        code_sheet AS ficha_principal,
        id AS id_cargo_principal,
        `union` AS union_principal,
        fecha_antiguedad_sindicato AS fecha_sindicato_principal
      FROM contratos_evaluados
      WHERE es_contrato_principal = 1
      QUALIFY ROW_NUMBER() OVER (PARTITION BY employee_rut ORDER BY id DESC) = 1
    )

    -- Sindicato: prevalece el contrato principal del RUT; si no hay, el contrato propio de la ficha
    SELECT
      s.employee_id,
      CASE WHEN p.employee_rut IS NOT NULL THEN p.union_principal ELSE s.`union` END AS `union`,
      CASE WHEN p.employee_rut IS NOT NULL THEN p.fecha_sindicato_principal ELSE s.fecha_antiguedad_sindicato END AS fecha_antiguedad_sindicato,
      COALESCE(p.id_cargo_principal, s.id) AS id_cargo_sindicato,
      CASE
        WHEN p.employee_rut IS NULL THEN s.criterio_ficha
        WHEN p.id_buk_principal = s.employee_id THEN 'contrato_principal'
        ELSE 'contrato_principal_otra_ficha'
      END AS criterio_sindicato,
      -- Constancia: valores del contrato propio de la ficha y motivo de la diferencia
      p.id_buk_principal,
      p.ficha_principal,
      s.code_sheet AS ficha_propia,
      s.id AS id_cargo_ficha_propia,
      s.criterio_ficha AS criterio_ficha_propia,
      s.`union` AS union_ficha_propia,
      s.fecha_antiguedad_sindicato AS fecha_sindicato_ficha_propia,
      CASE
        WHEN p.employee_rut IS NULL THEN TRUE
        ELSE (s.`union` <=> p.union_principal AND s.fecha_antiguedad_sindicato <=> p.fecha_sindicato_principal)
      END AS coincide_con_ficha_propia,
      CASE
        WHEN p.employee_rut IS NULL THEN NULL
        WHEN s.`union` <=> p.union_principal AND s.fecha_antiguedad_sindicato <=> p.fecha_sindicato_principal THEN NULL
        ELSE CONCAT(
          CASE
            WHEN NOT s.`union` <=> p.union_principal AND p.union_principal IS NULL
              THEN 'Contrato principal sin sindicato; la ficha tiene sindicato en su propio contrato'
            WHEN NOT s.`union` <=> p.union_principal AND s.`union` IS NULL
              THEN 'Contrato propio de la ficha sin sindicato; se toma el del contrato principal'
            WHEN NOT s.`union` <=> p.union_principal
              THEN 'Sindicato distinto entre el contrato principal y el contrato propio de la ficha'
            ELSE 'Mismo sindicato, distinta fecha de inicio de sindicato'
          END,
          ' (ficha propia ', COALESCE(s.code_sheet, 'sin ficha'), ' por ', s.criterio_ficha,
          '; contrato principal en ficha ', COALESCE(p.ficha_principal, 'sin ficha'),
          CASE WHEN p.id_buk_principal <> s.employee_id THEN ' de otra ficha del RUT' ELSE '' END, ')',
          CASE
            WHEN s.vigencia_contrato = 0
              THEN '. El contrato propio de la ficha está vencido'
            ELSE ''
          END
        )
      END AS motivo_diferencia_sindicato
    FROM seleccion_ficha s
    LEFT JOIN principal_rut p
      ON p.employee_rut = s.employee_rut
input:
  - node: source_1
    input_port: data
    output_port: data
  - node: source_a2b3c4d5
    input_port: data
    output_port: data
  - node: source_0
    input_port: data
    output_port: data

---
id: sql_a1b2c3d4
template: sql
templateVersion: 1.0.0
name: nvl_buk_edu
position:
  x: 652.6890078139198
  y: -164.31456675182983
description:
  text: Assign IDs to education levels by splitting on first dash, ranking alphabetical and numeric prefixes, and ordering results with nulls marked separately.
  hash: a8fc9c55
codegenHash: 93d0fe419523af76
updatedAt: 1793992266169
previewMode: full
config:
  query: |-
    WITH datos_base AS (
      SELECT DISTINCT
        ultimo_nivel_estudios,
        -- 1. Separación considerando ÚNICAMENTE el primer guion de izquierda a derecha
        CASE 
          WHEN INSTR(ultimo_nivel_estudios, '-') > 0 
            THEN TRIM(SPLIT(ultimo_nivel_estudios, '-', 2)[0])
          ELSE NULL 
        END AS prefijo,
        
        -- Mantiene intacto el nombre posterior al primer guion (incluso si tiene más guiones) o el valor original
        CASE 
          WHEN INSTR(ultimo_nivel_estudios, '-') > 0 
            THEN TRIM(SPLIT(ultimo_nivel_estudios, '-', 2)[1])
          ELSE TRIM(ultimo_nivel_estudios)
        END AS nivel_educacional
      FROM employees_dedup
    ),
    datos_clasificados AS (
      SELECT
        ultimo_nivel_estudios,
        prefijo,
        nivel_educacional,
        CASE
          -- NULOS: Asignación directa e inamovible a -1
          WHEN ultimo_nivel_estudios IS NULL THEN -1
          -- Mapeo alfabético secuencial: A -> 1, B -> 2, C -> 3, ..., Z -> 26
          WHEN LENGTH(prefijo) = 1 AND UPPER(prefijo) BETWEEN 'A' AND 'Z' 
            THEN ASCII(UPPER(prefijo)) - 64
          -- Soporte para prefijos numéricos explícitos (ej. '1', '2')
          WHEN TRY_CAST(prefijo AS INT) IS NOT NULL AND TRY_CAST(prefijo AS INT) > 0 
            THEN TRY_CAST(prefijo AS INT)
          -- Registros sin guion o sin prefijo válido (quedan marcados para la secuencia final)
          ELSE NULL
        END AS id_directo
      FROM datos_base
    ),
    max_id_prefijo AS (
      -- Obtiene el número ID máximo asignado a partir de las letras/números (omitiendo el -1)
      SELECT COALESCE(MAX(id_directo), 0) AS max_id FROM datos_clasificados WHERE id_directo <> -1
    ),
    secuencia_final AS (
      SELECT
        c.ultimo_nivel_estudios,
        c.prefijo,
        c.nivel_educacional,
        CASE
          -- Conserva el -1 para NULOS
          WHEN c.id_directo = -1 THEN -1
          -- Conserva el ID asignado por la letra (A=1, B=2, etc.)
          WHEN c.id_directo IS NOT NULL THEN c.id_directo
          -- Asigna IDs correlativos a los registros sin guion justo al final de la secuencia previa
          ELSE m.max_id + DENSE_RANK() OVER (
            PARTITION BY CASE WHEN c.id_directo IS NULL THEN 1 ELSE 0 END
            ORDER BY c.nivel_educacional
          )
        END AS id_calculado
      FROM datos_clasificados c
      CROSS JOIN max_id_prefijo m
    )
    SELECT
      CAST(id_calculado AS STRING) AS id_nivel_educacional,
      -- Extrae la información ubicada antes del guion (prefijo Buk original)
      CASE
        WHEN ultimo_nivel_estudios IS NULL THEN '-1'
        WHEN prefijo IS NOT NULL THEN prefijo
        ELSE TRIM(ultimo_nivel_estudios)
      END AS id_nivel_educacional_buk,
      nivel_educacional,
      -- texto original de BUK, usado como llave exacta del cruce en tabla_principal_personas
      ultimo_nivel_estudios
    FROM secuencia_final
    ORDER BY 
      CASE WHEN id_calculado = -1 THEN 0 ELSE 1 END,
      id_calculado, 
      nivel_educacional;
input:
  - node: sql_e5f6a7b8
    input_port: data
    output_port: result

---
id: sql_c1d2e3f4
template: sql
templateVersion: 1.0.0
name: pension_match
position:
  x: 678.5471930610895
  y: 17.99119416451383
description:
  text: Match employees with pension funds and keep the closest match for each employee.
  hash: ca7122ff
codegenHash: 93d0fe419523af76
config:
  query: |
    WITH matches AS (
        SELECT
            e.employee_id,
            pension.fondo_pension,
            ROW_NUMBER() OVER (
                PARTITION BY e.employee_id
                ORDER BY LENGTH(pension.fondo_pension)
            ) AS match_rn
        FROM employees_dedup e
        LEFT JOIN pension_lookup pension
            ON UPPER(
                 TRANSLATE(
                   pension.fondo_pension,
                   'ÁÉÍÓÚáéíóú',
                   'AEIOUaeiou'
                 )
               ) LIKE CONCAT(
                 '%',
                 UPPER(SUBSTRING_INDEX(e.pension_fund, '_', 1)),
                 '%'
               )
    )
    SELECT employee_id, fondo_pension
    FROM matches
    WHERE match_rn = 1
input:
  - node: sql_e5f6a7b8
    input_port: data
    output_port: result
  - node: sql_a3b4c5d6
    input_port: data
    output_port: result

---
id: sql_d2e3f4a5
template: sql
templateVersion: 1.0.0
name: plan_match
position:
  x: 685.5946053210205
  y: 197.63070506994637
description:
  text: Match each employee's health company with the normalized health plan and keep the shortest matching plan for each employee.
  hash: 63333dc6
codegenHash: 93d0fe419523af76
config:
  query: |
    WITH matches AS (
        SELECT
            e.employee_id,
            plan.plan_salud,
            ROW_NUMBER() OVER (
                PARTITION BY e.employee_id
                ORDER BY LENGTH(tra_plan.plan_salud)
            ) AS match_rn
        FROM employees_dedup e
        LEFT JOIN tra_plan_salud tra_plan
            ON UPPER(tra_plan.plan_salud)
               LIKE CONCAT('%', UPPER(e.health_company), '%')
        LEFT JOIN plan_lookup plan
            ON plan.plan_salud = tra_plan.plan_salud_homologado
    )
    SELECT employee_id, plan_salud
    FROM matches
    WHERE match_rn = 1
input:
  - node: sql_e5f6a7b8
    input_port: data
    output_port: result
  - node: source_3
    input_port: data
    output_port: data
  - node: sql_e7f8a9b0
    input_port: data
    output_port: result

---
id: sql_f1a2b3c4
template: sql
templateVersion: 1.0.0
name: tabla_principal_personas
position:
  x: 1095.2802467318995
  y: -85.8086359076931
description:
  text: Select distinct employee details with joined pension, health plan, union, and education data, and compute a record hash.
  hash: d55d41f3
codegenHash: 93d0fe419523af76
updatedAt: 1792418133289
previewMode: "1000"
config:
  query: |
    SELECT DISTINCT
      CAST(e.employee_id AS BIGINT) AS id_buk,
       --HUELLA DE REGISTRO
      sha2(concat_ws('|',
                e.first_name,
                e.surname,
                e.second_surname,
                e.country_code,
                e.nationality,
                e.gender,
                e.civil_status,
                e.birthday,
                CAST(e.fecha_defuncion AS STRING),
                e.office_phone,
                e.phone,
                e.email,
                e.personal_email, 
                e.address,
                e.street, 
                e.street_number,
                e.city,
                e.region,
                e.office_number,
                CAST(e.simple_family_responsability AS STRING), 
                CAST(e.active_since_corregido AS STRING), 
                pm.fondo_pension, 
                CAST(e.fecha_ingreso_sistema_previsional AS STRING),
                plm.plan_salud, 
                CAST(e.fecha_ingreso_isapre AS STRING),
                CAST(ejobid.`union` AS STRING),  
                e.ultimo_nivel_estudios,
                e.status
            ), 256) as huella_registro,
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
      CAST(e.first_name AS STRING) AS nombres,
      CAST(e.surname AS STRING) AS primer_apellido,
      CAST(e.second_surname AS STRING) AS segundo_apellido,
      CAST(e.country_code AS STRING) AS codigo_pais_nacimiento,
      CAST(e.nationality AS STRING) AS nacionalidad,
      CASE
        WHEN e.gender = 'M' THEN CAST('Masculino' AS STRING)
        WHEN e.gender = 'F' THEN CAST('Femenino' AS STRING)
        ELSE CAST(NULL AS STRING)
      END AS sexo,
      CAST(e.civil_status AS STRING) AS estado_civil,
      CAST(e.birthday AS DATE) AS fecha_nacimiento,
      CAST(e.fecha_defuncion AS DATE) AS fecha_defuncion,
      CAST(e.office_phone AS STRING) AS telefono_oficina,
      CAST(e.phone AS STRING) AS telefono_particular,
      CAST(e.email AS STRING) AS email_uc,
      CAST(e.personal_email AS STRING) AS email_personal,
      CAST(e.address AS STRING) AS direccion,
      CAST(e.street AS STRING) AS calle,
      CAST(e.street_number AS STRING) AS numero_calle,
      CAST(e.district AS STRING) AS comuna,
      CAST(e.city AS STRING) AS ciudad,
      CAST(e.region AS STRING) AS region,
      CAST(e.office_number AS STRING) AS numero_departamento,
      CAST(e.simple_family_responsability AS INT) AS numero_cargas_familiares,
      CAST(e.active_since_corregido AS DATE) AS fecha_ingreso_universidad,
      CAST(pm.fondo_pension AS STRING) AS fondo_pension,
      CAST(e.fecha_ingreso_sistema_previsional AS DATE) AS fecha_inicio_fondo_pension,
      CAST(plm.plan_salud AS STRING) AS plan_salud,
      CAST(e.fecha_ingreso_isapre AS DATE) AS fecha_inicio_plan_salud,
      CAST(SUBSTRING_INDEX(ejobid.`union`, '-',1) AS INT) AS id_sindicato,
      TRIM(CAST(SUBSTRING_INDEX(ejobid.`union`, '-',-1) AS STRING)) AS sindicato,
      CAST(ejobid.fecha_antiguedad_sindicato AS DATE) AS fecha_inicio_sindicato,
      -- id del catálogo nvl_buk_edu (A - No Indicado = 1; sin nivel en BUK = -1)
      CAST(edu.id_nivel_educacional AS INT) AS id_nivel_educacional,
      CAST(edu.nivel_educacional AS STRING) AS nivel_educacional,
      CASE
        WHEN e.status = 'activo' THEN 1
        WHEN e.status = 'inactivo' THEN 0
        WHEN e.status = 'pendiente' THEN 3
        ELSE NULL
      END AS id_vigencia_funcionario,
      CASE
        WHEN e.status = 'activo' THEN 'Vigente'
        WHEN e.status = 'inactivo' THEN 'No vigente'
        WHEN e.status = 'pendiente' THEN 'Pendiente'
        ELSE NULL
      END AS vigencia_funcionario,
      e.code_sheet,
      e.active_until,
      e.active_since AS active_since_original,
      vc.vigencia_contrato,
      CAST('Sistema de Gestión de Personas' AS STRING) AS fuente_origen,
      CAST(NULL AS TIMESTAMP) AS fecha_creacion_origen,
      CAST(NULL AS TIMESTAMP) AS fecha_actualizacion_origen,
      CAST(NULL AS TIMESTAMP) AS fecha_creacion,
      CAST(NULL AS TIMESTAMP) AS fecha_actualizacion,
      CAST(e.fecha_actualizacion_silver AS TIMESTAMP) AS fecha_actualizacion_silver_propia
    FROM employees_dedup e
    LEFT JOIN employees_job_dedup ejobid
      ON ejobid.employee_id = e.employee_id
    LEFT JOIN pension_match pm
      ON pm.employee_id = e.employee_id
    LEFT JOIN plan_match plm
      ON plm.employee_id = e.employee_id
    -- cruce exacto por el texto del nivel (incluye nulos: nivel vacío toma el -1 del catálogo)
    LEFT JOIN nvl_buk_edu edu
      ON e.ultimo_nivel_estudios <=> edu.ultimo_nivel_estudios
    LEFT JOIN vigencia_contrato vc
      ON vc.employee_id = e.employee_id
input:
  - node: sql_e5f6a7b8
    input_port: data
    output_port: result
  - node: sql_c9d0e1f2
    input_port: data
    output_port: result
  - node: sql_c1d2e3f4
    input_port: data
    output_port: result
  - node: sql_d2e3f4a5
    input_port: data
    output_port: result
  - node: sql_a1b2c3d4
    input_port: data
    output_port: result
  - node: sql_b1c2d3e4
    input_port: data
    output_port: result

---
id: sql_b9c0d1e2
template: sql
templateVersion: 1.0.0
name: no_duplicados
position:
  x: 1363.9017264332806
  y: 87.68125133017358
description:
  text: Remove rows with duplicate rut_funcionario, keeping only unique ones.
  hash: 51c399bd
codegenHash: 93d0fe419523af76
previewMode: "1000"
config:
  query: |
    WITH evaluacion_duplicados AS (
      SELECT rut_funcionario
      FROM tabla_principal_personas
      GROUP BY rut_funcionario
      HAVING COUNT(*) > 1
    )
    SELECT a.*
    FROM tabla_principal_personas a
    LEFT JOIN evaluacion_duplicados b ON a.rut_funcionario = b.rut_funcionario
    WHERE b.rut_funcionario IS NULL
input:
  - node: sql_f1a2b3c4
    input_port: data
    output_port: result

---
id: sql_d5e6f7a8
template: sql
templateVersion: 1.0.0
name: dedup_duplicados
position:
  x: 1367.5404061517572
  y: -253.65908583937718
description:
  text: Filter duplicate records by a unique identifier and prioritize to keep the most recent, current, and relevant records based on contract and sheet type.
  hash: e31ef6f0
codegenHash: 93d0fe419523af76
updatedAt: 1794237315520
previewMode: full
config:
  query: |
    WITH evaluacion_duplicados AS (
      SELECT rut_funcionario
      FROM tabla_principal_personas
      GROUP BY rut_funcionario
      HAVING COUNT(*) > 1
    ),
    tabla_b AS (
      SELECT a.*
      FROM tabla_principal_personas a
      INNER JOIN evaluacion_duplicados b ON a.rut_funcionario = b.rut_funcionario
    ),
    tabla_c AS (
      SELECT *,
        RANK() OVER (
          PARTITION BY rut_funcionario
          ORDER BY fecha_actualizacion_silver_propia DESC
        ) AS rn
      FROM tabla_b
    ),
    tabla_d AS (
      SELECT * FROM tabla_c WHERE rn = 1
    ),
    tabla_d2 AS (
      SELECT *,
        RANK() OVER (
          PARTITION BY rut_funcionario
          ORDER BY COALESCE(vigencia_contrato, 0) DESC
        ) AS rn2
      FROM tabla_d
    ),
    tabla_d3 AS (
      SELECT * EXCEPT(rn, rn2)
      FROM tabla_d2
      WHERE rn2 = 1
    ),
    -- Paso 3: Priorizar por tipo de ficha: F1 > H* > I*
    tabla_d4 AS (
      SELECT *,
        RANK() OVER (
          PARTITION BY rut_funcionario
          ORDER BY
            CASE
              WHEN code_sheet = 'F1' THEN 1
              WHEN code_sheet LIKE 'H%' THEN 2
              WHEN code_sheet = 'I1' OR code_sheet LIKE 'I%' THEN 3
              ELSE 4
            END ASC
        ) AS rn3
      FROM tabla_d3
    ),
    tabla_d5 AS (
      SELECT * EXCEPT(rn3)
      FROM tabla_d4
      WHERE rn3 = 1
    ),
    -- Paso 4: Priorizar contratos vigentes (active_until NULL)
    tabla_d6 AS (
      SELECT *,
        RANK() OVER (
          PARTITION BY rut_funcionario
          ORDER BY
            CASE
              WHEN active_until IS NULL THEN 1
              ELSE 2
            END ASC
        ) AS rn4
      FROM tabla_d5
    ),
    tabla_d7 AS (
      SELECT * EXCEPT(rn4)
      FROM tabla_d6
      WHERE rn4 = 1
    ),
    -- Paso 5: Fecha de entrada original mas antigua (H*/I*), F1 pasa igual
    tabla_d8 AS (
      SELECT *,
        RANK() OVER (
          PARTITION BY rut_funcionario
          ORDER BY active_since_original ASC
        ) AS rn5
      FROM tabla_d7
    ),
    tabla_d9 AS (
      SELECT * EXCEPT(rn5)
      FROM tabla_d8
      WHERE rn5 = 1
    ),
    -- Paso 6: Empates restantes, se elige la ficha con el id_buk más alto (determinista)
    tabla_d_final AS (
      SELECT *,
        ROW_NUMBER() OVER (
          PARTITION BY rut_funcionario
          ORDER BY id_buk DESC
        ) AS rn6
      FROM tabla_d9
    ),
    resultado_paso6 AS (
      SELECT * EXCEPT(rn6)
      FROM tabla_d_final
      WHERE rn6 = 1 OR code_sheet = 'F1'
    )
    -- Paso 7: Desempate final determinista; si quedara más de una ficha por RUT, se deja la de id_buk más alto
    SELECT *
    FROM resultado_paso6
    QUALIFY ROW_NUMBER() OVER (
      PARTITION BY rut_funcionario
      ORDER BY id_buk DESC
    ) = 1
input:
  - node: sql_f1a2b3c4
    input_port: data
    output_port: result

---
id: combine_a3b4c5d6
template: combine
templateVersion: 2.0.0
name: resultado_final
position:
  x: 1687.7733064917259
  y: -81.80365801715686
codegenHash: fcd9d3979c7d02f2
previewMode: full
config:
  operator: UNION
  quantifier: ALL
  union_by_name: true
  allow_missing_columns: false
input:
  - node: sql_b9c0d1e2
    input_port: data
    output_port: result
  - node: sql_d5e6f7a8
    input_port: data
    output_port: result

---
id: transform_e4a7b2c1
template: transform
templateVersion: 3.0.0
name: resultado_final_sin_silver
position:
  x: 2033.0852646699
  y: -81.41140108095031
description:
  text: Exclude the column 'fecha_actualizacion_silver' from the data.
  hash: 8febfafa
previewCodeHash: 5c93f9b1d8020e1b
codegenHash: 530d966450375246
previewMode: full
config:
  mode: passthrough
  edits:
    - column: fecha_actualizacion_silver_propia
      checked: false
    - column: code_sheet
      checked: false
    - column: active_until
      checked: false
    - column: active_since_original
      checked: false
    - column: vigencia_contrato
      checked: false
  ordered: []
input:
  - node: combine_a3b4c5d6
    input_port: data
    output_port: combined_data

---
id: output_14
template: output
templateVersion: 3.0.0
name: gold_dev.funcionario.personas
position:
  x: 2395.857791053484
  y: -79.86765118486518
description:
  text: Overwrite or create a table with the given data.
  hash: c4bee4d4
codegenHash: 1c844f06a61723ef
previewMode: "1000"
config:
  output_type: table
  catalog: gold_dev
  schema: funcionario
  table_name: personas
  write_mode: overwrite
input:
  - node: transform_e4a7b2c1
    input_port: data
    output_port: transformed_data
