# tools/aeo-fix: fix sprint tooling (ZAB-113)

The paid step after the AEO audit. It reads what `tools/aeo` writes (audit and tracking JSON) and turns it into the work for an "entity and listing fix sprint". It sits next to `tools/aeo` and changes nothing there: it only reads that tool's output and imports its fetcher and sitemap reader.

```bash
cd tools/aeo-fix
python3 -m zs_aeo_fix plan --audit ../aeo/runs/<site>/audit-<date>.json \
  --track ../aeo/runs/<site>/track-google-ai-mode-<date>.json --track ../aeo/runs/<site>/track-claude-<date>.json \
  --name "Business Name" --out work-order.md
python3 -m zs_aeo_fix llms --url https://example.com --name "Business Name" > llms.txt   # a draft to review
python3 -m unittest discover -s tests -t .
```

```bash
# client facts and output live in the evidence store, never in a git checkout (R7)
python3 -m zs_aeo_fix jsonld --facts ~/zs-evidence/aeo/clients/<slug>/config/facts.json \
  [--homefacts <home.json>] [--script] --out ~/zs-evidence/aeo/clients/<slug>/jsonld.json
```

## Applying the fixes for the client (bundle, apply, runbook, verify)

We do the fixes; the client never does. Their one step is to give ZeroSum access (below). Client facts and
everything built from them stay in the evidence store (`~/zs-evidence`), never in a git checkout (R7); every
command below refuses an `--out` inside a repo. `apply` writes into the client's own site files by design.

The site's Organization markup comes from `jsonld` above (verified facts: a value, its source and who confirmed
it). `bundle --org-jsonld <jsonld.json>` adds that block; without it the bundle adds no Organization.

```bash
python3 -m zs_aeo_fix bundle  --facts ~/zs-evidence/aeo/clients/<slug>/config/facts.json --audit ../aeo/runs/<site>/audit-<date>.json --out ~/zs-evidence/aeo/clients/<slug>/bundle
python3 -m zs_aeo_fix apply   --bundle ~/zs-evidence/aeo/clients/<slug>/bundle --root <site files>            # static sites; add --write
python3 -m zs_aeo_fix runbook --bundle ~/zs-evidence/aeo/clients/<slug>/bundle --platform wix --out ~/zs-evidence/aeo/clients/<slug>/   # or squarespace, shopify
python3 -m zs_aeo_fix verify  --bundle ~/zs-evidence/aeo/clients/<slug>/bundle --platform wix                 # exit 1 until every fix is live
```

1. **Facts file** (`examples/facts.example.json`): the only source for what we state about the business. Only
   facts already on the site or confirmed by the owner. `approved_by` and `approved_on` are required, and
   placeholders (TODO, [brackets]) are refused.
