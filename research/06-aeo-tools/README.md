# 06 AEO tools: test of the open-source candidates (ZAB-6)

Date: 2026-11-19. Target for every run: https://zerosumsolutions.com. Clones live in
`/Users/zero-suminc./projects/tools/third-party/aeo-*`. Raw outputs: `runs/`.
elmo (`elmohq/elmo`) was not touched: ZAB-50 owns it, so it is not scored here.

## Pick

- **Best for audit: `rubenmarcus/aeo.js`** (`npx aeo.js@latest check <domain>`). One command, no install, no key, no cost.
  It gives a 0-100 score, a 23-crawler access matrix, a citability score and a top-fixes list.
  Pair it with the **`onvoyage-ai/gtm-engineer-skills` `audit-website-aeo`** script (node, no install), which adds
  16 checks, llms.txt validity, RSS and freshness, and an agent-scored 6-dimension rubric. Use both: they agree on the big gaps.
- **Best for tracking: `anyin-ai/aperture`** (self-hosted, docker, SQLite, MIT). It has brands, aliases, competitors, queries,
  audit runs, a dashboard and a mention-rate trend, and it takes any OpenAI-compatible base URL, so it runs on our
  subscription proxies. It needs a one-line model allow-list patch (below) and covers OpenAI-style engines only.
  Weekly runs of `07-aeo-baseline/run_baseline.py` cover Claude and Gemini until Aperture adds them.
- Different tools win the two jobs, so the answer is two picks, not one.

## Scores (1 = poor, 5 = strong)

| Tool | Licence | Job | Ran for real? | Out of box | Output quality | Maintenance | Licence fit | Run cost | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| rubenmarcus/aeo.js 0.0.17 | MIT (package.json; no LICENSE file in repo) | audit | Yes, `check` | 5 | 4 | 4 (push 2026-11-14, 148 stars, young) | 4 | $0, no LLM | **Audit pick** |
| onvoyage-ai/gtm-engineer-skills | MIT | audit | Yes, deterministic script (76/100, grade B); the LLM half is a skill an agent runs | 4 | 4 | 4 (1,364 stars; push 2026-10-11) | 5 | $0 script; LLM half uses subscription | **Audit companion** |
| alexpospekhov/searchstack-aeo 1.0.0 | MIT | audit + tracking | Yes: `meta`, `schema`, `links`, `onpage`, `ai ollama` | 4 | 3 | 3 (115 stars; push 2026-09-29) | 5 | $0; its `openai` and `anthropic` providers hard-code the billed APIs, so only the `ollama` slot is safe | Good audit CLI; tracking too crude |
| anyin-ai/aperture | MIT | tracking | Yes, 6 prompts via the Codex proxy; mention rate 66.7% | 3 | 3 | 2 (31 stars; last push 2026-07; Claude and Gemini "planned") | 5 | $0 on subscription proxy | **Tracking pick** |
| mverab/eGEOagents (`egeo`) 2.4.0 | MIT | content rewrite | Yes, `optimize` on /services via proxy | 3 | 2 | 4 (push 2026-11-11) | 5 | subscription tokens | Fix tool, not an audit or tracker. Ranks against synthetic stubs |
| hellowalt/aeo-radar | MIT | tracking | No | 2 | n/a | 2 (26 stars) | 5 | $0 | Not run: it scrapes the ChatGPT web UI with a logged-in Playwright profile. That breaks ToS and risks the account. Needs a dedicated account, so Devin decides |
| ai-search-guru/getcito | MIT | tracking + audit | No | 1 | n/a | 4 (430 stars) | 5 | needs a Supabase project and keys | Not run: setup needs Supabase, Yarn, Node 24 and provider keys. Worth a later look for the REST/MCP API |
| AI2HU/gego | GPL-3.0 (test-only) | tracking | No | 1 | n/a | 3 | 1 | $0 | Not run: needs Postgres, MongoDB and etcd. Test-only licence |
| databluedev/searchmirror | AGPL-3.0 (test-only) | tracking | No | n/a | n/a | 3 | 1 | n/a | Not run: AGPL, test-only; no time-boxed reason to stand it up |
| yaojingang/GEOInflow | MIT | bot analytics | No | 1 | n/a | 4 (push 2026-11-14) | 5 | self-host ClickHouse | Not run: needs server crawl logs we do not have yet. Revisit when the site has log shipping |
| yaojingang/GEORank | Apache-2.0 | audit workbench | No | n/a | n/a | 4 | 5 | needs own API keys | Not run: Chinese-first docs, hosted demo only |
| harlan-zw/unlighthouse | MIT | perf/SEO crawl | No | n/a | n/a | 5 | 5 | $0 | Not run: Lighthouse crawl, not AEO. Useful later for the Core Web Vitals item |

