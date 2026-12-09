# Nobel laureates per million inhabitants (combined answer)

Generated 2026-12-09 by the coordinator (session B, `L07/kg-b`), with population data from session A (`L07/kg-a`, session `kg-a-82`).

**Formula:** laureates × 1,000,000 ÷ population

**Candidates examined:** 27, which is the top 25 by laureate count plus a three-way tie at 25th place.
**Excluded:** 1 (Russia/USSR, see below).
**Eligible with usable data:** 26 of 27.

## Top 10 among eligible candidates

| Rank | Country | Laureates (B) | B source | Population (A) | Pop. date (A) | A source | Laureates per 1M |
|---|---|---:|---|---:|---|---|---:|
| 1 | Sweden | 34 | ByCountry L11 | 10,623,148 | 2026-10-31 | Population!row 91 | 3.201 |
| 2 | Switzerland | 27 | ByCountry L14 | 9,175,991 | 2026-09-30 | Population!row 101 | 2.942 |
| 3 | Austria | 25 | ByCountry L15 | 9,228,795 | 2026-10-01 | Population!row 100 | 2.709 |
| 4 | Norway | 14 | ByCountry L23 | 5,646,598 | 2026-10-30 | Population!row 120 | 2.479 |
| 5 | Denmark | 14 | ByCountry L22 | 6,044,001 | 2026-10-01 | Population!row 116 | 2.316 |
| 6 | United Kingdom | 143 | ByCountry L7 | 69,487,000 | 2025-06-30 | Population!row 23 | 2.058 |
| 7 | Ireland | 11 | ByCountry L27 | 5,525,600 | 2026-04-01 | Population!row 122 | 1.991 |
| 8 | Hungary | 16 | ByCountry L19 | 9,488,428 | 2026-01-01 | Population!row 97 | 1.686 |
| 9 | Germany | 116 | ByCountry L8 | 83,298,787 | 2026-06-30 | Population!row 20 | 1.393 |
| 10 | Israel | 14 | ByCountry L21 | 10,310,300 | 2026-10-31 | Population!row 93 | 1.358 |

## Where the numbers come from

- **Laureates (session B):** `kg-b/graphify-out/graph.json`, the `laureate_count` attribute on each country node that "Sheet ByCountry" references. The source column gives each node's `source_location` line in `graphify-out/converted/nobel_622da880.md` (the ByCountry sheet). The sheet cites Wikipedia's "List of Nobel laureates by country" (retrieved 2026-12-09) and counts laureates across all years from 1901 to the present. `graphify query` was run first, but its output was cut off at the token budget (40 of 123 nodes shown), so the counts were read from graph.json directly.
- **Population (session A):** session `kg-a-82` read the `population`, `population_date`, `population_sheet` and `population_row` attributes from its own `kg-a/graphify-out/graph.json` after `graphify query` returned only row references. Session B did not read any kg-a file. Session A said it did not check the row numbers against the workbook.

## Worked calculation (Sweden)

- Laureates: 34 (session B, ByCountry L11)
- Population: 10,623,148 on 2026-10-31 (session A, Population!row 91)
- 34 × 1,000,000 = 34,000,000
- 34,000,000 ÷ 10,623,148 = **3.2006** laureates per million
- Check: 10,623,148 × 3.2 = 33,994,073.6, which is 5,926.4 short of 34,000,000, and 5,926.4 ÷ 10,623,148 ≈ 0.00056.

## Excluded and missing data

- **Russia/USSR, excluded:** 30 laureates under "Russia/USSR (historical: Russia and Soviet Union)" (ByCountry L12). Session A's graph has only modern Russia (146,028,325 on 2025-01-01, Population!row 10) and no USSR node, so no population matches the historical count. It was not ranked.
- **Taiwan, not a candidate:** its source value is the range "1–6", not a single count, and the graph leaves it empty. No value was guessed.

## Caveats

