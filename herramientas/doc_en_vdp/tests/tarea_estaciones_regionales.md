## **Introducción**
_Responsable: Coordinador_

1. **Nombre del producto:** estaciones\_regionales
2. **Tipo de producto:** Tabla
3. **Dominio de datos:** Académico

## **Sección 1 — Intake / Definición**

Data owner(s)

| Sistema de origen (Silver) | Data Owner | Data Steward |
| ---| ---| --- |
| Airtable VRIP | Director/a de Investigación, DINV | Coordinador Ejecutivo RCER UC |

## **Sección 3 — Especificación Gold (Spec)**

🏷️ **Identificación del producto**

| Atributo | Valor |
| ---| --- |
| Nombre del producto | estaciones\_regionales |
| Descripción del producto | Tabla que registra la participación histórica y vigente de académicos UC (Académico Miembro y Director) en Estaciones Regionales UC, según lo gestionado en Airtable VRIP, indicando la estación, el tipo de vínculo (rol) y el período de participación. |
| Objetivo del producto | Permitir a VRIP y Portafolio Académico identificar qué académicos UC participan o han participado en Estaciones Regionales UC, y las características de dicha participación (estación, rol, período), para apoyar el seguimiento y gestión de la Red de Centros y Estaciones Regionales UC (RCER). |
| Nombre técnico | gold\_dev.academico.estaciones\_regionales / gold\_prod.academico.estaciones\_regionales |
| Dominio de datos | Académico |
| Data Owner | Director/a de Investigación, DINV |
| Detalle Data Owner | Director/a de Investigación, DINV |
| Data Steward de origen | Coordinador Ejecutivo RCER UC |
| Detalle Data Steward | Coordinador Ejecutivo RCER UC |
| Data Steward del producto | DDC - Analista QA |
| Responsable técnico | Belén Zelada |
| Clasificación del producto | Interno |
| Tasa de actualización | Semanal |

* * *

📥 **Fuentes de datos (inputs)**

Sistemas

| \# | Nombre fuente | Sistema de origen | Capa de ingesta |
| ---| ---| ---| --- |
| 1 | Airtable VRIP | Sistema interno | Silver |

Tablas

| \# | Nombre fuente | Sistema de origen | Capa de ingesta |
| ---| ---| ---| --- |
| 1 | silver\_dev.rcer.roles\_rcer | Airtable VRIP | Silver |
| 2 | silver\_dev.rcer.centros\_y\_estaciones\_regionales\_uc | Airtable VRIP | Silver |

* * *

📐 **Especificación del modelo de datos**

**Granularidad**

¿Qué representa una fila en esta tabla? La participación de un académico UC (rol Académico miembro o Director) en una Estación Regional UC específica, para un período de vínculo determinado. Un mismo académico puede tener más de un rol registrado en la misma estación.

¿Qué SÍ entra en la tabla? Participaciones registradas en roles\_rcer con rol\_rcer IN ('Académico Miembro', 'Director').

¿Qué NO entra en la tabla? Participaciones con rol Colaborador o Estudiante Doctorado.

🔑 **Llaves e identificadores**

| Campo | ¿Es PK? |
| ---| --- |
| id\_estacion\_regional | Sí |

🗓️ **Campos requeridos (mínimo esperado)**

| Campo | Tipo | Descripción | Regla de negocio | Clasificación de sensibilidad | Tag de clasificación |
| ---| ---| ---| ---| ---| --- |
| id\_estacion\_regional | STRING | Identificador de la Estación Regional UC | Viene de centro\_estacion\_rol | Normal | normal |
| huella\_registro | STRING | Huella (hash) calculada sobre las columnas de negocio del registro | Hash calculado sobre columnas de negocio | Normal | normal |
| rut\_academico | BIGINT | RUT del académico, sin DV | Derivado de rut\_rol | Personal | personal |
| dv\_academico | STRING | Dígito verificador del RUT del académico | Derivado de rut\_rol | Personal | personal |
| nombre\_estacion\_regional | STRING | Nombre de la Estación Regional UC | Viene de rcer\_nombre\_en\_espaniol | Normal | normal |
| rol\_academico | STRING | Tipo de vínculo del académico con la estación (vocabulario controlado) | Viene de rol\_rcer | Normal | normal |
| vigencia\_rol | STRING | Vigencia del rol (vocabulario controlado) | Viene de estado\_rol | Normal | normal |
| fecha\_inicio\_rol | DATE | Fecha de inicio del rol en la estación | Viene de fecha\_inicio\_rol | Normal | normal |
| fecha\_termino\_rol | DATE | Fecha de término del rol en la estación | Viene de fecha\_termino\_rol | Normal | normal |
| fuente\_origen | STRING | Sistema de origen del registro | Siempre "Airtable VRIP" | Normal | normal |
| fecha\_creacion | TIMESTAMP | Fecha de creación del registro en Gold | Generado por pipeline | Normal | normal |
| fecha\_actualizacion | TIMESTAMP | Fecha de última actualización del registro en Gold | Generado por pipeline | Normal | normal |
| fecha\_creacion\_origen | TIMESTAMP | Fecha de creación del registro en el sistema de origen | Generado por pipeline | Normal | normal |
| fecha\_actualizacion\_origen | TIMESTAMP | Fecha de última actualización del registro en el sistema de origen | Generado por pipeline | Normal | normal |
