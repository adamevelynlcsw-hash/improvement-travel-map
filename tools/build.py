"""Turn the filled Excel workbook into one self-contained index.html.

Usage: python3 tools/build.py <workbook.xlsx> <out.html>
Exits non-zero and lists problems if a person, city or site can't be placed.
"""
import json
import sys
from datetime import date, datetime
from pathlib import Path

from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).resolve().parent))
from places import FILL  # noqa: E402


def display_name(raw):
    """'Last, First M., CRED' -> 'First Last'. Anything else is left as typed."""
    parts = [x.strip() for x in raw.split(",")]
    if len(parts) < 2 or not parts[1]:
        return raw
    last = parts[0].split("(")[0].strip()
    first = parts[1].split("(")[0].split()[0]
    return f"{first} {last}"


def fill(p, key):
    f = FILL.get(key)
    if f:
        if not isinstance(p.get("lat"), (int, float)):
            p["lat"], p["lon"] = f[0], f[1]
        if p.get("icon") in (None, "", "📍", "🏥"):
            p["icon"] = f[2]
    return p

ROOT = Path(__file__).resolve().parent.parent


def rows(ws):
    it = ws.iter_rows(values_only=True)
    head = [str(h).strip() if h is not None else "" for h in next(it)]
    for r in it:
        if r is None or all(v is None or str(v).strip() == "" for v in r):
            continue
        yield {h: v for h, v in zip(head, r) if h}


def clean(v):
    return str(v).strip() if v is not None else ""


def main(src, out):
    wb = load_workbook(src, data_only=True)
    problems, warnings = [], []

    cities = {}
    for r in rows(wb["Cities"]):
        name = clean(r.get("City"))
        if name:
            cities[name.lower()] = fill({"name": name, "lat": r.get("Lat"), "lon": r.get("Lon"),
                                         "icon": clean(r.get("Icon")) or "📍"}, name)
    sites = {}
    for r in rows(wb["Sites"]):
        name = clean(r.get("Site"))
        if name:
            city = ", ".join(x for x in (clean(r.get("City")), clean(r.get("State"))) if x)
            sites[name.lower()] = fill({"name": name, "city": city, "lat": r.get("Lat"), "lon": r.get("Lon"),
                                        "icon": clean(r.get("Icon")) or "🏥"}, city)

    def placed(p, what):
        if not isinstance(p.get("lat"), (int, float)) or not isinstance(p.get("lon"), (int, float)):
            problems.append(f"{what} '{p['name']}' has no Lat/Lon")
            return False
        return True

    people = []
    for r in rows(wb["People"]):
        name, home = clean(r.get("Name")), clean(r.get("Home City"))
        if not name:
            continue
        disp = clean(r.get("Display Name")) or display_name(name)
        if not home:
            warnings.append(f"{disp} has no Home City: trips are counted, but no miles or map lines")
            people.append({"name": disp, "raw": name, "home": None})
            continue
        c = cities.get(home.lower()) or (fill({"name": home, "icon": "📍"}, home) if home in FILL else None)
        if not c:
            problems.append(f"Home city '{home}' for {name} is not on the Cities tab")
            continue
        if placed(c, "City"):
            people.append({"name": disp, "raw": name, "home": c})
    names = {p["raw"]: p["name"] for p in people}

    trips = []
    for i, r in enumerate(rows(wb["Trips"]), start=2):
        person, site, d = clean(r.get("Person")), clean(r.get("VA Site")), r.get("First Day")
        if isinstance(d, datetime):
            d = d.date()
        if isinstance(d, str):
            try:
                d = datetime.strptime(d.strip(), "%m/%d/%Y").date()
            except ValueError:
                d = None
        if not person and not site:
            continue
        if person not in names:
            problems.append(f"Trips row {i}: person '{person}' is not on the People tab")
            continue
        s = sites.get(site.lower())
        if not s:
            problems.append(f"Trips row {i}: site '{site}' is not on the Sites tab")
            continue
        if not isinstance(d, date):
            problems.append(f"Trips row {i}: First Day is missing or not a date")
            continue
        if d.year != 2026:
            warnings.append(f"Trips row {i}: {d} is outside 2026 and was skipped")
            continue
        if placed(s, "Site"):
            trips.append({"person": names[person], "site": s, "date": d.isoformat()})

    for w in warnings:
        print("WARN", w)
    if problems:
        for p in sorted(set(problems)):
            print("FIX ", p)
        sys.exit(1)

    # Public page: first names only. Add a last initial only when two people share a first name.
    custom = {clean(r.get("Name")) for r in rows(wb["People"]) if clean(r.get("Display Name"))}
    firsts = [p["name"] if p["raw"] in custom else p["name"].split()[0] for p in people]
    short = {}
    for p, f in zip(people, firsts):
        last = p["name"].split()[-1] if len(p["name"].split()) > 1 else ""
        short[p["name"]] = f if p["raw"] in custom or firsts.count(f) == 1 or not last else f"{f} {last[:1]}."
    for p in people:
        p["name"] = short[p["name"]]
        p.pop("raw", None)
    for t in trips:
        t["person"] = short[t["person"]]

    data = {"people": people, "trips": trips, "source": Path(src).name,
            "built": date.today().strftime("%b %d, %Y")}
    page = (ROOT / "tools" / "page.html").read_text()
    v = ROOT / "vendor"
    page = (page.replace("/*D3*/", (v / "d3.min.js").read_text())
                .replace("/*TOPOJSON*/", (v / "topojson-client.min.js").read_text())
                .replace("/*US_ATLAS*/", (v / "states-10m.json").read_text())
                .replace("/*DATA*/", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")))
    Path(out).write_text(page)
    print(f"ok: {len(people)} people, {len(trips)} trips -> {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
