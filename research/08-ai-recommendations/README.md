# ZAB-50: AI-recommendation data set

Run date: **2026-11-19**. Research only: no outreach, no sign-ups, no spend. Branch `research/ZAB-50-ai-recommendation-dataset`.
(The ticket text says `research/05-ai-recs/`; `05-github-stack` already exists, so this is `08-ai-recommendations/` as briefed.)

## What was done
- **36 buyer prompts**, 6 solo-operator categories (interior designer, ceramics maker, fitness coach, photographer, bakery, consultant), 6 prompts each. 21 are national or online, 15 name a city (Austin, Portland, Chicago, Denver, Asheville). The products side is ceramics and bakery; the services side is the other four. File: `data/prompts.json` (every prompt gets the same suffix: "Name specific businesses and include their website links.").
- **3 engines x 36 = 108 answers**, all 108 saved raw with timestamp, model, search queries and links (`data/raw/<engine>/<id>.json`; full tool traces in `*.events.jsonl.gz`).
  - Claude: Sonnet 5.5, live WebSearch/WebFetch (Max OAuth, `claude -p`).
  - ChatGPT-family: GPT-6.1 Sol with live web search (Codex OAuth, `codex exec`). This is the Codex agent, not the consumer ChatGPT app.
  - Gemini: Gemini 4 Carbon via `agy`. It returns no search trace, so we cannot tell whether it searched live.
- **820 mentions, 678 distinct businesses** (`data/mentions.jsonl`, `data/leaderboard.csv`). Extraction of names, domains and rank was done by Claude Haiku 5.5 with a JSON schema; cached in `data/extraction/`.
- **Featured set** = solo or small business named by 2 or more engines: 80 businesses (`data/featured.csv`). 18 were named by all three.
- **Site audit** of the 80 featured sites and 54 candidate sites: schema, platform, nav, content, robots, llms.txt (`data/audit_*.jsonl`, `scripts/audit_site.py`; read-only GETs of public pages).
- **54 unfeatured candidates** found by live search, none of them among the 678 domains (`data/candidates.csv`), scored and ranked: **30 targets** (`data/targets_ranked.csv`, table below).

### Did elmo work? No, not practical. A script does the same job.
`elmohq/elmo` is cloned at `~/projects/tools/third-party/elmo` (MIT). It is a full platform (web app, worker, Postgres). To get ChatGPT and Gemini answers it scrapes the real consumer apps through paid vendors (Cloro and similar), and its own docs route Claude/Perplexity through model APIs, which we may not bill. It also tracks one named brand against competitors over time, which is the reverse of our job (discover unknown recommended businesses from open prompts). Setup would have needed new paid vendors, so it was skipped per the billing rules. `scripts/run_prompts.py` does the discovery job over the three subscription lanes. Elmo stays a candidate for the ZAB-6 visibility-report product, not for this data set. Its query fan-out and citation-category ideas are worth copying if we build our own tracker.

## Reproduce
```
python3 scripts/run_prompts.py            # 108 runs, skips files that exist; ~35 min at 8 workers
python3 scripts/extract_mentions.py && python3 scripts/aggregate.py
python3 scripts/source_analysis.py
python3 scripts/find_candidates.py        # live search for unfeatured peers
python3 scripts/audit_site.py data/candidates.csv data/audit_candidates.jsonl
python3 scripts/rank_targets.py
python3 scripts/summarize_audit.py data/audit_featured.jsonl
```

## Findings: what the top recommended businesses have in common
Featured = 75 reachable sites of the 80. Compared with the 48 reachable unfeatured candidates.

| Signal | Featured | Unfeatured peers |
|---|---|---|
| Any JSON-LD | 84% | 81% |
| LocalBusiness schema | 35% | 25% |
| Rating markup (aggregateRating) | 2% | 4% |
| FAQPage schema | 4% | 8% |
| Has a blog or journal | 54% | 35% |
| Median homepage words | 707 | 369 |
| FAQ page | 24% | 18% |
| Reviews or testimonials page | 13% | 8% |
| robots.txt blocks an AI bot | 4% | 8% |

