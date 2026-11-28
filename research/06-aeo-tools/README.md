# 06 AEO tools: test of the open-source candidates (ZAB-6)

Date: 2026-11-19. Target for every run: https://zerosumsolutions.com. Clones live in
`/Users/zero-suminc./projects/tools/third-party/aeo-*`. Raw outputs: `runs/`.
elmo was run from its own clone, `aeo-elmo-test` (ZAB-50 owns the other copy and it was not touched).

## Pick

Updated after every listed tool was run (second pass, same day) and the combined tool was built. The code is in `tools/aeo/` (ZAB-109).

- **Base for the combined tool: `elmohq/elmo` ideas plus `rubenmarcus/aeo.js` and `onvoyage-ai/gtm-engineer-skills` checks, reimplemented.**
  elmo's agent-readiness audit was the strongest audit run (73/100, 28 checks with pass, warn, fail and not-checked states, a crawler-UA probe, and
  strict mention and citation judging in its eval), but it is a TypeScript monorepo (Postgres, queues, a web app). It is not a base to fork for a CLI.
  aeo.js (MIT, 73/100) and gtm-engineer-skills (MIT, 76/B) are small and cover the crawler matrix, llms.txt, RSS and freshness.
  So the combined tool is a new Python package that reimplements those checks (attribution in `tools/aeo/NOTICE.md`), adds an elmo-style strict
  citation judge, isolated multi-engine tracking and a UI-capture path for Google AI Mode and Perplexity. No GPL or AGPL code was copied.
- **Best single audit CLI today: aeo.js** (`npx aeo.js@latest check <domain>`, no install, no key). Pair with the gtm `audit-website-aeo` script.
- **Best tracker today: `anyin-ai/aperture`** (self-hosted, MIT) for OpenAI-style engines; elmo's eval is the better judge but needs its stack and a metered
  OpenRouter lane. Our own tool replaces both for weekly runs.

## Scores (1 = poor, 5 = strong) and real-run results

Every row below ran against https://zerosumsolutions.com on 2026-11-19, or has an exact blocker.

