# Plane and ZS LazyGurl: should Zero Sum sell it?

- **Category:** Internal tool (keep). Product (not recommended). Plane partner services (weak fit).
- **Verdict:** Do not sell ZS LazyGurl as a product. Keep it as our own tool. Sell the agent-queue setup inside bigger offers.
- **Video:** Item 6, 27:10 to 31:12. Andrew Warner pitches it as agentic project management that replaces Linear and monday.com. His co-host Jesse says no: 'I hate project management' (27:41) and 'this interface feels like a relic' (28:41).

## What it is

Plane is an open-source work tracker (Jira, Linear and ClickUp alternative). ZS LazyGurl is our private fork of Plane v1.4.3 with our own design (`DESIGN.md`), an agent queue (`zs-plane`), an agent hub, an idea pipeline, Jev in the app, a GitHub App PR gate, web push and an iPhone app. It holds the ENG, ZSB and ZAB boards. It runs on the Mac mini behind Tailscale Funnel, by invite only.

Links:
- Upstream: https://github.com/makeplane/plane (pricing https://plane.so/pricing, self-hosted https://plane.so/self-hosted, partners https://plane.so/partners)
- Our fork: `ZeroSum-Solutions/zs-lazygurl` (private), local `/Users/zero-suminc./projects/zs-lazygirl-src/plane`. `git log` shows 17 commits since the 2026-11-11 import, the newest on 2026-11-19.

## License and repo health (upstream)

| Item | Value (checked 2026-11-19) |
|---|---|
| License | AGPL-3.0 (`LICENSE.txt`; README says "licensed under the GNU Affero General Public License v3.0") |
| Stars / forks | 62,760 / 6,466 |
| Last push | 2026-11-18. Latest release v1.5.0 on 2026-11-16. About 95 commits in the last 30 days. |
| Open issues | 1,167 |
| Contributors | about 186 (last page of the contributors API) |
| Our lag | We are on v1.4.3. Upstream is v1.5.0. We carry a design layer, so each merge costs work. |
| Stack size | `docker-compose.yml` lists 13 services: web, admin, space, api, worker, beat-worker, migrator, live, plane-db, plane-redis, plane-mq, plane-minio, proxy. |

Upstream also ships a paid Commercial Edition (license key, "Prime CLI"). We use the AGPL community code only.

## What it does for an SMB

A shared board for tasks, sprints and docs. For a solo operator with no team it adds little. Plane Free is $0 for up to 12 users, Pro is $6 per seat per month and Business is $13 (https://plane.so/pricing). A hosted copy from us competes with upstream's own free tier. The one thing we have that upstream does not show is the agent queue: tickets that an agent claims, works and hands back with proof. Upstream's pricing page now mentions agents ("Agents draw from a separate workspace pool"), so that edge may shrink (guess).

## How Zero Sum could sell it

1. **Product (hosted board):** weak. See scores.
2. **Done-for-you service:** "agent-run work board". We set up a board plus the queue so a client's own agents (Claude, Codex) pick up tickets. This fits clients who already run agents. It is a niche today.
3. **Setup and support retainer:** fold the board into the Care plan as a perk, not a line item.
4. **Internal tool:** yes. It is already how we run ENG, ZSB and ZAB.
5. **Plane partner:** Plane's program pays services revenue for migration, implementation, training and support, and pitches the Jira Data Center sunset (no new sales March 2026, read-only March 2029). The buyers there are mid-size and enterprise teams, not our solo-operator segment. Not a fit now.

## Price model (only if we sold it)

| Item | Amount |
|---|---|
| Setup | $500 one-off: workspace, domain, invites, the agent queue wired to the client's repo and Slack |
| Monthly | $49 flat per workspace, up to 10 users |
| Our cost | $5 to $20 per month per client (guess): a shared instance is cheap, one VPS per client is about $20. Plus founder time for upgrades. |
| Anchor | Plane Pro at 10 seats is $60 per month from upstream, with no setup. |

At $49 per month, one hour of support wipes out the margin at our $200 per hour floor. That is why we say no.

## Quick test

Internal only, no spend, no contact: (1) start a second workspace on the local Docker stack, time the tenant setup, invite and agent-queue install; (2) read `docker stats` for the idle RAM of the 13 services; (3) confirm the app shows a source link, as AGPL section 13 needs for a modified version that other people use. Pass line: new tenant in under 30 minutes and under 4 GB idle (guess targets).

## Risks

- **AGPL section 13:** a modified fork that other people use over the network must offer them the source. Commentary on how far this reaches is mixed. Get a lawyer's view before we host it for a client. (Sources: FSF text via https://socket.dev/glossary/agpl and https://writing.kemitchell.com/2021/01/24/Reading-AGPL.)
- **Merge debt:** we trail upstream by one minor version and carry a UI layer.
- **One host:** production runs on one Mac mini.
- **Support load:** a PM tool is used daily, so every bug reaches us.
- **Upstream closes the gap:** Plane is adding agents and has a partner program.

## Scores (1-5, higher is better)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 2 | One sentence is easy ('a work board for your agents') but solo operators have no team to track; the hosts rejected it (27:41, 28:41). |
| Demand | 2 | Trends, group 1: 'Plane project management' mean 6.1 against 'open source CRM' 28.4. No SMB pain found. Weak. |
| Build cost | 3 | Fork already runs. A sellable v1 needs tenant setup, billing, backups per client and an AGPL source link: 40 to 80 hours (guess). |
| Run cost | 3 | 13 containers per instance. One VPS per client is about $20 per month (guess); a shared instance is cheaper but weaker on isolation. |
| Time to first $ | 2 | No billing or tenant flow yet. 6 to 10 weeks to a paid client (guess). |
| ZS fit | 4 | We use it every day and the agent queue (`zs-plane`) depends on it. |
| Moat | 1 | AGPL code, free upstream tier ($0, 12 users), upstream cloud at $6 per seat, upstream adds agents. |
| Risk | 2 | AGPL section 13 duty, merge debt, one host, daily-use support. |
| **Total** | **19/40** | Unweighted sum. Build cost, Run cost and Risk score high when the cost or risk is low. |

## Sources

- Video 1 (The Next New Thing, 44:14): https://www.youtube.com/watch?v=-rcNy4nN2lM
- Transcript with 30-second time marks: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/sources/video1-transcript.txt`
- GitHub stats: `gh api repos/<owner>/<repo>` and `.../releases`, run 2026-11-19.
- Google Trends via `pytrends` (US, last 12 months, 2026-11-19). Each number is a relative index inside one group of five terms, not search volume. Compare only inside a group. Trends is a weak signal here: every term is small.
- Plane pricing page (crawl4ai, 2026-11-19): https://plane.so/pricing
- Plane partner program page (crawl4ai, 2026-11-19): https://plane.so/partners
- Our repo facts: `git log` in `/Users/zero-suminc./projects/zs-lazygirl-src/plane`; `DESIGN.md`; `~/.claude/docs/agents-reference.md`.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Plane / ZS LazyGurl as a product (rank 34 of 41, internal)
- Scores: S 2, D 2, B 3, R 3, T 2, F 4, M 1, K 2. Weighted 24 of 52.5 (46 of 100).
- Setup: $500. Monthly: $49 per workspace. Our cost: $5-20 + upgrades.
- Changes: kept (keep internal)
