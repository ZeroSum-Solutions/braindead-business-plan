# Mautic (mautic/mautic)

Scan date 2026-11-19. Source: video 1 at 16:30 to 26:00 (the caption calls it "Matic"). Author of this doc: part-one agent.

## What it is
Open-source marketing automation: contacts and segments, forms and landing pages, email campaigns, visual
"if this then that" journeys, lead scoring and a basic CRM view. PHP (Symfony), MySQL, cron jobs. It started in
2013, belongs to the Mautic community, and is sold hosted through partners.
Sources: https://github.com/mautic/mautic, https://www.mautic.org/pricing

## Links
- Repo: https://github.com/mautic/mautic
- Hosted plans (partner Dropsolid): https://www.mautic.org/pricing
- Hosting directory: https://mautic.org/start-using-mautic/mautic-hosting/
- Forum, including agency threads: https://forum.mautic.org/t/paid-consultancy-demo-mautic-for-agencies/33014

## Licence and repo health (`gh api`, 2026-11-19)
| Item | Value |
|---|---|
| Licence | GPL-3.0 ("or any later version"; `composer.json` says GPL-3.0). We may host and sell services; changes we ship to others must stay GPL. GitHub shows "NOASSERTION" only because the licence file is custom text. |
| Stars / forks | 11,023 / 3,549 (matches the 11,000 and 3,500 in the video at 18:30) |
| Created | 2013-08-19 |
| Last push | 2026-11-18; release 7.2.2 on 2026-10-26 |
| Open issues | 352 (API count) |
| Stack | PHP 8.2+, Symfony, MySQL; repo has `AGENTS.md`, `CLAUDE.md`, `DESIGN.md`, so agents can work in it |
| Upgrades | `UPGRADE-3.0.md` to `UPGRADE-7.0.md` plus a PHP-to-Twig template guide: major versions force client migrations |
Health: active and community-run. Growth is slow for a 13-year-old project; the stars show interest, not install base.

## What it would do for an SMB
It sends the right email at the right time: welcome series, abandoned-form follow-up, appointment recall,
re-engagement, newsletters, with segments and scoring. It replaces a monthly tool such as GoHighLevel
($97 to $497 plus usage fees, secondary) or an ActiveCampaign-style product for owners who want control
and no per-contact fees.

## How Zero Sum could sell it
**Setup-and-support retainer for "follow-up" (the BRIEF's CRM and follow-up back end).** The hosts pitch an open-source agency
for firms that pay $50,000 a year for a CRM (24:30). Our SMBs do not spend that. The fit is the Launch Kit
client who needs booking reminders, welcome mail and a review request, set up once and kept running.
- Honest alternative: for small senders, a hosted tool (Brevo, MailerLite, Mailchimp free tiers; not priced here) is cheaper to run than a PHP stack we must patch (guess: check before selling).
- Mautic makes sense when the client wants data ownership, high volume without per-contact fees, or deep custom logic.
- The dentist idea (25:00) collides with recall tools that connect to practice software ($199 to $399 a month, secondary) and with health-data rules.

## Price model (guesses unless marked)
| | Value |
|---|---|
| Setup fee | $1,500 to $3,000: server, mail relay (SES or similar), SPF/DKIM/DMARC, forms, segments, 3 to 5 journeys, template build, training |
| Monthly fee | $300 to $500: hosting, updates, deliverability watch, one new journey a month |
| Our cost | VPS (4 GB class) about $20 to $40 a month (guess); mail relay a few dollars per 10,000 emails (guess; check current rates); about 3 to 4 hours a month |
| Marked competitor prices | Mautic managed by Dropsolid starts at EUR 247.50 a month (Essential) and EUR 1,237 a month (Professional) per an aggregator (secondary); GoHighLevel $97, $297, $497 a month (secondary) |
| Price check | Our $300 to $500 sits above Mautic's own managed Essential tier, so we must sell the build and the agent logic, not hosting |

## Rubric scores (1 to 5, higher is better)
| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 2 | "Email automation" is a hard sell to owners who just want bookings and reviews. The pitch works only for owners already feeling cost or limit pain with a tool. |
| Demand | 2 | Trends (market agent run): "Mautic" 1.1 and "HubSpot alternative" 0.9 versus "marketing automation" 39.3 over the last 52 weeks. People want the outcome, rarely the brand. Related queries are documentation and GitHub searches (developer interest). |
| Build cost | 2 | Install is fine; real work is deliverability, templates, tracking, cron and bounce handling, then a PHP upgrade path. WebSearch found one Mautic firm estimating 2 to 3 weeks for a basic deployment and 4 to 8 for CRM integration (secondary). |
| Run cost | 3 | A small VPS plus mail relay, but PHP and Symfony patching, backups and bounce monitoring are recurring work. |
| Time to first $ | 2 | A paying client needs a local build, a proof journey and a sales path; 6 to 10 weeks (guess). |
| ZS fit | 3 | Fills the BRIEF's "follow-up" gap and pairs with the website and booking builds; our agents can write journeys and copy. Not AEO. |
| Moat | 2 | GPL and widely known with hosting partners and agencies; our edge would be agent-written journeys plus a package priced for SMBs. |
| Risk | 2 | Email compliance and deliverability on our reputation; PHP security patches; major-version migrations; the dentist/health-data case adds HIPAA exposure (from memory). |
| **Total** | **18 / 40** | Third tier; revisit only if a client asks for it. |

## Quick-test idea (free, local)
1. Run Mautic in Docker (the repo supports DDEV and a devcontainer) on localhost; time clone to login.
2. Build one journey: a form submit triggers a welcome email, 3 days later a review request, using a local mail catcher (Mailpit) so nothing leaves the machine.
3. Have an agent produce the journey from a one-paragraph brief and measure how many UI steps a person still performs (the video's "agents run it" claim at 20:00 is the test).
4. Log RAM, setup time and what broke.
Done when: the journey fires in the mail catcher, and we know how much of the build an agent can do without a human in the UI.

## Risks
- Compliance: marketing email is regulated (CAN-SPAM, GDPR); the sender's reputation is the client's, and ours when we host.
- Maintenance cost can exceed the retainer.
- The video's "5 times more powerful" and the $50,000 CRM spend are not our buyer.
- GoHighLevel bundles CRM, SMS and calendar, so Mautic does not replace it one for one (my read of GHL's pitch; not tested).

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Mautic follow-up stack (rank 37 of 41, skip)
- Scores: S 2, D 2, B 2, R 2, T 2, F 3, M 2, K 2. Weighted 22 of 52.5 (42 of 100).
- Setup: $1,500-3,000. Monthly: $300-500. Our cost: VPS $20-40 + 3-4 h/mo.
- Changes: review: R 3->2 (3-4 h/mo)
