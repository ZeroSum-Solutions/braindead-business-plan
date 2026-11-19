# Lead intake fix on existing tools (new row from the review pass)

- **Category:** Done-for-you service, with an optional monthly check-in.
- **Source:** GPT-6.2 Sol WARN3 (`../REVIEW-LOG.md`): owners who already pay for a booking or CRM tool need the intake path fixed, not a new receptionist product. Receptionist prices for comparison: `../market/pricing.md`, line 29.
- **Status:** Not tested. Every price and hour figure below is a guess. HoneyBook and Jobber are named as examples of tools owners already use; their pricing was not checked in this scan.

## What it is
We connect the client's website form, chat and email to the tool they already pay for (for example HoneyBook or Jobber), set an auto-reply from approved facts, set an owner alert, and test 10 real-looking enquiries end to end. A lighter variant of Idea 3 in `../BIGGER-IDEA.md`, for clients who do not move to zs-business.

## Why it exists
- AI receptionist SaaS is cheap: Goodcall $79 to $299 a month, Smith.ai from $150 for 75 calls (`../market/pricing.md`, line 29). We cannot beat those on price, so we sell the fix of a broken intake path.
- Test 1 did not test an inquiry path; that step is still untimed (`../tests/aeo-audit/RESULT.md`, line 168). That a broken intake path is common is a guess until the full audit runs on a client.

## Price model
| Item | Amount |
|---|---|
| Setup | $1,500 to $2,500 |
| Monthly | optional $149 check-in (about 0.5 founder hour plus a test enquiry) |
| Our cost | 8 to 12 founder hours (guess). $1,500 covers 7.5 hours at the $200 floor (BRIEF.md line 56), so most jobs land near $2,500. |

## Risks
- Client records: the data stays in the client's own tool. If any record would pass through our systems, it goes to zs-business only (BRIEF.md line 106).
- Each vendor's automation limits differ. Scope per tool after a read-only look.

## Scores (1-5, higher is better)
| Criterion | Score | Reason |
|---|---|---|
| Sellability | 3 | "Your form loses leads" is concrete if the audit shows it. |
| Demand | 3 | Lead follow-up is the largest automation category on Upwork (`../market/competition.md`, signal 7). |
| Build cost | 4 | Uses the vendor's own automations. |
| Run cost | 4 | The optional check-in is under $100 of founder time. |
| Time to first $ | 3 | Follows an audit. |
| ZS fit | 4 | Fits "first workflow" on the BRIEF ladder. |
| Moat | 2 | Many freelancers do this. |
| Risk | 3 | Touches live client enquiries. |

## Current INDEX scores (synced 2026-11-19, after the review pass)

These match the INDEX row. Reasons: `INDEX.md` (review pass) and `REVIEW-LOG.md`.

- Row: Lead intake fix on existing tools (new) (rank 13 of 41, service)
- Scores: S 3, D 3, B 4, R 4, T 3, F 4, M 2, K 3. Weighted 33.5 of 52.5 (64 of 100).
- Setup: $1,500-2,500. Monthly: optional $149 check-in.
- Changes: new row in the review pass.
