#!/usr/bin/env python3
"""Build data/officials.json (Congress + governors) and data/zip_index.json (ZIP -> districts).

Sources:
  - https://unitedstates.github.io/congress-legislators/ (current members + social media)
  - data/governors.json (curated list of the 50 governors)
  - Census 2020 ZCTA <-> 119th Congress district relationship file
Usage: python3 scripts/build_officials.py [--refresh]
"""
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
SOURCES = {
    "legislators-current.json": "https://unitedstates.github.io/congress-legislators/legislators-current.json",
    "legislators-social-media.json": "https://unitedstates.github.io/congress-legislators/legislators-social-media.json",
    "zcta_cd119.txt": "https://www2.census.gov/geo/docs/maps-data/data/rel2020/cd-sld/tab20_cd11920_zcta520_natl.txt",
}
FIPS = {
    "01": "AL", "02": "AK", "04": "AZ", "05": "AR", "06": "CA", "08": "CO", "09": "CT", "10": "DE",
    "11": "DC", "12": "FL", "13": "GA", "15": "HI", "16": "ID", "17": "IL", "18": "IN", "19": "IA",
    "20": "KS", "21": "KY", "22": "LA", "23": "ME", "24": "MD", "25": "MA", "26": "MI", "27": "MN",
    "28": "MS", "29": "MO", "30": "MT", "31": "NE", "32": "NV", "33": "NH", "34": "NJ", "35": "NM",
    "36": "NY", "37": "NC", "38": "ND", "39": "OH", "40": "OK", "41": "OR", "42": "PA", "44": "RI",
    "45": "SC", "46": "SD", "47": "TN", "48": "TX", "49": "UT", "50": "VT", "51": "VA", "53": "WA",
    "54": "WV", "55": "WI", "56": "WY", "60": "AS", "66": "GU", "69": "MP", "72": "PR", "78": "VI",
}


def download(refresh: bool) -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    for name, url in SOURCES.items():
        path = RAW / name
        if path.exists() and not refresh:
            continue
        print(f"downloading {url}")
        req = urllib.request.Request(url, headers={"User-Agent": "jacky-liang-tracker/1.0"})
        with urllib.request.urlopen(req, timeout=120) as r:
            path.write_bytes(r.read())


def build_congress() -> list:
    members = json.loads((RAW / "legislators-current.json").read_text())
    social = {s["id"]["bioguide"]: s["social"] for s in json.loads((RAW / "legislators-social-media.json").read_text())}
    out = []
    for m in members:
        t = m["terms"][-1]
        bid = m["id"]["bioguide"]
        name = m["name"].get("official_full") or f'{m["name"]["first"]} {m["name"]["last"]}'
        soc = social.get(bid, {})
        is_sen = t["type"] == "sen"
        out.append({
            "id": bid,
            "name": name,
            "last": m["name"]["last"],
            "office": "Senator" if is_sen else "Representative",
            "state": t["state"],
            "district": None if is_sen else t.get("district"),
            "party": t.get("party", ""),
            "x": soc.get("twitter"),
            "facebook": soc.get("facebook"),
            "instagram": soc.get("instagram"),
            "website": t.get("url"),
            "contact": t.get("contact_form") or (t.get("url") and t["url"].rstrip("/") + "/contact"),
            "phone": t.get("phone"),
            "photo": f"https://unitedstates.github.io/images/congress/225x275/{bid}.jpg",
        })
    return out


def build_governors() -> list:
    path = ROOT / "data" / "governors.json"
    if not path.exists():
        print("WARNING: data/governors.json missing; governors skipped", file=sys.stderr)
        return []
    out = []
    for g in json.loads(path.read_text()):
        out.append({
            "id": f"gov-{g['state']}",
            "name": g["name"],
            "last": g["name"].split()[-1],
            "office": "Governor",
            "state": g["state"],
            "district": None,
            "party": g.get("party", ""),
            "x": g.get("x_handle"),
            "facebook": None,
            "instagram": None,
            "website": g.get("website"),
            "contact": g.get("contact_url") or g.get("website"),
            "phone": g.get("phone"),
            "photo": None,
        })
    return out


def build_zip_index() -> dict:
    """ZIP (ZCTA) -> sorted list of 'ST-D' districts ('ST-0' = at-large / delegate)."""
    idx: dict = {}
    with open(RAW / "zcta_cd119.txt", encoding="utf-8-sig") as f:
        header = f.readline().strip().split("|")
        gi, zi = header.index("GEOID_CD119_20"), header.index("GEOID_ZCTA5_20")
        for line in f:
            p = line.rstrip("\n").split("|")
            geoid, zcta = p[gi], p[zi]
            if not zcta or not geoid:
                continue
            st = FIPS.get(geoid[:2])
            dist = geoid[2:]
            if not st or dist == "ZZ":
                continue
            d = 0 if dist in ("00", "98") else int(dist)
            idx.setdefault(zcta, set()).add(f"{st}-{d}")
    return {z: sorted(v) for z, v in sorted(idx.items())}


def main() -> None:
    download("--refresh" in sys.argv)
    officials = build_congress() + build_governors()
    (ROOT / "data" / "officials.json").write_text(json.dumps(officials, ensure_ascii=False, indent=1))
    zips = build_zip_index()
    (ROOT / "data" / "zip_index.json").write_text(json.dumps(zips, separators=(",", ":")))
    print(f"officials: {len(officials)}  zip codes: {len(zips)}")


if __name__ == "__main__":
    main()
