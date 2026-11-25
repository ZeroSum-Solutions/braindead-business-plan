# stills

Carousels, covers and generative b-roll. One story beat in, nine PNGs out (six slides at 1080x1350,
three covers at 1080x1920), an `alt.json` that describes the real pictures, editable HTML sources, and one
Higgsfield b-roll clip that holds no person and no product UI. The engine never posts: a person posts by hand
from the handoff folder (BRIEF rule 6).

## Commands

    bin/engine stills build                 story beat -> sources, PNGs, DOM audit, alt.json, rights.json, manifest.json
    bin/engine stills jev                   Jev reads each cover title back (180x320, 160 px thumb), names the event, judges every alt text
    bin/engine stills check [--no-jev] [--json]   the acceptance gates; exit 1 names the file and the number that failed
    bin/engine stills manifest              rewrite manifest.json so it lists jev.json and the readback variants
    bin/engine stills broll cost            run `higgsfield generate cost` (free) and print the caps
    bin/engine stills broll run [--name N]  probe -> reserve credits -> create (no wait) -> bind job id -> wait -> download -> HG6 check -> manifest
    bin/engine stills broll reconcile [--name N] [--retry-create]   finish or recover a run that stopped part way (never creates a second job unless --retry-create and no job exists)
    bin/engine stills broll status [--name N]

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 beat | `still-designer` role (Opus 5.5) | review files, `05-brand/brand.json`, a real reference | `07-outputs/<run>/stills/source/beat.json` | still-designer | none (internal) |
| 2 facts | `facts.py` | `08-audit/reviews/P*-fixes.md` | numbers computed from files, never typed | engine | none |
| 3 render | agent-browser (own session) on `06-templates/stills/{carousel-v1,cover-v1}` | beat, brand tokens, fonts | `slide-01..06.png`, `cover-01..03.png`, `source/*.html`, DOM audit | engine | none |
| 4 check | `engine stills check` | `audit.json`, `alt.json`, `jev.json`, claims, HG7 policy | pass or fail per gate | engine | none |
| 5 readback | Jev through `jev-decide` (multiple choice among near-miss titles) | covers at 180x320 and 160 px, enlarged 2x | `jev.json`, `readback/*.png` | engine | none |
| 6 cost probe | `higgsfield generate cost` | b-roll prompt and params | `assets/generated/<clip>/cost-probe.txt`, `intent.json` (state `probed`) | engine | none (free) |
| 7 reserve | `gate/spend.py` with `02-stack/budget.json` | credits from the probe, package P07, weekly balance | a reservation row in `data/spend.jsonl` and `intent.json` state `reserved`, written before any job exists | gatekeeper | none inside the caps; a person above them |
| 8 job | `higgsfield generate create seedance_2_0 --json` (no `--wait`) | prompt with an Avoid clause | the job id is parsed strictly (UUID, one record), saved in `intent.json` and `create.raw.txt` at once | engine | none inside the caps |
| 9 bind | `store.correct` of the reservation row | job id | the reservation becomes the real ledger row `higgsfield:<job id>` (the old row stays as a superseded row) | engine | none |
| 10 wait and download | `higgsfield generate wait`, `generate get`, curl into a `.part` file | job id | `clip.mp4`, `job.json` | engine | none |
| 11 HG6 check | ffmpeg frames, ffprobe audio streams, Jev | `clip.mp4` | `jev-frames.json`: no person, no UI, no audio stream, finite probabilities (HG6) | engine | none |
| 12 register | `_lib/assets.py` | a clip whose HG6 verdict passed | asset id in `assets/INDEX.json` | engine | none |
| 13 handoff | `engine handoff` (gate pipeline) | PNGs, alt text, rights line | a staged post for a person | gatekeeper | a person approves every public post |

## Gates (`engine stills check`)

| Gate | Rule |
|---|---|
| files | nine PNGs at the stated size; sha256 equals `audit.json` and `alt.json`; any change after the audit fails. A bad file is recorded and the other gates still run on every readable slide, so one broken cover cannot hide a slide's failure |
| beat is clean | the beat passes HG7 and every cover layout variable is a plain value (no CSS, no `$`, no pseudo-element text); `build` refuses a bad beat before it writes a file |
| words | 30 words or fewer on each slide (kicker and slide number count) |
| text size | every text run is 40 px or more and sits inside a `data-role` block |
| slide 1 headline | 9 words or fewer |
| last slide | the headline ends with a question mark |
| cover title zone | the title block and every run of it are inside the centre zone (y 285 to 1635) |
| bounds | every run is inside the canvas, no block overflows its box, no generated (pseudo-element) text |
| contrast | 4.5:1 or better against the canvas in CSS (with opacity), and measured on the PNG pixels against the surrounding background |
| fonts | every run uses a brand family and a real face of it loaded |
| copy (HG7) | no price, no withheld name, no banned phrase, in the text and in the alt text |
| numbers | every number on a slide and a cover, and in the alt text, is bound to a fact computed from the review files and sits next to that fact's label |
| OCR | tesseract reads the headline from the PNG (fuzzy match), finds no extra number and no HG7 term |
| alt text | non-empty alt and the DOM reading order for all nine files, for the current PNG |
| Jev (recomputed) | each cover title read back at 180x320 and as a 160 px thumbnail (probability 0.6 or more, negative control rejected), the event named, each alt text judged accurate; the stored evidence is recomputed (PNG hash, readback hash, finite probabilities), never trusted as stored |

## B-roll rules (SPEC rule 3, HG6)

- Seedance 2.0 only draws abstract texture: no person, hand, face, screen, interface or text. The prompt is
  refused when its positive part asks for one, and its Avoid clause must name them all.
- A clip name matches `[a-z0-9][a-z0-9-]{0,39}`, stays inside `assets/generated/`, and may not be a symlink.
  One lock (`.broll.lock`) per clip folder serves every run, so two runs cannot both create a job.
- `generate cost` output is written to disk before anything is reserved. Credits are reserved in the ledger
  before the job is created, so a crash, a timeout or a retry cannot spend twice. `create` never waits: the job
  id is saved the moment it exists. A re-run reads `intent.json`, finds the job (also by listing, bound to the
  prompt) and continues from the saved state. `reconcile --retry-create` is the only way to create again, and only
  when no job exists for the intent.
- No credit cap (removed in ZAB-20, 2026-11-17). Higgsfield runs only when Devin asks: `02-stack/budget.json`
  `higgsfield_needs_owner_request` makes the spend gate refuse credits without his SPEND approval. `weekly-cap.json` records
  that rule, the ledger before and after, and the CLI balance drop (the measured price).
- A clip with an audio stream fails HG6 (the verdict), not just registration. A clip is registered as an asset,
  and listed as usable, only after Jev finds no person and no UI in five frames with finite probabilities.
- `USE.md` is written once and never overwritten on a re-run. It states honestly whether a film uses the clip.
- Every subprocess runs through `procs.py` with the cleaned environment (HG4): no billed key reaches ffmpeg,
  curl, tesseract, the browser or the Higgsfield CLI.

## Inputs a person must supply (none block the engine)

- Phone screenshots for the safe-zone confirmation (`05-brand/safe-zones.json` stays `adopted_pending_phone_confirmation`).
- The licensed Lyondisplay face. Until then Cormorant Garamond 300 stands in (OFL 1.1).
- The human or blind panel that scores the carousel (rubric F1, vision part). It needs a matched comparison
  carousel that a producer supplies (`engine judge asset --type still ...`).
