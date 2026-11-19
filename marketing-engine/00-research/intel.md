# Content intelligence layer: design and better methods (ZAB-68)

Date: 2026-11-19. Author: intel research agent. Status: proposal for the marketing-engine plan. Nothing here posts, sends or spends.
Inputs: the four video briefs in `video-briefs/`, `market/content-pillars-and-scripts.md`, `.claude/skills/cut-build-video/`, `research/06-aeo-tools/`, `~/.claude/billing-lanes.md`, and live tests run on this Mac today (section 8).

## 1. Verdict

Louise's layer (Greg x Louise brief, vKobP6DkC1E) is a good shape and a weak implementation for us. The shape stays: capture, weekly research routines, idea judge, hook advisor, script advisor, mentor critique, publish, loop. Four parts change:

| Louise does | We do instead | Why it is better |
|---|---|---|
| Notion databases fed by a chat bot | Append-only JSONL files in the repo, plus a SQLite index built from them. Plane keeps only tickets. | No new tool, no spend, git history, agents and scripts read it at zero tokens. Plane is rate-limited (60 req/min per API key) and has no row-level query. |
| Reads her private saved IG creators and TikTok collections | A creator list file plus a drop inbox (Slack `#agent-inbox` link, or a text file). Public data only. | Saved collections have no official read route. A scraper that logs in with her session breaks platform terms and accounts get banned (the Cody brief says the same about ad accounts, 15:09). Human taste stays in curation, which is her own point (09:42). |
| Weekly runs, because "daily would run out of usage" (11:03) | Daily runs. Scripts do the fetching and maths. The model is only called for judgment, and TypeSafe Jev costs about $0.00004 per judgment call. | Her limit is a token limit. Ours is not: collection is code. |
| No analytics step ("unclear", brief section 7) | A metrics table per post, read from our own accounts, and a Monday "what worked" review that feeds the idea judge. | Without a loop the judges never learn what works for us. `what-worked.md` already has the columns. |

Everything below stays inside our hard rules: a person approves every public post, every send and every new spend. This layer reads and scores. It never posts.

## 2. The eight components

Each row names the tool, input, output, owner and approval need (the ZAB-68 "done when" wants exactly this).

| # | Component | Method | Input | Output | Cadence | Spend | Approval |
|---|---|---|---|---|---|---|---|
| 1 | Capture | Slack `#agent-inbox` post or `marketing-engine/data/inbox.txt` line: a link, a creator handle, a thought. A script files it. | Phone share | `inbox` row, later a creator, hook or idea | Anytime | $0 | None (internal) |
| 2 | Outlier scan | `outlier_scan.py` (prototype written, section 8): YouTube channel RSS, views / median of the other uploads. IG via Business Discovery (section 3). | `creators.jsonl` | `outliers.jsonl` rows | Daily | $0 | None |
| 3 | Hook harvest | Transcripts of outliers (`youtube-transcript-api`, local `whisper-cli` fallback). First 2 sentences become the hook. Jev classifies hook type and format. | Outlier rows, human drop-ins | `hooks.jsonl` | Daily | $0 + Jev | None |
| 4 | Trend digest | `last30days` skill (Reddit, YouTube, Hacker News, GitHub, Techmeme, Digg, arXiv are live here), Hacker News Algolia API, public Substack and blog RSS. Signals are promoted to trends when 3 or more independent items appear in 14 days. | Topic list from the content pillars | `signals.jsonl`, weekly `digest.md` | Daily collect, weekly digest | $0 | None |
| 5 | Rising keywords | Not VidIQ (we do not publish on YouTube). Use YouTube search suggest, Reddit and HN question mining, Google Search Console for our own site, and the ZAB-109 AEO tool for answer-engine questions. | Pillar seeds | `keywords.jsonl` | Weekly | $0 | None |
| 6 | Idea judge, hook advisor, script advisor | Jev scores and ranks, embeddings retrieve similar hooks, two models critique (section 6). | A draft idea or script | Score card plus rewrite suggestions | On demand | Jev only | Person picks |
| 7 | Mentor critique ("Miranda feedback") | Our own: the cut-build-video voice rules, `voice-examples.md`, `what-worked.md` and the best outliers loaded into the NotebookLM Second Brain. Critique by Sol and Carbon in parallel, then a rules gate. | Script or cut sheet | Critique with BLOCK/WARN/NIT | On demand | $0 (subscription) | Person decides |
| 8 | Metrics loop | Read our own account insights (section 5), plus weekly screenshot to numbers by a vision model. | Posted links | `posts` and `metrics` rows, `what-worked.md` entry | Daily pull, Monday review | $0 | Person posts, agent only reads |

