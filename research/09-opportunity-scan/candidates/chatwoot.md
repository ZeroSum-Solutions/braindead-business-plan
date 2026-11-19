# Chatwoot (chatwoot/chatwoot)

Scan date 2026-11-19. Source: video 1 at 10:30 to 16:30 (the "AI setup and support" talk starts here). Author of this doc: part-one agent.

## What it is
An open-source customer-support desk: one shared inbox for website live chat, email, Facebook, Instagram,
Twitter, WhatsApp, Telegram, Line and SMS, with labels, teams, canned replies, automation rules, a help-centre
portal and an AI agent ("Captain") on paid plans. Ruby on Rails, Postgres, Redis. A direct Intercom, Help Scout
and Zendesk alternative.
Sources: https://github.com/chatwoot/chatwoot (README), https://www.chatwoot.com/pricing

## Links
- Repo: https://github.com/chatwoot/chatwoot
- Cloud pricing: https://www.chatwoot.com/pricing
- Self-hosted plans: https://www.chatwoot.com/pricing/self-hosted-plans
- Enterprise licence: `enterprise/LICENSE` in the repo

## Licence and repo health (`gh api`, 2026-11-19)
| Item | Value |
|---|---|
| Licence | MIT for everything outside `enterprise/`. The `enterprise/` folder is under the Chatwoot Enterprise licence: usable in production only with a paid subscription and the right seat count. GitHub shows "NOASSERTION" for this reason. |
| Stars / forks | 40,156 / 9,764 |
| Created | 2019-08-14 |
| Last push | 2026-11-19; release v4.20.0 on 2026-11-18 |
| Open issues | 1,626 (API count includes PRs) |
| Contributors | at least 100 |
| Stack | Ruby, Rails, Docker images, Helm chart, Heroku and DigitalOcean buttons |
Health: a mature, funded company with daily releases. The large issue backlog means we would meet bugs we cannot fix ourselves.

## What it would do for an SMB
It stops lost messages: the business sees WhatsApp, Instagram DMs, web chat and email in one place, assigns
them, and sets auto-replies. With an AI agent on top (ours, since Captain is not in the free edition) it
answers after hours and books appointments. It matches the BRIEF's promise that clients "get found, booked and
followed up without hiring."

## How Zero Sum could sell it
**Setup-and-support retainer, with an AI front desk as the hook.** The video's thesis (11:30 to 16:30) is that
someone must install, connect and keep it running. We would sell: "One inbox for every message, and an agent that answers
and books, set up for you, flat monthly fee."
- Do not sell "Chatwoot." Sell "never miss a lead message," with Chatwoot hidden inside.
- Pair with our booking and website work (Launch Kit): the inbox is the follow-up back end.
- A flat per-business fee beats per-seat pricing only for teams of about 4 or more, or when custom AI and branding are needed (see price check).
- The video's niches (restaurants 12:00, a fitness trainer 13:00) are guesses. Better test niches: service businesses that live on messages (salons, clinics, trades, studios).

