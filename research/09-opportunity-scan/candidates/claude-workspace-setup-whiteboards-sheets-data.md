# Candidate: Claude workspace setup (Whiteboards, Sheets, Data) for small teams

Source: Video 2 at 04:30-07:00. Anthropic post: https://claude.com/resources/articles/sheets-whiteboards-data (copy: `.../sources/video2-evidence/claude-whiteboards-sheets-data.md`). The host pays $7 per user per month for Excalidraw and expects Claude Whiteboards to replace it.
Date checked: 2026-11-19.
Category: setup-and-support retainer (small), or skip.

## What it is
- Claude Whiteboards (beta): a shared board where a team brainstorms with Claude; it can turn talk into a timeline with owners and dates.
- Claude Sheets (beta): spreadsheets with tabs, formulas, formatting, drop-downs, built and edited with Claude. Export to .xlsx or CSV. Partners: Airtable, Asana, monday.com, Smartsheet.
- Claude Data: Claude Dashboards, now generally available. Needs a data connector (warehouse or CRM). Certified metric definitions, live sharing, caching, tracked changes. Partners: Amplitude, Mixpanel, Omni, PostHog, Sigma, ThoughtSpot.
- Admin facts: on Team plans all three are on by default. On Enterprise, Whiteboards and Sheets are off by default, and Claude Data turns on by default on 2026-11-20. Setting: Organization settings > Artifacts.

## License and repo health
No repo. Hosted Anthropic features, tied to paid Claude plans (Team and Enterprise are named; I did not check per-seat prices).

## What it does for an SMB
A small team can plan, track and report inside Claude without a separate whiteboard, spreadsheet or BI tool. A solo operator has little use for the team features.

## How Zero Sum could sell it
Weak fit. Our target is solo operators (BRIEF line 58), who do not buy Team seats. A paid "Claude workspace setup" for 3-10 person teams is a different customer and a consulting job. If a client asks, a short setup-and-support session works. Our own use: we can use Sheets and Whiteboards for internal planning, but our rule is local files and EGO Lite pages, so I would not adopt them for core work.

## Price model (guesses)
- One-off setup session: $300 (1.5 hours at the $200 floor), no monthly fee.
- Monthly: none. Our cost: 1.5 founder hours; margin is thin.

## Rubric scores
| Score | Value | Reason and evidence |
|---|---|---|
| Sellability | 2 | Buyers need a Team plan first; the features are self-serve. |
| Demand | 2 | The host's own use is Excalidraw diagrams; no evidence of a service market (guess). |
| Build cost | 4 | A one-page guide and a template. |
| Run cost | 4 | Little. |
| Time to first $ | 2 | Needs a different customer from the BRIEF. |
| ZS fit | 1 | Not our product line or customer. |
| Moat | 1 | Anthropic's own docs cover it. |
| Risk | 3 | Beta features change monthly; low data risk if we never hold their data. |
Total 19 of 40.

## Quick test
None worth running. If a client asks, spend 30 minutes reading the post and the admin settings, and note it in the Care FAQ.

## Risks
- Beta features and renamed products (Dashboards became Claude Data in this post).
- Admin defaults differ by plan, and the Enterprise default changes on 2026-11-20.
- Pulls us away from the solo-operator focus.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Claude workspace setup (rank 32 of 41, skip)
- Scores: S 2, D 2, B 4, R 5, T 2, F 1, M 1, K 3. Weighted 25 of 52.5 (48 of 100).
- Setup: $300 session. Monthly: none. Our cost: 1.5 h.
- Changes: review: R 4->5 (one-off)
