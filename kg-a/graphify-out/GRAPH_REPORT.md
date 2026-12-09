# Graph Report - kg-a  (2026-12-09)

## Corpus Check
- Corpus is ~6,022 words - fits in a single context window. You may not need a graph.

## Summary
- 601 nodes · 1377 edges · 194 communities (27 shown, 167 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 15 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Build Script & Workbook Sources
- South America Countries
- Area-Only Territories
- Europe Countries
- Africa Countries
- Info Sheet Hub
- Asia Countries
- Population Sheet Hub
- North America Countries
- Asia/Europe Countries
- Oceania Countries
- Antarctica Territories
- South Africa Capitals
- Cross-Sheet Data Quality
- Benin Capitals
- British Indian Ocean Territory Capitals
- Burundi Capitals
- Eswatini Capitals
- Honduras Capitals
- Indonesia Capitals
- Malaysia Capitals
- Montserrat Capitals
- Netherlands Capitals
- Palestine Capitals
- Sri Lanka Capitals
- Western Sahara Capitals
- Yemen Capitals
- Andorra Capital
- Antigua and Barbuda Capital
- Ascension Island Capital
- Australia Capital
- Bahamas Capital
- Bahrain Capital
- Bangladesh Capital
- Barbados Capital
- Belarus Capital
- Belgium Capital
- Belize Capital
- Bermuda Capital
- Bhutan Capital
- Bonaire Capital
- Bosnia and Herzegovina Capital
- Botswana Capital
- British Virgin Islands Capital
- Brunei Capital
- Bulgaria Capital
- Burkina Faso Capital
- Cambodia Capital
- Cameroon Capital
- Canada Capital
- Cape Verde Capital
- Cayman Islands Capital
- Central African Republic Capital
- Christmas Island Capital
- Cocos (Keeling) Islands Capital
- Comoros Capital
- Cook Islands Capital
- Croatia Capital
- Curaçao Capital
- Cyprus Capital
- Czech Republic Capital
- Democratic Republic of the Congo Capital
- Denmark Capital
- Djibouti Capital
- Dominica Capital
- Dominican Republic Capital
- Egypt Capital
- El Salvador Capital
- Equatorial Guinea Capital
- Estonia Capital
- Ethiopia Capital
- Faroe Islands Capital
- Fiji Capital
- Finland Capital
- France Capital
- French Polynesia Capital
- Gabon Capital
- Germany Capital
- Grenada Capital
- Guadeloupe Capital
- Guam Capital
- Guernsey Capital
- Haiti Capital
- Hungary Capital
- Iran Capital
- Iraq Capital
- Ireland Capital
- Isle of Man Capital
- Italy Capital
- Ivory Coast Capital
- Jamaica Capital
- Japan Capital
- Jordan Capital
- Kiribati Capital
- Kosovo Capital
- Kyrgyzstan Capital
- Laos Capital
- Latvia Capital
- Lesotho Capital
- Liberia Capital
- Libya Capital
- Liechtenstein Capital
- Luxembourg Capital
- Maldives Capital
- Mali Capital
- Malta Capital
- Marshall Islands Capital
- Martinique Capital
- Mauritania Capital
- Mauritius Capital
- Mayotte Capital
- Mexico Capital
- Moldova Capital
- Monaco Capital
- Mongolia Capital
- Montenegro Capital
- Morocco Capital
- Mozambique Capital
- Myanmar Capital
- Namibia Capital
- Nauru Capital
- Nepal Capital
- New Caledonia Capital
- New Zealand Capital
- Nicaragua Capital
- Niger Capital
- Norfolk Island Capital
- North Korea Capital
- North Macedonia Capital
- Northern Cyprus Capital
- Northern Mariana Islands Capital
- Norway Capital
- Oman Capital
- Palau Capital
- Papua New Guinea Capital
- Philippines Capital
- Pitcairn Islands Capital
- Poland Capital
- Portugal Capital
- Puerto Rico Capital
- Romania Capital
- Russia Capital
- Rwanda Capital
- Saba Capital
- Saint Barthélemy Capital
- Saint Kitts and Nevis Capital
- Saint Lucia Capital
- Saint Martin Capital
- Saint Pierre and Miquelon Capital
- Saint Vincent and the Grenadines Capital
- Samoa Capital
- San Marino Capital
- Saudi Arabia Capital
- Senegal Capital
- Serbia Capital
- Seychelles Capital
- Sierra Leone Capital
- Singapore Capital
- Sint Eustatius Capital
- Sint Maarten Capital
- Slovakia Capital
- Slovenia Capital
- Solomon Islands Capital
- Somalia Capital
- South Korea Capital
- South Sudan Capital
- Spain Capital
- Sudan Capital
- Sweden Capital
- Switzerland Capital
- Syria Capital
- São Tomé and Príncipe Capital
- Tajikistan Capital
- Tanzania Capital
- Timor-Leste Capital
- Togo Capital
- Tonga Capital
- Transnistria Capital
- Trinidad and Tobago Capital
- Tristan da Cunha Capital
- Tunisia Capital
- Turkey Capital
- Turkmenistan Capital
- Turks and Caicos Islands Capital
- Tuvalu Capital
- U.S. Virgin Islands Capital
- Uganda Capital
- Ukraine Capital
- United Arab Emirates Capital
- United States Capital
- Vanuatu Capital
- Vatican City Capital
- Wallis and Futuna Capital
- Zambia Capital

## God Nodes (most connected - your core abstractions)
1. `Area Sheet (Country, Area_km2)` - 278 edges
2. `Info Sheet (Country, Continent, Capital)` - 260 edges
3. `Population Sheet (Country, Population, Date)` - 244 edges
4. `Africa (continent)` - 61 edges
5. `Europe (continent)` - 53 edges
6. `Asia (continent)` - 51 edges
7. `North America (continent)` - 42 edges
8. `Oceania (continent)` - 25 edges
9. `South America (continent)` - 15 edges
10. `strip_notes()` - 10 edges

## Surprising Connections (you probably didn't know these)
- `Population Sheet (Country, Population, Date)` --shares_data_with--> `Area Sheet (Country, Area_km2)`  [INFERRED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 7 → community 2_
- `Population Sheet (Country, Population, Date)` --shares_data_with--> `Info Sheet (Country, Continent, Capital)`  [INFERRED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 7 → community 5_
- `Area Sheet (Country, Area_km2)` --shares_data_with--> `Info Sheet (Country, Continent, Capital)`  [INFERRED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 2 → community 5_
- `Countries Workbook (countries.xlsx)` --references--> `Area Sheet (Country, Area_km2)`  [EXTRACTED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 0 → community 2_
- `Countries Workbook (countries.xlsx)` --references--> `Info Sheet (Country, Continent, Capital)`  [EXTRACTED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 0 → community 5_

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Country-keyed sheets joined on Country name** — graphify_out_converted_countries_22812207_population_sheet, graphify_out_converted_countries_22812207_area_sheet, graphify_out_converted_countries_22812207_info_sheet, graphify_out_converted_countries_22812207_country_key [INFERRED 0.95]
- **Wikipedia provenance of workbook data (retrieved 2026-12-09)** — graphify_out_converted_countries_22812207_sources_sheet, graphify_out_converted_countries_22812207_wikipedia_population_list, graphify_out_converted_countries_22812207_wikipedia_area_list, graphify_out_converted_countries_22812207_wikipedia_capitals_list [EXTRACTED 1.00]

## Communities (194 total, 167 thin omitted)

### Community 0 - "Build Script & Workbook Sources"
Cohesion: 0.14
Nodes (17): build_area(), build_info(), build_population(), clean_capital(), clean_name(), fetch_tables(), find_table(), iso_date() (+9 more)

### Community 1 - "South America Countries"
Cohesion: 0.06
Nodes (32): Buenos Aires (capital of Argentina), Oranjestad (capital of Aruba), La Paz (capital of Bolivia), Sucre (capital of Bolivia), Brasília (capital of Brazil), Santiago (capital of Chile), Bogotá (capital of Colombia), Quito (capital of Ecuador) (+24 more)

### Community 2 - "Area-Only Territories"
Cohesion: 0.08
Nodes (26): Area Sheet (Country, Area_km2), Adélie Land, Antarctica, Argentine Antarctica, Ashmore and Cartier Islands, Australian Antarctic Territory, Bouvet Island, Chilean Antarctic Territory (+18 more)

### Community 3 - "Europe Countries"
Cohesion: 0.10
Nodes (21): Tirana (capital of Albania), Vienna (capital of Austria), Gibraltar (capital of Gibraltar), Athens (capital of Greece), Reykjavík (capital of Iceland), St. Helier (capital of Jersey), Vilnius (capital of Lithuania), Longyearbyen (capital of Svalbard and Jan Mayen) (+13 more)

### Community 4 - "Africa Countries"
Cohesion: 0.11
Nodes (19): Algiers (capital of Algeria), Luanda (capital of Angola), Banjul (capital of Gambia), Conakry (capital of Guinea), Nairobi (capital of Kenya), Abuja (capital of Nigeria), Brazzaville (capital of Republic of the Congo), Saint-Denis (capital of Réunion) (+11 more)

### Community 5 - "Info Sheet Hub"
Cohesion: 0.11
Nodes (19): N'Djamena (capital of Chad), Asmara (capital of Eritrea), Accra (capital of Ghana), Bissau (capital of Guinea-Bissau), Antananarivo (capital of Madagascar), Lilongwe (capital of Malawi), Jamestown (capital of Saint Helena), Harare (capital of Zimbabwe) (+11 more)

### Community 6 - "Asia Countries"
Cohesion: 0.12
Nodes (17): Kabul (capital of Afghanistan), Episkopi Cantonment (capital of Akrotiri and Dhekelia), Beijing (capital of China), New Delhi (capital of India), Astana (capital of Kazakhstan), Beirut (capital of Lebanon), Doha (capital of Qatar), Hanoi (capital of Vietnam) (+9 more)

### Community 7 - "Population Sheet Hub"
Cohesion: 0.12
Nodes (17): Jerusalem (capital of Israel), Kuwait City (capital of Kuwait), Islamabad (capital of Pakistan), Taipei (capital of Taiwan), Bangkok (capital of Thailand), Tashkent (capital of Uzbekistan), Hong Kong, Israel (+9 more)

### Community 8 - "North America Countries"
Cohesion: 0.15
Nodes (13): The Valley (capital of Anguilla), San José (capital of Costa Rica), Havana (capital of Cuba), Nuuk (capital of Greenland), Guatemala City (capital of Guatemala), Panama City (capital of Panama), North America (continent), Anguilla (+5 more)

### Community 9 - "Asia/Europe Countries"
Cohesion: 0.18
Nodes (11): Sukhumi (capital of Abkhazia), Yerevan (capital of Armenia), Baku (capital of Azerbaijan), Tbilisi (capital of Georgia), Tskhinvali (capital of South Ossetia), Asia/Europe (continent), Abkhazia, Armenia (+3 more)

### Community 10 - "Oceania Countries"
Cohesion: 0.25
Nodes (8): Pago Pago (capital of American Samoa), Palikir (capital of Micronesia), Alofi (capital of Niue), Oceania (continent), American Samoa, Micronesia, Niue, Tokelau

### Community 11 - "Antarctica Territories"
Cohesion: 0.40
Nodes (5): Rothera (capital of British Antarctic Territory), King Edward Point (capital of South Georgia and the South Sandwich Islands), Antarctica (continent), British Antarctic Territory, South Georgia and the South Sandwich Islands

### Community 12 - "South Africa Capitals"
Cohesion: 0.50
Nodes (4): Bloemfontein (capital of South Africa), Cape Town (capital of South Africa), Pretoria (capital of South Africa), South Africa

### Community 13 - "Cross-Sheet Data Quality"
Cohesion: 0.67
Nodes (3): Antarctic territorial claims in Area sheet, Country name as join key across sheets, Inconsistent entity coverage across sheets

### Community 14 - "Benin Capitals"
Cohesion: 0.67
Nodes (3): Cotonou (capital of Benin), Porto-Novo (capital of Benin), Benin

### Community 15 - "British Indian Ocean Territory Capitals"
Cohesion: 0.67
Nodes (3): Diego Garcia (capital of British Indian Ocean Territory), London (capital of British Indian Ocean Territory), British Indian Ocean Territory

### Community 16 - "Burundi Capitals"
Cohesion: 0.67
Nodes (3): Bujumbura (capital of Burundi), Gitega (capital of Burundi), Burundi

### Community 17 - "Eswatini Capitals"
Cohesion: 0.67
Nodes (3): Lobamba (capital of Eswatini), Mbabane (capital of Eswatini), Eswatini

### Community 18 - "Honduras Capitals"
Cohesion: 0.67
Nodes (3): Comayagüela (capital of Honduras), Tegucigalpa (capital of Honduras), Honduras

### Community 19 - "Indonesia Capitals"
Cohesion: 0.67
Nodes (3): Jakarta (capital of Indonesia), Nusantara (capital of Indonesia), Indonesia

### Community 20 - "Malaysia Capitals"
Cohesion: 0.67
Nodes (3): Kuala Lumpur (capital of Malaysia), Putrajaya (capital of Malaysia), Malaysia

### Community 21 - "Montserrat Capitals"
Cohesion: 0.67
Nodes (3): Brades (capital of Montserrat), Plymouth (capital of Montserrat), Montserrat

### Community 22 - "Netherlands Capitals"
Cohesion: 0.67
Nodes (3): Amsterdam (capital of Netherlands), The Hague (capital of Netherlands), Netherlands

### Community 23 - "Palestine Capitals"
Cohesion: 0.67
Nodes (3): Jerusalem (capital of Palestine), Ramallah (capital of Palestine), Palestine

### Community 24 - "Sri Lanka Capitals"
Cohesion: 0.67
Nodes (3): Colombo (capital of Sri Lanka), Sri Jayawardenepura Kotte (capital of Sri Lanka), Sri Lanka

### Community 25 - "Western Sahara Capitals"
Cohesion: 0.67
Nodes (3): Laayoune (capital of Western Sahara), Tifariti (capital of Western Sahara), Western Sahara

### Community 26 - "Yemen Capitals"
Cohesion: 0.67
Nodes (3): Aden (capital of Yemen), Sanaa (capital of Yemen), Yemen

## Knowledge Gaps
- **298 isolated node(s):** `Country name as join key across sheets`, `Multiple capitals (semicolon-separated)`, `Mixed date precision in population estimates`, `Transcontinental continent label (Asia/Europe)`, `New Delhi (capital of India)` (+293 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 308 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **167 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Area Sheet (Country, Area_km2)` connect `Area-Only Territories` to `Build Script & Workbook Sources`, `South America Countries`, `Europe Countries`, `Africa Countries`, `Info Sheet Hub`, `Asia Countries`, `Population Sheet Hub`, `North America Countries`, `Asia/Europe Countries`, `Oceania Countries`, `Antarctica Territories`, `South Africa Capitals`, `Cross-Sheet Data Quality`, `Benin Capitals`, `British Indian Ocean Territory Capitals`, `Burundi Capitals`, `Eswatini Capitals`, `Honduras Capitals`, `Indonesia Capitals`, `Malaysia Capitals`, `Montserrat Capitals`, `Netherlands Capitals`, `Palestine Capitals`, `Sri Lanka Capitals`, `Western Sahara Capitals`, `Yemen Capitals`, `Andorra Capital`, `Antigua and Barbuda Capital`, `Australia Capital`, `Bahamas Capital`, `Bahrain Capital`, `Bangladesh Capital`, `Barbados Capital`, `Belarus Capital`, `Belgium Capital`, `Belize Capital`, `Bermuda Capital`, `Bhutan Capital`, `Bonaire Capital`, `Bosnia and Herzegovina Capital`, `Botswana Capital`, `British Virgin Islands Capital`, `Brunei Capital`, `Bulgaria Capital`, `Burkina Faso Capital`, `Cambodia Capital`, `Cameroon Capital`, `Canada Capital`, `Cape Verde Capital`, `Cayman Islands Capital`, `Central African Republic Capital`, `Christmas Island Capital`, `Cocos (Keeling) Islands Capital`, `Comoros Capital`, `Cook Islands Capital`, `Croatia Capital`, `Curaçao Capital`, `Cyprus Capital`, `Czech Republic Capital`, `Democratic Republic of the Congo Capital`, `Denmark Capital`, `Djibouti Capital`, `Dominica Capital`, `Dominican Republic Capital`, `Egypt Capital`, `El Salvador Capital`, `Equatorial Guinea Capital`, `Estonia Capital`, `Ethiopia Capital`, `Faroe Islands Capital`, `Fiji Capital`, `Finland Capital`, `France Capital`, `French Polynesia Capital`, `Gabon Capital`, `Germany Capital`, `Grenada Capital`, `Guam Capital`, `Guernsey Capital`, `Haiti Capital`, `Hungary Capital`, `Iran Capital`, `Iraq Capital`, `Ireland Capital`, `Isle of Man Capital`, `Italy Capital`, `Ivory Coast Capital`, `Jamaica Capital`, `Japan Capital`, `Jordan Capital`, `Kiribati Capital`, `Kosovo Capital`, `Kyrgyzstan Capital`, `Laos Capital`, `Latvia Capital`, `Lesotho Capital`, `Liberia Capital`, `Libya Capital`, `Liechtenstein Capital`, `Luxembourg Capital`, `Maldives Capital`, `Mali Capital`, `Malta Capital`, `Marshall Islands Capital`, `Mauritania Capital`, `Mauritius Capital`, `Mexico Capital`, `Moldova Capital`, `Monaco Capital`, `Mongolia Capital`, `Montenegro Capital`, `Morocco Capital`, `Mozambique Capital`, `Myanmar Capital`, `Namibia Capital`, `Nauru Capital`, `Nepal Capital`, `New Caledonia Capital`, `New Zealand Capital`, `Nicaragua Capital`, `Niger Capital`, `Norfolk Island Capital`, `North Korea Capital`, `North Macedonia Capital`, `Northern Cyprus Capital`, `Northern Mariana Islands Capital`, `Norway Capital`, `Oman Capital`, `Palau Capital`, `Papua New Guinea Capital`, `Philippines Capital`, `Pitcairn Islands Capital`, `Poland Capital`, `Portugal Capital`, `Puerto Rico Capital`, `Romania Capital`, `Russia Capital`, `Rwanda Capital`, `Saba Capital`, `Saint Barthélemy Capital`, `Saint Kitts and Nevis Capital`, `Saint Lucia Capital`, `Saint Martin Capital`, `Saint Pierre and Miquelon Capital`, `Saint Vincent and the Grenadines Capital`, `Samoa Capital`, `San Marino Capital`, `Saudi Arabia Capital`, `Senegal Capital`, `Serbia Capital`, `Seychelles Capital`, `Sierra Leone Capital`, `Singapore Capital`, `Sint Eustatius Capital`, `Sint Maarten Capital`, `Slovakia Capital`, `Slovenia Capital`, `Solomon Islands Capital`, `Somalia Capital`, `South Korea Capital`, `South Sudan Capital`, `Spain Capital`, `Sudan Capital`, `Sweden Capital`, `Switzerland Capital`, `Syria Capital`, `São Tomé and Príncipe Capital`, `Tajikistan Capital`, `Tanzania Capital`, `Timor-Leste Capital`, `Togo Capital`, `Tonga Capital`, `Transnistria Capital`, `Trinidad and Tobago Capital`, `Tunisia Capital`, `Turkey Capital`, `Turkmenistan Capital`, `Turks and Caicos Islands Capital`, `Tuvalu Capital`, `U.S. Virgin Islands Capital`, `Uganda Capital`, `Ukraine Capital`, `United Arab Emirates Capital`, `United States Capital`, `Vanuatu Capital`, `Vatican City Capital`, `Wallis and Futuna Capital`, `Zambia Capital`?**
  _High betweenness centrality (0.369) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Area Sheet (Country, Area_km2)` (e.g. with `Info Sheet (Country, Continent, Capital)` and `Population Sheet (Country, Population, Date)`) actually correct?**
  _`Area Sheet (Country, Area_km2)` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Country name as join key across sheets`, `Multiple capitals (semicolon-separated)`, `Mixed date precision in population estimates` to the rest of the system?**
  _298 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Build Script & Workbook Sources` be split into smaller, more focused modules?**
  _Cohesion score 0.13825757575757575 - nodes in this community are weakly interconnected._
- **Why does `Info Sheet (Country, Continent, Capital)` connect `Info Sheet Hub` to `Build Script & Workbook Sources`, `South America Countries`, `Area-Only Territories`, `Europe Countries`, `Africa Countries`, `Asia Countries`, `Population Sheet Hub`, `North America Countries`, `Asia/Europe Countries`, `Oceania Countries`, `Antarctica Territories`, `South Africa Capitals`, `Benin Capitals`, `British Indian Ocean Territory Capitals`, `Burundi Capitals`, `Eswatini Capitals`, `Honduras Capitals`, `Indonesia Capitals`, `Malaysia Capitals`, `Montserrat Capitals`, `Netherlands Capitals`, `Palestine Capitals`, `Sri Lanka Capitals`, `Western Sahara Capitals`, `Yemen Capitals`, `Andorra Capital`, `Antigua and Barbuda Capital`, `Ascension Island Capital`, `Australia Capital`, `Bahamas Capital`, `Bahrain Capital`, `Bangladesh Capital`, `Barbados Capital`, `Belarus Capital`, `Belgium Capital`, `Belize Capital`, `Bermuda Capital`, `Bhutan Capital`, `Bonaire Capital`, `Bosnia and Herzegovina Capital`, `Botswana Capital`, `British Virgin Islands Capital`, `Brunei Capital`, `Bulgaria Capital`, `Burkina Faso Capital`, `Cambodia Capital`, `Cameroon Capital`, `Canada Capital`, `Cape Verde Capital`, `Cayman Islands Capital`, `Central African Republic Capital`, `Christmas Island Capital`, `Cocos (Keeling) Islands Capital`, `Comoros Capital`, `Cook Islands Capital`, `Croatia Capital`, `Curaçao Capital`, `Cyprus Capital`, `Czech Republic Capital`, `Democratic Republic of the Congo Capital`, `Denmark Capital`, `Djibouti Capital`, `Dominica Capital`, `Dominican Republic Capital`, `Egypt Capital`, `El Salvador Capital`, `Equatorial Guinea Capital`, `Estonia Capital`, `Ethiopia Capital`, `Faroe Islands Capital`, `Fiji Capital`, `Finland Capital`, `France Capital`, `French Polynesia Capital`, `Gabon Capital`, `Germany Capital`, `Grenada Capital`, `Guadeloupe Capital`, `Guam Capital`, `Guernsey Capital`, `Haiti Capital`, `Hungary Capital`, `Iran Capital`, `Iraq Capital`, `Ireland Capital`, `Isle of Man Capital`, `Italy Capital`, `Ivory Coast Capital`, `Jamaica Capital`, `Japan Capital`, `Jordan Capital`, `Kiribati Capital`, `Kosovo Capital`, `Kyrgyzstan Capital`, `Laos Capital`, `Latvia Capital`, `Lesotho Capital`, `Liberia Capital`, `Libya Capital`, `Liechtenstein Capital`, `Luxembourg Capital`, `Maldives Capital`, `Mali Capital`, `Malta Capital`, `Marshall Islands Capital`, `Martinique Capital`, `Mauritania Capital`, `Mauritius Capital`, `Mayotte Capital`, `Mexico Capital`, `Moldova Capital`, `Monaco Capital`, `Mongolia Capital`, `Montenegro Capital`, `Morocco Capital`, `Mozambique Capital`, `Myanmar Capital`, `Namibia Capital`, `Nauru Capital`, `Nepal Capital`, `New Caledonia Capital`, `New Zealand Capital`, `Nicaragua Capital`, `Niger Capital`, `Norfolk Island Capital`, `North Korea Capital`, `North Macedonia Capital`, `Northern Cyprus Capital`, `Northern Mariana Islands Capital`, `Norway Capital`, `Oman Capital`, `Palau Capital`, `Papua New Guinea Capital`, `Philippines Capital`, `Pitcairn Islands Capital`, `Poland Capital`, `Portugal Capital`, `Puerto Rico Capital`, `Romania Capital`, `Russia Capital`, `Rwanda Capital`, `Saba Capital`, `Saint Barthélemy Capital`, `Saint Kitts and Nevis Capital`, `Saint Lucia Capital`, `Saint Martin Capital`, `Saint Pierre and Miquelon Capital`, `Saint Vincent and the Grenadines Capital`, `Samoa Capital`, `San Marino Capital`, `Saudi Arabia Capital`, `Senegal Capital`, `Serbia Capital`, `Seychelles Capital`, `Sierra Leone Capital`, `Singapore Capital`, `Sint Eustatius Capital`, `Sint Maarten Capital`, `Slovakia Capital`, `Slovenia Capital`, `Solomon Islands Capital`, `Somalia Capital`, `South Korea Capital`, `South Sudan Capital`, `Spain Capital`, `Sudan Capital`, `Sweden Capital`, `Switzerland Capital`, `Syria Capital`, `São Tomé and Príncipe Capital`, `Tajikistan Capital`, `Tanzania Capital`, `Timor-Leste Capital`, `Togo Capital`, `Tonga Capital`, `Transnistria Capital`, `Trinidad and Tobago Capital`, `Tristan da Cunha Capital`, `Tunisia Capital`, `Turkey Capital`, `Turkmenistan Capital`, `Turks and Caicos Islands Capital`, `Tuvalu Capital`, `U.S. Virgin Islands Capital`, `Uganda Capital`, `Ukraine Capital`, `United Arab Emirates Capital`, `United States Capital`, `Vanuatu Capital`, `Vatican City Capital`, `Wallis and Futuna Capital`, `Zambia Capital`?**
  _High betweenness centrality (0.333) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Info Sheet (Country, Continent, Capital)` (e.g. with `Area Sheet (Country, Area_km2)` and `Population Sheet (Country, Population, Date)`) actually correct?**
  _`Info Sheet (Country, Continent, Capital)` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `South America Countries` be split into smaller, more focused modules?**
  _Cohesion score 0.0625 - nodes in this community are weakly interconnected._