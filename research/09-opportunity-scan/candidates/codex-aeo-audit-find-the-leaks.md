# AEO audit: Find the leaks (paid one-off audit)

Slug: codex-aeo-audit-find-the-leaks. Source: Codex history mining, 2026-11-19. Total score: 33/40 (unchanged after the 2026-11-19 test; two scores moved, see Test result).

## What it is

A paid, fixed-scope audit that asks 12 real buyer questions of two AI services, checks the website, Google Business Profile and one test inquiry, and shows the owner where customers hit wrong or missing answers. It ends with five prioritized fixes and a fixed quote. This is offer 1 of 8 in the Codex local-business note, built on the 'agent readiness' idea from a saved video. Zero Sum already tested audit tools (ZAB-6) and ran a baseline; this entry adds the paid packaging, not the tool test.

Origin: Codex thread 01a14a25 (2026-10-17) and 01a14983; ZAB-6 audit tool run in thread 01a1f2fc (2026-11-19).

## Links

- Codex offers note (offer 1): /Users/zero-suminc./Inbox/notes/_unassigned/2026-10/2026-10-17-cloudflare-local-business-offers.md
- ZAB AEO tool test: /Users/zero-suminc./projects/zs-agent-business/research/06-aeo-tools/README.md
- ZAB AEO baseline: /Users/zero-suminc./projects/zs-agent-business/research/07-aeo-baseline/README.md
- ZAB AI-recommendation dataset: /Users/zero-suminc./projects/zs-agent-business/research/08-ai-recommendations/README.md
- aeo.js: https://github.com/rubenmarcus/aeo.js
- gtm-engineer-skills: https://github.com/onvoyage-ai/gtm-engineer-skills
- Google AI search guidance (cited in the offers note): https://developers.google.com/search/docs/fundamentals/ai-optimization-guide

## Licence and repo health (gh read-only, 2026-11-19)

- rubenmarcus/aeo.js: 148 stars, push 2026-11-14, GitHub shows no licence file (ZAB-6 says package.json declares MIT). Young. Checked with gh 2026-11-19.
- onvoyage-ai/gtm-engineer-skills: MIT, 1,368 stars, push 2026-10-11.
- anyin-ai/aperture (tracking): MIT, 31 stars, last push 2026-07-21. Stale.
- elmohq/elmo: MIT, 692 stars, push 2026-11-19. ZAB-50 owns it.

## What it does for an SMB

Shows a studio or jeweler what AI answers and Google say about them: wrong hours, wrong prices, no booking path, not named at all. The owner gets a short async walkthrough video (no live call) and a priced repair list.

## How Zero Sum could sell it

- Done-for-you service. It is the front door of the Audit-Fix-Run ladder (see codex-audit-fix-run-local-business).
- Not a product: AI answers change run to run, so the report is a dated sample, not a ranking.

## Price model

- Setup: $500-$1,000 one-off (Codex estimate, not verified against the market). Credit the fee toward a Fix project.
- Monthly: None by default. Optional upkeep $250-$600 per month only when real changes ship (Codex note).
- Our cost: About 2-4 agent hours plus 1 hour of human review per audit (Codex guess). Test measured about 9 min of agent time per site including tool building, $0 cash; I guess 10 to 15 min per site on a re-run, plus about 10 min of human review (guess). Model use is on subscription lanes, so marginal cash cost is $0. aeo.js and the gtm script run with no key.

Prices marked guess are mine, not sourced. Prices tied to a file are quoted from it.

