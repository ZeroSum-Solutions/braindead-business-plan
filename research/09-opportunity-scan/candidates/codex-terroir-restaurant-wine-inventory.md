# Terroir: AI-forward wine inventory for restaurants and collectors

Slug: codex-terroir-restaurant-wine-inventory. Source: Codex history mining, 2026-11-19. Total score: 21/40.

## What it is

A wine inventory and discovery app for three users: restaurant teams, serious collectors and weekend enthusiasts. Devin asked Codex, Grok and Opus to compare Vivino, Bevrly, InVintory and Vinify. They advised starting restaurant-first on top of Terroir, which already has pilot flows for receiving, exact-bottle service, count review, collections and discovery. REA was planned to map competitor workflows.

Origin: Codex thread 01a1bf06 (2026-11-09 to 11-16); earlier wine threads 019fe59c (2026-08-09), 01a0269a (2026-08-21), 01a04c14 (2026-08-29), names only.

## Links

- Terroir pilot README: /Users/zero-suminc./projects/terroir-rebuild/README.md
- Vinify features: https://home.vinify.app/features/
- InVintory hospitality: https://invintory.com/hospitality/
- WineBox: https://github.com/jdrumgoole/winebox
- Cellar Door: https://github.com/golive-ready-llc/cellar-door

## Licence and repo health (gh read-only, 2026-11-19)

- jdrumgoole/winebox: MIT, 2 stars, push 2026-08-21. Tiny.
- golive-ready-llc/cellar-door: AGPL-3.0, 4 stars, push 2026-11-16. Tiny.
- Devin cancelled and asked to delete his Vinify trial account in the same thread; no competitor code was kept.

## What it does for an SMB

A restaurant counts, receives and serves wine against one ledger, and guests see only bottles that are really in stock.

## How Zero Sum could sell it

- Product (SaaS per venue) plus onboarding service.
- Separate from the agent business.

## Price model

- Setup: Guess: $0-$500 onboarding.
- Monthly: Guess: $99-$299 per restaurant per month. No price in the thread.
- Our cost: Hosting and AI matching usage; small per venue (guess).

Prices marked guess are mine, not sourced. Prices tied to a file are quoted from it.

## Rubric (1-5, higher is better; low cost and low risk score high)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 3 | Clear pain at restaurants, but incumbents exist (Vinify, InVintory hospitality). |
| Demand | 3 | Guess; competitor reviews not checked here. |
| Build cost | 2 | Full inventory, POS link and count flows take months. |
| Run cost | 4 | Cheap hosting. |
| Time to first $ | 2 | Needs a pilot restaurant and live readiness check. |
| ZS fit | 2 | A wine product, not an agent-business service. |
| Moat | 3 | Restaurant-specific ledger and AI matching could stick. |
| Risk | 2 | Reverse engineering a competitor's signed-in app raises terms-of-service and IP questions. |
| **Total** | **21/40** | |

## Quick test

Run one restaurant count close next to the owner's current process and measure staff time, wrong adjustments and duplicate posts after a retry (the thread's own test).

## Risks

- Live readiness of Terroir is unverified (the thread says so).
- One-for-one cloning for study is fine; shipping a clone is not.

## Combines with AEO, agents, video

AEO: restaurants and wine lists are AEO surfaces. Agents: AI invoice matching. Video: none.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Terroir restaurant wine inventory (rank 24 of 41, skip)
- Scores: S 3, D 3, B 2, R 4, T 2, F 2, M 3, K 2. Weighted 28 of 52.5 (53 of 100).
- Setup: $0-500. Monthly: $99-299 per venue. Our cost: small hosting.
- Changes: kept (separate product)
