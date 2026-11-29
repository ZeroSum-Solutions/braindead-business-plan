# tools/aeo-report: the free AI Visibility Check (ZAB-144, spec SS-016)

`python3 -m zs_aeo_report check` turns two derived Google runs and one subject file into a one-page free AI Visibility
Check for a business owner: `check.json` (a `zs.aeo` envelope of kind `check`), `check.html` and, with `--pdf`,
`check.pdf`. Five gates refuse any page that is not provable. Stdlib only; it imports `tools/aeo` (`zs_aeo`) by path
and changes nothing there.

```bash
cd tools/aeo-report
python3 -m zs_aeo_report check \
  --subject <cell dir>/subjects/<subject>.json \
  --runs <derived run 1> <derived run 2> \
  --out <folder outside any git work tree> [--pdf] [--named-homefacts <file> [<file>]] [--force]
```

Exit codes: `0` the check was written; `1` a gate refused it and `--out` holds only `rejected.json`
(`{"gates": [{"gate", "where", "reason"}]}`); `2` `--out` or the evidence store was refused and nothing was written.

## Inputs

- **Derived runs** (`zs.aeo.derive/1`): `derive.json` plus `<subject>/google_ai_overview.json` and
  `<subject>/google_ai_mode.json`. `derive.json` binds the folder to one sealed run: `source_run`
  (`evidence://aeo/prospects/<cell>/runs/<date>/<run_id>`) and `source_manifest_sha256`. Both runs need the same
  `job_id` (never null), cell and Studio region, and `run_no` 1 and 2. An empty Studio region does not refuse the
  check: the absence sentences are left out and each pair records `no_studio_region` (zab-master ruling, which wins
  over C6).
- **Sealed runs** in the evidence store (`ZS_AEO_EVIDENCE`, default `~/zs-evidence/aeo`). The builder reads them only.
- **Subject file**: `subject`, `cell`, `name`, `domain`, `aliases`, `weak_aliases`, `competitors`, `branded_prompts`
  (2 ids), `facts.price|hours` (`quote`, `source_url`, `ai_quote`; a person supplies them) and `homefacts`.
- **`--named-homefacts`** (at most 2): a `zs_aeo` homefacts object with one more key, `name`: the business it
  belongs to. The name must be one that a used answer named. Without it, the other columns read "not checked".

## What the builder checks

Nothing a gate relies on comes from a derived file alone. For each of the 24 used rows (4 category searches and the
subject's 2 branded searches, on 2 surfaces, in 2 runs) it:

1. hashes every file of both sealed runs both ways against `manifest.json` (and runs `evidence.verify` only when the
   run already has a `.lock`, because `verify` creates one otherwise);
2. reads the raw row and its page, screenshot and crop after a hash check, and the last observation for the row;
3. parses and scores the row again with `zs_aeo.uiimport` and `zs_aeo.track`, and refuses a derived row that differs;
4. takes the Studio date from `captured_at` in America/Los_Angeles, never from the process timezone, a folder name or
   a surface file's `date`.

| Gate | Refuses |
|---|---|
| `verbatim` | a quote that is not an exact substring of the sealed answer (highlight markers included), a Places name not in the sealed Places block, a lead `ai_quote` that no sealed branded answer holds, any file whose hash differs from the manifest, a screenshot that is not the sealed PNG |
| `two_run` | run 2 starting on a Studio date that is not later than the last date of run 1 (both dates named), and a prompt and surface captured on the same date in both runs |
| `claim_lint` | the words rank, revenue, guarantee, never, always and wrong (and their forms) in builder text of the page and of `check.json`; "wrong" passes only beside a confirmed flag, which this builder never writes |
| `one_page` | a page wider than its sheet (the printer would shrink it to fit), a PDF of more or fewer than 1 page, or a PDF that could not be printed or counted |
| `no_error_rows` | a used row whose capture or parsed state is not `answer` or `no_ai_overview`, or that has a captcha or an error. A bad row in an unused search does not count |

Other refusals use the gate names `input` (a malformed or inconsistent input), `sealed_run` (a run changed during the
build), `contract` (the envelope did not validate, or its status is not `ok`) and `builder` (an unexpected error).

## The page

Order (C11): the lead (two verbatim quotes, Google's and the site's, with sources), who the 4 category answers named,
site facts beside the named businesses, one cropped dated screenshot, one next step, and the footer (method, dates,
"Dated sample, answers change." and the rights line). Design: the Test 1 report's tokens, fonts and components
(`research/09-opportunity-scan/tests/aeo-audit/src/build_report.py`), copied into `zs_aeo_report/tokens.css`. Two
changes, both from C10: the sheet has no fixed height and no `overflow:hidden`, so an overflow makes a second page
for the one-page gate to refuse, and the footer sits in the flow.

- **Absence sentence**, at most one per surface, fixed wording: "In two expanded Google searches run from
  {studio_region} on {date1} and {date2}, these businesses appeared: {names}. {brand} did not appear." It prints only
  for a category search answered in both runs, with the Overview expanded, the Places block present where the cell
  expects one, at least one business named, a Studio region, and no trace of the brand in the answer, Places names,
  links, organic results or page text. `check.json` lists every pair with its reasons.
- **Marketplaces and directories** are never listed as competitors (`payload.not_competitors`).
- **Lead**: price, then hours; shown only with a site quote and its URL and a Google quote. Otherwise `lead` is null
  and `lead_skipped` is `no_site_quote` or `no_ai_quote`. The flag stays `unconfirmed`.
- **Highlight markers** (`[Highlight start]`, `[Highlight end]`): a quote is verified raw, then the markers are removed
  for display. `payload.display.highlight_markers_stripped` records it.
- The subject slug is never printed.
- **Location label** (`local_named` cells only). The zab-master ruling of 2026-11-28, word for word; it replaces the
  C5 words "in the dated row caption" for the table lines:

  > - Print "Google showed: <label>" once in the surface column header when every line in that column has the same
  >   label. Print it on a line only when that line's label differs from the header. An empty label prints as a
  >   stated value (for example "Google showed: no location"), never as nothing.
  > - The screenshot caption keeps "Studio date <date> · Google showed: <label>" as now.
  > - Keep the one-page gate. A local_named check must fit on one page with real 16-line data; add a test with the
  >   longest realistic label and with two different labels in one column.

  When a column's lines do not all share one label, its header prints the label most of them share (on a tie, the
  one met first: run 1, the first search), so only the lines that differ print theirs. An empty label prints as
  "no location". A recorded label keeps its own case and normal letter spacing inside the mono header and date tag,
  as in the screenshot caption. `check.json` records it in the named section as `location_labels`
  (`{no_location, headers: [{surface, location_label, every_line_same, lines_with_own_label}]}`) and on each line as
  `label_on_line`. Measured at print size (sheet height against the 1,056px page): `local` 989px; `local_named` with a
  21-character label 1,001px; with the longest realistic label (46 characters) on every line 1,013px, with one line
  under a second long label 1,025px, and with two such lines and one empty label in one column 1,044px. When all of
  run 2 carries another label (4 of 8 lines in each column print it): 1,045px with a 24-character second label, and
  1,069px with two 46-character labels, which the one-page gate refuses. These lines name at most 3 businesses; a
  line with more names wraps and uses the margin.

