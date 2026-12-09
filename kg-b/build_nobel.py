# /// script
# requires-python = ">=3.10"
# dependencies = ["pandas", "lxml", "openpyxl", "requests"]
# ///
"""Build nobel.xlsx from English Wikipedia.

Run with:  uv run build_nobel.py
"""
import io
import re
from datetime import date
from urllib.parse import unquote

import pandas as pd
import requests
from lxml import html
from openpyxl import load_workbook
from openpyxl.styles import Alignment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

HEADERS = {"User-Agent": "nobel-xlsx-builder/1.0 (educational script; python-requests)"}
BASE = "https://en.wikipedia.org/wiki/"
URL_BY_COUNTRY = BASE + "List_of_Nobel_laureates_by_country"
URL_LAUREATES = BASE + "List_of_Nobel_laureates"
COUNTRIES_XLSX = "../kg-a/countries.xlsx"  # read only
OUT = "nobel.xlsx"
FIRST_YEAR = 2000

CATEGORIES = ["Physics", "Chemistry", "Physiology or Medicine", "Literature", "Peace", "Economic Sciences"]
CAT_RE = "Physics|Chemistry|Physiology or Medicine|Literature|Peace|Economics|Economic Sciences"

# Wikipedia spellings -> names used in the Info sheet of countries.xlsx.
ALIASES = {
    "Czechia": "Czech Republic",
    "East Timor": "Timor-Leste",
    "China, People's Republic of": "China",
    "China, Republic of": "Taiwan",
    "Congo, Democratic Republic": "Democratic Republic of the Congo",
    "Myanmar (Burma)": "Myanmar",
}
# Historical / composite entities: kept as their own, clearly labelled name and
# never folded into a present-day country.
HISTORICAL = {
    "Russia/ USSR": "Russia/USSR (historical: Russia and Soviet Union)",
    "Russia/USSR": "Russia/USSR (historical: Russia and Soviet Union)",
    "Russia and Soviet Union": "Russia/USSR (historical: Russia and Soviet Union)",
    "Yugoslavia": "Yugoslavia (historical)",
}


def text(el) -> str:
    # itertext + join keeps a space where a <br> separated words
    t = " ".join(" ".join(el.itertext()).split())
    t = re.sub(r"\s+([,.;)])", r"\1", t)
    return re.sub(r"\[[^\]]*\]", "", t).strip()


def country_name(raw: str) -> str:
    name = re.sub(r"\[[^\]]*\]", "", raw).strip()
    name = re.sub(r"\s*/\s*", "/", name)
    return HISTORICAL.get(name) or ALIASES.get(name, name)


def fetch(url: str) -> html.HtmlElement:
    r = requests.get(url, headers=HEADERS, timeout=60)
    r.raise_for_status()
    return html.fromstring(r.text)


def href_key(a) -> str | None:
    href = a.get("href", "")
    m = re.search(r"/wiki/([^#?]+)", href)
    return unquote(m.group(1)).replace("_", " ") if m else None


def norm_cat(c: str) -> str:
    return "Economic Sciences" if c.startswith("Econ") else c


# ---------------------------------------------------------------- ByCountry
def build_by_country(doc) -> tuple[pd.DataFrame, list[str]]:
    table = doc.xpath('//table[contains(@class,"wikitable")]')[0]
    rows, notes = [], []
    for tr in table.xpath(".//tr[td]"):
        tds = tr.xpath("./td")
        if len(tds) < 2:
            continue
        name, value = country_name(text(tds[0])), text(tds[1])
        if not name:
            continue
        m = re.fullmatch(r"(\d+)(?:\s*\((\d+)\))?", value)
        if m:
            laureates = int(m.group(1))
            if m.group(2):
                notes.append(f"{name}: source gives '{value}' = {m.group(1)} laureates ({m.group(2)} prizes); Laureates uses {m.group(1)}.")
        else:
            laureates = None  # e.g. a range like '1–6': left empty, not guessed
            notes.append(f"{name}: source gives '{value}' (not a single number); Laureates left empty.")
        rows.append({"Country": name, "Laureates": laureates})
    df = pd.DataFrame(rows)
    df["Laureates"] = df["Laureates"].astype("Int64")
    return df, notes