1. **Own site is the source.** 869 of 1,002 links in answers point to the recommended business's own site; only 133 go to third parties. Engines name a business when its own site states clearly who it serves, where, and what it sells.
2. **Schema is table stakes, not the differentiator.** 84% of featured sites have JSON-LD, but almost none have rating or FAQ markup. Unfeatured peers are nearly as likely to have schema. What separates them is **depth of own-site content**: nearly twice the homepage text, and more blogs.
3. **Platform:** Squarespace 24, Shopify 18, WordPress 16, Webflow 4, Wix 4. No custom stacks. Shopify stores publish an auto-generated `llms.txt` (all 18 featured Shopify sites, and 4 Wix sites), so `llms.txt` is a platform default and says nothing about merit. Squarespace and WordPress sites mostly have none (21 of 24 and 14 of 16 lack it) and are still recommended.
4. **Look and structure** (screenshots of six featured sites, not committed): a one-line statement of who it is for in the first screen (Jonathan Stark: "I help consultants and professional service firms price their services more profitably"; Strength After 50: "Smart Strength Training For People Over 50"), one clear call to action, the real products or work in the hero, and a short top nav of 4 to 9 items (about, shop or services, contact, sometimes FAQ or blog). Niche specificity beats generic polish: Strength After 50 is a plain site with a bold niche line and an "as featured on" press strip, and it was named by all three engines.
5. **Niche plus place wins.** Gluten-free (defloured), vegan shipping (Yvonne's Vegan Kitchen), over-50 strength, restaurant-grade dinnerware (Notary, Felt+Fat, Jono Pandolfi), headshots (Peter Hurley), pricing for consultants (Jonathan Stark). Generic "photographer in city" or "interior designer in city" prompts produced the least overlap between engines.
6. **Off-site sources.** Third-party links in answers: The Knot (11), Explore Asheville (9), ATLY, Luxe Source, Apartment Therapy, Zola, Houzz, WeddingWire, Tribeza. Search results retrieved most often (Claude and Codex traces): Reddit (353), YouTube, Axios, Wikipedia, Wallpaper, Homes & Gardens, Houzz, Zola, WeddingWire, VegNews, Explore Asheville. Directory and local-guide presence matters most for weddings, local interiors and city-specific searches. Full list: `data/sources_ranked.csv`. Instagram is linked from 81% of featured sites, Facebook 60%, Pinterest 27%, Yelp 4%.
7. **Engines disagree.** 678 distinct businesses came out of 108 answers; only 92 were named by 2 or more engines and 18 by all three. Overlap by domain: Codex and Gemini 66, Claude and Gemini 44, Claude and Codex 23. Gemini names the most (380 mentions) and the long tail; Claude the fewest (261). One businesses-by-engine run is a snapshot, not a stable ranking.

**Implication for the offer (AEO starter pages):** the cheapest wins for a solo operator are a plain statement of niche, place and price on the homepage, a longer homepage with real detail, an FAQ page and FAQ/rating markup (rare even among featured sites, so a cheap differentiator), and being listed on the directories the engines cite for that category. Do not sell `llms.txt` as a feature on Shopify stores: they already have one.

## Ranked unfeatured targets (30)
Score = AEO gap points (what we can fix) + fit points (site loads, sells or takes bookings, category has featured peers). Rules are in the header of `scripts/rank_targets.py`. Maximum 5 per category. Reasons are the missing signals measured on 2026-11-19. These are **not** in any answer of the 108; they are similar solo operators in the same categories and price tiers.

| # | Business | Site | Category | Place | Score | Reason (gaps found) |
|---|---|---|---|---|---|---|
| 1 | Whiskey Crumbs | whiskeycrumbs.com | bakery | Leander, TX | 16 | no schema at all, no FAQ, thin homepage, made-to-order custom cookies need clear ordering info |
| 2 | Evensen Design | evensendesign.com | interior designer | Austin, TX | 14 | no schema, no FAQ or ratings, thin homepage; full-service studio in a prompted city |
| 3 | Batch Bake Shop | batchbakeshop.com | bakery | Seattle, WA | 13 | no schema, no FAQ, thin homepage; licensed cottage bakery |
| 4 | Cakes by Nita | cakesbynita-llc.com | bakery | Bethel, NC | 13 | no schema, no FAQ, no blog; wedding and occasion cakes |
| 5 | Draft (Nick Disabato) | draft.nu | consultant | Chicago, IL | 13 | no business or person schema, no FAQ, no blog; conversion consulting |
| 6 | Goodstory | itsagoodstory.com | consultant | Portland, OR | 13 | no schema, no FAQ, thin homepage; brand strategy and fractional CMO |
| 7 | KrispFit | krispfit.com | fitness coach | Nashville, TN | 13 | no schema, no FAQ, no blog; in-person coaching for women |
| 8 | Angela Anderson Interiors | angelaandersoninteriors.com | interior designer | Colorado Springs, CO | 13 | no schema, no FAQ, no blog |
| 9 | Raereu Ceramics | raereuceramics.com | ceramics maker | Denver, CO | 12 | no schema, no ratings, thin homepage; cups, mugs and home goods |
| 10 | Keira Marie Designs | keiramariedesigns.com | ceramics maker | Asheville, NC | 11 | no person or product schema, no FAQ, 114-word homepage |
| 11 | Anne Coyle Interiors | annecoyleinteriors.com | interior designer | Chicago, IL | 11 | no business schema, no FAQ, thin homepage |
| 12 | Ashley Stiles Interiors | ashleystilesinteriors.com | interior designer | Asheville, NC | 11 | no business schema, no FAQ, thin homepage |
| 13 | Wendy O'Brien Interior Planning & Design | wendyobrienid.com | interior designer | Portland, OR | 11 | robots.txt blocks GPTBot, ChatGPT-User and other AI bots; no FAQ, no blog |
| 14 | Abigayle Tarsches Photography | atarschesphoto.com | photographer | Portland, OR | 11 | no business schema, no FAQ, thin homepage; editorial headshots |
| 15 | Nom Ceramics | nomceramics.com | ceramics maker | Austin, TX | 10 | 97-word homepage, no about page, no FAQ |
| 16 | STT Ceramics | sttceramics.com | ceramics maker | Portland, OR | 10 | 99-word homepage, no about page, no FAQ |
| 17 | Amy Cakes | amycakesnc.com | bakery | Cary, NC | 9 | no business schema, no FAQ, no blog, no about page; posts a price list |
| 18 | Cake My Day Nashville | cakemydaynashville.com | bakery | Nashville, TN | 9 | no business schema, no FAQ, no rating markup |
| 19 | Chad Chandler | chadchandler.com | consultant | Denver, CO | 9 | no FAQ, thin homepage, no blog; marketing strategy audits |
| 20 | REACH Ecommerce Consulting | reach-ecommerce-consulting.com | consultant | Denver, CO | 9 | no business schema, no FAQ; Shopify and DTC growth |
| 21 | Reservoir Strength | reservoirstrength.com | fitness coach | Asheville, NC | 9 | no business schema, no FAQ, thin homepage |
| 22 | Lindsay B Photography | lindsaybphoto.com | photographer | Arvada, CO | 9 | no business schema, no FAQ, thin homepage; headshots from about $395 |
| 23 | Ryan McKerley Pottery | ryanmckerley.com | ceramics maker | Austin, TX | 8 | no FAQ, no ratings, thin homepage |
| 24 | Erick Kagai | kagai.me | consultant | remote (Nairobi) | 8 | no FAQ, no blog; Shopify Plus consulting at a posted price. Weakest fit: not US-local |
| 25 | Strength Wise Barbell | strengthwisebarbell.com | fitness coach | Evanston, IL | 8 | no business schema, no blog; 1:1 and semi-private training |
| 26 | WeLLBody Lab | wellbodylab.com | fitness coach | Portland, OR | 8 | no FAQ, no blog; online strength programs |
| 27 | Milana Gilligan Photography | milanagilliganphotography.com | photographer | Portland, OR | 8 | no FAQ, no blog; headshots from $350 |
| 28 | Coach Molly Fitness | coachmollyfitness.com | fitness coach | Denver, CO | 7 | no FAQ, no ratings; online coaching $99.99 to $199.99 a month |
| 29 | Bridgette Bloomquist Photography | bridgettebloomquistphotography.com | photographer | Austin, TX | 7 | no FAQ, no blog |
| 30 | Erin Schedler Photography | erinschedlerphoto.com | photographer | Seattle, WA | 7 | no business schema, no FAQ, no rating markup |

Per-target detail (offer, platform, solo evidence URL, why similar): `data/targets_ranked.csv`.

## Limits (read before acting on this)
- One run per prompt and engine. Answers vary between runs; treat the featured list as a sample, not a ranking. Re-run monthly to see stability.
- "ChatGPT" here is GPT-6.1 Sol through Codex with web search, and "Claude" is Sonnet 5.5 with web search. Consumer apps may answer differently (elmo's scraper approach would capture those, at a cost).
- "Unfeatured" means absent from these 108 answers. Candidates were found by a model with live search and each site was fetched; solo status rests on the cited page and was not checked by hand. A human should check each before any use.
- Gap scoring is a transparent heuristic. Thin-homepage counts can be low on image-led or JS-heavy sites. It is not proof that a gap caused a missed recommendation, and featured sites show the same gaps (no rating markup at 98%).
- Alex's caveat holds: featured sites are not targets. Nothing in `targets_ranked.csv` came from the featured set.
- Sample size is small (36 prompts, 6 categories). Photographers and consultants have few featured peers (11 and 8).

## Contact records
Contact records are **not in this repo**. `~/projects/zs-business` is a public repo whose rules ban client data and need a ZSB ticket and PR, so the file was kept outside git for human review:
`/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/2026-11-19-zs-agent-business-zab-50-prospect-contact-records.csv`
(30 rows: name, domain, place, public email where shown on the homepage (9 of 30), contact-page link, status "NOT CONTACTED"). Nothing was sent.
