# Pricing: the SaaS that open source replaces, and what agencies charge

Date: 2026-11-19. Part of the ZS opportunity scan, market study.
Prices are list prices in US dollars unless marked. I read each vendor page on 2026-11-19 with WebFetch. Pages that did not load, or gave mixed numbers, are flagged. Agency prices come from agency and vendor blogs, which have a reason to quote high. Treat them as asking prices.

## Bottom line

1. Swapping SaaS for open source saves real money only at the upper tiers: HubSpot Professional, Optimizely, Zendesk or Intercom with several seats. On the cheap tiers most SMBs use (Mailchimp, Typeform, Asana), the saving is $20 to $100 a month. That does not pay for a $1,500 setup quickly.
2. The cheaper open-source hosts are cheap enough to undercut everyone: Elestio runs Mautic for $16 a month, PikaPods from $1.20. A "we host it for $X a month" offer has a hard floor near $15 to $30 of cost and a low ceiling on what the host alone is worth. The money is in setup, integration, content and support.
3. Agency prices for AEO sit at $1,500 to $5,000 a month for small business, but the low end is soft: $297 a month local plans and $50 tools exist. A done-for-you AEO offer at $1,500 setup plus $99 care (BRIEF.md ladder) sits at the cheap end of the agency range and above the tool and Fiverr range.
4. Automation setup prices cluster at $1,500 to $5,000 setup with $500 to $1,500 a month. Freelance hourly rates are $40 to $100. ZS's $200 an hour floor needs fixed-price packages to sell.

## 1. SaaS price list

