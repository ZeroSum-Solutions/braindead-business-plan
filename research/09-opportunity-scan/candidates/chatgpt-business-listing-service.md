# Candidate: ChatGPT Business Hub listing and agent setup service

Source: Video 2 (The Next New Thing, 18 min), at 00:00-01:30. The host says it is "something you could sell as a service" and "every business owner is going to need to claim here sooner than later".
Date checked: 2026-11-19. Evidence copies: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/sources/video2-evidence/`
Category: done-for-you service, sold as an add-on to the Launch Kit and the Care plan.

## What it is

OpenAI launched "Businesses in ChatGPT" in beta. A business claims a profile in Business Hub (sidebar in ChatGPT). It can then correct its name, site, description, category, logo, delivery and return policy. Retailers can upload a product feed (price and stock). Eligible US ecommerce and online-service businesses can also publish a "business agent" that answers customer questions. Insights show 28 days of mentions, website clicks and discovery topics.
- OpenAI announcement: https://openai.com/index/introducing-businesses-in-chatgpt/ (copy: `openai-introducing-businesses-chatgpt.md`). It says the beta serves 1.2 billion people.
- Official setup steps: https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt (copy: `openai-help-setting-up-your-business.md`).
- Policies: https://openai.com/policies/businesses-in-chatgpt/ and https://openai.com/policies/business-agents-policy/ (copies in the evidence folder).

## The three questions Devin asked

### 1. What must a business do to be listed?
From the help center, in order:
1. Sign in to ChatGPT, open Business Hub, search for the business by name, confirm which ChatGPT account will manage it.
2. Claim it with one method the listing offers: business phone (SMS or call code), business email code, website domain (DNS TXT record), or Shopify login.
3. Wait for OpenAI to approve the claim. It emails the decision. Momentic says approval can take minutes (https://momenticmarketing.com, copy `momentic-claim-your-business-guide.md`). OpenAI gives no timeline.
4. Pass identity verification with Persona. This is required before you can publish edits, see insights, connect a product feed or create an agent. It can ask for a government ID, business registration data and proof that you may represent the business. The legal name and address must match official records. A blue check shows after Persona approves.
5. Update the profile. OpenAI reviews and publishes the changes. ChatGPT may also use other sources.
6. Optional: connect a CSV product feed (spec: https://developers.openai.com/commerce/specs/file-upload/products) and, if eligible, build and publish a business agent.
- If the business is already claimed, there is a "Dispute ownership" path that also needs Persona.
- If the listing needs a tenant admin (ChatGPT Enterprise workspace), that admin must start the claim.
- Local stores and restaurants can claim only an existing US listing. Online businesses can add one.
- Time: "about 20 to 30 minutes" per Momentic (secondary source). Persona review is a separate wait.

### 2. Can an agency do it for clients?
Yes, but not as the owner. The help center FAQ says the admin who claimed the business "can add teammates in Business Hub and grant an agency access to manage the business or its agent. Use each person's own ChatGPT account." Rules that shape the service:
- The client (or someone authorised to represent the business) must claim and pass Persona with their own ID. We cannot do that step. The service can walk them through it on a call, but the client types in the ID data.
- Do not forward a personal claim invitation. Invite our own ChatGPT account as an admin or agency user.
- If the client claimed inside a ChatGPT workspace, the invite may be blocked for outside accounts. OpenAI Support is the fallback.
- A published profile cannot be hidden or deleted by Support, so wrong edits stay public. Draft profiles can be deleted.
- Passionfruit already sells exactly this: "We claim and verify your Business Hub profile from an account you control... connect your product feed... build and test [the agent]". Its pricing is custom, after a strategy call (https://www.getpassionfruit.com, copy `passionfruit-businesses-in-chatgpt-service.md`, line 84: OpenAI had published no pricing as of 2026-11-12).

### 3. What does it cost?
- To OpenAI: no fee found. The help center says you need no Ads account and no Enterprise agreement. Momentic says claiming is free. Passionfruit says OpenAI had published no pricing for Business Hub or Business Agents as of 2026-11-12. Treat "free" as true today and as a beta condition that may change.
- Ads are a separate product (https://openai.com/index/reimagining-advertising-in-chatgpt/). Claiming does not require ads and does not give placement ("Claiming does not guarantee higher placement or sales", OpenAI landing page, copy `openai-businesses-in-chatgpt-landing.md` line 159).
- Our cost: about 1 to 1.5 founder hours per client for the profile, feed and agent draft. At the $200 per founder hour floor that is $200-$300 of our time.

## Limits that matter
- Does not raise recommendations. Momentic: it "does not make ChatGPT recommend your brand or products more often". OpenAI says ChatGPT keeps making independent recommendations.
- Business agents: US ecommerce and online-service businesses with a website only, and they must follow the Business Agents Policy (no pressure selling, no advice that needs a licence, no guaranteed results).
- Insights are aggregate, 28 days, may be blank under a threshold. No prompts shown.
- Beta. Rules, eligibility and price can change.

## How it ties to our AEO work
Our ZAB-6 baseline (`/Users/zero-suminc./projects/zs-agent-business/research/07-aeo-baseline/README.md`) found zerosumsolutions.com named in 0 of 16 category prompts on ChatGPT, and engines confuse Devin with a Los Angeles fitness trainer. Entity evidence was weak (no `sameAs`, no third-party mentions). A claimed, verified Business Hub profile is a first-party entity record that OpenAI itself reads. It fixes what ChatGPT says about the business. It is not a ranking lever. The ZAB-50 data (`research/08-ai-recommendations/`, 80 featured businesses and 30 targets) gives us a ready list of solo businesses that engines already name or miss, so we can show a prospect their gap before we sell.
The service should therefore sell the wrapper, not the claim:
1. Claim and verify (client does Persona on a call with us).
2. Fix the entity: site schema (`sameAs`, `Organization`, FAQ), consistent name, address and prices, using `aeo.js` and `searchstack-aeo` from ZAB-6.
3. Feed: CSV product feed from the client's Shopify or sheet.
4. Agent draft and policy check (online service and ecommerce only).
5. Monthly AEO check with our baseline script: mention rate on 20 prompts across engines.

## License and repo health
Not a repo. A hosted OpenAI beta feature. Platform dependence is the licence risk. Our own tooling is MIT (aeo.js, searchstack-aeo, aperture per ZAB-6).

## What it does for an SMB
Stops ChatGPT quoting wrong hours, prices or policies. Puts a verified card with a link in answers that mention the business. Lets a store answer shopper questions from its own policies. Shows the owner how often ChatGPT mentions the site.

## How Zero Sum could sell it
Done-for-you add-on, plus a line in the Care plan. Not a standalone product.

## Price model (all guesses, based on the BRIEF anchors and Passionfruit's "custom" pricing)
- Bundled into Launch Kit ($1,500, founding $750): include claim and entity fix at no extra charge as a reason to buy. Our cost about $250 of founder time.
- Standalone setup for an existing site: $350 (guess; covers 1.5 h at the $200 floor plus Persona call).
- With product feed and agent draft: $600 (guess).
- Monthly: $49 add-on to Care $99, or $149 stand-alone, for monthly AEO check, feed refresh and fixes (guess). Our cost: about 20 minutes per client per month plus cron runs on subscription lanes, close to $0 cash.
- Margin on cash costs is about 100%. Margin on founder time is thin, so it must be sold as an add-on or batched.

## Rubric scores (1-5, higher is better)
| Score | Value | Reason and evidence |
|---|---|---|
| Sellability | 3 | One-sentence pitch is easy ("fix what ChatGPT says about you"), but the claim is free and takes 20-30 minutes, so a buyer may DIY (Momentic guide). |
| Demand | 4 | 1.2B ChatGPT users per OpenAI; Passionfruit and Momentic already publish services and guides; host calls it "as big as Google business pages". No keyword-volume data pulled (guess on search demand). |
| Build cost | 5 | A checklist, a feed template and a script. About 10-15 hours. We own the AEO scripts already. |
| Run cost | 5 | About $0 cash; subscription lanes only. |
| Time to first $ | 4 | Can be sold to a Launch Kit or Care client within 1-2 weeks (guess). |
| ZS fit | 5 | Direct extension of ZAB-6, ZAB-7 and ZAB-50. |
| Moat | 1 | Free official flow, Passionfruit already sells it, OpenAI may automate it. Only our solo-operator focus and bundle differ. |
| Risk | 3 | Beta platform, no proof of visibility lift, client ID needed, we cannot undo a published profile. No legal risk if we do not do the ID step for clients. |
Total 30 of 40.

## Quick test (no spend, no contact)
1. Devin claims the Zero Sum profile himself (20-30 min, uses his ID; this is a human step; we did not do it). Time each step and record the screens.
2. Draft the 20-minute client checklist from the help center steps.
3. Re-run `07-aeo-baseline/run_baseline.py` four weeks later. Record whether branded accuracy and entity confusion change. Do not claim a lift if the number does not move.
4. Check whether Zero Sum qualifies for a business agent (online service, US, website).

## Risks
- Claim: free and DIY-able, so price pressure is high.
- A client may blame us if mentions do not rise. Sell "accurate and verified", never "more recommendations".
- Persona needs the client's ID. We must never hold or enter it.
- A wrong published edit cannot be removed by Support.
- Beta rules may change; agent eligibility excludes non-US and some industries.
- Local stores and restaurants cannot add a new listing.

## Review corrections (2026-11-19)

- **Shopify stores need no feed from us.** Eligible Shopify stores are discoverable in ChatGPT through Shopify Catalog by default (`sources/review-evidence/help_shopify_com_en_manual_online-sales-channels_agentic-sto/`, lines 33 and 65). Feed work is only for non-Shopify catalogs. For a Shopify store, check native coverage first and charge only to fix catalog fields or policy mismatches we can show.
- **Persona approval publishes at once.** OpenAI says approval of a new profile publishes it automatically (`sources/video2-evidence/openai-help-setting-up-your-business.md`, line 54). The owner approves every public detail in writing before we submit.
- **Local stores and restaurants can only claim an existing listing** (same file, line 36). A claim "doesn't guarantee increased visibility" (line 111).
- **No call.** The owner does the Persona step alone, from a screenshot checklist and a short recorded video (BRIEF line 77).
- **Price.** $350 did not cover about 1.5 founder hours plus the verification step at $200 an hour. Setup is now $500. Monthly is $99 alone, or $49 only if a check takes 10 minutes or less.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: ChatGPT Business Hub listing add-on (rank 4 of 41, service)
- Scores: S 3, D 3, B 5, R 4, T 4, F 5, M 1, K 3. Weighted 36 of 52.5 (69 of 100).
- Setup: $500; free in Launch Kit. Monthly: $99 alone, or $49 only if checks take 10 min or less. Our cost: 1-1.5 h setup; 10-20 min/mo.
- Changes: D 4->3, R 5->4; review: price raised; feed work only for non-Shopify stores
