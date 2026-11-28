# 07 AEO baseline for zerosumsolutions.com (ZAB-6)

Date: **2026-11-19**. Method, tools and scoring notes: `../06-aeo-tools/README.md`.

## Files

- `prompts.json`: the 20 target prompts (4 branded, 16 category).
- `run_baseline.py`: runs the prompts on isolated ChatGPT, Claude, Claude web and Gemini lanes. No billed API. `citation.py`, `html_checks.py`, `ui_parse.py`: thin wrappers over the shared code in `tools/aeo/zs_aeo` (one scorer, no drift), with tests in `tests/`.
- `check_site.py` and `site-checks-2026-11-19.json`: crawler access, JSON-LD, answer blocks, headings, alt text per sitemap URL.
- `raw-llm-isolated-2026-11-19.json`: corrected answers from the isolated lanes (ChatGPT = gpt-6.1-sol, Claude = claude-sonnet-5-5, Gemini = gemini-3.8-flash).
- `raw-llm-2026-11-19.json`: first run, not isolated; kept for the record, rescored.
- `raw-perplexity-free-ui-2026-11-19.json`: Perplexity free web UI answers and links.
- `raw-google-ai-mode-2026-11-19.json`: full text and links from Google AI Mode (`udm=50`) in EGO Lite, one query each.
- `baseline-2026-11-19.md`: the 20-prompt result table.

## Checks (ticket checklist, answers.md section 6)

| Check | Result |
|---|---|
| robots.txt | `User-agent: * / Allow: /`, sitemap listed. Pass |
| AI bots | GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Google-Extended, Googlebot, Bingbot, Applebot-Extended, CCBot, Bytespider all allowed by robots.txt and all got HTTP 200 on a real fetch with that user agent. Pass |
| sitemap.xml | 13 URLs. Pass. No `lastmod` dates |
| llms.txt | 404 (also `llms-full.txt`). Low priority per the checklist |
| Schema | Every page carries the same `ProfessionalService` block (name, URL, email, address) with a nested founder `Person`. `/for/*` pages add `Service` with offers. No FAQPage, Article, BreadcrumbList, top-level Person, logo, `sameAs`, `@id`, telephone or opening data |
| Direct-answer blocks | 0 of 10 content pages have a 40-60 word answer directly under a question-shaped heading on service pages. 1 question-style heading on the whole site. FAQ content exists as `<details>` on `/process` and the four `/for/*` pages but has no FAQPage markup |
| Entity evidence | Founder named on site; no `sameAs`, no profile links. Few third-party mentions: Perplexity #3 links our savee.com board; ChatGPT #1 and #3 cite registry listings (opengovus.com, bizprofile.net) for Zero Sum Inc, a different entity. Engines confuse Devin Wiggins with a Los Angeles fitness trainer |
| Freshness | No dates, no `datePublished` or `dateModified`, no feed |
| Meta and alt | 18 meta length issues; home description 215 characters; all 18 home images have an empty `alt` |

## Visibility across engines (20 prompts, corrected)

Codes. Branded rows (1-4): A = accurate, P = partial or generic, U = not found, X = wrong or conflated; `*` = the answer links a real
zerosumsolutions.com URL. Category rows (5-20): M = Zero Sum named in the answer (affirmative sentence or exact-host source link), `-` = not named.

| Lane | Category visible | Branded accurate | Real citation | Denial / "cannot verify" |
|---|---|---|---|---|
| ChatGPT (gpt-6.1-sol, live web search) | 0/16 | 0/4 | 1/20 | 4/20 |
| Claude (sonnet-5-5, no retrieval) | 0/16 | 0/4 | 0/20 | 4/20 |
| Claude web (WebSearch, WebFetch) | 0/16 | 1/4 | 1/20 | 3/20 |
| Gemini (gemini-3.8-flash, no retrieval) | 0/16 | 0/4 | 1/20 | 3/20 |
| Google AI Mode (EGO Lite) | 5/16 (9, 13, 15, 17, 18) | 4/4 | 9/20 | 0/20 |
| Perplexity free web UI (EGO Lite) | 0/16 | 2/4 (3, 4) | 1/20 | 1/20 |

