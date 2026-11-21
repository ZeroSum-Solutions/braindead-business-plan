# Video 1 claims: "Open Source projects guaranteed to grow your business"

Video: https://www.youtube.com/watch?v=-rcNy4nN2lM (The Next New Thing, 44 min).
Transcript: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/sources/video1-transcript.txt`
(raw captions: `video1-raw.vtt`).

Written 2026-11-19 by the part-one agent. This file covers 00:00 to 26:00 (Sellbird, marketingskills, Novu,
Hyperagent ad, Chatwoot, the "AI setup and support" talk, Mautic). This file covers part one only (00:00 to 26:00).
Part-two claims (26:00 to end) live in the v1b candidate docs, one per tool or model (see METHOD.md).

## Read this first
- The captions are auto-generated and look machine-translated: product names are garbled ("Matic" is
  Mautic, "Muse" is probably Intercom or a similar tool, "Maddox" is unclear). Quotes below are
  paraphrases of the caption text, not verbatim speech. Check the audio before quoting anyone.
- The show is "Presented by Zapier" (00:30) and has a Hyperagent ad read (08:30 to 10:30). Treat product
  praise in those stretches as promotion.
- Verdicts: **Holds** (we confirmed it), **Partly** (true in part or true with a catch), **Does not hold**
  (we found evidence against), **Unverified** (no source we could reach; plausible or not).
- Repo numbers were read with `gh api` on 2026-11-19. Prices came from vendor pages (crawl4ai) or
  WebSearch snippets of third-party guides; those are marked "(secondary)".

## Claims

| # | Time | Claim (paraphrase) | Verdict | Evidence |
|---|---|---|---|---|
| 1 | 00:00 | Each tool is open source, "free, customizable and executable by your AI." | Partly | Cores are free, but licences differ: Sellbird AGPL-3.0, marketingskills MIT, Mautic GPL-3.0, Chatwoot MIT plus a paid `enterprise/` folder, Novu MIT plus a proprietary enterprise folder that bars commercial hosting. GitHub's API shows "NOASSERTION" for Novu, Chatwoot and Mautic because of these mixes. `gh api repos/<r>/contents/LICENSE*`. |
| 2 | 00:00 | marketingskills turns your AI "into a $100,000-a-year marketing agency." | Unverified, hype | The repo is 53 markdown skill folders (`gh api repos/coreyhaines31/marketingskills/contents/skills`). No revenue or client evidence in the repo or the video. The author sells an agency, courses and a paid agent from the README, so the skills also feed his funnel. |
| 3 | 00:30 | Sellbird finds companies, finds the right person, verifies email, writes cold email and monitors replies. | Holds | README table: find companies, signals, decision maker, email check (verified/risky/guess/invalid), write and send, handle replies. https://github.com/ethanplusai/sellbird |
| 4 | 00:30 | Sellbird replaces "Apollo plus an agent plus this and that." | Partly | README says "Prospecting tools: None. No Apollo, ZoomInfo, Clearbit or Clay." But the default free source is OpenStreetMap, which the docs admit is thin for trades (under 2,000 US roofers). Better lists need paid sources (DataForSEO, Serper), $0.37 per 1,000 listings on the cheapest. `docs/signals-and-pipeline.md`. |
| 5 | 01:00 | "You can run it on your own setup or pay them to host it." | Partly | Hosted sellbird.ai exists but is "early access", request-only, no price shown (crawl4ai of sellbird.ai on 2026-11-19). |
| 6 | 01:30 | Everyone will become immune to AI cold email; reply rates are falling. | Holds (direction) | Snippet citing Instantly's benchmark: average cold reply rate 3.43% in 2026 (secondary, Modern Outreach newsletter via WebSearch). Sellbird's own deliverability doc says main-domain or day-one volume "lands you in spam permanently." |
| 7 | 02:00 to 02:30 | Test it by running 10 prospects by hand versus the tool and compare. | Holds (good advice) | Matches the repo's own design: nothing sends until you approve it in the Outbox. Use it as our quick test. |
| 8 | 03:00 | Corey Haines "turned all the tools he uses for SaaS marketing into skills" (cold email, ad copy and more). | Holds | 53 skills incl. `cold-email`, `copywriting`, `competitors`, `ai-seo`, `programmatic-seo`, `schema`. 61,343 stars, 8,946 forks, MIT, release v2.14.13 on 2026-11-18. |
| 9 | 03:30 | Each competitor deserves a comparison page; with a few Claude Code questions the skill makes it; helps SEO and ChatGPT traffic. | Partly | A `competitors` skill exists. "Helps ChatGPT traffic" is untested; it is the same AEO claim we are testing in ZAB-6 and ZAB-50. |
| 10 | 04:00 to 04:30 | "Versus" pages are among the most-searched keywords; "nobody has any excuses." | Unverified | No keyword data shown. Plausible for big brands (Coca-Cola vs Pepsi); weak for a small local business. |
| 11 | 05:00 | Output is good for some things (welcome emails) but weak for programmatic SEO because it has no connected data. | Holds | The hosts admit it. The README's partner list sells that missing data (AIsa for Semrush/Ahrefs/DataForSEO data). |
| 12 | 05:30 to 06:30 | Geo programmatic SEO ("best CRM in St. Louis") worked well for one host's early business. | Unverified | Anecdote. Risk we know from memory, not re-checked today: Google's 2024 spam policy on scaled low-value content can penalise mass thin pages. |
| 13 | 06:30 | Novu "helps you recover customers whose card failed or who did not continue a trial." | **Does not hold** | Novu's README: "open-source communication infrastructure for agents and products": one API to send Inbox, email, SMS, push, chat notifications, plus an agent-messaging layer. It does not detect failed payments or trials. Stripe already has built-in revenue recovery (Smart Retries, billing automations): https://docs.stripe.com/billing/revenue-recovery/automations.md |
| 14 | 07:00 | Dunning tools "remove the human element" and bring a lot of business. | Holds (for dunning tools in general) | Stripe's own docs build a "custom dunning flow." Not specific to Novu. |
| 15 | 07:30 to 08:30 | "Sell money": an agency that recovers cancelled or failed customers. | Partly | The sales idea (sell a measurable dollar result) is sound. The vehicle is wrong: Stripe does the core recovery for free in the dashboard, and Google interest in "failed payment recovery" is about 0.1 on a 0 to 100 scale in a Trends run by the market agent (`trends_raw.json`, same scratchpad). Only subscription businesses with a payment processor have this pain. |
| 16 | 08:30 to 10:30 | Hyperagent is a team agent platform; hosts use it daily; they were "not paid" for the read. | Unverified, promotional | The segment is a sponsor-style read with a credit link. The claim of "no payment" cannot be checked. Not in our repo scope. |
| 17 | 10:30 | Chatwoot merges Instagram, WhatsApp, web chat, email and SMS into one inbox. | Holds | README: live chat, email, Facebook, Instagram, Twitter, WhatsApp, Telegram, Line, SMS. https://github.com/chatwoot/chatwoot |
| 18 | 11:00 | Intercom and Help Scout charge per user, so teams limit who gets a seat; self-hosting lets you add everyone. | Partly | Intercom seats about $29 to $132 per month plus about $0.99 per Fin resolution; Help Scout $25 to $75 per user (secondary, WebSearch). Chatwoot Community Edition is $0 per agent, but it lacks custom branding, roles and permissions, SLA, agent capacity, Captain AI and priority support; those need $19 (Premium Support) or $99 per agent (Enterprise). https://www.chatwoot.com/pricing/self-hosted-plans |
| 19 | 11:00 | You can plug your own AI agent into Chatwoot. | Partly | Chatwoot's own AI (Captain) is not in Community Edition. Our own agent would connect through the API and webhooks; that is custom work. |
| 20 | 11:30 | Business model: open source it, host it for people who will not host. | Holds | Chatwoot Cloud $0/$19/$39/$99 per agent per month, 15,000+ orgs claimed (https://www.chatwoot.com/pricing). Mautic's hosting is sold by a partner, Dropsolid (https://www.mautic.org/pricing). |
| 21 | 12:00 | Restaurants could use it and would need someone to set it up. | Unverified, doubtful | Pure speculation. A restaurant's channels are Google Maps, OpenTable and phone. Chatwoot's 1,626 open issues and Rails stack mean support load lands on us. |
| 22 | 13:00 | A fitness trainer who misses Instagram DMs is the ideal Chatwoot user. | Partly | Chatwoot supports Instagram. Self-hosting Meta channels needs our own Meta app and app review (from memory, not re-checked; test it). |
| 23 | 13:30 | "I copy the repo URL, give it to my agent and tell it to set it up." | Partly | Works for a demo. Production needs email deliverability, backups, updates, security. A Mautic pricing guide lists those as the "hidden costs" (secondary, WebSearch on 2026-11-19). |
| 24 | 14:30 | Hosts no longer contact support; they ask ChatGPT or Claude Code. | Unverified (anecdote) | Says nothing about owners who do not use agents, which is who we would sell to. |
| 25 | 15:00 | The founder of Open SEO now says "I'm in the game of hosting these repos" and Y Combinator funds it. | Partly | OpenSEO is an MIT SEO tool from Every App Inc with a managed host at openseo.so and a YC listing (directory, secondary, WebSearch). Whether the company now hosts "all these repos" is not confirmed. |
| 26 | 15:00 to 16:30 | Millions of small businesses need an on-demand "AI IT person" to set up apps; it could grow like Shopify agencies. | Partly | The Shopify agency market is real but Shopify built and funds it (partner program; ecosystem revenue figures range from $1.3B to $12.5B in secondary sources). No open-source project has a partner programme at that scale. The demand claim is a thesis, not data. |
| 27 | 16:30 | Marketing automation vendors "charge $100 a month, then $500, and it keeps going up." | Holds | GoHighLevel: $97, $297, $497 per month plus SMS/call/email usage fees (secondary, WebSearch). |
| 28 | 17:00 | Mautic replaces tools like GoHighLevel. | Partly | Mautic is email-and-journey automation. GoHighLevel also bundles CRM, funnels, calendar, SMS, phone and white-label "SaaS mode". The hosts admit ActiveCampaign is a closer match (17:00). |
| 29 | 17:30 | HubSpot's stock fell about 70% in three years; that is why it must reinvent itself. | Partly | Snippets (secondary) show a 52-week peak of $881.13 and about $208 on 2026-08-12 (about -76% from the peak). A three-year figure is not in the snippets; my memory says HUBS was above $400 in late 2023, which would make the three-year drop nearer -50% (guess). Cause (open source) is not shown. |
| 30 | 18:30 | Mautic has about 11,000 stars and 3,500 forks, which is "significant." | Holds (numbers), Partly (meaning) | 11,023 stars, 3,549 forks, created 2013 (`gh api repos/mautic/mautic`). Over 13 years that is slow growth. Sellbird has 6,583 stars in 8 months, marketingskills 61,343 in 10 months. |
| 31 | 19:00 | The real user count is "far more than 11,000." | Unverified | No install count shown. |
| 32 | 20:30 | Business-type CRMs differ (pet store vs VC), so a customisable open-source core will win, like PHP. | Unverified (opinion) | A thesis. Counter-evidence: Mautic's stars have not led to a Mautic agency price list; WebSearch found no published implementation prices, only hosting from EUR 247.50 per month (secondary). |
| 33 | 22:00 | WordPress/Automattic made money from hosting and support. | Holds (broadly) | Common knowledge; not re-checked. Chatwoot and Novu copy that model. |
| 34 | 22:30 to 23:00 | Mautic users want more agent power and control, not lower cost. | Unverified | Host says "when I talk to people." No data. Trends data (market agent): "Mautic" interest is 1.1 versus 39.3 for "marketing automation" over the last year, so few buyers search for it by name. |
| 35 | 24:00 to 24:30 | Pitch: "you spend $50,000 a year on your CRM; I will find an open-source option, customise it, 5x more powerful." | Partly | Only mid-market firms spend $50k a year. Our SMB targets spend $100 to $500 a month (GoHighLevel $97 to $497). The "5x" is rhetoric. |
| 36 | 25:00 | A monthly retainer fits because clients always want more changes. | Holds (reasonable) | Standard agency practice; no price data in the video. |
| 37 | 25:00 to 25:30 | Marketing automation for dentists (recall reminders) is a good segment. | Partly | Dentists already buy patient-recall tools: RevenueWell about $339 per month, Weave and Solutionreach about $399 per month, Intiveo $199 per month (secondary, WebSearch). These tie into practice-management systems and handle patient health data (HIPAA, from memory). A Mautic setup would fight that. |
| 38 | 26:00 | Open-source tools will do things HubSpot/Salesforce "never will" structurally. | Unverified (opinion) | Fair for niche logic; not shown. |

## What the hosts get right
- The sale is the setup, support and customisation, not the software (11:30, 15:00, 24:30).
- Test by comparing the tool against a manual run (02:30).
- Pick a niche (12:00, 25:00).

## What the hosts miss (part one)
1. Licences: AGPL, GPL and "open core" carve-outs change what you can resell and host.
2. Free editions drop what clients ask for (Chatwoot CE has no branding, roles or SLA).
3. Search demand for these tools by name is tiny (Mautic 1.1, Chatwoot 2.5 on the same scale where
   "marketing automation" scores 39).
4. Vendors already give away the thing they pitch (Stripe dunning; Intercom/Help Scout have free tiers or cheap seats for small teams; Chatwoot Cloud starts at $0 for two agents).
5. Nobody says who carries the 2 a.m. pager: a Rails, PHP or Node app with Postgres/MySQL, Redis and mail needs patching.

## Part two (26:00 to end)
Not in this file. The v1b agent wrote its claims into its 12 candidate docs instead (Plane, Papermark, GrowthBook, Formbricks, Meilisearch, Zapier MCP, Hyperagent and the five business-model docs). Review fix 2026-11-19 (Carbon NIT 1).