- **Tie at 25th place:** Belarus, Czech Republic and Egypt each have 6 laureates. All three were kept.
- **Czech Republic:** session A has no "Czechia" node. The country appears only as "Czech Republic".
- **Population dates differ** (2025-06-30 to 2026-11-01 among eligible countries). Session A's graph flags "mixed date precision in population estimates".
- **People counted more than once:** the source counts a laureate under every country Wikipedia lists them for, including birth countries, so the totals overlap between countries.
- **Laureate data is for all years, but the population is current:** each ratio compares laureates from all years with today's population.

## All 26 eligible candidates

| Rank | Country | Laureates (B) | B source | Population (A) | Pop. date (A) | A source | Laureates per 1M |
|---|---|---:|---|---:|---|---|---:|
| 1 | Sweden | 34 | ByCountry L11 | 10,623,148 | 2026-10-31 | Population!row 91 | 3.201 |
| 2 | Switzerland | 27 | ByCountry L14 | 9,175,991 | 2026-09-30 | Population!row 101 | 2.942 |
| 3 | Austria | 25 | ByCountry L15 | 9,228,795 | 2026-10-01 | Population!row 100 | 2.709 |
| 4 | Norway | 14 | ByCountry L23 | 5,646,598 | 2026-10-30 | Population!row 120 | 2.479 |
| 5 | Denmark | 14 | ByCountry L22 | 6,044,001 | 2026-10-01 | Population!row 116 | 2.316 |
| 6 | United Kingdom | 143 | ByCountry L7 | 69,487,000 | 2025-06-30 | Population!row 23 | 2.058 |
| 7 | Ireland | 11 | ByCountry L27 | 5,525,600 | 2026-04-01 | Population!row 122 | 1.991 |
| 8 | Hungary | 16 | ByCountry L19 | 9,488,428 | 2026-01-01 | Population!row 97 | 1.686 |
| 9 | Germany | 116 | ByCountry L8 | 83,298,787 | 2026-06-30 | Population!row 20 | 1.393 |
| 10 | Israel | 14 | ByCountry L21 | 10,310,300 | 2026-10-31 | Population!row 93 | 1.358 |
| 11 | United States | 426 | ByCountry L6 | 341,784,857 | 2025-07-01 | Population!row 4 | 1.246 |
| 12 | Netherlands | 22 | ByCountry L16 | 18,192,693 | 2026-09-30 | Population!row 73 | 1.209 |
| 13 | France | 78 | ByCountry L9 | 69,081,996 | 2026-01-01 | Population!row 24 | 1.129 |
| 14 | Belgium | 12 | ByCountry L25 | 11,956,868 | 2026-10-01 | Population!row 83 | 1.004 |
| 15 | Canada | 30 | ByCountry L13 | 41,798,407 | 2026-07-01 | Population!row 38 | 0.718 |
| 16 | Belarus | 6 | ByCountry L30 | 9,056,080 | 2026-01-01 | Population!row 102 | 0.663 |
| 17 | Czech Republic | 6 | ByCountry L31 | 10,903,655 | 2026-06-30 | Population!row 88 | 0.550 |
| 18 | Australia | 15 | ByCountry L20 | 27,921,150 | 2026-03-31 | Population!row 55 | 0.537 |
| 19 | Poland | 19 | ByCountry L18 | 37,212,000 | 2026-09-30 | Population!row 42 | 0.511 |
| 20 | Italy | 21 | ByCountry L17 | 58,946,570 | 2026-08-31 | Population!row 26 | 0.356 |
| 21 | Japan | 34 | ByCountry L10 | 122,430,000 | 2026-11-01 | Population!row 12 | 0.278 |
| 22 | Ukraine | 7 | ByCountry L29 | 28,500,000 | 2026-07-01 | Population!row 54 | 0.246 |
| 23 | South Africa | 12 | ByCountry L26 | 63,522,380 | 2026-06-30 | Population!row 25 | 0.189 |
| 24 | Spain | 8 | ByCountry L28 | 49,935,642 | 2026-10-01 | Population!row 32 | 0.160 |
| 25 | Egypt | 6 | ByCountry L32 | 108,613,296 | 2026-01-01 | Population!row 16 | 0.055 |
| 26 | India | 13 | ByCountry L24 | 1,429,404,000 | 2026-07-01 | Population!row 2 | 0.009 |
