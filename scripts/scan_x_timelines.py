#!/usr/bin/env python3
"""Scan officials' recent X posts (public syndication timeline, no login) for mentions of Jacky Liang.

X allows ~30 timeline requests per 15 minutes per IP (headers x-rate-limit-*). This script paces
itself from those headers and sleeps until the window resets, so a full pass over ~570 accounts
takes ~5 hours — run it overnight (launchd job, see SKILL.md). Each timeline holds only the
account's most recent ~20 posts, so a daily pass catches new posts, not old backlog.

Output: data/x_candidates.json (leads to verify; never edits statements.json).
Usage: python3 scripts/scan_x_timelines.py [--only ID1,ID2] [--limit N] [--all]
  default: only officials with no recorded statement; --all scans everyone.
"""
import argparse
import html
import json
import re
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
URL = "https://syndication.twitter.com/srv/timeline-profile/screen-name/{}"
STRONG = re.compile(r"jacky\s+liang|jie[\s-]*cai|liang\s+jie|jiecai|梁杰财|梁傑財|#justiceforjacky", re.I)
WEAK = re.compile(r"subway (?:attack|killing|beating|murder)|brooklyn subway|fort hamilton|chinese (?:immigrant )?chef", re.I)
NEXT_DATA = re.compile(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', re.S)
MAX_SLEEP = 16 * 60


def fetch(handle: str) -> tuple[int, dict, str]:
    p = subprocess.run(["curl", "-s", "-D", "-", "--max-time", "30", "-A", UA, URL.format(handle)],
                       capture_output=True)
    raw = p.stdout.decode("utf-8", "replace")
    head, _, body = raw.partition("\r\n\r\n")
    lines = head.split("\r\n")
    status = int(lines[0].split()[1]) if lines and lines[0].startswith("HTTP") else 0
    headers = {}
    for line in lines[1:]:
        k, _, v = line.partition(":")
        headers[k.strip().lower()] = v.strip()
    return status, headers, body


def pace(headers: dict, status: int) -> None:
    """Sleep so we never exceed the window; on 429 or exhausted quota wait for reset."""
    try:
        remaining = int(headers.get("x-rate-limit-remaining", "1"))
        reset = int(headers.get("x-rate-limit-reset", "0"))
    except ValueError:
        remaining, reset = 1, 0
    wait_reset = max(0, reset - time.time()) + 3 if reset else 60
    if status == 429 or remaining <= 0:
        time.sleep(min(wait_reset, MAX_SLEEP))
    elif reset:
        time.sleep(min(wait_reset / (remaining + 1), 60))  # spread remaining quota over the window


def tweets_from(body: str) -> list:
    m = NEXT_DATA.search(body)
    if not m:
        return []
    data = json.loads(m.group(1))
    entries = data.get("props", {}).get("pageProps", {}).get("timeline", {}).get("entries", [])
    out = []
    for e in entries:
        tw = (e.get("content") or {}).get("tweet")
        if not tw:
            continue
        text = tw.get("full_text") or tw.get("text") or ""
        quoted = (tw.get("quoted_status") or {}).get("full_text") or ""
        out.append({"id": tw.get("id_str"), "created_at": tw.get("created_at"),
                    "author": (tw.get("user") or {}).get("screen_name"),
                    "text": html.unescape(text), "quoted": html.unescape(quoted)})
    return out


def oldest(tweets: list) -> str | None:
    dates = []
    for t in tweets:
        try:
            dates.append(datetime.strptime(t["created_at"], "%a %b %d %H:%M:%S %z %Y"))
        except (TypeError, ValueError):
            pass
    return min(dates).date().isoformat() if dates else None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--out", default=str(ROOT / "data" / "x_candidates.json"))
    args = ap.parse_args()
    officials = [o for o in json.loads((ROOT / "data" / "officials.json").read_text()) if o.get("x")]
    statements = json.loads((ROOT / "data" / "statements.json").read_text())
    have = {s["official_id"] for s in statements}
    known = {s["url"].split("?")[0].rstrip("/").split("/")[-1] for s in statements if "/status/" in s["url"]}
    if args.only:
        keep = set(args.only.split(","))
        officials = [o for o in officials if o["id"] in keep]
    elif not args.all:
        officials = [o for o in officials if o["id"] not in have]
    officials.sort(key=lambda o: (o["state"] not in ("NY", "NJ", "CA"), o["state"], o["name"]))
    if args.limit:
        officials = officials[: args.limit]
    out = {"started_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "scanned": 0,
           "empty_or_failed": [], "candidates": []}
    out_path = Path(args.out)
    for i, o in enumerate(officials, 1):
        for attempt in range(3):
            status, headers, body = fetch(o["x"])
            pace(headers, status)
            if status != 429:
                break
        tweets = tweets_from(body) if status == 200 else []
        out["scanned"] += 1
        out.setdefault("coverage", {})[o["x"]] = {
            "n": len(tweets), "oldest": oldest(tweets)}
        if not tweets:
            out["empty_or_failed"].append({"id": o["id"], "handle": o["x"], "http": status})
        for tw in tweets:
            blob = f'{tw["text"]} {tw["quoted"]}'
            level = "strong" if STRONG.search(blob) else ("weak" if WEAK.search(blob) else None)
            if not level:
                continue
            out["candidates"].append({
                "official_id": o["id"], "name": o["name"], "handle": o["x"], "level": level,
                "url": f'https://x.com/{tw["author"] or o["x"]}/status/{tw["id"]}', "created_at": tw["created_at"],
                "author": tw["author"], "text": tw["text"][:600], "quoted": tw["quoted"][:300],
                "already_recorded": tw["id"] in known})
        if i % 10 == 0 or i == len(officials):
            out["updated_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
            out_path.write_text(json.dumps(out, ensure_ascii=False, indent=1))
            print(f"  {i}/{len(officials)} scanned, {len(out['candidates'])} hits", flush=True)
    new = sum(1 for c in out["candidates"] if c["level"] == "strong" and not c["already_recorded"])
    print(f"done: {out['scanned']} accounts, {new} new strong hits, {len(out['empty_or_failed'])} empty/failed")


if __name__ == "__main__":
    main()
