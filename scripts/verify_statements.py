#!/usr/bin/env python3
"""Re-verify statement links: each must resolve and mention Liang (or the subway attack).

  - x.com/<user>/status/<id>   -> api.fxtwitter.com (public, no login)
  - bsky.app/profile/<h>/post/<rkey> -> public.api.bsky.app
  - anything else              -> curl the page
Usage: python3 scripts/verify_statements.py [path/to/statements.json]   (default data/statements.json)
Prints one line per statement: OK / WEAK (resolves, no keyword) / FAIL (unreachable or bot-blocked).
WEAK and FAIL lines need a manual check (e.g. web_fetch); official sites such as governor.ny.gov block scripts.
"""
import concurrent.futures as cf
import json
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
KEY = re.compile(r"liang|jacky|jie\s*cai|jiecai|梁杰财|梁傑財|梁", re.I)
CONTEXT = re.compile(r"subway|brooklyn|chef|anti-asian", re.I)


def curl(url: str) -> tuple[str, str]:
    p = subprocess.run(["curl", "-sL", "--compressed", "--max-time", "25", "-A", UA, "-w", "\n%{http_code}", url],
                       capture_output=True)
    body, _, code = p.stdout.decode("utf-8", "replace").rpartition("\n")
    return code.strip(), body


def text_for(url: str) -> tuple[str, str]:
    """Return (status_code, text) for a statement URL."""
    m = re.match(r"https?://(?:www\.)?(?:x|twitter)\.com/([^/]+)/status/(\d+)", url)
    if m:
        code, body = curl(f"https://api.fxtwitter.com/{m.group(1)}/status/{m.group(2)}")
        try:
            tw = json.loads(body)["tweet"]
            return code, f'@{tw["author"]["screen_name"]} {tw.get("created_at", "")} {tw.get("text", "")} {json.dumps(tw.get("quote") or {})}'
        except (ValueError, KeyError, TypeError):
            return code if code != "200" else "404", ""
    m = re.match(r"https?://bsky\.app/profile/([^/]+)/post/([^/?#]+)", url)
    if m:
        uri = f"at://{m.group(1)}/app.bsky.feed.post/{m.group(2)}"
        code, body = curl("https://public.api.bsky.app/xrpc/app.bsky.feed.getPostThread?depth=0&uri=" + urllib.parse.quote(uri, safe=""))
        try:
            post = json.loads(body)["thread"]["post"]
            return code, json.dumps(post["record"], ensure_ascii=False) + json.dumps(post.get("embed") or {}, ensure_ascii=False)
        except (ValueError, KeyError, TypeError):
            return code if code != "200" else "404", ""
    return curl(url)


def check(s: dict) -> tuple[str, dict, str]:
    for field in ("url", "source_url"):
        url = s.get(field)
        if not url:
            continue
        code, text = text_for(url)
        if code == "200" and KEY.search(text):
            return "OK", s, f"{field} mentions Liang"
        if code == "200" and CONTEXT.search(text):
            weak = f"{field} resolves; mentions subway/attack but not Liang by name"
            if field == "url":
                result = ("WEAK", s, weak)
                continue
            return "WEAK", s, weak
        if field == "url":
            result = ("FAIL" if code != "200" else "WEAK", s, f"url HTTP {code}" + ("" if code != "200" else ", no keyword"))
    return result


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "statements.json"
    statements = json.loads(path.read_text())
    counts = {"OK": 0, "WEAK": 0, "FAIL": 0}
    with cf.ThreadPoolExecutor(6) as ex:
        for status, s, why in ex.map(check, statements):
            counts[status] += 1
            print(f"{status:4} {s['official_id']:8} {s['name'][:26]:26} {s['date']} {s['platform'][:13]:13} {why} | {s['url']}")
    print("summary: " + ", ".join(f"{k} {v}" for k, v in counts.items()))


if __name__ == "__main__":
    main()
