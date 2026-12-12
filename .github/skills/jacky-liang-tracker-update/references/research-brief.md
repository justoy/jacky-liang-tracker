# Research brief (give this verbatim to each research sub-agent, plus its SCOPE, SINCE date and OUTPUT path)

## Background (verified)
- Jie Cai "Jacky" Liang (梁杰财 / 梁傑財; also "Liang Jiecai", "Liang Jie Cai", "Jie Cai Liang"), 42, Chinese immigrant chef from Enping, Guangdong; U.S. green-card holder.
- Attacked by three teens (12, 15, 17) on a northbound D train / Fort Hamilton Parkway station, Brooklyn, NYC on 2026-11-25. Died 2026-12-04 at Maimonides Medical Center.
- 2026-12-05: 10,000+ marched across the Brooklyn Bridge. 2026-12-12: "National Jacky Liang Day" rallies in 85+ U.S. cities (organized by United Chinese Americans, UCA).
- Related policy threads officials may comment on: NYC subway safety / National Guard in subway, New York juvenile-justice law (12-year-old tried in family court), Trump's 2026-12-10 executive order on trying violent minors as adults, anti-Asian hate / hate-crime investigation.
- Wikipedia "Killing of Jacky Jie Cai Liang" → section "US government officials" is a good starting point (fetch `https://en.wikipedia.org/w/index.php?title=Killing_of_Jacky_Jie_Cai_Liang&action=raw`).

## Task
Find PUBLIC statements about Jacky Liang's killing made by the officials in your SCOPE, published on or after the SINCE date. Any channel counts: X/Twitter, Facebook, Instagram, Threads, Bluesky, official press release, newsletter, House/Senate floor speech, speaking at a rally or vigil, letter to DOJ/NYPD, news interview quote, video.

Already-recorded statements are in `data/statements.json` — skip those URLs (but DO record a new, different statement from the same official).

Search strategy (use web_search + web_fetch; run many queries):
- Name variants ("Jacky Liang", "Jie Cai Liang", "Liang Jie Cai", "Liang Jiecai", 梁杰财, 梁傑財) × (senator, congressman, congresswoman, representative, governor, statement, "press release", rally, vigil, x.com, twitter, "floor").
- Official sites: `site:senate.gov Liang`, `site:house.gov "Jacky Liang"`, governor press pages.
- Local rally coverage by city/state — it names officials who spoke or sent statements.
- Chinese-language media (World Journal 世界日报 worldjournal.com, Sing Tao 星岛, 侨报 uschinapress): "梁杰财 议员", "梁傑財 議員", "梁杰财 州长", "梁杰财 参议员", "梁杰财 众议员".
- X pages usually can't be fetched. If an article quotes/embeds a post, record the post URL (x.com/<handle>/status/<id>) if visible; otherwise use the article URL with confidence "medium".
- Verify each URL by fetching it when possible. NEVER invent URLs, dates or quotes. A vague mention ("thoughts with NYC") only counts if it clearly refers to Liang's killing.

## Output
Write a JSON array to the OUTPUT path. Each object:
{
  "official_id": "bioguide ID from data/officials.json, or gov-XX for governors (XX = state code)",
  "name": "Full name",
  "date": "YYYY-MM-DD",
  "platform": "X | Facebook | Instagram | Threads | Bluesky | Press release | Floor speech | Rally/vigil | News interview | Letter | Video | Other",
  "url": "best link to the statement itself (primary source preferred)",
  "source_url": "corroborating news article URL or null",
  "quote": "short verbatim excerpt, <= 40 words, original language",
  "confidence": "high (primary source seen) | medium (credible secondary report)",
  "notes": "optional short context, e.g. 'spoke at Dec 12 rally in Sacramento'; else null"
}
At most 3 statements per official (keep the most substantial). Also write `<OUTPUT>.log.md` with queries run and unverified leads.
Reply with a short summary: number of officials found and notable gaps. Do not modify files other than your OUTPUT files.
