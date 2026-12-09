# Graph Report - kg-b  (2026-12-09)

## Corpus Check
- Corpus is ~6,982 words - fits in a single context window. You may not need a graph.

## Summary
- 475 nodes · 1261 edges · 37 communities (26 shown, 11 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 5 edges (avg confidence: 0.89)
- Token cost: 82,714 input · 0 output

## Community Hubs (Navigation)
- Economics Laureates
- Chemistry Laureates
- Literature & Austria/China Laureates
- build_nobel.py Scraper Pipeline
- Small-Country Laureates
- US Medicine Laureates
- UK Laureates
- US Physics Laureates
- Japan Laureates
- France Laureates
- Peace Prize & Organizations
- Germany Laureates
- Wikipedia Screenshot Summary
- Workbook Sources & Methods
- Canada Laureates
- Russia/USSR Laureates
- Belarus & Ukraine Laureates
- Australia Laureates
- Italy Laureates
- India Laureates
- Poland Laureates
- Netherlands Laureates
- Finland Laureates
- South Korea Laureates
- Peru/Spain Laureate
- Tunisia Laureates
- Bangladesh Laureate
- Colombia Laureate
- DR Congo Laureate
- Egypt Laureate
- Iraq Laureate
- Ireland Laureate
- Kenya Laureate
- Pakistan Laureate
- Philippines Laureate
- Venezuela Laureate
- Yemen Laureate

## God Nodes (most connected - your core abstractions)
1. `Sheet Laureates` - 336 edges
2. `United States` - 172 edges
3. `Sheet ByCountry` - 87 edges
4. `Physics` - 73 edges
5. `Chemistry` - 70 edges
6. `Physiology or Medicine` - 67 edges
7. `Economic Sciences` - 58 edges
8. `United Kingdom` - 45 edges
9. `Peace` - 39 edges
10. `Literature` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Sheet ByCountry` --shares_data_with--> `Sheet Laureates`  [INFERRED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 4 → community 6_
- `Sheet ByCategory` --shares_data_with--> `Sheet Laureates`  [INFERRED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 6 → community 13_
- `nobel.xlsx workbook` --references--> `Sheet ByCountry`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 13 → community 4_
- `Sheet ByCountry` --references--> `Australia`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 4 → community 17_
- `Sheet ByCountry` --references--> `Austria`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 4 → community 2_

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Six Nobel Prize categories** — graphify_out_converted_nobel_622da880_physics, graphify_out_converted_nobel_622da880_chemistry, graphify_out_converted_nobel_622da880_physiology_or_medicine, graphify_out_converted_nobel_622da880_literature, graphify_out_converted_nobel_622da880_peace, graphify_out_converted_nobel_622da880_economic_sciences [EXTRACTED 1.00]
- **Nobel workbook data provenance** — graphify_out_converted_nobel_622da880_wikipedia_list_of_nobel_laureates, graphify_out_converted_nobel_622da880_wikipedia_list_of_nobel_laureates_by_country, graphify_out_converted_nobel_622da880_countries_xlsx_info_sheet_kg_a, graphify_out_converted_nobel_622da880_sheet_sources [EXTRACTED 1.00]
- **Peace prize organizations with no country listed** — graphify_out_converted_nobel_622da880_united_nations, graphify_out_converted_nobel_622da880_international_atomic_energy_agency, graphify_out_converted_nobel_622da880_grameen_bank, graphify_out_converted_nobel_622da880_intergovernmental_panel_on_climate_change, graphify_out_converted_nobel_622da880_european_union, graphify_out_converted_nobel_622da880_international_campaign_to_abolish_nuclear_weapons, graphify_out_converted_nobel_622da880_world_food_programme [EXTRACTED 1.00]
- **Top 10 countries by Nobel laureates** — step_04_wikipedia_united_states, step_04_wikipedia_united_kingdom, step_04_wikipedia_germany, step_04_wikipedia_france, step_04_wikipedia_japan, step_04_wikipedia_sweden, step_04_wikipedia_russia_ussr, step_04_wikipedia_canada, step_04_wikipedia_switzerland, step_04_wikipedia_austria [EXTRACTED 1.00]

## Communities (37 total, 11 thin omitted)

### Community 0 - "Economics Laureates"
Cohesion: 0.08
Nodes (51): Abhijit Banerjee, Alvin E. Roth, Angus Deaton, Ben Bernanke, Christopher A. Sims, Claudia Goldin, Dale T. Mortensen, Daniel Kahneman (+43 more)

### Community 1 - "Chemistry Laureates"
Cohesion: 0.05
Nodes (45): Aaron Ciechanover, Ada Yonath, Alan J. Heeger, Alan MacDiarmid, Arieh Warshel, Brian K. Kobilka, Carolyn Bertozzi, Chemistry (+37 more)

### Community 2 - "Literature & Austria/China Laureates"
Cohesion: 0.05
Nodes (41): Abdulrazak Gurnah, Anne Carson, Annie Ernaux, Anton Zeilinger, Austria, Avram Hershko, Aziz Sancar, Bob Dylan (+33 more)

### Community 3 - "build_nobel.py Scraper Pipeline"
Cohesion: 0.15
Nodes (13): attach_countries(), build_by_country(), build_country_entries(), build_prize_list(), country_name(), fetch(), href_key(), main() (+5 more)

### Community 4 - "Small-Country Laureates"
Cohesion: 0.07
Nodes (30): Algeria, Argentina, Azerbaijan, Brazil, Bulgaria, Chile, Christopher A. Pissarides, Costa Rica (+22 more)

### Community 5 - "US Medicine Laureates"
Cohesion: 0.07
Nodes (29): Andrew Fire, Ardem Patapoutian, Bruce Beutler, Carol W. Greider, Charles M. Rice, Craig Mello, David Julius, Drew Weissman (+21 more)

### Community 6 - "UK Laureates"
Cohesion: 0.14
Nodes (28): Anthony James Leggett, Clive Granger, David J. Thouless, David MacMillan, Demis Hassabis, Duncan Haldane, Fraser Stoddart, Greg Winter (+20 more)

### Community 7 - "US Physics Laureates"
Cohesion: 0.08
Nodes (26): Adam Riess, Andrea M. Ghez, Arthur Ashkin, Barry Barish, Belgium, Carl Wieman, David Gross, David J. Wineland (+18 more)

### Community 8 - "Japan Laureates"
Cohesion: 0.08
Nodes (25): Akira Suzuki, Akira Yoshino, Ei-ichi Negishi, Hideki Shirakawa, Hiroshi Amano, Isamu Akasaki, Japan, Kensō Soai (+17 more)

### Community 9 - "France Laureates"
Cohesion: 0.08
Nodes (24): Alain Aspect, Albert Fert, Anne L'Huillier, Arvid Carlsson, Emmanuelle Charpentier, France, Françoise Barré-Sinoussi, Gérard Mourou (+16 more)

### Community 10 - "Peace Prize & Organizations"
Cohesion: 0.10
Nodes (21): Abiy Ahmed, Al Gore, Barack Obama, Ellen Johnson Sirleaf, Ethiopia, European Union, Ghana, Grameen Bank (+13 more)

### Community 11 - "Germany Laureates"
Cohesion: 0.11
Nodes (20): Benjamin List, Czech Republic, Georg Nagel, Gerhard Ertl, Germany, Harald zur Hausen, Herbert Kroemer, Herta Müller (+12 more)

### Community 12 - "Wikipedia Screenshot Summary"
Cohesion: 0.15
Nodes (14): Austria (25 laureates), Canada (30 laureates), France (78 laureates, 79 prizes), Germany (116 laureates), Japan (34 laureates), Number of Nobel Laureates by Country (table), Nobel Prize, Nobel Prize Committee (+6 more)

### Community 13 - "Workbook Sources & Methods"
Cohesion: 0.22
Nodes (7): countries.xlsx Info sheet (kg-a), nobel.xlsx workbook, Sheet ByCategory, Sheet Sources, Wikipedia List of Nobel laureates, Wikipedia List of Nobel laureates by country, Yugoslavia (historical)

### Community 14 - "Canada Laureates"
Cohesion: 0.20
Nodes (10): Alice Munro, Arthur B. McDonald, Canada, Donna Strickland, Geoffrey Hinton, Jack W. Szostak, Jim Peebles, Peter Howitt (+2 more)

### Community 15 - "Russia/USSR Laureates"
Cohesion: 0.25
Nodes (8): Alexei Abrikosov, Alexey Ekimov, Andre Geim, Dmitry Muratov, Konstantin Novoselov, Memorial, Russia/USSR (historical: Russia and Soviet Union), Vitaly Ginzburg

### Community 16 - "Belarus & Ukraine Laureates"
Cohesion: 0.33
Nodes (6): Ales Bialiatski, Belarus, Centre for Civil Liberties, Svetlana Alexievich, Ukraine, Zhores Alferov

### Community 17 - "Australia Laureates"
Cohesion: 0.33
Nodes (6): Australia, Barry Marshall, Brian Schmidt, Elizabeth Blackburn, Richard Robson, Robin Warren

### Community 18 - "Italy Laureates"
Cohesion: 0.50
Nodes (4): Giorgio Parisi, Italy, Mario Capecchi, Riccardo Giacconi

### Community 19 - "India Laureates"
Cohesion: 0.50
Nodes (4): India, Kailash Satyarthi, Navi Pillay, Venkatraman Ramakrishnan

### Community 20 - "Poland Laureates"
Cohesion: 0.50
Nodes (4): Leonid Hurwicz, Olga Tokarczuk, Poland, Victor Ambros

### Community 21 - "Netherlands Laureates"
Cohesion: 0.67
Nodes (3): Ben Feringa, Netherlands, Organisation for the Prohibition of Chemical Weapons

### Community 22 - "Finland Laureates"
Cohesion: 0.67
Nodes (3): Bengt R. Holmström, Finland, Martti Ahtisaari

### Community 23 - "South Korea Laureates"
Cohesion: 0.67
Nodes (3): Han Kang, Kim Dae-jung, South Korea

### Community 24 - "Peru/Spain Laureate"
Cohesion: 0.67
Nodes (3): Mario Vargas Llosa, Peru, Spain

### Community 25 - "Tunisia Laureates"
Cohesion: 0.67
Nodes (3): Pierre Agostini, Tunisia, Tunisian National Dialogue Quartet

## Knowledge Gaps
- **34 isolated node(s):** `Argentina`, `Lithuania`, `Mexico`, `Algeria`, `Chile` (+29 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 46 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Sheet Laureates` connect `UK Laureates` to `Economics Laureates`, `Chemistry Laureates`, `Literature & Austria/China Laureates`, `Small-Country Laureates`, `US Medicine Laureates`, `US Physics Laureates`, `Japan Laureates`, `France Laureates`, `Peace Prize & Organizations`, `Germany Laureates`, `Workbook Sources & Methods`, `Canada Laureates`, `Russia/USSR Laureates`, `Belarus & Ukraine Laureates`, `Australia Laureates`, `Italy Laureates`, `India Laureates`, `Poland Laureates`, `Netherlands Laureates`, `Finland Laureates`, `South Korea Laureates`, `Peru/Spain Laureate`, `Tunisia Laureates`, `Bangladesh Laureate`, `Colombia Laureate`, `DR Congo Laureate`, `Egypt Laureate`, `Iraq Laureate`, `Ireland Laureate`, `Kenya Laureate`, `Pakistan Laureate`, `Philippines Laureate`, `Venezuela Laureate`, `Yemen Laureate`?**
  _High betweenness centrality (0.563) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Sheet Laureates` (e.g. with `Sheet ByCategory` and `Sheet ByCountry`) actually correct?**
  _`Sheet Laureates` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Argentina`, `Lithuania`, `Mexico` to the rest of the system?**
  _34 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Economics Laureates` be split into smaller, more focused modules?**
  _Cohesion score 0.07686274509803921 - nodes in this community are weakly interconnected._
- **Why does `Sheet ByCountry` connect `Small-Country Laureates` to `Economics Laureates`, `Chemistry Laureates`, `Literature & Austria/China Laureates`, `US Medicine Laureates`, `UK Laureates`, `US Physics Laureates`, `Japan Laureates`, `France Laureates`, `Peace Prize & Organizations`, `Germany Laureates`, `Workbook Sources & Methods`, `Canada Laureates`, `Russia/USSR Laureates`, `Belarus & Ukraine Laureates`, `Australia Laureates`, `Italy Laureates`, `India Laureates`, `Poland Laureates`, `Netherlands Laureates`, `Finland Laureates`, `South Korea Laureates`, `Peru/Spain Laureate`, `Tunisia Laureates`, `Bangladesh Laureate`, `Colombia Laureate`, `DR Congo Laureate`, `Egypt Laureate`, `Iraq Laureate`, `Ireland Laureate`, `Kenya Laureate`, `Pakistan Laureate`, `Philippines Laureate`, `Venezuela Laureate`, `Yemen Laureate`?**
  _High betweenness centrality (0.190) - this node is a cross-community bridge._
- **Should `Chemistry Laureates` be split into smaller, more focused modules?**
  _Cohesion score 0.049494949494949494 - nodes in this community are weakly interconnected._
- **Why does `United States` connect `Economics Laureates` to `Chemistry Laureates`, `Literature & Austria/China Laureates`, `Philippines Laureate`, `Small-Country Laureates`, `US Medicine Laureates`, `UK Laureates`, `US Physics Laureates`, `Japan Laureates`, `France Laureates`, `Peace Prize & Organizations`, `Germany Laureates`, `Canada Laureates`, `Russia/USSR Laureates`, `Australia Laureates`, `Italy Laureates`, `India Laureates`, `Poland Laureates`, `Ireland Laureate`?**
  _High betweenness centrality (0.104) - this node is a cross-community bridge._