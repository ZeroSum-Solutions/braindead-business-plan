# Camoufox Google capture (ZAB-140, spec 2.1)

Anonymous capture of Google AI Overview and AI Mode answers, Places and ordinary results. Decision D1: automated,
anonymous, 30 queries a day (at most 60 after clean days), no proxies, stop at the first CAPTCHA, never in ZSB,
never resold.

Both commands run from `tools/aeo` (`cd ~/projects/braindead-business-plan/tools/aeo`):

```bash
python3 -m zs_aeo evidence init                      # once
~/.local/share/uv/tools/camoufox/bin/python camoufox/google_capture.py --job job.json --run-dir <evidence run dir>
```

The script starts its own headless Camoufox and closes it when it ends. It does not use `camoufox-session` or
`CAMOUFOX_WS`: only a browser it launches itself carries the no-proxy preference.

`job.json` shape: spec 2.1 (`job_id`, `priority`, `cell`, `run`, `surfaces`, `prompts`). Prompt ids are unique and
match `[a-z0-9-]+` (or are integers). `job_id` matches `[A-Za-z0-9][A-Za-z0-9._-]*`; `surfaces` may be omitted (both surfaces) but not empty; a `local` or `local_named` cell needs a non-empty `city` and `region`; a present `cell.kind` must be `local`, `local_named` or `maker`. The run dir comes from `zs_aeo.evidence.open_run`. Output:
`raw/<surface>-run<n>.json` (rewritten after every query), `shots/<surface>-run<n>/<id>.full.png` and `.crop.png`, `raw/<surface>-run<n>/<id>.html` and `observations.jsonl` in the evidence
store, never in git. Run the same command again on the same run dir to resume: only a query whose SCORED observation (`answer`, `no_ai_overview`,
`location_mismatch`), raw-summary row, saved screenshot and saved html all exist is skipped; anything less is captured again; blocked, incomplete, consent and CAPTCHA rows are retried. An unreadable
`observations.jsonl` or raw file stops the job before any grant. SIGTERM closes every open grant and stops.

