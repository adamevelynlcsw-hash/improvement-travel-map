"""Build the Excel template (blank) and a sample workbook (fake data).

Usage: python3 tools/make_template.py <out_dir>
"""
import random
import sys
from datetime import date, timedelta
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo

sys.path.insert(0, str(Path(__file__).parent))
from places import VA_SITES, all_cities  # noqa: E402

RED = "9E1B23"
HEADER = Font(bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor=RED)
ROWS = 300  # rows covered by dropdowns


def header(ws, cols, widths):
    ws.append(cols)
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = w
        c = ws.cell(1, i)
        c.font, c.fill = HEADER, FILL
    ws.freeze_panes = "A2"


def add_table(ws, name, ncols, nrows):
    last = ws.cell(1, ncols).column_letter
    t = Table(displayName=name, ref=f"A1:{last}{max(nrows, 2)}")
    t.tableStyleInfo = TableStyleInfo(name="TableStyleLight9", showRowStripes=True)
    ws.add_table(t)


def build(people, trips, path, sites=None, cities=None):
    sites = sites if sites is not None else VA_SITES
    cities = cities if cities is not None else all_cities()
    wb = Workbook()

    # --- Start Here -------------------------------------------------------
    ws = wb.active
    ws.title = "Start Here"
    ws.column_dimensions["A"].width = 110
    lines = [
        ("Where in the World Is the Improvement Team? (CY2026 travel data)", True),
        ("", False),
        ("1. People tab: one row per team member. Pick their Home City from the dropdown.", False),
        ("2. Trips tab: one row per site visit. Pick the Person and VA Site, and type the FIRST day of the visit.", False),
        ("   Two people on the same visit = two rows. Only 2026 dates are shown on the map.", False),
        ("3. Missing a city or site? Add a row to the Cities or Sites tab. Lat/Lon and Icon are optional:", False),
        ("   leave them blank and they will be filled in when you upload the file.", False),
        ("   Optional: Display Name (People tab) is what the public map shows. Blank = first name.", False),
        ("4. Don't rename the tabs or the column headers. Extra columns are ignored.", False),
        ("5. Save as .xlsx and upload it to the Miles Map project. The newest upload replaces the old data.", False),
        ("", False),
        ("Miles are great-circle (straight-line flight) distance, home city to site, times 2 for the round trip.", False),
        ("Streak = most consecutive calendar weeks (Mon-Sun) in which the person started a trip.", False),
    ]
    for text, bold in lines:
        ws.append([text])
        ws.cell(ws.max_row, 1).font = Font(bold=bold, size=14 if bold else 11)
        ws.cell(ws.max_row, 1).alignment = Alignment(wrap_text=True)

    # --- People -----------------------------------------------------------
    ws = wb.create_sheet("People")
    header(ws, ["Name", "Home City", "Display Name"], [28, 28, 18])
    for p in people:
        ws.append(list(p) + [""] * (3 - len(p)))
    add_table(ws, "tblPeople", 3, len(people) + 1)

    # --- Trips ------------------------------------------------------------
    ws = wb.create_sheet("Trips")
    header(ws, ["Person", "VA Site", "First Day", "Notes"], [28, 34, 14, 40])
    for t in trips:
        ws.append(list(t))
    for r in range(2, ROWS + 2):
        ws.cell(r, 3).number_format = "mm/dd/yyyy"
    add_table(ws, "tblTrips", 4, len(trips) + 1)

    # --- Sites ------------------------------------------------------------
    ws = wb.create_sheet("Sites")
    header(ws, ["Site", "City", "State", "Lat", "Lon", "Icon"], [34, 18, 7, 9, 10, 7])
    for s in sites:
        ws.append(list(s))
    add_table(ws, "tblSites", 6, len(sites) + 1)

    # --- Cities -----------------------------------------------------------
    ws = wb.create_sheet("Cities")
    header(ws, ["City", "Lat", "Lon", "Icon"], [24, 9, 10, 7])
    for c in cities:
        ws.append(list(c))
    add_table(ws, "tblCities", 4, len(cities) + 1)

    # --- Dropdowns (warning style, so new entries are still allowed) ------
    def dv(ws_, formula, col, msg):
        v = DataValidation(type="list", formula1=formula, allow_blank=True,
                           errorStyle="warning", showErrorMessage=True,
                           error=msg, errorTitle="Not in list")
        v.add(f"{col}2:{col}{ROWS + 1}")
        ws_.add_data_validation(v)

    dv(wb["People"], "=Cities!$A$2:$A$400", "B",
       "This city isn't on the Cities tab. Click Yes to keep it, and add it to Cities if you can.")
    dv(wb["Trips"], "=People!$A$2:$A$400", "A",
       "This person isn't on the People tab yet.")
    dv(wb["Trips"], "=Sites!$A$2:$A$400", "B",
       "This site isn't on the Sites tab. Click Yes to keep it, and add it to Sites if you can.")
    d = DataValidation(type="date", operator="between", formula1="DATE(2026,1,1)",
                       formula2="DATE(2026,12,31)", errorStyle="warning",
                       showErrorMessage=True, errorTitle="Outside CY2026",
                       error="The map only shows trips that start in 2026.")
    d.add(f"C2:C{ROWS + 1}")
    wb["Trips"].add_data_validation(d)

    wb.active = 1
    wb.save(path)


def sample():
    """Generic, made-up team and trips for the preview."""
    people = [
        ("Alex Rivera", "Orlando, FL"),
        ("Jordan Lee", "Tampa, FL"),
        ("Sam Patel", "Decatur, GA"),
        ("Casey Morgan", "Nashville, TN"),
        ("Riley Brooks", "Aurora, CO"),
        ("Taylor Kim", "Durham, NC"),
    ]
    rng = random.Random(2026)
    sites = [s[0] for s in VA_SITES if s[3] < 50]  # lower 48 + HI excluded below
    sites = [s for s in sites if "Honolulu" not in s]
    favorites = ["Bay Pines VAHCS", "Miami VAMC", "Birmingham VAMC", "Durham VAMC",
                 "Houston VAMC", "Phoenix VAMC"]
    trips = []
    for name, _ in people:
        n = rng.randint(5, 9)
        d = date(2026, 1, 5) + timedelta(days=rng.randint(0, 30))
        for _ in range(n):
            site = rng.choice(favorites) if rng.random() < 0.45 else rng.choice(sites)
            trips.append((name, site, d, ""))
            d += timedelta(weeks=rng.choice([1, 1, 2, 3, 5, 6]))
            if d.year > 2026:
                break
    # one guaranteed repeat trip to show the offset arcs, and a long streak
    trips += [("Alex Rivera", "Houston VAMC", date(2026, 3, 2), "Sample repeat"),
              ("Alex Rivera", "Houston VAMC", date(2026, 3, 9), "Sample repeat"),
              ("Alex Rivera", "Houston VAMC", date(2026, 3, 16), "Sample repeat")]
    trips.sort(key=lambda t: t[2])
    return people, trips


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    out.mkdir(parents=True, exist_ok=True)
    build([], [], out / "Improvement_Team_Travel_Template.xlsx")
    p, t = sample()
    build(p, t, out / "Sample_Travel_Data.xlsx")
    print("ok", len(t), "sample trips")
