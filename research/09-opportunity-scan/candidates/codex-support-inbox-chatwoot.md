# Shared support inbox setup (Chatwoot)

Slug: codex-support-inbox-chatwoot. Source: Codex history mining, 2026-11-19. Total score: 24/40.

## What it is

Connect a client's channels (website chat, email, social) into one shared inbox with assignment rules, canned replies and an escalation path. Idea I03 in the Codex list.

Origin: Codex thread 01a1b438 (2026-11-07).

## Links

- Codex 30-idea doc (I03): /Users/zero-suminc./Documents/Codex/2026-11-06/hey-can-you-go-ahead-and/outputs/2026-11-11-youtube-repositories-and-business-ideas.md
- Chatwoot: https://github.com/chatwoot/chatwoot

## Licence and repo health (gh read-only, 2026-11-19)

- chatwoot/chatwoot: 40,156 stars, push 2026-11-19. LICENSE says MIT for everything outside the enterprise/ directory; enterprise/ has its own licence (read via gh).

## What it does for an SMB

One place where every customer message lands, with an owner, a reply template and a visible status.

## How Zero Sum could sell it

- Setup-and-support retainer; self-host on a small VPS or use the vendor's cloud plan.
- Internal tool for the Business OS Inbox if built later.

## Price model

- Setup: $1,000-$2,500 (guess).
- Monthly: $200-$500 admin and improvements (guess).
- Our cost: Small VPS about $10-$30 per month (guess), or vendor cloud. 3-6 setup hours.

Prices marked guess are mine, not sourced. Prices tied to a file are quoted from it.

## Rubric (1-5, higher is better; low cost and low risk score high)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 3 | Clear but undramatic; owners often already use email or a social inbox. |
| Demand | 3 | Guess; works best for teams of 3+ people. |
| Build cost | 4 | Install and configure; no custom code. |
| Run cost | 3 | Patching and uptime fall on us when self-hosted. |
| Time to first $ | 3 | Needs a client with multi-channel inbound. |
| ZS fit | 3 | Overlaps Business OS Inbox, which would replace it. |
| Moat | 1 | Off-the-shelf tool. |
| Risk | 4 | Low legal risk; check the enterprise/ directory is not used. |
| **Total** | **24/40** | |

## Quick test

Install locally, route one fake enquiry from a web form to an assigned staff member, and measure the time to reply.

## Risks

- Business OS plans to own this surface; a client built on Chatwoot may need migration.
- Self-hosting means we carry security updates.

## Combines with AEO, agents, video

AEO: none. Agents: a draft-reply agent can sit inside it. Video: none.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Chatwoot AI front desk (merged) (rank 17 of 41, retainer)
- Scores: S 3, D 3, B 4, R 2, T 3, F 3, M 2, K 3. Weighted 30.5 of 52.5 (58 of 100).
- Setup: $750-2,500. Monthly: $249-349 self-hosted; $149 Lite with 15 min support cap. Our cost: VPS $12-40 + 1-2 h/mo.
- Changes: merged; K 2 vs 4 -> 3; review: B 3->4 (Test 3), R 3->2 ($212-440/mo cost)
