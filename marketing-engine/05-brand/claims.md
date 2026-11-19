# Claims

Version 0.1.0-prename. What we may say, what we may not, and what has to be true before a claim ships. The nine cut rules come from `.claude/skills/cut-build-video/SKILL.md`. The QC gate (P4) and the cut pipeline read the machine-readable list at the bottom.

## The nine rules (never bend)

1. A person reviews and posts. Agents never publish, schedule or upload.
2. No revenue, ranking or result promises, in words or on screen.
3. No prices on screen until the team approves them (`price_approved` in `brand.json`). Saying we disagreed on price is fine.
4. Alex's other business never appears: no name, studio, products, or anything in the background.
5. No client or tester material without their written permission on the ticket.
6. No product name until it is picked (ZAB-51; `name_approved` in `brand.json`).
7. No AI avatars and no AI-generated people (ZAB-54 is open).
8. Blur or cut anything sensitive on screen.
9. Nothing staged, and nothing out of order that changes what happened.

## Claims we can make (with the proof each one needs)

| Claim | Proof required before it ships |
|---|---|
| "Three friends building in public, one video a day" | none beyond the calendar |
| "N agents / N checks / N days" (a real number) | the number is visible in the footage, the repo or a log the reviewer can open |
| "It works / it's live / it's green" | the screen shows it working at that moment in the video |
| "It broke / we got stuck" | true, and shown. Stuck is a fine story |
| "We built X in Y hours" | the commit or log timestamps show it |
| "An agent did X without being asked" | the trace is on screen or in the cut sheet |

## Claims we never make

- Anything about income, customers, growth, ranking, "top", "best", "#1", "guaranteed" or "results".
- "Anyone can start a business in N minutes" or any time-to-result promise.
- Comparisons to named competitors, or statements about another company's product.
- Testimonials or tester quotes without written permission on the ticket.
- That a person is replaced, or that an AI is a person.
- Health, legal, tax or financial advice.
- The product name or any price while its flag in `brand.json` is false.

## Withheld state

When `name_approved` is false the blocks print a neutral `NAME PENDING` marker, never a guess. When `price_approved` is false the counter block refuses currency symbols and the QC gate fails any frame with a price.

## Machine-readable (read by `mb lint-copy`, `build.py` and the QC gate)

`price_patterns` apply while `price_approved` is false and always in block defaults. `banned_phrases` and `banned_patterns` apply always. The withheld names are `name`, `product_name` and `name_candidates` in `brand.json`.

```json
{
  "banned_phrases": [
    "guaranteed",
    "make money",
    "get rich",
    "passive income",
    "10x",
    "game-changer",
    "game changer",
    "revolutionize",
    "disrupt",
    "this changes everything",
    "stay tuned",
    "like and follow",
    "number one",
    "#1",
    "best in",
    "top rated",
    "results",
    "earn",
    "income",
    "revenue",
    "profit"
  ],
  "banned_patterns": [
    "\\b\\d+\\s?%\\s?(off|more|growth|roi)\\b"
  ],
  "blocked_while_flag_false": {
    "name_approved": [
      "{brand.name}",
      "{brand.product_name}"
    ],
    "price_approved": [
      "any currency amount"
    ]
  },
  "price_patterns": [
    "[$€£¥]\\s?\\d",
    "\\d\\s?(usd|dollars|bucks)\\b",
    "\\b\\d[\\d,.]*\\s?(per|a|/)\\s?(month|mo|year|yr|seat|user)\\b"
  ]
}
```