# ------------------------------------------------- country sections (per person)
def build_country_entries(doc) -> pd.DataFrame:
    """One row per (country section, laureate entry) on the by-country page."""
    top = [s for s in doc.xpath("//section") if s.xpath('./div/h2[contains(.,"country of birth")]')][0]
    out = []
    for sec in top.xpath("./section"):
        country = country_name(text(sec.xpath("./div/h3")[0]))
        for li in sec.xpath(".//li"):
            t = text(li)
            cat = re.findall(rf"\b({CAT_RE})\b", t)
            year = re.findall(r"\b(1[89]\d\d|20\d\d)\b", t)
            a = li.xpath(".//a[1]")
            if not (cat and year and a):
                continue
            out.append({
                "key": href_key(a[0]),
                "name": text(a[0]),
                "Category": norm_cat(cat[-1]),
                "Year": int(year[-1]),
                "Country": country,
                "birth_only": "*" in t.split(",")[0],
            })
    return pd.DataFrame(out)


# ---------------------------------------------------------------- Laureates
def build_prize_list(doc) -> pd.DataFrame:
    """Every (laureate, year, category) on the List of Nobel laureates page."""
    table = doc.xpath('//table[contains(@class,"wikitable")]')[0]
    header = [norm_cat(text(th)) for th in table.xpath(".//tr[1]/th")]
    out = []
    for tr in table.xpath(".//tr[position()>1]"):
        cells = tr.xpath("./th|./td")
        if len(cells) != len(header):
            continue
        ym = re.match(r"\d{4}", text(cells[0]))
        if not ym:
            continue
        year = int(ym.group())
        for cat, td in zip(header[1:], cells[1:]):
            for a in td.xpath(".//a[not(ancestor::sup)]"):
                name = text(a)
                if not name or name.isdigit():
                    continue
                out.append({"key": href_key(a), "Name": name, "Year": year, "Category": cat})
    return pd.DataFrame(out)


def surname(s: str) -> str:
    return re.sub(r"[^a-z]", "", s.lower().replace("jr.", "").split()[-1]) if s.split() else ""


def tokens(s: str) -> set[str]:
    return {re.sub(r"[^\w]", "", w.lower()) for w in s.split()} - {""}


