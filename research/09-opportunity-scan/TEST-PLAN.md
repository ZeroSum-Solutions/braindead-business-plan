# Test plan: top 3 to trial locally now

**Status (2026-11-19, after the tests and the review pass):**

| Test | Verdict | Result file |
|---|---|---|
| 1. AEO audit | Pass on the agent part; full delivery not yet timed. Metric rewritten after review (0 false positives on 12 fixture rows and 6 new hard cases) | `tests/aeo-audit/RESULT.md` |
| 2. marketingskills pages | Partial: a useful drafting aid; not proven as a paid pack | `tests/marketingskills-pages/RESULT.md` |
| 3. Chatwoot front desk | Pass as a local single-turn smoke test; not proof of a managed service | `tests/chatwoot-front-desk/RESULT.md` |

Ranks in the table below are the ranks before the review pass. Current ranks are in `INDEX.md`.

Date: 2026-11-19. Phase 3 of the plan. Each test is free, runs on this Mac (Docker 29.8.2 and OrbStack are installed, checked 2026-11-19), contacts no one, and should take under about 2 hours.
Write all test output under `/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/tests/<test-slug>/`. Do not edit git in `/Users/zero-suminc./projects/zs-agent-business`. Copy any script you need to change into the test folder first.

## How I picked the three

I took the highest-ranked rows in `INDEX.md` that a local test can actually prove or disprove today:

| Rank | Candidate | Tested now? | Why |
|---|---|---|---|
| 1 | AEO audit "Find the leaks" | **Yes, test 1** | Top score. Tools exist. Local and read-only. |
| 2 | Growth ladder | No | It is a business model. Tests 1 and 2 test its first two steps. |
| 3 | marketingskills | **Yes, test 2** | Free, MIT, and makes the Launch Kit better at once. |
| 4 | ChatGPT Business Hub listing | No | The claim needs Persona ID from Devin. It is a human step (see below). |
| 5 | Records cleanup | No | Needs a real client export. Invented data would prove little. |
| 6 | Micro-store tier | Reserve | Testable locally, but it is a template build rather than a market question. |
| 15 | Chatwoot AI front desk | **Yes, test 3** | Highest-ranked Docker install. It tests the inbox and agent pattern behind Bigger Idea 3, and the plan asks for one real local install. Formbricks (14) is the reserve if Chatwoot fails to start in 30 minutes. |

Common rules for all three: no sends, no publishing, no sign-ups, no new vendors, models only on the subscription lanes (`claude -p`, `codex exec`, `agy`). Log the start and end time of each step. Every result goes in a `RESULT.md` in the test folder with the commands run and their output.

## Test 1: AEO audit as a client deliverable

**Question:** can we produce a credible one-page "Find the leaks" audit in under 2 hours of agent plus review time, without the known ZAB-6 metric faults?

**Steps:**
1. Copy `research/07-aeo-baseline/run_baseline.py`, `check_site.py` and `prompts.json` into `tests/aeo-audit/`.
2. Fix the known fault in the copy: mentions match by substring, so a domain in the prompt counts as a citation (`research/06-aeo-tools/README.md`, line 45). Match the business name or domain only in the answer text, exclude echoes of the prompt, and add brand aliases.
3. Pick 3 sites: zerosumsolutions.com, plus 2 targets from `research/08-ai-recommendations/data/targets_ranked.csv` (public sites, read-only GETs, the same access ZAB-50 already used). Use 12 buyer questions per site on 2 engines (ChatGPT lane and Claude lane).
4. Run `check_site.py` and the 12 prompts per site. Write a one-page report per site: who the engines name instead, 5 fixes ranked by effort, the snapshot date, and the line "AI answers change run to run; this is a sample, not a ranking".
5. Time each audit from start to finished page, and log the review minutes separately.

**Done when:**
- 3 reports exist in `tests/aeo-audit/reports/`, each one page, each with 5 fixes that point to evidence (a URL, a check result or an answer excerpt).
- The patched metric gives 0 false positives on the ZAB-6 case that was a false positive (the prompt that contained the domain).
- `RESULT.md` shows the time per audit. Pass: 90 minutes or less of agent time and 30 minutes or less of review per site.
- Nothing was sent to the two target businesses.

