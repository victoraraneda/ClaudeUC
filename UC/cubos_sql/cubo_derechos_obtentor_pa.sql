/****** Object:  View [dwi].[cubo_derechos_obtentor_pa]    Script Date: 11-11-2025 16:54:22 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

create view [dwi].[cubo_derechos_obtentor_pa] as
select 
id_airtable,
rut,
referencia_interna,
especie_de_la_variedad_nombre_comun,
nombre_variedad,
estado_proceso_registro,
fecha_de_registro,
n_de_registro,
pais,
facultad_principal,
departamento_u_otras_facultades
from airtable.pa_derechos_obtentor
GO

