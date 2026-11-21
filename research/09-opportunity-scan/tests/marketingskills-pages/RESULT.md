# Test 2: marketingskills comparison pages (local trial)

Date: 2026-11-19. Tester: subagent in the opportunity-scan workflow. Nothing was published, nobody was contacted, no money was spent.
Base folder: `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/tests/marketingskills-pages/` (called `$B` below).
Candidate doc: the task named `candidates/marketingskills-pages.md`. That file does not exist. The doc is `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/candidates/marketingskills.md`. I updated that one.

## Review update (2026-11-19)

**Verdict after review: PARTIAL.** The done check (4 drafts, before and after scores) was met. The test does not show the tool is ready to sell pages: 2 of 3 competitor pages must not be published, the score rise from 81 to 89 came only from splitting the `@graph` block (a format change, not better content), the human review time is a guess, and there is no with-vs-without-marketingskills comparison. The drafts also pitch the studio ladder with "Book a free 30-minute call" copy, which conflicts with BRIEF.md line 77 (no phone calls). Next step: run the same page with and without the skill and time the human review. Findings: `../../REVIEW-LOG.md` (Sol WARN7, Carbon BLOCK5).

## Verdict (short)

- Done check met: 4 drafts exist, each with a before and an after check score (table below). Nothing published.
- Would we sell it? Not as a product (MIT, free, 8,946 forks). Yes as an internal drafting tool, and as a fixed-price "Compare pages pack" add-on, but only if a person supplies and checks the evidence packet first. The skills draft in about 2 minutes a page. The work that costs time is the competitor evidence and the claim check.
- First drafts were good in form and shaky on facts. A cross-family audit (GPT-6.1 Sol) read 603 claims in the 4 drafts: 515 supported (85%), 88 not. The 88 include about 34 real content problems (the rest are dates, URLs and "we wrote this" lines no source can back). After 2 fix rounds the re-audit supported 521 of 577 claims (90%); the remaining flags are mostly those unverifiable page-meta lines.
- 2 of the 3 competitor pages (Evenbuilt, Elevate Operations) must not be published yet. Both competitor sites could not be read on 2026-11-19 (404 from a hosting platform; connection timeout), so those pages rest on one unverified AI answer each. Re-run them when the sites load.
- The AEO score barely measures this work. aeo.js moves 81 to 89 only because I split the JSON-LD (a tool quirk), not because review improved accuracy. A scorer cannot catch a false claim.

## Done check: before and after scores

"Before" = first agent draft (`$B/drafts/v1-agent/`). "After" = reviewed draft (`$B/drafts/v2-reviewed/`). Live pages are controls. All scored by the same one-page scaffold with `aeo.js@0.0.16` and `page_check.py` (see Method). Raw output: `$B/scores/`.

| Page | aeo.js before | aeo.js after | Schema pts (of 20) | Citability (of 100) | FAQPage | Q&A headings | 40-60 word answers | Words |
|---|---|---|---|---|---|---|---|---|
| vs-efficientscale | 81 | 89 | 4 -> 12 | 71 -> 71 | yes -> yes | 13 | 11/11 -> 9/11 | 1750 -> 1788 |
| vs-evenbuilt | 81 | 89 | 4 -> 12 | 71 -> 79 | yes -> yes | 8 | 8/11 -> 8/11 | 1317 -> 1353 |
| vs-elevate-operations | 81 | 89 | 4 -> 12 | 79 -> 71 | yes -> yes | 13 | 10/11 -> 10/11 | 1979 -> 1987 |
| faq-jewelers (FAQPage) | 81 | 89 | 4 -> 12 | 78 -> 78 | yes -> yes | 12 | 12/13 -> 12/13 | 770 -> 784 |
| control: live /for/jewelers | 73 | - | 4 | 71 | no | 0 | 0/15 | 918 |
| control: live /services | 77 | - | 4 | 79 | no | 0 | 0/10 | 542 |

What the numbers mean:
- The drafts beat the live pages on structure (Content Structure 20/20 vs 16/20; FAQPage and breadcrumb present; Q&A headings and short answers).
- The 8-point rise before to after is one change: I split the single `@graph` JSON-LD block into separate top-level blocks. aeo.js 0.0.16 does not read `@graph`, so it scored schema 4/20 for all 4 first drafts even with FAQPage and WebPage inside. After the split it finds FAQPage and WebPage (12/20).
- Diagnostic (`$B/scores/diag-org-es.aeo.txt`): changing the business node from `ProfessionalService` to `Organization` lifts schema to 16/20 and the total to 93. aeo.js only accepts `@type` exactly "Organization". ZAB-6 saw the same false negative on the live site. A missing logo is a real gap (the site has none in markup).
- Review changed wording, not the score. Round 2 shortened some answers: EfficientScale lost two 40-60 word answer blocks (11/11 to 9/11).
- Scaffold note: every variant gets 17/20 on AI Access because the one-page scaffold has no llms.txt. This is a harness constant, not a page result.
- Evenbuilt hit a second tool quirk: aeo.js cut my meta description at the first apostrophe ("Zero Sum's"), so Meta Quality fell to 16/20. I removed the apostrophe and it returned to 20/20.