2. **bundle** reads the live pages and builds every agent-side fix, platform-neutral. It is **additive only**:
   it adds the JSON-LD types, canonical and each Open Graph property a page is missing, and never replaces
   the client's own tags or adds a second Organization (any business type the client already marks up
   counts). An author is added only when the facts name one (`author`). FAQ markup goes only where the
   question and its approved answer are both already visible on the page; llms.txt lists only those entries. Site files: llms.txt, sitemap.xml with lastmod (unknown on the
   first build; after that a date moves only when a page's text changes, so pass `--previous` on reruns),
   feed.xml from `news`, robots.txt only if the audit failed it, and a markdown twin per page. On static
   sites a sitemap, llms.txt, feed or markdown file that is the client's is kept, and an existing robots.txt
   only gets a missing Sitemap line. A file we wrote on an earlier run is refreshed: `--previous` carries the
   list of what we wrote (`ours` in bundle.json), so the weekly rebuild must pass it. The crawl reads each
   page without our own block, so a rebuild still finds what the client's page is missing. `--previous`,
   `--audit` and `--org-jsonld` must be for this site, or the build stops. It never writes visible copy: titles, descriptions, alt text and answer
   blocks that need work are listed per page under `needs_approval`, for the copy step (`engine aeo` in
   marketing-engine drafts, the owner approves).
3. **apply** (static sites: a repo or an export) writes our block into each page's head between
   `<!-- zs-aeo -->` markers, so a rerun replaces only our block. Dry run unless `--write`. `--root` must exist. It exits 1 when a
   page was skipped or had no file. Pages are matched
   by URL path; a site whose router serves another file at `/` (alexsceramics.com serves editions.html) needs
   its layout patched instead.
4. **runbook** (Wix, Squarespace, Shopify) writes the exact steps and the exact text to paste. Our browser
   agent (ego-browser) carries them out, signed in as ZeroSum. Shopify also gets `snippets/zs-aeo.liquid`,
   pushed to a duplicate theme with the Shopify CLI and checked on the preview before it is published.
5. **verify** fetches the live site (or `--base <preview>`) and checks every fix is served. Items a
   platform cannot do are skipped, not failed.

### Access: the client's only step

| Platform | What the client does | Role |
|---|---|---|
| Wix | Settings > Roles & Permissions > invite ZeroSum's email | Website Manager (Admin (Co-owner) if Custom Code is locked: confirm) |
| Squarespace | Settings > Permissions & ownership > invite ZeroSum's email | Administrator (code injection is admin-only; needs a paid plan, Core or above: confirm) |
| Shopify | Approve our collaborator request (Settings > Users > Collaborators) | Themes, Pages, Online Store preferences |
| Static / custom | Add ZeroSum to the repo, or send an export | Write access to the repo |

ZeroSum's own account is signed in by a person in ego-browser; agents never type passwords.

### What each platform can and cannot take

| Fix | Static | Shopify | Wix | Squarespace |
|---|---|---|---|---|
| Site JSON-LD (Organization, WebSite) | head block | theme snippet | Custom Code, head, all pages | Code injection, header |
| Page JSON-LD (WebPage, breadcrumbs, FAQ) | head block | snippet, by path | Advanced SEO > Structured data markup | Page header code injection |
| Canonical, Open Graph, author | head block | snippet | Advanced SEO > Additional tags | Page header code injection |
| llms.txt | file | confirm method (new) | confirm a setting exists | SEO panel > LLMS.txt (7.1, July 2026: confirm) |
| robots.txt | file | theme template | Robots.txt Editor | not editable |
| Sitemap lastmod | file | automatic | automatic | automatic |
| Feed | file | blog Atom feed | Wix Blog RSS | blog RSS |
| Markdown twin | file | app proxy (later) | not possible | not possible |

**AI crawlers: allowed by default.** ZeroSum's default is to allow every known AI crawler, because more AI use
means more reach. The audit labels each bot "answer" (fetches pages to answer and cite: OAI-SearchBot,
ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, plus Googlebot and Bingbot) or
"training" (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot, Bytespider) and names any blocked
answer bot. Every runbook checks the platform's own switch first (Squarespace Settings > Crawlers, Wix's AI
crawler setting, Shopify's robots.txt.liquid). The owner may still choose to block training bots.

**Scored on what the platform allows.** `plan --platform squarespace` leaves out the checks that platform
blocks (`zs_aeo_fix/platform.py`), prints the score on what it allows, and lists the blocked fixes with the
offer to move the client to a site we build (Launch Kit), where every fix is possible.

"Confirm" items get checked on the first client of that platform, and this table and
`zs_aeo_fix/adapters/hosted.py` are corrected then.

Next: an executor that drives the runbook steps in ego-browser (today the agent follows `runbook-<platform>.md`),
a client report from `zs_aeo compare` plus `verify`, and our own Shopify app (theme app extension and an app
proxy for llms.txt and markdown twins) so Shopify needs no theme edits at all.

## Growing visibility after the fixes (ZAB-123)

```bash
python3 -m zs_aeo_fix gaps    --facts f.json --track t1.json --track t2.json --winners 2 --out gaps.md      # ZAB-125
python3 -m zs_aeo_fix sources --facts f.json --track t1.json --track t2.json --read 3 --out sources.md      # ZAB-126
python3 -m zs_aeo_fix measure --facts f.json --track <every run> --audit <every audit> --out report.md       # ZAB-131
```

- **gaps**: every tracked question the business does not win (visible and cited) on some engine. Category
  questions become page briefs: who wins, what the cited winning pages cover (`--winners N` reads them,
  read-only), the client's closest page to extend, the approved facts that fit and the facts to ask the owner
  for. The copy step (`engine aeo`) writes, the owner approves, the fix tool publishes, tracking reruns.
  Branded losses are entity problems and go to `sources` instead.
- **sources**: the third-party sites the engines cite, split into "about you" and "your category", each with
  an honest action by kind (forum, video, social, reviews, marketplace, reference) and lookalike domains
  flagged. The facts check reads branded answers (and, with `--read N`, the top source pages) for denials,
  another email or phone, and prices the facts file does not state (`prices` in the facts file).
- **measure**: per run date and engine, the share of answers where the business is visible, cited or denied
  (category and branded apart), questions newly won and lost since the last run, audit scores, and alerts for
  wrong facts. Search clicks and AI referral visits join from CSV exports:
  `--search [NAME=]queries.csv[@YYYY-MM-DD]` (Search Console or Bing Webmaster, Performance > Queries or
  Pages) and `--referrals sources.csv[@YYYY-MM-DD]` (any analytics export with a source or referrer column;
  ChatGPT, Perplexity, Gemini, Claude, Copilot and others are counted). The date is the end of the period; a
  date in the file name works too. What is not given is reported as not connected, never as zero. Visits
  are counted from a Sessions, Visits or Entrances column only (an export with only Views or Users is refused),
  and only referral traffic when the column carries a medium. A count that is not a whole number (`N/A`,
  `1.234`), or a row with more fields than the header, stops the run and names the row. A Total row is left out.

- **index** (ZAB-129): `index key` makes an IndexNow key, `index ping --bundle b --key k [--send]` tells the
  IndexNow engines which pages changed (every page on a first build), `index report --bundle b` lists inbound
  internal links per page, speed and the Search Console and Bing Webmaster steps. Speed uses PageSpeed
  (field data from real Chrome users; `ZS_PSI_KEY` lifts its quota) and falls back to Lighthouse on this
  machine (`npx lighthouse`, pinned, needs Chrome; lab score only) when PageSpeed refuses, returns no
  result, or with `--speed-local` (which stops with an error when `npx` is missing). `npx --yes` downloads
  Lighthouse and its dependencies from npm when it runs.

### Weekly run (our own sites)

`scripts/weekly.sh [slug...]` (default `braindead zerosumsolutions`) tracks each slug's prompts
(`tools/aeo/configs/prompts-<slug>.json`) on the lanes this machine has (`claude`, `claude_web`; set
`ZS_WEEKLY_LANES`), then writes `measure-<date>.md` from every run so far into
`~/zs-evidence/aeo/clients/<slug>/runs/<date>/`. Console and analytics exports dropped in
`clients/<slug>/inputs/` as `search-google-<date>.csv`, `search-bing-<date>.csv` or `referrals-<date>.csv` join
the report. Google AI Mode, ChatGPT and Gemini run on the Studio (SS-005, SS-045); copy their track files into
the slug's runs folder and the next report includes them. `scripts/com.braindead.aeo-weekly.plist` runs it
Mondays at 07:00 (install steps in the file).

Braindead's config sets `"ambiguous_name": true`: the bare word "Braindead" also names the Brain Dead apparel
label, so only `gobraindead` and the domain count as a mention, and the bare name is reported as weak.
- **feed** (ZAB-128): `feed --facts f --products products.json --out feed.xml`, a Google Merchant feed from
  owner-approved products. ChatGPT shopping accepts the same format once the merchant is onboarded.
- **profiles** (ZAB-127): `profiles --facts f --out kit.md`, the Google Business Profile, Bing Places and Apple
  Business Connect fields from the facts file, the access step, monthly upkeep and the missing facts.
- **video** (ZAB-130): `video --facts f --video video.json --out v.json`, a question-led YouTube title, a
  description that opens with the approved answer, chapters, and VideoObject markup with key moments.
- **services** in the facts file (ZAB-132) become Service nodes with prices and a booking action in the bundle.
  Plan: `docs/agent-readiness.md`.

## What it does

- **jsonld** (ZAB-153) prints a schema.org `Organization` or `LocalBusiness` block from verified facts. A field is written only when its entry in `facts.json` states the exact `value`, a `source_url` and a named `confirmed_by` (placeholders such as TBD, unknown, n/a, `?`, `-` do not count); anything else is left out and named on stderr. Values from `zs_aeo homefacts` are never written: when a confirmed entry has no `value`, the candidate is shown on stderr as a suggestion ("confirm by adding value"). `openingHours` (schema.org form, `Mo-Fr 09:00-17:00`) and `priceRange` are written only for `LocalBusiness`. `--out` is refused inside a git checkout. Input shape: `tests/fixtures/facts.example.json` (invented data). Fields: name (required), url, description, logo, telephone, email, address (text or PostalAddress object), openingHours, priceRange, sameAs. `--script` wraps the block in a `<script>` tag.

- **plan** writes a work order in markdown:
  - First, any pages the audit found not live (needs the not-live check in tools/aeo, PR #12). The owner decides on those before anything else.
  - Then every failed check from `zs_aeo_fix/playbook.py`, most points lost first. Each one has steps, who does it (agent, owner, or agent drafts and owner approves), a time estimate and a starting snippet.
  - Off the site: the sources the engines cite on branded questions, which is where they learn about the business. And the sources that win the category questions.
  - Every branded answer, for the owner to check for wrong facts.
  - A close-out step: rerun the audit and tracking, and write up before/after numbers with the real hours. The owner approves the exact copy before anything is published or sent.
  - Every `--track` file must carry the audited site's `domain`; a track of another site, or one with no domain, stops the plan with an error. `--out` must not be the audit or a track file (checked after resolving paths, symlinks and hard links).
- **llms** drafts `/llms.txt` from the live sitemap: a heading, the home description, one line per live page. It leaves out noindex pages and pages whose final URL differs from the listed one, with or without PR #12 in tools/aeo. Add `--audit <audit.json>` to also leave out pages the audit classified as hidden, moved, noindex, missing or error; with PR #12, tools/aeo's own not-live check applies too.

## Rules the playbook keeps

- Use only facts the site already states or the owner confirms. Never invent prices, policies or claims.
- The owner approves any visible copy before it goes live.
- Off-site work is corrections and honest listings only: no fake reviews, and no posts that hide who wrote them.
- The time estimates are first guesses. Replace them with the timings from the first sprints (alexsceramics.com).

Example: `examples/alexsceramics-work-order-2026-11-20.md`, built from the Nov 19 baseline (PR #11) and the not-live check (PR #12).
