# Inventario de `silver_dev` y su categoría (2026-12-09)

Lectura de `information_schema` (solo metadatos, sin filas). Detalle por tabla: `inventario_silver_dev_2026-12-09.csv`.

**600 objetos en 40 esquemas**: Tabla de datos 334, Staging (stg_) 169, Prueba / temporal 39, Streaming table (ingesta) 36, Control técnico 9, Vista 6, Documentación / metadatos 4, Auxiliar 3. Columnas de texto (STRING) en objetos que requieren clase: **6755**; en staging (por decidir): 2335; total en `silver_dev`: 9950.

| Esquema | Sistema / fuente | Dominio | Objetos | Columnas | STRING | STRING a clasificar | Categorías |
|---|---|---|---|---|---|---|---|
| _docs | Documentación interna (catálogo y perfiles) | Metadatos | 4 | 37 | 29 | 0 | Documentación / metadatos 4 |
| admision | Admisión | Estudiantes | 18 | 588 | 292 | 146 | Tabla de datos 9, Staging (stg_) 9 |
| airtable | Airtable (auxiliares) | Investigación | 5 | 17 | 4 | 2 | Tabla de datos 3, Auxiliar 1, Staging (stg_) 1 |
| airtable_vri | Airtable VRI | Investigación y vinculación | 74 | 1240 | 689 | 684 | Tabla de datos 37, Streaming table (ingesta) 36, Prueba / temporal 1 |
| baninst1 | Banner (institucional) | Estudiantes | 2 | 70 | 66 | 33 | Tabla de datos 1, Staging (stg_) 1 |
| banner_adap | Banner (ADAP) | Estudiantes | 1 | 21 | 5 | 5 | Tabla de datos 1 |
| banner_uc | Banner UC | Estudiantes | 5 | 91 | 30 | 3 | Tabla de datos 2, Staging (stg_) 2, Prueba / temporal 1 |
| buk | BUK | RRHH / funcionarios | 56 | 1480 | 955 | 441 | Staging (stg_) 29, Tabla de datos 27 |
| cddoc_plataforma | CDDOC plataforma | Docencia | 37 | 352 | 143 | 140 | Tabla de datos 36, Prueba / temporal 1 |
| consultas_mstr_finan | MicroStrategy finanzas | Finanzas | 6 | 76 | 64 | 32 | Tabla de datos 3, Staging (stg_) 3 |
| contrato | Contratos | Gestión | 2 | 4 | 4 | 4 | Tabla de datos 2 |
| corporativo | Corporativo | Transversal | 6 | 42 | 12 | 6 | Tabla de datos 3, Staging (stg_) 3 |
| dac__concursos | DAC concursos (Airtable) | Investigación | 16 | 833 | 645 | 609 | Staging (stg_) 8, Tabla de datos 7, Auxiliar 1 |
| dase | DASE | Estudiantes | 4 | 147 | 25 | 25 | Tabla de datos 4 |
| decretos | Decretos | Gestión académica | 4 | 154 | 148 | 74 | Tabla de datos 2, Staging (stg_) 2 |
| dinv__subinter__gesti_n_de_proyectos_internacionales | DINV subvenciones internacionales | Investigación | 15 | 628 | 457 | 420 | Tabla de datos 7, Staging (stg_) 7, Auxiliar 1 |
| dinv__subnac__gestion | DINV subvenciones nacionales | Investigación | 7 | 407 | 276 | 254 | Tabla de datos 4, Staging (stg_) 3 |
| dtd__licencias | DTD licencias | Transferencia tecnológica | 6 | 214 | 158 | 145 | Tabla de datos 3, Staging (stg_) 3 |
| dtd__patentes | DTD patentes | Transferencia tecnológica | 10 | 492 | 398 | 367 | Tabla de datos 5, Staging (stg_) 5 |
| dtd__proyectos | DTD proyectos | Transferencia tecnológica | 11 | 649 | 476 | 441 | Tabla de datos 6, Staging (stg_) 5 |
| dtd__spinoff | DTD spin-off | Transferencia tecnológica | 6 | 161 | 137 | 129 | Tabla de datos 3, Staging (stg_) 3 |
| estudiantes | Estudiantes (modelado Banner/Saturn) | Estudiantes | 33 | 887 | 596 | 0 | Prueba / temporal 33 |
| export_process | Procesos de exportación | Técnico | 2 | 19 | 10 | 0 | Control técnico 2 |
| general | General | Transversal | 12 | 150 | 104 | 56 | Tabla de datos 6, Staging (stg_) 6 |
| histacademico | Histórico académico | Estudiantes | 20 | 158 | 56 | 28 | Tabla de datos 10, Staging (stg_) 10 |
| iam | IAM | Seguridad / identidad | 2 | 22 | 10 | 5 | Tabla de datos 1, Staging (stg_) 1 |
| lista_transversal | Listas transversales | Transversal | 7 | 14 | 14 | 14 | Tabla de datos 7 |
| odsmgr | ODS manager | Técnico | 1 | 29 | 14 | 14 | Tabla de datos 1 |
| portafolio | Portafolio Académico | Académicos | 26 | 287 | 64 | 32 | Tabla de datos 13, Staging (stg_) 13 |
| rai | RAI | Por confirmar | 3 | 34 | 12 | 8 | Tabla de datos 2, Staging (stg_) 1 |
| rcer | RCER | Por confirmar | 4 | 88 | 64 | 58 | Tabla de datos 2, Staging (stg_) 2 |
| regacad | Registro académico | Estudiantes | 6 | 166 | 68 | 34 | Tabla de datos 3, Staging (stg_) 3 |
| rplc_gob_datos | Réplica gobierno de datos | Por confirmar | 72 | 2342 | 2102 | 1051 | Tabla de datos 36, Staging (stg_) 36 |
| rplc_hrprod | Réplica HR prod | RRHH / funcionarios | 2 | 48 | 28 | 14 | Tabla de datos 1, Staging (stg_) 1 |
| saturn | Saturn (Banner) | Estudiantes | 55 | 1278 | 856 | 856 | Tabla de datos 55 |
| sipa | SIPA | Académicos | 1 | 210 | 208 | 208 | Tabla de datos 1 |
| uc_banner | Banner (UC) | Estudiantes | 24 | 424 | 242 | 121 | Tabla de datos 12, Staging (stg_) 12 |
| vicente_f_test | Pruebas personales | Prueba | 2 | 83 | 75 | 0 | Prueba / temporal 2 |
| vinculacion_territorial | Vinculación territorial | Vinculación | 26 | 570 | 387 | 296 | Tabla de datos 19, Vista 6, Prueba / temporal 1 |
| watermark | Watermark (control de carga) | Técnico | 7 | 112 | 27 | 0 | Control técnico 7 |
