# Review log: opportunity scan, 2026-11-19

Two cross-family reviews read the whole scan: GPT-6.2 Sol (5 BLOCK, 8 WARN, 2 NIT) and Gemini 4 Carbon (6 BLOCK, 7 WARN, 4 NIT). I checked each finding against the files and sources myself. Verdicts: **fixed** (the finding was true; the docs now say so), **partly fixed** (part true and fixed, part dropped with a reason), **dropped** (false or outside this step, with the reason).

Evidence fetched for the review: `sources/review-evidence/` (crawl4ai pages for BrightLocal, Goodcall, Smith.ai, Shopify agentic storefronts, Front Run pricing, Google search updates; SuperDupr returned a bot challenge, so its figures come from its blog and the Sol review). Trends re-run: `market/data/trends_rerun_nogeo.py` and `.json`.

Self-correction found during the check: `BIGGER-IDEA.md` point 3 said engines learn about small businesses "mostly from other sites". ZAB-50 says 869 of 1,002 answer links point to the business's own site (`/Users/zero-suminc./projects/zs-agent-business/research/08-ai-recommendations/README.md`, line 46); the third-party lead is in the search results the engines retrieved (line 51). Both reviews leaned on the same overstatement. Fixed in `BIGGER-IDEA.md`, `INDEX.md` (Bottom line 2) and `candidates/entity-and-listing-fix-sprint.md`.

## GPT-6.2 Sol

| ID | Finding | Verdict | What changed / why |
|---|---|---|---|
| BLOCK 1 | AEO demand score ahead of evidence: "AEO" is a stock ticker; BrightLocal 2025 (reviews) and 2026 (recommendations) ask different questions | Fixed | AEO audit D 4 → 3, AEO retainer D 4 → 3. Ticker caveat and Trends re-run without "GEO" in `market/search-trends.md`; BrightLocal caveat in `market/smb-needs.md` and `market/competition.md` signal 2. Bottom line 1 says demand is unvalidated until a deposit. |
| BLOCK 2 | AEO metric false positives ("Skip Zero Sum Solutions…", question echo); report quotes a competitor's bakery price | Fixed | `tests/aeo-audit/src/aeo_metric.py`: denial list extended, WARN class, echo-lead rule, sentence split. `test_metric.py` now has 14 synthetic cases: "PASS: 0 false positives on the ZAB-6 fixture, all synthetic cases correct". Report content fixed and rebuilt: 42 evidence lines, 0 failures; PDFs re-rendered (1 page each). |
| BLOCK 3 | Prices fail the $200 founder-hour floor or leave hours unmeasured | Fixed (hours still estimates) | Audit priced at $500 with an hour budget of about 2 h (guess) and an explicit "raise the price if a timed delivery passes 2.5 h". Credit applies only to work of $2,500 or more. Front office moved to $5,000 setup and $750 Care (BRIEF lines 55 to 56). Full timed delivery is listed as the first 30-day step. |
| BLOCK 4 | "Monthly proof" has no causal basis; FAQ markup 4% featured vs 8% unfeatured | Fixed | `BIGGER-IDEA.md` Idea 1 sells verified corrections only; no monthly add-on until our own site shows a change beyond run-to-run variation, measured after two extra baseline runs. |
| BLOCK 5 | Front office promises bookings through the ChatGPT business agent, which cannot book | Fixed | Agent removed from Idea 3, citing OpenAI help lines 116 to 117. Bookings happen on zs-business after the buyer reaches the site. |
| WARN 1 | Run-cost scores and add-on margins inconsistent | Fixed | Every recurring row re-scored on founder time at $200 an hour plus cash (INDEX "Review pass" table): Growth ladder, Chatwoot, Niche CRM, Data product, Mautic, Hold R lowered; Formbricks R 3 → 4 at $99; one-off rows R 5. |
| WARN 2 | Competition scan misses direct substitutes | Fixed | `market/competition.md` now lists BrightLocal Track ($31 a month annual), SuperDupr ($1,500 audit, $297 a month), FirstIndex and Passionfruit. Idea 1 states we win only on quoted facts plus the fix. |
| WARN 3 | Receptionist benchmark stale; strongest alternative missing | Fixed | `market/pricing.md` row updated: Goodcall $79 / $129 / $299; Smith.ai free 25 calls, $150 for 75, $500 for 300. New row 13, "Lead intake fix on existing tools". |
| WARN 4 | SaaS-replacement payback ignores our service fee | Fixed | Correction in `market/pricing.md` and `candidates/model-saas-replacement-custom-oss.md`: at $149 a month the saving is $16, payback about 94 months; at $249 there is none. |
| WARN 5 | Business Hub setup overstates Shopify feed work; Persona approval auto-publishes | Fixed | `candidates/chatgpt-business-listing-service.md`: Shopify Catalog already covers eligible stores, feed work for non-Shopify stores only; owner approves every public detail first; local stores claim existing listings only; price $500 / $99. |
| WARN 6 | Data product has no buyer test or repeatable baseline | Fixed | Idea 2 now after launch: no paid CSV or API before launch, 3+ runs per prompt, dated versioned folders, lane terms checked first, positive exemplars only. Row 30 R 4 → 2. |
| WARN 7 | marketingskills trial proves drafts, not advantage or delivery cost | Fixed | Test 2 verdict PARTIAL in `tests/marketingskills-pages/RESULT.md` and `TEST-PLAN.md`. Price raised to $400 a page; K 3. With-vs-without run and timed human review listed as the next step. |
| WARN 8 | Chatwoot passed a smoke test; managed reliability open | Fixed | Caveats in `tests/chatwoot-front-desk/RESULT.md` and `TEST-PLAN.md` (single turn, owner alert untested). Re-run with multi-turn, failures and restore is step 1 of Idea 3's post-launch plan. |
| NIT 1 | Packet not updated to post-test state (METHOD, INDEX vs candidate scores) | Fixed | `METHOD.md` now describes Phases 3 and 4; all 44 candidate docs carry a "Current INDEX scores" block matching the INDEX row. |
| NIT 2 | AEO denominator "0 of 24" | Fixed | `tests/aeo-audit/RESULT.md` now reads "0 of 48 responses (24 site-prompt pairs × 2 lanes)". |

