# marketingskills (coreyhaines31/marketingskills)

Scan date 2026-11-19. Source: video 1 at 03:00 to 06:30. Author of this doc: part-one agent.

## What it is
A library of 53 markdown "skills" (prompt packs) for Claude Code, Codex, Cursor and any agent that reads the
Agent Skills spec. Each skill is a playbook for a marketing job: SEO audit, AI SEO, schema, programmatic SEO,
competitor comparison pages, copywriting, CRO, cold email, pricing, referrals, churn prevention, ads and more.
A foundation skill (`product-marketing`) stores product context that all others read first.
Source: https://github.com/coreyhaines31/marketingskills (README, `skills/`).

## Links
- Repo: https://github.com/coreyhaines31/marketingskills
- Site: https://marketing-skills.com
- Author's agency: Conversion Factory (linked in README). The README also sells a course, a newsletter and "Magister", an autonomous marketing agent.

## Licence and repo health (`gh api`, 2026-11-19)
| Item | Value |
|---|---|
| Licence | MIT (LICENSE, Copyright 2025 Corey Haines). Commercial use and reuse allowed. |
| Stars / forks | 61,343 / 8,946 |
| Created | 2026-01-15 |
| Last push | 2026-11-18; release v2.14.13 the same day |
| Open issues | 105 |
| Contributors | 30 |
| Format | Markdown plus validators and evals (`evals/`, `validate-skills.sh`) |
Health: very active, fast-moving, large community. Funded by partner listings (Converly, Ploy, AIsa, Omnia, Livestorm in `partners.json`); the README says partners never influence core skill advice, but the repo is also a lead funnel for the author.

## What it would do for an SMB
It lets an agent draft the marketing work a small business never gets to: comparison and "alternative" pages,
welcome and nurture emails, landing-page rewrites, a content plan, schema, directory listings. The output
quality depends on the context we give it; the hosts say it is "exceptionally good for some things" and
weak on programmatic SEO without connected data (05:00).

## How Zero Sum could sell it
**Internal tool that raises the quality and speed of services we already sell.** Not a product (it is free
and MIT). Three uses:
1. The "Launch Kit" ($1,500, BRIEF section 3) gets a marketing layer: competitor pages, welcome emails, directory submissions, schema, an AEO pass (`ai-seo`, `schema`, `competitors`, `directory-submissions`, `emails`).
2. A fixed-price add-on: "Compare pages pack" (5 to 10 competitor and "X alternative" pages for one client).
3. Feed our AEO reports: the `ai-seo` and `seo-audit` skills overlap our research folders `06-aeo-tools` and `08-ai-recommendations`; compare their checks to ours and fold in what we lack.
Note the overlap with skills we already use (`100m-leads`, `100m-offers`, `design-taste-frontend`). Install only the skills we do not already cover.

## Price model (guesses)
| | Value |
|---|---|
| Setup fee | $0 as a product. As an add-on: $600 to $1,200 for a "Compare pages pack" (5 to 10 pages, client context interview, publish) |
| Monthly fee | $250 for a "content engine" retainer (4 pages or emails a month, reviewed by a person) |
| Our cost | model tokens on subscription ($0 cash), about 2 to 4 human review hours per pack |
| Margin | high, but price pressure is steep: the skills are free and 8,946 forks exist |

## Rubric scores (1 to 5, higher is better)
| Criterion | Score | Reason and evidence |
|---|---|---|
| Sellability | 3 | Nobody buys "skills." They buy pages and emails. "Competitor pages that help you get cited by ChatGPT" is a one-line pitch, but the AI-citation result is unproven (ties to ZAB-6). |
| Demand | 4 | 61k stars. AEO/"AI SEO" interest is rising (Trends run by market agent: "AI SEO" last-52-week 41.9 vs about 0 five years ago, same scale). Brand-name "alternative" searches are near zero in that run, so demand is for the pages' effect, not the term. |
| Build cost | 5 | Install by pointing an agent at the repo URL. Under an hour; our work is context docs per client. |
| Run cost | 5 | $0 cash on our Claude lane. |
| Time to first $ | 4 | It can enter the Launch Kit and the current agency work this week; no new product to build. |
| ZS fit | 5 | Exactly our stack: agents, AEO, web builds, skills store (`~/projects/tools/zs-skills`). |
| Moat | 2 (was 1; test 2) | MIT, public, 8,946 forks: anyone can run the skills. The small edge the test showed is our method: a dated evidence packet, a cross-family claim ledger (GPT-6.1 Sol read 603 claims in 4 drafts) and the scoring harness. |
| Risk | 3 (was 4; test 2) | Test 2: 34 real content problems in 4 first drafts (85% of claims supported), 2 of 3 competitor sites unreadable, aeo.js false negative on `@graph`. Pages that name other firms carry accuracy risk. Earlier note: Low legal and support risk. Content risk: mass thin pages can hurt rankings (Google scaled-content spam policy, from memory); generic copy ("nothing generic," AGENTS.md); partner-influenced tool picks. Mitigate with human review and our own checks. |
| **Total** | **31 / 40** (unchanged: Moat +1, Risk -1) | Highest of my five, because it costs nothing and improves what we already sell. |

