# tools/aeo: site audit and AI answer tracking (ZAB-109)

One tool we own. Stdlib Python 3.9+, no installs. Built after a real run of every open-source AEO tool on the list
(`research/06-aeo-tools/README.md`). Base design is elmo-style strict answer judging; the audit comes from the aeo.js and
gtm-engineer-skills ideas. Attribution: `NOTICE.md`.

```bash
cd ~/projects/braindead-business-plan/tools/aeo
python3 -m zs_aeo audit --out runs/audit.json                       # 0-100 site audit, 5 categories (exit 2 if no page returns 200)
CODEX_HOME=~/.config/zs-aeo/codex-home codex login                  # once, ChatGPT login for the chatgpt lane
python3 -m zs_aeo track --lanes chatgpt claude gemini --out runs/track.json
python3 -m zs_aeo import-ui --engine perplexity --raw raw-perplexity.json --out runs/perplexity.json
python3 -m zs_aeo compare --baseline old.json --new new.json        # both rescored with the same logic
python3 -m unittest discover -s tests -t .                          # tests
```

## What it does

- **audit** (`zs_aeo/audit.py`, `http.py`): AI crawler matrix (robots.txt per RFC 9309; the real fetch per bot user agent runs only with
  `--bot-probe-with-written-consent`, because it sends 14 requests that claim to be GPTBot, Googlebot and others),
  structured data (real HTML parser: any attribute order, JSON-LD arrays, `@graph`), answer readiness on content pages (privacy,
  terms, accessibility and other legal pages are excluded), sitemap `lastmod`, RSS/Atom, date signals, titles, descriptions, alt text. Every check lists its points and a fix. llms.txt validity and markdown negotiation are reported at 0 points
  (information only, since 2026-11-27: ZAB-50 found Shopify writes llms.txt on every store, so it is no signal). Pages that do not return 200 earn nothing.
  **Use the site's own features first (ZAB-216, `--render`)**: with `--render` the audit also loads each live page (up to `--render-limit`, default 8)
  in headless Camoufox (`camoufox/render_page.py`, `zs_aeo/render.py`) and operates tabs, closed expanders, view toggles and hover menus. It presses
  nothing that could act (links, submit buttons, buy / sign in / delete labels), sends no non-GET request and does not leave the page. The score stays on the
  raw HTML, which is what AI crawlers that don't run scripts read. A check that passes only on the rendered page says "AI crawlers that don't run scripts
  can't see this" instead of "missing" (`rendered_only` on the check; `rendering` and `pages[*].render` list what was explored). A canvas, a control that
  was declined, a page past the limit or no browser at all is "not explored", never a failure and never a score change. Without `--render` every page is "not explored".
  **Not-live pages** (`coverage` in the output, printed as WARNING lines, not scored): sitemap entries, home-page links and
  common paths (/about, /faq, /shop and similar) that redirect to the home page, are noindex or fail. This catches a site in a
  launch, drop or maintenance mode, whose score covers only its live part. A made-up address is probed first; when it also
  redirects home (a catch-all), common paths are skipped. Live home-page links missing from sitemap.xml are listed too.
  A sitemap entry that lands on another page or is noindex no longer counts as a page of its own.
  Pages are compared with the home page's final address (an http to https upgrade, www or a locale path is not a move), a
  home-page link that redirects elsewhere is reported as a redirect (from -> to), an invalid URL in an anchor or canonical is
  skipped, and at most 30 pages are fetched for this check.
  The fetcher only reaches public addresses: every DNS answer must be global, the connection is pinned to the checked address,
  redirects are followed by hand and checked at each hop, and proxy variables are ignored. Each request also has an overall
  60 s deadline (a slow header or body trickle cannot stall the audit) and a 3 MB body cap. `--allow-private` lets exactly the
  `--url` origin through (a local dev server); every other private target stays blocked.
- **track** (`zs_aeo/track.py`, `engines.py`): runs the prompt set on isolated lanes from an empty temp dir.
  - `chatgpt`: `codex exec` with a dedicated `CODEX_HOME` (`~/.config/zs-aeo/codex-home`, mode 0700) that holds its own login and a
    fixed config (`forced_login_method = "chatgpt"`, live web search, shell, apps, browser, plugins, memories and hooks off).
    The lane refuses to run unless `codex login status` for that home reports a ChatGPT login. The operator's own Codex login is
    never read, linked or copied.
  - `claude` (no tools) and `claude_web` (WebSearch and WebFetch only): `claude -p --safe-mode --restricted`, no CLAUDE.md,
    settings or MCP. `claude_web` uses permission mode `dontAsk` (never `bypassPermissions`), denies WebFetch to loopback and
    metadata hosts, and on macOS runs under a `sandbox-exec` profile that blocks connections to loopback.
  - `gemini` (`agy -p --sandbox` with a fresh temp HOME per call: no MCP, plugins, user settings or skills, no state between calls, a hook denies every tool including web search; no retrieval; needs `agy` logged in once) and `openrouter` (`:online`, metered, opt-in). Credential requests never follow
    redirects and ignore proxy variables.
  Never calls api.openai.com or api.anthropic.com. Errors are stored as short codes (`codex_exit_1`, `http_502`, `timeout`),
  never raw output. The lane table is stored in every output file.
