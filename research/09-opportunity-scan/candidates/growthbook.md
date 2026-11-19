# GrowthBook (open-source A/B testing and feature flags)

- **Category:** Skip as a product. Maybe an internal tool after launch.
- **Video:** Item 9, 33:45 to 37:16. Andrew: 'it replaces Optimizely'. Jesse: 'I do have skepticism that it's actually a good solution'. Andrew admits his own site has too little traffic to test (35:16).

## What it is

GrowthBook runs A/B tests and feature flags and reports the statistics. Repo: https://github.com/growthbook/growthbook. Pricing: https://www.growthbook.io/pricing.

## License and repo health

| Item | Value (checked 2026-11-19) |
|---|---|
| License | MIT, except three `enterprise` folders under the GrowthBook Enterprise License (`LICENSE`). GitHub shows "Other". |
| Stars / forks | 8,621 / 911 |
| Last push | 2026-11-19. Releases v5.2.1 (2026-11-16) and v5.2.0 (2026-11-03). 100+ commits in the last 30 days. |
| Open issues | 907 |
| Self-host | `docker-compose.yml` has two services: `growthbook` and `mongo`. |

Healthy, and the easiest of the five to run. The core is MIT, so we could host it for clients without copyleft duties.

## What it does for an SMB

It tells a site owner which headline or page wins. That needs traffic. A solo operator with a few hundred visits a month cannot reach a valid result in a useful time (general stats rule; the hosts say the same at 35:16). The growth gain is small for our segment.

## How Zero Sum could sell it

Product: no. Service: a "conversion test" package for the rare client with 5,000+ visits a month (guess threshold). Internal: after the public launch on 2027-01-27 we could test our own offer-page headlines. Even then, GrowthBook's hosted Starter plan is free (3 users, 1 project, unlimited flags, experiments and traffic), so self-hosting gives us nothing.

## Price model

| Item | Amount |
|---|---|
| Setup | $750 for a test plan plus 2 experiments (only for clients above the traffic threshold) |
| Monthly | $0 as a product. A per-test fee of $300 each is simpler (guess). |
| Our cost | $0 on the hosted Starter plan. Pro is $40 per seat per month if a client needs more. |

## Quick test

Run `docker compose up` locally, add one flag and one experiment on a static ZS page, and time it. Target under 45 minutes. Low priority.

## Risks

- No traffic, no result. We would sell something that cannot work for most of our clients.
- Wrong stats readings by non-experts lead to bad decisions and blame.
- The enterprise folders are proprietary; do not edit them.

## Scores (1-5, higher is better)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 2 | Easy to say, hard to use well. Solo operators lack traffic and ideas for tests (Andrew at 35:16). |
| Demand | 2 | Trends, group 2: 'GrowthBook' mean 17.5 but spiky and developer-driven; no SMB pain found. |
| Build cost | 4 | Two containers, MIT core, hosted free plan exists. |
| Run cost | 4 | $0 on the hosted Starter plan; two small containers if self-hosted. |
| Time to first $ | 2 | Needs a client with traffic first. 8+ weeks (guess). |
| ZS fit | 2 | Fits our site work only after launch traffic exists. |
| Moat | 1 | Free hosted plan from the maker, plus many rivals. |
| Risk | 3 | MIT and healthy repo; risk is misread stats and no traffic. |
| **Total** | **20/40** | Unweighted sum. Build cost, Run cost and Risk score high when the cost or risk is low. |

## Sources

- Video 1 (The Next New Thing, 44:14): https://www.youtube.com/watch?v=-rcNy4nN2lM
- Transcript with 30-second time marks: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/sources/video1-transcript.txt`
- GitHub stats: `gh api repos/<owner>/<repo>` and `.../releases`, run 2026-11-19.
- Google Trends via `pytrends` (US, last 12 months, 2026-11-19). Each number is a relative index inside one group of five terms, not search volume. Compare only inside a group. Trends is a weak signal here: every term is small.
- License text: `gh api repos/growthbook/growthbook/contents/LICENSE`
- Pricing page (crawl4ai, 2026-11-19): https://www.growthbook.io/pricing
- Compose file: `gh api repos/growthbook/growthbook/contents/docker-compose.yml`

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: GrowthBook conversion tests (rank 31 of 41, skip)
- Scores: S 2, D 2, B 4, R 4, T 2, F 2, M 1, K 3. Weighted 25 of 52.5 (48 of 100).
- Setup: $750 plan + 2 tests. Monthly: $300 per test. Our cost: $0 on hosted Starter.
- Changes: kept