Cell kinds (the location rule). `local`: the capture asserts the place. The Google location label must name the cell's
city and region, or the row is `location_mismatch` (an empty label counts as a mismatch). `local_named`: for a city cell
captured from outside that city (the Studio's label is "Los Angeles, CA", or empty on AI Mode). The location is never
asserted: every row stores Google's label in `location_label` (an empty string when the page names none) and `location_ok`
is true. The prompts carry the city instead: `validate_job` (so `queue add` and the drain agree) refuses a `local_named`
cell whose prompt of type `category` does not name the city and the region. A prompt of type `branded`, listed in
`NAMED_EXEMPT_TYPES`, is exempt; a prompt with no type counts as `category`. The city matches as whole words ("Port" is not
"Portland"). The region matches as the full state name ("Oregon") or as the state code right after the city ("Portland,
OR"); a code elsewhere never counts, because "or", "in", "me", "ok" and "hi" are English words. The city's own words do
not name the region ("Oklahoma City" alone is refused). A Places block is expected for `local` and `local_named`
(`zs_aeo.google.places_expected`). `maker`: no place. Any other kind is refused.

Rules:
- Never signs in. Every query opens a new context with no storage state, no cookies and no downloads (R1).
- No proxies: the browser starts with the proxy off, and the script refuses to start when `HTTP_PROXY`,
  `HTTPS_PROXY` or `ALL_PROXY` is set (any case).
- Every query first takes TWO grants from `zs-google-budget take --wait`, before its page load: the grant for the
  page, and a spare for a JS-check reload. A row therefore costs 2 grants. Exit 75 on either take is a refusal (job
  stops, no row, no query; the first grant closes as `error`); any other failure stops the job with exit 1. One grant
  allows one navigation: later top-level navigations are aborted and the row is `incomplete`. A spare that no reload
  used closes as `error`; no grant stays open on any return path. Expand controls are buttons inside the answer block, never links.
- A CAPTCHA (`/sorry/`, 429, a reCAPTCHA iframe, the captcha form, "unusual traffic") closes the grant with ONE call,
  `done --outcome captcha` (it records the stop and sends the alert; `trip` runs only if that call fails). The
  grant is closed before any evidence is written; each write is separate and best-effort, and a confirmed stop
  still exits 75 when a write fails. Structure decides: the "unusual traffic" and consent phrases count only when
  the page has no `#search` or `#rso` results container. Any other 4xx, a 5xx, no response or a redirect to `accounts.google.com`
  writes the row and exits 75 without tripping. The page is re-checked after every expand click.
- A consent wall is not clicked through. A failed expand click, a blocked navigation or an answer that never stops
  streaming is `incomplete`. `no_ai_overview` needs all three: the Overview surface, a SERP container on the page
  (`#search`, `#rso`, `#rcnt` or `#center_col`) and no answer block. A blank page, an error page or an AI Mode page without
  an answer block is `incomplete` with `tag: "no_results"`. Known gap: a shell that pre-renders an empty `#search` still
  passes the SERP check; the parser rejects it. The real zero-result page shape has not been observed.
- An expand click is `clicked` only when it worked. Google collapses the Overview with CSS, so the answer text is the same
  collapsed and expanded and its length proves nothing. Only the control bound to the answer block (`aria-controls` points at
  it) proves a click by its `aria-expanded`: a flip from `"false"` to `"true"` is success, and one that stays `"false"` is `failed`
  even if the text grew. Any other control proves nothing by its flag, in either direction: it counts only when the
  answer's text or rendered height grew. Height is measured on the answer block and on the bound control's target, each
  element once and no ancestor. The bound expander is clicked first; an in-block "Show more" only when no bound expander is
  visible. A click that changes nothing is `failed`. At the last read, a bound expander that still says
  `aria-expanded="false"` makes the row `incomplete` with `tag: "collapsed"` (the parser's `overview_expander` rule).
- Two unscored rows (`incomplete`, `consent_wall` or `location_mismatch`) in a row on the same surface stop the job (exit
  1). The count is per surface, so an AI Mode answer does not reset the Overview count. `location_mismatch` stays a scored
  state for resume. `raw-mode.json` has an empty AI Mode location label, so a local-cell job that includes AI Mode may now
  exit 1 after two prompts. That is the correct fail-closed result.
- Every row carries `url`, the page the browser ended on, and so does its observation line: a JS-check shell or a redirect
  shows there.
- Google runs use `/Users/zerosum1/bin/zs-google-budget` (never PATH) and refuse the test-only variables, even when empty (`ZS_GOOGLE_BUDGET_*`, `ZS_CAPTURE_*`). `--search-url` accepts only
  Google or a plain loopback `http` URL, and a loopback run needs an isolated `ZS_GOOGLE_BUDGET_DIR` and
  `ZS_AEO_EVIDENCE`. Tests use local HTML files; none touches Google.

Exit codes: 0 done, 75 budget, CAPTCHA, block or sign-in stop, 2 bad arguments, 1 other failure.

Google's JS-check page (a noscript refresh to `/httpservice/retry/enablejs`, then a script reload of `/search`) is
followed: the guard lets at most 1 extra top-level navigation through, only to the same host's `/search` with the
granted `q` or to the enablejs path, and everything else is aborted. The extra navigation is a second request, so it takes
its own grant, and that grant is already held: the row took two before its page load, so the reload goes out at once.
Taking it at the reload held the request for the budget gap (20 to 40 s), and Google answers a held reload with a second
shell: the limit is between 26 and 39 s, measured 2026-11-28 (five real captures: holds of 24.3, 24.4 and 26.3 s gave
the real page, 39.4 s twice gave a second shell, row `blocked`). When the reload arrives, the first grant closes as
`error` and the spare pays for it; with no reload the spare closes as `error` (on 2026-11-28 evening every real capture
drew 2: the JS-check shell, then the reload). Carrying an unused spare to the next row is not done. The reload must keep the surface: a `/search` hop whose `udm` differs
from the granted URL is aborted with no grant, and an AI Mode page that ends without `udm=50` is `incomplete` with
`tag: "surface_mismatch"`. The guard closes on the first top-level navigation, so a second one needs the spare grant even
while `goto` is still waiting; a third is aborted. A row never ends with a request that has no grant. The page is judged by the HTTP status of the latest top-level
document response (the reload's own), not the first. If the page is still the JS-check page
afterwards, the row is `blocked`: exit 75, no budget trip. The page counts as the JS-check page when it shows a visible
enablejs link, or when it is the shell as it looks with JavaScript on: a `<noscript>` refresh to enablejs, no `#search` or
`#rso`, and an empty body (a real results page carries the same noscript, so the noscript alone is no signal).

The answer block is the AI Overview container only: the visible "AI Overview" heading inside `#rcnt`, `#center_col` or `#search`
(not the nav), climbed and widened but never into an ancestor that holds `#rso`, `#searchform`, a navigation role or
two linked `h3` results, and its text must start with "AI Overview". If a heading exists but no such block does, the row
is `incomplete` with `tag: "unbounded"` (not `no_ai_overview`). "Show all related results" is not an expander.
