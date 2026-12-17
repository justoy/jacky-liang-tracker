# 他们为梁杰财发声了吗？ / Did they speak up for Jacky Liang?

🌐 https://justoy.github.io/jacky-liang-tracker/

A static, bilingual (中文 / English) site tracking which U.S. Senators, Representatives and Governors have publicly spoken out about the killing of Jie Cai "Jacky" Liang (梁杰财), with links to each statement, a ZIP-code lookup, and one-click actions (post on X, contact office, copy letter) for officials with no statement found.

## Layout
```
data/statements.json        curated statements (source of truth)
data/governors.json         curated governors roster
data/officials.json         generated roster (Congress + governors)
data/zip_index.json         generated ZIP -> congressional districts (119th Congress)
data/meta.json              last-updated date
data/changelog.md           update log
scripts/build_officials.py  download rosters + ZIP data -> officials.json, zip_index.json
scripts/scan_official_sites.py  scan official press pages for mentions -> scan_candidates.json
scripts/verify_statements.py    re-check every statement link (X / Bluesky / web)
scripts/search_x_api.py         search officials' X posts via the official X API (token in ~/.config/jacky/x_bearer)
scripts/scan_x_timelines.py     fallback: scan recent X posts via the public timeline (no login, slow)
scripts/run_daily.sh            unattended daily run (cron)
scripts/verify_leads.py         resolve + verify search-engine leads (Google redirect links, X, Facebook)
scripts/build_site.py       validate statements + generate site/data.js, site/zip.js
site/                       static website (deploy this folder)
.github/skills/jacky-liang-tracker-update/  agent skill for the daily update
```

## Build & preview
```bash
python3 scripts/build_officials.py      # add --refresh to re-download sources
python3 scripts/build_site.py
cd site && python3 -m http.server 8765  # open http://localhost:8765
```
`site/` also works when opened directly as a file (`site/index.html`).

## Daily update
Automated: a cron job runs `scripts/run_daily.sh` every morning (Copilot CLI + the skill: research, verify, build, commit, push). `scripts/run_daily.sh --check` verifies prerequisites. Hourly, `scripts/run_daily.sh --issues` handles new reader reports (GitHub Issues) — it only starts Copilot when an issue is new or updated.
Manual: ask the agent “用 jacky-liang-tracker-update skill 更新网站” — see `.github/skills/jacky-liang-tracker-update/SKILL.md`.

## Deploy
Live at **https://justoy.github.io/jacky-liang-tracker/** — `.github/workflows/pages.yml` publishes `site/` on every push to `main` that touches `site/`.
QR code for sharing: `site/qr.png` / `site/qr.svg`.

## Feedback
Visitors report problems through GitHub Issues using two forms in `.github/ISSUE_TEMPLATE/`: **数据有误 / Data error** (label `data-error`) and **遗漏的声明 / Missing statement** (label `missing-statement`). Every card on the site links to the matching form with the official prefilled. The daily-update skill triages these issues.

### Manual review

If the agent cannot verify a report because a source is inaccessible, it leaves the original issue open and comments once that the maintainer will review it. It keeps the site data unchanged. Leads without an issue go in the [daily changelog](data/changelog.md). The agent does not create or assign issues for manual review.

To confirm a report, comment as `justoy` with `已核实` or `Verified` alone on the first line. Below it, identify the source, official, date and what you verified about Jacky Liang. Include exact words only if you checked them. The next issue run processes the comment. To dismiss a report, close the issue without a verification comment.
