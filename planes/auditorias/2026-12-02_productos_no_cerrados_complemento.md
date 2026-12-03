# Complemento a la auditoría de productos no cerrados (2026-12-02)

Complementa `planes/auditorias/2026-12-02_productos_no_cerrados.md` (y su `.pdf` y `.xlsx`). Lo escribí al descubrir que **dos hilos de la misma sesión redactaron el mismo documento en paralelo** y el segundo en grabar sustituyó al primero. Aquí queda lo que el otro documento no trae. No contiene datos personales.

## 1. Hallazgos del hilo principal (no vienen de los auditores)
1. **Decretos: los `id_decreto` repetidos son 128, no 17.** La tarea (comentario del 28-oct) dice 17. La medición del 1-dic en Silver y Gold de producción da 128 códigos con más de un RUT, con los mismos datos salvo el RUT. Es un tema de datos personales (nivel A) que ya se trata en los planes de decretos de este proyecto.
2. **Patentes en producción mantiene columnas de versiones antiguas** (245 fuera del contrato, varias con datos personales). Ya está confirmado por Ingeniería: el nodo de MERGE solo agrega columnas. Ninguna subtarea ni comentario de la tarea lo recoge, y las 4 revisiones QA se hicieron sobre `gold_dev`: no miden lo que hay en producción. Sabáticos, Acuerdos, Secretos y Spin-Offs tienen el mismo problema; no están en esta lista porque ya están cerrados.
3. **Los QA de dev no miden producción.** Ninguna Sección 5 registra una reconciliación `gold_dev` contra `gold_prod`. Personas es la excepción, en el smoke test del 25-nov, y justamente detectó 3.382 diferencias.
4. **Contratos ya está en producción desde el 2-nov** (un comentario dice «lista en producción», con 16 registros menos que dev); el smoke test es del 24-nov. «Detener» significa no ampliar ni avanzar hasta regularizar el Gate, no apagar el producto; eso lo decide el Coordinador.

## 2. Verificación de esquema de `gold_dev` (2-dic, solo nombres de columnas y tipos)
- **Orden de las columnas de auditoría** (norma: `fuente_origen`, `fecha_creacion_origen`, `fecha_actualizacion_origen`, `fecha_creacion`, `fecha_actualizacion`, al final): cumplen `estaciones_regionales`, `decretos`, `contratos`, `funcionario.personas`, `cargos_unipersonales` y `centros_anid`. **No cumplen** `patentes`, `cursos_uc` y `eventos_academicos`. `proyectos` tiene las de auditoría en el medio y tres columnas de negocio después.
- **`rut` y `dv` sin sufijo del dominio:** `cargos_unipersonales`, `creaciones_artisticas`, `proyectos_creaciones_artisticas`, `publicaciones` (esta solo `rut`). Las tres últimas no tienen columnas de auditoría; `proyectos_creaciones_artisticas` trae nombres sin normalizar (`name`, `fecha_de_inicio_rol`).
- **Objetos paralelos o de prueba en `gold_dev.academico`:** `patente` y `patentes`; `secreto_comercial` y `secretos_comerciales`; `estacion_regional` y `estaciones_regionales`; `persona`; `cursos` y `cursos_uc`; `formacion_academica_*` y `formaciones_academicas` con `_test` y `_testmvp`; `__materialization_*` y `event_log_*`. Algunos Build usan `gold_dev.security_prueba.*` como destino (Decretos y Cursos).

## 3. Diferencias de criterio respecto del otro documento
| Producto | Dev en el otro documento | Dev en mi lectura | Por qué |
|---|---|---|---|
| Proyectos | aprobar con cambios (seguir en Build) | **detener** | La QA formal no está hecha (la del 11-nov no tiene puntajes ni veredicto; QA-01 y QA-11 fallan en un comentario) y faltan 462, 609 y 581 registros frente a DWI |
| Presentación en Eventos Académicos | aprobar con cambios | **detener** | La última QA real es «Rechazada» (2-jul), la «Primera revisión» del 2-dic está vacía y conviven dos definiciones de PK y de clasificación |
| Unidades Académicas | aprobar con cambios (spec) | **detener** hasta reescribir la spec | La spec contradice el alcance reducido del 5-ago, tiene dos secciones 3 y reglas QA con columnas inexistentes |
| ref_personas | aprobar con cambios | **detener** y restringir el acceso | Verificado: ya está en `gold_prod.gobernanza` con ~489 mil RUT, sin clasificación, Data Owner, RLS ni Gate |
| Patentes | prod: detener | prod: **detener, severidad crítica** | Por el hallazgo 2 de la sección 1 |

La decisión entre las dos lecturas es del Coordinador y de Victor; ambas coinciden en que **ningún producto con objeto puede pasar a producción como está**.

