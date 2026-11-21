# Entity and listing fix sprint (new row from the review pass)

- **Category:** Done-for-you service. The fix that the AEO audit (rank 1) leads to.
- **Source:** Devin's Codex Offer 3, "Fix search and buying information" (`../sources/codex-ideas.md`, line 19: up to four pages, feeds and profile facts, $1,000-3,000). Added in the review pass after GPT-6.2 Sol BLOCK4 and Gemini 4 Carbon WARN6 (`../REVIEW-LOG.md`).
- **Status:** Not tested. Every price and hour figure below is a guess.

## What it is
A fixed-scope job: correct the facts AI engines repeat about a business (prices, policies, hours, service area), on the business's own site and on the third-party sites the engines cite. Then make the inquiry path work, and re-run the audit prompts to show the corrected answers.

## Why it exists
- ZAB-50: 869 of 1,002 links in AI answers point to the business's own site (`/Users/zero-suminc./projects/zs-agent-business/research/08-ai-recommendations/README.md`, line 46), and featured sites had deeper own-site content (line 47). The engines' searches retrieved Reddit (353), YouTube, Houzz, Zola, WeddingWire and press most often (line 51). So the sprint fixes facts in both places.
- On-site markup did not separate featured from unfeatured sites: FAQ markup on 4% vs 8% (same README, lines 38 to 39). So we sell corrected facts, not markup.
- Test 1 saw ChatGPT quote Zola and The Knot prices for Whiskey Crumbs, not the site's own prices (`../tests/aeo-audit/RESULT.md`).

## What a competitor sells
BrightLocal sells citation accuracy checks and a citation-building service next to its $31-a-month tracker (`../market/competition.md`, line 29). Our edge is the AI-answer audit that names which wrong fact each engine repeats, then the fix, then the re-check.

## Price model
| Item | Amount |
|---|---|
| Setup | $1,500 to $3,000, fixed scope agreed after the audit |
| Monthly | none |
| Our cost | 6 to 12 founder hours (guess). $1,500 covers 7.5 hours at the $200 floor (BRIEF.md line 56), so larger jobs are scoped at $3,000. |

## Risks
- Third-party sites (The Knot, Zola, Houzz) control their own listings. Some fixes need the owner's login, and some sites may not change. We sell corrected listings we can show, not engine output.
- Engine answers change from run to run (ZAB-50: 18 of 678 businesses on all three engines). The re-check is a snapshot.
- Business Hub claims: Persona approval publishes at once (OpenAI help, line 54), so the owner approves each public detail in writing first.

## Scores (1-5, higher is better)
| Criterion | Score | Reason |
|---|---|---|
| Sellability | 4 | "ChatGPT quotes a wrong price, here is the fix" is concrete. Guess until a buyer sees it. |
| Demand | 3 | Same unvalidated demand as the AEO audit. |
| Build cost | 4 | Uses the Test 1 audit scripts plus manual listing work. |
| Run cost | 5 | One-off job. |
| Time to first $ | 3 | Needs a paid audit first. |
| ZS fit | 5 | Fits the Launch Kit and the AEO line in the BRIEF. |
| Moat | 2 | Listing cleanup is a known service; the audit evidence is the only edge. |
| Risk | 3 | Wrong edits on third-party sites are public. |

## Current INDEX scores (synced 2026-11-19, after the review pass)

These match the INDEX row. Reasons: `INDEX.md` (review pass) and `REVIEW-LOG.md`.

- Row: Entity and listing fix sprint (new) (rank 2 of 41, service)
- Scores: S 4, D 3, B 4, R 5, T 3, F 5, M 2, K 3. Weighted 37.5 of 52.5 (71 of 100).
- Setup: $1,500-3,000. Monthly: none.
- Changes: new row in the review pass.
