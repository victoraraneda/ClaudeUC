# Dependencias de producto de las vistas del lote 1 y del ciclo 1 · 14-dic-2026

Fuentes: descripciones de las 17 tareas de vistas en ClickUp (lectura), estado de cada producto en Productos base (lista 901414418086) y existencia de las tablas en `gold_prod` y `gold_dev` (solo `information_schema`, sin leer filas). Nada modificado.

## Lote 1 (6 vistas con QA PROD aprobado; falta el depósito)
| Vista | Producto de origen | Producto en ClickUp | Tabla en prod |
|---|---|---|---|
| cursos_dictados_pa | `academico.cursos` + `estudiante.general` | Cursos dictados UC: `qa dev` (subtareas todas completas); `estudiante.general` sin tarea | existen |
| secretos_comerciales_pa | `academico.secretos_comerciales` | complete | existe |
| spinoffs_pa | `academico.spinoffs` | complete | existe como `spin_offs` (en dev hay además `spinoff_uc`) |
| acuerdos_tranferencia_pa | `academico.acuerdos_tranferencia` (descripción dice `gold_dev.academicos…`) | complete | existe como `acuerdos_transferencia` |
| derechos_obtentor_pa | `academico.derechos_obtentor` | complete | existe |
| derechos_autor_pa | `academico.cubo_derechos_autor` (nombre mal escrito) | complete | existe como `derechos_autor` |
**Listos:** los productos están terminados y en prod; solo falta el depósito (Victor, con Ingeniería). Por aclarar: el producto de `cursos_dictados` (Cursos dictados UC sigue en `qa dev` y `estudiante.general` no tiene tarea). Además, la descripción de `spinoffs_pa` dice `academico.spinoffs` pero la tabla se llama `spin_offs`.

## Ciclo 1 (11 vistas por trabajar)
| Vista (estado) | Producto de origen | Estado del producto | ¿Listo para trabajarla? |
|---|---|---|---|
| proyectos_nacionales / internacionales / internos (qa dev listo) | `academico.proyectos` | complete, en prod | **Sí.** Limitación conocida: total aprobado nulo en 7 % (nacionales) |
| especialidades_medicas (paso a prod) | **no indicado** en la tarea (la bitácora cita `formaciones_academicas` y `decrees_dn_current`) | `formaciones_academicas` en `build` | **No claro**: falta declarar el producto; 30 % de llaves presentes en DWI |
| decreto_pa (qa dev listo) | `academico.decretos` | complete, en prod | **Sí** (pierde 752 casos, ya explicados) |
| decreto_acceso_academico (build) | `academico.decretos` (descripción dice `gold_pro`) | complete | **Sí**; corregir el nombre de la tarea |
| centro_anid (build) | `academico.centros_anid` | complete | **Sí** |
| patentes_prioridad (qa dev) | `academico.patentes` | `qa dev`; QA DEV sin fecha y QA PROD vencida (11-dic) | **Parcial**: el producto aún no cierra |
| patentes_no_prioridad (build) | `academico.patentes` | igual | **Parcial**; filtro no disponible en el producto (se decidió seguir sin filtro, afecta 6 filas) |
| grado_academico_uc (inconsistencia) | `academico.formaciones_academicas` | `build` (las subtareas figuran completas) | **No**: DWH 38.403 filas y la vista 2.305; faltan RUT que no llegan a BUK |
| contrato_pa (inconsistencia) | `funcionario.contratos` + `funcionario.personas` | Contratos `qa prod` (QA PROD 15-dic); Personas `qa prod` (Gate y QA PROD 14 y 16-dic) | **Todavía no**: faltan sus QA PROD; la PK compuesta solo coincide en 9.792 filas |

## Resumen
- **Listos ya:** el lote 1 (depósito), Proyectos ×3, decreto_pa, decreto_acceso_academico y centro_anid.
- **Esperan a un producto:** patentes ×2 (Patentes, QA DEV sin fecha), grado_academico_uc (Formaciones académicas en `build`), contrato_pa (Contratos y Personas en `qa prod`).
- **Sin producto definido:** especialidades_medicas.
- **Descripciones a corregir:** `gold_pro` (decreto_acceso), `academico.proyecto` (proyectos_internos), `cubo_derechos_autor` (derechos_autor), `gold_dev.academicos` (acuerdos). El estado del padre en Productos base no siempre calza con sus subtareas (Cursos dictados UC, Formaciones académicas, Patentes).
- No se leyeron los comentarios de las tareas ni los `.sql` adjuntos: pueden citar otros productos.
