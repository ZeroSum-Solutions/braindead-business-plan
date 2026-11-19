# tools/aeo: site audit and AI answer tracking (ZAB-109)

One tool we own. Stdlib Python 3.9+, no installs. Built after a real run of every open-source AEO tool on the list
(`research/06-aeo-tools/README.md`). Base design is elmo-style strict answer judging; the audit comes from the aeo.js and
gtm-engineer-skills ideas. Attribution: `NOTICE.md`.

```bash
cd /Users/zero-suminc./projects/zs-agent-business/tools/aeo
python3 -m zs_aeo audit --out runs/audit.json                       # 0-100 site audit, 5 categories
zsvault run --env ZS_GEMINI_PROXY_KEY=zs_gemini_proxy_key -- \
  python3 -m zs_aeo track --lanes chatgpt claude gemini --out runs/track.json
python3 -m zs_aeo import-ui --engine perplexity --raw raw-perplexity.json --out runs/perplexity.json
python3 -m zs_aeo compare --baseline old.json --new new.json        # both rescored with the same logic
python3 -m unittest discover -s tests -t .                          # tests
```

## What it does

- **audit** (`zs_aeo/audit.py`): AI crawler matrix (robots.txt plus a real fetch per bot user agent), structured data
  (real HTML parser: any attribute order, JSON-LD arrays, `@graph`), answer readiness, llms.txt validity, sitemap
  `lastmod`, RSS/Atom, date signals, markdown negotiation, titles, descriptions, alt text. Every check lists its points and a fix.
- **track** (`zs_aeo/track.py`, `engines.py`): runs the prompt set on isolated lanes. Each lane runs from an empty temp dir with no
  CLAUDE.md, AGENTS.md, memory, skills or MCP. Lanes: `chatgpt` (codex exec, live web search), `claude` (no retrieval),
  `claude_web` (WebSearch, WebFetch), `gemini` (proxy :11458, no retrieval), `openrouter` (`:online`, metered, opt-in).
  Never calls api.openai.com or api.anthropic.com. The lane table with retrieval capability is stored in every output file.
- **import-ui** (`uiimport.py`, `ego/*.mjs`): Google AI Mode and Perplexity (free web UI) are captured in EGO Lite, then cut down to the
  answer (no sidebar, related questions or sources block) and scored the same way. Source links are matched by exact hostname.
  ChatGPT web UI (the aeo-radar path) needs a signed-in ChatGPT session; the capture script pattern is the same.

## Citation logic (`zs_aeo/citation.py`)

Only the answer is scored, never the prompt. `brand_mention` = brand or strong alias in the answer. `citation` = a real URL or bare
host whose hostname is the domain or a subdomain (so `zerosumsolutions.com.attacker.example`, `notzerosumsolutions.com`, and
`zerosumsolutions.com@evil.example` fail). Emails are stripped. `denial` flags "could not access", "inaccessible", "no information".
`visible` = a sentence that names the brand or domain without a denial, or an exact-host source link.
`weak_aliases` ("Zero Sum") are reported as `weak_mention` and never counted.

## Limits

Heuristic denial detection (English phrases). Proxy lanes are CLI agents, not the consumer apps. Perplexity and Google AI Mode
capture depends on page layout. ChatGPT web UI capture is blocked until the account has a TOTP seed in ZS Vault.

## End-to-end run, 2026-11-19 (zerosumsolutions.com)

Files: `runs/audit-2026-11-19.json`, `runs/track-2026-11-19.json`, `runs/track-perplexity-2026-11-19.json`,
`runs/track-google-ai-mode-2026-11-19.json`.

- Audit score 49/100 (crawler_access, structured_data, answer_readiness, discovery_freshness, entity_meta, 20 points each).
- Category prompts (16): visible 0/16 on ChatGPT, Claude and Gemini (isolated), 0/16 on Perplexity free UI, 5/16 on Google AI Mode.
- Branded prompts (4): the brand name appears in every lane, but 4/4 ChatGPT answers say they cannot verify or find the company
  (`denial` true), and the first and third name the wrong entity (Zero-sum Inc.). Read `denial` next to `visible`.
- Citation (real link or domain host in the answer): ChatGPT 1/20, Claude 1/20, Gemini 4/20 (isolated).

Compared with the old baseline (`research/07-aeo-baseline/raw-llm-2026-11-19.json`, rescored with the strict logic):
Gemini category visibility 1/16 to 0/16, Gemini citations 3/20 to 4/20, ChatGPT citations 3/20 to 1/20 (the old count included
substring hits), Claude unchanged (the old Claude proxy run read workspace context; the new lane is isolated). No lane names us
for a category prompt except Google AI Mode (5/16).
Audit categories: crawler_access 20/20, entity_meta 12.3/20, structured_data 8/20, answer_readiness 6.5/20, discovery_freshness 2/20.
Top fixes: question-style headings, 40-60 word direct answers, /llms.txt, FAQPage markup, page dates, alt text, sitemap lastmod, an RSS feed.
