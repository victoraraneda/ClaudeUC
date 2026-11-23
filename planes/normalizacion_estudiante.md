# Normalización `estudiantes` → `estudiante` (plan, sin ejecutar)

Actualizado 2026-11-11 con tus decisiones. Solo lectura sobre `gold_dev`, `gold_prod` (referencia) y
`system.access.table_lineage` (últimos 120 días). No se modificó nada.

## 1. Decisiones tomadas
- Los **renombres de tabla** son correctos, incluido `grados_y_titulos` → `graduaciones`.
- Los **cambios de columnas del esquema nuevo son intencionales** (norma `_estudiante`, tipos LONG, etc.).
- `gold_prod` se usa solo como referencia (saber qué hay y cómo se consume), no como foco del cambio.
- `sqlassets` tiene solo 2 vistas porque las demás aún no se han pedido a producción; las vistas en
  desarrollo viven en los notebooks de `/Productos_de_datos/Vistas` y en `gold_dev.views`.
- El equipo ya está migrando las tablas de estudiantes: el contraste se hace sobre lo que ya existe en dev.
- Los consumidores sensibles están en [consumidores_sensibles_estudiantes.md](consumidores_sensibles_estudiantes.md).
- Los consumidores de dev se revisan **al final**.
- Se aprueba el orden de cambios de la sección 5.

## 2. Mapeo de tablas (legado → nuevo)
| Legado (`estudiantes`) | Nuevo (`estudiante`) |
|---|---|
| `persona` | `personas` |
| `estado_academico` | `estados_academicos` |
| `graduacion` y `grados_y_titulos` | `graduaciones` |
| `plan_de_estudios` | `planes_estudios` |
| `plan_periodico` | `planes_periodicos` |

Sin cambio de nombre (solo de esquema): `cursos`, `notas`, `secciones`, `secciones_registradas`,
`periodos_academicos`, `programas_academicos`, `transferencias_externas`, `transferencias_internas`,
`estudiantes_en_intercambio`, `master_data`, `general`.

## 3. Diferencias de columnas (intencionales)
| Tabla | Diferencia |
|---|---|
| `personas` | `rut`→`rut_estudiante`, `dv`→`dv_estudiante`, `nombres`→`nombres_estudiante`, `fecha_nacimiento`→`fecha_nacimiento_estudiante`, `fecha_defuncion`→`fecha_defuncion_estudiante`, `sexo`→`genero_estudiante`. El legado tiene además `apellidos`. El legado de prod trae también `direccion_1..4`, `id_nacionalidad`, `nacionalidad`. |
| `secciones_registradas` | `rut`→`rut_estudiante`; `id_inscripcion` e `id_seccion` INT→LONG; `id_calificacion` STRING→LONG. |
| `transferencias_externas` | `id_calificacion` STRING→LONG. |
| `general` | `FLG_VIGENTE`→`flg_vigente` (sin efecto: no distingue mayúsculas); `creditos` STRING→DOUBLE. |
| `estados_academicos` | El legado tiene `periodo_academico_sorlfos`, el nuevo no. |
| `graduaciones` | Agrega `major_id`, `grado_academico`, `estado_grado`, `id_estado_grado`. |

Sin diferencias de columnas: `cursos`, `master_data`, `notas`, `periodos_academicos`, `programas_academicos`,
`planes_estudios`, `planes_periodicos`, `transferencias_internas`, `estudiantes_en_intercambio`, `secciones`.

## 4. Contraste de volúmenes (solo conteos)
Referencia más fiable: legado de prod (se actualiza a diario). El legado de dev está desactualizado en varias.

| Nuevo (dev) | Filas nuevo | Legado dev | Legado prod | Lectura |
|---|---:|---:|---:|---|
| general | 11.800.652 | 11.800.652 | 11.804.076 | coincide con legado dev |
| master_data | 264.044 | 264.049 | 264.174 | ok |
| notas | 11.043.083 | 11.043.823 | 11.044.550 | ok |
| secciones_registradas | 10.987.686 | 10.988.258 | 10.988.737 | ok |
| personas | 487.192 | 486.417 | 488.770 | ok |
| planes_periodicos | 2.792.331 | 2.822.798 | 2.799.989 | ok |
| estados_academicos | 2.520.988 | 3.235.729 | 2.522.576 | el legado dev está inflado; nuevo ≈ prod |
| planes_estudios | 475.965 | 961.786 | 476.820 | el legado dev está duplicado; nuevo ≈ prod |
| secciones | 492.578 | 505.269 | 501.281 | **−1,7 % vs prod: revisar** |
| graduaciones | 187.539 | 175.239 (`graduacion`) / 185.412 (`grados_y_titulos`) | 176.626 | **+6 % vs `graduacion`**: esperable por columnas de grado nuevas; verificar |
| transferencias_externas | 193.613 | 255.532 | 256.033 | **−24 %: el mayor desvío, revisar primero** |
| transferencias_internas | 202.979 | 202.725 | 204.566 | ok |
| cursos | 43.068 | 43.046 | 43.352 | ok |
| programas_academicos | 1.024 | 1.024 | 1.035 | ok |
| periodos_academicos | 208 | 209 | 208 | ok |
| estudiantes_en_intercambio | 5.992 | 5.993 | 6.000 | ok |

Los conteos solo detectan desvíos gruesos. Siguiente nivel: comparar por clave (`EXCEPT` en ambos sentidos sobre
las columnas comunes, solo conteos de diferencias), empezando por `transferencias_externas`, `secciones` y
`graduaciones`.

## 5. Orden de cambios (aprobado)
1. ~~Decidir los cambios de columnas~~ → resuelto: son intencionales.
2. **Completar `estudiante` en dev** y validar contra el legado (sección 4 y comparación por clave).
3. **Repuntar productores VDP**: `Productos_Refinados/estudiantes.general` hoy lee `gold_dev.estudiantes.*`
   pero escribe `gold_dev.estudiante.general`; `(Clone) Cursos Dictados UC` lee `estudiantes.general`.
4. **Vistas de compatibilidad** en el esquema legado (VIEW sobre las tablas nuevas con nombres y tipos antiguos)
   solo para los consumidores que no se puedan migrar de inmediato.
5. **Migrar consumidores** uno a uno, de menor a mayor riesgo. Los sensibles van al final (ver documento aparte).
6. **Revisar consumidores en dev** (al final, como se acordó).
7. **Cutover y retiro del legado** por el flujo habitual con Ingeniería, con commit detallado, cuando el lineage
   no muestre lecturas del legado durante el periodo que se acuerde.

## 6. Dudas abiertas
> Se mantienen ahora en [pendientes_e_incongruencias.md](pendientes_e_incongruencias.md) (archivo único).
> Decisión nueva: `personas` **debe mantener dirección y nacionalidad** (P-01). Lo de abajo queda como historial.

- Objetos sueltos: `gold_prod.estudiantes.general_`, `*_bak`, `graduaciones` (stale desde 2025-01),
  `gold_dev.estudiantes.cursos_test01`, `programas_academicos_1`.
- `personas` nuevo no trae dirección ni nacionalidad que sí tiene el legado de prod: confirmar si se quitan
  a propósito o van en otro producto.
- Causa del desvío de `transferencias_externas` (−24 %) y de `secciones` (−1,7 %).
