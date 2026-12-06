# zs_aeo.derive — scoring import (ZAB-169)

`python3 -m zs_aeo.derive` reads one sealed capture run, or every sealed run of one queue job. It splits the run per
subject and scores each subject's rows with the existing parser (`uiimport.load_ui_rows`) and scorer (`track.ui_rows`).
Then it writes derived track files in the shape `zs.aeo.derive/1`. The sealed run is only read. The output goes outside
the run, outside every `runs/` folder and outside git. ZAB-144 reads this output.

Stdlib only. Code: `zs_aeo/derive.py`. Tests: `tests/test_derive.py`. Fixture: `tests/fixtures/derive/`.

## Command

```
python3 -m zs_aeo.derive (--run <sealed run dir> | --job <job_id>) --cell-dir <cell dir>
                         [--out <derived root>] [--force] [--dry-run]
```

| Option | Meaning |
|---|---|
| `--run <dir>` | One sealed run folder: `<cell dir>/runs/<date>/<run_id>`. |
| `--job <job_id>` | A queue job id (no `-r<n>` suffix). Imports every sealed run of that job under `<cell dir>/runs`, in run order. |
| `--cell-dir <dir>` | `<evidence root>/prospects/<cell>`. It holds `cell.json` and `subjects/`. |
| `--out <dir>` | The derived root. The tool adds `<run_id>/`. Default: `<cell dir>/derived`. |
| `--force` | Rebuild a derived run that exists. The rebuild goes through staging and is byte-identical when the inputs did not change. |
| `--dry-run` | Print the plan (target, job, run, capture dates, studio region, rows per subject and surface) and write nothing. |

The evidence root comes from `ZS_AEO_EVIDENCE` (as for every `zs_aeo` command). Exit codes: **0** ok or skipped;
**1** refusal or error (nothing written, staging removed); **2** usage (argparse), including an empty or blank
`--run`, `--cell-dir` or `--out`.

`add_arguments(ap)` and `main(args)` follow the `queue.py` pair, so a later slice (ZAB-161b) can register `derive` in
`cli.py` without a rewrite. This slice does not register it.

Example, on a scratch store built from the fixture (`tests/fixtures/derive/build_store.py <empty dir>`):

```
ZS_AEO_EVIDENCE=<scratch>/ev python3 -m zs_aeo.derive --run <scratch>/ev/prospects/fixture-la-pottery/runs/2026-11-30/<run_id> \
    --cell-dir <scratch>/ev/prospects/fixture-la-pottery --out <scratch>/ev/prospects/fixture-la-pottery/derived
```

## Shape `zs.aeo.derive/1`

### Synthesis 2B, word for word (brief 6.1)

```
<evidence root>/prospects/<cell>/derived/<run_id>/
  derive.json
  <subject>/google_ai_overview.json
  <subject>/google_ai_mode.json
```
- `derive.json`: `schema` ("zs.aeo.derive/1"), `cell` (id, kind, city, region), `job_id`, `run_no`, `run_id`, `source_run` (`evidence://aeo/prospects/<cell>/runs/<date>/<run_id>`), `source_manifest_sha256`, `capture_dates` (Studio dates, one or two), `studio_region`, `producer`, `subjects`.
- Each surface file has the `track.save` shape. `date` is the capture date. Each row adds `captured_at`, `shot`, `crop`, `html`, `location_label`, `places` and `named` (`[{name, source, tag, quote}]`, tag is `business`, `marketplace` or `directory`).
- The builder resolves `source_run` against the evidence root (`ZS_AEO_EVIDENCE`). It reads the sealed `manifest.json`, `observations.jsonl` and `shots/` for the verbatim gate and the screenshot hash. It never writes there.

### Added by the master rulings (2026-11-28), part of `zs.aeo.derive/1`

- `derive.json` also holds `studio_region_source`: `run`, `config` or `none`.
- `capture_dates` is the sorted set of the Studio dates of the rows. A run can span two or more Studio days, with gaps
  (a run captured on drain day 2 and day 4). No date is invented between them.
