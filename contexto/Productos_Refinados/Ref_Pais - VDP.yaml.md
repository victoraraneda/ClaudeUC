# Ref_Pais - VDP  (Productos_Refinados)

id: source_0
template: source
templateVersion: 2.0.0
name: stvnatn
position:
  x: 676.5
  y: 313
description:
  text: Retrieve all data from the table silver_dev.saturn.stvnatn.
  hash: 55c037e0
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.saturn.stvnatn
input: []

---
id: source_1
template: source
templateVersion: 2.0.0
name: choices
position:
  x: 676.5
  y: 458
description:
  text: Load all data from the silver_dev.portafolio.choices table.
  hash: c92a90d3
previewCodeHash: e94db2985b890937
codegenHash: f9bd80fc93b51b62
previewMode: "1000"
config:
  table_source:
    tableName: silver_dev.portafolio.choices
input: []

---
id: sql_2
template: sql
templateVersion: 1.0.0
name: paises
position:
  x: 669.566650390625
  y: 600.9413950602215
description:
  text: Create table with country data including original name, names in Spanish and English, country codes, variants, and notes.
  hash: 7c9d91c6
previewCodeHash: 1b7612db9cfb74b1
codegenHash: 93d0fe419523af76
previewMode: "1000"
config:
  query: "\r

    SELECT 1 AS id, 'Afganistan' AS nombre_original, 'Afganistán' AS nombre_pais_es, 'Afghanistan' AS nombre_pais_en, 'AF' AS iso_alpha2, 'AFG' AS iso_alpha3, '004' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 2 AS id, 'Albania' AS nombre_original, 'Albania' AS nombre_pais_es, 'Albania' AS nombre_pais_en, 'AL' AS iso_alpha2, 'ALB' AS iso_alpha3, '008' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 3 AS id, 'Alemania' AS nombre_original, 'Alemania' AS nombre_pais_es, 'Germany' AS nombre_pais_en, 'DE' AS iso_alpha2, 'DEU' AS iso_alpha3, '276' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 5 AS id, 'Andorra' AS nombre_original, 'Andorra' AS nombre_pais_es, 'Andorra' AS nombre_pais_en, 'AD' AS iso_alpha2, 'AND' AS iso_alpha3, '020' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 6 AS id, 'Angola' AS nombre_original, 'Angola' AS nombre_pais_es, 'Angola' AS nombre_pais_en, 'AO' AS iso_alpha2, 'AGO' AS iso_alpha3, '024' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 7 AS id, 'Anguilla' AS nombre_original, 'Anguila' AS nombre_pais_es, 'Anguilla' AS nombre_pais_en, 'AI' AS iso_alpha2, 'AIA' AS iso_alpha3, '660' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 8 AS id, 'Antartida' AS nombre_original, 'Antártida' AS nombre_pais_es, 'Antarctica' AS nombre_pais_en, 'AQ' AS iso_alpha2, 'ATA' AS iso_alpha3, '010' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 9 AS id, 'Antigua Republica Yugoslava de' AS nombre_original, 'Macedonia Del Norte' AS nombre_pais_es, 'North Macedonia' AS nombre_pais_en, 'MK' AS iso_alpha2, 'MKD' AS iso_alpha3, '807' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, 'Antigua ''ARYM''' AS nota\r

    UNION ALL\r

    SELECT 10 AS id, 'Antigua y Barbuda' AS nombre_original, 'Antigua Y Barbuda' AS nombre_pais_es, 'Antigua And Barbuda' AS nombre_pais_en, 'AG' AS iso_alpha2, 'ATG' AS iso_alpha3, '028' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 11 AS id, 'Antillas Holandesas' AS nombre_original, 'Antillas Neerlandesas (disuelta)' AS nombre_pais_es, 'Netherlands Antilles (dissolved)' AS nombre_pais_en, NULL AS iso_alpha2, NULL AS iso_alpha3, NULL AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, 'Disuelta en 2010; hoy Curazao, Sint Maarten y Caribe Neerlandés' AS nota\r

    UNION ALL\r

    SELECT 12 AS id, 'Arabia Saudi' AS nombre_original, 'Arabia Saudita' AS nombre_pais_es, 'Saudi Arabia' AS nombre_pais_en, 'SA' AS iso_alpha2, 'SAU' AS iso_alpha3, '682' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 13 AS id, 'Argelia' AS nombre_original, 'Argelia' AS nombre_pais_es, 'Algeria' AS nombre_pais_en, 'DZ' AS iso_alpha2, 'DZA' AS iso_alpha3, '012' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 14 AS id, 'Argentina' AS nombre_original, 'Argentina' AS nombre_pais_es, 'Argentina' AS nombre_pais_en, 'AR' AS iso_alpha2, 'ARG' AS iso_alpha3, '032' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 15 AS id, 'Armenia' AS nombre_original, 'Armenia' AS nombre_pais_es, 'Armenia' AS nombre_pais_en, 'AM' AS iso_alpha2, 'ARM' AS iso_alpha3, '051' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 16 AS id, 'Aruba' AS nombre_original, 'Aruba' AS nombre_pais_es, 'Aruba' AS nombre_pais_en, 'AW' AS iso_alpha2, 'ABW' AS iso_alpha3, '533' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 17 AS id, 'Australia' AS nombre_original, 'Australia' AS nombre_pais_es, 'Australia' AS nombre_pais_en, 'AU' AS iso_alpha2, 'AUS' AS iso_alpha3, '036' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 18 AS id, 'Austria' AS nombre_original, 'Austria' AS nombre_pais_es, 'Austria' AS nombre_pais_en, 'AT' AS iso_alpha2, 'AUT' AS iso_alpha3, '040' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 19 AS id, 'Azerbaiyan' AS nombre_original, 'Azerbaiyán' AS nombre_pais_es, 'Azerbaijan' AS nombre_pais_en, 'AZ' AS iso_alpha2, 'AZE' AS iso_alpha3, '031' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 20 AS id, 'Bahamas' AS nombre_original, 'Bahamas' AS nombre_pais_es, 'Bahamas' AS nombre_pais_en, 'BS' AS iso_alpha2, 'BHS' AS iso_alpha3, '044' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 21 AS id, 'Bahrein' AS nombre_original, 'Baréin' AS nombre_pais_es, 'Bahrain' AS nombre_pais_en, 'BH' AS iso_alpha2, 'BHR' AS iso_alpha3, '048' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 22 AS id, 'Bangladesh' AS nombre_original, 'Bangladés' AS nombre_pais_es, 'Bangladesh' AS nombre_pais_en, 'BD' AS iso_alpha2, 'BGD' AS iso_alpha3, '050' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 23 AS id, 'Barbados' AS nombre_original, 'Barbados' AS nombre_pais_es, 'Barbados' AS nombre_pais_en, 'BB' AS iso_alpha2, 'BRB' AS iso_alpha3, '052' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 24 AS id, 'Belgica' AS nombre_original, 'Bélgica' AS nombre_pais_es, 'Belgium' AS nombre_pais_en, 'BE' AS iso_alpha2, 'BEL' AS iso_alpha3, '056' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 25 AS id, 'Belice' AS nombre_original, 'Belice' AS nombre_pais_es, 'Belize' AS nombre_pais_en, 'BZ' AS iso_alpha2, 'BLZ' AS iso_alpha3, '084' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 26 AS id, 'Benin' AS nombre_original, 'Benín' AS nombre_pais_es, 'Benin' AS nombre_pais_en, 'BJ' AS iso_alpha2, 'BEN' AS iso_alpha3, '204' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 27 AS id, 'Bermuda' AS nombre_original, 'Bermudas' AS nombre_pais_es, 'Bermuda' AS nombre_pais_en, 'BM' AS iso_alpha2, 'BMU' AS iso_alpha3, '060' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 28 AS id, 'Bielorrusia' AS nombre_original, 'Bielorrusia' AS nombre_pais_es, 'Belarus' AS nombre_pais_en, 'BY' AS iso_alpha2, 'BLR' AS iso_alpha3, '112' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 29 AS id, 'Bolivia' AS nombre_original, 'Bolivia' AS nombre_pais_es, 'Bolivia' AS nombre_pais_en, 'BO' AS iso_alpha2, 'BOL' AS iso_alpha3, '068' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 30 AS id, 'Bosnia y Herzegovina' AS nombre_original, 'Bosnia Y Herzegovina' AS nombre_pais_es, 'Bosnia And Herzegovina' AS nombre_pais_en, 'BA' AS iso_alpha2, 'BIH' AS iso_alpha3, '070' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 31 AS id, 'Botswana' AS nombre_original, 'Botsuana' AS nombre_pais_es, 'Botswana' AS nombre_pais_en, 'BW' AS iso_alpha2, 'BWA' AS iso_alpha3, '072' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 32 AS id, 'Bouvet Islands' AS nombre_original, 'Isla Bouvet' AS nombre_pais_es, 'Bouvet Island' AS nombre_pais_en, 'BV' AS iso_alpha2, 'BVT' AS iso_alpha3, '074' AS iso_numeric, array('Isla Bouvet') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 33 AS id, 'Brasil' AS nombre_original, 'Brasil' AS nombre_pais_es, 'Brazil' AS nombre_pais_en, 'BR' AS iso_alpha2, 'BRA' AS iso_alpha3, '076' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 34 AS id, 'Brunei Darussalam' AS nombre_original, 'Brunéi' AS nombre_pais_es, 'Brunei Darussalam' AS nombre_pais_en, 'BN' AS iso_alpha2, 'BRN' AS iso_alpha3, '096' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 35 AS id, 'Bulgaria' AS nombre_original, 'Bulgaria' AS nombre_pais_es, 'Bulgaria' AS nombre_pais_en, 'BG' AS iso_alpha2, 'BGR' AS iso_alpha3, '100' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 36 AS id, 'Burkina Faso' AS nombre_original, 'Burkina Faso' AS nombre_pais_es, 'Burkina Faso' AS nombre_pais_en, 'BF' AS iso_alpha2, 'BFA' AS iso_alpha3, '854' AS iso_numeric, array('Alto Volta') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 38 AS id, 'Burundi' AS nombre_original, 'Burundi' AS nombre_pais_es, 'Burundi' AS nombre_pais_en, 'BI' AS iso_alpha2, 'BDI' AS iso_alpha3, '108' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 39 AS id, 'Butan' AS nombre_original, 'Bután' AS nombre_pais_es, 'Bhutan' AS nombre_pais_en, 'BT' AS iso_alpha2, 'BTN' AS iso_alpha3, '064' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 40 AS id, 'Cabo Verde' AS nombre_original, 'Cabo Verde' AS nombre_pais_es, 'Cabo Verde' AS nombre_pais_en, 'CV' AS iso_alpha2, 'CPV' AS iso_alpha3, '132' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 41 AS id, 'Camboya' AS nombre_original, 'Camboya' AS nombre_pais_es, 'Cambodia' AS nombre_pais_en, 'KH' AS iso_alpha2, 'KHM' AS iso_alpha3, '116' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 42 AS id, 'Camerun' AS nombre_original, 'Camerún' AS nombre_pais_es, 'Cameroon' AS nombre_pais_en, 'CM' AS iso_alpha2, 'CMR' AS iso_alpha3, '120' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 43 AS id, 'Canada' AS nombre_original, 'Canadá' AS nombre_pais_es, 'Canada' AS nombre_pais_en, 'CA' AS iso_alpha2, 'CAN' AS iso_alpha3, '124' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 45 AS id, 'Chad' AS nombre_original, 'Chad' AS nombre_pais_es, 'Chad' AS nombre_pais_en, 'TD' AS iso_alpha2, 'TCD' AS iso_alpha3, '148' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 46 AS id, 'Checoslovaquia' AS nombre_original, 'Checoslovaquia (disuelta)' AS nombre_pais_es, 'Czechoslovakia (dissolved)' AS nombre_pais_en, NULL AS iso_alpha2, NULL AS iso_alpha3, NULL AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, 'Disuelta en 1993 en República Checa y Eslovaquia' AS nota\r

    UNION ALL\r

    SELECT 47 AS id, 'Chile' AS nombre_original, 'Chile' AS nombre_pais_es, 'Chile' AS nombre_pais_en, 'CL' AS iso_alpha2, 'CHL' AS iso_alpha3, '152' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 48 AS id, 'China' AS nombre_original, 'China' AS nombre_pais_es, 'China' AS nombre_pais_en, 'CN' AS iso_alpha2, 'CHN' AS iso_alpha3, '156' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 49 AS id, 'Chipre' AS nombre_original, 'Chipre' AS nombre_pais_es, 'Cyprus' AS nombre_pais_en, 'CY' AS iso_alpha2, 'CYP' AS iso_alpha3, '196' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 50 AS id, 'Ciudad Estado del Vaticano' AS nombre_original, 'Ciudad Del Vaticano' AS nombre_pais_es, 'Holy See (vatican City State)' AS nombre_pais_en, 'VA' AS iso_alpha2, 'VAT' AS iso_alpha3, '336' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 51 AS id, 'Colombia' AS nombre_original, 'Colombia' AS nombre_pais_es, 'Colombia' AS nombre_pais_en, 'CO' AS iso_alpha2, 'COL' AS iso_alpha3, '170' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 52 AS id, 'Comoros' AS nombre_original, 'Comoras' AS nombre_pais_es, 'Comoros' AS nombre_pais_en, 'KM' AS iso_alpha2, 'COM' AS iso_alpha3, '174' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 53 AS id, 'Corea del Norte' AS nombre_original, 'Corea Del Norte' AS nombre_pais_es, 'North Korea' AS nombre_pais_en, 'KP' AS iso_alpha2, 'PRK' AS iso_alpha3, '408' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 54 AS id, 'Corea del Sur' AS nombre_original, 'Corea Del Sur' AS nombre_pais_es, 'South Korea' AS nombre_pais_en, 'KR' AS iso_alpha2, 'KOR' AS iso_alpha3, '410' AS iso_numeric, array('Corea') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 55 AS id, 'Costa de Marfil' AS nombre_original, 'Costa De Marfil' AS nombre_pais_es, 'Côte D''ivoire' AS nombre_pais_en, 'CI' AS iso_alpha2, 'CIV' AS iso_alpha3, '384' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 56 AS id, 'Costa Rica' AS nombre_original, 'Costa Rica' AS nombre_pais_es, 'Costa Rica' AS nombre_pais_en, 'CR' AS iso_alpha2, 'CRI' AS iso_alpha3, '188' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 57 AS id, 'Croacia' AS nombre_original, 'Croacia' AS nombre_pais_es, 'Croatia' AS nombre_pais_en, 'HR' AS iso_alpha2, 'HRV' AS iso_alpha3, '191' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 58 AS id, 'Cuba' AS nombre_original, 'Cuba' AS nombre_pais_es, 'Cuba' AS nombre_pais_en, 'CU' AS iso_alpha2, 'CUB' AS iso_alpha3, '192' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 59 AS id, 'Dinamarca' AS nombre_original, 'Dinamarca' AS nombre_pais_es, 'Denmark' AS nombre_pais_en, 'DK' AS iso_alpha2, 'DNK' AS iso_alpha3, '208' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 60 AS id, 'Djibouti' AS nombre_original, 'Yibuti' AS nombre_pais_es, 'Djibouti' AS nombre_pais_en, 'DJ' AS iso_alpha2, 'DJI' AS iso_alpha3, '262' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 61 AS id, 'Dominica' AS nombre_original, 'Dominica' AS nombre_pais_es, 'Dominica' AS nombre_pais_en, 'DM' AS iso_alpha2, 'DMA' AS iso_alpha3, '212' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 62 AS id, 'Dronning Maud Land' AS nombre_original, 'Tierra De La Reina Maud (antártida)' AS nombre_pais_es, 'Queen Maud Land (antarctica)' AS nombre_pais_en, NULL AS iso_alpha2, NULL AS iso_alpha3, NULL AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, 'Territorio antártico reclamado por Noruega, sin ISO propio' AS nota\r

    UNION ALL\r

    SELECT 63 AS id, 'East Timor' AS nombre_original, 'Timor Oriental' AS nombre_pais_es, 'Timor-Leste' AS nombre_pais_en, 'TL' AS iso_alpha2, 'TLS' AS iso_alpha3, '626' AS iso_numeric, array('Timor Leste', 'Timor Oriental') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 64 AS id, 'Ecuador' AS nombre_original, 'Ecuador' AS nombre_pais_es, 'Ecuador' AS nombre_pais_en, 'EC' AS iso_alpha2, 'ECU' AS iso_alpha3, '218' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 65 AS id, 'Egipto' AS nombre_original, 'Egipto' AS nombre_pais_es, 'Egypt' AS nombre_pais_en, 'EG' AS iso_alpha2, 'EGY' AS iso_alpha3, '818' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 66 AS id, 'El Salvador' AS nombre_original, 'El Salvador' AS nombre_pais_es, 'El Salvador' AS nombre_pais_en, 'SV' AS iso_alpha2, 'SLV' AS iso_alpha3, '222' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 67 AS id, 'Emiratos Arabes Unidos' AS nombre_original, 'Emiratos Árabes Unidos' AS nombre_pais_es, 'United Arab Emirates' AS nombre_pais_en, 'AE' AS iso_alpha2, 'ARE' AS iso_alpha3, '784' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 68 AS id, 'Eritrea' AS nombre_original, 'Eritrea' AS nombre_pais_es, 'Eritrea' AS nombre_pais_en, 'ER' AS iso_alpha2, 'ERI' AS iso_alpha3, '232' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 69 AS id, 'Eslovaquia' AS nombre_original, 'Eslovaquia' AS nombre_pais_es, 'Slovakia' AS nombre_pais_en, 'SK' AS iso_alpha2, 'SVK' AS iso_alpha3, '703' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 70 AS id, 'Eslovenia' AS nombre_original, 'Eslovenia' AS nombre_pais_es, 'Slovenia' AS nombre_pais_en, 'SI' AS iso_alpha2, 'SVN' AS iso_alpha3, '705' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 71 AS id, 'España' AS nombre_original, 'España' AS nombre_pais_es, 'Spain' AS nombre_pais_en, 'ES' AS iso_alpha2, 'ESP' AS iso_alpha3, '724' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 72 AS id, 'Estado Palestino' AS nombre_original, 'Palestina' AS nombre_pais_es, 'State Of Palestine' AS nombre_pais_en, 'PS' AS iso_alpha2, 'PSE' AS iso_alpha3, '275' AS iso_numeric, array('Palestina') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 73 AS id, 'Estados Unidos' AS nombre_original, 'Estados Unidos' AS nombre_pais_es, 'United States' AS nombre_pais_en, 'US' AS iso_alpha2, 'USA' AS iso_alpha3, '840' AS iso_numeric, CAST(array('EEUU','USA') AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 74 AS id, 'Estonia' AS nombre_original, 'Estonia' AS nombre_pais_es, 'Estonia' AS nombre_pais_en, 'EE' AS iso_alpha2, 'EST' AS iso_alpha3, '233' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 75 AS id, 'Etiopia' AS nombre_original, 'Etiopía' AS nombre_pais_es, 'Ethiopia' AS nombre_pais_en, 'ET' AS iso_alpha2, 'ETH' AS iso_alpha3, '231' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 76 AS id, 'Faeroe Islands' AS nombre_original, 'Islas Feroe' AS nombre_pais_es, 'Faroe Islands' AS nombre_pais_en, 'FO' AS iso_alpha2, 'FRO' AS iso_alpha3, '234' AS iso_numeric, array('Islas Faroe', 'Islas Feroes') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 77 AS id, 'Fiji' AS nombre_original, 'Fiyi' AS nombre_pais_es, 'Fiji' AS nombre_pais_en, 'FJ' AS iso_alpha2, 'FJI' AS iso_alpha3, '242' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 78 AS id, 'Filipinas' AS nombre_original, 'Filipinas' AS nombre_pais_es, 'Philippines' AS nombre_pais_en, 'PH' AS iso_alpha2, 'PHL' AS iso_alpha3, '608' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 79 AS id, 'Finlandia' AS nombre_original, 'Finlandia' AS nombre_pais_es, 'Finland' AS nombre_pais_en, 'FI' AS iso_alpha2, 'FIN' AS iso_alpha3, '246' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 80 AS id, 'Francia' AS nombre_original, 'Francia' AS nombre_pais_es, 'France' AS nombre_pais_en, 'FR' AS iso_alpha2, 'FRA' AS iso_alpha3, '250' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 81 AS id, 'Gabon' AS nombre_original, 'Gabón' AS nombre_pais_es, 'Gabon' AS nombre_pais_en, 'GA' AS iso_alpha2, 'GAB' AS iso_alpha3, '266' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 82 AS id, 'Gambia' AS nombre_original, 'Gambia' AS nombre_pais_es, 'Gambia' AS nombre_pais_en, 'GM' AS iso_alpha2, 'GMB' AS iso_alpha3, '270' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 83 AS id, 'Georgia' AS nombre_original, 'Georgia' AS nombre_pais_es, 'Georgia' AS nombre_pais_en, 'GE' AS iso_alpha2, 'GEO' AS iso_alpha3, '268' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 84 AS id, 'Georgia del Sur e Islas Sandwi' AS nombre_original, 'Georgia Del Sur Y Las Islas Sandwich Del Sur' AS nombre_pais_es, 'South Georgia And The South Sandwich Islands' AS nombre_pais_en, 'GS' AS iso_alpha2, 'SGS' AS iso_alpha3, '239' AS iso_numeric, array('Islas Georgias Del Sur Y Sandwich Del Sur') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 85 AS id, 'Ghana' AS nombre_original, 'Ghana' AS nombre_pais_es, 'Ghana' AS nombre_pais_en, 'GH' AS iso_alpha2, 'GHA' AS iso_alpha3, '288' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 86 AS id, 'Gibraltar' AS nombre_original, 'Gibraltar' AS nombre_pais_es, 'Gibraltar' AS nombre_pais_en, 'GI' AS iso_alpha2, 'GIB' AS iso_alpha3, '292' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 87 AS id, 'Granada' AS nombre_original, 'Granada' AS nombre_pais_es, 'Grenada' AS nombre_pais_en, 'GD' AS iso_alpha2, 'GRD' AS iso_alpha3, '308' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 88 AS id, 'Grecia' AS nombre_original, 'Grecia' AS nombre_pais_es, 'Greece' AS nombre_pais_en, 'GR' AS iso_alpha2, 'GRC' AS iso_alpha3, '300' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 89 AS id, 'Groenlandia' AS nombre_original, 'Groenlandia' AS nombre_pais_es, 'Greenland' AS nombre_pais_en, 'GL' AS iso_alpha2, 'GRL' AS iso_alpha3, '304' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 90 AS id, 'Guadalupe' AS nombre_original, 'Guadalupe' AS nombre_pais_es, 'Guadeloupe' AS nombre_pais_en, 'GP' AS iso_alpha2, 'GLP' AS iso_alpha3, '312' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 91 AS id, 'Guam' AS nombre_original, 'Guam' AS nombre_pais_es, 'Guam' AS nombre_pais_en, 'GU' AS iso_alpha2, 'GUM' AS iso_alpha3, '316' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 92 AS id, 'Guatemala' AS nombre_original, 'Guatemala' AS nombre_pais_es, 'Guatemala' AS nombre_pais_en, 'GT' AS iso_alpha2, 'GTM' AS iso_alpha3, '320' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 93 AS id, 'Guinea' AS nombre_original, 'Guinea' AS nombre_pais_es, 'Guinea' AS nombre_pais_en, 'GN' AS iso_alpha2, 'GIN' AS iso_alpha3, '324' AS iso_numeric, array('Guinea Francesa') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 94 AS id, 'Guinea Ecuatorial' AS nombre_original, 'Guinea Ecuatorial' AS nombre_pais_es, 'Equatorial Guinea' AS nombre_pais_en, 'GQ' AS iso_alpha2, 'GNQ' AS iso_alpha3, '226' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 96 AS id, 'Guinea-Bissau' AS nombre_original, 'Guinea-Bisáu' AS nombre_pais_es, 'Guinea-Bissau' AS nombre_pais_en, 'GW' AS iso_alpha2, 'GNB' AS iso_alpha3, '624' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 97 AS id, 'Guyana' AS nombre_original, 'Guyana' AS nombre_pais_es, 'Guyana' AS nombre_pais_en, 'GY' AS iso_alpha2, 'GUY' AS iso_alpha3, '328' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 98 AS id, 'Haiti' AS nombre_original, 'Haití' AS nombre_pais_es, 'Haiti' AS nombre_pais_en, 'HT' AS iso_alpha2, 'HTI' AS iso_alpha3, '332' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 99 AS id, 'Hawai' AS nombre_original, 'Hawái (estados Unidos)' AS nombre_pais_es, 'Hawaii (united States)' AS nombre_pais_en, NULL AS iso_alpha2, NULL AS iso_alpha3, NULL AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, 'Estado de EE.UU., no es país' AS nota\r

    UNION ALL\r

    SELECT 100 AS id, 'Honduras' AS nombre_original, 'Honduras' AS nombre_pais_es, 'Honduras' AS nombre_pais_en, 'HN' AS iso_alpha2, 'HND' AS iso_alpha3, '340' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 101 AS id, 'Hong Kong' AS nombre_original, 'Hong Kong' AS nombre_pais_es, 'Hong Kong' AS nombre_pais_en, 'HK' AS iso_alpha2, 'HKG' AS iso_alpha3, '344' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 102 AS id, 'Hungria' AS nombre_original, 'Hungría' AS nombre_pais_es, 'Hungary' AS nombre_pais_en, 'HU' AS iso_alpha2, 'HUN' AS iso_alpha3, '348' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 103 AS id, 'India' AS nombre_original, 'India' AS nombre_pais_es, 'India' AS nombre_pais_en, 'IN' AS iso_alpha2, 'IND' AS iso_alpha3, '356' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 104 AS id, 'Indonesia' AS nombre_original, 'Indonesia' AS nombre_pais_es, 'Indonesia' AS nombre_pais_en, 'ID' AS iso_alpha2, 'IDN' AS iso_alpha3, '360' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 105 AS id, 'Iran' AS nombre_original, 'Irán' AS nombre_pais_es, 'Iran' AS nombre_pais_en, 'IR' AS iso_alpha2, 'IRN' AS iso_alpha3, '364' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 106 AS id, 'Iraq' AS nombre_original, 'Irak' AS nombre_pais_es, 'Iraq' AS nombre_pais_en, 'IQ' AS iso_alpha2, 'IRQ' AS iso_alpha3, '368' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 107 AS id, 'Irlanda' AS nombre_original, 'Irlanda' AS nombre_pais_es, 'Ireland' AS nombre_pais_en, 'IE' AS iso_alpha2, 'IRL' AS iso_alpha3, '372' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 109 AS id, 'Isla de Man' AS nombre_original, 'Isla De Man' AS nombre_pais_es, 'Isle Of Man' AS nombre_pais_en, 'IM' AS iso_alpha2, 'IMN' AS iso_alpha3, '833' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 110 AS id, 'Isla Heard e Islas Mcdonald' AS nombre_original, 'Islas Heard Y Mcdonald' AS nombre_pais_es, 'Heard Island And Mcdonald Islands' AS nombre_pais_en, 'HM' AS iso_alpha2, 'HMD' AS iso_alpha3, '334' AS iso_numeric, array('Islas Heard Mcdonald') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 111 AS id, 'Isla Johnston y Sand' AS nombre_original, 'Atolón Johnston (ee.uu.)' AS nombre_pais_es, 'Johnston Atoll (united States)' AS nombre_pais_en, NULL AS iso_alpha2, NULL AS iso_alpha3, NULL AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, 'Islas menores de EE.UU., sin ISO propio' AS nota\r

    UNION ALL\r

    SELECT 112 AS id, 'Isla Midway' AS nombre_original, 'Atolón Midway (ee.uu.)' AS nombre_pais_es, 'Midway Atoll (united States)' AS nombre_pais_en, NULL AS iso_alpha2, NULL AS iso_alpha3, NULL AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, 'Islas menores de EE.UU., sin ISO propio' AS nota\r

    UNION ALL\r

    SELECT 113 AS id, 'Isla Navidad' AS nombre_original, 'Isla De Navidad' AS nombre_pais_es, 'Christmas Island' AS nombre_pais_en, 'CX' AS iso_alpha2, 'CXR' AS iso_alpha3, '162' AS iso_numeric, array('Islas Christmas') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 114 AS id, 'Isla Wake' AS nombre_original, 'Isla Wake (ee.uu.)' AS nombre_pais_es, 'Wake Island (united States)' AS nombre_pais_en, NULL AS iso_alpha2, NULL AS iso_alpha3, NULL AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, 'Islas menores de EE.UU., sin ISO propio' AS nota\r

    UNION ALL\r

    SELECT 115 AS id, 'Islandia' AS nombre_original, 'Islandia' AS nombre_pais_es, 'Iceland' AS nombre_pais_en, 'IS' AS iso_alpha2, 'ISL' AS iso_alpha3, '352' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 116 AS id, 'Islas Åland' AS nombre_original, 'Islas Åland' AS nombre_pais_es, 'Åland Islands' AS nombre_pais_en, 'AX' AS iso_alpha2, 'ALA' AS iso_alpha3, '248' AS iso_numeric, array('Islas Aland') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 117 AS id, 'Islas Caiman' AS nombre_original, 'Islas Caimán' AS nombre_pais_es, 'Cayman Islands' AS nombre_pais_en, 'KY' AS iso_alpha2, 'CYM' AS iso_alpha3, '136' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 119 AS id, 'Islas Cocos' AS nombre_original, 'Islas Cocos (keeling)' AS nombre_pais_es, 'Cocos (keeling) Islands' AS nombre_pais_en, 'CC' AS iso_alpha2, 'CCK' AS iso_alpha3, '166' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 120 AS id, 'Islas Cook' AS nombre_original, 'Islas Cook' AS nombre_pais_es, 'Cook Islands' AS nombre_pais_en, 'CK' AS iso_alpha2, 'COK' AS iso_alpha3, '184' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 121 AS id, 'Islas Falkland o Malvinas' AS nombre_original, 'Islas Malvinas' AS nombre_pais_es, 'Falkland Islands' AS nombre_pais_en, 'FK' AS iso_alpha2, 'FLK' AS iso_alpha3, '238' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 126 AS id, 'Islas Marianas del Norte' AS nombre_original, 'Islas Marianas Del Norte' AS nombre_pais_es, 'Northern Mariana Islands' AS nombre_pais_en, 'MP' AS iso_alpha2, 'MNP' AS iso_alpha3, '580' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 127 AS id, 'Islas Marshall' AS nombre_original, 'Islas Marshall' AS nombre_pais_es, 'Marshall Islands' AS nombre_pais_en, 'MH' AS iso_alpha2, 'MHL' AS iso_alpha3, '584' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 128 AS id, 'Islas Menores de Estados Unido' AS nombre_original, 'Islas Ultramarinas Menores De Estados Unidos' AS nombre_pais_es, 'United States Minor Outlying Islands' AS nombre_pais_en, 'UM' AS iso_alpha2, 'UMI' AS iso_alpha3, '581' AS iso_numeric, array('Pacifico, Islas Varias de EEUU') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 129 AS id, 'Islas Niue' AS nombre_original, 'Niue' AS nombre_pais_es, 'Niue' AS nombre_pais_en, 'NU' AS iso_alpha2, 'NIU' AS iso_alpha3, '570' AS iso_numeric, array('Niue') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 130 AS id, 'Islas Norfolk' AS nombre_original, 'Isla Norfolk' AS nombre_pais_es, 'Norfolk Island' AS nombre_pais_en, 'NF' AS iso_alpha2, 'NFK' AS iso_alpha3, '574' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 131 AS id, 'Islas Pitcairn' AS nombre_original, 'Islas Pitcairn' AS nombre_pais_es, 'Pitcairn Islands' AS nombre_pais_en, 'PN' AS iso_alpha2, 'PCN' AS iso_alpha3, '612' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 132 AS id, 'Islas Salomon' AS nombre_original, 'Islas Salomón' AS nombre_pais_es, 'Solomon Islands' AS nombre_pais_en, 'SB' AS iso_alpha2, 'SLB' AS iso_alpha3, '090' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 133 AS id, 'Islas Svalbard y Juan Mayen' AS nombre_original, 'Svalbard Y Jan Mayen' AS nombre_pais_es, 'Svalbard And Jan Mayen' AS nombre_pais_en, 'SJ' AS iso_alpha2, 'SJM' AS iso_alpha3, '744' AS iso_numeric, array('Svalbard y Jan Mayen') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 134 AS id, 'Islas Turcas y Caicos' AS nombre_original, 'Islas Turcas Y Caicos' AS nombre_pais_es, 'Turks And Caicos Islands' AS nombre_pais_en, 'TC' AS iso_alpha2, 'TCA' AS iso_alpha3, '796' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 135 AS id, 'Islas Virgenes Americanas' AS nombre_original, 'Islas Vírgenes De Los Estados Unidos' AS nombre_pais_es, 'United States Virgin Islands' AS nombre_pais_en, 'VI' AS iso_alpha2, 'VIR' AS iso_alpha3, '850' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 136 AS id, 'Islas Virgenes Britanicas' AS nombre_original, 'Islas Vírgenes Británicas' AS nombre_pais_es, 'British Virgin Islands' AS nombre_pais_en, 'VG' AS iso_alpha2, 'VGB' AS iso_alpha3, '092' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 137 AS id, 'Islas Wallis y Futuna' AS nombre_original, 'Wallis Y Futuna' AS nombre_pais_es, 'Wallis And Futuna' AS nombre_pais_en, 'WF' AS iso_alpha2, 'WLF' AS iso_alpha3, '876' AS iso_numeric, array('Wallis y Futuna') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 138 AS id, 'Israel' AS nombre_original, 'Israel' AS nombre_pais_es, 'Israel' AS nombre_pais_en, 'IL' AS iso_alpha2, 'ISR' AS iso_alpha3, '376' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 139 AS id, 'Italia' AS nombre_original, 'Italia' AS nombre_pais_es, 'Italy' AS nombre_pais_en, 'IT' AS iso_alpha2, 'ITA' AS iso_alpha3, '380' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 140 AS id, 'Jamaica' AS nombre_original, 'Jamaica' AS nombre_pais_es, 'Jamaica' AS nombre_pais_en, 'JM' AS iso_alpha2, 'JAM' AS iso_alpha3, '388' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 141 AS id, 'Japon' AS nombre_original, 'Japón' AS nombre_pais_es, 'Japan' AS nombre_pais_en, 'JP' AS iso_alpha2, 'JPN' AS iso_alpha3, '392' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 142 AS id, 'Jordania' AS nombre_original, 'Jordania' AS nombre_pais_es, 'Jordan' AS nombre_pais_en, 'JO' AS iso_alpha2, 'JOR' AS iso_alpha3, '400' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 143 AS id, 'Kazajstan' AS nombre_original, 'Kazajistán' AS nombre_pais_es, 'Kazakhstan' AS nombre_pais_en, 'KZ' AS iso_alpha2, 'KAZ' AS iso_alpha3, '398' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 144 AS id, 'Kenia' AS nombre_original, 'Kenia' AS nombre_pais_es, 'Kenya' AS nombre_pais_en, 'KE' AS iso_alpha2, 'KEN' AS iso_alpha3, '404' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 145 AS id, 'Kirguizistan' AS nombre_original, 'Kirguistán' AS nombre_pais_es, 'Kyrgyzstan' AS nombre_pais_en, 'KG' AS iso_alpha2, 'KGZ' AS iso_alpha3, '417' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 146 AS id, 'Kiribati' AS nombre_original, 'Kiribati' AS nombre_pais_es, 'Kiribati' AS nombre_pais_en, 'KI' AS iso_alpha2, 'KIR' AS iso_alpha3, '296' AS iso_numeric, array('Canton and Enderbury Islands', 'Islas Gilbert') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 147 AS id, 'Kuwait' AS nombre_original, 'Kuwait' AS nombre_pais_es, 'Kuwait' AS nombre_pais_en, 'KW' AS iso_alpha2, 'KWT' AS iso_alpha3, '414' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 148 AS id, 'Lao' AS nombre_original, 'Laos' AS nombre_pais_es, 'Laos' AS nombre_pais_en, 'LA' AS iso_alpha2, 'LAO' AS iso_alpha3, '418' AS iso_numeric, array('Laos') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 150 AS id, 'Lesoto' AS nombre_original, 'Lesoto' AS nombre_pais_es, 'Lesotho' AS nombre_pais_en, 'LS' AS iso_alpha2, 'LSO' AS iso_alpha3, '426' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 151 AS id, 'Letonia' AS nombre_original, 'Letonia' AS nombre_pais_es, 'Latvia' AS nombre_pais_en, 'LV' AS iso_alpha2, 'LVA' AS iso_alpha3, '428' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 152 AS id, 'Libano' AS nombre_original, 'Líbano' AS nombre_pais_es, 'Lebanon' AS nombre_pais_en, 'LB' AS iso_alpha2, 'LBN' AS iso_alpha3, '422' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 153 AS id, 'Liberia' AS nombre_original, 'Liberia' AS nombre_pais_es, 'Liberia' AS nombre_pais_en, 'LR' AS iso_alpha2, 'LBR' AS iso_alpha3, '430' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 154 AS id, 'Libia' AS nombre_original, 'Libia' AS nombre_pais_es, 'Libya' AS nombre_pais_en, 'LY' AS iso_alpha2, 'LBY' AS iso_alpha3, '434' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 155 AS id, 'Liechtenstein' AS nombre_original, 'Liechtenstein' AS nombre_pais_es, 'Liechtenstein' AS nombre_pais_en, 'LI' AS iso_alpha2, 'LIE' AS iso_alpha3, '438' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 156 AS id, 'Lituania' AS nombre_original, 'Lituania' AS nombre_pais_es, 'Lithuania' AS nombre_pais_en, 'LT' AS iso_alpha2, 'LTU' AS iso_alpha3, '440' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 157 AS id, 'Luxemburgo' AS nombre_original, 'Luxemburgo' AS nombre_pais_es, 'Luxembourg' AS nombre_pais_en, 'LU' AS iso_alpha2, 'LUX' AS iso_alpha3, '442' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 158 AS id, 'Macao' AS nombre_original, 'Macao' AS nombre_pais_es, 'Macao' AS nombre_pais_en, 'MO' AS iso_alpha2, 'MAC' AS iso_alpha3, '446' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 159 AS id, 'Madagascar' AS nombre_original, 'Madagascar' AS nombre_pais_es, 'Madagascar' AS nombre_pais_en, 'MG' AS iso_alpha2, 'MDG' AS iso_alpha3, '450' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 160 AS id, 'Malasia' AS nombre_original, 'Malasia' AS nombre_pais_es, 'Malaysia' AS nombre_pais_en, 'MY' AS iso_alpha2, 'MYS' AS iso_alpha3, '458' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 161 AS id, 'Malawi' AS nombre_original, 'Malaui' AS nombre_pais_es, 'Malawi' AS nombre_pais_en, 'MW' AS iso_alpha2, 'MWI' AS iso_alpha3, '454' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 162 AS id, 'Maldivas' AS nombre_original, 'Maldivas' AS nombre_pais_es, 'Maldives' AS nombre_pais_en, 'MV' AS iso_alpha2, 'MDV' AS iso_alpha3, '462' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 163 AS id, 'Mali' AS nombre_original, 'Malí' AS nombre_pais_es, 'Mali' AS nombre_pais_en, 'ML' AS iso_alpha2, 'MLI' AS iso_alpha3, '466' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 164 AS id, 'Malta' AS nombre_original, 'Malta' AS nombre_pais_es, 'Malta' AS nombre_pais_en, 'MT' AS iso_alpha2, 'MLT' AS iso_alpha3, '470' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 165 AS id, 'Marruecos' AS nombre_original, 'Marruecos' AS nombre_pais_es, 'Morocco' AS nombre_pais_en, 'MA' AS iso_alpha2, 'MAR' AS iso_alpha3, '504' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 166 AS id, 'Martinica' AS nombre_original, 'Martinica' AS nombre_pais_es, 'Martinique' AS nombre_pais_en, 'MQ' AS iso_alpha2, 'MTQ' AS iso_alpha3, '474' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 167 AS id, 'Mauricio' AS nombre_original, 'Mauricio' AS nombre_pais_es, 'Mauritius' AS nombre_pais_en, 'MU' AS iso_alpha2, 'MUS' AS iso_alpha3, '480' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 168 AS id, 'Mauritania' AS nombre_original, 'Mauritania' AS nombre_pais_es, 'Mauritania' AS nombre_pais_en, 'MR' AS iso_alpha2, 'MRT' AS iso_alpha3, '478' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 169 AS id, 'Mayotte' AS nombre_original, 'Mayotte' AS nombre_pais_es, 'Mayotte' AS nombre_pais_en, 'YT' AS iso_alpha2, 'MYT' AS iso_alpha3, '175' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 170 AS id, 'Mexico' AS nombre_original, 'México' AS nombre_pais_es, 'Mexico' AS nombre_pais_en, 'MX' AS iso_alpha2, 'MEX' AS iso_alpha3, '484' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 171 AS id, 'Micronesia' AS nombre_original, 'Micronesia' AS nombre_pais_es, 'Micronesia' AS nombre_pais_en, 'FM' AS iso_alpha2, 'FSM' AS iso_alpha3, '583' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 172 AS id, 'Moldavia' AS nombre_original, 'Moldavia' AS nombre_pais_es, 'Moldova' AS nombre_pais_en, 'MD' AS iso_alpha2, 'MDA' AS iso_alpha3, '498' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 173 AS id, 'Monaco' AS nombre_original, 'Mónaco' AS nombre_pais_es, 'Monaco' AS nombre_pais_en, 'MC' AS iso_alpha2, 'MCO' AS iso_alpha3, '492' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 174 AS id, 'Mongolia' AS nombre_original, 'Mongolia' AS nombre_pais_es, 'Mongolia' AS nombre_pais_en, 'MN' AS iso_alpha2, 'MNG' AS iso_alpha3, '496' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 175 AS id, 'Montserrat' AS nombre_original, 'Montserrat' AS nombre_pais_es, 'Montserrat' AS nombre_pais_en, 'MS' AS iso_alpha2, 'MSR' AS iso_alpha3, '500' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 176 AS id, 'Mozambique' AS nombre_original, 'Mozambique' AS nombre_pais_es, 'Mozambique' AS nombre_pais_en, 'MZ' AS iso_alpha2, 'MOZ' AS iso_alpha3, '508' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT -1 AS id, 'Mundial' AS nombre_original, 'No informado' AS nombre_pais_es, 'Uninformed' AS nombre_pais_en, NULL AS iso_alpha2, NULL AS iso_alpha3, NULL AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, 'Registro genérico (World)' AS nota\r

    UNION ALL\r

    SELECT 178 AS id, 'Myanmar' AS nombre_original, 'Myanmar' AS nombre_pais_es, 'Myanmar' AS nombre_pais_en, 'MM' AS iso_alpha2, 'MMR' AS iso_alpha3, '104' AS iso_numeric, array('Burma', 'Birmania') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT -1 AS id, 'Nacionalidad Extranjera' AS nombre_original, 'No informado' AS nombre_pais_es, 'Uninformed' AS nombre_pais_en, NULL AS iso_alpha2, NULL AS iso_alpha3, NULL AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, 'Categoría genérica de nacionalidad' AS nota\r

    UNION ALL\r

    SELECT 180 AS id, 'Namibia' AS nombre_original, 'Namibia' AS nombre_pais_es, 'Namibia' AS nombre_pais_en, 'NA' AS iso_alpha2, 'NAM' AS iso_alpha3, '516' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 181 AS id, 'Nauru' AS nombre_original, 'Nauru' AS nombre_pais_es, 'Nauru' AS nombre_pais_en, 'NR' AS iso_alpha2, 'NRU' AS iso_alpha3, '520' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 182 AS id, 'Nepal' AS nombre_original, 'Nepal' AS nombre_pais_es, 'Nepal' AS nombre_pais_en, 'NP' AS iso_alpha2, 'NPL' AS iso_alpha3, '524' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 183 AS id, 'Nicaragua' AS nombre_original, 'Nicaragua' AS nombre_pais_es, 'Nicaragua' AS nombre_pais_en, 'NI' AS iso_alpha2, 'NIC' AS iso_alpha3, '558' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 184 AS id, 'Niger' AS nombre_original, 'Níger' AS nombre_pais_es, 'Niger' AS nombre_pais_en, 'NE' AS iso_alpha2, 'NER' AS iso_alpha3, '562' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 185 AS id, 'Nigeria' AS nombre_original, 'Nigeria' AS nombre_pais_es, 'Nigeria' AS nombre_pais_en, 'NG' AS iso_alpha2, 'NGA' AS iso_alpha3, '566' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT -1 AS id, 'No Tiene' AS nombre_original, 'No informado' AS nombre_pais_es, 'Uninformed' AS nombre_pais_en, NULL AS iso_alpha2, NULL AS iso_alpha3, NULL AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, 'Sin dato' AS nota\r

    UNION ALL\r

    SELECT 188 AS id, 'Noruega' AS nombre_original, 'Noruega' AS nombre_pais_es, 'Norway' AS nombre_pais_en, 'NO' AS iso_alpha2, 'NOR' AS iso_alpha3, '578' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 189 AS id, 'Nueva Caledonia' AS nombre_original, 'Nueva Caledonia' AS nombre_pais_es, 'New Caledonia' AS nombre_pais_en, 'NC' AS iso_alpha2, 'NCL' AS iso_alpha3, '540' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 190 AS id, 'Nueva Zelanda' AS nombre_original, 'Nueva Zelanda' AS nombre_pais_es, 'New Zealand' AS nombre_pais_en, 'NZ' AS iso_alpha2, 'NZL' AS iso_alpha3, '554' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 192 AS id, 'Oceano Indico, Terr. Britanico' AS nombre_original, 'Territorio Británico Del Océano Índico' AS nombre_pais_es, 'British Indian Ocean Territory' AS nombre_pais_en, 'IO' AS iso_alpha2, 'IOT' AS iso_alpha3, '086' AS iso_numeric, array('Territorio Oceanico de la Indi') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 193 AS id, 'Oman' AS nombre_original, 'Omán' AS nombre_pais_es, 'Oman' AS nombre_pais_en, 'OM' AS iso_alpha2, 'OMN' AS iso_alpha3, '512' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 195 AS id, 'Paises Bajos' AS nombre_original, 'Países Bajos' AS nombre_pais_es, 'Netherlands' AS nombre_pais_en, 'NL' AS iso_alpha2, 'NLD' AS iso_alpha3, '528' AS iso_numeric, array('Holanda') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 196 AS id, 'Pakistan' AS nombre_original, 'Pakistán' AS nombre_pais_es, 'Pakistan' AS nombre_pais_en, 'PK' AS iso_alpha2, 'PAK' AS iso_alpha3, '586' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 197 AS id, 'Palau' AS nombre_original, 'Palaos' AS nombre_pais_es, 'Palau' AS nombre_pais_en, 'PW' AS iso_alpha2, 'PLW' AS iso_alpha3, '585' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 199 AS id, 'Panama' AS nombre_original, 'Panamá' AS nombre_pais_es, 'Panama' AS nombre_pais_en, 'PA' AS iso_alpha2, 'PAN' AS iso_alpha3, '591' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 200 AS id, 'Papua Nueva Guinea' AS nombre_original, 'Papúa Nueva Guinea' AS nombre_pais_es, 'Papua New Guinea' AS nombre_pais_en, 'PG' AS iso_alpha2, 'PNG' AS iso_alpha3, '598' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 201 AS id, 'Paraguay' AS nombre_original, 'Paraguay' AS nombre_pais_es, 'Paraguay' AS nombre_pais_en, 'PY' AS iso_alpha2, 'PRY' AS iso_alpha3, '600' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 202 AS id, 'Peru' AS nombre_original, 'Perú' AS nombre_pais_es, 'Peru' AS nombre_pais_en, 'PE' AS iso_alpha2, 'PER' AS iso_alpha3, '604' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 203 AS id, 'Polinesia Francesa' AS nombre_original, 'Polinesia Francesa' AS nombre_pais_es, 'French Polynesia' AS nombre_pais_en, 'PF' AS iso_alpha2, 'PYF' AS iso_alpha3, '258' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 204 AS id, 'Polonia' AS nombre_original, 'Polonia' AS nombre_pais_es, 'Poland' AS nombre_pais_en, 'PL' AS iso_alpha2, 'POL' AS iso_alpha3, '616' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 205 AS id, 'Portugal' AS nombre_original, 'Portugal' AS nombre_pais_es, 'Portugal' AS nombre_pais_en, 'PT' AS iso_alpha2, 'PRT' AS iso_alpha3, '620' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 206 AS id, 'Puerto Rico' AS nombre_original, 'Puerto Rico' AS nombre_pais_es, 'Puerto Rico' AS nombre_pais_en, 'PR' AS iso_alpha2, 'PRI' AS iso_alpha3, '630' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 207 AS id, 'Qatar' AS nombre_original, 'Catar' AS nombre_pais_es, 'Qatar' AS nombre_pais_en, 'QA' AS iso_alpha2, 'QAT' AS iso_alpha3, '634' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 208 AS id, 'Reino Unido' AS nombre_original, 'Reino Unido' AS nombre_pais_es, 'United Kingdom' AS nombre_pais_en, 'GB' AS iso_alpha2, 'GBR' AS iso_alpha3, '826' AS iso_numeric, array('Gales', 'Inglaterra', 'Escocia', 'London') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 209 AS id, 'Republica Centroafricana' AS nombre_original, 'República Centroafricana' AS nombre_pais_es, 'Central African Republic' AS nombre_pais_en, 'CF' AS iso_alpha2, 'CAF' AS iso_alpha3, '140' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 210 AS id, 'Republica Checa' AS nombre_original, 'Chequia (república Checa)' AS nombre_pais_es, 'Czechia' AS nombre_pais_en, 'CZ' AS iso_alpha2, 'CZE' AS iso_alpha3, '203' AS iso_numeric, array('República Checa') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 211 AS id, 'Republica del Congo' AS nombre_original, 'República Del Congo' AS nombre_pais_es, 'Congo' AS nombre_pais_en, 'CG' AS iso_alpha2, 'COG' AS iso_alpha3, '178' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 212 AS id, 'Republica Democratica del Cong' AS nombre_original, 'República Democrática Del Congo' AS nombre_pais_es, 'Dr Congo' AS nombre_pais_en, 'CD' AS iso_alpha2, 'COD' AS iso_alpha3, '180' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 213 AS id, 'Republica Dominicana' AS nombre_original, 'República Dominicana' AS nombre_pais_es, 'Dominican Republic' AS nombre_pais_en, 'DO' AS iso_alpha2, 'DOM' AS iso_alpha3, '214' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 214 AS id, 'Reunion' AS nombre_original, 'Reunión' AS nombre_pais_es, 'Réunion' AS nombre_pais_en, 'RE' AS iso_alpha2, 'REU' AS iso_alpha3, '638' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 216 AS id, 'Ruanda' AS nombre_original, 'Ruanda' AS nombre_pais_es, 'Rwanda' AS nombre_pais_en, 'RW' AS iso_alpha2, 'RWA' AS iso_alpha3, '646' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 217 AS id, 'Rumania' AS nombre_original, 'Rumania' AS nombre_pais_es, 'Romania' AS nombre_pais_en, 'RO' AS iso_alpha2, 'ROU' AS iso_alpha3, '642' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 218 AS id, 'Rusia' AS nombre_original, 'Rusia' AS nombre_pais_es, 'Russia' AS nombre_pais_en, 'RU' AS iso_alpha2, 'RUS' AS iso_alpha3, '643' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 219 AS id, 'Sahara Occidental' AS nombre_original, 'Sahara Occidental' AS nombre_pais_es, 'Western Sahara' AS nombre_pais_en, 'EH' AS iso_alpha2, 'ESH' AS iso_alpha3, '732' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 220 AS id, 'Samoa' AS nombre_original, 'Samoa' AS nombre_pais_es, 'Samoa' AS nombre_pais_en, 'WS' AS iso_alpha2, 'WSM' AS iso_alpha3, '882' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 221 AS id, 'Samoa Americana' AS nombre_original, 'Samoa Americana' AS nombre_pais_es, 'American Samoa' AS nombre_pais_en, 'AS' AS iso_alpha2, 'ASM' AS iso_alpha3, '016' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 222 AS id, 'San Cristobal y Nieves' AS nombre_original, 'San Cristóbal Y Nieves' AS nombre_pais_es, 'Saint Kitts And Nevis' AS nombre_pais_en, 'KN' AS iso_alpha2, 'KNA' AS iso_alpha3, '659' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 223 AS id, 'San Marino' AS nombre_original, 'San Marino' AS nombre_pais_es, 'San Marino' AS nombre_pais_en, 'SM' AS iso_alpha2, 'SMR' AS iso_alpha3, '674' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 224 AS id, 'San Pedro y Miquelon' AS nombre_original, 'San Pedro Y Miquelón' AS nombre_pais_es, 'Saint Pierre And Miquelon' AS nombre_pais_en, 'PM' AS iso_alpha2, 'SPM' AS iso_alpha3, '666' AS iso_numeric, array('San Pedro Y Miquelón') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 225 AS id, 'San Vicente y las Granadinas' AS nombre_original, 'San Vicente Y Las Granadinas' AS nombre_pais_es, 'Saint Vincent And The Grenadines' AS nombre_pais_en, 'VC' AS iso_alpha2, 'VCT' AS iso_alpha3, '670' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 226 AS id, 'Santa Helena' AS nombre_original, 'Santa Elena, Ascensión Y Tristán De Acuña' AS nombre_pais_es, 'Saint Helena, Ascension And Tristan Da Cunha' AS nombre_pais_en, 'SH' AS iso_alpha2, 'SHN' AS iso_alpha3, '654' AS iso_numeric, array('Isla Santa Elena') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 227 AS id, 'Santa Lucia' AS nombre_original, 'Santa Lucía' AS nombre_pais_es, 'Saint Lucia' AS nombre_pais_en, 'LC' AS iso_alpha2, 'LCA' AS iso_alpha3, '662' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 228 AS id, 'Santo Tome y Principe' AS nombre_original, 'Santo Tomé Y Príncipe' AS nombre_pais_es, 'São Tomé And Príncipe' AS nombre_pais_en, 'ST' AS iso_alpha2, 'STP' AS iso_alpha3, '678' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 229 AS id, 'Senegal' AS nombre_original, 'Senegal' AS nombre_pais_es, 'Senegal' AS nombre_pais_en, 'SN' AS iso_alpha2, 'SEN' AS iso_alpha3, '686' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 230 AS id, 'Serbia y Montenegro' AS nombre_original, 'Serbia Y Montenegro (disuelta)' AS nombre_pais_es, 'Serbia And Montenegro (dissolved)' AS nombre_pais_en, NULL AS iso_alpha2, NULL AS iso_alpha3, NULL AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, 'Existió 2003-2006; hoy Serbia (RS) y Montenegro (ME)' AS nota\r

    UNION ALL\r

    SELECT 231 AS id, 'Seychelles' AS nombre_original, 'Seychelles' AS nombre_pais_es, 'Seychelles' AS nombre_pais_en, 'SC' AS iso_alpha2, 'SYC' AS iso_alpha3, '690' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 232 AS id, 'Sierra Leona' AS nombre_original, 'Sierra Leona' AS nombre_pais_es, 'Sierra Leone' AS nombre_pais_en, 'SL' AS iso_alpha2, 'SLE' AS iso_alpha3, '694' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 233 AS id, 'Singapur' AS nombre_original, 'Singapur' AS nombre_pais_es, 'Singapore' AS nombre_pais_en, 'SG' AS iso_alpha2, 'SGP' AS iso_alpha3, '702' AS iso_numeric, array('Singapore') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 234 AS id, 'Siria' AS nombre_original, 'Siria' AS nombre_pais_es, 'Syria' AS nombre_pais_en, 'SY' AS iso_alpha2, 'SYR' AS iso_alpha3, '760' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 235 AS id, 'Somalia' AS nombre_original, 'Somalia' AS nombre_pais_es, 'Somalia' AS nombre_pais_en, 'SO' AS iso_alpha2, 'SOM' AS iso_alpha3, '706' AS iso_numeric, array('Somalía') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 236 AS id, 'Sri Lanka' AS nombre_original, 'Sri Lanka' AS nombre_pais_es, 'Sri Lanka' AS nombre_pais_en, 'LK' AS iso_alpha2, 'LKA' AS iso_alpha3, '144' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 237 AS id, 'Suazilandia' AS nombre_original, 'Esuatini' AS nombre_pais_es, 'Eswatini' AS nombre_pais_en, 'SZ' AS iso_alpha2, 'SWZ' AS iso_alpha3, '748' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 238 AS id, 'Sudafrica' AS nombre_original, 'Sudáfrica' AS nombre_pais_es, 'South Africa' AS nombre_pais_en, 'ZA' AS iso_alpha2, 'ZAF' AS iso_alpha3, '710' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 239 AS id, 'Sudan' AS nombre_original, 'Sudán' AS nombre_pais_es, 'Sudan' AS nombre_pais_en, 'SD' AS iso_alpha2, 'SDN' AS iso_alpha3, '729' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 240 AS id, 'Suecia' AS nombre_original, 'Suecia' AS nombre_pais_es, 'Sweden' AS nombre_pais_en, 'SE' AS iso_alpha2, 'SWE' AS iso_alpha3, '752' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 241 AS id, 'Suiza' AS nombre_original, 'Suiza' AS nombre_pais_es, 'Switzerland' AS nombre_pais_en, 'CH' AS iso_alpha2, 'CHE' AS iso_alpha3, '756' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 242 AS id, 'Surinam' AS nombre_original, 'Surinam' AS nombre_pais_es, 'Suriname' AS nombre_pais_en, 'SR' AS iso_alpha2, 'SUR' AS iso_alpha3, '740' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 244 AS id, 'Tahiti' AS nombre_original, 'Tahití (polinesia Francesa)' AS nombre_pais_es, 'Tahiti (french Polynesia)' AS nombre_pais_en, NULL AS iso_alpha2, NULL AS iso_alpha3, NULL AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, 'Isla dentro de Polinesia Francesa, sin ISO propio' AS nota\r

    UNION ALL\r

    SELECT 245 AS id, 'Tailandia' AS nombre_original, 'Tailandia' AS nombre_pais_es, 'Thailand' AS nombre_pais_en, 'TH' AS iso_alpha2, 'THA' AS iso_alpha3, '764' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 246 AS id, 'Taiwan' AS nombre_original, 'Taiwán' AS nombre_pais_es, 'Taiwan' AS nombre_pais_en, 'TW' AS iso_alpha2, 'TWN' AS iso_alpha3, '158' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 247 AS id, 'Tajikistan' AS nombre_original, 'Tayikistán' AS nombre_pais_es, 'Tajikistan' AS nombre_pais_en, 'TJ' AS iso_alpha2, 'TJK' AS iso_alpha3, '762' AS iso_numeric, array('Tayikistán') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 248 AS id, 'Tanzania' AS nombre_original, 'Tanzania' AS nombre_pais_es, 'Tanzania' AS nombre_pais_en, 'TZ' AS iso_alpha2, 'TZA' AS iso_alpha3, '834' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 250 AS id, 'Territorios Sureños de Francia' AS nombre_original, 'Tierras Australes Y Antárticas Francesas' AS nombre_pais_es, 'French Southern Territories' AS nombre_pais_en, 'TF' AS iso_alpha2, 'ATF' AS iso_alpha3, '260' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 253 AS id, 'Togo' AS nombre_original, 'Togo' AS nombre_pais_es, 'Togo' AS nombre_pais_en, 'TG' AS iso_alpha2, 'TGO' AS iso_alpha3, '768' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 254 AS id, 'Tokelau' AS nombre_original, 'Tokelau' AS nombre_pais_es, 'Tokelau' AS nombre_pais_en, 'TK' AS iso_alpha2, 'TKL' AS iso_alpha3, '772' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 255 AS id, 'Tonga' AS nombre_original, 'Tonga' AS nombre_pais_es, 'Tonga' AS nombre_pais_en, 'TO' AS iso_alpha2, 'TON' AS iso_alpha3, '776' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 256 AS id, 'Trinidad y Tobago' AS nombre_original, 'Trinidad Y Tobago' AS nombre_pais_es, 'Trinidad And Tobago' AS nombre_pais_en, 'TT' AS iso_alpha2, 'TTO' AS iso_alpha3, '780' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 257 AS id, 'Tunez' AS nombre_original, 'Túnez' AS nombre_pais_es, 'Tunisia' AS nombre_pais_en, 'TN' AS iso_alpha2, 'TUN' AS iso_alpha3, '788' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 258 AS id, 'Turkmenistan' AS nombre_original, 'Turkmenistán' AS nombre_pais_es, 'Turkmenistan' AS nombre_pais_en, 'TM' AS iso_alpha2, 'TKM' AS iso_alpha3, '795' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 259 AS id, 'Turquia' AS nombre_original, 'Turquía' AS nombre_pais_es, 'Turkey (türkiye)' AS nombre_pais_en, 'TR' AS iso_alpha2, 'TUR' AS iso_alpha3, '792' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 260 AS id, 'Tuvalu' AS nombre_original, 'Tuvalu' AS nombre_pais_es, 'Tuvalu' AS nombre_pais_en, 'TV' AS iso_alpha2, 'TUV' AS iso_alpha3, '798' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 261 AS id, 'Ucrania' AS nombre_original, 'Ucrania' AS nombre_pais_es, 'Ukraine' AS nombre_pais_en, 'UA' AS iso_alpha2, 'UKR' AS iso_alpha3, '804' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 262 AS id, 'Uganda' AS nombre_original, 'Uganda' AS nombre_pais_es, 'Uganda' AS nombre_pais_en, 'UG' AS iso_alpha2, 'UGA' AS iso_alpha3, '800' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 263 AS id, 'Uruguay' AS nombre_original, 'Uruguay' AS nombre_pais_es, 'Uruguay' AS nombre_pais_en, 'UY' AS iso_alpha2, 'URY' AS iso_alpha3, '858' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 264 AS id, 'Uzbekistan' AS nombre_original, 'Uzbekistán' AS nombre_pais_es, 'Uzbekistan' AS nombre_pais_en, 'UZ' AS iso_alpha2, 'UZB' AS iso_alpha3, '860' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 265 AS id, 'Vanuatu' AS nombre_original, 'Vanuatu' AS nombre_pais_es, 'Vanuatu' AS nombre_pais_en, 'VU' AS iso_alpha2, 'VUT' AS iso_alpha3, '548' AS iso_numeric, array('Nuevas Hebridas') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 266 AS id, 'Venezuela' AS nombre_original, 'Venezuela' AS nombre_pais_es, 'Venezuela' AS nombre_pais_en, 'VE' AS iso_alpha2, 'VEN' AS iso_alpha3, '862' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 267 AS id, 'Vietnam' AS nombre_original, 'Vietnam' AS nombre_pais_es, 'Vietnam' AS nombre_pais_en, 'VN' AS iso_alpha2, 'VNM' AS iso_alpha3, '704' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 269 AS id, 'Yemen' AS nombre_original, 'Yemen' AS nombre_pais_es, 'Yemen' AS nombre_pais_en, 'YE' AS iso_alpha2, 'YEM' AS iso_alpha3, '887' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 270 AS id, 'Yugoslavia' AS nombre_original, 'Yugoslavia (disuelta)' AS nombre_pais_es, 'Yugoslavia (dissolved)' AS nombre_pais_en, NULL AS iso_alpha2, NULL AS iso_alpha3, NULL AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, 'Disuelta en los años 90 en varios países' AS nota\r

    UNION ALL\r

    SELECT 271 AS id, 'Zambia' AS nombre_original, 'Zambia' AS nombre_pais_es, 'Zambia' AS nombre_pais_en, 'ZM' AS iso_alpha2, 'ZMB' AS iso_alpha3, '894' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 272 AS id, 'Zimbabwe' AS nombre_original, 'Zimbabue' AS nombre_pais_es, 'Zimbabwe' AS nombre_pais_en, 'ZW' AS iso_alpha2, 'ZWE' AS iso_alpha3, '716' AS iso_numeric, array('Rhodesia del Sur') AS variantes, NULL AS nota\r

    UNION ALL\r

    SELECT 275 AS id, 'Serbia' AS nombre_original, 'Serbia' AS nombre_pais_es, 'Serbia' AS nombre_pais_en, 'RS' AS iso_alpha2, 'SRB' AS iso_alpha3, '688' AS iso_numeric, CAST(array() AS ARRAY<STRING>) AS variantes, 'País no incluido antes en la lista (solo existía ''Serbia y Montenegro'', histórico)' AS nota"
input: []

---
id: sql_3
template: sql
templateVersion: 1.0.0
name: paises_pa
position:
  x: 963.192333984375
  y: 456.465128580729
description:
  text: Select unique country IDs and names where namespace is 37.
  hash: 28cbc498
previewCodeHash: 15033037f5eadec5
codegenHash: 93d0fe419523af76
config:
  query: "SELECT DISTINCT    \r

    \        CAST(ch.id AS INT) AS pais_id,\r

    \        ch.value AS nombre_pais\r

    \    FROM choices ch \r

    \    WHERE ch.namespace_id = 37"
input:
  - node: source_1
    input_port: data
    output_port: data

---
id: sql_4
template: sql
templateVersion: 1.0.0
name: ref_pais_tab
position:
  x: 1469.8898783365885
  y: 453.015190633138
description:
  text: Combine country information with national codes and academic portfolio data, matching by various country name variations.
  hash: 1dc0e55a
previewCodeHash: 06594f327dc6269d
codegenHash: 93d0fe419523af76
config:
  query: "SELECT  \r

    \        pas.id AS pais_id,\r

    \        pas.iso_alpha2,\r

    \        pas.iso_alpha3,\r

    \        pas.iso_numeric,\r

    \        pas.nombre_pais_en AS pais_ingles,\r

    \        pas.nombre_pais_es AS pais_espanol, \r

    \        natn.stvnatn_code AS codigo_banner, \r

    \        pa.pais_id AS codigo_portafolio_academico\r

    FROM paises pas \r

    FULL OUTER JOIN stvnatn natn\r

    \   ON  natn.stvnatn_nation = pas.nombre_original\r

    \   OR  LOWER(TRIM(natn.stvnatn_nation)) = LOWER(TRIM(pas.nombre_original))\r

    OR  array_contains(pas.variantes, TRIM(natn.stvnatn_nation))\r

    FULL OUTER JOIN paises_pa pa\r

    \    ON  LOWER(TRIM(pas.nombre_original)) = LOWER(TRIM(pa.nombre_pais))\r

    \    OR  LOWER(TRIM(pas.nombre_pais_es)) = LOWER(TRIM(pa.nombre_pais))\r

    \    OR  array_contains(pas.variantes, TRIM(pa.nombre_pais))\r

    WHERE pas.id IS NOT NULL"
input:
  - node: source_0
    input_port: data
    output_port: data
  - node: sql_3
    input_port: data
    output_port: result
  - node: sql_2
    input_port: data
    output_port: result

---
id: output_5
template: output
templateVersion: 3.0.0
name: gold_dev.gobernanza.ref_pais
position:
  x: 1758.9203285500487
  y: 454.6294418590769
description:
  text: Overwrite table 'table_6' with new data.
  hash: 6836bede
codegenHash: 93055186ac7952fe
updatedAt: 1792435556691
config:
  output_type: table
  catalog: gold_dev
  schema: gobernanza
  table_name: ref_pais
  write_mode: overwrite
input:
  - node: sql_4
    input_port: data
    output_port: result