| Tool | Licence | Job | Real run | Score or result | Out of box | Output quality | Maintenance | Licence fit | Run cost | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| rubenmarcus/aeo.js 0.0.17 | MIT | audit | `check` | 73/100 (Fair) | 5 | 4 | 4 | 4 | $0 | **Audit pick** |
| onvoyage-ai/gtm-engineer-skills | MIT | audit | deterministic script | 76/100, grade B | 4 | 4 | 4 | 5 | $0 | **Audit companion** |
| elmohq/elmo (own clone `aeo-elmo-test`) | MIT | audit + tracking | `lab audit` and `eval` (OpenRouter `gpt-5-mini:online`) | audit 73/100 (18 pass, 5 warn, 5 fail, 5 not checked); eval 0/5 brand mentions, 26 citations, 0 ours | 2 | 5 | 5 | 5 | eval is metered via OpenRouter, pennies | Strongest judge; heavy stack. Ideas reused |
| alexpospekhov/searchstack-aeo 1.0.0 | MIT | audit + tracking | `meta`, `schema`, `links`, `onpage`, `ai ollama` | on-page 86% (home), 18 meta issues, `ai` reported 1/6 cited, a false positive | 4 | 3 | 3 | 5 | $0 | Good audit CLI; tracking too crude |
| anyin-ai/aperture | MIT | tracking | 6 prompts, GPT-6.1 Sol via :11456 | mention rate 66.7%, flattered by the 4 branded prompts | 3 | 3 | 2 | 5 | $0 | Tracking pick (for now) |
| mverab/eGEOagents 2.4.0 | MIT | content rewrite | `optimize` on /services | GEO 30/100 | 3 | 2 | 4 | 5 | subscription tokens | Fix tool, not an audit or tracker |
| yaojingang/GEORank | Apache-2.0 | audit workbench | rules engine `diagnose` on 10 URLs (own fetch, no LLM) | schema 16/100 and meta 100/100 on every page; overall about 46 on the home page (computed by hand from its weights) | 2 | 3 | 4 | 5 | $0 for rules; full stack not started | Useful rules; full stack skipped. Blocker: its LLM and tracking half needs its own service stack and provider keys |
| ai-search-guru/getcito | MIT | tracking + audit | audit engine on 4 URLs (own fetch) | page scores 0.47 to 0.57 (structure 0.69, authority 0.29, content 0.17, trust 0.71, eeat 0.67 on the home page) | 2 | 3 | 4 | 5 | $0 | Audit engine usable. Blocker: tracking needs Supabase plus billed provider keys; its scraper uses a paid Scrapedo key |
| AI2HU/gego | GPL-3.0 (test-only) | tracking | stack up, 3 prompts via OpenRouter Responses API | 3 responses stored (avg 9.8k to 22k tokens each); stats in `runs/gego-run-stats-2026-11-19.json` | 2 | 3 | 3 | 1 | OpenRouter pennies | Works with Postgres and a patch; GPL, no code copied |
| databluedev/searchmirror | AGPL-3.0 (test-only) | tracking | GEO ChatGPT lane, 3 prompts | 0/3 mentions, citation of github.com for the wrong entity | 2 | 3 | 3 | 1 | $0 on proxy | Blocker: rank checks need a paid DataBlue key; other lanes need paid vendors. AGPL, no code copied |
| yaojingang/GEOInflow | MIT | bot analytics | log import via API, 32 combined-log lines, Postgres query | 4 bots classified, UA and IP-range verification worked (probe IPs correctly unverified) | 2 | 4 | 4 | 5 | $0 | Log analytics only, no answer-engine tracking. Needs real server logs to be useful |
| harlan-zw/unlighthouse | MIT | perf/SEO crawl | `unlighthouse-ci` on 13 pages | mean 0.98 overall: performance 0.89, accessibility 1.0, best practices 1.0, SEO 1.0 (home performance 0.81) | 4 | 4 | 5 | 5 | $0 | Not AEO, but a good Core Web Vitals check |
| hellowalt/aeo-radar | MIT | tracking (ChatGPT web UI) | not completed | Blocker: ChatGPT in EGO Lite stops at the OpenAI authenticator (MFA) page `https://auth.openai.com/mfa-challenge/...`; ZS Vault has no TOTP seed for that account | 2 | n/a | 2 | 5 | $0 | Needs one MFA step from Devin. Our tool has the same UI-capture pattern ready (`tools/aeo/ego/`) |

Perplexity free web UI (not a repo): run in EGO Lite on a free account for all 20 prompts, see `../07-aeo-baseline/`.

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
Gemini through `agy -p` (the :11458 proxy and `zs_gemini_proxy_key` were retired 2026-11-27). Pass keys with `zsvault run --env NAME=<id> -- cmd`.

```bash
npx aeo.js@latest check zerosumsolutions.com
node /Users/zero-suminc./projects/tools/third-party/aeo-gtm-engineer-skills/audit-website-aeo/scripts/aeo-audit.mjs https://zerosumsolutions.com --max-pages=13 --out=aeo-audit.json
```

Aperture notes: `docker compose -p aeo-aperture up -d --build` after two local edits in the clone: ports 18000/13000 (ours were free), and the OpenAI model allow-list
in `backend/app/services/llm/providers.py` set to `["gpt-6.1-sol", "gpt-4o-mini"]` (the proxy returns 500 for `gpt-4o-mini`). Set settings `openai_api_key` and
`openai_base_url=http://host.docker.internal:11456/v1/chat/completions` through `PUT /api/settings/`. The containers and volume were removed after the test.

## Caveats

- Proxy answers come from CLI agents (Codex, `agy`, `claude`). The Codex-backed ChatGPT lane did web searches (it quoted our price table once), Claude Haiku/Sonnet did not browse. These are not the same as the consumer ChatGPT, Claude or Gemini apps. Treat them as proxies for those engines.
- Perplexity: run through the free web UI in EGO Lite (no API, no paid plan). The proxy lanes in this file ran before isolation; the corrected numbers are in `../07-aeo-baseline/README.md` ("Corrections 2026-11-19").
- Searchstack and Aperture used the Claude and Codex proxies, which load workspace context. Their mention numbers are indicative only.
