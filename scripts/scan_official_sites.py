#!/usr/bin/env python3
"""Scan official websites (press-release pages + RSS) of every official for mentions of Jacky Liang.

Produces data/scan_candidates.json: leads for a human/agent to review and, if verified,
add to data/statements.json. It never edits statements.json itself.

Usage: python3 scripts/scan_official_sites.py [--only ID1,ID2] [--workers 4]
"""
import argparse
import concurrent.futures as cf
import html
import json
import re
import subprocess
import time
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
STRONG = re.compile(r"jacky\s+liang|jie[\s-]*cai\s+liang|liang\s+jie[\s-]*cai|liang\s+jiecai|jiecai\s+liang|梁杰财|梁傑財", re.I)
WEAK = re.compile(r"subway (?:attack|killing|beating|murder)|brooklyn subway|anti-asian (?:hate|violence)|fort hamilton", re.I)
PATHS = [
    "", "/news", "/newsroom", "/press-releases", "/media/press-releases", "/media-center/press-releases",
    "/newsroom/press-releases", "/news/press-releases", "/media/statements", "/news/documentquery.aspx?DocumentTypeID=27",
]
ANCHOR = re.compile(r"<a\b[^>]*href=[\"']([^\"'#]+)[\"'][^>]*>(.*?)</a>", re.I | re.S)
TAG = re.compile(r"<[^>]+>")


def fetch(url: str, timeout: int = 20, retries: int = 2) -> str | None:
    for attempt in range(retries + 1):
        code, body = _curl(url, timeout)
        if code == "200" and body:
            return body
        if code not in ("403", "429", "000", "503") or attempt == retries:
            return None
        time.sleep(3 * (attempt + 1))  # house.gov/senate.gov CDNs throttle bursts
    return None


def _curl(url: str, timeout: int) -> tuple[str, str]:
    # curl instead of urllib: house.gov's CDN rejects urllib's TLS fingerprint with 403.
    try:
        p = subprocess.run(
            ["curl", "-sL", "--compressed", "--max-time", str(timeout), "--max-filesize", "3000000",
             "-A", UA, "-H", "Accept-Language: en-US,en;q=0.9", "-w", "\n%{http_code}", url],
            capture_output=True, timeout=timeout + 5)
    except subprocess.TimeoutExpired:
        return "000", ""
    body, _, code = p.stdout.decode("utf-8", "replace").rpartition("\n")
    return code.strip(), body


def text_of(fragment: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(TAG.sub(" ", fragment))).strip()


def scan_official(o: dict, rss: str | None) -> dict | None:
    base = (o.get("website") or "").rstrip("/")
    if not base:
        return None
    urls = [base + p for p in PATHS]
    if rss:
        urls.insert(0, html.unescape(rss))
    hits, seen_links, pages_ok = [], set(), 0
    for url in urls:
        if pages_ok >= 3:
            break
        page = fetch(url)
        if not page:
            continue
        pages_ok += 1
        for href, label in ANCHOR.findall(page):
            label_t = text_of(label)
            level = "strong" if STRONG.search(label_t) or STRONG.search(href.replace("-", " ")) else (
                "weak" if WEAK.search(label_t) else None)
            if not level:
                continue
            link = urllib.parse.urljoin(url, html.unescape(href))
            if link in seen_links:
                continue
            seen_links.add(link)
            hits.append({"level": level, "title": label_t[:200], "link": link, "found_on": url})
        # RSS <item><title>…</title><link>…</link>
        for title, link in re.findall(r"<item>.*?<title>(.*?)</title>.*?<link>(.*?)</link>", page, re.S):
            t = text_of(title.replace("<![CDATA[", "").replace("]]>", ""))
            level = "strong" if STRONG.search(t) else ("weak" if WEAK.search(t) else None)
            link = link.strip()
            if level and link not in seen_links:
                seen_links.add(link)
                hits.append({"level": level, "title": t[:200], "link": link, "found_on": url})
        m = STRONG.search(text_of(page))
        if m and not any(h["found_on"] == url for h in hits):
            body = text_of(page)
            i = body.lower().find(m.group(0).lower())
            hits.append({"level": "strong", "title": "(mention in page text)", "snippet": body[max(0, i - 150): i + 200],
                         "link": url, "found_on": url})
    return {"id": o["id"], "name": o["name"], "office": o["office"], "state": o["state"],
            "pages_fetched": pages_ok, "hits": hits}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="comma-separated official ids")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    officials = json.loads((ROOT / "data" / "officials.json").read_text())
    if args.only:
        keep = set(args.only.split(","))
        officials = [o for o in officials if o["id"] in keep]
    rss_map = {}
    raw = ROOT / "data" / "raw" / "legislators-current.json"
    if raw.exists():
        for m in json.loads(raw.read_text()):
            rss_map[m["id"]["bioguide"]] = m["terms"][-1].get("rss_url")
    known = set()
    sp = ROOT / "data" / "statements.json"
    if sp.exists():
        for s in json.loads(sp.read_text()):
            known.add(s.get("url"))
            known.add(s.get("source_url"))
    results, unreachable = [], []
    with cf.ThreadPoolExecutor(args.workers) as ex:
        futs = {ex.submit(scan_official, o, rss_map.get(o["id"])): o for o in officials}
        for i, f in enumerate(cf.as_completed(futs), 1):
            r = f.result()
            if r is None:
                continue
            if r["pages_fetched"] == 0:
                unreachable.append(r["id"])
            for h in r["hits"]:
                h["already_recorded"] = h["link"] in known
            if r["hits"]:
                results.append(r)
            if i % 50 == 0:
                print(f"  scanned {i}/{len(futs)}")
    results.sort(key=lambda r: (-sum(h["level"] == "strong" for h in r["hits"]), r["state"], r["name"]))
    out = {"scanned_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "officials_scanned": len(officials), "unreachable": unreachable, "candidates": results}
    (ROOT / "data" / "scan_candidates.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    strong = sum(1 for r in results if any(h["level"] == "strong" and not h["already_recorded"] for h in r["hits"]))
    print(f"done: {len(results)} officials with hits ({strong} with NEW strong hits); {len(unreachable)} unreachable")


if __name__ == "__main__":
    main()
