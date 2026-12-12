#!/usr/bin/env python3
"""Search officials' X posts about Jacky Liang with the official X API (pay-per-use, app-only Bearer token).

Token: ~/.config/jacky/x_bearer (chmod 600) or env X_BEARER_TOKEN. Never commit it.
Covers each official's roster handle plus extra handles in data/extra_x_handles.json.
Batches ~20 accounts per query:  (<keywords>) (from:a OR from:b ...) -is:retweet
Uses full-archive search (/2/tweets/search/all) since the case began; falls back to recent search (7 days)
if the account lacks full-archive access. Cost is per post returned, so queries with no matches are ~free.

Output: data/x_api_candidates.json (leads; verify before adding to statements.json).
Usage: python3 scripts/search_x_api.py [--all] [--only ID1,ID2] [--since 2026-11-25] [--dry-run]
  default: officials with no recorded statement; --all also re-checks officials who already have one.
"""
import argparse
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKEN_FILE = Path.home() / ".config" / "jacky" / "x_bearer"
KEYWORDS = '("Jacky Liang" OR "Jie Cai" OR "Liang Jie Cai" OR "Liang Jiecai" OR 梁杰财 OR 梁傑財 OR JusticeForJacky)'
MAX_QUERY = 1024
ENDPOINTS = ["https://api.x.com/2/tweets/search/all", "https://api.x.com/2/tweets/search/recent"]


def token() -> str:
    t = os.environ.get("X_BEARER_TOKEN") or (TOKEN_FILE.read_text().strip() if TOKEN_FILE.exists() else "")
    if not t:
        raise SystemExit(f"No X bearer token: set X_BEARER_TOKEN or create {TOKEN_FILE}")
    return t


def batches(handles: list[str]) -> list[str]:
    out, cur = [], []
    for h in handles:
        trial = cur + [h]
        q = f"{KEYWORDS} (" + " OR ".join(f"from:{x}" for x in trial) + ") -is:retweet"
        if len(q) > MAX_QUERY and cur:
            out.append(cur)
            cur = [h]
        else:
            cur = trial
    if cur:
        out.append(cur)
    return [f"{KEYWORDS} (" + " OR ".join(f"from:{x}" for x in b) + ") -is:retweet" for b in out]


def call(url: str, params: dict, tok: str) -> tuple[int, dict, dict]:
    req = urllib.request.Request(url + "?" + urllib.parse.urlencode(params),
                                 headers={"Authorization": f"Bearer {tok}", "User-Agent": "jacky-liang-tracker"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, dict(r.headers), json.loads(r.read())
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        try:
            return e.code, dict(e.headers), json.loads(body)
        except ValueError:
            return e.code, dict(e.headers), {"raw": body[:500]}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--only")
    ap.add_argument("--since", default="2026-11-25")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", default=str(ROOT / "data" / "x_api_candidates.json"))
    args = ap.parse_args()
    officials = json.loads((ROOT / "data" / "officials.json").read_text())
    extra_path = ROOT / "data" / "extra_x_handles.json"  # curated personal/campaign/missing handles: {id: [handles]}
    extra = json.loads(extra_path.read_text()) if extra_path.exists() else {}
    statements = json.loads((ROOT / "data" / "statements.json").read_text())
    have = {s["official_id"] for s in statements}
    known = {s["url"].rstrip("/").split("/")[-1] for s in statements if "/status/" in s["url"]}
    if args.only:
        keep = set(args.only.split(","))
        officials = [o for o in officials if o["id"] in keep]
    elif not args.all:
        officials = [o for o in officials if o["id"] not in have]
    by_handle = {}
    for o in officials:
        for h in ([o["x"]] if o.get("x") else []) + extra.get(o["id"], []):
            by_handle[h.lower()] = o
    queries = batches(sorted(by_handle))
    print(f"{len(by_handle)} accounts -> {len(queries)} queries", flush=True)
    if args.dry_run:
        print(queries[0])
        return
    tok = token()
    endpoint = ENDPOINTS[0]
    start = f"{args.since}T00:00:00Z"
    out = {"run_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "endpoint": None,
           "queries": len(queries), "posts_returned": 0, "candidates": []}
    for i, q in enumerate(queries, 1):
        params = {"query": q, "max_results": 100, "start_time": start,
                  "tweet.fields": "created_at,author_id,lang", "expansions": "author_id", "user.fields": "username,name"}
        next_token = None
        while True:
            if next_token:
                params["next_token"] = next_token
            status, headers, data = call(endpoint, params, tok)
            if status == 403 and endpoint == ENDPOINTS[0]:
                print("full-archive search not available for this app; falling back to recent search (last 7 days)", flush=True)
                endpoint = ENDPOINTS[1]
                params["max_results"] = 100
                continue
            if status == 429:
                reset = int(headers.get("x-rate-limit-reset", time.time() + 60))
                time.sleep(max(5, reset - time.time() + 2))
                continue
            if status != 200:
                raise SystemExit(f"X API error {status}: {json.dumps(data)[:600]}")
            users = {u["id"]: u for u in data.get("includes", {}).get("users", [])}
            for tw in data.get("data", []):
                u = users.get(tw["author_id"], {})
                o = by_handle.get(u.get("username", "").lower())
                out["candidates"].append({
                    "official_id": o["id"] if o else None, "name": o["name"] if o else u.get("name"),
                    "handle": u.get("username"), "url": f"https://x.com/{u.get('username')}/status/{tw['id']}",
                    "created_at": tw.get("created_at"), "text": tw.get("text", ""),
                    "already_recorded": tw["id"] in known})
            out["posts_returned"] += data.get("meta", {}).get("result_count", 0)
            next_token = data.get("meta", {}).get("next_token")
            time.sleep(1.2)  # full-archive: 1 request / second
            if not next_token:
                break
        out["endpoint"] = endpoint
        print(f"[{i}/{len(queries)}] total posts so far: {out['posts_returned']}", flush=True)
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=1))
    new = [c for c in out["candidates"] if not c["already_recorded"]]
    print(f"done: {out['posts_returned']} posts returned (~${out['posts_returned'] * 0.005:.2f}), "
          f"{len(new)} not yet recorded, from {len({c['handle'] for c in new})} accounts")


if __name__ == "__main__":
    main()
