# doctor

Run `bin/engine doctor` before any pipeline run and at the start of every package. It answers one
question: is this machine in the state the engine was built for.

## Command

    bin/engine doctor [--json] [--out PATH] [--skip-golden]

Exit 0 when every required check passes. A `warn` never fails the run. `--out` writes the JSON
result (for the rubric evidence folder). `--skip-golden` skips the render and diff (saves ~10 s).

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 versions | `engine doctor` (`_lib/versions.py`) | `02-stack/versions.lock.json`, installed tools | `version:<tool>` rows | engine | none (read only) |
| 2 tone-map probe | ffmpeg `zscale+tonemap` or `libplacebo` on a synthetic HDR clip | ffmpeg 9.0.2 | `tone_map_supported` yes or no | engine | none |
| 3 golden render | hyperframes@0.9.70 render | `golden/index.html` | temp mp4 | engine | none |
| 4 golden diff | `hyperframes diff` (ssim mean 0.92, p05 0.85, cell 0.75) | temp mp4, `golden/golden.mp4` | `hyperframes-golden-diff` row | engine | none |
| 5 data health | `_lib/data.py`, `_lib/db.py` | `data/*.jsonl`, `data/engine.sqlite` | `data:*` rows | engine | none |
| 6 policy | `_lib/budget.py`, `_lib/runlog.py`, `_lib/secrets_scan.py`, `_lib/assets.py` | `02-stack/budget.json`, `data/runs.jsonl`, repo tree, `assets/INDEX.json` | `budget`, `hosts`, `child-env`, `secrets-scan`, `assets-index` rows | engine | none |
| 7 report | `engine doctor --out` | all rows | JSON evidence file, exit code | engine | none |

## Checks

| Check | Required | What it proves |
|---|---|---|
| `version:<tool>` | yes | installed version matches `02-stack/versions.lock.json` (policy `exact`, `prefix` or `min`); pinned data files (whisper model) match size and sha256 |
| `tone-map` | no (the answer is reported, yes or no) | a real ffmpeg run tries `zscale+tonemap`, then `libplacebo`; `supported` only if a chain actually ran. Result goes in the output as `tone_map_supported` |
| `hyperframes-golden-diff` | yes | renders `golden/` (1080x1920, 2 s, 30 fps) with `hyperframes@0.9.70`, then runs `hyperframes diff` against `golden/golden.mp4`; thresholds ssim mean 0.92, p05 0.85, cell 0.75 |
| `data:*` | yes | every table file parses, schema file matches code, audit hash chain verifies, no quarantined rows left unreviewed |
| `data:sqlite-counts` | no | the disposable index matches JSONL; a stale or missing index is a warn ("run `engine db rebuild`") |
| `budget`, `hosts`, `assets-index` (required); `child-env` (info) | yes | budget file loads; host audit of `data/runs.jsonl` is clean; model children get a cleaned environment; every indexed asset re-hashes |
| `secrets-scan` | no | secret or card patterns anywhere in the tree (a hit is a warn here; P13 makes it a gate) |

## Output

Human table by default. With `--json`: `ok`, `versions_lock_sha256`, `versions` (installed, pin,
policy, ok per tool), `tone_map_supported`, `golden_diff`, `checks`, `failed`.

## Done check

`bin/engine doctor` exits 0 and prints each version equal to the lock file, the tone-map answer,
and the golden diff result.

## Changing a pin

A person edits `02-stack/versions.lock.json`. Replace `golden/golden.mp4` only when a new
HyperFrames pin is approved; re-render it, confirm by eye, then re-run doctor.