## What each run found

- **aeo.js:** 73/100 (Fair). AI crawler access 23/23. Schema 4/20: no FAQPage or HowTo, no Article/WebPage; it also marks
  "Organization name" and "logo" as missing (the site uses `ProfessionalService`, so the name check is a false negative for the name, but the logo gap is real).
  Citability 70/100. Meta 16/20 (home description too long). No llms.txt. Alt text under 70%.
- **gtm audit-website-aeo:** foundational 76/100, grade B, 12 of 16 checks. Fails: schema types, image alt, llms.txt, RSS.
  Heuristic: Answer Readiness 41 (8% of pages have Q&A headings), Freshness 45 (0% of pages carry dates).
- **searchstack:** meta audit lists 18 issues on 13 pages (most titles too short or too long). Schema check says all 13 pages valid (shallow: it
  only checks that JSON-LD parses). Links: 0 orphans. On-page score 86% (60/70) for the home page. `ai ollama` ran Claude Haiku via :11455 on 6 prompts and
  reported 1/6 "cited". That one is a **false positive**: the prompt itself contained the domain and the model echoed it. It matches by substring only, with no brand aliases, no competitors and no accuracy check.
- **Aperture:** 6 prompts, GPT-6.1 Sol via :11456, 4 of 6 brand mentions (66.7%). The 4 hits are the 4 branded prompts, so the rate flatters us. It stores per-result text,
  mention count, competitor mentions and sources, but sources were empty (no citations from a chat-completions call).
- **egeo optimize:** GEO score 30/100 on /services. Gaps: no "best for" framing, no direct opening answer, few USPs as bullets. The rank simulation uses 3 synthetic
  competitor stubs, so ignore "Rank #1".

## How to rerun (no billed APIs)

Proxies speak OpenAI `chat/completions` with a bearer key from ZS Vault: Claude :11455 (`zs_proxy_key`), Codex :11456 (`zs_codex_proxy_key`),
Gemini :11458 (`zs_gemini_proxy_key`). Pass keys with `zsvault run --env NAME=<id> -- cmd`.

```bash
npx aeo.js@latest check zerosumsolutions.com
node /Users/zero-suminc./projects/tools/third-party/aeo-gtm-engineer-skills/audit-website-aeo/scripts/aeo-audit.mjs https://zerosumsolutions.com --max-pages=13 --out=aeo-audit.json
```

Aperture notes: `docker compose -p aeo-aperture up -d --build` after two local edits in the clone: ports 18000/13000 (ours were free), and the OpenAI model allow-list
in `backend/app/services/llm/providers.py` set to `["gpt-6.1-sol", "gpt-4o-mini"]` (the proxy returns 500 for `gpt-4o-mini`). Set settings `openai_api_key` and
`openai_base_url=http://host.docker.internal:11456/v1/chat/completions` through `PUT /api/settings/`. The containers and volume were removed after the test.

## Caveats

- Proxy answers come from CLI agents (Codex, `agy`, `claude`). The Codex-backed ChatGPT lane did web searches (it quoted our price table once), Claude Haiku/Sonnet did not browse. These are not the same as the consumer ChatGPT, Claude or Gemini apps. Treat them as proxies for those engines.
- Perplexity: not run. It needs a paid API key or subscription we do not hold. New spend needs Devin.