- **import-ui** (`uiimport.py`, `ego/*.mjs`): Google AI Mode and Perplexity (free web UI) are captured in EGO Lite, then cut down to the
  answer and scored the same way. A capture fails closed (error row, nothing scored) on a CAPTCHA, an empty answer, or a page that
  shows a different question than the configured prompt. Source links are saved in `source_links` and matched by exact hostname.
- **compare**: rescores both files with the current scorer, using saved `source_links`. UI rows without saved links are flagged
  and the table prints a warning, because their citations cannot be rebuilt from the text.
- **EGO Lite capture scripts** (`ego/google_ai_mode.mjs`, `ego/perplexity.mjs`): started by a person, paid audits only. They need the
  dedicated agency accounts from decision D11; until those exist, paid audits use the CLI lanes and Camoufox only. Both paths are
  required and there are no defaults: `ZS_AEO_PROMPTS=<prompts.json> ZS_AEO_OUT=<raw.json> ego-browser nodejs < tools/aeo/ego/google_ai_mode.mjs`
  (or pass the two paths as arguments). A run with either path missing exits 2 with a usage line.

## Citation logic (`zs_aeo/citation.py`)

Only the answer is scored, never the prompt.
- `brand_mention`: the brand, a strong alias or the domain in the answer prose. Foreign URLs, lookalike hosts and emails are removed
  first, so `foo-zerosumsolutions.com`, `zerosumsolutions.ca` and `[zerosumsolutions.com](https://attacker.example/)` do not count.
  `weak_aliases` ("Zero Sum") are reported as `weak_mention` and never counted.
- `citation`: a URL or bare host on the domain or a subdomain, in a sentence that does not deny, or a UI source link on the domain.
  After a denial, a bare root link (no path) is a prompt echo and does not count.
- `denial`: a sentence denies knowing, finding, reaching or verifying the brand (it names us, or says "that company" when the prompt
  is branded). `general_disclaimer` records any denial wording at all ("I can't browse"); it is reported, not counted as a denial.
- `visible`: a citation, or a sentence that names the brand affirmatively. An answer that denies knowing the brand has no affirmative
  mention; echoes ("the name you supplied") and, in answers with a disclaimer, instructions and hedges ("if you share", "may be") do not count.

## Limits

Heuristic denial detection (English phrases). Lanes are CLI agents, not the consumer apps. Perplexity and Google AI Mode
capture depends on page layout. ChatGPT web UI capture is blocked until the account has a TOTP seed in ZS Vault.

## End-to-end run, 2026-11-19 (zerosumsolutions.com, rescored after audit 2)

Files: `runs/audit-2026-11-19.json`, `runs/track-2026-11-19.json`, `runs/track-perplexity-2026-11-19.json`,
`runs/track-google-ai-mode-2026-11-19.json`. The track answers are the original ones; only the scoring changed.

- Audit score 47/100: crawler_access 20/20, entity_meta 12.3/20, structured_data 8/20, answer_readiness 4.8/20, discovery_freshness 2/20.
  13 pages return 200; 10 are content pages (privacy, terms and accessibility excluded). No content page has a 40-60 word answer
  under a heading; 1 has a question heading. Person is present (nested founder on every page); FAQPage, BreadcrumbList, WebPage,
  logo and `sameAs` are missing. All 74 images have empty `alt`.
- Category prompts (16): visible 0/16 on ChatGPT, Claude, Gemini and Perplexity; 5/16 on Google AI Mode (ids 9, 13, 15, 17, 18).
- Branded prompts (4), visible: ChatGPT 1/4, Claude 0/4, Gemini 2/4, Perplexity 3/4, Google AI Mode 4/4. All 4 ChatGPT and all 4
  Claude branded answers deny knowing the company; ChatGPT names a different entity (Zero Sum Inc) for prompts 1 and 3.
- Citations (all 20): ChatGPT 1, Claude 0, Gemini 2, Perplexity 1, Google AI Mode 9. Denials: ChatGPT 4, Claude 4, Gemini 2,
  Perplexity 1, Google AI Mode 0.

