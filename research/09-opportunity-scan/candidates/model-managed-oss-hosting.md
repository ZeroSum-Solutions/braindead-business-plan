# Model: managed hosting of open-source apps

- **Category:** Product (hosting subscription).
- **Verdict:** Skip as a stand-alone business. Use only as a cost line inside another offer.
- **Video:** 15:06 to 16:36 (Ben from Open SEO 'is in the enabling people to host all of these repos game', YC-funded) and 24:10 to 25:10 (the $5,000 hosting aside).

## What it is

We run open-source apps on our infrastructure and charge a monthly fee per app. The client signs up and uses it; we handle updates, backups and uptime.

## Market check

This is a crowded field. Public comparisons put Elestio at about $10 to $17 per app per month, PikaPods from about $1.20 to $3 and Coolify self-run on a VPS from $4 to $6 (https://dev.to/vikasprogrammer/i-compared-6-platforms-for-deploying-self-hosted-apps-in-2026-3j8; a vendor blog, treat the numbers as indicative, not checked against each pricing page). Many projects also run their own cloud: Plane (Free to $13 per seat), GrowthBook, Meilisearch ($20 per month), Formbricks. Plane's partner programme pays services firms but offers no hosting margin we have seen (https://plane.so/partners; not read in full).

## What it does for an SMB

Same as the upstream cloud, with more data control. Few small buyers care about data control enough to pay more.

## How Zero Sum could sell it

A product with a small bill per month. We would need volume, support and uptime, which a one-person firm does not have. It could work as a line item under a Care plan (we host the tools we install), which is already in `model-open-source-setup-support-agency`.

## Price model

| Item | Amount |
|---|---|
| Setup | $0 to $100 |
| Monthly | $15 to $29 per app (to match Elestio) |
| Our cost | $4 to $10 per app on a shared VPS (guess) plus support time |

At 30 apps: about $600 revenue per month, about $200 cost, support time unknown. A single outage hits all clients at once (guess: 2 to 4 hours a month of founder time). It does not pay a $200 per hour floor.

## Quick test

No test is worth running. If anyone asks, run one app on a spare VPS for a month, log all update and incident minutes. Do not start before the setup-and-support model shows paying clients.

## Risks

Commodity price. Uptime and data-breach duty. AGPL if modified. Single-person support. Vendors with their own cloud undercut us. The upstream projects offer hosted plans that include licensed `ee` features we cannot resell.

## Scores (1-5, higher is better)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 2 | Nobody asks for 'hosting' by itself; they ask for the outcome. |
| Demand | 2 | Self-hosting pain is real among developers (blog posts), but the cheap hosts already serve them. |
| Build cost | 3 | Docker plus a script per app; multi-tenant tooling is more work (guess: 20 to 40 hours). |
| Run cost | 2 | Per-app cost is small, but backups, monitoring and support grow with clients. |
| Time to first $ | 3 | Fast to list, slow to reach volume (guess). |
| ZS fit | 2 | Not what Zero Sum is known for; agents help only a little. |
| Moat | 1 | No moat against Elestio, PikaPods and Coolify. |
| Risk | 2 | Uptime and data-breach duty on a one-person firm. |
| **Total** | **17/40** | Unweighted sum. Build cost, Run cost and Risk score high when the cost or risk is low. |

## Sources

- Video 1 (The Next New Thing, 44:14): https://www.youtube.com/watch?v=-rcNy4nN2lM
- Transcript with 30-second time marks: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/sources/video1-transcript.txt`
- GitHub stats: `gh api repos/<owner>/<repo>` and `.../releases`, run 2026-11-19.
- Google Trends via `pytrends` (US, last 12 months, 2026-11-19). Each number is a relative index inside one group of five terms, not search volume. Compare only inside a group. Trends is a weak signal here: every term is small.
- Hosting comparison (blog, unverified): https://dev.to/vikasprogrammer/i-compared-6-platforms-for-deploying-self-hosted-apps-in-2026-3j8
- Plane partners: https://plane.so/partners

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Managed open-source hosting (rank 36 of 41, skip)
- Scores: S 2, D 2, B 3, R 2, T 3, F 2, M 1, K 2. Weighted 22.5 of 52.5 (43 of 100).
- Setup: $0-100. Monthly: $15-29 per app. Our cost: $4-10 per app + support.
- Changes: kept
