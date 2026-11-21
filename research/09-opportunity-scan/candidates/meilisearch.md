# Meilisearch (open-source site search)

- **Category:** Add-on for content-heavy client sites. Not a stand-alone product.
- **Video:** Item 11, 40:17 to 44:14. Andrew wants it to replace Algolia on his interview archive. Jesse is 'super skeptical': search is a hard problem, Netflix has a 20-person team on it (41:48 to 42:18).

## What it is

Meilisearch is a fast search engine with typo-tolerance and hybrid (keyword plus AI) search that a site calls through an API. Repo: https://github.com/meilisearch/meilisearch. Pricing: https://www.meilisearch.com/pricing.

## License and repo health

| Item | Value (checked 2026-11-19) |
|---|---|
| License | MIT and OpenLDAP for the core. Enterprise Edition files are under BUSL-1.1 (non-production use only; production needs a paid license). `LICENSE` says `MIT AND OpenLDAP AND BUSL-1.1`. |
| Stars / forks | 59,909 / 2,801 |
| Last push | 2026-11-18. v1.57.0 on 2026-11-16, v1.56.2 on 2026-11-09. 100+ commits in the last 30 days. |
| Open issues | 320 |
| Self-host | One binary (the repo's own claim; we did not run it yet). Cloud: from $20 per month for an XS instance ($14.40 plus $5.28 disk), S $28.80, M $57.60, L $115.20, XL $258.40 (pricing page, US West). Free 14-day trial. |

The most active and mature repo of the five. Keep to the MIT parts; avoid EE features.

## What it does for an SMB

It gives a site a good search box and an optional "ask the site" box. That matters only when a site has a lot of content: a course library, a recipe archive, a shop with hundreds of products, an interview archive like Andrew's. For a 13-page service site (our usual build) it adds nothing.

## How Zero Sum could sell it

1. **Add-on to a build:** "smart search" for content-heavy clients only.
2. **Care plan perk:** re-index the site each night (agent job) and report which searches found nothing. Those misses are content ideas (and AEO question ideas).
3. **Internal:** put it behind our own help or research pages if they grow.
Not a product: Meilisearch Cloud at $20 per month already sells the hosted part.

## Price model

| Item | Amount |
|---|---|
| Setup | $600 (index, search box, styling, nightly re-index) |
| Monthly | $39 |
| Our cost | $5 to $20 per client: one shared self-hosted instance with one index per client, or Meilisearch Cloud XS at $20 (pricing page). |

## Quick test

Run the binary locally. Index the 13 URLs in the `zerosumsolutions.com` sitemap (from `research/07-aeo-baseline`). Ask 15 real buyer questions. Count how many return the right page in the top 3. Target 12 of 15 (guess). Read idle RAM. No spend.

## Risks

- Weak fit for small sites: we would sell to few clients.
- BUSL enterprise code: do not ship EE features without a license.
- Indexing private content by mistake; scope the crawl.
- Search quality is the product; one bad query hurts trust (Jesse's point).

## Scores (1-5, higher is better)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 2 | 'A better search box' is easy to say, but only sites with lots of content need it. |
| Demand | 3 | Trends, group 2: 'Meilisearch' mean 30.7, the highest of the five, but developer interest. Stars 59,909. |
| Build cost | 4 | One service, simple API, MIT core. |
| Run cost | 4 | One shared instance or $20 cloud XS covers many small indexes. |
| Time to first $ | 3 | Needs a content-heavy client; 4 to 6 weeks (guess). |
| ZS fit | 3 | We build sites. Zero-result searches feed AEO content ideas. |
| Moat | 1 | Maker sells hosted cloud from $20 per month; Algolia and others compete. |
| Risk | 4 | MIT core, very active repo; EE code is the only license trap. |
| **Total** | **24/40** | Unweighted sum. Build cost, Run cost and Risk score high when the cost or risk is low. |

## Sources

- Video 1 (The Next New Thing, 44:14): https://www.youtube.com/watch?v=-rcNy4nN2lM
- Transcript with 30-second time marks: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/sources/video1-transcript.txt`
- GitHub stats: `gh api repos/<owner>/<repo>` and `.../releases`, run 2026-11-19.
- Google Trends via `pytrends` (US, last 12 months, 2026-11-19). Each number is a relative index inside one group of five terms, not search volume. Compare only inside a group. Trends is a weak signal here: every term is small.
- License text: `gh api repos/meilisearch/meilisearch/contents/LICENSE` and `LICENSE-EE`
- Pricing page (crawl4ai, 2026-11-19): https://www.meilisearch.com/pricing

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Meilisearch Site Search pack (rank 22 of 41, retainer)
- Scores: S 2, D 2, B 4, R 4, T 3, F 3, M 1, K 4. Weighted 28.5 of 52.5 (54 of 100).
- Setup: $600. Monthly: $39. Our cost: $5-20 per client.
- Changes: D 3->2
