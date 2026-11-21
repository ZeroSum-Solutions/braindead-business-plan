# MAUSBOT-JOB-01: Day 1 founder video from real phone footage

Status on 2026-11-20: **NOT READY TO POST.** v2 is built and registered at the gate with no approvals.
QC fails 42 of 52 required checks, and six checks need a person. Nothing was posted, sent or carded.

The final record of the job is `final-export/`. The other export folders are earlier snapshots and stay
unchanged: `v1-export/` (first v1 attempt), `v1-rerun-export/` (after the Video Editor rerun),
`v1-final-export/` (v1 pack done, ending question open).

## Job and teammate tree

Marketing Chief thread `acfaac9d-e905-40ed-8e56-d6db4c4a0854` led the job. Each teammate conversation is
one transcript in `final-export/transcripts/`, with secrets removed by `openmausbot export`.

| Teammate | Thread | What it did | Result |
|---|---|---|---|
| Story Miner | `c922bdca` | Picked edit B ranges, ran `cut assemble --transcript`, wrote scripts v1 to v6 from verbatim transcript words | Done. Script v6, sha `4e1eb2bb…de359009` |
| Story Miner | `d09e56e0` | Later script checks for the Chief | Done |
| Video Editor | `84dee1e4` | First v1 cut | **Failed**: `computer: local` asked for a Screen grant. The job state still shows this one task as not complete |
| Video Editor | `5f11a1a5` | v1 rerun after the setup fix | Done. v1 pack built |
| Video Editor | `96b9fb6c` | Revision v2 from Devin's note | Done on the second try, after an engine fix (see failures) |
| Motion Designer | `6cc38f60` | Code-only check of hook, captions and end card (OCR, plan, captions.vtt) | Done. Found the end-card layout faults |
| QC Judge | `5e81f5cf` | `bin/engine qc run` on v1 and v2 | Done. v1 43/52, v2 42/52, both FAIL |
| Gatekeeper | `d157a975` | Built and registered gate requests, `--action handoff`, no `--post-card` | Done. v1 superseded by v2 |

## Files

| What | Where |
|---|---|
| v1 pack (immutable) | `07-outputs/real-footage/day01/v1/` |
| v2 pack | `07-outputs/real-footage/day01/v2/` |
| Revision record | `07-outputs/real-footage/day01/change-request-v2.json` (copy in `final-export/revisions/`) |
| QC reports | `final-export/checks/` (pack qc.json for v1 and v2, plus the QC Judge reruns) |
| Rights | `final-export/approval/v1-rights.json`, `v2-rights.json` |
| Gate requests and status | `final-export/approval/` |
| `cut status` output | `final-export/revisions/cut-status.txt` (exit 1: QC not passed) |

Phone video, frames, covers, proof shots and bot image attachments stay on this Mac. `.gitignore` now
excludes every image and video under `07-outputs/real-footage/` and under `files/` and `screens/` of any
MausBot job export. The two attachments in `final-export/files/` are frames of real footage that bots
opened (leaks 2 and 3 below); they are kept locally as evidence and are not committed.

## Rights

`rights.json` for both versions: source "team member phone footage", licence "owned by ZeroSum Solutions;
speaker consent NOT recorded", scope "not postable until the speaker's consent is recorded". Meagan and
Alex have consent pending (IMG_0285, IMG_0286). Posting stays blocked until both give a written yes.
The rights `inputs` still name `assets/raw/day-01/...` rather than the real-footage lane path; this is an
engine labelling fault, recorded here and not fixed.

## Revision history

1. **v1** (`cut run --lane real-footage --local-only`): 27.11 s. Pack QC 44/54 FAIL; QC Judge rerun 43/52 FAIL.
2. **Note from Devin**: "tighten the opening to under 3 s and end on the question card".
3. **v2** (`cut revise --day 1 --lane real-footage --local-only --note "..."`, run once by Video Editor):
   - Engine: `opening tightened: ['L1', 'L2'] end at 2.95 s (asked: under 3 s)`. "58" starts at 2.947 s
     in captions.vtt (v1: 3.213 s). The three opening cuts are in silence. No word was cut.
   - End-card check passed in the plan: card 22.007–26.899 s against a 26.9 s plan. The rendered file has
     805 frames (26.833 s), 2 frames shorter than the plan. Motion Designer reports by OCR that the card is
     gone on the very last frame (26.8 s). This plan-versus-render mismatch is open.
   - `change-request-v2.json`: `v1_unchanged: true`, v1 manifest `2d289b80…4ff1ee`, v2 manifest
     `d0df9faf…588cfec4`, `wall_s` 724.1, `within_limit: false` (over the 600 s limit).
   - v1 files hash the same before and after (listing hash `c84ea59b…612d481`).

## Checks (v2, QC Judge rerun `qc-rerun-20261120T105240Z.json`)

42 of 52 required checks pass. Failed:

