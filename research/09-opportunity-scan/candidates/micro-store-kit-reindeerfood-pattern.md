# Candidate: Micro-store kit (the kids' reindeer food business as a pattern)

Source: Video 2 at 04:00-05:00. A parent ("John" on X, per the captions) gave three kids (grades 3, 6, 7) Claude Code. They built and launched a seasonal product site and made a first sale. Live site: https://reindeerfood.co (copy: `.../sources/video2-evidence/reindeerfood-co-site.md`, fetched 2026-11-19).
Category: product pattern for our Launch Kit. Also a proof point for marketing. Not a separate product.

## What it is
A one-page store for a seasonal craft product: a DIY kit at $20 and ready-mixed packs (2 for $14, 3 for $15, extras $5), free US shipping, a Christmas order deadline of 2026-12-15, a countdown, a recipe page and a poem. Checkout is plain Stripe Payment Links (links like `buy.stripe.com/...` on the page). No cart, no database visible.
I could not confirm sales volume. The video says "they made their first sale". The page shows no sales count.

## License and repo health
No repo found or claimed. It is a live commerce site, so nothing to licence. The pattern is not protected, and the product is a Christmas craft kit with no brand moat.

## What it does for an SMB
Shows that a one-page site with Stripe Payment Links is enough to start selling a simple physical product. That is the exact shape of the "solo operator who sells online" the BRIEF targets (`/Users/zero-suminc./projects/zs-agent-business/BRIEF.md`, line 58).

## How Zero Sum could sell it
- Productise as a "Micro-store" tier inside the Launch Kit: one page, Stripe Payment Links, a shipping and returns block, product schema, and a Business Hub feed (ties to the ChatGPT listing candidate). Target: a seller going live in one day.
- Use the story in sales copy: "A 12-year-old shipped this with Claude Code. We ship yours properly, with schema, returns policy and a feed."
- Do not sell a food or kids' product ourselves; seasonal physical goods bring fulfilment and food-labelling duties.

## Price model (guesses)
- Micro-store setup: $490 (below the $1,500 Launch Kit, for sellers with 1-5 products and no booking or portfolio).
- Monthly: Care $99. Stripe fees are the client's (Stripe standard 2.9% + 30c per US card payment; check current rates before quoting).
- Our cost: a template-driven build of about 3 founder hours, $600 at the floor, so the price above only works when most steps are scripted. At $490 the margin at the floor is negative; sell it as a funnel into Care or raise it to $750 (the founding price of the Launch Kit).

## Rubric scores
| Score | Value | Reason and evidence |
|---|---|---|
| Sellability | 3 | Easy to explain ("a store live in a day"), but buyers can use Shopify, Stripe or Squarespace, and a kids' project shows how simple it is. |
| Demand | 3 | The BRIEF already targets product sellers; seasonal spikes help. No search data pulled (guess). |
| Build cost | 4 | A template and a Stripe link script. 10-20 hours once (guess). |
| Run cost | 4 | Static hosting is near $0; support is the cost. |
| Time to first $ | 4 | It sits inside the Launch Kit we plan to sell anyway. |
| ZS fit | 5 | Site builds, schema, feeds, AEO. |
| Moat | 1 | Anyone, including a child, can copy it (that is the story). |
| Risk | 3 | Low data risk with Payment Links; support load for physical orders if clients ask us to handle disputes. |
Total 27 of 40.

## Quick test
Build a mock micro-store from our Launch Kit template for a fictional product on a local preview. Time it. Pass if the build takes 3 hours or less and passes `aeo.js check` at 80 or more. No client, no spend, no Stripe live account.

## Risks
- A race to the bottom on price.
- Seasonal demand: the pattern's own deadline is 2026-12-15.
- Physical goods bring returns, tax and labelling issues that stay with the client.
- The evidence for sales is one video line, not data.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Micro-store tier of the Launch Kit (rank 6 of 41, service)
- Scores: S 3, D 3, B 4, R 4, T 4, F 5, M 1, K 3. Weighted 35 of 52.5 (67 of 100).
- Setup: $750. Monthly: Care $99. Our cost: ~3 h build ($600 at floor).
- Changes: review: price set to $750