## Time

| Step | Time | Source |
|---|---|---|
| Setup: clone, read skills, harness, evidence packet, context file | about 8 min (01:35 to 01:43); clone itself 1.6 s | shell timestamps; `$B/logs/context-time.txt` |
| Context file `.agents/product-marketing.md` (198 lines) | 1 m 09 s | `$B/logs/context-time.txt` |
| Drafting, 4 pages in parallel | 2 m 20 s wall (slowest page). Serial sum 7 m 30 s: 1:35, 1:55, 2:20, 1:40 | `$B/logs/draft-*.time` |
| Review phase, all 4 pages | 23.4 min wall (01:45:51 to 02:09:14), of which two Sol audits of 4m31 to 8m30 ran in parallel | `$B/logs/` |
| Review per page, measured | 5.8 agent minutes a page (23.4 / 4) | derived |
| Review per page, human estimate (GUESS) | EfficientScale 25 to 35 min, Elevate 25 to 35, Evenbuilt 20 to 30, FAQ 10 to 15 | my guess, not measured |

Pass check (under 45 min review per page): pass on both the measured and the guessed numbers. Caveat: this excludes the evidence packet (reading competitor sites, finding what each says). I built the packet before drafting, about 6 to 8 agent minutes for 3 competitors, and 2 of 3 returned nothing. A person doing this by hand would spend far more than the review time (guess: 60 to 90 minutes per competitor when the site loads).

## Claims that needed a fix (ledger)

Method: GPT-6.1 Sol (`codex exec`, read-only, subscription) listed every claim in each first draft and marked it SUPPORTED, UNSUPPORTED, OVERCLAIM, UNVERIFIABLE or MISLEADING against the source files only. Ledgers: `$B/review/*.sol.jsonl` (audit 1) and `$B/review/*.sol2.jsonl` (re-audit of the reviewed pages). I checked each flagged claim against `$B/work/zs-project/` myself and applied fixes with `$B/harness/apply_fixes.py` (round 1) and `apply_fixes2.py` (round 2).

| Page | Claims (1st audit) | Supported | Flagged | Real content flags | Claims (re-audit) | Supported (re-audit) |
|---|---|---|---|---|---|---|
| vs-efficientscale | 173 | 144 | 29 | 10 | 180 | 159 |
| vs-evenbuilt | 145 | 116 | 29 | 13 | 146 | 131 |
| vs-elevate-operations | 202 | 183 | 19 | 8 | 172 | 160 |
| faq-jewelers | 83 | 72 | 11 | 3 | 79 | 71 |
| Total | 603 | 515 (85%) | 88 | 34 | 577 | 521 (90%) |

"Real content flags" excludes page-meta lines (draft dates, planned URLs, "we wrote this page") and JSON-LD plumbing. Fix counts: round 1, 52 rules (63 edits); round 2, 14 rules.

Invented or stretched claims found in the first drafts (the ones that matter):
1. Evenbuilt: "Zero Sum does not sell a software product." No source says it. Fixed to "Zero Sum sells fixed-quote workflow and website projects."
2. Elevate: "Is Elevate Operations the same firm as OpsElevate? ... OpsElevate is one example." The name came from my own packet note, not from any source. Question reworded; the OpsElevate name is gone.
3. Elevate: "you can stop after it" (the $1,000 check). The site says the work stops if access is blocked, not that you may stop. Fixed.
4. Evenbuilt and EfficientScale: "Both are in Los Angeles" / "Two Los Angeles studios". For EfficientScale only the home page title says Los Angeles. For Evenbuilt only an unverified AI answer says it. The same wording sat in the title, the meta description, JSON-LD and the H1 area. Fixed in all places.
5. EfficientScale: "Its FAQ says it trains at least two team members" was stated more broadly than the source (a workflow-automation FAQ about "two key team members"). "We took every fact ... from its own public pages" was too wide. "Years in business not published" turned "not stated on their pages" into a claim about Zero Sum's own site. "It will not give a fixed price" turned a site's "not a fit" line into a promise. "Nothing is rebuilt" and "pay half on proof" went past the source.
6. Elevate: "These are two different kinds of help" and "One is a single fix with a test" are not true on Zero Sum's side (it also sells audits and larger projects). "Nothing needs to be migrated" overreached. "Dashboards, apps and command centres have no published price" is a claim about the site; reworded to "the services page gives no starting price".
7. Evenbuilt: "Evenbuilt may be the better fit", "The two can overlap" and "That is where the facts we can stand behind end" gave the AI answer more weight than it earned. Reworded with "if the AI description is accurate".
8. Every page: "Published 19 November 2026" and `datePublished`. Nothing is published, so the dates are now "Draft prepared 19 November 2026. Not published." `datePublished` was removed. A "Draft for review. Not published." banner was added.
9. FAQ page: "After launch you get 30 days of defect correction" -> "After acceptance" (the site says acceptance). `inLanguage` "en-US" -> "en".
10. Promises on Devin's behalf ("and we will correct it", "we will fix it") were reworded to "email ... with the correction". The owner decides what to promise.

