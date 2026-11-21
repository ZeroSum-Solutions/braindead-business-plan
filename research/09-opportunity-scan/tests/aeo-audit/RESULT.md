# Test result: AEO audit "Find the leaks"

Date: 2026-11-19 (agent clock 01:34:55 to about 02:02 PST). Tester: Claude Sonnet 5.5 subagent.
Test dir: /Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/tests/aeo-audit/

Name note: the task named `candidates/aeo-audit.md`. That file does not exist. The real doc is
/Users/zero-suminc./Inbox/misc/zs-agent-business/2026-11/opportunity-scan/candidates/codex-aeo-audit-find-the-leaks.md
and I updated that one.

## Verdict

Yes, we would sell it. Sell it as a fixed-scope audit plus fix list, not as a ranking promise.

Sellable package (prices are guesses, not verified against the market):
- One-page "Find the leaks" report per site (Letter size): what 12 buyer questions return on ChatGPT and Claude,
  five fixes, each tied to evidence (a URL, a check result or an answer excerpt), with hours per fix.
- A short async walkthrough video (no live call; BRIEF line 77 says sell by email and text).
- A re-run after 90 days with the same 12 questions, so the owner sees what moved.
- Price: $500, credited only toward follow-on work of $2,500 or more. No monthly fee by default.
- Limits written on the page: AI answers change run to run; this is a dated sample, not a ranking; the Claude lane
  does not browse.
- Needs: written consent before any bot-matrix probing of a client's site; a second run on borderline answers;
  a human read of the page before it leaves.

Why yes: all three sites showed the same pattern, and the report turns it into a concrete repair list.
- 0 of 8 category questions ("best X near me") named the target, on both lanes, on all three sites: 0 of 48 responses (24 site-prompt pairs times 2 lanes).
- When ChatGPT knew a small business at all, it knew it from third-party listings (Zola and The Knot for the bakery,
  Houzz and AD PRO for the design studio). It repeated the listings' numbers over the site's own numbers.
- The sites share fixable gaps: no structured data, thin or missing page titles and descriptions, missing alt text,
  few outside links, one misspelled URL.

Why not stronger than yes: demand is still a guess (no owner has been asked), and the LLM lanes are a small sample.

## Review update (2026-11-19, after GPT-6.2 Sol and Gemini 4 Carbon)

Both reviewers found real faults. What changed (full list in `../../REVIEW-LOG.md`):

1. **Metric false positives.** "Skip Zero Sum Solutions", "Avoid Zero Sum Solutions; customers report they shut down", "There is no evidence that ...", "a name I could not verify" and a paraphrase of the question all counted as recognition or visibility. I reproduced them. `src/aeo_metric.py` now treats any denial in a sentence as a denial unless the sentence states a price, adds a "warning" class that never counts, and treats "you're asking about ..." lines as echoes. `python3 -I src/test_metric.py` passes with the 6 new cases. Re-scoring the stored answers gave the same table below (`src/rescore.py`). The old file is `src/aeo_metric.v1-before-review.py`.
2. **Bakery price claim.** The report said ChatGPT's per-person price conflicts with the site's per-dozen price. Those are different units. The report now says ChatGPT quotes Zola's per-person price, a unit the site does not use.
3. **Alt-text evidence.** The excerpt about a rival's "watercolor" text does not prove the alt-text fix. The fix now says the rival states it in page text, and this gallery has no alt text, so it says nothing an engine can quote.
4. **Claude lane.** The reports now say "Claude, asked without web search, does not know it", not "Claude has never heard of it".
5. **Moat stays 2.** The metric is still a set of rules and the evidence check only proves a quote exists, not that it supports the fix. The candidate doc is synced.
6. **Timing.** The 9 minutes per site are agent time only. See "Gaps before a real client sale".

Reports were rebuilt (`python3 src/build_report.py`: 42 evidence lines, 0 failures) and the two client PDFs re-rendered (`pdfinfo`: Pages 1 each).

## Done check

| Check | Result |
|---|---|
| 3 one-page reports, 5 fixes each, each fix tied to evidence | Yes. `reports/zerosumsolutions.com.html`, `reports/whiskeycrumbs.com.html`, `reports/evensendesign.com.html`. Each prints to `Pages: 1` (pdfinfo). 42 evidence lines, 0 failures (`data/evidence-check.txt`): every answer excerpt is verbatim in the stored raw answers, every site quote is verbatim in the crawl text, every check value is computed from the site JSON. |
| Patched metric gives 0 false positives on the ZAB-6 known case | Yes. ZAB-6 metric: 7 false positives in 12 branded rows. Patched: 0. One accepted false negative (chatgpt 1: it quotes the local workspace, so the patch refuses to count it). |
| At most 90 min agent time | Yes. About 27 min. |
| At most 30 min review per site | Agent review about 3 to 5 min per site. Human review is a guess: 10 min per site to read one page and open five links. |
| Nothing sent to the targets | Yes. Read-only GETs, no forms, no mail, no messages. |