def attach_countries(prizes: pd.DataFrame, entries: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    rows, unmatched = [], []
    for p in prizes.itertuples(index=False):
        same = entries[(entries.Year == p.Year) & (entries.Category == p.Category)]
        hit = same[same.key == p.key]
        if hit.empty:  # link targets can differ (redirects): fall back to surname
            hit = same.loc[[surname(n) == surname(p.Name) for n in same.name]]
        if hit.empty:  # e.g. 'Abiy Ahmed' vs 'Abiy Ahmed Ali': one name's words contain the other's
            mine = tokens(p.Name)
            hit = same.loc[[mine <= tokens(n) or tokens(n) <= mine for n in same.name]]
        countries = list(dict.fromkeys(hit.Country))
        if not countries:
            unmatched.append(f"{p.Name} ({p.Year}, {p.Category})")
            countries = [None]  # no country on the by-country page: left empty
        for c in countries:
            rows.append({"Name": p.Name, "Year": p.Year, "Category": p.Category, "Country": c})
    df = pd.DataFrame(rows)
    df["Year"] = df["Year"].astype("Int64")
    return df, unmatched


# ----------------------------------------------------------------- workbook
def write_workbook(sheets: dict[str, pd.DataFrame]) -> None:
    with pd.ExcelWriter(OUT, engine="openpyxl") as xw:
        for name, df in sheets.items():
            df.to_excel(xw, sheet_name=name, index=False)
    wb = load_workbook(OUT)
    for name, df in sheets.items():
        ws = wb[name]
        ref = f"A1:{get_column_letter(ws.max_column)}{max(ws.max_row, 2)}"
        tbl = Table(displayName=f"tbl{name}", ref=ref)
        tbl.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
        ws.add_table(tbl)
        ws.freeze_panes = "A2"
        for i, col in enumerate(df.columns, start=1):
            width = max([len(str(col))] + [len(str(v)) for v in df[col].dropna()]) + 2
            letter = get_column_letter(i)
            ws.column_dimensions[letter].width = min(width, 100)
            if col == "Retrieved":
                for cell in ws[letter][1:]:
                    cell.number_format = "yyyy-mm-dd"
            if col == "Notes":
                for cell in ws[letter][1:]:
                    cell.alignment = Alignment(wrap_text=True, vertical="top")
    wb.save(OUT)


def main() -> None:
    info = pd.read_excel(COUNTRIES_XLSX, sheet_name="Info")
    info_names = set(info["Country"])

    by_country_doc = fetch(URL_BY_COUNTRY)
    laureates_doc = fetch(URL_LAUREATES)
    today = date.today()

    by_country, count_notes = build_by_country(by_country_doc)
    entries = build_country_entries(by_country_doc)
    prizes = build_prize_list(laureates_doc)
    last_year = int(prizes.Year.max())
    recent = prizes[prizes.Year >= FIRST_YEAR].reset_index(drop=True)
    laureates, unmatched = attach_countries(recent, entries)

    by_category = (recent.groupby("Category").size().reindex(CATEGORIES, fill_value=0)
                   .rename("Count").rename_axis("Category").reset_index())

    for label, names in (("ByCountry", by_country.Country), ("Laureates", laureates.Country.dropna())):
        missing = sorted(set(names) - info_names)
        print(f"{label}: names not in countries.xlsx Info: {missing}")
    not_in_info = sorted(set(by_country.Country) | set(laureates.Country.dropna()) - info_names)
    not_in_info = [n for n in not_in_info if n not in info_names]

    multi = laureates.groupby(["Name", "Year", "Category"]).size()
    n_multi = int((multi > 1).sum())

    sources = pd.DataFrame([
        {"Sheet": "ByCountry", "URL": URL_BY_COUNTRY, "Retrieved": today,
         "Notes": "Summary table: laureate totals per country across all years (1901–present), as ranked on the page "
                  "by the countries the Nobel committee states. " + " ".join(count_notes)},
        {"Sheet": "Laureates", "URL": URL_LAUREATES, "Retrieved": today,
         "Notes": f"Name, Year, Category from the main table, years {FIRST_YEAR}–{last_year}; organizations included. "
                  "One row per laureate per prize."},
        {"Sheet": "Laureates", "URL": URL_BY_COUNTRY, "Retrieved": today,
         "Notes": "Country taken from the per-country sections of this page (matched on article link, year and category). "
                  "If Wikipedia lists a laureate under two or more countries, there is one row per country "
                  f"({n_multi} prizes affected), so rows ≠ prizes. Countries listed only as birthplace (marked * on the page) "
                  "are included because Wikipedia lists them. Country is left empty when the page lists no country "
                  f"({len(unmatched)} prizes, mostly organizations): {'; '.join(unmatched)}."},
        {"Sheet": "ByCategory", "URL": URL_LAUREATES, "Retrieved": today,
         "Notes": f"Period: {FIRST_YEAR}–{last_year} (same as Laureates). Counting method: number of laureates per "
                  "category, each person or organization counted once per prize from the main table, NOT once per country "
                  "(so it does not equal the row count of Laureates). A laureate winning twice is counted twice. "
                  "Economic Sciences = Sveriges Riksbank Prize in Economic Sciences in Memory of Alfred Nobel."},
        {"Sheet": "All", "URL": "../kg-a/countries.xlsx (Info sheet)", "Retrieved": today,
         "Notes": "Country names were aligned to the Info sheet (e.g. "
                  + ", ".join(f"{k} → {v}" for k, v in ALIASES.items())
                  + "). Historical entities are kept separate and labelled, never merged into a modern country: "
                  + ", ".join(sorted(set(HISTORICAL.values())))
                  + f". Names with no Info match: {', '.join(not_in_info)}."},
    ])

    sheets = {"ByCountry": by_country, "Laureates": laureates, "ByCategory": by_category, "Sources": sources}
    write_workbook(sheets)

    print(f"Saved {OUT}")
    for name, df in sheets.items():
        print(f"{name}: {len(df)} rows")
    show = by_country[by_country.Country.isin(["Israel", "United States"])]
    print(show.to_string(index=False))


if __name__ == "__main__":
    main()
