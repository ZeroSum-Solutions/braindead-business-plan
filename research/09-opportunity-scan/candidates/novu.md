# Novu (novuhq/novu)

Scan date 2026-11-19. Source: video 1 at 06:30 to 08:30. Author of this doc: part-one agent.

## What it is
Notification and messaging infrastructure for software teams: one API to send Inbox, email, SMS, push and chat
messages, a workflow engine with digests, an embeddable `<Inbox />` React component, and a new
"Agent Communication Infrastructure" that connects an existing agent to Slack, Teams, Telegram, WhatsApp
and email through one conversation model.
**The video says it recovers customers whose card failed or whose trial lapsed (06:30). That is wrong.**
Novu does not watch payments. It could send the message once something else (Stripe) says a payment failed.
Sources: https://github.com/novuhq/novu (README), https://novu.co/pricing

## Links
- Repo: https://github.com/novuhq/novu
- Pricing: https://novu.co/pricing (crawled 2026-11-19)
- What Stripe already does for free: https://docs.stripe.com/billing/revenue-recovery/automations.md

## Licence and repo health (`gh api`, 2026-11-19)
| Item | Value |
|---|---|
| Licence | Mixed. `LICENSE-MIT` for most code (Copyright 2019 Noti-fire Apps Ltd). Code under `enterprise/packages` uses a proprietary Novu licence: internal use only, no sublicensing and no "commercial hosting services with the Software." |
| Stars / forks | 40,369 / 4,556 |
| Created | 2021-08-26 |
| Last push | 2026-11-19; release v3.20.0 on 2026-11-16 |
| Open issues | 98 (API count) |
| Stack | TypeScript, Nx monorepo, multiple services (API, workers, dashboard), MongoDB and Redis (from the repo layout and my memory; not run) |
Health: strong, funded company, daily commits. The open-core split is the catch: self-hosting is a "Enterprise" hosting option on the pricing page, so the free self-host path has limits we did not test.

## What it would do for an SMB
Almost nothing directly. It is a developer tool: a team with their own app wires it in to send notices.
A small business owner has no use for it. For a SaaS founder it saves building a notification layer.

## How Zero Sum could sell it
1. **Dunning "sell money" agency (the video's idea).** Weak: Stripe offers Smart Retries and billing automations in the dashboard, and it can send team and cancellation emails (Stripe docs). The market is subscription businesses with a payment processor only.
2. **Internal tool: agent-to-channel layer.** Novu's agent layer could put our agents into Slack, Telegram or email threads. We already post to Slack with `zs-slack`; the gain is small until we need clients to talk to agents in WhatsApp or Telegram. Test only if a canvas or portal feature needs it.
3. **Setup-and-support for SaaS founders.** A dev-adjacent buyer who can often read the docs. Low fit for our SMB message.

## Price model (guesses unless marked)
| | Value |
|---|---|
| Novu Cloud (marked, from pricing page) | Free 10,000 workflow runs a month; $30 a month for 30,000+; $250 a month for 250,000+; Enterprise custom, includes self-hosted option |
| Setup fee (us, SaaS founder) | $1,500 to $3,000 for a billing-event to message flow (Stripe webhooks, templates, preference centre) |
| Monthly fee (us) | $150 monitoring and tweaks |
| Our cost | Novu Cloud free tier $0 for small clients; self-host needs servers and our time |
| Reality check | A Stripe dashboard automation takes minutes and costs nothing, so we would compete with free |

## Rubric scores (1 to 5, higher is better)
| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 1 | No SMB owner asks for "notification infrastructure." The dunning pitch is "sell money," but Stripe covers the core. |
| Demand | 2 | 40k stars are developer interest. Trends run by market agent: "failed payment recovery" about 0.1; "dunning" about 24 but noisy (also a surname/psychology term). |
| Build cost | 2 | Monorepo with many services; the enterprise carve-out limits free self-host; days to weeks to a sellable flow (guess). |
| Run cost | 3 | Cloud free tier covers small clients; self-hosting adds servers and upgrades. |
| Time to first $ | 2 | Needs a SaaS client with Stripe; we have no such client now (guess). |
| ZS fit | 2 | Could serve the agent-in-Slack idea; not our AEO, web or agency work. |
| Moat | 1 | Strong free competitors (Stripe, Courier, Knock, Resend); no unique angle for us. |
| Risk | 2 | Licence limits on commercial hosting of EE code; sending customer messages touches billing data; the host's pitch misdescribes the tool, so buyers would be misled. |
| **Total** | **15 / 40** | Skip. |

## Quick-test idea (free, local)
Only if the agent-channel idea gets backing: run `npx novu@latest connect` or the Docker dev stack, connect one local test agent to a Slack test channel we own, and time it. Check which self-host features need the Enterprise licence. No customer contact. Done when we know whether the free self-host can serve an agent-to-Slack thread in under 2 hours.

## Risks
- The video's description is wrong; selling on it would mislead clients.
- Open-core: reading the licence before any hosted-for-others offer is essential.
- Competing with Stripe's free tools.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Novu (dunning) (rank 40 of 41, skip)
- Scores: S 1, D 2, B 2, R 3, T 2, F 2, M 1, K 2. Weighted 19 of 52.5 (36 of 100).
- Setup: $1,500-3,000. Monthly: $150. Our cost: free tier; self-host time.
- Changes: kept
