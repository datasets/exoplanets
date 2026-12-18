"""Build confirmed exoplanets from the NASA Exoplanet Archive (Planetary Systems Composite table).

Queries the archive's TAP service (no key) and writes:
  data/planets.csv          one row per confirmed planet
  data/discoveries.csv      planets discovered per year by method

Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import sys
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
# archive column -> our column
COLS = {
    "pl_name": "planet", "hostname": "host_star", "sy_snum": "stars_in_system", "sy_pnum": "planets_in_system",
    "disc_year": "discovery_year", "discoverymethod": "discovery_method", "disc_facility": "discovery_facility",
    "pl_orbper": "orbital_period_days", "pl_orbsmax": "orbit_semi_major_axis_au", "pl_rade": "radius_earths",
    "pl_bmasse": "mass_earths", "pl_eqt": "equilibrium_temperature_k", "st_spectype": "star_spectral_type",
    "st_teff": "star_temperature_k", "st_rad": "star_radius_suns", "st_mass": "star_mass_suns",
    "sy_dist": "distance_parsecs", "ra": "ra_degrees", "dec": "dec_degrees",
}


def clean(v):
    v = v.strip()
    if v and any(c.isdigit() for c in v) and v.replace(".", "", 1).replace("-", "", 1).replace("e", "", 1).replace("+", "", 1).isdigit():
        f = float(v)
        return str(int(f)) if f.is_integer() and "." not in v else f"{f:.6g}"
    return v


def main():
    q = "select " + ",".join(COLS) + " from pscomppars"
    url = TAP + "?" + urllib.parse.urlencode({"query": q, "format": "csv"})
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=300) as r:
        text = r.read().decode("utf-8")
    rows = list(csv.DictReader(io.StringIO(text)))
    if len(rows) < 6000 or set(rows[0]) != set(COLS):
        sys.exit(f"unexpected response: {len(rows)} rows, columns {list(rows[0])[:5] if rows else None}")
    rows.sort(key=lambda r: (int(r["disc_year"]), r["pl_name"]))
    names = [r["pl_name"] for r in rows]
    assert len(set(names)) == len(names), "duplicate planet names"
    with open(ROOT / "data" / "planets.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(list(COLS.values()))
        for r in rows:
            w.writerow([clean(r[c]) if c not in ("pl_name", "hostname", "discoverymethod", "disc_facility", "st_spectype") else r[c] for c in COLS])
    counts = Counter((int(r["disc_year"]), r["discoverymethod"]) for r in rows)
    with open(ROOT / "data" / "discoveries.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "discovery_method", "planets"])
        for (y, m), n in sorted(counts.items()):
            w.writerow([y, m, n])
    print(f"{len(rows)} planets, {min(c[0] for c in counts)}-{max(c[0] for c in counts)}")


if __name__ == "__main__":
    main()
