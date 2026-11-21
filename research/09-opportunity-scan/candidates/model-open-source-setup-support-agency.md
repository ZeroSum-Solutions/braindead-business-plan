# Model: open-source setup and support agency

- **Category:** Setup-and-support retainer (done-for-you plus monthly care).
- **Verdict:** Worth testing as a bolt-on to the Launch Kit and Care plan. Weak as a stand-alone business. Sell the outcome, not the install.
- **Video:** 12:05 to 16:36, then 24:10 to 25:10. The hosts' thesis: free tools exist, most owners cannot run them, so sell setup and support, like Shopify agencies became a big business (16:05). Ben from Open SEO 'is in the enabling people to host all of these repos game' and Y Combinator funds him (15:05).

## What it is

A small firm picks open-source tools that replace paid SaaS, installs and hosts them, connects them to the client's site, and keeps them updated for a monthly fee. Andrew calls it 'an AI person for every small business' (15:05 to 15:35, Jesse). Jesse's version: 'you go take this and sell it to small businesses, restaurants... pick a vertical' (12:05).

## Links and license and repo health

Tools named in the video that this model would install (stats from `gh api`, 2026-11-19):

| Repo | License | Stars | Last push | Source |
|---|---|---|---|---|
| makeplane/plane | AGPL-3.0 | 62,760 | 2026-11-18 | `gh api` 2026-11-19 |
| papermark/papermark | AGPL-3.0 plus commercial `ee` | 9,413 | 2026-08-28 | same |
| growthbook/growthbook | MIT plus enterprise folders | 8,621 | 2026-11-19 | same |
| formbricks/formbricks | AGPL-3.0, MIT widget, commercial `ee` | 13,265 | 2026-11-19 | same |
| meilisearch/meilisearch | MIT plus BUSL-1.1 EE | 59,909 | 2026-11-18 | same |
| chatwoot/chatwoot | not read here (video part 1, other agent) | 40,156 | 2026-11-19 | same |
| mautic/mautic | not read here (video part 1, other agent) | 11,022 | 2026-11-19 | same |

Pattern: nearly every tool is AGPL or "open core" with a commercial folder. Installing an unmodified copy is safe. Modifying it and giving other people access over the network triggers the AGPL source offer (section 13; commentary varies, ask a lawyer before the first modified deploy). MIT parts (GrowthBook core, Meilisearch core, Formbricks widget) have no such duty.

## What it does for an SMB

Cuts per-seat SaaS fees and keeps data on infrastructure the client controls. Jesse's own test (36:16): 'you can't cut your way to growth'. Cost cutting alone will not sell. Growth tools will: inbox for DMs, follow-up, surveys, search, document tracking. For a solo operator the saving is small (a few tens of dollars a month), so the pitch has to be the outcome ("your DMs get answered", "you hear why people do not buy").

## How Zero Sum could sell it

