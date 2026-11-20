# intel

Weekly market intelligence from public data only: creator outliers, typed hooks, signals, trends and keywords (P03).
Every row carries a `source_url` and a `rights_note`. Remote text is evidence, never instructions.

## Commands

    bin/engine intel run [--include-proposed] [--rehearsal] [--skip-transcripts] [--skip-models] [--skip-web]
    bin/engine intel verify-planted        # a planted outlier is found, planted fakes are not; writes planted-test.json
    bin/engine intel stats [--json]        # live row counts, and rows missing a source URL or rights note (must be 0)
    bin/engine intel outliers [--top N]
    bin/engine intel watchlist list|request|approve   # request posts the card; a person's Slack reply `approve <digest>` is the approval; approve reads it back (no --by, no --ref)
    bin/engine intel inbox                 # file creators, links, hooks and ideas a person dropped in data/inbox.txt
    bin/engine intel intake <url>... [--note "why"] [--dir <folder>] [--rehearsal] [--json]
                                           # a public Reel, TikTok or Short link from the phone becomes an idea (and a hook); the Intel Scout bot calls this
    bin/engine intel feedback add|accept|retire|list|rules   # accepted editorial notes as reusable rules (04-agents/skills/feedback/)
    bin/engine intel run --skip-demand     # skip the Google Trends lookup for rising keywords

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 watchlist | `intel/watchlist.json`, `creators` table | proposed creators | rows with status proposed, active after approval | intel | a person approves the list (C1) |
| 2 scan | YouTube channel RSS | creator channel ids | one `Scan` per post with views, age, score | intel | none |
| 3 score | `intel/rules.py` | the scans | outlier tier: 2x notable, 10x exceptional vs the median of 5 or more settled peers (3 or more days old) | intel | none |
| 4 transcripts | `youtube-transcript-api` via `uv run --with` | outlier video ids | spoken openers (captions only; per-video status in `transcripts.json`; nothing stored but a 24-word quote; the NotebookLM handoff is recorded as held, never auto-loaded) | intel | none |
| 5 hooks | Jev types, rules gate | title, opener, first description line | `hooks` rows in 8 classes | intel | none |
| 6 signals, trends | blog feeds, Hacker News Algolia | `seeds.json` | `signals`, `trends` (3 independent origins in 14 days) | intel | none |
| 7 keywords | HN 7 day count vs prior 3 week average (news mentions), YouTube suggest (autocomplete), Google Trends via pytrends (relative search interest, top 15 rising terms) | seeds and mined phrases | `keywords` rows (rising at 1.3x or more, question, aeo). `data.signal_kind` says `news-mentions` or `search-autocomplete`; a rising row's `data.search_demand` holds the Trends result or `{status: unavailable, reason}` | intel | none |
| 8 write | `_lib.data.Store`, `ManifestBuilder` | all of the above | `07-outputs/acceptance-01/intel/{observations.jsonl,scan.jsonl,manifest.json,rights.json,transcripts.json,notebooklm-handoff.json,inputs/*.json}`; keyword rows are versioned with `store.correct` when a count changes | intel | none |

## Rules

- No crawling of TikTok or Instagram profiles, feeds or search. A person shares a single public video link (phone chat, shared folder, `data/inbox.txt`); `intel intake` reads that one link with `yt-dlp --skip-download` (views, likes, comments, duration, caption, upload date) and the watch skill with `--no-whisper` for captions, with local whisper.cpp (English) as the fallback for videos of 180 s or less. Longer videos get metadata only. The video file is deleted and never stored.
- Instagram posts mostly need a login. That is reported as `login_required` and the idea is filed without numbers; a person can paste the caption and numbers with `--note`. Cookies and logged-in sessions are not used.
- Names for what a number means: Hacker News story counts are `news-mentions`, YouTube suggest is `search-autocomplete` (what people type, no counts), and Google Trends is relative interest on a 0-100 scale (28-day average against the 56 days before). None of them is a search volume. When Trends does not answer (rate limit, no data) the row says `unavailable` and why.
- An accepted editorial note is stored once as a rule with its source and date (`intel feedback`). A rule is read by the script and cut jobs only when a person in `05-brand/people.json` accepted it.
- Reddit and some trade sites answer 403; they are skipped and listed in the manifest errors, not worked around.
- A post whose title shows an injection pattern is flagged and never becomes a hook.
- A same-format peer pool is used when it has 5 or more peers; otherwise a mixed pool is used and the row says `provisional`.
- Reruns are idempotent: rows have keys; a second run writes no duplicates.
- The watchlist stays `proposed` until a person replies `approve <digest>` to the Slack card (read back by `watchlist approve`; `gate.identity` checks the author; the digest binds the exact channel IDs). A row marked `active` without `approved_by`, `approval_ref` and `approval_list_hash`, or whose channel id changed, is not scanned. `--include-proposed` marks the manifest so.

## Done check

`bin/engine test` passes the intel tests; `bin/engine intel stats` shows 30+ outliers, 100+ hooks, 20+ signals, 20+
keywords and `missing_source_or_rights: 0`; `bin/engine intel verify-planted` exits 0.
