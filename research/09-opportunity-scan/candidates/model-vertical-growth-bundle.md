# Model: vertical growth bundle (pick one trade)

- **Category:** Done-for-you service plus retainer, sold as a package for one trade.
- **Verdict:** Strongest fit with our brief. Pair it with the niche CRM. Choose the vertical by evidence, not by taste.
- **Video:** 12:05 to 12:36 (Jesse: pick a vertical, restaurants as the example), 25:23 to 27:10 (the CRM differs per trade), and 36:16 ('you can't cut your way to growth').

## What it is

One bundle for one kind of small business: a site, AEO answer pages (so AI assistants name the firm), a Formbricks feedback form, optional Meilisearch site search, a CRM built on `zs-business` and agent follow-ups. We use the open-source tools as parts, and keep the client-facing promise to "more calls and bookings".

## Links and license

Parts and their license (`gh api`, 2026-11-19): Formbricks (AGPL-3.0, MIT widget; add-on score 25 in `formbricks.md`), Meilisearch (MIT core; 24 in `meilisearch.md`), Zapier MCP (24 in `zapier-mcp.md`), `zs-business` (ours, proprietary). Site and AEO work come from our brief (`/Users/zero-suminc./projects/zs-agent-business/BRIEF.md`, `research/06-aeo-tools`, `07-aeo-baseline`, `08-ai-recommendations`).

## What it does for an SMB

Grows revenue instead of cutting costs. Specific outcomes: answered inquiries, booked appointments, reviews and feedback captured, content AI assistants quote. The hosts' point: 'you can't cut your way to growth' (36:16).

## How Zero Sum could sell it

- **Done-for-you:** Launch Kit $1,500 (in the brief) with the vertical template. A "first workflow" $5,000.
- **Retainer:** Care $99 per month, up to $750 per month for the bigger workflow plan (brief price ladder).
- **Add-ons:** Customer Voice pack (Formbricks, $300 setup, $29 per month) and Site Search pack (Meilisearch, $600 setup, $39 per month).
- **Product:** after client one, the template becomes a product with config only.
Pick the vertical with three tests: (1) visible need for AEO and a site; (2) simple data (no health records at first); (3) we can reach 20 businesses without cold-spam. Candidate trades to test, all guesses: local home services, pet care, independent restaurants. Do not choose until a short desk scan compares them.

## Price model

| Item | Amount |
|---|---|
| Setup | $1,500 (Launch Kit) to $5,000 (first workflow) |
| Monthly | $99 to $750, plus $29 to $39 per add-on |
| Our cost | $15 to $60 per month in hosting and email per client (guess) plus 1 to 3 founder hours per month, falling as agents take routine work |

Example: 10 clients at $1,500 setup and $149 per month is $15,000 plus $1,490 per month. The $200 per hour floor holds only if monthly support stays under about 45 minutes per client.

## Quick test

No contact needed: (1) choose three trades; for each, count how many local businesses have an outdated site and no AEO answers (run the baseline method in `research/07-aeo-baseline` on 20 firms per trade, public pages only); (2) build one demo bundle with invented data for the best trade; (3) record a 2-minute demo. Pass line: one trade where at least half the sample fails the AEO baseline and the demo builds in under 25 hours (guess). After this, outreach to real people needs Devin.

## Risks

- Wrong vertical and slow sales.
- The bundle grows into custom work we cannot support.
- Outcome claims ("more calls") that we cannot prove; promise only what we measure.
- Privacy law in medical or legal trades.
- Competes with cheap agencies and Wix or Squarespace plus AI.
- AEO results are unproven for revenue: see `research/08-ai-recommendations`.

## Scores (1-5, higher is better)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 4 | A single outcome in one trade is the easiest sentence to say in a cold or warm pitch. |
| Demand | 3 | AEO demand is rising but still hard to prove; trade-specific demand unmeasured (needs the desk scan). |
| Build cost | 3 | Site, AEO and agents exist; CRM and add-ons need vertical config. |
| Run cost | 4 | Mostly our own stack plus free tiers; human time is the main cost. |
| Time to first $ | 3 | Launch Kit can sell in weeks once a vertical and a warm lead exist (guess: 4 to 8 weeks). |
| ZS fit | 5 | This is the brief: sites, AEO, agents and Care. |
| Moat | 3 | A trade template and AEO know-how build slowly; not secret. |
| Risk | 3 | Outcome claims and scope creep; privacy risk is avoidable by trade choice. |
| **Total** | **28/40** | Unweighted sum. Build cost, Run cost and Risk score high when the cost or risk is low. |

## Sources

- Video 1 (The Next New Thing, 44:14): https://www.youtube.com/watch?v=-rcNy4nN2lM
- Transcript with 30-second time marks: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/sources/video1-transcript.txt`
- GitHub stats: `gh api repos/<owner>/<repo>` and `.../releases`, run 2026-11-19.
- Google Trends via `pytrends` (US, last 12 months, 2026-11-19). Each number is a relative index inside one group of five terms, not search volume. Compare only inside a group. Trends is a weak signal here: every term is small.
- Our brief: `/Users/zero-suminc./projects/zs-agent-business/BRIEF.md`; research READMEs 06, 07, 08 in `/Users/zero-suminc./projects/zs-agent-business/research/`.
- Component docs in the candidates folder: `formbricks.md`, `meilisearch.md`, `zapier-mcp.md`, `model-niche-custom-crm.md`.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Growth ladder: Audit, Fix, Run in one vertical (merged) (rank 8 of 41, service)
- Scores: S 4, D 3, B 3, R 2, T 3, F 5, M 3, K 3. Weighted 34.5 of 52.5 (66 of 100).
- Setup: $1,500 Launch Kit to $5,000 first workflow. Monthly: $99-750 Care (BRIEF); Codex Run band $1,500-3,500. Our cost: 8-15 h/mo per Run client (guess).
- Changes: merged; D 3->4; review: D 4->3, R 3->2 (8-15 h/mo)
