/****** Object:  View [dwi].[cubo_spinoffs_pa]    Script Date: 11-11-2025 17:02:25 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO


/*create view cubo_spinoffs_pa*/

-- drop view dwi.cubo_spinoffs_pa

CREATE VIEW [dwi].[cubo_spinoffs_pa] AS 
SELECT
    id_airtable,
    rut AS numero,
    id,
    nombre,
    tecnologia_asociada,
    a_constitucion,
    cantidad_con_propiedad_intelectual -- columna modificada
    --cantidad_sin_propiedad_intelectual (columna eliminada)
FROM
    airtable.pa_spinoffs;
GO

