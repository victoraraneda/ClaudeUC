/****** Object:  View [dwi].[cubo_acuerdos_transferencia_pa]    Script Date: 11-11-2025 16:46:39 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

create view [dwi].[cubo_acuerdos_transferencia_pa] as
select 
id_airtable,
rut,
id,
tecnologia,
fecha_contrato,
licenciatario,
animo_de_retribucion_comercial,
licencia_exclusiva,
genero_lider,
activos_propiedad_intelectual_incluidos,
fecha_vigencia,
vigencia,
n_patentes,
n_da_software,
n_knowhow,
cantidad_da,
n_variedades_vegetales,
n_secreto_industrial,
facultad_1
from airtable.pa_acuerdos_transferencia
GO