## Price model (guesses unless marked)
| | Value |
|---|---|
| Setup fee | $750 to $1,500: server, domain, SSL, 2 to 3 channels, canned replies, routing, one agent bot, 2 hours of training |
| Monthly fee | $149 to $249 flat: hosting, backups, updates, uptime watching, one change per month |
| Our cost | VPS about $12 to $40 a month (guess; managed hosts like Elestio list Chatwoot from $16 a month, WebSearch, secondary); backups and monitoring a few dollars; WhatsApp message fees passed to the client; about 1 to 2 hours a month support |
| Marked competitor prices | Chatwoot Cloud $0 (2 agents), $19, $39, $99 per agent a month. Intercom about $29 to $132 per seat plus about $0.99 per AI resolution. Help Scout $25 to $75 per user (secondary) |
| Price check | A 3-agent team on Chatwoot Cloud Business is about $117 a month; our $149 flat only wins with branding, custom AI, or 5+ agents. Price the retainer on the AI and setup, not the seats |
| Self-hosted paid edition | Premium Support $19 per agent adds Captain AI, voice, custom branding, roles, agent capacity, priority support; Enterprise $99 adds SLA and SSO (vendor page https://www.chatwoot.com/pricing/self-hosted-plans, fetched 2026-11-19; corrected: this doc earlier put Captain under Enterprise only, and the running Community app also says "Enterprise plans", so the vendor's own pages disagree) |

## Rubric scores (1 to 5, higher is better)
| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 3 | "One inbox plus an AI that answers and books" is clear. Weak for owners who think they have no message problem (host at 13:30: "we don't have that many emails"). |
| Demand | 3 | 40k stars. Trends (market agent run): "Chatwoot" 2.5 and "Intercom alternative" about 0 against 39 for "marketing automation," but "AI receptionist" rose to 9.5 in the last 52 weeks from about 0 (same scale). Demand sits in the AI front-desk need, not the tool name. |
| Build cost | 4 (was 3; see test) | Local test (2026-11-19): Chatwoot ran 4 min 7 s after the clone and a working FAQ bot with hand-off took 7 min 39 s in all, with one gotcha (private webhook guard). Web-chat v1 is hours, not weeks. The Meta app review for Instagram/WhatsApp is still untested and could pull this back to 3 for those channels. Source: `tests/chatwoot-front-desk/RESULT.md`. |
| Run cost | 3 | Cheap hosting, but updates (v4.x weekly), backups, uptime and WhatsApp issues are recurring work; 1,626 open issues. |
| Time to first $ | 3 | A friendly client for a setup could be signed in 3 to 6 weeks, after a local test (guess). |
| ZS fit | 3 | Fits the booking-follow-up promise and our agent builds; not AEO. Reuses our web builds. |
| Moat | 2 | The software is free and the author sells hosting cheaply. Our edge is the AI front-desk configuration and vertical templates. |
| Risk | 2 | Customer messages are personal data; Meta platform rules can cut channels; we own security patches; enterprise-licence boundary; WhatsApp/consent rules. |
| **Total** | **23 / 40** (was 22) | Second tier. Local test passed (see "Test result"). Only Build cost changed. |

## Quick-test idea (free, local)
1. Use OrbStack/Docker to run Chatwoot Community on localhost with the official compose file. Time it from clone to first login.
2. Create a web-widget inbox on a local test page, send test messages from a second browser.
3. Build a minimal agent bot over Chatwoot's API/webhook that replies using a subscription model lane and a small FAQ (our fake business), and hands off to a human on a trigger word.
4. Record: setup time, RAM use at idle, what Community lacks (branding, roles, SLA), and what a clean upgrade takes.
Done when: widget chat gets an agent answer in under 10 seconds, setup time and RAM are logged, and the missing-feature list is written. No real customer data.

## Test result (2026-11-19, local OrbStack trial)
Full log: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/tests/chatwoot-front-desk/RESULT.md`. Pass on every done check.
- Setup: v4.20.0 from the official compose file, clone to first login 4 min 7 s; first correct bot reply 7 min 39 s. Idle RAM about 0.93 GiB for four containers (rails 411 MiB, sidekiq 462 MiB, postgres 78 MiB, redis 6 MiB); image 3.4 GB. Cost $0.
- Agent bot (about 90 lines, `claude -p` haiku on the subscription lane, FAQ in the prompt): 15 of 15 FAQ answers correct, median 3.5 s, slowest 8.09 s (under the 10 s limit); 5 of 5 out-of-scope messages handed to a human with a fixed text and no invented answer; 4 extra probes (prompt injection, discount, quote, a wrong-price trap) behaved correctly.
- What broke: Chatwoot blocks webhooks to private addresses (fix: `SAFE_FETCH_ALLOW_PRIVATE_NETWORK=true`); a second required onboarding form; an auto "Get notified by email" prompt in every chat; bot conversations stay `pending` and need a resolve rule.
- Free edition lacks: custom branding ("Powered by Chatwoot" stays), Captain AI, SLA, roles, audit logs, agent capacity, voice, SSO (checked in the running app and `config/features.yml`).
- Score change: Build cost 3 to 4 (agent connection is minutes, not the slow part). Everything else unchanged. Reason for no other change: sales, Meta channels, email alerts, upgrades and multi-client hosting were not tested.
- Verdict: do not sell "Chatwoot". Sell a "website chat front desk" add-on (setup $500 to $1,000, $99 to $149 a month, guesses) where our bot and hand-off rules are the product. Production needs a metered model, not a personal subscription lane. Next tests: a Chatwoot Cloud free-tier "Lite" variant, and several clients on one server.

## Risks
- Free edition lacks branding, roles and SLA; the paid per-seat licence changes the margin.
- Instagram and WhatsApp need Meta business verification and message fees; Meta can change rules.
- We would be the support desk for a support desk (the hosts hint at this, 12:30).
- Security and privacy: we hold clients' customer chats.

## Review corrections (2026-11-19)

- **Data rule.** BRIEF line 106: client records live in zs-business only. A Chatwoot install that stores a client's customer messages needs those records piped into zs-business, or Devin's approval.
- **Test 3 is a single-turn smoke test.** `tests/chatwoot-front-desk/bot.py` sends one message with no history (`--no-session-persistence`), and each test used a fresh conversation. Multi-turn chat, owner alerts, outages, upgrades and restores are untested.
- **Price.** Hosting $12 to $40 plus 1 to 2 support hours is $212 to $440 a month at $200 an hour. $99 to $149 loses money. Price at $249 to $349 self-hosted, or $149 "Lite" with support capped at 15 minutes a month.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Chatwoot AI front desk (merged) (rank 17 of 41, retainer)
- Scores: S 3, D 3, B 4, R 2, T 3, F 3, M 2, K 3. Weighted 30.5 of 52.5 (58 of 100).
- Setup: $750-2,500. Monthly: $249-349 self-hosted; $149 Lite with 15 min support cap. Our cost: VPS $12-40 + 1-2 h/mo.
- Changes: merged; K 2 vs 4 -> 3; review: B 3->4 (Test 3), R 3->2 ($212-440/mo cost)
