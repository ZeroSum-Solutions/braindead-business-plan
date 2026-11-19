# Bigger idea: what the hosts miss

Date: 2026-11-19, revised the same day after two cross-family reviews (`REVIEW-LOG.md`).
Inputs: `INDEX.md`, the market docs, ZAB-6 (`/Users/zero-suminc./projects/zs-agent-business/research/07-aeo-baseline`), ZAB-50 (`/Users/zero-suminc./projects/zs-agent-business/research/08-ai-recommendations`), Devin's Codex ideas (`sources/codex-ideas.md`).
Everything below is a proposal. No buyer has seen it. Prices are guesses anchored on the BRIEF ladder (`/Users/zero-suminc./projects/zs-agent-business/BRIEF.md`, lines 55 to 56: $200 per founder hour floor) and `market/pricing.md`.

## What the hosts miss

1. **The buyer does not search for tools.** The hosts rank repos by GitHub stars and say "give the repo to your agent" (video 1, 13:35 to 14:05; "who are the 11,000?" at 18:36). Stars count developers. Searches for "Mautic", "Chatwoot" or "Intercom alternative" are near zero (`market/search-trends.md`). The owner who pays wants an outcome: get found, get booked, follow up.
2. **Customers now ask AI for local picks.** 45% of consumers use AI for local recommendations (BrightLocal 2026, in `market/smb-needs.md`; the older 6% figure asked a different question, so this is a level, not a trend). The hosts treat Businesses in ChatGPT as one more listing to claim (video 2). OpenAI's own help page says a claim "doesn't guarantee increased visibility" (`sources/video2-evidence/openai-help-setting-up-your-business.md`, line 111).
3. **Engines read both the business's own site and the sites around it.** ZAB-50 ran 108 AI answers over 6 solo-operator categories. 869 of 1,002 links in the answers point to the business's own site (`research/08-ai-recommendations/README.md`, line 46). But the search results the engines retrieved most were Reddit (353), YouTube, Houzz, Zola, WeddingWire and press (line 51), and directories matter most for weddings, local interiors and city searches. Test 1 saw the same: ChatGPT knew Whiskey Crumbs from Zola and The Knot and repeated their prices, not the site's (`tests/aeo-audit/RESULT.md`). On-site markup did not separate featured from unfeatured sites: FAQ markup was on 4% of featured sites and 8% of unfeatured ones, rating markup on 2% and 4% (README lines 38 to 39). The README says its gap list "is not proof that a gap caused a missed recommendation" (line 98). Featured homepages were longer (707 vs 369 words), and the README calls own-site depth the main difference (line 47), but that is an association, not a cause. So the fix covers both the facts on the site and the listings around it.
4. **Engines disagree.** ZAB-6 named our own site in 0 of 16 category prompts on ChatGPT, Claude and Perplexity, but in 5 of 16 on Google AI Mode (`research/07-aeo-baseline/README.md`, lines 37 to 42). An audit has to say which engine and which run, and treat one run as a snapshot.
5. **Licences and hosting kill the "open-source agency".** Plane, Formbricks, Papermark, Sellbird and the open-source CRMs are AGPL. Hosting is a commodity (PikaPods from $1.20). Swaps on cheap SaaS tiers save $4 to $60 a month, and once our service fee is counted most swaps never pay back (`market/pricing.md`, review correction). We own `zs-business`, so a front office built on it carries no AGPL duty and keeps client records where the BRIEF says they live (BRIEF line 106).

The combination play: **check what AI engines say about a business, fix the facts and listings they read, verify the fix, and run the follow-up behind it.** We sell verified corrections. We do not promise more mentions until our own data shows a change.

**Timing.** The soft launch is 2027-01-14, 56 days from today. Before then, run only Idea 1. Ideas 2 and 3 wait until after the public launch on 2027-01-27.

## Idea 1: "Find the leaks" audit and fact-and-listing fix (do now)

