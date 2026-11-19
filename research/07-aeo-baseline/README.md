# 07 AEO baseline for zerosumsolutions.com (ZAB-6)

Date: **2026-11-19**. Method, tools and scoring notes: `../06-aeo-tools/README.md`.

## Files

- `prompts.json`: the 20 target prompts (4 branded, 16 category).
- `run_baseline.py`: runs the prompts on ChatGPT, Claude and Gemini through the local proxies. No billed API.
- `check_site.py` and `site-checks-2026-11-19.json`: crawler access, JSON-LD, answer blocks, headings, alt text per sitemap URL.
- `raw-llm-2026-11-19.json`: full answers from the three proxy engines (ChatGPT = gpt-6.1-sol, Claude = claude-sonnet-5-5, Gemini = gemini-3.8-flash).
- `raw-google-ai-mode-2026-11-19.json`: full text and links from Google AI Mode (`udm=50`) in EGO Lite, one query each.
- `baseline-2026-11-19.md`: the 20-prompt result table.

## Checks (ticket checklist, answers.md section 6)

| Check | Result |
|---|---|
| robots.txt | `User-agent: * / Allow: /`, sitemap listed. Pass |
| AI bots | GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Google-Extended, Googlebot, Bingbot, Applebot-Extended, CCBot, Bytespider all allowed by robots.txt and all got HTTP 200 on a real fetch with that user agent. Pass |
| sitemap.xml | 13 URLs. Pass. No `lastmod` dates |
| llms.txt | 404 (also `llms-full.txt`). Low priority per the checklist |
| Schema | Every page carries the same `ProfessionalService` block (name, URL, email, founder name, address). `/for/*` pages add `Service` with offers. No FAQPage, Article, BreadcrumbList, Person, logo, `sameAs`, `@id`, telephone or opening data |
| Direct-answer blocks | 0 of 13 pages have a 40-60 word answer directly under a question-shaped heading on service pages. 1 question-style heading on the whole site. FAQ content exists as `<details>` on `/process` and the four `/for/*` pages but has no FAQPage markup |
| Entity evidence | Founder named on site; no `sameAs`, no profile links, no third-party mentions found in any engine answer. Engines confuse Devin Wiggins with a Los Angeles fitness trainer |
| Freshness | No dates, no `datePublished` or `dateModified`, no feed |
| Meta and alt | 18 meta length issues; home description 215 characters; all 18 home images have an empty `alt` |

## Visibility across engines (20 prompts)

Codes. Branded rows (1-4): A = accurate, P = partial or generic, U = not found, X = wrong or conflated.
Category rows (5-20): M = Zero Sum named in the answer, `-` = not named.

Totals for the 16 category prompts: ChatGPT 0/16, Claude 0/16, Gemini 1/16 (prompt 5), Google AI Mode 5/16 (9, 13, 15, 17, 18).
Branded prompts accurate: ChatGPT 1/4, Claude 0/4, Gemini 0/4 (1 partial, 2 wrong), Google AI Mode 4/4 (price matched the site: $5,000 workflow, $1,000 read-only check).

Perplexity: **not run** (needs new paid access).

See `baseline-2026-11-19.md` for the per-prompt table.

## Top 5 gaps (in fix order)

1. **Schema is one thin block repeated on all 13 pages.** Add Organization/ProfessionalService with `@id`, `logo`, `sameAs`, plus a Person for Devin Wiggins; add FAQPage on `/process` and `/for/*` where the `<details>` Q&A already exists; add BreadcrumbList and WebPage per page.
2. **Entity is thin and confusable.** No `sameAs`, no third-party profiles or reviews. ChatGPT found no independent reviews, Gemini attributes a fitness trainer's bio to Devin, and AI Mode links a look-alike domain (`zerosum.solutions`) in one answer. Build verifiable profiles (LinkedIn, GitHub org, Google Business, Clutch-style listings) and link them with `sameAs`.
3. **Almost no non-branded visibility.** Only Gemini (1/16) and Google AI Mode (5/16) name us; ChatGPT and Claude never do. Competitors named instead include EfficientScale, Evenbuilt, Elevate Operations, GAP Consulting, Zapier/Make partners, Clutch and UpCity. Needs category content and off-site mentions, not only on-site edits.
4. **No direct-answer blocks or question headings.** Heuristic Answer Readiness 41/100. Open each service and `/for/*` section with a 40-60 word answer under a question heading ("How much does a jeweler workflow cost?"). The price tables are already quotable.
5. **No freshness, content depth or discovery files.** 0% of pages carry dates, no blog or original data, no RSS, no llms.txt, no sitemap `lastmod`. Also fix meta lengths and give the images real `alt` text. Retrieval was also unreliable: ChatGPT said the site was "inaccessible" on 2 of 4 branded prompts although every bot UA got HTTP 200 in our check. Re-test with real bot fetches (server logs) before assuming a block.

## Re-run weekly

```bash
cd /Users/zero-suminc./projects/zs-agent-business/research/07-aeo-baseline
zsvault run --env ZS_PROXY_KEY=zs_proxy_key --env ZS_CODEX_PROXY_KEY=zs_codex_proxy_key \
  --env ZS_GEMINI_PROXY_KEY=zs_gemini_proxy_key -- python3 run_baseline.py raw-llm-$(date +%F).json
python3 check_site.py > site-checks-$(date +%F).json
```