**What it decides:** if it passes, the agent part of the $500 audit is cheap. It does not prove the margin: the Google Business Profile check, the test inquiry, the walkthrough and the 90-day re-run are outside this test, so a full delivery must be timed before the price is final (review fix). Idea 1 can then go to Devin for an outreach decision. If it fails on time, automate the report before selling. If it fails on false positives, fix the metric in the repo (a ZAB ticket) before any client sees numbers.

## Test 2: marketingskills for Launch Kit pages

**Question:** does marketingskills (MIT, free on our Claude lane) make page drafts that a person can ship with little editing, and does it improve our AEO check scores?

**Steps:**
1. Clone `coreyhaines31/marketingskills` into `tests/marketingskills-pages/repo/` (outside any of our repos). Record the licence and last commit with `gh`.
2. Read the `competitors`, `ai-seo`, `schema` and `seo-audit` skills. List what `research/06-aeo-tools` lacks, as a table.
3. Give a Claude agent (subscription lane) the `product-marketing` and `competitors` skills, plus the Zero Sum site. Draft 3 comparison pages for our own offer against 3 real alternatives we choose (for example the competitors ZAB-6 found named instead of us: EfficientScale, Evenbuilt, Elevate Operations).
4. Draft 1 FAQ page with FAQPage markup for a `/for/*` page, using the ZAB-50 finding (niche, place and price stated clearly).
5. Run `npx aeo.js check` (or `check_site.py`) on a local HTML build of each draft, then compare with the current live page.
6. A person (or a Claude review pass, marked as such) edits the drafts to "shippable" and logs the edits.

**Done when:**
- 4 drafts exist in `tests/marketingskills-pages/drafts/`, with check scores before and after.
- `RESULT.md` has the time to draft, the review minutes, a list of every factual claim that needed a fix, and the gap table from step 2.
- Pass: under 45 minutes of review per page, and no invented claims left in the final draft.
- Nothing published (publishing is a person's call under BRIEF section 6).

**What it decides:** pass means the "Compare pages pack" ($600 to $1,200) and the Launch Kit marketing layer are cheap to deliver, and we fold the skills into zs-skills. Fail on invented claims means we keep it as a reading reference only.

## Test 3: Chatwoot AI front desk, local

**Question:** how long does a self-hosted inbox with an agent reply take to stand up, what does it cost to run, and what does the free edition lack?

**Steps:**
1. Use the official Chatwoot Docker Compose file. Start it in OrbStack in `tests/chatwoot-front-desk/`. Time clone-to-first-login.
2. Create a web-widget inbox. Put the widget on a local test page for an invented business (for example, a ceramics studio with a 15-question FAQ). Use no real customer data.
3. Write a minimal agent bot: a small script that takes Chatwoot's webhook, asks a subscription model lane for a reply using only the FAQ, and posts it back through the API. It hands off to a human when it is not sure or when the visitor types "person".
4. Send 20 test messages from a second browser: 15 the FAQ answers, 5 it does not (price for a custom job, a complaint, a booking request, an off-topic question, a request for a human).
5. Record `docker stats` at idle, setup time, reply latency, correct answers, and correct hand-offs. List what Community Edition lacks (branding, roles, SLA, Captain AI) by checking the running app against the pricing page.
6. Stop and remove the containers and volumes when done (`docker compose down -v`, in the test folder only).

**Done when:**
- The widget gets an agent reply in under 10 seconds for the 15 FAQ questions.
- At least 14 of 15 answers are correct and at least 4 of 5 out-of-scope messages are handed to a human with no invented answer.
- `RESULT.md` logs setup time, idle RAM, reply latency, the 20 results, and the missing-feature list.
- Pass on time: running in 60 minutes or less from clone. If it does not start in 30 minutes, switch to Formbricks (reserve test in `candidates/formbricks.md`) and say so.
- Containers are removed at the end.

**What it decides:** if the agent pattern works, it becomes the model for the zs-business inbox in Bigger Idea 3 (do not sell Chatwoot itself). If setup or upkeep is heavy, that confirms the $149 to $249 monthly fee does not cover a self-hosted stack, and the front office should run on zs-business.

## Human steps found (for Devin, batch with other asks)

- Claim the Zero Sum profile in ChatGPT Business Hub. It needs Devin's ID through Persona. Time each step so we can write the client checklist (`candidates/chatgpt-business-listing-service.md`, quick test).
- Approve or reject outreach for the AEO audit to warm contacts (ZAB-32) after test 1. No one is contacted before that.
- (Removed in the review pass: ZAB-6 already ran Perplexity free in the web UI, so there is nothing to buy.)