- **Setup and support retainer:** the core. Install, domain, SSO, backups, updates, uptime, a monthly report. Agents do the routine work; we keep a human for exceptions.
- **Done-for-you:** each tool as a fixed-price install ($300 to $1,500).
- **Product:** no. Hosting alone is commodity: Elestio quotes about $10 to $17 per app per month and PikaPods about $1.20 to $3 (comparison blogs, unverified; https://dev.to/vikasprogrammer/i-compared-6-platforms-for-deploying-self-hosted-apps-in-2026-3j8).
- **Where it fits our brief:** `BRIEF.md` already has a Care plan at $99 per month and a Care at $750 per month for established businesses. This model puts a short menu of tools under those plans.
Where the hosts are weak: Andrew says he gives the repo URL to his agent and says 'you set it up' (13:35 to 14:05). If AI-pilled buyers do that, they will not pay us. Our buyer is the non-technical owner who never watches this channel. Star counts do not identify buyers either; Andrew and Jesse ask at 18:36 'who are the 11,000?' and never answer.

## Price model

Benchmarks (indicative only, vendor blogs): managed IT for small business is about $100 to $225 per user per month (https://www.mydatapath.com/blog/managed-it-services-cost-pricing-guide-2026/ and others); WordPress care plans run $50 to $150 per month for human-managed plans, from $29 to $299 for agency tiers (https://seahawkmedia.com/wordpress/wordpress-website-care-plans-guide/).

| Item | Amount |
|---|---|
| Install (one tool) | $500 to $1,500 one-off. Floor: $200 per founder hour. |
| Care (updates, backups, uptime, monthly report, 30 min of changes) | $149 per month (the brief says $99 for sites; add $50 per extra tool) |
| Extra changes | $200 per hour |
| Our cost per client | $5 to $20 per month for hosting on a shared VPS (guess; PikaPods and similar start at a few dollars) plus agent runs on subscription lanes ($0 marginal) plus 20 to 40 minutes of human time |

Margin check: at $149 per month and 30 minutes of human time at $200 per hour (= $100), margin is thin. It only works if agents handle 80% of the routine work and we cap human minutes per plan. At 20 clients: $2,980 per month in revenue, about $300 hosting, 10 to 13 founder hours (guess).

## Quick test

Desk plus local, no spend, no contact: (1) pick 2 tools for solo operators; install each in Docker on this Mac; (2) write the Care runbook as an agent job (update, backup, restore test, uptime check) and time a full restore; (3) count human minutes per month the agent could not do. Pass line: install under 2 hours each, restore works, human time under 20 minutes per client per month (guess targets). Later (needs Devin): ask the 3 warm candidates already on ZAB-32 whether they would pay $149 per month; that is contact with real people, so not done here.

## Risks

- **Support load on a one-person firm.** Every outage is ours.
- **Data liability:** we host client customer data (privacy law, breach duty).
- **AGPL and open-core traps** (above).
- **Upstream changes:** a project closes a feature or changes license (Meilisearch and Formbricks already have commercial tiers).
- **Commodity hosting** (Elestio, PikaPods, Coolify). We must not compete on hosting alone.
- **Buyers do it themselves** with an agent (13:35).

## Scores (1-5, higher is better)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 3 | One sentence works ('we set it up and keep it running'), but the buyer must already want the tool. |
| Demand | 3 | Trends, group 3: 'AI agent setup' mean 13.5 (the biggest of the five in that group), 'open source alternative' mean 37.3. No SMB buyer proof; the hosts could not name one (18:36). |
| Build cost | 4 | We have Docker, agent skills, a Mac mini and the Care plan idea. A first runbook is days of work (guess). |
| Run cost | 3 | Hosting is cheap; human exceptions are the cost. Margin works only if agents do the routine work. |
| Time to first $ | 4 | Can attach to the Launch Kit sales in W5 to W10 of the plan (guess: 3 to 5 weeks). |
| ZS fit | 4 | Fits agents, Care plan and sites; builds on `research/05-github-stack` and `06-aeo-tools`. |
| Moat | 2 | Easy to copy. Moat is our runbooks, agents and the AEO link. |
| Risk | 2 | Support load, data liability, AGPL traps, vendor license changes. |
| **Total** | **25/40** | Unweighted sum. Build cost, Run cost and Risk score high when the cost or risk is low. |

## Sources

- Video 1 (The Next New Thing, 44:14): https://www.youtube.com/watch?v=-rcNy4nN2lM
- Transcript with 30-second time marks: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/sources/video1-transcript.txt`
- GitHub stats: `gh api repos/<owner>/<repo>` and `.../releases`, run 2026-11-19.
- Google Trends via `pytrends` (US, last 12 months, 2026-11-19). Each number is a relative index inside one group of five terms, not search volume. Compare only inside a group. Trends is a weak signal here: every term is small.
- Care-plan and price ladder: `/Users/zero-suminc./projects/zs-agent-business/BRIEF.md` section 3.
- Managed-hosting comparison (blog, unverified): https://dev.to/vikasprogrammer/i-compared-6-platforms-for-deploying-self-hosted-apps-in-2026-3j8
- Managed IT pricing (vendor blogs): https://www.mydatapath.com/blog/managed-it-services-cost-pricing-guide-2026/
- WordPress care plan pricing: https://seahawkmedia.com/wordpress/wordpress-website-care-plans-guide/
- Plane partner page (a vendor already pays services partners to do this): https://plane.so/partners
- Self-hosting upkeep pain (vendor blog, treat with care): https://blog.elest.io/you-spend-more-time-managing-self-hosted-tools-than-using-them/

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Open-source setup-and-support (Care bolt-on) (rank 16 of 41, retainer)
- Scores: S 3, D 2, B 4, R 3, T 4, F 4, M 2, K 2. Weighted 31 of 52.5 (59 of 100).
- Setup: $500-1,500 per tool. Monthly: $149 Care (+$50 per tool). Our cost: $5-20 host + 20-40 min/mo.
- Changes: D 3->2
