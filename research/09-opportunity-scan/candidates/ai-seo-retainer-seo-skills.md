# Candidate: AI SEO retainer built on Illyism/seo-skills (the First Index pattern)

Source: Video 2 at 01:30-03:00. The host's friend "making half a million dollars doing SEO" is First Index (founder Josh Pigford; the captions misspell it "Pickford"). "Elias" in the captions is probably Ilias Ism, the author of seo-skills (my inference from the repo owner).
Date checked: 2026-11-19. Evidence: `.../sources/video2-evidence/` (`illyism-seo-skills-README.md`, `first-index-pigford-case-study.md`, `firstindex-site-2026-11-19.md`, `github-repo-health-2026-11-19.txt`).
Category: setup-and-support retainer or done-for-you service. Also an internal tool for our own site.

## What it is
- `Illyism/seo-skills`: 30 agent skills (SKILL.md, agentskills.io spec) for Claude Code, Cursor and Codex. Install: `npx skills add Illyism/seo-skills`. Skills include `seo-autopilot` (daily repo SEO with state in `seo/`), `dataforseo-serp`, title optimisation, GEO and AI-citation tracking, directory submissions, `diff-marketing` and copywriting. https://github.com/Illyism/seo-skills
- First Index (https://firstindex.com): done-for-you search and AI visibility. Public price now $2,000 per month, 3-month start, or $1,500 per month on a 12-month plan, plus a $1,000 one-off report. It claims a $25,000 per month agency-equivalent. Copy in `firstindex-site-2026-11-19.md`.

## License and repo health (gh API, 2026-11-19)
- 1,382 stars, created 2026-06-10, last push 2026-11-16, 2 open issues.
- GitHub shows license = none. The README badge says MIT, but there is no LICENSE file; issue #3 is open about it (per my earlier check). Without a licence file, reuse rights are unclear. Do not redistribute or resell the skills until the author adds one. Using them on our own machine for our own work is lower risk, but the gap is real.
- Several skills depend on paid data: Ahrefs, DataForSEO and LinkDR (README lines 79-107). Josh Pigford says he spends about $100 per week on DataForSEO for about 30 clients (case study line 37). DataForSEO is a metered vendor and is not on our OK list until Devin approves it.

## What it does for an SMB
Daily site health checks, page-2-to-page-1 pushes, title and schema fixes, AI-citation tracking, fresh content and changelog posts. For a solo operator it means a site that keeps getting small fixes without hiring an agency.

## How Zero Sum could sell it
As a monthly "site and AI visibility care" tier above the $99 Care plan. We would build our own skills on top of ZAB-6 tooling (`aeo.js`, `searchstack-aeo`, `aperture`, all MIT) and use seo-skills only as a reading reference until the licence is fixed. Pitch to the 80 featured and 30 target businesses in ZAB-50.

## Price model (guesses)
- Market anchors: First Index $2,000 per month for software companies; Josh's launch offer was $1,000 per month (case study line 35); the host says agencies run $10,000+ (transcript 02:30).
- Our solo-operator tier: $249 per month on top of Care (guess), or $349 with weekly AEO report. Setup $0 if on Launch Kit, else $500.
- Our cost: subscription tokens plus 1.5 founder hours per month per client at first. At the $200 floor that is $300, so the tier loses money until the run is automated to about 30 minutes. Without paid SERP data our cash cost is $0; with DataForSEO about $15-$20 per client per month (derived from Josh's $100 per week for 30 clients = about $14 per client per month).

## Rubric scores
| Score | Value | Reason and evidence |
|---|---|---|
| Sellability | 3 | "We keep your site and AI answers healthy" is clear, but results are slow; First Index asks for a 3-month start because "search and AI take time to catch up". |
| Demand | 4 | A real competitor with a public $2,000 plan and about 30 clients (self-reported, case study). Host: "way too many SEO clients out there". |
| Build cost | 3 | Needs our own skills, state, reporting and a safe publishing path. About 40-60 hours (guess). The repo saves research time but not the licence risk. |
| Run cost | 3 | Subscription tokens are free at the margin, but human review time is not. Paid SERP data adds about $15 per client per month. |
| Time to first $ | 2 | Four to eight weeks (guess) because it needs a built workflow and a client that accepts a 3-month start. |
| ZS fit | 4 | Reuses AEO baseline, site builds and agents. Solo-operator sites are small, so there is less to fix than a software company. |
| Moat | 2 | Open skills and many agencies; First Index sits at a higher price point. Our bundle with the Launch Kit is the only edge. |
| Risk | 3 | No LICENSE file on the key repo, paid data vendors, and "$570K ARR" is a self-reported ARR figure, not a 30-day figure, and its client price mix is not shown (case study lines 35-36, 88-90). |
Total 24 of 40.

## Quick test
1. Run `npx skills add Illyism/seo-skills --list` in a throwaway directory. Read only. Do not copy skill text into our product.
2. Point the free `aeo.js check` and our baseline at one real site we own and list five fixes. Time it. Target: 30 minutes of founder time.
3. Ask the repo issue #3 thread (read only) whether the author has added a LICENSE. Do not contact the author.

## Risks
- Licence gap (above).
- Paid data cost and vendor lock.
- Thin proof: the $570K ARR is self-reported. The case study says 30 clients at $1,000 would be $360,000 ARR, not $570,000, and the mix is not shown.
- SEO results lag, so churn is likely if we promise ranks.
- Hand-editing client sites needs per-client access and backups.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: AEO and SEO monthly retainer (merged) (rank 15 of 41, retainer)
- Scores: S 3, D 3, B 3, R 3, T 3, F 4, M 2, K 3. Weighted 31.5 of 52.5 (60 of 100).
- Setup: $0 with Launch Kit, else $500. Monthly: $249-349 solo; $500-1,500 established. Our cost: 1.5 h/mo now, target 30 min.
- Changes: merged; T 2/3->3; review: D 4->3