## Gemini 4 Carbon

| ID | Finding | Verdict | What changed / why |
|---|---|---|---|
| BLOCK 1 | Idea 1's causal loop refuted by ZAB-50 | Partly fixed | True on markup (4% vs 8%): fixed as Sol BLOCK 4. Dropped part: "engines found SMBs via third-party directories and Reddit, not on-site" is false as written; 869 of 1,002 answer links went to own sites and the README names own-site depth as the main difference (lines 46 to 47). The docs now state both. |
| BLOCK 2 | Idea 3 relies on ChatGPT business agent abilities OpenAI excludes | Fixed | Same fix as Sol BLOCK 5. |
| BLOCK 3 | Five top offers lose money against the $200 floor | Fixed | Repriced: audit $500 (about 2 h), Compare pages $400 a page, ChatGPT listing $500, Formbricks $99, micro-store $750, front office $5,000 / $750. Hours are guesses, marked as such. |
| BLOCK 4 | Test 1: non-browsing Claude lane forces 0/4; metric misclassifies; competitor pricing cited as the client's | Fixed | Report text now says "Claude, asked without web search, does not know it" (`report_content.py` lines 127 and 208). Metric and bakery price fixed (Sol BLOCK 2). Alt-text evidence corrected. AEO Moat kept at 2. Lane and timing caveats added to `RESULT.md`. |
| BLOCK 5 | Test 2 declared PASS despite unpublishable pages, parser-quirk lift, no human review, wrong offer copy | Fixed | Verdict PARTIAL with each reason in `tests/marketingskills-pages/RESULT.md`. Drafts use "Book a free 30-minute call" copy, which conflicts with BRIEF line 77; noted there. |
| BLOCK 6 | INDEX, METHOD, TEST-PLAN and candidates contradict ZAB-6 and each other | Fixed | ZAB-6 did run Perplexity; corrected in INDEX, METHOD and the AEO candidate doc. Scores synced. Compare pages became a service row (internal tool split). Ranks recomputed (table below). |
| WARN 1 | Test 3 single-turn wrapper on a personal OAuth seat; wrong price in FAQ | Partly fixed | Caveats added; FAQ Q7 fixed ($500 audit, credited toward $2,500+, not the $1,000 check). Dropped part: a re-test on a metered API lane needs new spend, which needs Devin's approval; deferred to the post-launch re-run. |
| WARN 2 | Walkthrough and ID-verification calls break the no-phone-calls rule | Fixed | Walkthrough is an async video in `BIGGER-IDEA.md`, `tests/aeo-audit/RESULT.md` and the AEO candidate doc; Business Hub ID step is Devin's own, no call. |
| WARN 3 | Contradictory competitor claims; wrong Shopify feed assumption | Fixed | Same fixes as Sol WARN 2 and WARN 5. |
| WARN 4 | Trends group 1 compressed by "GEO"; Reddit research skipped | Partly fixed | Re-run without "GEO" (last 52 weeks vs prior 52): AI SEO +38%, AEO +148%, ChatGPT for business +70%, GEO (long form) +96%, answer engine optimization +125%; buyer phrases added ("website for small business" +95%, "show up in ChatGPT" +45% on a tiny base). Dropped: the EGO Lite Reddit pull is new research outside this finalize step; demand is already marked unvalidated, and only a paid deposit validates it. |
| WARN 5 | Idea 2 public leaderboards and paid API carry terms, noise and prospect-alienation risk | Fixed | Positive exemplars only, no paid product before launch, 3+ runs per prompt, terms checked first, lane labelled as Codex not the consumer app. |
| WARN 6 | Four high-fit candidates skipped | Fixed (3 added, 1 excluded) | New rows: Entity and listing fix sprint (2), Owner AI training pack (7), Lead intake fix on existing tools (13), each with a candidate doc. Monthly reporting digest logged as an exclusion: it is part of Care, not a separate offer. |
| WARN 7 | Launch-schedule collision; comparative-advertising risk; data-residency conflict | Fixed | Only Idea 1 runs before Jan 14. Compare pages K 4 → 3. Data rule note in INDEX (BRIEF line 106) for rows 10, 14, 17, 26. METHOD day count corrected from 58 to 56. |
| NIT 1 | `video1-claims.md` missing part two | Fixed | File scoped to part one; part-two claims are in the v1b candidate docs, noted in the file. |
| NIT 2 | TEST-PLAN paths do not match disk | Fixed | Paths now `tests/marketingskills-pages/` and `tests/chatwoot-front-desk/`. |
| NIT 3 | Candidate docs cite `/private/tmp` paths | Fixed | Sellbird and Orgo crawls copied to `sources/review-evidence/crawls/`; links updated in 3 docs; no `/private/tmp` path remains in `candidates/`. |
| NIT 4 | `check_site.py` lacks atomic writes and a clear consent flag | Fixed | Added `--out <path>` (tempfile plus `os.replace`) and renamed the flag to `--bot-matrix-with-written-consent` (old `--own-site` kept as an alias). `python3 check_site.py --help` shows both. |

