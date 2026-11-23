-- Generado 2026-11-11 15:14 desde productos.csv y columnas.csv
-- Catálogo de destino: gold_dev. REVISAR antes de ejecutar. Los tags requieren APPLY TAG.
ALTER TABLE gold_dev.academico.estaciones_regionales UNSET TAGS ('steward_producto', 'steward_origen');
ALTER TABLE gold_dev.academico.estaciones_regionales SET TAGS ('data_steward_producto' = 'DDC - Analista QA', 'data_steward_origen' = 'Coordinador Ejecutivo RCER UC');