Rescored after audit 2 (see below). "Denial" now means the answer denies knowing or reaching us; disclaimers about other firms do not count.

Perplexity prompt 1 returns a different company (zerosums.com, cybersecurity); prompt 4 quotes our $5,000 price from our own site.
Perplexity prompt 3 links `savee.com/devszerosum/boards`, which is not our domain.
See `baseline-2026-11-19.md` for the per-prompt table (built by `build_baseline_md.py`).

## Corrections 2026-11-19

GPT-6.1 Sol audited the first baseline (PR #2). Verified findings and what changed:

1. **Perplexity (BLOCK 3).** Now run: free account, web UI in EGO Lite, 20 prompts, 25 s wait per query, answers re-read after streaming ended
   (`raw-perplexity-free-ui-2026-11-19.json`). No paid plan, no API.
2. **Contaminated context (WARN 4).** The first run quoted workspace context ("Your workspace context associates the name with Devin Wiggins",
   `raw-llm-2026-11-19.json` line 10; this was the Codex/ChatGPT lane, not the Claude one). The proxies run from a directory that loads
   CLAUDE.md, AGENTS.md and memory. All three engines were rerun in isolation, from an empty temp dir:
   - ChatGPT: `codex exec`, minimal `CODEX_HOME` (login link and model only), live web search. Retrieval: yes.
   - Claude: `claude -p` with `CLAUDE_CODE_DISABLE_CLAUDE_MDS=1`, `--setting-sources ""`, `--strict-mcp-config`, `--disable-slash-commands`,
     `--no-session-persistence`, `--tools ""`. Retrieval: none. A second lane (Claude web) adds WebSearch and WebFetch.
   - Gemini: proxy :11458, agy with a stripped HOME. Retrieval: none.
   - The Claude CLI still shows the signed-in account email to the model. Canary prompts confirmed no workspace text leaked.
   - Old file kept with a `note`; use `raw-llm-isolated-2026-11-19.json` (lane settings are in its `lanes` and `isolation` fields).
3. **Citation logic (WARN 5).** `domain_cited` was a substring check (it counted denials, emails and `zerosumsolutions.com.attacker.example`).
   It is now `domain_mentioned`. New `citation` field: extract URLs, exact hostname or subdomain of zerosumsolutions.com; lookalike hosts,
   `@` userinfo tricks and emails do not count. `denial` flags "cannot verify", "inaccessible" and similar. Only the answer is scored, never the prompt.
   Code: `citation.py`, tests in `tests/test_citation.py`. Rescoring the old file: 7 of 60 answers cite us, the same 7 mentioned the domain.
4. **Site checker (WARN 12).** `check_site.py` now uses `html_checks.py` (a real HTML parser). It reads scripts with an attribute before `type`,
   JSON-LD arrays, `@graph` and nested types. Tests in `tests/`, fixture `tests/fixtures/attr-order.html`. `site-checks-2026-11-19.json` regenerated.
5. **Changed numbers.** Category visibility: ChatGPT 0/16 (unchanged), Claude 0/16 (unchanged), Gemini 1/16 to 0/16, Google AI Mode 5/16 (unchanged).
   Branded accurate: ChatGPT 1/4 to 0/4, Claude 0/4, Gemini 0/4, Google AI Mode 4/4. ChatGPT now identifies Zero-sum Inc. (nutrition) as the closest match for prompts 1 and 3.

## Corrections (audit 2), 2026-11-19

GPT-6.1 Sol and Gemini 4 Carbon audited PR #5 and PR #6. Every finding was reproduced; none was dropped. The scorer, UI parser and
HTML checks here are now wrappers over `tools/aeo/zs_aeo`, so both use one copy. All rows were rescored from the saved answers;
no engine was called again. `site-checks-2026-11-19.json` was regenerated with the fixed checker.

| Lane | Number | Old | New | Why |
|---|---|---|---|---|
| Claude | citations | 1/20 | 0/20 | #2 echoed the prompt's domain while saying it does not know it |
| Claude | denials | 12/20 | 4/20 | 8 were disclaimers about other firms on category prompts |
| Claude web | denials | 10/20 | 3/20 | Same; #2 "I don't know of any other Zero Sum Solutions" is not a denial, so its source link counts |
| Gemini | citations | 2/20 | 1/20 | #2 linked the root domain inside a denial |
| Gemini | denials | 2/20 | 3/20 | #1 "I do not have verified public information about Zero Sum Solutions" is now caught |
| Perplexity | citations | 2/20 | 1/20 | #2 named the domain inside "I can't verify zerosumsolutions.com" |
| Perplexity | denials | 2/20 | 1/20 | #3 "cannot confirm the full founder biography" is about the bio, not the brand |
| All | category visible, branded accurate | | unchanged | |
| First run (`raw-llm`) | answers that cite us | 7/60 | 4/60 | Root echoes in denials no longer count |

Wrong claims removed: "no Person" (a nested founder Person is on all 13 pages) and "no third-party mentions" (see Entity evidence).
The weak alias "zero sum" no longer counts as the brand. The ChatGPT lane now needs its own `CODEX_HOME` with a ChatGPT login.

## Top 5 gaps (in fix order)

1. **Schema is one thin block repeated on all 13 pages.** Add Organization/ProfessionalService with `@id`, `logo`, `sameAs`, and give the nested founder Person an `@id` and `sameAs`; add FAQPage on `/process` and `/for/*` where the `<details>` Q&A already exists; add BreadcrumbList and WebPage per page.
2. **Entity is thin and confusable.** No `sameAs`, no third-party profiles or reviews. ChatGPT found no independent reviews, Gemini attributes a fitness trainer's bio to Devin, and AI Mode links a look-alike domain (`zerosum.solutions`) in one answer. Build verifiable profiles (LinkedIn, GitHub org, Google Business, Clutch-style listings) and link them with `sameAs`.
3. **Almost no non-branded visibility.** Only Google AI Mode (5/16) names us; ChatGPT, Claude, Gemini and Perplexity never do in isolated runs. Competitors named instead include EfficientScale, Evenbuilt, Elevate Operations, GAP Consulting, Zapier/Make partners, Clutch and UpCity. Needs category content and off-site mentions, not only on-site edits.
4. **No direct-answer blocks or question headings.** Heuristic Answer Readiness 41/100 (old checker). Open each service and `/for/*` section with a 40-60 word answer under a question heading ("How much does a jeweler workflow cost?"). The price tables are already quotable.
5. **No freshness, content depth or discovery files.** 0% of pages carry dates, no blog or original data, no RSS, no llms.txt, no sitemap `lastmod`. Also fix meta lengths and give the images real `alt` text. Retrieval was also unreliable: in the first run ChatGPT said the site was "inaccessible" on 2 of 4 branded prompts although every bot UA got HTTP 200 in our check; the isolated rerun still shows 4 of 20 ChatGPT answers with a denial. Re-test with real bot fetches (server logs) before assuming a block.

## Re-run weekly

```bash
cd /Users/zerosum1/projects/zs-agent-business/research/07-aeo-baseline
# once: CODEX_HOME=~/.config/zs-aeo/codex-home codex login   (the chatgpt lane refuses an API-key login)
../../tools/aeo/agy/setup-agy-home.sh   # once
python3 run_baseline.py raw-llm-isolated-$(date +%F).json
python3 check_site.py > site-checks-$(date +%F).json
```

## Rechecks

- 2026-11-27 Bing index recheck: the home page is indexed (https://zerosumsolutions.com is the first organic result for the query "zerosumsolutions.com", anonymous Camoufox, en-US). An anonymous `site:zerosumsolutions.com` query returned 0 organic results, so the indexed page count is not known from public search; Bing Webmaster Tools holds it.
