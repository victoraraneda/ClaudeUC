/****** Script for SelectTopNRows command from SSMS  ******/
SELECT TOP (1000) [id]
      ,[collection]
      ,[dc.areadearte[]]]
      ,[dc.article.number[]]] AS numero_articulo_publicado
      ,[dc.concurso[]]] AS concurso_de_arte_y_cultura
      ,[dc.contributor.author] AS autor_o_autores
      ,[dc.contributor.author[]]] 
      ,[dc.contributor.editor] AS editor
      ,[dc.contributor.editor[]]]
      ,[dc.contributor.other] AS fac_esc_inst_uc
      ,[dc.contributor.other[]]]
      ,[dc.date.accessioned] AS posesion_dspace
      ,[dc.date.accessioned[]]]
      ,[dc.date.available] AS dispocision_publica
      ,[dc.date.available[]]]
      ,[dc.date.concesion[]]] AS fecha_patente
      ,[dc.date.created[]]] AS fecha_creacion
      ,[dc.date.issued] AS fecha_publicacion
      ,[dc.date.issued[]]] 
      ,[dc.date.updated] AS ultima_actualizacion
      ,[dc.date.updated[]]] 
      ,[dc.date[]]] AS fecha_embargo
      ,[dc.description] AS notas_tesis_informacion
      ,[dc.description.abstract] AS resumen_o_sumario
      ,[dc.description.abstract[]]] 
      ,[dc.description.funder] AS agencias_financiacion_subencion
      ,[dc.description.funder[]]] 
      ,[dc.description.provenance] AS historial_custodia
      ,[dc.description.provenance[]]]
      ,[dc.description.provenance[en]]]
      ,[dc.description.version] AS estado
      ,[dc.description[]]] 
      ,[dc.estado.patente] AS estado_patentamiento
      ,[dc.estado.patente[]]]
      ,[dc.estamento1[]]] AS estamento_autor_1
      ,[dc.estamento2[]]] AS estamento_autor_2
      ,[dc.estamento3[]]] AS estamento_autor_3
      ,[dc.estamento4[]]] AS estamento_autor_4
      ,[dc.format.extent] AS tamaño
      ,[dc.format.extent[]]] 
      ,[dc.fuente.origen] AS fuente_informacion
      ,[dc.fuente.origen[]]]
      ,[dc.identifier.UA[]]] AS unidad_academica_patentes
      ,[dc.identifier.citation] AS cita_bibliografica
      ,[dc.identifier.citation[]]] AS numero_concesiones_patentes
      ,[dc.identifier.concesion[]]]
      ,[dc.identifier.converisid] AS id_publicacion_converis
      ,[dc.identifier.doi] AS id_objeto_digital
      ,[dc.identifier.doi[]]] 
      ,[dc.identifier.eisbn] AS isbn_electronico
      ,[dc.identifier.eisbn[]]] 
      ,[dc.identifier.eissn] AS issn_electronico
      ,[dc.identifier.eissn[]]]
      ,[dc.identifier.govdoc] AS numero_solicitud_patente
      ,[dc.identifier.govdoc[]]]
      ,[dc.identifier.isbn] AS inter_stand_book_number
      ,[dc.identifier.isbn[]]]
      ,[dc.identifier.issn] AS inter_stand_serial_number
      ,[dc.identifier.issn[]]]
      ,[dc.identifier.pubmedid] AS id_pubmed
      ,[dc.identifier.pubmedid[]]]
      ,[dc.identifier.scieloid[]]] AS id_scielo
      ,[dc.identifier.scopusid] AS id_scopus
      ,[dc.identifier.scopusid[]]]
      ,[dc.identifier.uri] AS id_uniforme_recurso
      ,[dc.identifier.uri[]]] 
      ,[dc.identifier.wosid] AS id_wos
      ,[dc.identifier.wosid[]]]
      ,[dc.identifier.zcode1[]]]
      ,[dc.informacion.autoruc]
      ,[dc.informacion.autoruc[]]]
      ,[dc.information.autoruc] AS inf_autores_uc
      ,[dc.information.autoruc[]]]
      ,[dc.issue.numero] AS numero_publicacion_volumen
      ,[dc.issue.numero[]]]
      ,[dc.language.iso] AS iso_idioma_contenido
      ,[dc.language.iso[]]] 
      ,[dc.lugar.publicacion] AS lugar_publicacion
      ,[dc.lugar.publicacion[]]]
      ,[dc.nota.acceso] AS tipo_acceso --(completo o resumen)
      ,[dc.nota.acceso[]]]
      ,[dc.pagina.final] AS pagina_final
      ,[dc.pagina.final[]]] 
      ,[dc.pagina.inicio] AS pagina_inicial
      ,[dc.pagina.inicio[]]] 
      ,[dc.pais] AS pais_publicacion
      ,[dc.pais[]]]
      ,[dc.presentacion] AS tipo_prioridad_patente
      ,[dc.presentacion[]]]
      ,[dc.publisher] AS publisher
      ,[dc.publisher[]]]
      ,[dc.relation.isformatof] AS forma_fisica_adicional
      ,[dc.relation.isformatof[]]]
      ,[dc.relation.ispartof] AS referencias
      ,[dc.relation.ispartof[]]]
      ,[dc.relation.ispartofseries[]]] AS nombre_serie
      ,[dc.relation.uri[]]] AS enlace_recurso_web
      ,[dc.relation[]]] AS referencias
      ,[dc.revista] AS nombre_revoista
      ,[dc.revista[]]]
      ,[dc.revista[es_ES]]]
      ,[dc.rights.access] AS tipo_acceso
      ,[dc.rights.access[]]] 
      ,[dc.rights.holder[]]] AS propietario_derechos_autor
      ,[dc.rights[]]] AS terminos_uso_reproduccion
      ,[dc.solicitante] AS institucion_reponsable --de solicitar la obra
      ,[dc.solicitante[]]]
      ,[dc.subject] AS terminos_no_controlados
      ,[dc.subject.ddc] AS num_clasif_decimal_dewey
      ,[dc.subject.ddc[]]]
      ,[dc.subject.dewey[]]] AS materia_asoc_dewey
      ,[dc.subject.dewey[es_ES]]]
      ,[dc.subject.other] AS num_clasif_bibl_cong
      ,[dc.subject.other[]]]
      ,[dc.subject.other[es_ES]]]
      ,[dc.subject[]]]
      ,[dc.subject[es_ES]]]
      ,[dc.territorialidad] AS patente_nac --Chile o extranjero
      ,[dc.territorialidad[]]]
      ,[dc.title] AS titulo
      ,[dc.title.alternative] AS titulo_alternativo
      ,[dc.title.alternative[]]]
      ,[dc.title.alternative[es_ES]]]
      ,[dc.title[]]]
      ,[dc.title[es_ES]]]
      ,[dc.type] AS genero_contenido
      ,[dc.type[]]]
      ,[dc.volumen] AS volumen_publicacion
      ,[dc.volumen[]]]
      ,[dc.zcode.1] AS cod_pers_autor1
      ,[dc.zcode.10] AS cod_pers_autor10
      ,[dc.zcode.10[]]]
      ,[dc.zcode.1[]]]
      ,[dc.zcode.2] AS cod_pers_autor2
      ,[dc.zcode.2[]]]
      ,[dc.zcode.3] AS cod_pers_autor3
      ,[dc.zcode.3[]]]
      ,[dc.zcode.4] AS cod_pers_autor4
      ,[dc.zcode.4[]]]
      ,[dc.zcode.5] AS cod_pers_autor5
      ,[dc.zcode.5[]]]
      ,[dc.zcode.6] AS cod_pers_autor6
      ,[dc.zcode.6[]]]
      ,[dc.zcode.7] AS cod_pers_autor7
      ,[dc.zcode.7[]]]
      ,[dc.zcode.8] AS cod_pers_autor8
      ,[dc.zcode.8[]]]
      ,[dc.zcode.9] AS cod_pers_autor9
      ,[dc.zcode.9[]]]
      ,[sipa.afi.uc] AS afiliacion_uc
      ,[sipa.afi.uc[]]]
      ,[sipa.codpersvinculados] AS codigo_autores_vinculados
      ,[sipa.codpersvinculados[]]]
      ,[sipa.fecha.validacionbiblio] AS fecha_validacion
      ,[sipa.fecha.validacionbiblio[]]]
      ,[sipa.fecha.validavinculacion] AS fecha_validacion_vinculacion --compuesta
      ,[sipa.fecha.validavinculacion[]]]
      ,[sipa.fecha.vinculacion] AS fecha_vinculacion --compuesta
      ,[sipa.fecha.vinculacion[]]]
      ,[sipa.fechainicio] AS inicio_obra
      ,[sipa.identifier.ha] AS id_historial_academico
      ,[sipa.identifier.ha[]]] 
      ,[sipa.identifier.repositoriouc[]]] AS cod_repositorio_uc
      ,[sipa.index] AS index_publicacion
      ,[sipa.index[]]] 
      ,[sipa.otra.index] AS nombre_indexacion
      ,[sipa.otra.index[]]]
      ,[sipa.revision] 
      ,[sipa.revision[]]]
      ,[sipa.titulovariante] AS otras_formas_titulo
      ,[sipa.trazabilidad]
      ,[sipa.trazabilidad[]]]
      ,[sipa.validacionbiblio] AS estado_publicacion
      ,[sipa.validacionbiblio[]]]
      ,[sipa.validacionsipa] AS estado_publicacion_sipa
      ,[sipa.validacionsipa[]]]
      ,[sipa.vinculacionsipa] AS estado_vinculacion_sipa
      ,[sipa.vinculacionsipa[]]]
  FROM [SIPA].[export_sipa]

  select distinct [sipa.vinculacionsipa] AS estado_vinculacion_sipa
      ,[sipa.vinculacionsipa[]]]
  FROM SIPA.export_sipa

