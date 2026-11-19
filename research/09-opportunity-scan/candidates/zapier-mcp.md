# Zapier MCP (agent access to Zapier apps)

- **Category:** Integration lane inside our agent builds. Not a product to sell.
- **Video:** Sponsor line, 31:12 to 31:43. 'A way to make it easier for your agent to connect and do its tasks without having to use up all of your tokens.' The episode is 'Presented by Zapier'. It is an ad read, not a review.
- **Open source?:** No. Closed hosted service.

## What it is

Zapier MCP gives an AI agent a Model Context Protocol endpoint to call Zapier actions (send email, add a row, create a task in thousands of apps). Pricing: https://zapier.com/pricing. Per the search summary of Zapier's pages (2026-11-19): MCP access is on every plan including Free; the Free plan has 100 tasks per month; one MCP tool call uses 2 tasks, so about 50 calls; Professional starts at $19.99 per month billed yearly ($29.99 monthly) for 750 tasks. Re-check the numbers on the live page before we quote them.

## What it does for an SMB

A client who already lives in Zapier can let an agent read and write in the same apps with no new code. For apps we already reach with our own tools (zs-business CRM and booking, Google, Slack), it adds little.

## How Zero Sum could sell it

1. **Done-for-you:** when a client's stack is a long tail of apps (a niche scheduler, an old accounting tool), the Zapier connector can be the cheapest bridge. We build the agent and the guardrails; the client owns the Zapier account.
2. **Retainer:** monitor the task count, so a runaway agent does not burn the client's quota.
3. **Internal:** a fallback connector for apps without an MCP server.
Zapier is a platform we depend on, not a thing we sell.

## Price model

| Item | Amount |
|---|---|
| Setup | $500 to $1,500 inside an agent build (connect 2 to 4 apps, scope permissions, approval steps) |
| Monthly | included in the Care plan ($99 to $199); no add-on |
| Our cost | $0. The client pays Zapier ($0 to about $30 per month for a small flow). Free-plan tests cost us nothing. |

## Quick test

Needs a free Zapier account (sign in as the default account via ZS Vault). Connect the MCP endpoint to one local agent, make 5 read calls and 1 write to a test sheet, then compare task use against the 100-task cap. Measure the call overhead in tokens against a direct API call. Free tier only. Not run yet.

## Risks

- Platform dependence and price changes.
- Task-based billing punishes chatty agents (2 tasks per call).
- Broad app permissions in an agent's hands: each write needs an approval step, in line with our rule that agents do not write client data without approval of the exact action.

## Scores (1-5, higher is better)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 2 | Easy to say, but it is plumbing; buyers want outcomes. |
| Demand | 3 | Trends, group 3: 'Zapier MCP' mean 3.3, growing slowly from 1.2 to 3.6 over the year. Small. |
| Build cost | 4 | Config work, no code. |
| Run cost | 4 | Client pays Zapier. Free plan covers tests. |
| Time to first $ | 3 | Only inside the first agent build that needs it. |
| ZS fit | 4 | Pairs with our agent builds and approval flow. |
| Moat | 1 | Anyone can wire it; Zapier pushes it to every plan. |
| Risk | 3 | Platform dependence; quota burn; permission scope. |
| **Total** | **24/40** | Unweighted sum. Build cost, Run cost and Risk score high when the cost or risk is low. |

## Sources

- Video 1 (The Next New Thing, 44:14): https://www.youtube.com/watch?v=-rcNy4nN2lM
- Transcript with 30-second time marks: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/sources/video1-transcript.txt`
- GitHub stats: `gh api repos/<owner>/<repo>` and `.../releases`, run 2026-11-19.
- Google Trends via `pytrends` (US, last 12 months, 2026-11-19). Each number is a relative index inside one group of five terms, not search volume. Compare only inside a group. Trends is a weak signal here: every term is small.
- Zapier pricing and MCP details (WebSearch summary, 2026-11-19): https://zapier.com/pricing and https://toolradar.com/tools/zapier-mcp/pricing

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Zapier MCP inside agent builds (rank 23 of 41, retainer)
- Scores: S 2, D 2, B 4, R 4, T 3, F 4, M 1, K 3. Weighted 28.5 of 52.5 (54 of 100).
- Setup: $500-1,500 inside a build. Monthly: in Care. Our cost: $0 (client pays Zapier).
- Changes: D 3->2