## check.json

The envelope comes from `zs_aeo.contract.envelope` through one function, `check.wrap_envelope`. The payload keys:
`check_version`, `sections` (in page order: `lead`, `named`, `site_facts`, `screenshot`, `next_step`, `footer`),
`lead` and `lead_skipped`, `lead_considered`, `absence`, `not_competitors`, `display`, `rows`, `gates`, `cell`,
`studio_region` and `provenance` (per run: folder, run id, manifest SHA-256, cell, capture dates, derived folder and its
hash; the subject file and its hash; `input_digest`). The footer section keeps the method and rights lines as
`{template, values or sites, sentence}`, and the named section keeps each printed absence sentence as
`{surface, prompt_id, sentence}`, so recorded data never sits inside builder text. Before anything is stored, the
text of `check.json` is read back and checked with `zs_aeo.contract.validate(doc, kind="check")`; only an `ok`
envelope is stored.

`input_digest` is the SHA-256 of the compact JSON array `[derive 1, derive 2, manifest 1, manifest 2, subject,
sorted named homefacts]` of SHA-256 hex values; the contract turns it into `idempotency_key`.

Claim lint skips the values (never the keys) under these data keys: `quote`, `ai_quote`, `display_quote`, `name`,
`names`, `q`, `location_label`, `labels`, `url`, `source_url`, `domain`, `brand`, `studio_region`, `sentence`,
`storage_key`, `source_run`, `run_folder`, `derived_folder`, `subject_file`, `input_file`, `sha256`,
`manifest_sha256`, `derive_sha256`, `idempotency_key`, `input_digest`, `job_id`, `id`, `prompt_id`, `run_id`,
`git_sha`, `captured_at`, `city`, `region`, `ld_types`, `files`, `sites`, `cell_id`. A `sentence` is a fixed template
filled with recorded data; the template itself is linted. In the HTML every recorded value sits in a `data-src` span
and is skipped the same way, including the region, domains and dates in the footer.

## Rules it keeps

- `--out` must be outside every git work tree (R7), outside the sealed and derived run folders and the store's
  `runs/` and `derived/` folders, and hold nothing but check outputs; an existing check needs `--force`. The build
  runs in a temporary folder inside `--out`; files move in only after every gate passed.
- The sealed runs stay as they were: same files, bytes, modes and mtimes, and no new `.lock`.
- `--pdf` prints a local `file://` page with agent-browser in its own session and closes it. Before printing it
  checks, at a 1,000px viewport, that nothing reaches past the sheet, so the PDF prints at 100%. Nothing goes to the
  network but the page's font request.
- The next-step sentence is a draft for Devin and Meagan to review before any send; `check.json` records that and
  the page marks the section `data-review="next-step"`.

## Tests

```bash
cd tools/aeo-report && TZ=UTC python3 -m unittest discover -s tests -t .
```

The fixtures (`tests/fixtures`) are invented: the `fixture-cell` cell, `.test` domains, no real business. Rebuild them
with `python3 tests/fixtures/make_fixtures.py`; tests build other variants (cell kind, Studio region, renamed texts,
location labels) in a temp folder.

The real-printer test (`RealPdfTests`: a `local_named` check with the longest realistic label, two labels in one
column and an empty one, printed on one page) needs agent-browser and pdfinfo, so it runs only on request; CI skips it:

```bash
cd tools/aeo-report && ZS_AEO_BROWSER_TESTS=1 TZ=UTC python3 -m unittest tests.test_check.RealPdfTests
```
