# Website workflow testing and monitoring

Slug: codex-website-workflow-testing-bombadil. Source: Codex history mining, 2026-11-19. Total score: 26/40.

## What it is

Repeatable automated checks of enquiry forms, booking, onboarding and account flows, with evidence when a check fails. Idea I27 in the Codex list. In November Devin also asked Codex to find Bombadil, a property-based UI testing tool mentioned in a video, and star it.

Origin: Codex thread 01a1b438 (I27), 01a1dc0d (2026-11-14), 01a1e82e (2026-11-16), 01a1e995 (2026-11-17).

## Links

- Bombadil: https://github.com/antithesishq/bombadil
- browser-use: https://github.com/browser-use/browser-use
- Codex 30-idea doc (I27): /Users/zero-suminc./Documents/Codex/2026-11-06/hey-can-you-go-ahead-and/outputs/2026-11-11-youtube-repositories-and-business-ideas.md

## Licence and repo health (gh read-only, 2026-11-19)

- antithesishq/bombadil: MIT, 2,752 stars, push 2026-11-18 (gh).
- browser-use/browser-use: MIT, 121,467 stars, push 2026-11-19.
- I did not read the Bombadil threads' results beyond their summaries; its fit for form flows is unverified.

## What it does for an SMB

Tells an agency or small software business at once when a form or booking path breaks, with a screenshot and the failing step.

## How Zero Sum could sell it

- Setup-and-support retainer: build checks, run them on a schedule, respond to failures.
- Add-on inside the Fix package ('a tested customer path') and an internal QA tool for ZAB and client sites.

## Price model

- Setup: $500-$1,500 (guess).
- Monthly: $150-$400 for scheduled checks and response (guess).
- Our cost: Runs on our machines or a small CI job; $0 metered. 2-4 hours setup per site (guess).

Prices marked guess are mine, not sourced. Prices tied to a file are quoted from it.

## Rubric (1-5, higher is better; low cost and low risk score high)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 3 | Value shows only when something breaks; hard to sell as prevention. |
| Demand | 3 | Guess; agencies running many client sites are the best buyer. |
| Build cost | 3 | Checks must be written per site. |
| Run cost | 4 | Headless runs are cheap. |
| Time to first $ | 3 | Sell as an add-on to a Fix project first. |
| ZS fit | 4 | We need this for our own sites and the Fix path anyway. |
| Moat | 2 | Tools are open; trust and response time are the service. |
| Risk | 4 | Low; read-only or staging checks, no personal data. |
| **Total** | **26/40** | |

## Quick test

Plant a harmless failure in a staging form and check the test detects it and produces a screenshot (the Codex first test).

## Risks

- Flaky tests create noise and cancel the retainer.
- Property-based UI testing may suit apps more than brochure sites.

## Combines with AEO, agents, video

AEO: also checks that key pages stay reachable. Agents: browser agents run the checks. Video: screen recordings of failures double as proof clips.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Website workflow testing (Bombadil) (rank 12 of 41, retainer)
- Scores: S 3, D 3, B 3, R 4, T 3, F 4, M 2, K 4. Weighted 33.5 of 52.5 (64 of 100).
- Setup: $500-1,500. Monthly: $150-400. Our cost: 2-4 h per site; $0 cash.
- Changes: kept
