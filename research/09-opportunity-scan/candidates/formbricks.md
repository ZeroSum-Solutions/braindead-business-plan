# Formbricks (open-source surveys and in-site questions)

- **Category:** Add-on to our site and AEO work (customer voice). Not a stand-alone product.
- **Video:** Item 10, 37:16 to 40:17. In-site pop-ups that ask 'why didn't you buy?' and 'what brought you here?'. Jesse: Qualtrics and SurveyMonkey grew huge, 'the survey I can believe fully' (43:19). Andrew: use the answers to copy your customers' own words (39:17).

## What it is

Formbricks builds surveys and short in-app questions. Repo: https://github.com/formbricks/formbricks. Pricing: https://formbricks.com/pricing.

## License and repo health

| Item | Value (checked 2026-11-19) |
|---|---|
| License | AGPL-3.0 for most code. The packages `js`, `android`, `ios`, `api`, `surveys` and `survey-ui` are MIT (the widget we would embed). `apps/web/modules/ee` is commercial. GitHub shows "Other". |
| Stars / forks | 13,265 / 2,624 |
| Last push | 2026-11-19. Releases 6.2.1 and 6.1.5 on 2026-11-17. 100+ commits in the last 30 days. |
| Open issues | 154 |
| Self-host | Docker and Postgres. The local dev stack also starts SpiceDB, Valkey, RustFS, Hub and Cube (README), so it is heavier than it looks. |
| Pricing page | Community Edition free forever. The Experience Suite is quote-only, priced by responses and workspaces. The crawled page lists no small-plan cloud price (not checked further). It has a "Partners and resellers" section. |

Healthy. The AGPL core plus an MIT widget is a workable mix: the widget runs on the client's page, the server stays ours.

## What it does for an SMB

It collects the reasons visitors leave or buy, in their own words. That text feeds three things we already sell: site copy, FAQ and answer blocks for AEO (our baseline found 0 of 13 pages with direct-answer blocks; see `research/07-aeo-baseline`), and the monthly care report. It also costs a solo operator almost nothing to read.

## How Zero Sum could sell it

1. **Add-on to the Launch Kit ($1,500):** a "Customer Voice" pack: one site pop-up, one post-booking survey, a monthly digest written by an agent.
2. **Care plan perk:** the monthly digest is a reason to keep paying the $99 per month.
3. **Internal:** run it on zerosumsolutions.com to learn buyer language before the 2027-01-27 launch.
It is not a stand-alone product; a free Google Form does the basic job.

## Price model

| Item | Amount |
|---|---|
| Setup | $300 one-off (widget, two survey flows, thanks page) |
| Monthly | $29 for the digest and survey tuning |
| Our cost | $0 to $10 per client on one shared self-hosted instance (guess); one instance serves many clients with a workspace each. Founder time about 20 minutes per month if the digest is agent-written. |

## Quick test

Run Formbricks in Docker locally. Embed the MIT widget on a local copy of a ZS `/for/*` page. Time the setup and read idle RAM with `docker stats`. Then feed 10 invented answers to an agent and see if the digest is useful. Targets: under 30 minutes, under 2 GB idle (guess). No real visitors.

## Risks

- Survey answers are personal data (privacy law, consent text). We must host and delete them right.
- AGPL server code: a modified server shown to client users triggers the source offer; keep it unmodified.
- Low response counts on small sites make the digest thin.
- The maker is moving up-market (enterprise quotes), so the free self-host path could narrow.

## Scores (1-5, higher is better)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 3 | 'Ask visitors why they did not buy' is easy to say. Many small owners will not ask, so we must show the digest. |
| Demand | 3 | Trends, group 2: 'Formbricks' mean 1.3, small. Stars are high (13,265) and survey tools are a proven SaaS category (Jesse at 38:17). |
| Build cost | 4 | Docker plus Postgres; the widget is MIT and drops into any site. |
| Run cost | 3 | One shared instance for many clients is cheap, but the full stack has several services. |
| Time to first $ | 3 | Can ride along with the Launch Kit sales we already plan: 3 to 5 weeks (guess). |
| ZS fit | 4 | Feeds site copy and AEO answer blocks; an agent writes the digest. |
| Moat | 2 | Many free survey tools; our edge is the bundle and the agent digest. |
| Risk | 3 | Privacy duties and thin data on small sites; license mix is workable. |
| **Total** | **25/40** | Unweighted sum. Build cost, Run cost and Risk score high when the cost or risk is low. |

## Sources

- Video 1 (The Next New Thing, 44:14): https://www.youtube.com/watch?v=-rcNy4nN2lM
- Transcript with 30-second time marks: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/sources/video1-transcript.txt`
- GitHub stats: `gh api repos/<owner>/<repo>` and `.../releases`, run 2026-11-19.
- Google Trends via `pytrends` (US, last 12 months, 2026-11-19). Each number is a relative index inside one group of five terms, not search volume. Compare only inside a group. Trends is a weak signal here: every term is small.
- License text: `gh api repos/formbricks/formbricks/contents/LICENSE`
- Pricing page (crawl4ai, 2026-11-19): https://formbricks.com/pricing
- Our AEO baseline: `/Users/zero-suminc./projects/zs-agent-business/research/07-aeo-baseline/README.md`

## Review corrections (2026-11-19)

- **Price.** 20 founder minutes a month is about $67, plus hosting. $29 a month loses money. Price at $99 a month.
- **Data rule.** Survey answers are client records. BRIEF line 106 says they live in zs-business only, so pipe them there or get Devin's approval.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Formbricks Customer Voice pack (rank 14 of 41, retainer)
- Scores: S 3, D 2, B 4, R 4, T 3, F 4, M 2, K 3. Weighted 31.5 of 52.5 (60 of 100).
- Setup: $300. Monthly: $99. Our cost: $0-10 + 20 min/mo.
- Changes: D 3->2; review: R 3->4 (20 min = $67/mo), price $29->$99
