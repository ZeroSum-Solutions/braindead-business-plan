# Model: niche custom CRM

- **Category:** Product built by us, sold as done-for-you plus monthly retainer. Best of the models if we use our own stack.
- **Verdict:** Test first. Build on `zs-business` (proprietary, ours), not on an AGPL CRM.
- **Video:** 25:23 to 27:10, with the lead-in at 20:37. Jesse: 'the way a CRM for a pet store works is totally different than the CRM for a venture firm'; the Ferrari-dealership idea of a CRM full of custom fields (26:10); 'it's less going to be a tech firm and more people who know how to take something like this and build a custom CRM' (26:40). Andrew's dentist example: recall reminders for a missed six-month visit (25:10).

## What it is

A CRM shaped for one trade: its fields, stages, reminders and follow-up. Examples from the video: car dealer, dentist. The CRM comes with an agent that sends the follow-ups. The firm owns the build, the client rents it.

## What we already have

`/Users/zero-suminc./projects/zs-business` is our own business system: CRM, booking, inbox, automations, approvals, owner dashboard, an HTTP API and an MCP adapter (README). It runs on Supabase, Vercel and Resend. Status: implemented, but "pilot data only (the invented Halden & Rowe tenant)" in the README, so no real client uses it yet. Copyright is ours ("All rights reserved"), so there is no AGPL duty. That is the big edge over building on an open-source CRM.

## Open-source bases (if we did not use ours)

| Repo | License | Stars | Last push |
|---|---|---|---|
| twentyhq/twenty | mostly AGPL-3.0, some files commercial, some packages MIT | 61,187 | 2026-11-19 |
| espocrm/espocrm | AGPL-3.0 | 3,645 | 2026-11-18 |
| SuiteCRM/SuiteCRM | AGPL-3.0 | 5,871 | 2026-11-04 |
| frappe/crm | AGPL-3.0 | 4,008 | 2026-11-19 |

(`gh api`, 2026-11-19; Twenty's LICENSE text read.) All copyleft: if we modify and host for others, we owe the source to those users. Using our own `zs-business` avoids that.

## What it does for an SMB

A tool that fits how the trade really works, instead of fields bolted on to HubSpot. Price anchors: HubSpot Starter around $20 per seat per month list and Salesforce Starter Suite $25 per user per month (search summary of vendor pages, conflicting; https://agiled.app/blog/hubspot-pricing). A custom build from an agency is quoted at $20,000 to $100,000 for an MVP, with maintenance at 15 to 20% of the build each year (agency blogs, so inflated by who writes them; https://www.raftlabs.com/blog/crm-development-cost). The video's point: cost is not the main pain; the missing 30% of features is (24:10).

## How Zero Sum could sell it

1. **Done-for-you:** "first workflow" from $5,000 (already on our price ladder in `BRIEF.md`).
2. **Retainer:** monthly care with new fields, reports and agent follow-ups.
3. **Product:** one vertical template (for example "recall and rebook") sold again and again after the first client. The first build is custom; the second is configuration.
4. **Why a vertical:** Jesse picks vertical as the way to win (12:05). It lets AEO pages and outreach speak one trade's words.

## Price model

| Item | Amount |
|---|---|
| Setup | $3,500 to $7,500 for the first client in a vertical (20 to 35 founder hours at $200; guess). Second client: $2,000 to $3,500 (configuration). |
| Monthly | $249 to $499: hosting, backups, new fields, agent follow-ups, monthly report. Under $1,000 per year per seat is the price story against custom builds. |
| Our cost | Supabase and Vercel per tenant: $0 to $25 per month (guess; shared multi-tenant keeps it low; plan details not checked here), Resend email, plus 1 to 2 founder hours per month. |

## Quick test

Local, no real data, no contact: configure `zs-business` for one invented trade (dental recall, or a dealership with 12 custom fields). Load 200 invented contacts. Build 3 agent follow-up flows with approval. Time it. Pass line: under 25 hours for the first vertical, under 8 hours for a second one (guess). Record a 2-minute demo for later use.

## Risks

- Never used by a real client; hidden gaps (imports, permissions, mobile).
- Client customer data and health data (dentists): privacy law (HIPAA in the US) rules out a casual start. Pick a vertical with plain contact data first.
- Support: the client expects us to be IT.
- One-person bus factor for the client's core system.
- Time to first dollar depends on finding one real client (needs contact, so not done here).
- Brief lists "CRM" in the agency scope but the scale is open.

## Scores (1-5, higher is better)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 3 | Easy to say for one trade ('a CRM that already speaks dental'); the buyer must feel the pain of generic CRM. |
| Demand | 3 | Trends, group 1: 'open source CRM' mean 28.4 (the highest term in the group) but falling; 'HubSpot alternative' mean 8.5. Real but diffuse. |
| Build cost | 3 | Core exists in `zs-business`; vertical config, onboarding and a real-client hardening pass remain: 25 to 40 hours first, then fewer (guess). |
| Run cost | 4 | Supabase, Vercel and email cost little per tenant (guess); human time is the main cost. |
| Time to first $ | 2 | Needs a vertical, a real client and a trial: 8 to 12 weeks (guess). |
| ZS fit | 4 | Uses zs-business, Mish site builds, AEO pages and agents. |
| Moat | 3 | Vertical templates and trade knowledge are harder to copy than an install. |
| Risk | 2 | Customer data, privacy duty, no real-client history yet, bus factor. |
| **Total** | **24/40** | Unweighted sum. Build cost, Run cost and Risk score high when the cost or risk is low. |

## Sources

- Video 1 (The Next New Thing, 44:14): https://www.youtube.com/watch?v=-rcNy4nN2lM
- Transcript with 30-second time marks: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/sources/video1-transcript.txt`
- GitHub stats: `gh api repos/<owner>/<repo>` and `.../releases`, run 2026-11-19.
- Google Trends via `pytrends` (US, last 12 months, 2026-11-19). Each number is a relative index inside one group of five terms, not search volume. Compare only inside a group. Trends is a weak signal here: every term is small.
- Our system: `/Users/zero-suminc./projects/zs-business/README.md`, `NOTICE`
- CRM price anchors (third-party): https://agiled.app/blog/hubspot-pricing
- Custom CRM build costs (agency blog): https://www.raftlabs.com/blog/crm-development-cost
- Twenty license text: `gh api repos/twentyhq/twenty/contents/LICENSE`

## Review corrections (2026-11-19)

- **Demand 2.** The demand figure came from a v1b Trends group scaled to its own peak, which cannot be compared across groups. No buyer data supports 3.
- **Run cost 2.** 1 to 2 hours a month plus hosting is $200 to $425 at $200 an hour.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Niche CRM on zs-business (rank 26 of 41, product)
- Scores: S 3, D 2, B 3, R 2, T 2, F 4, M 3, K 2. Weighted 27 of 52.5 (51 of 100).
- Setup: $3,500-7,500 first, $2,000-3,500 next. Monthly: $249-499. Our cost: $0-25 host + 1-2 h/mo.
- Changes: review: D 3->2 (no buyer data), R 4->2 (1-2 h/mo = $200-400)