## Rank changes (old → new)

| New | Old | Row | Weighted |
|---|---|---|---|
| 1 | 1 | AEO audit "Find the leaks" | 40 |
| 2 | new | Entity and listing fix sprint | 37.5 |
| 3 | 3 | Compare pages pack | 37 |
| 4 | 4 | ChatGPT Business Hub listing | 36 |
| 5 | 5 | Business records cleanup | 35 |
| 6 | 6 | Micro-store tier | 35 |
| 7 | new | Owner AI training pack | 35 |
| 8 | 2 | Growth ladder | 34.5 |
| 9 | 7 | Marketing Run | 34.5 |
| 10 | 8 | Follow-up and reviews | 34.5 |
| 11 | 9 | Video repurposing | 34 |
| 12 | 10 | Bombadil site testing | 33.5 |
| 13 | new | Lead intake fix on existing tools | 33.5 |
| 14 | 14 | Formbricks | 31.5 |
| 15 | 11 | AEO retainer | 31.5 |
| 16 | 12 | Open-source Care bolt-on | 31 |
| 17 | 15 | Chatwoot front desk | 30.5 |
| 26 | 13 | Niche CRM on zs-business | 27 |
| 30 | 24 | AI-recommendation data product | 25 |

Rows 18 to 41 not shown moved by at most 4 places, mostly from the three inserts. Full table: `INDEX.md`.
