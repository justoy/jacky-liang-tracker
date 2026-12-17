# Changelog

## 2026-12-12 — initial build
- Roster: 100 Senators, 439 Representatives/Delegates (119th Congress, current), 50 Governors.
- 56 statements from 42 officials, collected via web/news search, Bluesky/X checks, Congressional Record and official-site scan; links re-verified with scripts/verify_statements.py (Hochul 12-08 transcript verified manually — site blocks scripts).
- Totals: Senators 7/100, Representatives 33/439, Governors 2/50.
- Known gaps: X-only posts are hard to discover without login; Dec 12 "National Jacky Liang Day" rally coverage not yet published — re-check on next run.

## 2026-12-12 — owner submissions
- Added: Rep. Laura Gillen (NY-4) — X 2026-12-09 https://x.com/RepLauraGillen/status/2130702803492593772
- Added: Rep. Nick LaLota (NY-1) — Facebook 2026-12-09 (submitted as Garbarino; the post is on LaLota's page). No separate Garbarino statement found yet.
- Totals: Senators 7/100, Representatives 35/439, Governors 2/50

## 2026-12-12 — targeted NY/NJ pass
- Added (X): Rep. Tom Suozzi (NY-3), Rep. Claudia Tenney (NY-24), Rep. Pat Ryan (NY-18, campaign account), Rep. Mike Lawler (NY-17, campaign account), Rep. Josh Gottheimer (NJ-5), Rep. Analilia Mejia (NJ-11).
- Method change: per-official targeted searches + event-participant expansion (see skill); friendsofjackyliang.com used as a lead source.

## 2026-12-12 — community cross-check (uscardforum)
- Added: Rep. Nick LaLota X post (in addition to Facebook); Rep. Tom Suozzi personal-account X post.
- Not added: Rep. Andrew Garbarino — the submitted link is Rep. LaLota's Facebook page; no Garbarino statement found yet.
- Kept: Rep. Pat Ryan (listed there as "no comment") — Dec 4 post from his own @PatRyanUC account, verified.

## 2026-12-12 — Google per-official pass (in progress)
- Added: Rep. Ken Calvert (CA-41) — X 2026-12-09.
- Added: Rep. Mark Takano (CA-39) — Facebook/Instagram ~2026-12-07.
- Added: Rep. Dave Min (CA-47) — X 2026-12-08 (found by X timeline scan).

## 2026-12-12 — official X API backfill (full-archive search, 13 batched queries, ~$0.06)
- Added (X): Gov. Bob Ferguson (WA), Gov. Ned Lamont (CT), Gov. Maura Healey (MA), Gov. Mikie Sherrill (NJ), Sen. Bernie Moreno (OH), Rep. Jamie Raskin (MD-8), Rep. Russell Fry (SC-7), Rep. William Timmons (SC-4).
- Added: Rep. Lance Gooden (TX-5) — X 2026-12-09 (X API with extra handles list: personal/missing accounts for 21 officials).

## 2026-12-13 — daily update
- Issues: no open visitor reports returned by the public GitHub API; no issue closures.
- Roster refreshed; all statement IDs remain current. All 50 governor names match the National Governors Association directory; no roster changes.
- Added: Rep. Nancy Mace (SC-1) — X 2026-12-11 https://x.com/RepNancyMace/status/2131501779984797896
- Added: Rep. Riley M. Moore (WV-2) — X 2026-12-12 https://x.com/RepRileyMoore/status/2131875485781012906
- Added: Rep. Nicole Malliotakis (NY-11) — X 2026-12-12 https://x.com/RepNicole/status/2131869371450744947
- Added: Rep. Scott H. Peters (CA-50) — X 2026-12-12 https://x.com/RepScottPeters/status/2131867539403845985
- Added: Rep. Judy Chu (CA-28) — Los Angeles rally remarks 2026-12-12, directly quoted by NBC Los Angeles (medium confidence) https://www.nbclosangeles.com/news/local/jacky-liang-los-angeles-rally/3982231/
- Added: Sen. Edward J. Markey (MA) — Boston vigil statement 2026-12-12, published by event organizer NECAA (medium confidence; not evidence of attendance) https://necaa.net/2026/12/statement-from-u-s-senator-ed-markey/
- Added: Sen. Elizabeth Warren (MA) — Boston vigil statement 2026-12-12, published by event organizer NECAA (medium confidence; not evidence of attendance) https://necaa.net/2026/12/statement-from-u-s-senator-elizabeth-warren/
- X API: full-archive search since 2026-12-11, 591 roster/extra accounts in 14 batched queries; 18 posts read, estimated cost $0.09 at $0.005/post. All 13 unrecorded hits checked: four added; four cross-posts/near-duplicates skipped (Healey, Green, McClain Delaney, Tokuda); two Kim posts, two Meng posts and a shorter Mace reply omitted under the three-record limit. Existing substantive records retained.
- Official-site scan: all 589 officials checked; four officials with hits, no additional distinct statement added. Meng's December 12 release was verified but omitted under the cap, her December 8 release duplicates the recorded floor remarks, and Clarke's homepage embeds her recorded December 5 X post. No weak hits. Governor sites for NY, RI and WA were unreachable to the scanner.
- Per-official pass: all 65 previously unrecorded officials in NY/NJ/CA individually searched (10/10/45), plus all 72 previously unrecorded officials in Sunday's rotation (CT, IN, MA, NV, OH, TN, WI). Five newly identified event participants and three older floor-event participants checked individually. Indexed search is not an exhaustive social-timeline audit; additional platform-specific checks covered six priority officials.
- Verification: all seven additions pass the link checker; new quotes are verbatim and at most 40 words. Full check: 82 OK, one WEAK, three FAIL. Manually fetched Takano/LaLota Facebook metadata and Hochul's December 8 official transcript confirm the three script-blocked records remain public; Hochul's December 2 pre-identification post and quoted ABC7 attack report explain the keyword-only WEAK result. No records removed.
- Build and offline rendering checks passed, including statistics and ZIP 11219; no web server started.
- Totals: 86 statements from 66 officials — Senators 10/100, Representatives 50/439, Governors 6/50.
- Known gaps: no verified statement found for 10 NY, 10 NJ and 44 CA priority officials, including Andrew Garbarino, Cory Booker, Adam Schiff and Alex Padilla. Unindexed/blocked X and Facebook content, inaccessible local rally reports, and Al Green's unquoted Houston rally remarks remain research gaps. No result is not proof of silence.

## 2026-12-13 — first statements missed in the daily update
- Rep. Joe Wilson (SC-2) spoke at the December 12 rally in Columbia. 南卡日报 describes his call for justice without quoting him directly. The quote field is empty. https://www.52hrtt.com/klln/n/w/info/A1796864818930
- Rep. Ted Lieu (CA-36) posted on December 6 from his personal account. Added @tedlieu to future X searches. https://x.com/tedlieu/status/2129616194768707812
- Checked the rally report and a public mirror of Lieu's post manually. Local DNS blocked the link checker and a new X API search. The earlier daily update covered the roster and official sites.
- Totals: 88 statements from 68 officials — Senators 10/100, Representatives 52/439, Governors 6/50.

## 2026-12-13 — reader report (#2)
- Added Rep. Wesley Bell (MO-1) for his December 12 remarks at the Richmond Heights vigil. KSDK quoted him directly and KMOV confirmed he spoke in support of Liang's family. Verified both articles manually because local DNS blocked the link checker.
- KSDK https://www.ksdk.com/article/news/community/richmond-heights-community-gathers-for-vigil-of-chinese-immigrant-killed-in-new-york-city-subway-attack/63-16e3a324-7b31-43cf-983d-e802e7f94696
- KMOV https://www.firstalert4.com/2026/12/13/hundreds-gather-st-louis-memorial-new-york-chef-jacky-liang/
- Totals: 89 statements from 69 officials — Senators 10/100, Representatives 53/439, Governors 6/50.

## 2026-12-14 — daily update
- Issues: no open visitor reports returned by the public GitHub API at either check; no issue comments or closures needed.
- Roster refreshed; all statement IDs remain current. All 50 governor names match the National Governors Association directory; no roster changes.
- Added: Rep. Dave Min (CA-47) — X 2026-12-13, reflecting on the Irvine rally and calling for safety and equal rights https://x.com/CongressMin/status/2132191177395024234
- Added: Rep. Al Green (TX-9) — X 2026-12-13, a distinct follow-up statement condemning hateful killings https://x.com/RepAlGreen/status/2132145983341666370
- Added: Rep. Ted Lieu (CA-36) — X 2026-12-13, thanking rally participants and calling for government crime-prevention efforts https://x.com/tedlieu/status/2132147965234217054
- X API: full-archive search since 2026-12-12, 592 roster/extra accounts in 14 batched queries; 21 posts read, estimated cost $0.105 at $0.005/post (about $0.11). All 13 unrecorded hits independently checked against public post mirrors for account, timestamp and full text. Three added; Healey, Green and McClain Delaney cross-posts/near-duplicates skipped; one Kim, one Mace, three Meng and two Chu posts omitted under the three-record limit. Existing substantive records retained.
- Official-site scan: all 589 officials checked; four officials with hits, no weak hits. Meng's December 12 Harlem remarks were verified but omitted under the cap; her December 8 release duplicates the recorded floor remarks. Clarke's homepage embeds her recorded December 5 X post. Other hits were already recorded. Governor sites for NY, RI and WA were unreachable to the scanner.
- Web research: broad English/Chinese, Senate/House/governor-site and December 12–14 rally-coverage searches yielded no further eligible addition. Meng's new release corroborates the API lead but remains capped. Katherine Clark's Boston attendance alone is not a new statement; her earlier statement is already recorded. Local/state officials, lieutenant governors, senators-elect and advance event notices were excluded.
- Per-official pass: all 110 unrecorded officials in NY/NJ/CA (10/10/43) and Monday's rotation AL/AK/AZ/AR/CO/DE/DC (47 officials) received individual name-based web searches, supplemented by 440 English/Chinese/X/Facebook search attempts. The latter search backend often ignored exact-name/site constraints, so those attempts do not establish exhaustive platform coverage. Event-participant checks found no additional unrecorded current federal official or governor with a verifiable statement.
- Verification: all three additions pass the link checker, with verbatim quotes of at most 40 words; all 89 existing records preserved. Full check: 88 OK, one WEAK, three FAIL. Manually fetched Takano/LaLota Facebook metadata and Hochul's December 8 official transcript confirm the script-blocked records remain public. Hochul's December 2 pre-identification post, quoted ABC7 post and linked attack report confirm the keyword-only WEAK result. No records removed.
- Build and offline rendering checks passed, including statistics, all 589 cards, ZIP 11219 and language switching; no web server started.
- Totals: 92 statements from 69 officials — Senators 10/100, Representatives 53/439, Governors 6/50.
- Known gaps: no verified statement found for 10 NY, 10 NJ and 43 CA priority officials, including Andrew Garbarino, Cory Booker, Adam Schiff and Alex Padilla. Unindexed/blocked X and Facebook content, search engines relaxing query constraints, and inaccessible local rally reports remain coverage limitations. No result is not proof of silence.
- Publication: data and rebuilt site pushed, but Pages deployment https://github.com/justoy/jacky-liang-tracker/actions/runs/49335483153 failed when deploy-pages found no artifact, despite the upload step succeeding and the artifact subsequently appearing in the API. A full workflow rerun was denied by the available token's permissions. The live site still serves December 13 data (89 statements); an authorized workflow rerun is needed. No workflow or site-code changes made.

## 2026-12-15 — daily update
- Issues: no open visitor reports at the initial or final checks; no issue comments or closures needed.
- Roster refreshed; all statement IDs remain current, and all 50 governor names match the National Governors Association directory. No roster changes.
- Added: Rep. Michael Lawler (NY-17) — official-account X statement 2026-12-14 criticizing New York criminal-justice policies https://x.com/RepMikeLawler/status/2132515337060991145
- Added: Rep. Claudia Tenney (NY-24) — X 2026-12-15 responding to New York sentencing legislation https://x.com/RepTenney/status/2132842926392725641
- Added: Rep. Nancy Pelosi (CA-11) — December 13 interview directly quoted by San Francisco Public Press on December 14 (medium confidence). Her daughter attended the march; Pelosi's own attendance was not claimed. https://www.sfpublicpress.org/why-san-franciscans-took-to-the-streets-for-jacky-liang/
- Added: Rep. Hakeem Jeffries (NY-8) — December 14 DCCC news-conference remarks directly quoted by the New York Post (medium confidence) https://nypost.com/2026/12/14/us-news/hakeem-jeffries-on-heinous-jacky-liang-nyc-subway-slaying-prosecute-alleged-teen-killers-to-full-extent-of-the-law/
- X API: full-archive search since 2026-12-13, 592 roster/extra accounts in 14 batched queries; 13 posts read, estimated cost $0.065 at $0.005/post (about $0.07). Usage endpoint reported 66 posts for the current project period. All 10 unrecorded hits independently checked against public post mirrors for account, timestamp and complete text, including long-post text absent from the search response. Two added; five Mace posts, one Meng post and one Chu post omitted under the three-record limit; a truncated duplicate Chu post also skipped. Three other hits were already recorded.
- Official-site scan: all 589 officials checked; three officials with hits, no weak hits. Both unrecorded strong URLs were Meng releases: December 12 Harlem remarks verified but capped, and December 8 release duplicates her recorded floor remarks. Senator Jon Husted and governor sites for NY, RI and WA were unreachable to the scanner.
- Web research: broad English/Chinese, Senate/House/governor-site and local-event searches covered December 13–15. Distinct December 15 Hochul remarks and a December 13 Malliotakis interview were verified but omitted under the cap; existing substantive records retained. State/local officials, representatives-elect, attendance-only mentions and older events republished during the window were not counted as new statements.
- Per-official pass: all 148 previously unrecorded officials in NY/NJ/CA (10/10/43) and Tuesday's FL/GA/HI/ID/IL/IA/KS rotation (85 officials) individually searched, supplemented with Chinese and X/Facebook-targeted queries. Fifteen named event participants received additional individual checks. All four pages of the December 11 Sony Hall letter were read: 31 signers, Nadler the only federal official, no governors. Jeffries's news-conference co-participant Stanton was checked without attributing electoral remarks to Liang; a separate December 12 Arizona-community letter is an older backfill lead outside this run's window.
- Verification: all four additions pass the link checker, with verbatim quotes of at most 40 words; all 92 existing records preserved unchanged. Full check: 92 OK, one WEAK, three FAIL. Manually fetched Takano/LaLota Facebook metadata and Hochul's December 8 official transcript confirm the script-blocked records remain public. Hochul's December 2 pre-identification post, quoted ABC7 post and linked attack report confirm the keyword-only WEAK result. No records removed.
- Build and offline rendering checks passed, including statistics, all 589 cards, four new source links, ZIP 11219 and language switching; no web server started.
- Totals: 96 statements from 70 officials — Senators 10/100, Representatives 54/439, Governors 6/50.
- Known gaps: no verified statement found for 10 NY, 10 NJ and 42 CA priority officials, including Andrew Garbarino, Cory Booker, Adam Schiff and Alex Padilla. Unindexed/blocked social posts, search engines relaxing exact-name/site constraints, shared search throttling and inaccessible primary transcripts limit coverage. No result is not proof of silence.
- Prior publication blocker resolved: the December 14 Pages run now reports success, and the live site served December 14 data before this update.

## 2026-12-16 — daily update
- Issues: no open visitor reports at the initial or final checks; no issue comments or closures needed.
- Roster refreshed: Sherrod Brown replaces Jon Husted as Ohio senator, effective December 15 in the upstream roster and independently confirmed by the current Senate directory https://www.senate.gov/general/contact_information/senators_cfm.xml . All statement IDs remain current, and all 50 governors match the National Governors Association directory. Brown's upstream contact/social fields are incomplete; his Senate homepage was checked separately and his campaign-site-verified @SherrodBrown account added to supplemental X coverage.
- Added: Rep. George Latimer (NY-16) — official-account X statement 2026-12-15 condemning Liang's murder and calling for public safety resources, prevention and accountability https://x.com/RepGLatimer/status/2132903658241360156
- Added backfill: Gov. Janet Mills (ME) — December 12 Maine virtual-rally remarks directly quoted by WMTW (medium confidence); article updated December 13 https://www.wmtw.com/article/maine-community-gathers-to-honor-chef-who-died-in-nyc-subway-attack/74685966
- Added backfill: Rep. Debbie Dingell (MI-6) — December 12 Detroit rally address identified in two separate public video reports (medium confidence). Video descriptions and metadata confirm the delivered address; captions returned no text, so the quote is intentionally empty and no direct audio/frame verification is claimed. https://www.youtube.com/watch?v=L1uRVJCX9Z4 ; corroboration https://www.youtube.com/watch?v=WziAyEHP9KM
- X API: full-archive search since 2026-12-14, 591 roster/extra accounts in 14 batched queries, followed by one query covering Brown's newly verified supplemental handle (zero additional posts). Total 592 accounts, 15 queries, 10 posts read, estimated cost $0.05 at $0.005/post. Usage endpoint reported 76 posts for the current project period. All eight unrecorded hits independently checked against public post mirrors for author, timestamp and complete text. Latimer added; five Mace posts and one complete Chu post omitted under the three-record limit, with a truncated duplicate Chu post also skipped. Two other hits were already recorded.
- Official-site scan: all 589 roster entries processed; Brown lacked an upstream website field and his Senate homepage was checked separately. Three officials had hits, with no weak hits. Both unrecorded strong URLs were Meng releases: December 12 Harlem remarks verified but capped, and December 8 release duplicates her recorded floor remarks. Other hits were already recorded. Governor sites for NY, RI and WA remained unreachable to the scanner.
- Web research: broad English/Chinese, Senate/House/governor-site, leadership/CAPAC and local-event searches covered December 14–16. Two distinct December 15 Hochul transcripts were verified but omitted under the cap. Earlier events republished during the window, state/local officials, members-elect, attendance-only mentions and wrong-person results were excluded. Verified missed first statements by Mills and Dingell were backfilled despite predating the routine overlap window.
- Per-official pass: all 127 initially unrecorded officials in NY/NJ/CA (10/10/42) and Wednesday's KY/LA/ME/MD/MA/MI/MN rotation (65 officials) individually searched, plus 35 distinct X/Facebook/Chinese follow-up queries. Latimer's independent API discovery reduced the remaining pass to 126 during research; his name was also checked separately. Scarsdale's speaker list identified only Latimer in scope; Maine coverage identified Mills and an out-of-scope city councilor. Detroit video descriptions identified Dingell but did not establish a complete event participant list.
- Verification: all three additions pass the link checker, with verbatim excerpts of at most 40 words for Latimer and Mills and no invented Dingell quotation. All 96 existing records preserved unchanged. Full check: 95 OK, one WEAK, three FAIL. Manually fetched Takano/LaLota Facebook metadata and Hochul's December 8 official transcript confirm the script-blocked records remain public. Hochul's December 2 pre-identification post, quoted ABC7 post and linked attack report confirm the keyword-only WEAK result. No records removed.
- Build and offline rendering checks passed, including statistics, all 589 cards, all statement links, ZIP 11219 and language switching; no web server started.
- Totals: 99 statements from 73 officials — Senators 10/100, Representatives 56/439, Governors 7/50.
- Known gaps: no verified statement found for nine NY, 10 NJ and 42 CA priority officials, including Andrew Garbarino, Cory Booker, Adam Schiff and Alex Padilla. Unindexed/blocked social posts, search engines relaxing name/site constraints, shared search throttling, inaccessible reports and unavailable Detroit captions limit coverage. The announced December 16 Queens vigil needs a later delivered-remarks check; advance notices were not counted. No result is not proof of silence.

## 2026-12-17 — Buffalo vigil (#3)
- Added Rep. Timothy M. Kennedy (NY-26) as a speaker at the December 12 vigil for Jacky Liang. The photographer identified Kennedy in [issue #3](https://github.com/justoy/jacky-liang-tracker/issues/3). [Photos](https://1drv.ms/a/c/1fe78964a24952db/IgBy-A-PlhqBSqtSczl7kFlHAaN4DRZuI5xQZ5tpwaEg1Xs) _DSC2995, _DSC2999 and _DSC3005 show the reported speaker with a microphone before the crowd. Confidence is medium. The quote is empty because we could not verify his words.
- OneDrive shows December 13 as the capture date. We used December 12 because the photographer and [WGRZ-TV's event description](https://www.youtube.com/watch?v=-ZddxyZTlZQ) agree on the date. WGRZ confirms the event only.
- Totals: 100 statements from 74 officials — Senators 10/100, Representatives 57/439, Governors 7/50.
