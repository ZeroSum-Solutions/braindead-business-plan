# Search trends: direction and rough demand

Date: 2026-11-19. Part of the ZS opportunity scan, market study.

## Method

- Tool: `pytrends` (unofficial Google Trends client), installed in a throwaway venv. Free, no account.
- Window: weekly data, 2021-11-14 to 2026-11-15, US, all categories. Script and raw data: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/market/data/` (`trends.py`, `trends_raw.json`, `trends_rel.json`).
- Google Trends scales each query group to its own peak, and it compares at most five terms at once. I put "AI SEO" in every group as a common anchor. The "Volume index" column is each term's 52-week average divided by the anchor's 52-week average in the same group, times 100. So "AI SEO = 100".
- Trends gives integers. Terms under 1 round to 0. A 0 means "too small to measure", not "nobody searches".
- Trends shows no absolute volume. For real counts I found only third-party figures, listed below, and none names its tool. I could not run Keyword Planner, Semrush or Ahrefs.

## Review update (2026-11-19)

Two reviewers found two problems in the first run. Both are fixed here; the table below is the first run, kept for the record.

1. **"GEO" squeezed group 1.** "GEO" (geography) peaked at 100, so the other terms in that group were stored as integers from 0 to 20 and the long phrases as 0 to 4. That rounding makes their growth figures rough. I re-ran group 1 without "GEO" on 2026-11-19 (`data/trends_rerun_nogeo.py`, output `data/trends_rerun_nogeo.json`). Last 52 weeks against the 52 weeks before:

| Term | 52w avg (AI SEO = 42.5) | Prior 52w | Change |
|---|---|---|---|
| AI SEO | 42.5 | 30.8 | +38% |
| AEO | 32.1 | 12.9 | +148% |
| ChatGPT for business | 25.3 | 14.9 | +70% |
| generative engine optimization | 7.9 | 4.0 | +96% |
| answer engine optimization | 5.2 | 2.3 | +125% |

The direction holds. The first run's +154% for "AEO" and +115% for the long phrase were close.

2. **"AEO" is not a clean term.** It is also the American Eagle Outfitters stock ticker ([investor site](https://investors.ae.com/investor-home/default.aspx)). Do not use the "AEO" row as demand evidence. Use the long phrases, which are small but clean.

I also added buyer-problem phrases in a second re-run group (same files): "website for small business" 21.2 (+95%), "online booking system" 2.8 (+93%), "show up in ChatGPT" 1.6 (+45%), "Meilisearch" 1.4 (+111%). Owners search for "website for small business" far more than for any AEO term. "Show up in ChatGPT" is tiny, so the earlier line "buyers search for the problem" is a guess, not a finding.

Searches show interest, not purchases. No row in `INDEX.md` now uses search growth alone to set Demand above 3.

## Results

Volume index: AI SEO = 100. "52w" is the last 52 weeks (2025-11-23 to 2026-11-15). "Prior 52w" is the 52 weeks before that. "Last 12w" is the average of the last 12 full weeks (to 2026-11-08).

| Term | Volume index | 52w avg | Prior 52w avg | Change | Last 12w avg | Read |
|---|---|---|---|---|---|---|
| GEO | 689 | 60.8 | 48.0 | +27% | 52.9 | Not usable: "GEO" also means geography. Ignore |
| AI agency | 156 | 49.4 | 21.5 | +129% | 21.3 | Big and rising; mostly people who want to start one |
| marketing automation | 94 | 39.3 | 28.1 | +40% | 18.6 | Large, steady, mature |
| AEO | 77 | 6.8 | 2.7 | +154% | 5.3 | Growing fast from a low base; the acronym beats the full phrase |
| dunning | 75 | 23.7 | 24.3 | -3% | 19.9 | Not usable: "Dunning" is also a surname and the Dunning-Kruger effect |
| ChatGPT for business | 60 | 25.0 | 15.2 | +64% | 11.9 | Broad, how-to intent |
| AI receptionist | 23 | 9.5 | 2.8 | +232% | 5.7 | Fastest clear commercial riser |
| generative engine optimization | 19 | 1.7 | 0.8 | +102% | 1.0 | Small; below "AEO" |
| AI bookkeeping | 13 | 5.5 | 2.4 | +130% | 2.5 | Rising; searches go to "bookkeeping services" |
| answer engine optimization | 13 | 1.1 | 0.5 | +115% | 1.0 | Small; jargon term |
| AI automation agency | 11 | 3.5 | 1.5 | +129% | 1.2 | Small niche; mostly "what is" and "reddit" |
| open source CRM | 7 | 3.0 | 1.2 | +144% | 1.0 | Small and tool-seeking |
| Chatwoot | 6 | 2.5 | 0.5 | n/a (base under 0.5) | 0.3 | Tiny |
| AI SEO | 100 (anchor) | 8.8 | 6.6 | +33% | 4.7 | Base term |
| AI chatbot for website | 3 | 1.4 | 0.9 | +50% | 0.6 | Tiny as a phrase |
| Mautic | 3 | 1.1 | 0.8 | +40% | 0.1 | Tiny |
| HubSpot alternative | 2 | 0.9 | 0.5 | n/a | 0.2 | Tiny |
| Mailchimp alternative | 0.7 | 0.3 | 0.0 | n/a | 0.0 | Near zero |
| Intercom alternative | 0.4 | 0.2 | 0.0 | n/a | 0.0 | Near zero |
| Zendesk alternative | 0.3 | 0.1 | 0.0 | n/a | 0.0 | Near zero |
| Papermark | 0.3 | 0.1 | 0.0 | n/a | 0.1 | Near zero |
| Formbricks | 0.2 | 0.1 | 0.0 | n/a | 0.0 | Near zero |
| failed payment recovery | 0.2 | 0.1 | 0.0 | n/a | 0.1 | Near zero |
| Typeform alternative | 0.0 | 0.0 | 0.0 | n/a | 0.0 | Below detection |
| customer feedback survey tool | 0.0 | 0.0 | 0.0 | n/a | 0.0 | Below detection |

Group-by-group raw numbers are in `trends_raw.json`. I added the "alternative" and tool-name terms (Formbricks, Papermark, Typeform, HubSpot, Intercom, Zendesk, Mailchimp) because they test whether SMBs search for the swap the videos describe.

### Warnings on the data

- The last 12 weeks sit far below the 52-week average for almost every term, including generic "marketing automation" (18.6 vs 39.3). A drop that wide on a mature term looks like a recent-data or seasonal effect (Oct and Nov are slower for B2B), not a collapse. Do not read the last quarter as a trend break. Re-run in January.
- Several terms peaked in the same weeks (late Sept 2025, May to June 2026). Those peaks may be news-driven or sampling noise.
- Rising-query lists for the tiny terms were filled with junk ("sushi", "how to bake a cake"). That is what Trends returns when a term has almost no volume. It confirms the terms are small.

## Evidence per term

**AEO / "answer engine optimization", GEO / "generative engine optimization", AI SEO.** All three grew 100% or more year on year, but the full phrases are small. People type "AEO" about six times more than the long form. Top related queries for the long phrase are "aeo", "search engine optimization" and "generative engine optimization" (`trends_rel.json`). Third-party volume estimates: about 5,400 a month for "answer engine optimization" ([Seonio](https://seonio.com/wiki/answer-engine-optimization)) and about 5,000 and 8,000 a month for the long AEO and GEO phrases ([Something Inc.](https://somethinginc.com/blog/generative-engine-optimization-keyword-demand-research/)). Neither names its tool or country, so treat both as a rough order of magnitude: thousands a month, not tens of thousands. [Rankability](https://www.rankability.com/assets/where-seo-is-going-2026.pdf) says AEO and GEO went from near zero in 2023 to a named market in 2025, then plateaued in early 2026 at small absolute volume. Our Trends data agrees on "small, still growing year on year". The buyers are not searching for "AEO". Guess: they search for the problem; the exact phrase "show up in ChatGPT" is tiny (re-run above). Demand shows up in the consumer data instead: [BrightLocal](https://www.brightlocal.com/research/local-consumer-review-survey/), 45% of consumers use AI for local recommendations.

**ChatGPT for business.** Up 64%, with a late-Nov 2025 peak. Generic how-to intent. A content and training hook, not a product keyword.

**AI receptionist.** Up 232%. Related queries: "virtual receptionist" (top), "ai receptionist for small business" (48 relative), "ringcentral ai receptionist". The market is already served by cheap SaaS at $29 to $97 a month (see `pricing.md`). A reseller or setup play has thin margin.

**AI chatbot for website.** The exact phrase is tiny (index 3). Buyers likely search for named tools (Tidio, Chatbase, Intercom) or "live chat". Test those names before building.

**marketing automation.** Large and steady (+40%). Searchers for "AI automation agency" also look up "marketing automation agency" (98 vs 100 relative for "what is ai automation agency", `trends_rel.json`), so this is an established agency category.

**Mautic and Chatwoot.** Both tiny. Mautic related queries: "mautic email", "mautic documentation", "mautic github", "mautic pricing" (16 relative). Those are users and developers, not new buyers. No term in the data shows SMB owners asking for these tools by name.

**open source CRM.** Small (index 7) but +144%. Related: "best open source crm", "open source crm github", "twenty crm open source" (rising). Searchers are mostly developers. The owner who needs a CRM searches "CRM for [industry]".

**AI agency / AI automation agency.** "AI agency" is big and doubled, but "AI automation agency" is small, and its top related queries are "what is ai automation agency" and "ai automation agency reddit". Guess: most of this volume is people who want to start an agency, not owners who want to hire one. Zero Sum should not read this as buyer demand.

**dunning / failed payment recovery.** "Dunning" is polluted. "Failed payment recovery" is near zero. The need is real for subscription businesses (see ChurnBuster prices in `pricing.md`), but no one searches for it by this name. Buyers find it through Stripe docs or word of mouth.

**customer feedback survey tool.** Below detection. Formbricks at 0.2. Typeform alternative: 0. This is a developer-led or inbound-from-GitHub product, not a search-led one.

**AI bookkeeping.** Up 130%, from a small base. Related queries are all conventional "bookkeeping services" and "small business bookkeeping", so AI is a rising add-on to a large existing market. Video 2 covers Claude's personal-finance and bookkeeping features; those will move this term.

**"X alternative" terms (HubSpot, Mailchimp, Intercom, Zendesk).** All near zero. This is the most important negative signal in the file: owners do not search for the cheaper swap. The swap has to be sold, not harvested from search.

## Take-aways

1. Search demand is strongest where the buyer states the problem or the job: "AI receptionist", "marketing automation", "bookkeeping services". It is weakest for open-source tool names and "X alternative".
2. AEO terms are small but grow 100%+ a year. This fits an early market where the demand is consumer behaviour, not owner searches. It supports outbound and content selling, not SEO-led lead flow.
3. "AI agency" shows hype interest. Do not mistake it for buyers.
4. Re-run `trends.py` in January 2027 to see whether the late-2026 dip was seasonal.
