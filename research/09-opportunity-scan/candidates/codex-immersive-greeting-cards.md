# Immersive AR greeting cards

Slug: codex-immersive-greeting-cards. Source: Codex history mining, 2026-11-19. Total score: 20/40.

## What it is

A printed card with an image target. A phone camera opens a personalized 3D scene with the buyer's message, photo, video and music. Codex built a local feasibility prototype that compares two open image trackers (the MIT-licensed 8th Wall engine and MindAR).

Origin: Codex threads 01a1e700 (2026-11-16/17), 01a1e73a, 01a1edf3 (2026-11-18).

## Links

- Prototype README: /Users/zero-suminc./Documents/Codex/2026-11-16/okay-i-have-idea-basically-for/outputs/immersive-card-prototype/README.md
- Phase one brief: /Users/zero-suminc./Documents/Codex/2026-11-16/okay-i-have-idea-basically-for/outputs/immersive-card-prototype/immersive-cards-phase-one-brief.md
- MindAR: https://github.com/hiukim/mind-ar-js

## Licence and repo health (gh read-only, 2026-11-19)

- hiukim/mind-ar-js: MIT, 2,768 stars, last push 2024-06-11. Stale (gh, 2026-11-19).
- 8thwall/engine: 168 stars, push 2026-04-06, GitHub shows no licence; the prototype README calls it MIT, so verify before shipping.
- The README says the prototype runs on a private HTTPS tailnet address and is a feasibility test only, with no public deployment.

## What it does for an SMB

Not an SMB service. Consumer gift product; a florist, gift shop or event business could resell it.

## How Zero Sum could sell it

- Product (consumer, print and digital). Possibly white-label for gift shops.
- No price appears in the Codex files. Everything below is a guess.

## Price model

- Setup: None for the buyer; our build is internal.
- Monthly: None.
- Our cost: Guess: $8-$15 per card at retail with print and fulfilment cost $2-$5, plus hosting for scenes. Needs a print vendor, which is new spend.

Prices marked guess are mine, not sourced. Prices tied to a file are quoted from it.

## Rubric (1-5, higher is better; low cost and low risk score high)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 3 | Delightful demo, but gift buying is a one-off. |
| Demand | 2 | Guess; no demand test exists. |
| Build cost | 2 | Tracking quality across phones and light, content upload flow, print. |
| Run cost | 3 | Hosting scenes is cheap; support for failed scans is not. |
| Time to first $ | 2 | Needs print, payment and fulfilment first. |
| ZS fit | 2 | Off the agent-business path. |
| Moat | 3 | Design and content library can differentiate; the tech is open. |
| Risk | 3 | Camera permission, user media privacy, trademark of gift imagery. |
| **Total** | **20/40** | |

## Quick test

Print 10 cards, give them to friendly people, and count how many open the scene and send it on. Needs Devin for any spend.

## Risks

- Image tracking is sensitive to light and print quality.
- Personal photos and videos need privacy handling.

## Combines with AEO, agents, video

AEO: none. Agents: an agent could generate the personalized scene. Video: strong; scene assets are video and motion.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Immersive greeting cards (rank 29 of 41, skip)
- Scores: S 3, D 2, B 2, R 3, T 2, F 2, M 3, K 3. Weighted 26 of 52.5 (50 of 100).
- Setup: none. Monthly: none. Our cost: $2-5 print per card + new vendor.
- Changes: kept
