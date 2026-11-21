# Papermark (open-source DocSend alternative)

- **Category:** Not worth selling. At most, point clients to Papermark's own hosted free plan.
- **Video:** Item 8, 31:43 to 33:45. Used for sales decks and data rooms; the hosts say it tells you who opened your doc and for how long.

## What it is

Papermark shares documents through links and shows page-by-page analytics (who viewed, how long). It also sells data rooms for deals. Repo: https://github.com/papermark/papermark. Site and pricing: https://www.papermark.com/pricing.

## License and repo health

| Item | Value (checked 2026-11-19) |
|---|---|
| License | AGPL-3.0 for most code. Folders `ee/` and `app/(ee)` are under a commercial license (`LICENSE` header text). GitHub shows "Other". |
| Stars / forks | 9,413 / 1,438 |
| Last push | **2026-08-28**, 83 days ago. 0 commits in the last 30 days. |
| Latest release | v0.22.0 on 2025-12-06 |
| Open issues | 240 |
| Self-host needs | Postgres, S3 or Vercel Blob, Resend (email), Tinybird (analytics). README lines 43 to 59 and "Tinybird Instructions". |

The repo went quiet in late August. That may be a pause, a private fork, or a slowdown. Mark it a guess.

## What it does for an SMB

A consultant, agency or founder sends a proposal or deck and sees if it was opened. Useful, but a small need. Free tools and Google Drive links cover most cases.

## How Zero Sum could sell it

Product: no. Service: no. Retainer: no. The hosted Papermark plans are Free (EUR 0, 50 documents), Pro (EUR 24 per month) and Business (EUR 59 per month, 3 seats). We cannot beat that on price. The only use for us is internal: track whether prospects open our sales kit PDFs. For that, use the free hosted plan, not a self-hosted copy.

## Price model

| Item | Amount |
|---|---|
| Setup | $0. We would not sell it. |
| Monthly | $0 |
| Our cost | Self-hosting pulls in Tinybird and Resend. Both are metered vendors, so a new vendor means asking Devin first. The hosted Free plan costs $0. |

## Quick test

None worth running. If Devin wants a feel for it, sign up for the Free hosted plan and send one test link to ourselves. No spend, no outside contact.

## Risks

- Stalled repo and a split AGPL plus commercial license.
- Self-hosting adds two metered third parties.
- Tracking who opens a document touches privacy rules for some recipients (guess; check before any use on real people).

## Scores (1-5, higher is better)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 3 | 'DocSend, but free' is clear, but few small businesses send tracked decks. |
| Demand | 2 | Trends, group 2: 'Papermark' mean 3.0, 'DocSend alternative' mean 0.3. Tiny. |
| Build cost | 2 | Needs Postgres, S3, Resend and Tinybird. Tinybird setup is a manual CLI step. |
| Run cost | 2 | Tinybird and Resend are metered vendors (cost and new-vendor approval). |
| Time to first $ | 3 | Fast to install, slow to find a buyer (guess 4 to 6 weeks). |
| ZS fit | 2 | Does not touch AEO, sites or agents. |
| Moat | 1 | The maker sells a hosted plan at EUR 0 to 59 per month and already serves 'trusted by 80,000+ companies' (its own claim). |
| Risk | 2 | Quiet repo (83 days), AGPL plus commercial split, extra vendors. |
| **Total** | **17/40** | Unweighted sum. Build cost, Run cost and Risk score high when the cost or risk is low. |

## Sources

- Video 1 (The Next New Thing, 44:14): https://www.youtube.com/watch?v=-rcNy4nN2lM
- Transcript with 30-second time marks: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/sources/video1-transcript.txt`
- GitHub stats: `gh api repos/<owner>/<repo>` and `.../releases`, run 2026-11-19.
- Google Trends via `pytrends` (US, last 12 months, 2026-11-19). Each number is a relative index inside one group of five terms, not search volume. Compare only inside a group. Trends is a weak signal here: every term is small.
- Repo license text: `gh api repos/papermark/papermark/contents/LICENSE`
- README stack list: `gh api repos/papermark/papermark/contents/README.md`
- Pricing page (crawl4ai, 2026-11-19): https://www.papermark.com/pricing

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Papermark (rank 35 of 41, skip)
- Scores: S 3, D 2, B 2, R 2, T 3, F 2, M 1, K 2. Weighted 23.5 of 52.5 (45 of 100).
- Setup: $0. Monthly: $0. Our cost: metered Tinybird + Resend.
- Changes: kept
