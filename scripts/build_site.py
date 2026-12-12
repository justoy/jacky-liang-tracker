#!/usr/bin/env python3
"""Validate data/statements.json and generate the static site data files.

Inputs : data/officials.json, data/statements.json, data/zip_index.json
Outputs: site/data.js (window.TRACKER_DATA), site/zip.js (window.ZIP_INDEX)
Usage  : python3 scripts/build_site.py
Exits non-zero if statements.json has invalid records.
"""
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLATFORMS = {"X", "Facebook", "Instagram", "Threads", "Bluesky", "Press release", "Floor speech",
             "Rally/vigil", "News interview", "Letter", "Video", "Other"}
DATE = re.compile(r"^2026-(11|12)-\d{2}$|^20(2[7-9])-\d{2}-\d{2}$")


def validate(statements: list, officials: dict) -> list:
    errors = []
    seen = set()
    for i, s in enumerate(statements):
        where = f"statements[{i}] ({s.get('official_id')})"
        if s.get("official_id") not in officials:
            errors.append(f"{where}: unknown official_id")
        if not str(s.get("url", "")).startswith("http"):
            errors.append(f"{where}: url must be http(s)")
        if s.get("source_url") and not str(s["source_url"]).startswith("http"):
            errors.append(f"{where}: bad source_url")
        if not DATE.match(str(s.get("date", ""))):
            errors.append(f"{where}: date must be YYYY-MM-DD on/after 2026-11-25")
        if s.get("platform") not in PLATFORMS:
            errors.append(f"{where}: platform must be one of {sorted(PLATFORMS)}")
        if s.get("confidence") not in ("high", "medium"):
            errors.append(f"{where}: confidence must be high|medium")
        key = (s.get("official_id"), s.get("url"))
        if key in seen:
            errors.append(f"{where}: duplicate url for same official")
        seen.add(key)
    return errors


def main() -> None:
    officials = json.loads((ROOT / "data" / "officials.json").read_text())
    by_id = {o["id"]: o for o in officials}
    statements = json.loads((ROOT / "data" / "statements.json").read_text())
    errors = validate(statements, by_id)
    if errors:
        print("Invalid data/statements.json:\n  " + "\n  ".join(errors), file=sys.stderr)
        sys.exit(1)
    grouped: dict = {}
    for s in sorted(statements, key=lambda s: s["date"]):
        grouped.setdefault(s["official_id"], []).append(
            {k: s.get(k) for k in ("date", "platform", "url", "source_url", "quote", "confidence", "notes")})
    meta_path = ROOT / "data" / "meta.json"
    meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
    payload = {
        "updated": meta.get("updated") or datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "officials": officials,
        "statements": grouped,
    }
    site = ROOT / "site"
    (site / "data.js").write_text("window.TRACKER_DATA = " + json.dumps(payload, ensure_ascii=False) + ";\n")
    zips = json.loads((ROOT / "data" / "zip_index.json").read_text())
    (site / "zip.js").write_text("window.ZIP_INDEX = " + json.dumps(zips, separators=(",", ":")) + ";\n")
    spoke = {o["office"]: 0 for o in officials}
    total = dict(spoke)
    for o in officials:
        total[o["office"]] += 1
        spoke[o["office"]] += o["id"] in grouped
    print("built site/data.js: " + ", ".join(f"{k} {spoke[k]}/{total[k]}" for k in total)
          + f"; {len(statements)} statements")


if __name__ == "__main__":
    main()