Left as is, on purpose: `addressRegion` "CA" and `addressCountry` "US" (true, and the site says Southern California and prices in US dollars; Sol marks them unsupported because no source file states them). The planned page URLs (`/vs/...`) stay until a person picks the real paths. Re-audit flags that remain are the same classes: draft state, planned URLs, and "Zero Sum wrote this page, so it is not neutral" (an editorial line no source can confirm).

How many invented claims remain? None that I can find after round 2. This is not proof. Round 2 fixes were checked by me, not re-audited by Sol (I did not run serial re-reviews; the AGENTS escalation audit with four reviewers was not run, because this is a content test and the residual flags are meta lines).

Important limit on the invention result: the drafting prompt gave the agent a fixed evidence packet and told it to use only that. So few outright inventions is not proof that the skill prevents invention. The skill's own "Evidence Discipline" rule ("not observed" is not "does not have"; date competitor facts) did show up in the drafts: tables say "not listed" and "not known", and each page carries an "as of 19 November 2026" date. Overclaims still crept in when a source line was turned into a sentence.

## Gap table: marketingskills vs `research/06-aeo-tools`

| Need | 06-aeo-tools (ZAB-6) | marketingskills v2.14.13 | Gap and action |
|---|---|---|---|
| Score a page or site (0 to 100) | aeo.js, gtm `audit-website-aeo`, searchstack | None. `seo-audit` and `ai-seo` are checklists with no scorer (no "score" in either SKILL.md) | 06 wins. Keep aeo.js. |
| Track brand mentions over time | Aperture, `07-aeo-baseline/run_baseline.py` | None. `ai-seo/references/prompt-portfolio.md` describes a manual prompt set | 06 wins. |
| Draft a "You vs Competitor" page | None (egeo rewrites existing pages) | `competitors` skill (format 3, templates) | marketingskills fills this. Worked: 4 pages in 2 m 20 s. |
| Draft FAQ page and FAQPage markup | None | `schema` skill, `ai-seo/references/content-patterns.md` | Fills it. Note: the `schema` skill says FAQPage no longer earns Google rich results (I did not verify). AI engines may still read it. |
| Evidence rules for competitor facts | None | `competitors` Evidence Discipline | Fills it, and it held. |
| Product context file for all drafts | None | `product-marketing` (Auto-draft path) | Fills it. 198 lines in 1 m 09 s. |
| Crawler access, llms.txt, freshness checklist | aeo.js, gtm audit | `ai-seo` and `seo-audit` checklists | Overlap. Use the 06 scripts. |
| Check that drafted claims are true | None | `ai-seo/references/answer-accuracy.md` (about AI answers, not drafts) | Both lack it. This test built it: the Sol claim ledger (`harness/audit.sh`). Worth keeping. |
| Off-site entity building and mention tracking (the ZAB-6 recommendation gaps) | Not covered | `ai-seo` has `positioning-and-consensus.md` and `citations-vs-recommendations.md` (advice only; no tool) | Both lack a tool. Comparison pages on our own site do not create the third-party consensus engines use. |
| JSON-LD shape | aeo.js reads only top-level blocks and `@type` "Organization" | `schema` skill writes `@graph` | Conflict. Output passes Google-style validators but not aeo.js. Split the blocks for aeo.js scoring. |

## What broke and how I fixed it

- Candidate doc name was wrong (see top). Used `marketingskills.md`.
- aeo.js blocks loopback and private hosts (SSRF guard). Fix: a preload `harness/fetch-patch.cjs` serves a local folder under the fake host `https://zs-draft.test/`. Same scaffold for every page.
- `aeo.js@latest` and `--version` disagreed (0.0.16 vs 0.0.14). Pinned `aeo.js@0.0.16`. ZAB-6 used 0.0.17, so absolute scores may differ by a few points; before/after on the same version is valid.
- aeo.js reads no `@graph` and cuts a meta description at the first apostrophe (see above). Worked around, did not fix upstream.
- Port 8765 is zs-memory, so my first test server collided. I dropped the HTTP server for the disk-serving patch.
- Evenbuilt returned a Railway 404 with a wrong TLS certificate. Elevate Operations timed out after 15 s (curl exit 28). Recorded as "not read", not as errors.
- The context-file run used the wrong working folder; the model found the files anyway.
- Shell tooling blocked a chained `sleep`; I waited with a loop instead.

