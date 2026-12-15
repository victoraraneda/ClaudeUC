/****** Object:  View [dwi].[cubo_derechos_autor_pa]    Script Date: 11-11-2025 16:52:48 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

create view [dwi].[cubo_derechos_autor_pa] as
select 
id_airtable,
rut,
id_interno,
titulo_de_la_obra,
categoria,
n_registro,
fecha_de_registro,
facultad_principal,
facultades_instituciones_secundarias
from airtable.pa_derechos_autor
GO