**Offer in one sentence:** We check what ChatGPT, Google AI Mode and Perplexity say about your business, find every wrong price, policy or broken inquiry path, and fix them on your site and on the directories the engines read.

**Combines:** AEO audit (rank 1), Entity and listing fix sprint (2), ChatGPT Business Hub listing (4), Compare pages pack (3) where a rival page is the leak, micro-store tier (6), and the Launch Kit and Care plan in the BRIEF.

**Who buys:** solo operators who sell online, in categories where ZAB-50 found featured peers: bakeries, ceramics makers, interior designers, fitness coaches. The pitch is not "AEO"; it is "ChatGPT quotes a price from Zola that your site does not use, and here is the quote".

**What a competitor already sells:** BrightLocal Track tracks local AI visibility for $31 a month; SuperDupr sells a $1,500 audit (`market/competition.md`). So our audit wins only on checked, quoted facts and the fix, not on "we check ChatGPT".

**Price (guess), with founder-hour math:**
- Audit: $500. At $200 an hour that buys 2.5 founder hours. Planned time (guess until timed): 9 minutes of unattended agent time (timed in Test 1), about 60 minutes of review, 15 minutes for the Google Business Profile check, 15 minutes for one test inquiry, 15 minutes to record an async walkthrough video (no live call, BRIEF line 77), and 15 minutes for the 90-day re-run. Total about 2 hours. Sales and revisions are not in that figure; if a full timed delivery passes 2.5 hours, raise the price.
- Credit: the $500 counts toward follow-on work of $2,500 or more only. It does not discount the $1,500 Launch Kit.
- Fix sprint: $1,500 to $3,000, fixed scope: correct facts on the site, correct the directory listings the engines cited, and make the inquiry path work. Our cost: 6 to 12 founder hours (guess), so $1,500 covers at most 7.5 hours; scope larger jobs at $3,000.
- Business Hub claim, inside the sprint: local stores can only claim an existing listing (OpenAI help, line 36). Persona approval publishes a new profile at once (line 54), so the owner approves every public detail in writing before we submit.
- Monthly: no paid "AI visibility" add-on yet. If our own site shows a change (see below), offer it at $99 a month, or at $49 only if a check takes 10 minutes or less.

