# Google capture fixtures (SS-013, ZAB-141)

Scrubbed copies of real Google result pages, captured anonymously with the Camoufox lane (`camoufox/google_capture.py`)
on 2026-11-28. They exist so the parser (`zs_aeo/google.py`) can be tested without touching Google.

These queries are generic. No prospect or client cell was captured (R7).

| File | What it shows |
|---|---|
| `overview-expanded.html` | AI Overview, expander `aria-expanded="true"`, several sources |
| `overview-collapsed.html` | AI Overview with the "Show more AI Overview" expander still `aria-expanded="false"` |
| `overview-places.html` | AI Overview plus the Places block in `#rso` |
| `overview-heading.html` | The "AI Overview" heading with no answer body (capture state `incomplete`, tag `unbounded`) |
| `no-overview.html` | A results page with no AI Overview (`no_ai_overview`) |
| `ai-mode-citations.html` | AI Mode answer with 7 source chips (more than 3 citations) |
| `captcha.html` | **Hand-written** from the structure of Google's `/sorry/` page (form `#captcha-form`, `g-recaptcha`, the "unusual traffic" text). It is not a capture: no live CAPTCHA was triggered and none must be provoked to make one. It holds no remote script or image. |
| `raw-overview.json`, `raw-mode.json` | Capture rows in the shape `import-ui` reads, rebuilt from an allowlist of keys (fixture-owned `id`, `q` and `html`; no shot paths, errors or unknown keys). `html` is relative to this folder; `text` is the visible text of the scrubbed page |
| `prompts.json` | The prompts for those rows |

## How they were made

`camoufox/scrub_fixture.py` trims each page to the parser's structure (the answer block, its expander, `#rso`, the Places
block) and rebuilds the DOM from an allowlist. It replaces business names, people's names, phones, addresses and every
non-google.com URL host with invented `.example` values. Platform names (YouTube, Reddit, Instagram and so on) stay as
plain words, but their hosts become `.example`. Source titles became "Example source title N".

One URL policy covers text and attributes: Google pages keep only `/search` (with the fixture query) or the site root; `/goto` and `/url` links become invented `.example` addresses; `/aclk`, `/maps/place`, `data:` and protocol-relative links are dropped or mapped to `.example`. Free-form attributes (`title`, `alt`, `data-*`) are dropped, video labels lose their title and channel, and `id` / `aria-controls` values are remapped together. Nothing is written unless every leak check passes.

The unscrubbed originals and the private real-to-invented name map stay in the evidence store, outside git
(`~/zs-evidence/aeo/`). `tests/test_fixture_scrub.py` checks that every host is google.com (or a subdomain, or
gstatic.com) or ends in `.example`, and that no phone number survives.
