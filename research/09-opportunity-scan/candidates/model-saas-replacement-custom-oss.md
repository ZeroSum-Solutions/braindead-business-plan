# Model: SaaS replacement with customized open-source tools

- **Category:** Done-for-you service plus retainer (a variant of the setup agency).
- **Verdict:** Do not lead with it. Cost saving alone does not sell to small firms. Use it only as the second sentence of a growth pitch.
- **Video:** 20:15 to 24:10 ('Can customized open-source tools replace SaaS?'), and 36:16 where Jesse says 'you can't cut your way to growth'. The hosts' own test: if a tool is 'free' but you must pay someone $5,000 to host it, you have not saved much (24:10).

## What it is

Take a paid SaaS the client uses (CRM, forms, scheduling, e-sign, analytics, docs), swap in an open-source tool, change it to fit the client's flow, host it, support it. Example pairs from the scan:

| Paid tool | Open-source swap | License (`gh api`, 2026-11-19) |
|---|---|---|
| Typeform, Qualtrics | formbricks/formbricks | AGPL-3.0 plus `ee` |
| DocSend | papermark/papermark | AGPL-3.0 plus `ee` (repo quiet since 2026-08-28) |
| Optimizely, LaunchDarkly | growthbook/growthbook | MIT plus enterprise folders |
| Algolia | meilisearch/meilisearch | MIT plus BUSL-1.1 EE |
| Jira, Asana | makeplane/plane | AGPL-3.0 |
| HubSpot | twentyhq/twenty and others | mostly AGPL-3.0 |

## What it does for an SMB

Lower per-seat bills and data stays in a place the client controls. For firms with 1 to 10 staff the saving is small: Plane Pro is $6 per seat, Papermark Pro is EUR 24 per month, GrowthBook Pro is $40 per seat, Meilisearch Cloud starts at $20 per month, and Zapier and Formbricks both have free tiers (vendor pricing pages, read earlier in this scan; some tiers unverified). A saving of $20 to $100 per month does not cover an install fee, so the buyer must want control or a missing feature more than the money.

## How Zero Sum could sell it

- **Done-for-you swap:** audit the client's SaaS bills, then migrate one tool (for example a form tool to Formbricks). Fixed fee.
- **Retainer:** Care plan covers updates.
- **Not a product.** The same free hosted tiers compete with us.
- **Better framing:** sell the growth tool (survey, search, AEO answer pages) and let "it is open source and you own the data" be a feature, not the headline.
Edge case for us: the AGPL duty bites only if we change the code and give clients access. Config-only installs of an unmodified release do not trigger it (ask a lawyer before the first modified deploy).

## Price model

| Item | Amount |
|---|---|
| SaaS audit (bills, usage, swap options) | $300 to $500 one-off, or free inside a Launch Kit |
| One-tool swap and migration | $600 to $1,500 |
| Monthly care | $29 to $49 per tool (or inside the $99 to $149 Care plan) |
| Our cost | $3 to $10 per month hosting per tool (guess), agent time on subscription lanes, 15 to 30 minutes of human time per month |

Compare: a 5-seat Plane Pro plan is $30 per month, so a $49 care fee costs more than the SaaS it replaces. This is why the model fails as a cost-saver.

## Quick test

Desk only: pick 10 SaaS tools typical for a solo service business, list list-price versus our care fee, and show where we are cheaper over 12 months once the install fee is included. Expect a short list. Cost: 1 hour (guess).

## Risks

- The hosts themselves say cutting costs alone is not the way (36:16).
- Free hosted tiers beat our price.
- Open-source feature gaps: the commercial `ee` folders hold SSO, audit logs and more.
- Migration risk and data loss on client data.
- AGPL if we modify.
- Upstream can change license or go quiet (Papermark since 2026-08-28).

## Scores (1-5, higher is better)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 2 | 'Replace your SaaS and save money' is hard to sell when the SaaS costs $20 per month. |
| Demand | 2 | Trends, group 1: 'open source alternative' is a real search term, but 'self hosted' and 'open source CRM' are developer-heavy. No SMB demand shown. |
| Build cost | 4 | Mostly Docker installs and migrations; low build cost. |
| Run cost | 3 | Hosting is cheap, but each tool adds update and support work. |
| Time to first $ | 4 | A fixed-fee swap can be sold fast to anyone who already complains about a bill. |
| ZS fit | 3 | Uses our agents, but not our site and AEO strengths. |
| Moat | 1 | No moat: any freelancer can run a Docker install. |
| Risk | 2 | AGPL, migration, feature gaps, small savings. |
| **Total** | **21/40** | Unweighted sum. Build cost, Run cost and Risk score high when the cost or risk is low. |

## Sources

- Video 1 (The Next New Thing, 44:14): https://www.youtube.com/watch?v=-rcNy4nN2lM
- Transcript with 30-second time marks: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/sources/video1-transcript.txt`
- GitHub stats: `gh api repos/<owner>/<repo>` and `.../releases`, run 2026-11-19.
- Google Trends via `pytrends` (US, last 12 months, 2026-11-19). Each number is a relative index inside one group of five terms, not search volume. Compare only inside a group. Trends is a weak signal here: every term is small.
- Pricing pages for each tool are listed in the individual candidate docs: `plane-zs-lazygurl.md`, `papermark.md`, `growthbook.md`, `formbricks.md`, `meilisearch.md`, `zapier-mcp.md`.
- Brief: `/Users/zero-suminc./projects/zs-agent-business/BRIEF.md`.

## Review corrections (2026-11-19)

- **Payback must use our fee, not the server cost.** At a $149 a month service price, a 3-agent Zendesk swap saves $16 a month and takes about 94 months to repay $1,500. At $249 there is no saving (`market/pricing.md`, review correction).

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: SaaS swap to open source (rank 27 of 41, skip)
- Scores: S 2, D 2, B 4, R 3, T 4, F 3, M 1, K 2. Weighted 27 of 52.5 (51 of 100).
- Setup: $300-500 audit; $600-1,500 swap. Monthly: $29-49 per tool. Our cost: $3-10 + 15-30 min/mo.
- Changes: kept