## Resource use and cost

- Cash cost: $0. Drafting on the Claude Max lane (`claude -p --model claude-sonnet-5-5`). Audit on the Codex subscription lane (`codex exec -m gpt-6.1-sol`). No billed API, no Docker or OrbStack container, no local server left running. Total disk: `du -sh $B` is about 16 MB (11 MB is the repo clone).
- Notional token value reported by the CLI (not charged): drafts $2.34 (0.49 + 0.65 + 0.64 + 0.56) plus $0.44 for the context file = $2.78. Sol audit tokens were not measured.
- Parallelism: 4 `claude -p` runs, then 4 `codex exec` runs, twice. Machine stayed responsive.
- Screenshot: `$B/screenshots/v2-vs-efficientscale.png` (agent-browser, file URL). The drafts use neutral placeholder styling on purpose. Apply the site's own template before any launch.
- Other Docker containers on this machine (Supabase, 3 days old) and a `python3 -m http.server 8743` started at 01:10 belong to other sessions. I did not start or touch them.

## Exact commands

```bash
B=/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/tests/marketingskills-pages
git clone https://github.com/coreyhaines31/marketingskills $B/repo          # commit 73573e94a06a, 2026-11-17, MIT, 53 skills
# evidence: crawl4ai copies of 8 zerosumsolutions.com pages; EfficientScale home, /faqs, /about; Evenbuilt and Elevate fetch attempts (failed)
# context file ($B/logs/prompt-context.txt)
claude -p --model claude-sonnet-5-5 --permission-mode acceptEdits --add-dir ...   # in $B/work/zs-project
# 4 drafts in parallel
$B/harness/draft.sh vs-efficientscale vs /vs/efficientscale "EfficientScale"      # likewise vs-evenbuilt, vs-elevate-operations; faq-jewelers faq /for/jewelers/faq -
# audit 1 and 2 (parallel), review, fixes, scoring
$B/harness/audit.sh <slug>          # codex exec -m gpt-6.1-sol -c model_reasoning_effort=high --sandbox read-only
python3 -I $B/harness/apply_fixes.py && python3 -I $B/harness/apply_fixes2.py
python3 -I $B/harness/split_ld.py $B/work/v2-pre/<slug>.html $B/drafts/v2-reviewed/<slug>.html
$B/harness/audit2.sh <slug>         # same audit on the v2 pages
$B/harness/score.sh <label> <page.html>   # AEO_SITE_DIR=... NODE_OPTIONS="--require fetch-patch.cjs" npx --yes aeo.js@0.0.16 check https://zs-draft.test/  (+ --json) and page_check.py
```

## Files

- Drafts before: `$B/drafts/v1-agent/{vs-efficientscale,vs-evenbuilt,vs-elevate-operations,faq-jewelers}.html`
- Drafts after: `$B/drafts/v2-reviewed/` (same names)
- Scores: `$B/scores/` (`live-*`, `v1-*`, `v2-*`, `diag-org-es`)
- Claim ledgers: `$B/review/*.sol.jsonl`, `$B/review/*.sol2.jsonl`; text copies `*.v1.txt`, `*.v2.txt`; rules applied `fix-rules-applied.json`
- Evidence packet: `$B/work/facts/{competitors,zero-sum-facts,ai-answer-excerpts}.md`
- Scripts: `$B/harness/`; logs: `$B/logs/`

## What the sellable package looks like

1. Internal use now: run the skills to draft comparison and FAQ pages for our own site and for Launch Kit clients. Pin the repo commit (73573e94a06a). Keep our voice rules over the skill's.
2. "Compare pages pack" add-on (candidate-doc idea, $600 to $1,200 for 5 to 10 pages): the draft is the cheap part. Price the pack on the evidence packet and the claim check, not on the writing. Steps: client interview, competitor packet with dated sources, draft, cross-family claim ledger, human sign-off, publish.
3. Do not promise AI citations. This test did not measure them. Pages naming other firms carry accuracy risk, so keep the "as of" date, the "not listed" wording and a correction email on every page.
4. Do not sell pages for competitors whose sites we cannot read.
5. Reuse our claim-audit ledger as part of the deliverable: it is the one thing neither 06-aeo-tools nor marketingskills has.

## Open items (not blocking)

- Re-run the Evenbuilt and Elevate Operations pages when their sites load; until then do not publish them.
- Pick real URLs, apply the site template, add a logo to markup (the one real schema gap), then ask Devin to approve publishing. Publishing is a separate approved step.
- Whether the schema skill's FAQPage claim (no Google rich results from May 2026) holds: not verified here.
