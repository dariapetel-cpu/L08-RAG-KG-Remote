# /// script
# requires-python = ">=3.10"
# dependencies = ["pandas", "lxml", "openpyxl", "requests"]
# ///
"""Build countries.xlsx from English Wikipedia.

Run with:  uv run build_countries.py
"""
import io
import re
from datetime import date

import pandas as pd
import requests
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

HEADERS = {"User-Agent": "countries-xlsx-builder/1.0 (educational script; python-requests)"}
BASE = "https://en.wikipedia.org/wiki/"
URLS = {
    "Population": BASE + "List_of_countries_and_dependencies_by_population",
    "Area": BASE + "List_of_countries_and_dependencies_by_area",
    "Info": BASE + "List_of_national_capitals",
}
OUT = "countries.xlsx"

# Map source-specific spellings to the names used on the population page.
ALIASES = {
    "The Gambia": "Gambia",
    "Gambia, The": "Gambia",
    "Bahamas, The": "Bahamas",
    "Congo": "Republic of the Congo",
    "East Timor": "Timor-Leste",
    "United States Virgin Islands": "U.S. Virgin Islands",
    "Åland Islands": "Åland",
}
# Rows that are aggregates rather than countries/territories.
DROP = {"World", "Earth", "European Union", ""}


def strip_notes(s) -> str:
    """Remove [footnote] markers and extra whitespace."""
    if pd.isna(s):
        return ""
    return re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", "", str(s))).strip()


def clean_name(s) -> str:
    """Normalize a country name: drop footnotes and a trailing '(UK)'-style qualifier."""
    name = strip_notes(s)
    name = re.sub(r"\s*\([^()]*\)$", "", name).strip()
    return ALIASES.get(name, name)


def fetch_tables(url: str) -> list[pd.DataFrame]:
    r = requests.get(url, headers=HEADERS, timeout=60)
    r.raise_for_status()
    return pd.read_html(io.StringIO(r.text))


def find_table(tables, column: str) -> pd.DataFrame:
    for t in tables:
        if column in t.columns:
            return t
    raise ValueError(f"No table with column {column!r}")


def iso_date(s) -> str | None:
    """Convert '1 Jul 2026' / 'Dec 2026' / '2025' to ISO text at the precision the source gives.

    Year- or month-only dates are not padded to a full day, so no precision is invented.
    """
    text = strip_notes(s)
    for fmt, out in (("%d %b %Y", "%Y-%m-%d"), ("%d %B %Y", "%Y-%m-%d"),
                     ("%b %Y", "%Y-%m"), ("%B %Y", "%Y-%m"), ("%Y", "%Y")):
        try:
            return pd.to_datetime(text, format=fmt).strftime(out)
        except (ValueError, TypeError):
            pass
    return None


def build_population() -> pd.DataFrame:
    t = find_table(fetch_tables(URLS["Population"]), "Location")
    df = pd.DataFrame({
        "Country": t["Location"].map(clean_name),
        "Population": pd.to_numeric(t["Population"], errors="coerce").round().astype("Int64"),
        # Unparseable dates are left empty, never guessed.
        "Date": t["Date"].map(iso_date),
    })
    return df[~df["Country"].isin(DROP)].reset_index(drop=True)


def parse_km2(s):
    """'17,098,246 (6,601,667)' -> 17098246.0; anything unparseable -> None."""
    m = re.match(r"^\s*([\d,]+(?:\.\d+)?)", strip_notes(s))
    return float(m.group(1).replace(",", "")) if m else None


def build_area() -> pd.DataFrame:
    t = find_table(fetch_tables(URLS["Area"]), "Country / dependency")
    raw = t["Country / dependency"].map(strip_notes)
    # Skip partial-territory rows such as "France (metropolitan)" that would collide with the country.
    keep = ~raw.str.contains(r"\((?:metropolitan|mainland)\)$", case=False)
    df = pd.DataFrame({
        "Country": raw[keep].map(clean_name),
        "Area_km2": t.loc[keep, "Total in km2 (mi2)"].map(parse_km2),
    })
    return df[~df["Country"].isin(DROP)].reset_index(drop=True)


def clean_capital(s) -> str | None:
    text = strip_notes(s)
    if re.search(r"\(former", text, re.I):  # a former capital is not a current capital
        return None
    return re.sub(r"\s*\([^()]*\)", "", text).strip() or None


def build_info() -> pd.DataFrame:
    t = find_table(fetch_tables(URLS["Info"]), "Country/Territory")
    df = pd.DataFrame({
        "Country": t["Country/Territory"].map(clean_name),
        "Continent": t["Continent"].map(strip_notes),
        "Capital": t["City/Town"].map(clean_capital),
    })
    df = df[~df["Country"].isin(DROP)]

    def join(values):
        seen = list(dict.fromkeys(v for v in values if isinstance(v, str) and v))
        return "; ".join(seen) if seen else None

    out = df.groupby("Country", sort=True).agg(Continent=("Continent", join), Capital=("Capital", join))
    return out.reset_index()


def write_workbook(sheets: dict[str, pd.DataFrame], table_names: dict[str, str]) -> None:
    with pd.ExcelWriter(OUT, engine="openpyxl") as xw:
        for name, df in sheets.items():
            df.to_excel(xw, sheet_name=name, index=False)

    wb = load_workbook(OUT)
    for name, df in sheets.items():
        ws = wb[name]
        ref = f"A1:{get_column_letter(ws.max_column)}{max(ws.max_row, 2)}"
        table = Table(displayName=table_names[name], ref=ref)
        table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
        ws.add_table(table)
        ws.freeze_panes = "A2"
        for i, col in enumerate(df.columns, start=1):
            width = max([len(str(col))] + [len(str(v)) for v in df[col].dropna()]) + 2
            ws.column_dimensions[get_column_letter(i)].width = min(width, 80)
            fmt = {"Population": "#,##0", "Area_km2": "#,##0.##", "Retrieved": "yyyy-mm-dd"}.get(col)
            if fmt:
                for cell in ws[get_column_letter(i)][1:]:
                    cell.number_format = fmt
    wb.save(OUT)


def main() -> None:
    sheets = {
        "Population": build_population(),
        "Area": build_area(),
        "Info": build_info(),
    }
    for name, df in sheets.items():
        dupes = df["Country"][df["Country"].duplicated()].tolist()
        if dupes:
            raise SystemExit(f"Duplicate countries in {name}: {dupes}")

    today = date.today()
    sheets["Sources"] = pd.DataFrame(
        {"Sheet": list(URLS), "URL": list(URLS.values()), "Retrieved": [today] * len(URLS)}
    )

    write_workbook(sheets, {s: f"tbl{s}" for s in sheets})
    print(f"Saved {OUT}")
    for name, df in sheets.items():
        print(f"{name}: {len(df)} rows")


if __name__ == "__main__":
    main()
