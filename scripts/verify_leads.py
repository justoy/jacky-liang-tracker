#!/usr/bin/env python3
"""Resolve + verify search-engine leads (e.g. Google results exported from the browser) for statements.

Input JSON: [{"id": "<official_id>", "items": [{"href": "...", "title": "...", "snippet": "..."}]}]
For each item: follow redirects (google.com/goto, /url) to the real URL, then
  - X post        -> text/author/date via api.fxtwitter.com
  - Facebook/Instagram/Threads -> og:title (page owner) + og:description (text)
  - other pages   -> kept only if the page text mentions Liang and the official's last name
Output JSON (stdout or --out): candidates with a "check" verdict. Nothing is written to statements.json —
a human/agent must still confirm owner, date and relevance before adding.
Usage: python3 scripts/verify_leads.py leads.json [--out candidates.json]
"""
import html
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
LIANG = re.compile(r"liang|jie\s*cai|jiecai|梁杰财|梁傑財", re.I)
STRONG = re.compile(r"jacky\s+liang|jie\s*cai\s+liang|liang\s+jie\s*cai|liang\s+jiecai|梁杰财|梁傑財", re.I)
SOCIAL = re.compile(r"https?://(?:www\.|m\.)?(x\.com|twitter\.com|facebook\.com|instagram\.com|threads\.(?:net|com)|bsky\.app)/", re.I)


def curl(url: str, follow: bool = True) -> tuple[str, str, str]:
    args = ["curl", "-s", "--compressed", "--max-time", "25", "-A", UA, "-o", "-", "-w", "\n%{http_code} %{url_effective} %{redirect_url}"]
    if follow:
        args.insert(1, "-L")
    p = subprocess.run(args + [url], capture_output=True)
    body, _, tail = p.stdout.decode("utf-8", "replace").rpartition("\n")
    parts = tail.split(" ")
    return parts[0], (parts[2] if not follow and len(parts) > 2 and parts[2] else parts[1] if len(parts) > 1 else url), body


def resolve(url: str) -> str:
    if "google." in url and ("/goto" in url or "/url" in url):
        _, target, _ = curl(url, follow=False)
        return target or url
    return url


def meta(body: str, prop: str) -> str:
    m = re.search(r'<meta[^>]+(?:property|name)="' + re.escape(prop) + r'"[^>]+content="([^"]*)"', body)
    return html.unescape(m.group(1)) if m else ""


def check(item: dict, official: dict) -> dict:
    url = resolve(item["href"])
    out = {"url": url, "title": item.get("title"), "snippet": item.get("snippet", "")[:300]}
    m = re.match(r"https?://(?:www\.)?(?:x|twitter)\.com/([^/]+)/status/(\d+)", url)
    if m:
        code, _, body = curl(f"https://api.fxtwitter.com/{m.group(1)}/status/{m.group(2)}")
        try:
            tw = json.loads(body)["tweet"]
            text = tw.get("text", "") + " " + json.dumps(tw.get("quote") or {}, ensure_ascii=False)
            out.update(platform="X", author=tw["author"]["screen_name"], author_name=tw["author"]["name"],
                       date=tw.get("created_at"), text=tw.get("text", "")[:700],
                       mentions_liang=bool(LIANG.search(text)),
                       owner_match=(official.get("x") or "").lower() == tw["author"]["screen_name"].lower())
        except (ValueError, KeyError, TypeError):
            out.update(platform="X", error=f"fxtwitter {code}")
        return out
    if SOCIAL.match(url):
        code, final, body = curl(url)
        title, desc = meta(body, "og:title"), meta(body, "og:description") or meta(body, "description")
        out.update(platform=SOCIAL.match(url).group(1).split(".")[0].capitalize(), http=code, final_url=final,
                   page_owner=title, text=desc[:700], mentions_liang=bool(LIANG.search(desc + item.get("snippet", ""))),
                   owner_match=official["last"].lower() in (title + " " + url).lower())
        return out
    code, final, body = curl(url)
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", body, flags=re.S)))
    last = re.escape(official["last"])
    near = re.search(rf"(?:{STRONG.pattern}).{{0,300}}\b{last}\b|\b{last}\b.{{0,300}}(?:{STRONG.pattern})", text, re.I | re.S)
    out.update(platform="Web", http=code, final_url=final, mentions_liang=bool(STRONG.search(text)),
               owner_match=bool(near), context=near.group(0)[:400] if near else None)
    return out


def main() -> None:
    leads = json.loads(Path(sys.argv[1]).read_text())
    officials = {o["id"]: o for o in json.loads((ROOT / "data" / "officials.json").read_text())}
    jobs = [(r["id"], it) for r in leads for it in r.get("items", []) if r["id"] in officials]
    with ThreadPoolExecutor(6) as ex:
        checked = list(ex.map(lambda j: {"official_id": j[0], "name": officials[j[0]]["name"], **check(j[1], officials[j[0]])}, jobs))
    seen, out = set(), []
    for c in checked:
        key = (c["official_id"], c["url"])
        if key in seen:
            continue
        seen.add(key)
        is_post = c.get("platform") != "X" or "/status/" in c["url"]
        c["verdict"] = ("LIKELY" if c.get("mentions_liang") and c.get("owner_match") and is_post else
                        "REVIEW" if c.get("mentions_liang") else "DROP")
        out.append(c)
    out.sort(key=lambda c: ({"LIKELY": 0, "REVIEW": 1, "DROP": 2}[c["verdict"]], c["official_id"]))
    text = json.dumps(out, ensure_ascii=False, indent=1)
    if "--out" in sys.argv:
        Path(sys.argv[sys.argv.index("--out") + 1]).write_text(text)
    else:
        print(text)
    n = {v: sum(c["verdict"] == v for c in out) for v in ("LIKELY", "REVIEW", "DROP")}
    print(f"{len(out)} leads: {n}", file=sys.stderr)


if __name__ == "__main__":
    main()
