# Candidate: Productized data feed (Front Run) and the pattern for Zero Sum

Source: Video 2 at 13:00-15:00. A builder ("JG" in the captions) sells a feed of which startups top investors follow on X. The host says he reached $10,000 in monthly recurring revenue in six weeks and charges $49 per month.
Date checked: 2026-11-19. Evidence: `.../sources/video2-evidence/frontrun-vc.md`, `frontrun-mcp-listing.md`, `github-repo-health-2026-11-19.txt`.
Category: product pattern (productized data plus API and MCP). The Front Run product itself is not for us.

## What it is
Front Run (https://www.frontrun.vc) shows which startups 1,000+ top venture investors follow on X, with funding data on 42,000+ companies. It has an API and an MCP server (33 tools, version 2.5.2 per the listing at https://mcpservers.org/servers/jongall45/frontrun-mcp-server). Source repo: https://github.com/jongall45/frontrun-mcp-server.

## Claims checked
- Host: $49 per month. Front Run's page shows Free ($0, your sectors, last 7 days), Pro $99 per month after a 7-day free trial (full real-time network plus the API), and Max $199 per month (4x usage, full history, Stealth and Accelerator lanes). The $49 figure does not match. It may be an earlier price (guess).
- Host: $10,000 MRR in six weeks. I found no independent source. Unverified.

## License and repo health (gh API, 2026-11-19)
MCP server repo: MIT, 1 star, created 2026-03-13, last push 2026-08-04, 0 open issues. Thin and quiet. The business is closed hosted data; the repo is just a client.

## What it does for an SMB
Nothing. Its customers are investors and founders. The lesson is the model: collect a hard-to-gather signal, sell it cheaply, and ship it as a UI, an API and an MCP server so agents can buy it too.

## How Zero Sum could apply the pattern
We already hold a unique data set: ZAB-50 has 108 raw engine answers, 820 mentions, 678 businesses and 80 featured solo businesses (`/Users/zero-suminc./projects/zs-agent-business/research/08-ai-recommendations/`). Productize it as an "AI visibility benchmark" for solo-operator categories (interior design, ceramics, fitness, photography, bakery, consulting):
- A monthly report per category, with who the engines name and why (sources).
- An MCP or CSV for agencies.
- A free "check your business" page that is also a lead magnet for the ChatGPT listing service.
Caution: a data set from three engines on 36 prompts is small, and engine answers change weekly. The product needs recurring runs and a clear method note.

## Price model (guesses)
- Self-serve report: free sample, $29 per month per category, or $99 per month for all categories (Front Run's own Pro price as a ceiling).
- Agency API: $199 per month (Front Run Max price as an anchor).
- Our cost: subscription proxies for runs, roughly 35 minutes of wall time per 108-answer run (ZAB-50 README), storage near $0. Founder time for method upkeep: about 2 hours per month.

## Rubric scores
| Score | Value | Reason and evidence |
|---|---|---|
| Sellability | 2 | Solo operators buy results, not benchmarks; agencies might buy. |
| Demand | 2 | No demand data; the host's $10K MRR is unverified. |
| Build cost | 3 | We have the collection scripts; we need a site, a payment link and a refresh job. About 30 hours (guess). |
| Run cost | 4 | Subscription lanes, local storage. Terms of use for scraping engines need a check. |
| Time to first $ | 2 | Needs an audience first (guess). |
| ZS fit | 4 | Reuses ZAB-6 and ZAB-50 work directly. |
| Moat | 2 | The method is copyable, but a longer time series builds a lead. |
| Risk | 3 | Engines change; accuracy claims could be challenged; subscription-lane terms may not allow resale of outputs (check). |
Total 22 of 40.

## Quick test
Cut one category (for example ceramics, 6 prompts) from the ZAB-50 data into a one-page report with the method and date. Run the prompts again a week later and report the overlap between the two lists. Pass: at least half of the named businesses repeat. If they do not, the data is too unstable to sell.

## Risks
- Unstable engine answers.
- Resale terms of the subscription lanes.
- Front Run's price mismatch and unverified MRR mean we should not copy its numbers.

## Review corrections (2026-11-19)

- **No buyer test yet.** Front Run's $99 and $199 plans sell investor deal sourcing, not local SEO data. Before building, show one dated sample to agencies (after Devin approves the send) and ask for a paid commitment tied to a decision they make each month.
- **Repeatability.** One run per prompt is noise (ZAB-50: 18 of 678 businesses named by all three engines). Run each prompt 3 or more times. The ZAB-50 runner skips files that already exist, so each monthly run must write to a new dated folder.
- **Terms first.** Check each lane's terms for collection and for publishing derived data before automating anything.
- **Not before launch.** BRIEF line 114 bans generic AI wrapper SaaS before launch. Park the paid CSV or API until after 2027-01-27.
- **Run cost.** About 2 hours a month of upkeep is $400 at $200 an hour, so R is 2.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: AI-recommendation data product (Front Run pattern) (rank 30 of 41, product)
- Scores: S 2, D 2, B 3, R 2, T 2, F 4, M 2, K 3. Weighted 25 of 52.5 (48 of 100).
- Setup: free sample. Monthly: $29-99 report; $199 agency API. Our cost: ~2 h/mo upkeep; $0 cash.
- Changes: review: R 4->2 (2 h/mo = $400)