## 4. Verificación de PK en las tablas reales (2-dic, solo conteos; sesión de Databricks renovada)
Duplicados y nulos de la PK que declara cada spec, en `gold_dev` y en `gold_prod`.
| Producto (tabla) | PK declarada | `gold_dev` | `gold_prod` | Lectura |
|---|---|---|---|---|
| Patentes (`academico.patentes`) | `id_patente` + `rut_academico` | 3.336 filas, 0 nulos, 0 duplicados | 3.332 filas, 0 nulos, 0 duplicados | **Cumple QA-01 y QA-05 hoy.** Los 4 registros con PK nula ya no están en la tabla; la spec (dice 1 caso) y las QA (dicen 4) quedaron desactualizadas |
| Contratos (`funcionario.contratos`) | `id_contrato` (y `id_contrato` + `numero_modificacion`) | 120.771 filas, sin nulos ni duplicados | 120.768 filas, sin nulos ni duplicados | **`id_contrato` solo es único**: la PK simple decidida el 1-dic es viable. Faltan actualizar spec, QA y documentación |
| Estaciones Regionales (`academico.estaciones_regionales`) | `id_estacion_regional` + `rut_academico` + `rol_academico` | 119 filas, sin nulos ni duplicados | **no existe en `gold_prod`** | Cumple en dev; no hay objeto en producción |
| Decretos (`academico.decretos`) | `id_decreto` + `rut_academico` + `id_unidad_academica` | 95.131 filas, sin nulos ni duplicados | 95.131 filas, sin nulos ni duplicados | PK compuesta cumple. **`id_decreto` solo se repite: 128 códigos, 256 filas, en dev y en prod** (la tarea dice 17) |
| Personas (`funcionario.personas`) | `id_buk` | 26.243 filas | 26.241 filas | **`id_buk` y `rut_funcionario` son únicos y sin nulos en ambos ambientes.** Los «160 RUT con más de un `id_buk`» y las «384-386 filas problemáticas» del Build ya no existen en la tabla: la spec, el QA y el comentario están desactualizados |
| Cursos dictados UC (`academico.cursos_uc`) | `id_imparticion_curso` (y `periodo_academico` + `nrc` + `rut_academico`) | 196.811 filas, 0 duplicados | 201.629 filas, 0 duplicados | Ambas combinaciones son únicas. **Producción tiene 4.818 filas más que dev (2,4 %)**; el QA de noviembre decía 0,66 % |
| Proyectos (`academico.proyectos`) | `id_proyecto_origen` + `rut_academico` + `rol_academico` | 48.121 filas, sin nulos ni duplicados | **no existe en `gold_prod`** | Cumple en dev; sin objeto en producción |
| Eventos académicos (`academico.eventos_academicos`) | `id_evento` + `rut_academico` | 46.345 filas, sin nulos ni duplicados | **no existe en `gold_prod`** | Cumple en dev; el «se solicita paso a prod» del 13-jul no se concretó |
| Cargos unipersonales (`academico.cargos_unipersonales`) | `activity_instance_id` | 5.714 filas, **9 códigos repetidos (18 filas)** | **no existe en `gold_prod`** | Confirma los «9 casos de un id con 2 RUT»: con esa PK no es única |
| Creación artística (`proyectos_creaciones_artisticas`, `creaciones_artisticas`) | `id_proyecto` + `rut_academico` | **la columna `id_proyecto` no existe** en ninguna de las dos | no existen en `gold_prod` | Los objetos que hay no calzan con la spec: el producto no está construido según ella |
| Publicación académica (`academico.publicaciones`) | sin spec (candidata: publicación + `rut_academico`) | `rut` solo no es único (5.590 códigos repetidos, 102.874 filas en esos grupos) | **no existe en `gold_prod`** | Sin PK definida; no hay base para pasar a producción |
| ref_personas (`gobernanza.ref_personas`) | `rut` | 488.945 filas, 0 duplicados, 0 nulos | **489.302 filas, 0 duplicados, 0 nulos** | **Ya está en producción** con el RUT de ~489 mil personas. Tiene `rut`/`dv` sin sufijo y no tiene `fuente_origen` ni las fechas de origen. El nombre `huella_registro` está bien escrito (el «huello» de la ficha era un error de la tarea, no de la tabla) |

**Efectos sobre la sentencia**
1. **«Detener en producción» para Estaciones Regionales, Proyectos, Eventos, Creación artística, Publicación académica y Cargos significa «no promover»**: esas tablas no existen en `gold_prod`. Para Patentes, Contratos, Decretos, Personas, Cursos y ref_personas sí hay objeto en producción, y «detener» es no avanzar ni ampliar el acceso hasta cerrar el Gate.
2. **Personas y Patentes:** el problema de PK que figura en la tarea ya no es real en la tabla; hay que corregir spec, QA y documentación, no la tabla. Es una buena noticia: la calidad del dato mejoró más rápido que la documentación.
3. **Contratos:** la PK simple es válida; el cambio puede cerrarse en spec y QA.
4. **Cursos:** la diferencia entre ambientes subió de 0,66 % a 2,4 %; hay que explicarla antes de entregar a Portafolio el 18-dic.
5. **Decretos:** los 128 `id_decreto` repetidos están igual en dev y prod; el riesgo está en los consumidores que usen `id_decreto` o `numero_solicitud` como llave.

**Limpiado:** el script y los archivos de consulta se borraron; no se escribió nada en Databricks.
