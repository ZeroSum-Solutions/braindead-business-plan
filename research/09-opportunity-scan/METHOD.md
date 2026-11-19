# Opportunity scan: method

Date: 2026-11-19. Plan: `/Users/zero-suminc./Inbox/plans/zs-agent-business/2026-11/2026-11-19-zs-agent-business-opportunity-scan.md`.

## Question

What in two "Next New Thing" episodes and in Devin's Codex history can make money for Zero Sum, as a product, a done-for-you service, a setup-and-support retainer, or an internal tool? The answer must build on what we already do (AEO audits, AI-recommendation research, agent builds, ZS LazyGurl) and fit the BRIEF (solo operators, Launch Kit $1,500, Care $99 a month).

## How it ran

Phase 1, five agents in parallel, each with the same template and rubric:

| Pass | Scope | Output |
|---|---|---|
| v1a | Video 1, 00:00 to 26:00. Sellbird, marketingskills, Novu, Chatwoot, Mautic | 5 candidate docs; `sources/video1-claims.md` (38 claims, each with a verdict) |
| v1b | Video 1, 26:00 to end. Plane, Papermark, GrowthBook, Formbricks, Meilisearch, Zapier MCP, Hyperagent, plus the agency and setup-and-support models | 12 candidate docs (7 tools, 5 business models) |
| v2 | Video 2, all items. Businesses in ChatGPT tied to our AEO work | 9 candidate docs; `sources/video2-skipped.md`; page copies in `sources/video2-evidence/` |
| codex | 918 rows of `~/.codex/session_index.jsonl` plus session files and Codex output files | `sources/codex-ideas.md`; 15 candidate docs |
| market | SMB needs, Google Trends, SaaS prices, agency prices, competition | 4 docs in `market/`; Trends script and raw data in `market/data/` |

Phase 2, one synthesis agent (this pass): read all 41 docs, merged 3 pairs of duplicates (38 rows), re-checked scores against one set of anchors, ranked by a weighted total, sorted rows into categories, and wrote `INDEX.md`, `BIGGER-IDEA.md` and `TEST-PLAN.md`.

Phase 3, three local tests (2026-11-19): AEO audit on two real sites (`tests/aeo-audit/RESULT.md`), marketingskills comparison pages (`tests/marketingskills-pages/RESULT.md`), and a Chatwoot front desk (`tests/chatwoot-front-desk/RESULT.md`). Plan and status: `TEST-PLAN.md`.

Phase 4, cross-family review (2026-11-19): GPT-6.2 Sol and Gemini 4 Carbon each reviewed the whole scan with a BLOCK / WARN / NIT brief. I checked every finding against the files and sources, fixed the true ones, dropped the false ones with a reason, re-scored, and added three rows. Each finding and its verdict: `REVIEW-LOG.md`.

## Sources and tools

- Video transcripts: `yt-dlp` auto subtitles (`sources/video1-raw.vtt`, `sources/video2-raw.vtt`), cut into 30-second chunks.
- Repo health: read-only `gh` calls on 2026-11-19 (stars, last push, licence, open issues).
- Web pages: crawl4ai first, then WebFetch and WebSearch. Copies of key pages for video 2 are in `sources/video2-evidence/`.
- Search demand: `pytrends` (unofficial Google Trends client), US, weekly, 2021-11-14 to 2026-11-15, with "AI SEO" as the anchor in every group so all terms share one index. Script: `market/data/trends.py`.
- Prices: vendor pricing pages read on 2026-11-19; agency prices from agency and vendor blogs.
- Our own work: `BRIEF.md`, `research/06-aeo-tools`, `research/07-aeo-baseline` (ZAB-6), `research/08-ai-recommendations` (ZAB-50), all in `/Users/zero-suminc./projects/zs-agent-business`.

## Rubric

Each candidate gets 1 to 5 on eight questions, with a one-line reason and its evidence. Higher is better on all eight, so low cost and low risk score high.

| Score | Question |
|---|---|
| Sellability (S) | Will an SMB owner pay, and can we explain it in one sentence? |
| Demand (D) | Search trends, forum pain, job posts. SMB buyers only; GitHub stars do not count |
| Build cost (B) | Hours and dollars to a sellable v1 |
| Run cost (R) | Monthly cost per client, including founder time at $200 an hour |
| Time to first $ (T) | Weeks to the first paid client: 5 = 2 or less, 4 = 2 to 4, 3 = 4 to 8, 2 = 8 to 12, 1 = no clear path |
| ZS fit (F) | Uses what we already run: AEO, agents, Plane, web builds, Higgsfield |
| Moat (M) | How hard it is to copy; competition and price pressure |
| Risk (K) | Support load, legal or data risk, platform dependence |

## Weights

Weighted total = 2·S + 2·D + 1.5·T + B + R + F + M + K. Maximum 52.5, also shown out of 100.

Why: ZS has 56 days to the soft launch (2026-11-19 to 2027-01-14) and no paying client on these offers. A yes from a buyer, proof that buyers exist, and cash soon matter more than a low build cost or a moat. The weights come from the plan, not from data.

Check: the top six rows are the same set with or without weights (raw totals 27 to 33). The weights change the order mostly in the middle of the table.

## Consistency rules used in synthesis

1. Demand uses the market study's shared Trends index. v1b's own Trends groups were scaled to each group's peak, so their numbers cannot be compared across groups. I lowered five Demand scores for this reason.
2. Run cost counts founder time. Docs that scored 5 for "$0 cash" while needing monthly review time went to 4.
3. Where two docs scored the same idea, I kept the better-evidenced score and wrote the reason in `INDEX.md`.

Every change is listed in `INDEX.md`, "Consistency pass".

## Rules kept

- No spend: free tiers, local installs, subscription model lanes only. No billed api.anthropic.com or api.openai.com.
- No contact with real people. Sellbird was not run; Persona and Business Hub claims were not made (they need Devin's ID).
- No git edits in the zs-agent-business repo. All output is in this Inbox folder.
- No secrets printed.

## Limits

- **No buyer has said yes to anything here.** All prices are asking prices from vendor blogs or the researchers' guesses. No quotes were requested.
- **Reddit was not read** (blocked without sign-in). Forum pain is mostly missing from Demand.
- **Trends is relative.** It shows direction, not volume. Terms under 1 round to 0. No Keyword Planner, Semrush or Ahrefs data.
- **AI-answer samples are snapshots.** ZAB-6 and ZAB-50 ran each prompt once per engine. "ChatGPT" there is GPT-6.1 Sol through Codex, not the consumer app. ZAB-6 did run Perplexity (free web UI) and Google AI Mode; ZAB-50 used ChatGPT (GPT-6.1 Sol via Codex), Claude and Gemini 4 Carbon; this scan's Test 1 used the ChatGPT (Codex) and Claude lanes only.
- **Codex history is partial.** Full transcripts exist only from 2026-09-20; earlier threads are names only.
- **Scores are one reviewer's judgment** with anchors. The cross-model review (phase 4) has not run.
- **Sponsor reads.** The Hyperagent and Zapier mentions in video 1 were paid ad reads. Several host claims did not hold (Novu as payment recovery; Front Run's price; see `sources/video1-claims.md` and the v2 docs).
- **The plan says the final docs go in the repo** (`research/09-opportunity-scan/`). This scan wrote to the Inbox because the scan rules barred git edits. Moving it is a later step.