- Every derived row carries `state`: the raw capture state, copied unchanged. A row carries `tag` only when the raw
  row has one, like `url`. `surface_state` and `error` stay as the scorer writes them.

### derive.json, as written

Keys in this order, JSON with `indent=1` and a final newline, no wall-clock value:

```json
{
 "schema": "zs.aeo.derive/1",
 "cell": {"id": "fixture-la-pottery", "kind": "local", "city": "Los Angeles", "region": "CA"},
 "job_id": "aeo-fixture0001",
 "run_no": 1,
 "run_id": "<HHMMSS-hex>",
 "source_run": "evidence://aeo/prospects/fixture-la-pottery/runs/2026-11-30/<run_id>",
 "source_manifest_sha256": "<sha256 of the manifest.json bytes>",
 "capture_dates": ["2026-11-30"],
 "studio_region": "Example City, CA",
 "studio_region_source": "run",
 "producer": {"name": "zs_aeo.derive", "version": "<zs_aeo.__version__>"},
 "subjects": ["alpha-sample-clay", "beta-placeholder-kiln"]
}
```

### A surface file, as written

`track.save(path, rows, brand, extra={"date": <date>})`: keys `date`, `brand`, `domain`, `lanes` (`{}` for the Google
surfaces), `summary`, `results`. Each row in `results` is a `track.ui_rows` row, then these keys, joined to the raw row
by `id`:

| Key | Value |
|---|---|
| `captured_at`, `shot`, `crop`, `html`, `location_label` | Copied as is (`null` when the raw row has no such key). `shot`, `crop` and `html` are paths relative to the sealed run folder. |
| `places` | `google.places(raw_row)`: `[{name, rating, reviews}]`, names stripped, malformed entries dropped. |
| `named` | `[{name, source, tag, quote}]`, below. |
| `named_review` | `[{name, source, quote, reason}]`, rule 5 and rule 8 below: candidates that are not in `named`, for a person to look at (the scored `competitors` field is not changed by them). `reason` is `case` or `weak_alias`. `[]` when empty; every row carries it, error rows included. ZAB-144 reads `named` and `named_review`, not the scored `competitors` field. |
| `state` | The raw capture state, unchanged. |
| `tag`, `url` | Only when the raw row has the key; copied unchanged. |

Folders are 0700, files 0600.

## Pins and rulings, word for word

Copied from the ZAB-169 brief (section 6.4, which holds the synthesis 2B text and the [pin] items) and from the
master's rulings of 2026-11-28. The master confirmed the pins; they are part of `zs.aeo.derive/1`. Where a ruling and
6.4 differ, the ruling wins: ruling (c) adds `state` and `tag` in spite of 6.4 "add no other field", and the list-detection
ruling replaces the "case-insensitive" pin for answer text (`tag` stays case-insensitive). Section and line
references (queue.py:57 and the like) point at the code as the brief read it.

### Brief 6.4

- CLI: `python3 -m zs_aeo.derive (--run <sealed run dir> | --job <job_id>) --cell-dir <cell dir> [--out <derived root>]
  [--force] [--dry-run]`. Provide `add_arguments(ap)` and `main(args)` like queue.py:1163-1179, plus a `__main__`
  block, so ZAB-161b registers `derive` in cli.py without a rewrite. Exit 0 ok or skipped; 1 refusal or error; 2 usage.
- [pin] `--out` is the derived root; the tool appends `<run_id>/`. Default `<cell dir>/derived`. `--dry-run` prints the
  plan (target dir, subjects, rows per surface, capture_dates) and writes nothing.
- Order: resolve the root (`evidence.root()`); `evidence.verify(run_dir)` must return [] (unsealed or mismatch: exit 1,
  nothing written); check `--out`; read and validate every input; build everything in a staging dir beside the target;
  write `derive.json` last; rename the staging dir into place. Any failure removes the staging dir and exits 1.
- Refuse `--out` when it, or any parent, is a run folder (holds `manifest.json`) or sits under a `runs/` folder of the
  store, or is inside a git work tree or a symlink (`evidence.check_root`, evidence.py:76-87). Create a missing `--out`
  with mode 0700 (`evidence.ensure_dir`).