Against the first, non-isolated run (`research/07-aeo-baseline/raw-llm-2026-11-19.json`, rescored with the same logic): ChatGPT
unchanged (citations 1/20, branded visible 1/4), Claude unchanged (0/20, 0/4), Gemini category visibility 1/16 to 0/16, citations
3/20 to 2/20, branded visible 3/4 to 2/4. The first run's workspace leak was in the ChatGPT (Codex) lane, prompt 1, not Claude.
Top fixes (2026-11-19 scoring; /llms.txt was on this list and no longer scores): 40-60 word direct answers, question-style headings, FAQPage markup, page dates, alt text, sitemap lastmod, an RSS feed.

## Corrections (audit 2), 2026-11-19

GPT-6.1 Sol and Gemini 4 Carbon audited PR #5 and PR #6. Every finding was reproduced; none was dropped. Fixed: SSRF (DNS rebinding,
CGNAT and IPv4-mapped addresses, bad ports, unchecked redirects), the Codex lane (own `CODEX_HOME`, ChatGPT login required,
features off), Claude web lane permissions, bearer tokens on redirects, raw diagnostics in error fields, UI imports of CAPTCHA, empty
and mismatched captures, citations lost by `compare`, denial and echo scoring, lookalike hosts, robots.txt (5xx, `$`, longest match),
sitemap parsing (namespaces, CDATA, bad ports, `lastmod`, www), page credit for 404s and legal pages, the HTML parser (svg titles,
header h1, unclosed p, template images, empty keys), and llms.txt byte counts and relative links. Regression tests:
`tests/test_audit2_fixes.py`.

| Number | Old | New | Why |
|---|---|---|---|
| Audit score | 49/100 | 47/100 | Answer blocks came only from /privacy, /terms and /accessibility; legal pages no longer count |
| answer_readiness | 6.5/20 | 4.8/20 | Same reason |
| Category visible, all engines | 0/16, Google AI Mode 5/16 | unchanged | |
| Branded visible ChatGPT / Claude / Gemini / Perplexity / Google | 4 / 3 / 4 / 4 / 4 of 4 | 1 / 0 / 2 / 3 / 4 of 4 | Name echoes after a denial no longer count |
| Citations ChatGPT / Claude / Gemini | 1 / 1 / 4 of 20 | 1 / 0 / 2 of 20 | Root-domain echoes inside denials no longer count |
| Citations Perplexity / Google AI Mode | 2 / 9 of 20 | 1 / 9 of 20 | Perplexity #2 cited the domain inside a denial; Google links now saved and rescored |
| Denials Claude / Perplexity | 11 / 2 of 20 | 4 / 1 of 20 | Disclaimers about other firms ("I can't verify a ranked list") are `general_disclaimer`, not denials of us |

Claims in the first README that were wrong: "4/4 ChatGPT answers say they cannot verify" was right, but the brand did not "appear
in every lane" as a visible mention; "ChatGPT citations 3/20 to 1/20" was wrong (the first run also scores 1/20); "Gemini citations
3/20 to 4/20" is now 3/20 to 2/20; the leak was the ChatGPT lane, not Claude.

## Corrections (web search), 2026-11-19
The chatgpt lane had answered from memory: the fix round turned off the Codex `code_mode_host` feature, which also removes the
`web_search` tool (0 searches in 20 answers). It is back on, with a test. Rerun with search on
(`runs/track-chatgpt-websearch-2026-11-19.json`, 1-4 searches per answer): category 0/16, branded 0/4, citations 0/20.
With search, ChatGPT finds Devin Wiggins and "Zero-sum Inc." only through business-record sites (Bizprofile) and describes it
as a nutrition-planning company. Its web tool returns "Internal Error … not accessible via this tool" for every
zerosumsolutions.com URL, while example.com and nextjs.org load. Bing returns no zerosumsolutions.com pages for
`site:zerosumsolutions.com`. Likely cause: the site is not in Bing's index, which ChatGPT search uses. Fix: Bing Webmaster
Tools plus IndexNow.

## Evidence store and outreach log (ZAB-139, ZAB-145)

`python3 -m zs_aeo evidence init | verify <run dir> | path` and `python3 -m zs_aeo outreach log | suppress | check | report`.
The store lives in `~/zs-evidence/aeo` (or `ZS_AEO_EVIDENCE`), outside any git repo. Nothing about prospects or clients goes into this repo.

Retention (SS-044): `python3 -m zs_aeo retention [--dry-run]` moves prospect runs sealed more than 90 days ago to `<root>/retention/trash/` and purges trash after 14 days. A cell is kept when the outreach logs show a reply, call, payment, opt-out or bounce for it or for any contact linked to it, or when it or a subject became a client. Runs that are unsealed, lack a manifest or have no valid `sealed_at` are kept and reported. Any symlink, missing `prospects/`, nested `.git`, bad log row, unknown event or unresolved reply stops the run with nothing moved. Purge runs inside the outreach lock and restores any trashed run whose cell gained a keep reason. A failed run is reported and the others continue (exit 3). `evidence init` creates the empty `outreach/log.jsonl`. `--days` (1..3650) and `--today` (YYYY-MM-DD) work only with `--dry-run`. Audit records go to `<root>/retention/log.jsonl`.

