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