## Quick-test idea (free, no contact)
1. Read the `competitors`, `ai-seo`, `schema` and `seo-audit` skills; list what our 06-aeo-tools lacks.
2. In a scratch folder, give an agent the `product-marketing` skill and the Zero Sum site, then generate 3 competitor comparison pages for our own offer (against 3 real alternatives we choose).
3. Run our AEO checker (`npx aeo.js check` on a local build or the live page) on a draft page before and after; record the score and the time spent.
Done when: 3 draft pages exist, with time spent, review notes on what a person had to fix, and a check score. Publishing is a separate approved step.

## Risks
- Quality is only as good as the context and review; "30 minutes to a page" can hide an hour of fixes.
- Skills change often (v2.14.13 in 10 months); pin a version for client work.
- Duplicated effort: some skills overlap what we already built.
- Brand-sameness: output that follows one author's frameworks looks like everyone else's. Our own voice and "nothing generic" rules must override.

## Test 2 result (2026-11-19, local trial; full log in `tests/marketingskills-pages/RESULT.md`)
Path: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/tests/marketingskills-pages/RESULT.md`. Note: the task named this doc `marketingskills-pages.md`; no such file exists, so this one was updated.
- Done check met: 4 drafts (3 comparison pages vs EfficientScale, Evenbuilt, Elevate Operations; 1 jeweler FAQ page with FAQPage markup) with before and after scores. aeo.js 81 to 89 on every page (live control pages: 73 and 77). The rise is a JSON-LD split that works around an aeo.js `@graph` blind spot, not a quality gain.
- Time: context file 1 m 09 s; 4 drafts 2 m 20 s wall (parallel); review 23 min for all 4 (5.8 agent minutes a page; human estimate, a guess, 10 to 35 min a page). Under the 45 minute pass line.
- Accuracy: GPT-6.1 Sol checked 603 claims: 515 supported. About 34 real problems, including 3 invented or stretched claims (for example "does not sell a software product" and an "OpsElevate" name no source gave). After 2 fix rounds: 521 of 577 supported; the rest are mostly draft-date and URL lines.
- Evenbuilt and Elevate Operations sites could not be read (404 from a hosting platform; connection timeout), so those 2 pages rest on one unverified AI answer each. Do not publish until re-run.
- Build cost 5 and Run cost 5 confirmed ($0 cash; notional token value $2.78). Sellability stays 3: the draft is cheap, the evidence packet and claim check are the work, and AI-citation lift is still unmeasured.
- Verdict: use as an internal drafting tool and as a "Compare pages pack" add-on, only with a human-checked evidence packet and a claim ledger. Not a product.

## Review corrections (2026-11-19)

- **Test 2 is Partial, not Pass.** The drafts are useful, but 2 of 3 rival sites could not be read, so 2 comparison pages rest on unchecked AI descriptions. The +8 AEO score came from splitting JSON-LD for the checker, not from the skills. No run without the skills was done, and human review was not timed.
- **Pack price.** Test 2 estimates 60 to 90 minutes per rival for the evidence packet plus 20 to 35 minutes of review: 80 to 125 founder minutes, or $267 to $417 a page. Price the pack at $400 a page, or $1,200 for 3 pages.
- **Risk 3.** Comparison pages name real rivals. A wrong claim is a legal risk, so every claim needs a source we read.
- **Offer copy.** The drafts pitch the studio ladder ($5,000 workflow, a call). Launch Kit pages must use Launch Kit facts.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: Compare pages pack (built with marketingskills) (rank 3 of 41, service)
- Scores: S 3, D 3, B 5, R 4, T 4, F 5, M 2, K 3. Weighted 37 of 52.5 (70 of 100).
- Setup: $400 per page; $1,200 for 3 pages. Monthly: none. Our cost: 80-125 min per page (Test 2 estimate).
- Changes: D 4->3, R 5->4; review: now a service row; M 1->2, K 4->3 (Test 2); price raised
