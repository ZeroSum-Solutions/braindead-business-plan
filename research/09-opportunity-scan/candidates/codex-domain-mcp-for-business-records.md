# Domain MCP over a small business's records

Slug: codex-domain-mcp-for-business-records. Source: Codex history mining, 2026-11-19. Total score: 24/40.

## What it is

Instead of a pile of generic tools, build a small, constrained MCP interface over the authoritative records of one business: facts, customers, appointments, campaigns. Codex's 2026-11-17 research recommends curated domain MCPs over zs-design and zs-business, with Executor, Zapier or Composio used only behind them.

Origin: Codex thread 01a1e806 (2026-11-16/17), 01a1e874, 01a1e87c; earlier MCP and API sharing 01a108d9 (2026-10-04).

## Links

- MCP research START-HERE: /Users/zero-suminc./Documents/Codex/2026-11-16/can-x20-2/outputs/design-mcp-research/START-HERE.md
- MCP research index: /Users/zero-suminc./Documents/Codex/2026-11-16/can-x20-2/outputs/design-mcp-research/index.html

## Licence and repo health (gh read-only, 2026-11-19)

- The research states it has not built or deployed the proposed new domain tools. The local zs-design and zs-business MCP surfaces already exist.

## What it does for an SMB

Lets an AI assistant read and update a client's records with permissions and approvals, instead of giving it raw database access.

## How Zero Sum could sell it

- Internal tool first (Business OS, ZAB agents). Later a setup service: custom MCP for a client's records.
- Not a standalone product for owners.

## Price model

- Setup: Guess: $2,000-$5,000 for a custom MCP for one client's records.
- Monthly: Guess: $150-$400 upkeep. Or fold into Run.
- Our cost: Build on existing zs-business MCP; marginal build is mostly review work.

Prices marked guess are mine, not sourced. Prices tied to a file are quoted from it.

## Rubric (1-5, higher is better; low cost and low risk score high)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 2 | Owners do not ask for an MCP; they ask for outcomes. |
| Demand | 2 | Guess; demand is from agencies and developers. |
| Build cost | 3 | Foundation exists; new contracts need tests. |
| Run cost | 4 | Hosted by us; light. |
| Time to first $ | 2 | Value shows up after agents are live. |
| ZS fit | 5 | Directly supports the ZAB agent runtime and Business OS. |
| Moat | 3 | Constrained contracts and approvals are hard to copy fast. |
| Risk | 3 | Write access to client records needs approval rules. |
| **Total** | **24/40** | |

## Quick test

Expose one read-only tool, 'approved business facts', and have an agent answer five client questions from it with sources.

## Risks

- Easy to over-build before any client asks for it.
- Security of write tools.

## Combines with AEO, agents, video

AEO: the facts tool is the single source for AEO fixes. Agents: core. Video: none.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Domain MCP for business records (rank 21 of 41, internal)
- Scores: S 2, D 2, B 3, R 4, T 2, F 5, M 3, K 3. Weighted 29 of 52.5 (55 of 100).
- Setup: $2,000-5,000 (later). Monthly: $150-400. Our cost: review time on zs-business MCP.
- Changes: kept