## 3. Data routes: what is legal, free and works (checked 2026-11-19)

| Platform | Route | What it gives | Cost | Verdict |
|---|---|---|---|---|
| YouTube | Channel RSS `youtube.com/feeds/videos.xml?channel_id=` | 15 latest uploads with title, date, view count | $0, no key, no quota | Tested, works. Primary feed. Mixes Shorts and long videos, no duration. |
| YouTube | Data API v3 `playlistItems` + `videos.list` | Full history, duration, likes, comments, 50 videos per call | Free. 10,000 units per day, `videos.list` about 1 unit per call. Official docs say default is 100 `search.list` calls plus 10,000 units for everything else, subject to change. | Add when RSS is not enough. Needs a Cloud project key (not in the vault, `zsvault search youtube` is empty). Avoid `search.list`. Source: [quota doc](https://developers.google.com/youtube/v3/getting-started) |
| YouTube | `youtube-transcript-api` (Python, run with `uv run --with`) | Full caption text | $0 | Tested: returned 28 caption snippets for a real video. `yt-dlp --write-auto-subs` hit HTTP 429 the same minute, so do not use it for captions. |
| YouTube | `yt-dlp` metadata | Per-video fields | $0 | Works for YouTube only. Version 2026.10.26. |
| Instagram | Graph API Business Discovery (`business_discovery.username(x){media{like_count,comments_count,view_count}}`) | Public posts and counts for OTHER professional (business or creator) accounts | $0 | Official. Needs our own IG professional account, a Facebook Page, and a Meta app. Personal accounts and age-gated accounts return nothing; hidden like counts come back empty. Docs do not state app review or rate limits, so test with a dev-mode app first. Source: [Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery), [reference](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/business_discovery). |
| Instagram | `yt-dlp` | Nothing | n/a | Tested: yt-dlp marks the IG extractor "broken" and fails. Do not plan on it. |
| TikTok | Research API | Public video and user data | Free | Not for us. It is for non-profit, non-commercial researchers in the US and Europe. Source: [TikTok Research Tools](https://developers.tiktok.com/products/research-api). |
| TikTok | Display API `video.list` (own account) | Our own posts with view, like, comment and share counts | Free | Fine for the metrics loop. Needs a TikTok developer app. Production use may need an app audit; not confirmed in the docs I could read. Source: [video.list](https://developers.tiktok.com/docs/en/tiktok-api-v1-video-list). |
| TikTok | oEmbed `tiktok.com/oembed?url=` | Title, author, embed for one video URL | $0, no key | Tested, works. No stats. Use it to validate and file drop-in links. |
| TikTok | `yt-dlp` on a profile | Nothing | n/a | Tested: error "account is private" for a public creator. Single video URLs may work; not verified. |
| TikTok | Creative Center (trending hashtags, songs, top ads) | A human can browse it | $0 | Page text did not confirm what data or login it needs. Use as a manual Monday look, not a feed. |
| Paid scrapers | ScrapeCreators (`last30days` already supports it as `SCRAPECREATORS_API_KEY`) | IG and TikTok profiles, posts, transcripts | 100 free credits, no card, then $47 for 25,000 credits (about $1.88 per 1,000). 1 request is about 1 credit. | Not on the OK list. Ask Devin before the first call. The free 100 credits would test the whole IG and TikTok outlier path for $0. Source: [ScrapeCreators](https://scrapecreators.com/). |
| Paid scrapers | Apify actors | Same | Official Instagram Scraper about $1.50 to $2.70 per 1,000 results, official TikTok Scraper about $1.70 per 1,000 (third-party pricing pages, 2026-09). | Not on the OK list. The vault has an `apify` entry, so an account exists; using it still needs Devin's yes. Source: [use-apify.com](https://use-apify.com/docs/how-to-use-apify/scrape-instagram). |
| Search interest | Google Trends API | Scaled interest by region | Alpha, application only, no confirmed 2026 opening | Do not plan on it. Source: [Google blog, 2025-07](https://developers.google.com/search/blog/2025/07/trends-api). |
| X | `last30days` with an X login or `XAI_API_KEY` | Posts, likes | Needs a browser login or key | Not authenticated here. Agent login is a task for the sign-in ladder, not for Devin. |
| Hacker News | `hn.algolia.com/api/v1` | Stories and points | $0 | Tested: returns current "Launch HN" and "Show HN" items on AI agents. |

Rule for the plan: build the layer on YouTube (free, solid) and Business Discovery (free, official). Treat TikTok and non-professional IG as human-fed. If outlier coverage on those two is poor after two weeks, ask for the ScrapeCreators free credits as the first paid-vendor test.

## 4. Data model and where it lives

### Where
Decision: **JSONL files in `marketing-engine/data/` are the source of truth. SQLite (`intel.db`, git-ignored, rebuilt from the JSONL by one script) is the query index. Plane holds tickets only.**

- Why not Plane as the database: it is a tracker. API limit is 60 requests per minute per key ([Plane API docs](https://developers.plane.so/api-reference/introduction)), custom properties per work item type exist but hundreds of hook rows would bury the board, and `zs-plane` writes are queue actions, not data entry.
- Why not Notion: a second system with a login, a different workspace from our Plane, an API quota, and Devin's rule is "no new tool without a reason". It adds nothing a SQLite file and a generated page do not.
- What goes to Plane: one ZAB ticket per script that is approved to film, and the post link when it is live (this is the "approves every public post" record). Weekly review notes stay in `what-worked.md`.
- Views for people: a script writes `marketing-engine/data/views/*.md` and one local HTML page (Devin's rule: local HTML, no claude.ai artifacts).

### Tables (all rows have `id`, `created_at`, `source_url`, `rights_note`)

```sql
creators(id, platform, handle, url, niche, why_follow, added_by, status)        -- status: active | paused
outliers(id, creator_id, platform, post_url, posted_at, views, baseline_views,
         outlier_score, views_per_day, topic, hook_text, format, why_it_worked, scanned_at)
hooks(id, outlier_id NULL, text, hook_type, format, pillar_fit, embedding BLOB,
      origin)                                                                    -- origin: outlier | drop-in | ours
signals(id, source, url, title, seen_at, topic, strength)                       -- raw stories
trends(id, topic, first_seen, signal_count, status, note)                       -- status: watching | promoted | stale
keywords(id, term, source, kind, seen_at, pillar)                               -- kind: question | rising | aeo
ideas(id, title, pillar, hook_id NULL, trend_id NULL, judge_json, status)       -- status: new | judged | scripted | approved | killed
scripts(id, idea_id, version, text, critique_json, rules_gate_json, status, plane_key)
posts(id, script_id, platform, url, posted_at, approved_by, approval_ref, higgsfield_job_ids)
metrics(id, post_id, captured_at, views, three_sec_hold, avg_watch_s, sends, saves, follows, source)
```

Rules baked in: `posts.approved_by` and `approval_ref` are required, so a post row cannot exist without a person. `higgsfield_job_ids` carries the log AGENTS.md demands. `rights_note` records input, source and licence per asset. Creator and outlier rows are public-data facts; do not store client or tester material here (client records stay in zs-business).

## 5. Metrics loop (the part the briefs lack)

- Our IG account: Graph API insights for our own professional account (official, free).
- Our TikTok account: Display API `video.list` for counts. Hold, average watch, sends and saves are in the app only, so Meagan or Alex drop one screenshot of the insights screen per post into `#agent-inbox`; a vision model reads the numbers into `metrics`.
- Every Monday: an agent fills `what-worked.md` (best, worst, why, one change). The "why" must cite the hook type and format from `hooks`, so the judges learn from our own results, not only from other creators.
- Until we have 30 posts the sample is too small to tune on. Say so in the review; do not over-fit.

## 6. Scoring and advice: what works, tested

### Outlier score
Views divided by the median views of the creator's other recent uploads, exclude the video itself, require at least 5 comparison posts, ignore posts younger than 3 days, also report views per day. This is the common method across the outlier tools (VidIQ, OutlierKit, Vamos and others, vendor pages, 2026); thresholds there are about 2x notable and 10x exceptional. Sources: [OutlierKit](https://outlierkit.com/resources/outlier-finder-tool/), [Vamos](https://intercom.help/getvamos/en/articles/16934858-the-outlier-score). Median beats mean because one hit does not bury the rest.

### Idea judge and hook scoring: TypeSafe Jev (tested today)
I ran five candidate hooks from our own `voice-examples.md` through `jev_evaluate`, one call, 860 input tokens (about $0.00004 at the $0.042 per million rate in billing-lanes). Result:

| Hook | Stop-scroll score (0 to 3) | Note |
|---|---|---|
| "Two of us voted one way. One didn't. Here's the argument." | 1.88 | Confident (0.76) |
| "Fifteen names. Three people. We had to pick one today." | 1.74 | |
| "We asked ChatGPT to recommend a florist. It picked one that closed in 2019." | 1.63 | Picked best overall (66%) once voice fit was added |
| "Day 12 of building our AI startup!" | 0.97 | The "not us" example, ranked low as designed |
| "This AI tool will change your business forever." | 0.30 | Hype check: 0.97 yes |

Reading: Jev separates good from bad hooks cleanly, and catches the hype that breaks our voice (the "do not" list). It compresses the top, so use it to filter and to rank pairs, not to read 1.88 as a prediction. The practical form: one call per idea with questions for stop-scroll, voice-fit, hype/promise, and "contains a result or price claim" (a hard rule 2 and 3 check). Gate on the noul answers, rank on the scores.

### Hook advisor: retrieval, then rewrite
Local `embeddinggemma` (Ollama, 768 dimensions, free) finds similar past hooks. Test: cosine between our "names" and "florist" hooks was 0.285, florist vs hype hook 0.345, names vs hype 0.175. These embeddings track topic, not style, so retrieval alone is weak. Use it for "show me outlier hooks about this topic", then let a model rewrite in our voice using `voice-examples.md`. Hook type and format labels come from a Jev `choice` question (contrarian, question, relatable, stakes, before/after) so we can filter by type like Louise's database.

### Script advisor and mentor critique
- Script advisor: a fixed structure from the cut sheet template (hook 0 to 2 s, cuts, text, ending, caption, check). Jev checks "each section present" and "claim supported by evidence".
- Mentor critique: Louise's "Miranda" is one person's taste. Ours is three: the voice rules in the skill, the Monday what-worked table, and the best 10 outliers in NotebookLM Second Brain (ba7ffa61-849a-42cc-93cb-b429aa133d3e, reachable today; ZAB-4 already asks for the top 10 transcripts and source IDs there). Run GPT-6.1 Sol and Gemini 4 Carbon in parallel on the draft, then a Claude pass merges them (AGENTS.md second-opinion rule). NotebookLM limits are 50 sources per notebook on the free plan by third-party reports ([Elephas, 2026](https://elephas.app/blog/notebooklm-source-limits)), so keep one notebook for outlier transcripts and rotate.

### Virality Predictor (Higgsfield `brain_activity`)
Checked today: the model exists (`Virality Predictor`, text output, input is a video). The CLI refuses it: `Model type "text" is not supported by generate create yet`, and `generate cost` says the job type does not support cost estimation. Account has 5,476 credits. So it can only run through the Higgsfield web UI (EGO Lite) for now; the SKILL.md says it returns scores and an "Open report" link. Treat it as a pre-publish sanity check on a finished cut, not as ground truth. Calibrate it: score our first 20 posts, compare with real 3-second hold and average watch, keep it only if the rank order matches. Log each run in the post row.

## 7. Better than the briefs

1. Collection as code, judgment as model. Louise's daily limit comes from using the model to fetch. We run the fetch in scripts and call a model only for the judgment, so daily runs are free.
2. Public, official data instead of logged-in scraping. Business Discovery and RSS are stable and allowed. Her saved-collections trick is not reproducible and risks the account.
3. Same outlier maths every tool uses, but visible and ours, with an age guard and a views-per-day column. We can tune it.
4. A loop. Her flow ends at publish. Ours feeds results back into the judges.
5. Hard-rule gates. The cut-build-video rules (no prices, no revenue promises, no AI avatars, no Alex's other business) are checked automatically on every idea and script. No creator tool does this for us.
6. Cross-niche hooks are fine, her own point (13:00), so we do not need to find build-in-public creators only. Starter Story, Greg Isenberg, Matt Wolfe and AI Jason are in the first scan.
7. Cody's paid-ads and warehouse ideas (uJuxenfe-NU) are not needed for organic content. Take two things only: store the generation prompt as JSON next to the post (`posts.higgsfield_job_ids` plus prompt), and a vision check loop before a person sees a cut.

## 8. Tests run today (evidence)

| Test | Result |
|---|---|
| `outlier_scan.py` on 8 YouTube channels | 1 handle (NateBHJones) returned 404 and was skipped cleanly; the rest ran. Top outliers listed below. File: `intel-prototypes/sample-outlier-scan-2026-11-19.jsonl`. |
| `youtube-transcript-api` on a real video | 28 snippets, first sentences readable |
| `yt-dlp` auto-subs | HTTP 429 |
| `yt-dlp` TikTok profile, IG profile | Failed (private error, broken extractor) |
| TikTok oEmbed | Works, returns embed JSON |
| Hacker News Algolia | Works |
| `last30days` on "build in public AI agents small business" | Ran in 37 s with Reddit (0 posts, keyless), YouTube, Hacker News, GitHub; ranked clusters with view counts. Not available: X, TikTok, IG (need login or key). |
| Jev hook scoring | Section 6 |
| `embeddinggemma` | Section 6 |
| Higgsfield Virality Predictor via CLI | Not supported, section 6 |
| NotebookLM `list` | Second Brain present |
| `zs-plane list` and `show ZAB-68` | Works from the repo |

Sample outliers from the real scan (views over the median of the other 14 uploads, 2026-11-19):
- Starter Story, "How I Made $1M Building 30 Micro-Apps": 41.97x, 165,833 views in 11 days.
- Starter Story, "I built this app on the side for fun. It just hit $100K": 15.23x, 4 days.
- Matt Wolfe, "AI News: Things Will Never Be The Same": 6.21x.
- AI Jason, "Jev + Treg is a crazy combo for automation...": 6.0x, 155,590 views (a tool we use, so a real reference).
- Greg Isenberg, "Meta Muse Will Create 1,000 Millionaires": 4.11x.

Caveats: RSS covers 15 uploads and mixes Shorts with long videos, so the baseline is rough until the API adds duration. Starter Story's baseline median of 3,951 suggests many Shorts. Views are a snapshot, not a time series.

## 9. Risks

- Terms of service: public RSS, official APIs and human drop-ins are fine. Scrapers (Apify, ScrapeCreators) read public pages and are a gray area; they need Devin's yes and should never log in with our accounts.
- Copying: we harvest hooks and formats as ideas. Do not copy scripts or reuse footage; every shipped asset still needs the rights line.
- Self-reported numbers in the briefs are vendor claims; we do not copy their targets.
- Jev scores compress at the top and are not predictions of views. Calibrate against our own metrics.
- Paper MCP failed to connect this session; not needed here.

## 10. What needs a person (batched)

1. Yes or no on ScrapeCreators free 100 credits (new vendor, free tier) for a two-week IG and TikTok test. Apify also needs a yes.
2. Meta app and IG professional account link for Business Discovery and own insights. An agent can do the setup through the sign-in ladder; if a Meta checkpoint appears, a person clears it.
3. TikTok developer app for the metrics read. Same note.
4. YouTube Data API key (free Cloud project) if RSS is not enough after week 1.
5. Confirm Alex, Meagan and Devin each drop one screenshot of post insights per week.

## 11. Build order

1. Today: `creators.jsonl` seed (20 creators across build-in-public, AI agents, small-business AEO), `outlier_scan.py` on a daily schedule, `rebuild_db.py`.
2. Day 2: hook harvest with `youtube-transcript-api` plus Jev classification; Second Brain upload of the top 10 transcripts (closes the ZAB-4 evidence).
3. Day 3: idea-judge and rules-gate call wrapped as `intel judge "<idea>"`.
4. Before Mon Nov 23: weekly digest and a metrics table ready, so Day 1 data is captured from the first post.
5. Week 2: Business Discovery and own-account metrics.

## Sources (all fetched 2026-11-19 unless noted)
- YouTube Data API quota: https://developers.google.com/youtube/v3/getting-started
- Instagram Business Discovery: https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery
- TikTok Research Tools: https://developers.tiktok.com/products/research-api
- TikTok video.list: https://developers.tiktok.com/docs/en/tiktok-api-v1-video-list
- Google Trends API alpha (2025-07-24): https://developers.google.com/search/blog/2025/07/trends-api
- ScrapeCreators: https://scrapecreators.com/
- Apify scraper pricing roundup: https://use-apify.com/docs/how-to-use-apify/scrape-instagram
- Outlier score method: https://outlierkit.com/resources/outlier-finder-tool/ , https://intercom.help/getvamos/en/articles/16934858-the-outlier-score
- Plane API limits: https://developers.plane.so/api-reference/introduction
- NotebookLM limits: https://elephas.app/blog/notebooklm-source-limits
- Video briefs: `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/video-briefs/`
- Prototype: `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/intel-prototypes/outlier_scan.py`