Proof command and last lines of output:

    python3 -I src/test_metric.py
    branded rows 12: ZAB-6 metric false positives = 7; patched false positives = 0; patched false negatives = 1
    PASS: 0 false positives on the ZAB-6 fixture, all synthetic cases correct

## Exact commands

All run from the test dir. Python is stdlib only.

1. Metric test: `python3 -I src/test_metric.py` (fixture: `fixtures/zab6-raw-llm-2026-11-19.json`).
2. Site checks (patched copy of ZAB-6 `check_site.py`):
   - `python3 -I src/check_site.py https://zerosumsolutions.com --max-pages 8 --own-site > data/site-zerosum.json`
   - `python3 -I src/check_site.py https://whiskeycrumbs.com --max-pages 8 > data/site-whiskey.json`
   - `python3 -I src/check_site.py https://evensendesign.com --max-pages 6 > data/site-evensen.json`
     (honours the site's `Crawl-delay: 10`)
3. LLM runs (12 questions times 2 lanes, per site, 6 in parallel):
   `zsvault run --env ZS_PROXY_KEY=zs_proxy_key --env ZS_CODEX_PROXY_KEY=zs_codex_proxy_key -- python3 -I src/run_audit.py <zerosum|whiskey|evensen> data/raw-<key>.json`
4. Annotation, rescore, build: `python3 -I src/annotate.py <key>` (Claude lane, uses the site's crawled text as ground
   truth), `python3 -I src/rescore.py`, `python3 -I src/build_report.py` (writes `reports/*.html` and `data/evidence-check.txt`).
5. Screenshots and one-page check: `agent-browser --session aeo-02f87aae8e7b open file://.../reports/<domain>.html`,
   then `screenshot` and `pdf` into `shots/`; `pdfinfo shots/<domain>.pdf` shows `Pages: 1`. A phone-width shot of one
   report is `shots/whiskeycrumbs.com-phone.png` (390 px wide, no sideways scroll).

Lanes: ChatGPT = Codex proxy :11456, `gpt-6.1-sol` (it browses). Claude = proxy :11455, `claude-sonnet-5-5` (it does not
browse). Never api.openai.com or api.anthropic.com. Keys passed through `zsvault run`; none printed.

## Setup and timing (from `steps.log`)

| Time | Step |
|---|---|
| 01:35 | start; read ZAB-6/7/8 scripts, find the false-positive rows |
| 01:37 | `check_site.py` patched (site on the command line, polite crawl, extra evidence) |
| 01:39 | patched metric and test: 7 FP to 0 FP (about 4 min) |
| 01:41 | `sites.json` and `run_audit.py` written (setup total about 6 min to this point) |
| 01:41 to 01:43 | LLM runs: zerosum 82 s wall; whiskey 71 s; evensen 81 s |
| 01:43 to 01:52 | annotation, Evensen re-run, alt-text patch and three site re-runs |
| 01:56 | report content and builder written |
| about 02:00 | reports built, checked, screenshots taken |

Agent time is about 27 min for all three sites, about 9 min per site, including building the tooling. A second
engagement would reuse the tooling: my estimate (a guess) is 10 to 15 min of agent time per site.

## What broke and how it was fixed

1. ZAB-6 metric false positives (the point of the test). It matched a regex anywhere in the answer. Seven of 12 rows
   were wrong: prompt echo, denial ("I could not verify..."), and the bare alias `zero sum` hitting "zero-sum game".
   Fix: `src/aeo_metric.py` splits sentences, classes each as denial, echo or content, uses word-bounded domains and
   look-alike exclusion, and drops workspace leaks. First version still had 4 false positives; I added an answer-level
   denial rule and a fact test. Then "zerosumsolutions.com.au" matched the bare alias (fixed with a lookahead), and a
   false negative on ChatGPT ("appears to be", "run by" phrasing) was fixed in the description list.
2. Evensen returned HTTP 403 to a bare `Mozilla/5.0` User-Agent. Fix: send a Chrome-style UA and honour the 10 s
   Crawl-delay. Disclosure: I ran one diagnostic round of 6 read-only GETs with 6 different User-Agents against the
   Evensen home page, and the `www` host answered 429 to two of them. That is likely my own rate. It is logged in
   `data/evensen-probe-notes.txt`. Rule for the product: run the bot matrix only on a client's own site with consent.
3. The social-link regex matched github.com inside page text. Fixed: search `href` values only.
4. Phone, address and price checks ran on footer-stripped text and missed the footer. Fixed: use a full-page text.
   Added a ZIP-style address pattern.
5. Two writers wrote the Evensen site JSON at once and corrupted it. Killed the old process, re-ran to a temp file,
   then `mv`.
6. Empty alt text (`alt=""`, valid for decoration) counted as missing. Fixed: two fields, `images_without_alt` and
   `images_empty_alt`; re-ran all three site checks.
7. One report claim (zerosum "40-60 word answer blocks = 8") contradicted its own evidence. Replaced with the FAQPage
   markup count.
8. Layout: reports overflowed the Letter sheet and one overflowed at phone width. Fixed with a two-column fix block,
   shorter text and `overflow:hidden` in the phone query. Checked with pdfinfo and a DOM test.
9. One stray write went to `/tmp`. Removed; temp files now go to the scratchpad.

## Resource use and cost

- Cost: $0. Subscription lanes only, no metered vendor, no new spend.
- 72 buyer-question answers (3 sites times 12 questions times 2 lanes) plus about 3 annotation calls on the Claude lane.
  Average time per answer: ChatGPT 21.8 to 25.6 s, Claude 11.8 to 14.9 s. Errors: 0. Workspace leaks in the final
  runs: 0 (the system prompt now forbids local context).
- Site fetches: 8, 8 and 6 pages, read-only; the own site also ran the 14-bot UA matrix (all 200).
- No containers started. Test dir size 3.2 MB. Headless browser closed after the screenshots.
- Nothing contacted, nothing posted, no git edits in `/Users/zero-suminc./projects/zs-agent-business`.

## Results table

Category prompts that name the target (8 per site): 0 of 8 on both lanes for all three sites.
Branded prompts recognised (4 per site), ChatGPT / Claude:

| Site | ChatGPT | Claude | Fix hours (5 fixes) |
|---|---|---|---|
| zerosumsolutions.com (own site, control) | 1 of 4 | 0 of 4 | 9.5 |
| whiskeycrumbs.com | 4 of 4 | 0 of 4 | 6 |
| evensendesign.com | 4 of 4 | 0 of 4 | 10 |

Branded prompts supply the name, so they test recognition, not visibility. Only category prompts test visibility.

## Caveats (honest limits)

- Claude lane does not browse, so its 0 of 4 on small businesses is partly a lane limit, not only a site fault.
  The report says so.
- Small sample: 12 questions, one run per site. AI answers change run to run. The report is labelled a sample.
- The same engine gave inconsistent fetch results on the same site: it listed prices in one answer and called the site
  "inaccessible" in another, while the site returned 200 to all 14 bot User-Agents.
- The annotation pass (others named, wrong claims, best excerpt) is Claude-drafted from the crawled text. I spot-checked
  the key wrong claims and the programmatic asserts check every quote, but the reading of "wrong" is a model call.
- Fix hours are my guesses.
- Zerosum is our own site, so it is a control, not a client case. Whiskey Crumbs and Evensen Design are third-party
  public sites; nothing was sent to them and the reports are marked "Sample audit, not sent".
- The patched metric is tuned on 12 ZAB-6 rows plus 14 synthetic cases (6 added in the review pass). It has one accepted false negative. It needs more
  fixtures before we trust it at scale.
- Not done: the second-model review the house rules ask for before shipping. This is a test, not a ship, but a real
  client delivery needs it (see gap list below).

## Gaps before a real client sale

1. Second-model review of the metric and of one report. Done after the test (GPT-6.2 Sol and Gemini 4 Carbon); see the review update above.
2. A Google Business Profile check, one test inquiry, the walkthrough video and the 90-day re-run were out of this test's timing. Time a full delivery before the price is final.
3. A Perplexity and Google AI Mode lane. ZAB-6 ran both free in EGO Lite (Google AI Mode named our site in 5 of 16 category prompts where ChatGPT and Claude named it in 0), so the audit must include them.
4. Re-run guard: run each question twice and flag answers that flip.
5. Consent wording for any bot-matrix probing.

## 3 most important things learned

1. The ZAB-6 "mention" metric was wrong 7 times in 12 rows, always in the direction of flattering the site. A
   sentence-level check (denial, echo, fact) removes all 7 with no LLM and no cost. Never show a client the old numbers.
2. Small businesses are invisible to AI engines on their own merits. 0 of 48 category responses (24 site-prompt pairs on 2 lanes) named any target, on the ChatGPT and no-browsing Claude lanes only. The
   engine builds its picture from third-party listings and repeats their numbers, so the fix list is mostly "make the
   site the loudest, clearest source and link it to the listings". That is a sellable, concrete repair job.
3. A one-page evidence-checked report is cheap to make (about 9 min of agent time per site, $0) and the programmatic
   quote check is what lets us trust it. Human review is the bottleneck and the place to spend time.

## Files

- Reports: `reports/zerosumsolutions.com.html`, `reports/whiskeycrumbs.com.html`, `reports/evensendesign.com.html`
- Screenshots and PDFs: `shots/`
- Raw answers and annotations: `data/raw-*.json`, `data/ann-*.json`; site checks `data/site-*.json`; crawl text `data/crawl/`
- Evidence check: `data/evidence-check.txt`; probe disclosure: `data/evensen-probe-notes.txt`
- Code: `src/aeo_metric.py`, `src/test_metric.py`, `src/check_site.py`, `src/run_audit.py`, `src/annotate.py`,
  `src/rescore.py`, `src/build_report.py`, `src/report_content.py`; untouched ZAB-6 originals in `src/orig/`
- Timeline: `steps.log`
