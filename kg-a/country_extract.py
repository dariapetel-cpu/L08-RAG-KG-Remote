"""Deterministic country-level extraction from countries.xlsx for graphify.

Usage: python country_extract.py <workbook.xlsx> <doc_source_file> <out.json>
Emits graphify extraction JSON (nodes/edges) with one node per distinct country.
"""
import json
import re
import sys
from collections import Counter

import openpyxl

wb_path, doc_src, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
WB_NAME = "countries.xlsx"
PREFIX = "graphify_out_converted_countries_22812207_"  # matches existing sheet-node ids
SHEET_NODE = {
    "Population": PREFIX + "population_sheet",
    "Area": PREFIX + "area_sheet",
    "Info": PREFIX + "info_sheet",
}


def slug(s: str) -> str:
    return re.sub(r"_+", "_", re.sub(r"[^\w]", "_", s.casefold())).strip("_")


wb = openpyxl.load_workbook(wb_path, read_only=True)
countries: dict[str, dict] = {}


def entry(name: str) -> dict:
    if name not in countries:
        countries[name] = {
            "population": None, "population_date": None,
            "population_sheet": None, "population_row": None,
            "area_km2": None, "area_sheet": None, "area_row": None,
            "continent": None, "capital": None, "info_sheet": None, "info_row": None,
            "sheets": [],
        }
    return countries[name]


for row_no, (name, pop, date) in enumerate(wb["Population"].iter_rows(min_row=2, values_only=True), start=2):
    e = entry(name)
    e.update(population=pop, population_date=date, population_sheet="Population", population_row=row_no)
    e["sheets"].append("Population")
for row_no, (name, area) in enumerate(wb["Area"].iter_rows(min_row=2, values_only=True), start=2):
    e = entry(name)
    e.update(area_km2=area, area_sheet="Area", area_row=row_no)
    e["sheets"].append("Area")
for row_no, (name, cont, cap) in enumerate(wb["Info"].iter_rows(min_row=2, values_only=True), start=2):
    e = entry(name)
    e.update(continent=cont, capital=cap, info_sheet="Info", info_row=row_no)
    e["sheets"].append("Info")

ids = {name: PREFIX + "country_" + slug(name) for name in countries}
dupe_ids = [i for i, c in Counter(ids.values()).items() if c > 1]
if dupe_ids:
    raise SystemExit(f"country id collision: {dupe_ids}")

base = {"file_type": "document", "source_file": doc_src, "source_url": None,
        "captured_at": None, "author": None, "contributor": None, "_origin": "semantic"}
nodes, edges = [], []


def edge(src, tgt, relation, sheet, row):
    edges.append({"source": src, "target": tgt, "relation": relation, "confidence": "EXTRACTED",
                  "confidence_score": 1.0, "source_file": doc_src,
                  "source_location": f"{WB_NAME}:{sheet}!row {row}", "source_sheet": sheet,
                  "source_row": row, "weight": 1.0, "_origin": "semantic"})


continents = {}
for name, e in countries.items():
    cid = ids[name]
    nodes.append({**base, "id": cid, "label": name, "entity_type": "country",
                  "source_location": f"{WB_NAME}:" + "; ".join(
                      f"{s}!row {e[s.lower() + '_row']}" for s in e["sheets"]),
                  "workbook": WB_NAME, **e})
    for s in e["sheets"]:
        edge(cid, SHEET_NODE[s], "listed_in", s, e[s.lower() + "_row"])
    if e["continent"]:
        kid = PREFIX + "continent_" + slug(e["continent"])
        if kid not in continents:
            continents[kid] = e["continent"]
            nodes.append({**base, "id": kid, "label": f"{e['continent']} (continent)",
                          "name": e["continent"], "entity_type": "continent",
                          "source_location": f"{WB_NAME}:Info", "workbook": WB_NAME})
        edge(cid, kid, "located_in", "Info", e["info_row"])
    if e["capital"]:
        for cap in [c.strip() for c in str(e["capital"]).split(";") if c.strip()]:
            if cap.casefold() == "none":  # workbook literally says there is no capital
                continue
            # Scoped per country: same-named capitals (e.g. Kingston) can be different cities.
            pid = PREFIX + "capital_" + slug(name) + "_" + slug(cap)
            # Label is suffixed: graphify merges nodes by label, which would fold e.g. the
            # capital Singapore into the country Singapore.
            nodes.append({**base, "id": pid, "label": f"{cap} (capital of {name})",
                          "name": cap, "entity_type": "capital",
                          "capital_of": name, "source_location": f"{WB_NAME}:Info!row {e['info_row']}",
                          "source_sheet": "Info", "source_row": e["info_row"], "workbook": WB_NAME})
            edge(cid, pid, "has_capital", "Info", e["info_row"])

with open(out_path, "w", encoding="utf-8") as f:
    json.dump({"nodes": nodes, "edges": edges, "hyperedges": []}, f, ensure_ascii=False, indent=1, default=str)
print(f"countries={len(countries)} continents={len(continents)} "
      f"capitals={sum(1 for n in nodes if n['entity_type'] == 'capital')} edges={len(edges)}")