**First 30 days (no spend, no outreach until Devin approves):**
1. Days 1 to 7: time one full audit delivery end to end, including the steps Test 1 left out. Turn the report into a one-page template.
2. Days 1 to 14: fix zerosumsolutions.com itself (ZAB-6 gaps: thin entity, no third-party profiles, look-alike domains) and claim our own Business Hub profile (Devin's ID, his step).
3. Before day 14: repeat the ZAB-6 baseline twice more on unchanged prompts, so we know normal run-to-run variation before we judge any change.
4. Days 8 to 21: build one demo audit for a ZAB-50 business, using public data only.
5. Days 14 to 30: Alex and Meagan show the demo to warm contacts (ZAB-32) once Devin approves each send. Ask for a deposit, not for an opinion.

**What would prove it wrong:**
- No warm contact pays or leaves a deposit after seeing a demo audit. A request for the price alone does not count as a yes.
- A full timed delivery takes more than 2.5 founder hours and the price cannot rise.
- Our own site shows no change beyond normal run-to-run variation 6 to 8 weeks after the fixes. Then we keep selling the fixes, but never sell monthly "proof".

## Idea 2: Category research posts as content and lead magnet (after launch)

**Offer in one sentence:** Dated research posts per category ("What AI engines cite when you ask for a ceramics studio in Portland"), plus private one-to-one snapshots for prospects.

**Combines:** AI-recommendation data product (rank 30, Front Run pattern), ZAB-50 scripts, AEO content for our own site, and Idea 1 as the upsell.

**Why it is still worth doing:** ZAB-6 says our site has no original data, no dated content and no category mentions. A dated research post fixes all three. It also gives warm outreach a useful reason to write.

**Limits the review added:**
- Public posts name only businesses as good examples. They never list a local business as "not recommended": that harms the people we want as clients.
- No paid CSV, API or agency tier before launch. The BRIEF bans generic AI wrapper SaaS before launch, and Front Run's $99 and $199 plans sell investor deal flow, which says little about local SEO agencies.
- Our "ChatGPT" data is GPT-6.1 Sol through Codex with web search, not the consumer app. Label it that way.
- One run per prompt is noise: ZAB-50 found only 18 of 678 named businesses (2.7%) on all three engines. Run each prompt 3 or more times and store every run under a dated, versioned path (the ZAB-50 runner skips files that already exist, so a re-run must write to a new folder).
- Check each lane's terms for collecting and publishing derived results before anything is automated or goes live.

**Price (guess):** free posts. A paid data product only after launch, and only if one agency pays for a dated sample tied to a decision it makes every month.

**What would prove it wrong:**
- The terms of a lane forbid publishing derived outputs.
- After 6 weeks live, no engine cites the posts for their own category prompts, and they draw no inbound visits.
- Repeat runs churn so much that even a three-run summary misleads.

## Idea 3: Front office on zs-business, one owned channel first (after launch)

**Offer in one sentence:** Every enquiry from your website chat or email gets a correct reply from approved facts, and either a confirmed booking or a verified hand-off to you.

**Combines:** Growth ladder (rank 8), records cleanup (5), follow-up and reviews (10), Chatwoot front desk (17) as the inbox pattern, Domain MCP for business records (21), niche CRM on zs-business (26), and Codex's Business OS plan. A lighter variant is row 13, "Lead intake fix on existing tools", for clients who already use HoneyBook or Jobber.

**What it does not include:** the ChatGPT business agent. OpenAI says it cannot book, purchase or check orders, does not use plugin data, and links buyers to the merchant's site (`sources/video2-evidence/openai-help-setting-up-your-business.md`, lines 116 to 117). It is a listing that sends people to the site, where zs-business takes over.

**Why it beats the hosts' version:** the hosts' "open-source agency" installs tools and hopes the owner uses them. This sells the outcome the owner pays for most often (CRM and lead follow-up is the largest automation category on Upwork, signal 7 in `market/competition.md`). It runs on a stack we own, and client records stay in zs-business (BRIEF line 106).

**Who buys:** the BRIEF's established-business ladder first (the jeweler and studio types in the Codex offers note), then one solo-operator vertical with simple data and no health records.

**Price (guess, inside the BRIEF ladder):** setup at the BRIEF's "first workflow from $5,000". At 15 to 25 setup hours that is $200 to $333 an hour; the earlier $2,500 was $100 to $167 an hour, below the floor. Monthly: Care at $750, which covers about 3 founder hours. The earlier $299 for 1 to 2 hours was $150 to $300 an hour before hosting. Messaging stays on email and web chat until Devin approves a metered SMS vendor.

**First 30 days after launch:**
1. Re-run the Chatwoot test (`tests/chatwoot-front-desk/`) with multi-turn conversations, on the production model and tier, with failed model calls, duplicate or late events, owner notification and a backup restore.
2. Map that pattern onto zs-business: inbox, customers and booking are already there ("pilot data only", per v1b).
3. Test bookings, not only answers: availability, approval, two requests for one slot, retries, failed writes and notice to the owner.
4. Write the approval rules: never say "booked" until the booking system confirms; no review gating; consent for texts.

**What would prove it wrong:**
- In a local test, the agent makes any unsupported material claim (price, policy, availability) in 30 realistic cases, or gets fewer than 24 of 30 right. Correct hand-offs are scored on their own.
- zs-business needs more than about 40 hours of hardening before one real client can use it.
- No warm contact on the established-business ladder pays a deposit at $5,000.

## How the three fit

Idea 1 is the first sale and runs now. Idea 2 brings attention and data after launch, once its terms and repeat runs check out. Idea 3 is the larger second sale for clients who now get more enquiries. Each step uses the output of the one before, and all three run on tools we already own.
