# Sellbird (ethanplusai/sellbird)

Scan date 2026-11-19. Source: video 1 at 00:30 to 02:30. Author of this doc: part-one agent.

## What it is
An open-source outbound sales agent. It finds local businesses, reads their websites for "buying signals,"
finds the owner, verifies one email address, writes a short cold-email sequence, and (with approval) sends
it from a Gmail, Microsoft 365 or SMTP mailbox. It reads and drafts replies and honours opt-outs. Formerly
called Harvey (renamed in 0.4.0, Nov 2026). It thinks through the Claude Code CLI or Codex CLI on a
subscription, so there is no model API bill.
Sources: https://github.com/ethanplusai/sellbird (README), https://sellbird.ai

## Links
- Repo: https://github.com/ethanplusai/sellbird
- Docs read: `docs/deliverability.md`, `docs/signals-and-pipeline.md`, `docs/how-it-works.md`, `docs/roadmap.md`
- Hosted version: https://sellbird.ai (early access, request only, no price listed)
- Local crawl: `sources/review-evidence/crawls/ (sellbird.ai crawl, copied from the scratchpad)`

## Licence and repo health (`gh api`, 2026-11-19)
| Item | Value |
|---|---|
| Licence | AGPL-3.0 (LICENSE file). Harvey 0.3.x and earlier were MIT; that code keeps an MIT notice in NOTICE. |
| Stars / forks | 6,583 / 1,355 |
| Created | 2026-03-12 (8 months old) |
| Last push | 2026-11-18; latest release v0.4.0 on 2026-11-06 |
| Open issues | 65 (the API count includes PRs) |
| Contributors | 29 (first 100 commits visible) |
| Owner | one person's account, created 2025-12-16, 469 followers |
| Stack | Python 3.11+, SQLite dashboard on localhost:5555, Docker supported on Linux |
Health: very active and young. Risk of one-maintainer abandonment and of breaking changes before 1.0 ("minor versions can still change behaviour," CHANGELOG). The maintainer also sells the hosted version.

## What it would do for an SMB
It gives a small business a steady stream of outbound emails to a defined target list, with an inbox that
answers replies and books calls. Best fit: a business that sells to other local businesses (web design, bookkeeping, HVAC supply, B2B services) and has no sales hire.

## How Zero Sum could sell it
1. **Internal tool (best first use).** Run Sellbird for our own AEO-audit outreach. It already has signals we sell against: `BLOCKS_AI_CRAWLERS`, `NO_SCHEMA_MARKUP`, `NO_ONLINE_BOOKING`, `BLOG_STALE`, `NO_WEBSITE`, `UNCLAIMED_LISTING`. Each email can quote one real, checkable gap, which is the AEO audit pitch. We could add our `aeo.js` score as a custom signal through its extension hooks (`docs/extensions.md`; not tested).
2. **Done-for-you outbound service.** We set up domains, inboxes, DNS, warmup and the signal list; we approve and tune the queue weekly. The client pays; the client's own Claude or ChatGPT plan powers it.
3. Not a product: the author sells the hosted version and the code is free.

## Price model (all dollar figures are guesses unless marked)
| | Internal tool | Done-for-you service |
|---|---|---|
| Setup fee | $0 | $1,000 (domains, 3 inboxes, SPF/DKIM/DMARC, warmup plan, signal and copy setup) |
| Monthly fee | $0 | $600 (queue approvals, reply handling, weekly report) |
| Our cost | about $25 to $60 a month: Google Workspace about $7 per inbox (README figure), 1 to 3 inboxes, a sending domain about $12 a year, warmup service (TrulyInbox price not checked) | per client: same hardware cost, about $50 to $100 a month, plus 3 to 5 human hours a month |
| Model cost | $0 on our Max lane for our own use | $0 only if the client's own plan powers it. Using our single seat for many clients is a terms risk (see Risks) |

## Rubric scores (1 to 5, higher is better)
| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 3 | "We run outbound for you" is one sentence and SMBs understand leads. But cold email as a service is crowded and the hosts themselves doubt quality (01:00 to 02:30). Internal use needs no sale. |
| Demand | 4 | 6,583 stars and 1,355 forks in 8 months. Outbound is a standing SMB pain. Counter-signal: reply rates are about 3.4% (Instantly benchmark via secondary source). |
| Build cost | 4 | Clone, `pip install`, point at `claude`. The repo ships a `CLAUDE.md` that walks Claude Code through setup. About 1 to 2 days to a tuned dry run; most time is DNS and signal tuning. |
| Run cost | 4 | No model bill on a subscription; mail and domain are cents to dollars per day. Human approval time is the real cost. |
| Time to first $ | 2 | README says to warm a new mailbox 2 to 4 weeks and ramp 10 to 20 sends a day. First meeting from our own outreach is about a month out; a paid client is later. |
| ZS fit | 4 | Feeds the AEO audit funnel, runs on subscription lanes, approval Outbox matches our rule that a person approves every send to a real person (BRIEF section 6). This scan only dry-runs it, because the scan rules bar contact with real people. |
| Moat | 1 | Open source, widely forked, author sells hosted, many AI SDR tools. Our edge would be the AEO signal and the audit follow-up, not Sellbird. |
| Risk | 2 | CAN-SPAM fines up to $53,088 per email (their doc); GDPR/PECR; deliverability burn; AGPL network clause if we modify and host it for clients (must offer source); pre-1.0 churn; subscription terms for automated multi-client use (unverified, check Anthropic and OpenAI terms before serving clients). |
| **Total** | **24 / 40** | |

## Quick-test idea (free, no contact)
Dry run only, on this machine:
1. Clone to a scratch folder (no git edits in zs-agent-business). Run `sellbird train https://zerosumsolutions.com`.
2. `sellbird signals --confirm free` then `sellbird discover` with OpenStreetMap for one city and trade.
3. Do not configure a mailbox. Export the CSV with `sellbird export`.
4. Check three things: list quality (are 20 rows real, local, reachable), signal accuracy on 10 sites by hand, and the draft emails in the Outbox (do they quote a real finding). Time every step.
Done when: we have a 20-row list, a hand-check score, and 5 drafts, with nothing sent.

## Risks
- Legal and reputation: we would be the sender of record for any client.
- Deliverability needs domains and warmup; that is money (small) and weeks.
- Model lane: Sellbird says "check the terms and usage limits of the provider you choose" (`docs/how-it-works.md`). Do not run client campaigns on our shared Max seat without reading the current terms.
- AGPL: running it unmodified for our own use is fine; offering a modified version as a hosted service to clients requires publishing our changes.
- OSM discovery is thin for trades; better sources cost per 1,000 listings (small).
- The hosts' own doubt (02:00: "are they the right companies?") is the real product risk: list quality decides everything.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Sellbird (own AEO-audit outreach) (rank 19 of 41, internal)
- Scores: S 3, D 3, B 4, R 4, T 2, F 4, M 1, K 2. Weighted 30 of 52.5 (57 of 100).
- Setup: $0 internal; $1,000 as service. Monthly: $600 as service. Our cost: $25-60/mo inboxes + approval time.
- Changes: D 4->3