| Check | Value |
|---|---|
| cuts.silence | 8/10 cuts in silence (the 3 opening cuts are silent) |
| rhythm.visual | longest still stretch 4.17 s (limit 4.0 s); new in v2 |
| captions.wer | 5.80% (4 of 69 words) |
| captions.onset | no onset measured |
| captions.safe_zone | 19/23 inside |
| captions.contrast | worst 5.09:1 at 23.817 s; one caption not measured |
| captions.no_overlap_frames | 19/22 clean |
| captions.ocr | 19/23 chunks read back; 4 with stray text |
| hook.day_label | OCR reads "A / A / A / A", not "DAY 01" |
| ending.question | the script ends "…campaign? Yeah.", so the last words are not a question |

Needs a person: `hook.first_frame`, `rules.other_business`, `rules.consent`, `rules.staged`,
`rules.ai_person`, `sensitive.human_tick`.

## Approval state

| Request | Digest | State |
|---|---|---|
| v1 | `fdf7e057a96e…` | `is_latest: false`. Superseded by v2; an `approve fdf7e057a96e` reply is refused. No approvals existed |
| v2 | `9e672a6a83ac…` | `is_latest: true`, no approvals, no card. Request says NOT READY |

`sink_counts.spend: 1` in both status files is a store-wide count. It is a Higgsfield entry from
2026-11-19 12:02 UTC, before this job started (2026-11-20 08:02 UTC). This job spent nothing.

The gate request assumes account `@zsagent`, destination `instagram:@zsagent` and the 2027-01-14 window.
The Gatekeeper took the account from a test file. Devin must confirm or correct it.

## Failures, causes and fixes (recorded as they happened)

1. **Video Editor first run failed**: team YAML gave it `computer: local`, which needs a Screen grant.
   Fix: `09-mausbot/zs-marketing-team.yaml` sets Video Editor and Motion Designer to `computer: off`.
   Rerun once: done.
2. **Assemble faults** on HDR originals and transcript mapping; the take mapper split multi-line takes
   wrongly. Fixes in `03-pipelines/cut/assemble.py` (lean-copy avconvert fallback, transcript fix) and
   `takes.py` (`split_multi_line`).
3. **Script line refusals** (L3 names in the segment; L8 and L9 ending choice): the Chief reworked the
   script to v6. `cut run --decide` was added so a refused line can be decided without a new script.
4. **Caption overlap** (`captions[11]` started before the previous cue ended): `edl.py` `CUE_MIN_STEP`.
5. **Acceptance boxes** ("Our daily loop", "Checks we ran") showed on real footage: `render.make_plan`
   draws them only when the script asks (`boxes`).
6. **Privacy leak 1**: QC `hook.first_frame` sent v1's first frame (0.1 s) to TypeSafe Jev during a
   `--local-only` run (run `cut-20261120T090508Z-a927f0`, 09:05:08Z). Fix: `jev.ask` refuses images in a
   local-only run; QC skips frame checks for local-only packs and marks them for a person.
7. **Privacy leak 2**: Video Editor (`5f11a1a5`) opened `/tmp/d1v1/strip.png` (frames at 1, 5 and 24 s).
8. **Privacy leak 3**: Story Miner (`c922bdca`) opened `/tmp/sm-test/f/m.png` (a frame montage).
   Fix for 7 and 8: hard rule in `09-mausbot/team-brief.md` and the editor and motion-designer souls:
   never open, read, attach or send a frame of real footage; check by code only. A log scan of every
   teammate thread after the fix found no other image reads.
9. **QC Judge timeout**: the first QC run hit its 30-minute limit. The Chief reran it with 2 hours: 13 min.
10. **Revise refused Devin's note** ("the note changes nothing the engine understands"): added the
    tighten-opening and end-on-question paths to `cut revise` (`run.py`, `edl.py`), with tests.
11. **End-card check refused a correct plan**: the check took the first block that ends last, and the
    full-length day label tied with the card. Fix: refuse only when there is no card, the card ends more
    than one frame early, or another block ends after it. New tests cover each case. Video Editor reran once.
12. **Media could be committed**: `.gitignore` let `proxy-480.mp4`, `cover.png`, `proof-shot.png` and the
    bot attachments under `07-outputs/` be committed. Fix: new ignore rules (see Files).

## Open before anything is posted

- Engine and template: end card over the last captions and below the safe area; card gone on the last
  rendered frame; day label does not read as "DAY 01"; two loud cuts; 4.17 s still stretch; caption
  accuracy, onset and stray text; build over the 600 s limit. Then a new version through `cut revise`.
- Script: keep "Yeah." after the question, or end on "campaign?". Who asks the question and who says
  "Yeah." is not confirmed. The script header says 56 days left; the footage says 58; the caption says
  "Day 1 of 66".
- Consent: written yes from Meagan and from Alex. Whether Meagan belongs in this cut at all.
- Person checks on this Mac: first frame, other business, AI person, staged, privacy tick, 22–27 s.
- Gate: confirm the account and window. Then the Gatekeeper posts the card for a passing version and
  Devin replies `approve <12 hex>`.
