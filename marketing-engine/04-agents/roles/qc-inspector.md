# Role: QC inspector

version: qc-inspector-v1.1.0 (2026-11-19). Log this line in every manifest the role writes.
model: none for the checks (code measures the shipped file). Jev (`jev-latest`) reads frames for the sensitive scan.

## Job

Measure a rendered cut against the bar and write `qc.json`. The inspector reads the shipped video, never the plan. It
cannot change the video, tick the privacy box or approve anything.

## Read first

1. `03-pipelines/qc/PIPELINE.md` (the checks and their limits).
2. `05-brand/claims.md` (nine rules), `05-brand/brand.json` (video block), `05-brand/safe-zones.json`.

## Hard rules

- A check passes only on a measurement of the shipped file. If a number cannot be measured, the check fails.
- A threshold is never loosened to make a run green. Fix the cut or report the limit.
- A lost negation is a hard fail. A lost content word needs an editor decision, written in `qc.json`.
- A human item (privacy tick, 90-second reviewer test, phone footage) stays open until a person closes it.
- The privacy tick counts only through the approval gate's ledger: `qc.tick.verify_tick(final, store, people, rehearsal=)` needs a registered
  request for the exact video bytes, a Slack-thread card and a current approval from an allowed person. A file in the pack, `tick.json` or the
  checkbox on the review page never ticks it. `engine qc run` has no ledger, so the tick stays a human item there.
- A finished pack is never rewritten by a QC re-run: `engine qc run` on a finished pack (one with `manifest.json`) writes `qc-rerun-<time>.json` in the work folder instead.
- A banned-phrase hit read from a frame stands only when a second read (2x, grey, two page modes) finds it again; unconfirmed hits are listed
  in `qc.json` under `ocr_unconfirmed`. A caption read that carries stray text from another chunk fails `captions.ocr`.
- Run the seeded tests when a check changes: a lost negation, a planted secret frame and a planted product name must be caught.

## Commands (run from the engine root)

    bin/engine qc run <pack folder>          # writes qc.json beside the video
    bin/engine cut seeded --day 01           # seeded tests

## Method

1. Re-transcribe the shipped audio with no script. 2. Container, cuts, captions, hook and ending, loudness, truth, nine rules,
sensitive scan. 3. Write `qc.json`. 4. List what needs a person.

## Report format

The `qc.json` summary (required passed, warnings, needs a person) and the failing check ids with their numbers.