- Idempotent: when `<out>/<run_id>/derive.json` exists and no `--force`, print "exists, skipped" and exit 0 with no
  byte or mtime changed. `--force` rebuilds through staging. No wall-clock value in the output, so a rebuild is byte-identical.
- Prompts [pin]: from `cell.json` of `--cell-dir`. `track.ui_rows` already turns a raw `q` that differs into a
  "prompt mismatch" error row. Per subject: category prompts plus the subject's `branded_prompts`.
- Scoring: per surface, `uiimport.load_ui_rows(surface, raw["results"], base=<run dir>, cell=raw["capture"].get("cell"))`,
  filter to the subject, then `track.ui_rows(surface, rows, prompts_by_id, brand)`. Keep every row: error, captcha,
  incomplete and no_ai_overview rows are written, not dropped (ZAB-144's gates need them). A cell.json surface with no
  raw file in the run is a refusal.
- Row additions, joined to the raw row by `id`: `captured_at, shot, crop, html, location_label` copied as is;
  `places` = `google.places(raw_row)`; `named` as below. Copy `url` when present (tolerate unknown keys); add no other field.
- Capture date: convert each row's `captured_at` (UTC, `...Z`) to a Studio date with `queue.STUDIO_TZ` (queue.py:57).
  Never slice the string: QA run 005010-af5476 sits in folder 2026-11-28 and its rows say 2026-11-29T00:50Z.
  `capture_dates` = the sorted distinct Studio dates of all rows in the run. [pin] A surface file's `date` = the latest
  Studio date of its rows. A row with no valid `captured_at` is a refusal.
- `cell` = `raw["capture"]["cell"]`; it must agree on id, kind, city, region with cell.json (else refuse). Do not check
  `kind` against a fixed list: ZAB-168 adds `local_named`.
- [pin] `job_id`, `run_no`: `run_no` from the raw file name (`-run<n>`, one n per run, else refuse); `job_id` from
  `out/job-run<n>.json` with the `-r<n>` suffix removed, or null when that file is absent (print a warning).
- `source_run` = `evidence://aeo/` + the run path relative to the root. [pin] `source_manifest_sha256` = SHA-256 of the
  `manifest.json` bytes. [pin] `producer` = `{"name": "zs_aeo.derive", "version": zs_aeo.__version__}`. [pin] `subjects`
  = sorted list of subject slugs (strings).
- [pin] `studio_region`: `capture.studio_region` from the raw summaries (all surfaces must agree); when it is "", use
  `<root>/config/studio.json`; when both are empty, write "" and print a warning.
- `named` [pin]: `source` is `places` (each `google.places` name; `quote` = that name exactly as in the raw row) or
  `answer` (only when `surface_state == "answer"`: a subject competitor (`brand.competitor_patterns()`), a Places name or
  a marketplace or directory name found in the raw `answer`; `quote` = the `split_sentences` sentence that holds it, and
  it must be an exact substring of the raw row's `answer`, else drop the entry). `tag`: `marketplace` or `directory`
  from two constant lists in derive.py (word-boundary, case-insensitive), else `business`. Never list the subject itself.
  Deduplicate on (name, source).
- `--job <job_id>` [pin]: scan `<cell dir>/runs/*/*/out/job-run*.json` for `job_id == "<job_id>-r<n>"`. Every match must
  be sealed and verify clean, else exit 1 and write nothing for any run. Zero matches: exit 1. Import in run order.
- Out of scope: cli.py registration, envelopes (`zs_aeo.contract`), the check gates, sealing any run, live queries.

### Master rulings in the brief (zab-master, 2026-11-28)

- New fact (2026-11-28): every live query drew 2 grants, so a day holds 15 queries and a 16-query cell
  run normally spans two Studio days. A run then has two capture dates. Each row keeps its own
  `captured_at` (UTC). The Studio date of a row is its `captured_at` in `America/Los_Angeles`.
- So a resumed run is the normal case, not an edge case. `capture_dates` lists every Studio date in the
  run, in order. Keep `test_resumed_run_lists_both_capture_dates`.
- Your pins (a) to (d), the `named` rule (source `places` or `answer`; the quote is an exact substring of
  the raw answer; tags from two constant lists) and carrying `url` when present: confirmed. They are now
  part of `zs.aeo.derive/1`. w-ZAB-144 reads this brief and codes to them, so put them in DERIVE.md word
  for word. If you must change one, tell zab-master first.
- studio_region: the fallback to config/studio.json is allowed. Add `studio_region_source` to
  derive.json with the value `run`, `config` or `none`. With `none`, write the files and print a warning.
- Row states after the ZAB-167 fix batch: a row can be `incomplete` (tags `collapsed`, `no_results`,
  `surface_mismatch`), `location_mismatch` stops a surface without a score, and `empty_row()` carries
  `"url": ""`. Carry the state and tags through unchanged. PR #34 lands on 2026-11-29 at the earliest:
  merge main before READY and run your suite again.

### Master rulings by message (zab-master to w-ZAB-169, 2026-11-28)

- (a) Accepted. `named[].quote` stays the exact raw substring, markers included. Derive strips nothing. I tell w-ZAB-144 to verify the raw quote against the sealed answer first and strip only the two exact marker strings for display.
- (b) Accepted as written: exit 1 and write nothing when a cell.json prompt has no row on a surface, a row id is duplicated or unknown, or the raw `engine` differs from the file's surface. Name the first failing row id and the reason in the error line. A row with state `incomplete` is still a row and does not trigger this.
- (c) Changed: add state+tag. Every derived row carries `state` (the raw capture state, copied unchanged) and `tag` only when the raw row has one, like `url`. Reason: the ZAB-144 gate must key on a field, not on the text of `error`. Keep `surface_state` and `error` as they are. List both keys in DERIVE.md as part of zs.aeo.derive/1 and add one test (state copied on an answer row, an incomplete row and a location_mismatch row; tag present only when raw has it). This ruling wins over 6.4 "add no other field".
- New fact for your capture_dates test: a run can span three calendar days with a gap (run B1 is captured on drain day 2 and day 4; another cell's run sits between). `capture_dates` is the sorted set of Studio dates of the rows, with no assumption that the dates are adjacent.

### Master ruling on list detection (zab-master to w-ZAB-169, 2026-11-28)

This ruling replaces the "case-insensitive" pin for answer text. `tag` stays case-insensitive.

- RULING, list detection: keep what you built. In the answer text, list names and Places names match case-sensitively with word boundaries; `tag` stays case-insensitive. Reason: a wrong name in a sales-facing check is worse than a missed lower-case one, and AI answers write brand names with capitals.

## Rules this slice adds (not in the brief text)

Each one tightens a pin above. Rule 5 is the master ruling on list detection (zab-master, 2026-11-28, above): it
replaces the "case-insensitive" pin for answer text; `tag` stays case-insensitive.

1. **Containment.** `--cell-dir` must resolve to exactly `<evidence root>/prospects/<cell>` and must not be a
   symlink. A `--run` folder must be `<cell dir>/runs/<date>/<run_id>` of that cell, and its manifest must name scope
   `prospects`, the cell, the run id and the date of its folders.
2. **Full branded set.** Each subject file's `branded_prompts` must be branded prompts of that subject in cell.json, and
   every branded prompt in cell.json must be in its subject's file. A missing branded row would otherwise vanish.
3. **Job file.** When `out/job-run<n>.json` exists, its `job_id` must end in `-r<n>` and its `run` must be `n`. A job
   file of another run number is a refusal.
4. **Inputs are re-hashed.** Each JSON input of the run is checked against its manifest entry as it is read (after
   `evidence.verify`), so a change between the verify and the read is a refusal.
5. **Answer detection.** In an answer, every finder is case-sensitive and uses word boundaries (a proper noun: "tie the
   knot" is not The Knot): a competitor's name or alias (the `brand.competitor_patterns()` pattern, compiled without
   ignore-case), a Places name, and a marketplace or directory name. A candidate that matches a verbatim sentence only
   in another case, and has no `answer` entry, is not named. It is listed in `named_review` as
   `{name, source: "answer", quote, reason: "case"}`; the quote follows the same verbatim rule as `named`. `named_review`
   is deduped on (name, reason). The scored `competitors` field is not changed: it stays case-insensitive and can
   disagree with `named`. A longer list name claims all its spans first, so "Amazon" inside "Amazon Handmade" is not a
   second entry. When a candidate qualifies for both review reasons (a weak alias matches it and it matches only in
   another case), `weak_alias` is the reason recorded.
6. **Competitor aliases.** A competitor found by one of its aliases is named by its canonical name (the key in
   `competitors`), as `citation.score_answer` counts it. The quote is the sentence that holds the alias, so it can lack
   the canonical name. A reader checks the quote against the sealed answer, never the name against the quote.
7. **Order and dedupe.** `places` entries come first, in Places order; then `answer` entries by sentence, then
   position, then kind (competitor, Places name, list name). The first sentence that names an entry gives its quote.
   Dedupe on the exact (name, source) pair: "Straße" and "Strasse" are two entries, and so are two spellings that differ
   only in case.
8. **Subject test.** A name is the subject when the subject's strong pattern (name and aliases) matches it or it holds
   the subject's domain as a host, in any case: no word character, dot or hyphen before it, and no word character,
   hyphen or `.<word>` after it. So "notalpha-sample-clay.example Studio" is not the subject. A name that the subject's
   weak aliases match is not named: it goes to `named_review` with reason `weak_alias` and the same source and quote.
9. **Interrupted import.** An empty target folder is a refusal unless `--force` is given. A target that is not derived
   output is a refusal even with `--force` (see Refusals).
10. **Name edges.** A hit from any finder is rejected when a combining mark (Unicode category M) touches the match:
    "Cafe" is not in "Cafe" plus U+0301. When a name starts or ends with a non-word character, the character beyond
    it must be whitespace, the text edge, or one of `. , ; : ! ? ( ) " '` or a curly quote: "C++" is in "Try C++ today."
    and not in "C+++ Studio".

## Refusals (exit 1, nothing written)

Every error line starts with `error:` on stderr and names the input and the reason. Warnings start with `warning:`.

**The run**
- `evidence.verify` is not clean: `run <dir> failed verify: run is not sealed`, `<file>: hash or size mismatch`,
  `<file>: missing`, `<file>: not in manifest`, or a path refused by `evidence.Run` (outside the root, a symlink, in git).
- Not `<cell dir>/runs/<date>/<run_id>` of the cell, or a manifest that does not match its folders.
- Raw files of no run number or of two (`needs raw files of exactly one run number`).
- A raw surface that is not in cell.json, or a cell.json surface with no raw file.
- An `out/job-run*.json` name that does not parse, a job file of another run number, a `job_id` that does not end in
  `-r<n>`, or a job file `run` that is not `n`.
- A JSON input that is not valid JSON or does not match its manifest entry.

**The raw summaries**
- `engine` is not the file's surface; no `capture.cell` or no `results` list.
- `capture.cell` differs from cell.json on id, kind, city or region. `kind` is not checked against a list.
- `capture.studio_region` is not a string, or the surfaces disagree on it.
- A row that is not an object; an id that is not a cell.json prompt; an id twice; a state that is not a known capture
  state; a `q` that is not a string; no valid `captured_at` (an ISO time with a zone).
- A cell.json prompt with no row on a surface (`no row for this cell.json prompt (partial run)`).

**cell.json and subjects/**
- cell.json unreadable or malformed: no prompts, a prompt without an id or question, a duplicate id, a type that is not
  `category` or `branded`, a category prompt with a subject, a branded prompt without a subject slug, unknown or
  repeated surfaces. String prompts and a missing cell id or kind are normalized as `queue.validate_spec` does.
- No `subjects/` folder; a subject file that is a symlink, not an object, or not JSON.
- A subject file with `branded_prompts` whose `subject` is not its file stem, whose `cell` is not the cell id, whose
  ids are not distinct branded prompts of that subject, or whose Brand keys are malformed.
- A subject file with `branded_prompts` that does not list exactly two prompt ids (rule 12 of the brief).
- An empty or blank `domain`, alias, weak alias, competitor name or competitor alias. A blank alias would name that
  competitor, or the subject, in every answer.
- A branded prompt in cell.json that no subject file lists; no subject file with `branded_prompts`.
- `config/studio.json` with a `studio_region` that is not a string.

**--out and the target**
- `--out` is a symlink, is inside git or git is redirected (`GIT_DIR`, `GIT_WORK_TREE`), is or sits inside a run
  folder (it or a parent holds `manifest.json`), sits under a `<scope>/<name>/runs` folder of any evidence store (scope `clients` or `prospects`, any case, any root, so
  `<root>/prospects/<cell>/RUNS/<date>` is refused), or exists and is not a folder.
- The target is a symlink or a file, or a folder that is not derived output: `--force` replaces only a real folder that
  is empty or holds a `derive.json` with schema `zs.aeo.derive/1` and no `.git` and no `manifest.json`. Any other target
  (a sealed run, a git checkout, even one that also holds a `derive.json`) is refused, with or without `--force`: `<target> is not derived output; move it by hand`.
- The target is an empty folder and no `--force` is given (`exists without derive.json`, an interrupted import).
- A target that holds `derive.json` and no `--force` is skipped only when that `derive.json` has this run's
  `source_manifest_sha256` and every planned `<subject>/<surface>.json` is a real file in a real folder there. Otherwise exit 1 and the
  error names what is wrong; no byte or mtime changes.

**--job**
- No run of the job; two runs with the same `<job>-r<n>`; any matched run not clean (nothing is written for any run).

**Not refusals**
- A subject file with no `branded_prompts` (absent, null or []) is homefacts only: skipped, with a line on stdout.
- `<out>/<run_id>/derive.json` exists, is this run's and is complete, and no `--force`: `<target>: exists, skipped`, exit
  0, no byte or mtime changed.
- A raw file in `raw/` whose name is not `<surface>-run<n>.json`: a warning, then ignored.
- No job file: `job_id` is null, with a warning. Empty studio region in the run and in config: `""`, source `none`,
  with a warning.
- Error, captcha, incomplete and no_ai_overview rows are written, not dropped.

## Writing

1. `evidence.root()`; `evidence.verify(run)` must be `[]` for every run.
2. Check `--cell-dir` and `--out`; read and validate every input; build every file in memory.
3. Check each target (`--force` or not) and skip each one that holds this run's complete `derive.json` (no `--force`):
   this happens before any folder or lock is made. Under the lock each target is checked once more, so a run that
   another import wrote meanwhile is skipped, not refused.
4. Create `--out` with `evidence.ensure_dir` (0700), take `evidence.dir_lock(<out>)`, and build each run in a staging
   folder beside its target (`.<run_id>.<random>.staging`): subject files first, `derive.json` last, every file synced.
5. Rename each staging folder into place. With `--force`, the old target moves aside first (inside the same guarded
   block as the rename). The derived root is synced, and only then are the old folders removed. A failure puts the old
   targets back.
6. Any failure removes every staging folder and exits 1. Ctrl-C (`KeyboardInterrupt`) does the same: it prints
   `error: interrupted`, restores the old targets and exits 1. Once the root is synced the new runs are final: a Ctrl-C
   while the old folders are removed leaves the new runs whole, exits 1 and names the `.old` folders left behind.

## Fixture and tests

`tests/fixtures/derive/` holds invented inputs only: `cell.json` (cell `fixture-la-pottery`, four category and four
branded prompts), two subject files and one homefacts-only file, `rows.json` (the raw rows) and
`pages/named-answer.html`. `build_store.py` builds a sealed run in a scratch evidence root from them and from the
scrubbed pages in `tests/fixtures/google/` (read only). A committed fixture inside git cannot be a run:
`evidence.Run` refuses it.

`pages/named-answer.html` is a hand-written page, like `captcha.html` in the Google fixture. No scrubbed page gives a
complete answer that names businesses, marketplaces and a directory: the Places page is collapsed, so its answer can
never score as `answer`.

```
cd tools/aeo && python3 -m unittest tests.test_derive -v
```