**Threat model.** One trusted user (Devin) on his own Mac. The risks are agent mistakes: a wrong path, a git repo, two of our
own processes racing, a skipped approval step, a suppressed contact. A hostile local process is out of scope, so there are no
hard-link, FIFO or path-swap defences. What is checked: the root and every run sit inside the store and outside any git repo
(including `GIT_DIR`, `GIT_WORK_TREE`, bare repos), symlinks at the root and run level are refused, modes are 0700/0600 at
creation, and one `.lock` file per directory serves every writer, reader, seal and verify.

- The outreach log records; it never sends mail. An `approved` event **records** that a person on the `approvers` list in
  `config/studio.json` approved one exact send. It does **not prove** it: anyone who can run the tool can type that name. The
  real check is that a person runs the approve command. Each approval is bound to contact, message bytes, channel, sender,
  sender domain, warm and approver, and one `sent` event uses it up.
- Cold contacts may not use the primary domain or any subdomain of it.
- Draft lint copies the warm rules of `marketing-engine/03-pipelines/email/rules.py` that need no engine code (plain text,
  one link, opt-out, 150 words, no promise, no price, no attachment). Not copied: E02 signature match, E03 one ask,
  E12 fake familiarity, E13 brand and voice files, E15 subject rules, E16 relationship reference, E17 headers, Markdown
  links and images, `Content-Transfer-Encoding`.
- Suppression is by `contact_ref` plus every 64-hex `mailbox_tag` ever logged for it. It does not read `ZS_EMAIL_DIRECTORY` or
  the engine's suppression store (follow-up).

## Capture queue (SS-033, ZAB-154)

`python3 -m zs_aeo queue add | list | drain`. The queue is `<evidence>/queue/jobs.jsonl`: append-only events, state
derived on every read, every event validated on replay (a bad line stops the drain and alerts). Spec 2.9 has the rules.

- `add --priority paid_audit|care|own_site|prospecting --client <slug> | --cell <cell> [--spec FILE] [--consent-ref REF]`.
  A paid audit needs `clients/<slug>/consent/<YYYY-MM-DD>-<REF>.pdf`. Paid audits and care jobs always have 2 runs; a
  care job is due on `1 + sha256(slug) mod 28`. The spec is checked by `google_capture.validate_job`.
- `drain` takes `queue/.drain.lock`, repairs leftovers (dead mid-job, unsealed runs, missing care recurrence), then runs
  jobs through `camoufox/google_capture.py` in its own process group (45 minute limit; SIGTERM, SIGINT, a timeout or an
  exception terminate the group before the lock drops; the capture also inherits the lock's fd, so a SIGKILLed drain
  keeps the lock until the capture group is gone). A paid audit's run 1 first runs `zs_aeo audit` (time limit from the
  page cap and the Crawl-delay cap, at least 15 minutes), with `--bot-probe-with-written-consent` only when
  `clients/<slug>/consent/<date>-<REF>.json` is valid JSON with a `date` and an `origin` equal to the audited site's origin.
- Day = America/Los_Angeles, the day `zs-google-budget` uses. Exit codes: 0 done or cap, 1 error, 3 another drain
  running, 75 cool-down, CAPTCHA or capture stop.
- Admission counts a run's queries against `remaining` (and `remaining - reserve_paid` for jobs other than paid audits).
  **Another budget user can still take slots after admission.** The capture then stops at a `take` refusal (exit 75), the
  job moves to the next Studio day (same run number and folder), and that drain resumes the folder. Resume skips only a
  query whose scored observation, raw-summary row, screenshot and html all exist.
- A job over `hard_ceiling` is blocked; one over today's cap but under the ceiling is deferred. `reserve_paid` and
  `hard_ceiling` come from `~/.config/zs-google-budget/config.json` (the status JSON does not carry them).
- The ledger must be a regular file (no symlink) whose last byte is a newline; otherwise the drain stops, alerts, and
  starts nothing. A run folder is reused or sealed only when it is the job's own (scope, subject, job file).
- An alert is recorded as pending before it is posted and marked sent after; unsent ones are resent at the next
  drain start. A paid audit's `index_queries` are not admitted until the index check runs (TODO SS-031).
- Follow-ups, not in this change: Care's monthly draft build trigger; runs archived by retention; Studio-day
  attribution for each row on a next-day retry.
