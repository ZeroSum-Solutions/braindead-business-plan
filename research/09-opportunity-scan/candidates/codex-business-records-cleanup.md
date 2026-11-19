# Clean the business records (one approved set of facts)

Slug: codex-business-records-cleanup. Source: Codex history mining, 2026-11-19. Total score: 29/40.

## What it is

A fixed-scope data cleanup: reconcile product, service and contact exports into one approved fact set with a field dictionary, a proposed-change file and an exception list. Offer 2 in the Codex note. It applies the 'niche data refinery' idea to the client's own records, not scraped competitor data.

Origin: Codex thread 01a14a25 (2026-10-17). Related real work: Shopify, Lightspeed and GA4 reconciliation plan (name only, 01a08dbe, 2026-09-11) and Broken English jewelry tools and transfers audits (01a1d3a8, 01a1e316, 2026-11-13 to 11-16).

## Links

- Codex offers note (offer 2): /Users/zero-suminc./Inbox/notes/_unassigned/2026-10/2026-10-17-cloudflare-local-business-offers.md
- Docling (PDF and doc parsing): https://github.com/docling-project/docling

## Licence and repo health (gh read-only, 2026-11-19)

- docling-project/docling: MIT, 70,779 stars, push 2026-11-19 (gh, 2026-11-19). Optional, for PDFs.

## What it does for an SMB

One clean list of products, packages, prices and contacts that staff and tools can trust, with duplicates fixed, opt-outs kept and uncertain fields sent to a named person.

## How Zero Sum could sell it

- Done-for-you project (setup fee). Small monthly corrections can sit inside Run.
- Internal tool: the same scripts help every Audit-Fix-Run client.

## Price model

- Setup: Fitness studio $750-$1,500 (10 services, 500 contacts). Jeweler $1,250-$2,500 (100 products, 500 contacts). Codex estimates.
- Monthly: Optional $100-$300 for correction batches (my guess).
- Our cost: 3-8 hours of agent and human review per client (guess). No metered cost if run on exports locally. Take a backup first.

Prices marked guess are mine, not sourced. Prices tied to a file are quoted from it.

## Rubric (1-5, higher is better; low cost and low risk score high)

| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 4 | A jeweler's stated data need gives this the clearest opening (note, rankings). |
| Demand | 4 | Messy exports are common; the note says the jeweler named it. |
| Build cost | 4 | Scripts plus a review file; no new software. |
| Run cost | 4 | Local compute. |
| Time to first $ | 4 | Rank 1 speed for the jeweler in the note. |
| ZS fit | 4 | Feeds Business OS 'Customers' and 'Site' and ZS Business CRM work. |
| Moat | 2 | Anyone can clean data; the field dictionary and approval trail are the product. |
| Risk | 3 | Personal data, opt-outs, health notes must stay out of the marketing set. Name a client data owner first. |
| **Total** | **29/40** | |

## Quick test

Take one real export of 100 rows, produce the proposed-change file and the exception list, and have the owner approve 20 changes.

## Risks

- Cleanup can expose disagreements nobody will resolve.
- Do not charge for a full migration when a small correction batch is enough.
- Never infer stone, treatment or provenance from photos or titles.

## Combines with AEO, agents, video

AEO: cleaned facts are the source of truth that AEO fixes and product feeds draw from. Agents: a records agent can draft the change file; humans approve. Video: none.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Business records cleanup (rank 5 of 41, service)
- Scores: S 3, D 3, B 4, R 4, T 4, F 4, M 2, K 3. Weighted 35 of 52.5 (67 of 100).
- Setup: $750-2,500. Monthly: optional $100-300. Our cost: 3-8 h per client; $0 cash.
- Changes: S 4->3, D 4->3