| SaaS | What an SMB pays (list) | Open-source replacement | Replacement cost | Source |
|---|---|---|---|---|
| HubSpot Marketing Hub | Starter $20 per seat monthly or $7 annual (page unclear which). Professional $800 a month annual or $890 monthly, 3 seats, 2,000 contacts, plus a required $3,000 one-time onboarding. Enterprise $3,600 a month plus $7,000 onboarding | Mautic (marketing automation) | Self-host about $16 a month on Elestio; official managed partner Dropsolid from EUR 247.50 a month | [HubSpot pricing](https://www.hubspot.com/pricing/marketing/starter); [Mautic managed](https://mautic.org/pricing); [Elestio Mautic](https://elest.io/open-source/mautic) |
| Mailchimp | Free 250 contacts; Essentials from $13; Standard from $20; Premium $350 | Mautic or Listmonk | as above | [Mailchimp pricing](https://mailchimp.com/pricing/marketing/) |
| ActiveCampaign | Page showed no prices (placeholders) | Mautic | as above | [ActiveCampaign pricing](https://www.activecampaign.com/pricing) (not readable) |
| Intercom | $19 (new customer), $85 or $132 per full seat a month; Fin AI agent $0.99 per resolved outcome | Chatwoot | Cloud $19 / $39 / $99 per agent; free for 2 agents; self-host about $11 to $17 a month | [Intercom pricing](https://www.intercom.com/pricing); [Chatwoot pricing](https://www.chatwoot.com/pricing) |
| Zendesk | Suite Team $55 per agent annual ($69 monthly); Professional $115 ($149); Copilot add-on $50 per agent; automated resolutions $1.50 to $2.00 | Chatwoot | as above | [Zendesk pricing](https://www.zendesk.com/pricing/) |
| Typeform | Basic $28 annual ($39 monthly); Plus $56 ($79); Business $91 ($129). The page also shows older prices ($25, $50, $83), so it is inconsistent | Formbricks | Community edition free, self-hosted. Paid Experience Suite is a custom annual quote | [Typeform pricing](https://www.typeform.com/pricing/); [Formbricks pricing](https://formbricks.com/pricing) |
| DocSend | Personal $10 annual ($15 monthly); Standard $45 ($65); Advanced $150 annual with 3 users ($250 monthly); an extra user costs about $90. No free plan | Papermark | Free; Pro EUR 24 annual (EUR 29 monthly); Business EUR 59 (EUR 79); Data Rooms from EUR 99 | [DocSend price summary](https://orangedox.com/blog/docsend-pricing-alternative) (the docsend.com page returned 403); [Papermark pricing](https://www.papermark.com/pricing) |
| Optimizely Web Experimentation | Not published. Third-party estimates start near $36,000 a year, annual contract only | GrowthBook | Free self-hosted (1 project); Cloud Pro $40 per seat a month; free Starter for 3 users | [ConversionWax estimate](https://www.conversionwax.com/optimizely-web-experimentation-pricing/); [GrowthBook pricing](https://www.growthbook.io/pricing) |
| Algolia | Free 10K searches and 50K records; then $0.50 per extra 1K searches (Grow) or $1.75 (Grow Plus) | Meilisearch | Cloud XS $14.88 a month in US East (page headline says "from $20"); self-host free | [Algolia pricing](https://www.algolia.com/pricing/); [Meilisearch pricing](https://www.meilisearch.com/pricing) |
| Asana | Starter $10.99 per user annual ($13.49 monthly); Advanced $24.99 ($30.49) | Plane (we already run a fork) | Free up to 12 users; Pro $6 per user annual ($8 monthly); Business $13 ($15) | [Asana pricing](https://asana.com/pricing); [Plane pricing](https://plane.so/pricing) |
| Knock, Courier, OneSignal (notifications) | Knock Starter $250 for 50K messages; Courier Business from $99; OneSignal Growth from $19 plus per-user fees | Novu | Free 10K runs; Pro from $30 (30K runs); Team from $250. MIT core, self-hostable | [Novu pricing](https://novu.co/pricing/); [Courier guide to Knock pricing](https://www.courier.com/guides/knock-pricing). Competitor-written, so check |
| ChurnBuster, Churnkey, Paddle Retain (failed-payment recovery) | ChurnBuster $47 to $197 a month (competitor's table, March 2026, unverified); Churnkey about $250 and up; Paddle Retain about $149 to $500, or a share of recovered revenue (a 15 to 25% figure comes from a competitor blog, unsourced) | No clear open-source product. A Stripe webhook plus Novu emails is a build, not an install | build cost only | [Churn tools comparison](https://dev.to/tahseen_rahman/churnkey-vs-profitwell-vs-revive-which-churn-recovery-tool-is-best-in-2026-3e8p) |
| AI receptionist (Dialzara, Rosie, Goodcall, Smith.ai) | Dialzara from $29 (60 min); Rosie from $49; Goodcall $79 (100 unique customers), $129, $299 a month ([Goodcall pricing](https://www.goodcall.com/pricing), checked 2026-11-19); Smith.ai free tier of 25 calls, $150 for 75 calls, $500 for 300 calls with managed setup ([Smith.ai pricing](https://smith.ai/pricing/ai-receptionist), checked 2026-11-19). Compare at equal call volume, not by the cheapest start price | None in the video lists | n/a | [Dupple AI receptionist roundup](https://dupple.com/learn/how-much-does-an-ai-receptionist-cost). Vendor-run pages disagree, so check |
| Website AI chatbot (Chatbase, Tidio and similar) | $19 to $89 a month for most small businesses; $30 to $150 is the "sweet spot" in one guide | Chatwoot with Captain AI, or a custom agent | Chatwoot Captain credits sit inside the $19 to $99 per-agent plans | [Boei chatbot cost guide](https://boei.help/blog/how-much-does-an-ai-chatbot-cost/) |
| GoHighLevel (the agency all-in-one) | Starter $97, Unlimited $297, SaaS Pro $497 a month; usage fees on email and phone | none (it is the incumbent for agency-run SMB CRM) | n/a | [GoHighLevel SaaS-mode explainer](https://www.webdew.com/blog/gohighlevel-saas-mode). Third-party, so check |

### What a swap saves (guess math)

Guess scenario: an SMB with 3 support agents and a 2,000-contact marketing list.

| Swap | SaaS per month | Open-source host per month | Saving per month | Months to repay a $1,500 setup |
|---|---|---|---|---|
| Zendesk Suite Team, 3 agents, annual | $165 | about $15 (self-host) | about $150 (hosting only) | about 10 (hosting only; see the correction below) |
| Intercom Advanced, 3 seats (before Fin fees) | $255 | about $15 | about $240 | about 6 |
| HubSpot Marketing Pro (year 1: $800 a month plus $3,000 onboarding) | about $1,050 averaged over 12 months | $16 (Mautic on Elestio) | about $1,030 | about 1.5 |
| Mailchimp Standard (small list) | $20 to $60 | $16 | $4 to $44 | over 34 |
| Typeform Plus annual | $56 | $0 to $15 | $41 to $56 | over 27 |
| Asana Starter, 5 users annual | $55 | $0 to $15 | $40 to $55 | over 27 |

The only savings that justify a service are HubSpot Professional and above, Intercom with AI fees, Optimizely-class tools, and multi-seat helpdesks. Mautic is also a weaker product than HubSpot Pro. A fair pitch says "same outcome for less", not "same product". Payback ignores support time, which costs more than the hosting.

**Review correction (2026-11-19): the client buys a service, not a server.** Compare the SaaS bill with our monthly price, not with hosting. At our $149 Chatwoot service price, the Zendesk saving is $165 − $149 = $16 a month, so a $1,500 setup repays in about 94 months. At $249 a month there is no saving. The swap only pays when the SaaS bill is several times our fee (HubSpot Pro, multi-seat Intercom with AI fees). Feature parity and migration time are extra costs this table does not show. Trends data covers only the phrases sampled; buyers who find migration help by referral are not in it.

Cost of a self-host (cost to us, not to the client): $11 to $17 a month for a managed app on [Elestio](https://elest.io/pricing) or about $20 a month for [Cloudron](https://dev.to/vikasprogrammer/i-compared-6-platforms-for-deploying-self-hosted-apps-in-2026-3j8) plus a VPS; [PikaPods](https://dev.to/pikapods/we-believe-open-source-software-deserves-better-than-a-50-hosting-bill-1e1) from $1.20. Add backups, upgrades, uptime and a human on call. Guess: 1 to 2 hours a month of support per client even when nothing breaks.

## 2. What agencies charge

### AEO and GEO (answer-engine work)

| Offer | Price | Source |
|---|---|---|
| Small-business AEO retainer, typical range | $1,500 to $5,000 a month | [WebFX GEO cost guide](https://www.webfx.com/blog/ai/generative-engine-optimization-cost/); [Stackmatix AEO pricing](https://www.stackmatix.com/blog/aeo-services-pricing) |
| Lower bound some sources cite | $1,000 to $2,500 bundled with SEO; about $2,000 "cheapest credible" | [Digital Strategy Force](https://digitalstrategyforce.com/journal/how-much-should-an-aeo-agency-cost-in-2026/) |
| Local AEO, basic package | $500 to $1,500 a month; full program $1,500 to $4,000 | [Stackmatix local AEO](https://www.stackmatix.com/blog/local-aeo-services) |
| Local AEO, lowest quote I found | SuperDupr "Local AI Search" $297 a month | [SuperDupr rate cards](https://superdupr.com/blog/aeo-agency-cost) (the author is SuperDupr's founder) |
| Entry agency plan | NetWebMedia from $249 a month; Nugentive $1,497 | [HubSpot AEO cost guide](https://blog.hubspot.com/marketing/how-much-does-aeo-cost) |
| Mid and high agencies | RevenueZen $3,000 to $15,000; DerivateX $5,000, $8,000, $12,000 with off-site budgets of $1,000 to $3,000; WebFX AI search from $3,000 | [SuperDupr rate cards](https://superdupr.com/blog/aeo-agency-cost) |
| One-time audit | $250 to $500 (small site); $500 to $2,000 (local); $1,500 flat (SuperDupr); $3,500 two-week diagnostic credited to retainer (DerivateX); $500 to $5,000 range in one blog | [UD.hk](https://ud.hk/en/blogs/insight/article/aeo-services-pricing-hong-kong-2026-09-08); [Stackmatix local AEO](https://www.stackmatix.com/blog/local-aeo-services); [SuperDupr](https://superdupr.com/blog/aeo-agency-cost); [LovedBy.ai audit cost](https://www.lovedby.ai/blog/how-much-does-an-ai-visibility-audit-cost) |
| AEO build (fixed scope) | SuperDupr $5,000 plus $500 a month monitoring | [SuperDupr](https://superdupr.com/blog/aeo-agency-cost) |
| DIY tools | Otterly $29 to $489; Profound from $99 (multi-engine from $399); Peec AI from $95; Ahrefs Brand Radar $199 per engine or $699 for all; HubSpot AEO $50 a month | [HubSpot AEO cost guide](https://blog.hubspot.com/marketing/how-much-does-aeo-cost) |
| Marketplace | Fiverr local SEO plus AEO from $65 to $395 (affiliate roundup) | [Fiverr roundup](https://cybernaira.com/best-fiverr-geo-freelancers/) |

Contract terms: sources recommend month to month over 6 to 12 months. Many agencies bundle a free audit as a sales tool. Several warn that a guarantee of "#1 in ChatGPT" is a red flag. No standards body publishes a benchmark ([eSEOspace](https://eseospace.com/blog/geo-aeo-services-cost/)).

### Automation, CRM and chatbot setup

| Offer | Setup | Monthly | Source |
|---|---|---|---|
| AI automation agency, entry | $1,500 to $3,000 | $497 to $997 | [Pickaxe pricing guide](https://pickaxe.co/post/how-to-price-ai-services) and similar |
| AI automation agency, mid | $2,000 to $8,000 | $1,500 to $4,000 | [Ciela pricing guide](https://ciela.ai/blogs/what-to-charge-for-ai-automation-services) and similar |
| Most consistent small-business range across the 2026 guides | $1,500 to $5,000 | $500 to $1,500 | same set; all vendor-written |
| Lead capture to CRM build (invoice data) | $650 to $1,800 | n/a | [BetOnAI rate card](https://betonai.net/ai-automation-rate-card-2026-what-to-charge-for-n8n-make-and-zapier-builds-real-rates-from-54-operators/) |
| AI support agent build (invoice data) | $5,500 to $15,000 | $2,500 to $6,000 (AI-agent retainer tier) | same |
| Freelance hourly | Upwork market average $39 (Apr 2026); n8n specialists $40 to $100, seniors $125 to $250; self-reported n8n self-hosted median $135 | n/a | [Ascend Upwork analysis](https://ascendautomationagency.github.io/upwork-analysis/upwork-analysis.html); [Ad Snipper](https://adsnipper.com/blog/hire-n8n-developer/); [BetOnAI survey of 81](https://betonai.net/n8n-vs-make-vs-zapier-2026-which-automation-platform-actually-earns-freelancers-the-most-money-real-income-data-from-81-operators/) |
| HubSpot implementation by a partner | $2,000 to $15,000 for a single-hub small business; $8,000 to $60,000 in a wider range; a partner can waive HubSpot's own onboarding fee | n/a | [SpotDev](https://www.spotdev.co.uk/blog/how-much-does-hubspot-onboarding-cost); [Avidly](https://www.avidlyagency.com/blog/hubspot-onboarding-fees-2026) |
| Website chatbot setup for a local business | $1,500 to $5,000 | $500 to $3,000 (solo operators), $3,000 to $8,000 (established agencies); setup often discounted for a 12-month term. Single source | [Vantaige chatbot guide](https://vantaige.io/ar/blog/sell-ai-chatbots-local-businesses-1k-5k-retainer-2026) |
| Mautic implementation | $500 to $5,000 for SMB (third-party blog, not a quote); partners say setup fees must be requested | managed hosting from EUR 247.50 (Dropsolid), $49.50 (Webempresa), $16 infra only (Elestio) | [Mautic managed](https://mautic.org/pricing); [Elestio](https://elest.io/open-source/mautic); [Webempresa](https://www.webempresa.com/en/hosting/advanced-mautic-hosting.html) |
| Agent-built custom bot | $30,000 to $150,000 with 15 to 20% yearly maintenance | n/a | one source ([Groovyweb](https://www.groovyweb.co/blog/ai-chatbot-development-cost-2026)); a different tier from SMB setup |

Common structure: one-time setup fee plus a monthly retainer; some add a performance bonus. One guide sets the retainer as a share of the build fee because upkeep scales with complexity.

## 3. How the BRIEF.md ladder compares

Guess, from the numbers above:

| ZS price (BRIEF.md) | Market band | Read |
|---|---|---|
| Launch Kit $1,500 one-off (founding $750) | AEO audit $500 to $2,000; local setup $1,500 to $5,000 | Low-to-middle of the setup band. Fair for a bundle that includes a site |
| Care plan $99 a month | Local AEO from $297 to $1,500; automation care $497 to $1,200 | Well under market. A sound entry price, but it will not fund a human hour of support. Guess: $149 to $299 would still sit below agencies |
| $1,000 read-only check | Audits $250 to $2,000 | In range |
| Assessment $2,500, first workflow $5,000 | Automation build $1,500 to $5,000 | Upper end. Needs a clear result to hold the price |
| Care $750 a month (established) | Care and feeding $650 to $1,200 | Matches |
| Self-serve Solo $49, Pro $99 | DIY AEO tools $29 to $199; HubSpot AEO $50; AI receptionist $29 to $97; chatbot $19 to $89 | Matches the SaaS band, so we compete with tool vendors on price. Differentiator has to be done-with-you, not features |
| $200 founder-hour floor | Upwork $40 to $100; seniors $120 to $175 (rate card) | Higher than freelancers. Holds only on fixed-fee packages |

## Gaps

- I did not get quotes from agencies. By rule, no contact with real people.
- Page prices change often. Typeform, DocSend, HubSpot Starter and Optimizely showed conflicting numbers.
- Open-source pricing pages mostly list cloud tiers; the self-hosted "enterprise" licences (Formbricks, GrowthBook, Chatwoot) are quote-only.
- GitHub reports `NOASSERTION` as the licence for most of these repos (open-core with a commercial folder). Licence checks belong to the candidate docs, since a managed service may have limits on some of them.