## Rubric (1-5, higher is better; low cost and low risk score high)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 4 | One clear deliverable and a low entry price. The offers note ranks it fastest to sell for both named clients (rank 1 studio, rank 2 jeweler). |
| Demand | 3 | Review pass 2026-11-19: back to 3. "AEO" searches also match the American Eagle ticker, and the BrightLocal 6% and 45% figures answer different questions. Paid audits exist ($1,500 at SuperDupr), but no owner has paid us. Demand is unvalidated until a deposit. |
| Build cost | 4 | Was 5. The ZAB-6 scripts were not client-ready: the metric gave 7 false positives in 12 rows, check_site.py was hard-coded to one site, and the reports had to be built. Fixing all that took about 27 min of agent time for 3 sites (test, 2026-11-19). Now built and reusable. |
| Run cost | 5 | No metered spend; scripts run local. |
| Time to first $ | 4 | INDEX.md set this to 4: no client has agreed to the price. The test does not change it. A second-model review is still owed before a client sees numbers. |
| ZS fit | 5 | Same topic as the ZAB launch (AEO, agents). Research already in the repo. |
| Moat | 2 | Review pass 2026-11-19: back to 2. The metric is still rules, and the evidence check proves a quote exists, not that it supports the fix. BrightLocal tracks local AI visibility for $31 a month. |
| Risk | 4 | Low legal risk. Main risk is overclaiming: do not sell llms.txt or promise AI mentions. |
| **Total** | **33/40** | |

## Quick test

Run aeo.js and the gtm script on three existing client or friendly sites. Run 12 buyer questions on two engines. Hand one owner a one-page result and quote the $500 audit. Success: one yes or a clear no with a reason, within one week.

## Risks

- A client may already have paid for a similar diagnosis; reuse it, do not bill twice.
- The ZAB-6 audit found the baseline needed fixes (context contamination, substring 'cited' metric). Test 2026-11-19 fixed the metric (0 false positives on the ZAB-6 fixture) and the context contamination (system prompt plus a workspace-leak flag). The audit still needs the Perplexity and Google AI Mode lanes that ZAB-6 already ran free in EGO Lite.
- Probing a client's site with bot User-Agents can trip its firewall (Evensen answered 403 and 429 to bare or bot-like requests). Run the bot matrix only on the client's own site, with consent.
- AI screenshots are samples, not proof of lost revenue.

## Combines with AEO, agents, video

AEO: this is the AEO offer. Agents: an SEO/AEO writer agent is the first role in the ZAB role order settled 2026-11-17 (thread 01a1ece4). Video: film each audit as a build-in-public clip (ZAB channel decision, same thread).

## Test result (2026-11-19)

Full log: /Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/tests/aeo-audit/RESULT.md

- The task named `candidates/aeo-audit.md`; that file does not exist, so this doc was updated.
- Patched the ZAB-6 mention metric: 7 false positives in 12 branded rows became 0.
- Ran 12 buyer questions on ChatGPT (Codex lane, browses) and Claude (no browsing) for zerosumsolutions.com, whiskeycrumbs.com and evensendesign.com. Three one-page reports, 5 evidence-tied fixes each (9.5, 6 and 10 fix hours). 42 evidence lines verified, 0 failures. Nothing sent to the targets. Cost $0.
- Finding: 0 of 8 category questions named the target on either lane, on all 3 sites. ChatGPT knew small businesses only through third-party listings and repeated their prices over the site's own.
- Verdict: sell it as a paid pilot. Package: one-page report, async walkthrough video, 90-day re-run, $500, credited only toward work of $2,500 or more (review pass).
- Score changes: Build 5 to 4 (the tools needed real work), Moat 2 to 3 (metric and evidence-checked report). Demand and Time are at the INDEX.md values (4 and 4). Raw total stays 33/40 and the weighted total stays 43/52.5, so the rank does not move. INDEX.md was not edited by this test.
- Gaps before a client sale: second-model review not run, no Perplexity or Google AI Mode lane in the audit (ZAB-6 ran both free), no Google Business Profile check or test inquiry, no repeat run to flag answers that flip.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: AEO audit "Find the leaks" (rank 1 of 41, service)
- Scores: S 4, D 3, B 4, R 5, T 4, F 5, M 2, K 4. Weighted 40 of 52.5 (76 of 100).
- Setup: $500 (credit only toward work of $2,500 or more). Monthly: none until dogfood proves it. Our cost: 2-4 agent h + 1 h review; $0 cash.
- Changes: D 3->4, T 5->4; review: D 4->3 (demand unvalidated), B 5->4 (test)
