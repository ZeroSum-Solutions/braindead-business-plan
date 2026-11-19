# Candidate: Computers for agents (boat.dev, Orgo, Agent Web) and the "agents are customers" idea

Source: Video 2 at 10:30-13:00. Host: boat.dev "just reached a million dollars in annual recurring revenue"; "building for agents is the new building for customers"; Orgo is in the same YC batch; he also mentions a founder of "Agent Web", a browser for agents.
Date checked: 2026-11-19. Evidence: `.../sources/video2-evidence/boat-arr-club.md`, plus Orgo and Boat pricing pages fetched into the scratchpad (`sources/review-evidence/crawls/orgo.ai-*.md`, `misc/`).
Category: market lesson. The product itself (infrastructure) is not a fit for us. One narrow resale idea at the end.

## What it is
- boat.dev: persistent Ubuntu cloud VMs as sandboxes for AI agents. SSH and Docker, instant snapshots, disk-level forking, per-second billing "starting at $20 a month".
- Orgo (https://www.orgo.ai): Linux, Windows and Mac desktops that agents use like a person. Hourly Linux pricing from $0.023 per hour (small) to $0.202 per hour (XL). Plans: Starter $29 per month, Growth $99 per month (page copy, 2026-11-19).
- Agent Web: only named in the video. I did not research it. Unverified.

## The $1M ARR claim (checked)
- Source: ARR Club, "Boat Hit $1M ARR in 22 Months After 6 Pivots, Growing 10x in Two Months" (https://www.arr.club, copy `boat-arr-club.md`). It quotes founder Anicet Nougaret and shows a company chart of $1.02M.
- Details there: six pivots; $10K ARR after 16 months; $100K after four more; $200K in one month; $1M the month after. "Four-fifths of the ARR arrived in the last two months". Subscriptions are "only a fraction of total revenue".
- This is a self-reported figure carried by one secondary site. It is not audited, and run rate and ARR are mixed up in the text. I treat it as "real traction, size unverified".
- Lesson, in my words: the company found demand only after five misses. Agent infrastructure demand is real today, but it rewards infrastructure companies with capital, not a one-person agency.

## License and repo health
Not open source. Both are paid hosted services. No repo to check.

## What it does for an SMB
Nothing directly. SMB owners do not buy agent VMs. Our own agents could use one (for example a Mac or Windows desktop for a task our local Mac cannot do).

## How Zero Sum could use or sell it
- Internal: rent one only when a task needs an isolated Windows or Mac desktop. This costs money, so it needs Devin's approval first (rule: a new vendor costs money, ask Devin). Our current lane is local machines and agent-browser (free).
- Selling: not recommended. Reselling cloud compute has thin margin and high support. A narrow idea is "agent-ready" onboarding for SMB tools (a clean API or llms.txt so agents can buy and book on a client's site). That is the AEO plus feed work already in the ChatGPT listing candidate, not a new product.

## Price model
Resale is not recommended, so no price. For reference, Orgo's own prices above are the cost basis if we ever resell: Starter $29 per month.

## Rubric scores
| Score | Value | Reason and evidence |
|---|---|---|
| Sellability | 1 | SMB owners do not need agent computers. |
| Demand | 3 | Strong among builders (Boat's growth chart, Orgo's YC batch), none among our customers. |
| Build cost | 1 | Real infrastructure work. |
| Run cost | 2 | Metered hosting; Orgo hourly from $0.023 to $0.202. |
| Time to first $ | 1 | No path for a solo agency. |
| ZS fit | 1 | Different business. |
| Moat | 1 | Funded competitors. |
| Risk | 2 | Spend, abuse and security duties; resale needs a new vendor. |
Total 12 of 40.

## Quick test
None. Read only. If Devin wants it for our agents, ask first, because it costs money.

## Risks
- The $1M figure is unverified.
- Selling infrastructure to agents ties us to a vendor we do not control.
- Any use needs spend approval.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Agent computers (Boat, Orgo) (rank 41 of 41, skip)
- Scores: S 1, D 2, B 1, R 2, T 1, F 1, M 1, K 2. Weighted 14.5 of 52.5 (28 of 100).
- Setup: none. Monthly: none. Our cost: Orgo from $29/mo.
- Changes: review: D 3->2 (no SMB buyers)
