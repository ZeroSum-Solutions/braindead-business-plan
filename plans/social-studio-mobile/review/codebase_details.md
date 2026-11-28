# Codebase Details Goldfish: review of PLAN.md

Reviewer: Codebase Details Goldfish (pedantic code-vs-doc audit). Mode: REVIEW.
Target: `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/PLAN.md` (476 lines).
Scope read first: `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/SCOPE.md`. No licence, App Store or real-posting points are raised.
Engine root used for all paths below: `/Users/zero-suminc./projects/zs-agent-business/marketing-engine` (shortened to `ENG/`).

Severity: BLOCK = the plan states something the code contradicts, or a step cannot work as written. WARN = unverified, partly wrong or missing a dependency. NIT = small drift.

What matched (one line only, so the rest is not padded): the subcommand list in section 4, the counts (26 creators, 136 outliers, 145 hooks, 66 calendar rows, 91 picks = 42/23/26, 24 rehearsal posts, 8 HOOK_TYPES, 2x and 10x flags), the `edl-v1` field names `src_before`, `src_after`, `out_t`, and the claim that ffmpeg 9.1 is installed all check out.

---

## BLOCK

### B1. The named test clip is HDR and the engine refuses HDR
Plan section: 4 (Facts, "Real phone footage"), 10 (Phase 0), 11 (risk 1 test).
Plan text: the clip `IMG_0306.MOV` is the footage for the 1.2 s transcript fact and for the Phase 0 timing test.
Evidence:
- `ffprobe` on `ENG/assets/raw/2026-11-19/IMG_0306.MOV`: `codec_name=hevc`, `pix_fmt=yuv420p10le`, `color_transfer=arib-std-b67`, `color_primaries=bt2020`. That is HLG HDR.
- `ENG/03-pipelines/cut/ingest.py:32` `HDR_TRANSFERS = {"smpte2084", "arib-std-b67"}`; `:35-44` `hdr_reason` returns a reason for it; `:64-66` and `:95-97` raise `CutError(HDR_HELP...)` ("Film again with HDR off").
- `ENG/03-pipelines/cut/assemble.py:3-7` says the cut pipeline "refuses HDR"; only `assemble` converts HDR to SDR, through macOS `avconvert` (`assemble.py:106-115` `sdr_copy`).
Why it matters: the Phase 0 test "run the engine's timing, takes and edl steps on IMG_0306.MOV" fails at ingest. The plan also never says whether the app's own camera records HDR. An iPhone 15 or later records HLG by default on iOS, so every clip Devin films in the app will hit the same refusal.
Smallest fix: in section 4 add "IMG_0306.MOV is HLG HDR (10-bit bt2020); the engine's cut ingest refuses it". In section 8.3 add "the app records SDR (AVCaptureDevice HDR video off)". In Phase 0 and risk 1, say the test clip goes through `assemble` `sdr_copy` first, or use an SDR clip.

### B2. The engine has no "project"; every step is keyed on an integer day, a lane and a source.json
Plan section: 5.2 (`POST /v1/projects/:id/draft`), 6.1 (`"project_id": "p_2026-11-28_a"`), 5.3, 11 (risk 4).
Plan text: the bridge calls transcript, take choice and cut list for a project and returns `timeline-v1`.
Evidence:
- Paths are built from `day` and the `ZS_CUT_LANE` lane only: `ENG/03-pipelines/cut/common.py:89-92` `raw_dir`, `:95-98` `work_dir`, `:105-106` `day_out_dir`. There is no project argument.
- `ingest(day, work, root)` (`ENG/03-pipelines/cut/ingest.py:52`) reads `raw_dir(day)/source.json` and checks the file hash against it (`ingest.py:54-60`). `transcript(i, work)` (`ENG/03-pipelines/cut/run.py:90`) takes that ingest dict, not a file.
- Real footage must run in lane `real-footage` or `real-footage-<name>` (`common.py:62-70` `require_private_lane`; `run.py:~388-392` forces this for any source whose kind is not `internal_rehearsal`; `common.py:~57-61` `is_private_source`).
- `run_day` refuses a day that already has a version: `run.py` `run_day` ("already has v{n}. A new version comes from a change request"). A re-take of the same day cannot start over.
- The engine reads a `script-v1` per day (see W3) and a `source.json` with a sha256 and a consent reference.
Why it matters: the plan's `project_id` string has nowhere to live. The bridge must invent a day number, a lane, a `source.json`, a `script.json` and a consent value for every clip, and cannot reuse a day.
Smallest fix: add to section 5.2 or 6.1: "The bridge allocates an integer engine day per project in lane `real-footage-studio`, writes `source.json` and `script.json` for it, and records the mapping `project_id -> (lane, day)` in `studio.sqlite`. A re-take is a new day."

### B3. Section 9.2 says the loop clamps cut defaults to "the engine's own safe ranges". No such ranges exist, and the defaults are not parameters
Plan section: 9.2 (Tier 1, "Cut defaults: pre-roll, line padding, maximum pause, zoom on or off ... Clamped to the engine's own safe ranges"), 9.2 closing line ("written as overrides in the engine worktree"), 10 Phase 5 demo ("Opening tightened from 0.25 s to 0.16 s").
Evidence:
- `ENG/03-pipelines/cut/edl.py:18-24` are module constants: `PRE_ROLL = 0.25`, `LINE_PAD = 0.12`, `KEEP_PAD = 0.15`, `MAX_PAUSE = 0.32`, `ZOOM = 1.08`; `:29` `TIGHT = {"pre_roll": 0.15, "line_pad": 0.06, "keep_pad": 0.08}`.
- `build_edl` (`edl.py:254`) writes them into `settings` (`edl.py:~325-327`) from those constants; `ZOOM` and `PRE_ROLL` are not arguments. Only `max_pause`, `tight_lines`, `cut`, `restore`, `decisions` and recipe kwargs are (`run.py` `replay` passes exactly those).
- `grep` for a range, clamp or min/max table of these values in `cut/` finds none. The only guard is the hook rule text in `cut/recipes.py:49` ("7 words or fewer, on screen by 0.5 s and still at 1.5 s") and `cut/recipes.py:46` (captions 56 px, 4.5:1, 2 lines).
- Changing a default therefore means editing `edl.py` source in the worktree. `replay` (`run.py` `replay`) rebuilds old versions with the current constants only for keys stored in `settings`, so an edited constant can make `replay` report `identical_edl: false` for old versions.
- The "Never" row says truth rules and loudness are "fixed in the engine's `recipes.py`... No agent can change them". Those strings are check descriptions in `recipes.py:46-48`. The negation guard is in `ENG/03-pipelines/cut/wordsafe.py` and `seeded.py`. Nothing stops a worktree write to them, and 9.2 says the loop writes into that worktree.
Smallest fix: replace the clamp sentence with "The bridge defines the allowed range for each default (new table in `bridge/`), passes the value through a new `build_edl` argument added in the worktree, and keeps `edl.py`, `wordsafe.py` and `recipes.py` read-only by a hash check before every job." Name the table as a Create item.

### B4. The worktree of the engine is not at `engine/`, and the engine needs untracked state the worktree will not have
Plan section: 5.1 (`/Users/zero-suminc./projects/social-studio/engine/`, "a git worktree of `/Users/zero-suminc./projects/zs-agent-business` at a pinned commit"), 5.2 ("Engine worktree (pinned commit)"), 11 (risk 4).
Evidence:
- `git rev-parse --show-toplevel` in the engine returns `/Users/zero-suminc./projects/zs-agent-business`; the engine is the subfolder `marketing-engine/`. A worktree of that repo puts the engine at `.../social-studio/engine/marketing-engine/bin/engine`, not `.../engine/bin/engine`. Root is derived from file location (`ENG/bin/engine.py:24` `ROOT = ...parents[1]`; `ENG/03-pipelines/_lib/paths.py:9` `DEFAULT_ROOT = _THIS.parents[2]`), so it does run from there (the good half of risk 4), but only at that deeper path. `--root` also exists (`bin/engine.py:105`).
- `ENG/.gitignore:2` ignores `/assets`; the .gitignore comment says "assets/ is a symlink" to shared storage (on this Mac `ENG/assets` lists as a directory with raw/, renders/ and so on). Either way it is untracked. The cut reads `assets/raw/...` and writes `assets/renders/...` under the root (`common.py:89-98`). A fresh worktree has no `assets/`.
- `.gitignore:15-16` ignores `data/engine.sqlite` and `data/.writer.lock`; the worktree starts with neither (they are runtime files and are created, which is fine). The writer lock is per root (`ENG/03-pipelines/_lib/data.py`), so two roots do not block each other. That is a plus, but the plan's own write lock (5.2) does not cover a Devin-run `bin/engine` in the worktree.
- `ENG/03-pipelines/_lib/footage.py:~255` `_load` raises "no footage index ... run `engine assets intake` first" when the index is missing. `footage-index.json` and `rights.json` live under `07-outputs/phone-edits/` in the live engine and are needed by `assemble` (not by plain `cut run`).
- `git worktree list` already shows a second worktree, `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine` on branch `wip/2026-11-21-zab68-acceptance-rerun`, so a worktree of this repo is a known pattern, but a pinned commit must be a detached HEAD or a new branch (`main` is checked out in the primary).
Smallest fix: change 5.1 to "`engine/` is a worktree of the whole repo; the engine is at `engine/marketing-engine/`", add "symlink `engine/marketing-engine/assets` to a folder under `Application Support/Social Studio/`", and say the pinned checkout is a detached HEAD.

---

## WARN

### W1. "Transcript, take choice and cut list take seconds" is not what the code does
Plan section: 4 ("What the timings mean"), 5.3 (Draft path "under 60 s"), 3 (row "Transcript on the phone": "the Mac transcribes the real 29 s clip in 1.2 s").
Evidence:
- `ENG/03-pipelines/cut/run.py:90-100` `transcript()` runs `timing.transcribe_timed` "one run per utterance" (printed at `run.py:97`), not one whole-file run. The 1.2 s figure is one whisper-cli run on the whole file.
- Word timing comes from CTC forced alignment, `ENG/03-pipelines/cut/timing.py` `ctc_align`, which is launched through `uv run --with torch --with transformers --with numpy` (`ctc_worker.py`) with wav2vec2-base-960h; a cold uv environment or model download is not in the 1.2 s.
- `ENG/08-audit/acceptance-02/result.md` row A6 gives only the two wall times (34 min 23 s, 724.1 s) and the failed attempts. `grep` for "HyperFrames", "render" and "slow" in that file finds no per-step timing, so the sentence "The slow parts are the HyperFrames render and the QC pass, not the transcript" in section 4 is not in the file cited. The cut writes `timing.json` with only `wall_s` (`run.py` `_produce` end).
Smallest fix: section 4: replace the "slow parts" sentence with "result.md gives only total wall time; per-step timing is measured in Phase 0 (risk 1)". Section 3: change "transcribes in 1.2 s" to "one whisper-cli run on the whole file takes 1.2 s; the engine's per-utterance run plus CTC alignment is not timed yet".

### W2. The "draft path uses no model call" holds only for private-lane real footage or `--no-model`
Plan section: 7 (closing paragraph), 11 (risk 7).
Evidence: `ENG/03-pipelines/cut/run.py:~388-396` `produce()` forces `force_local_only()` and `ask=False` only when `is_private_source` is true. Otherwise `_produce(... ask)` uses `ask_opus` (`run.py:103-110`, `claude-opus-5-5`, 300 s timeout). `cli.py` `run` has `--no-model` ("choose takes by score only"). The plan says "A `--local-only` mode exists in `03-pipelines/cut/jev.py`"; `jev.py:24-38` `local_only()` and `LocalOnlyRefused` only stop the Jev image check, and the CLI flag text (`cli.py:115`) says "no frame leaves this Mac". It is not the switch that removes the Opus call.
Smallest fix: section 4 last row: say "`--no-model` picks takes by score; real-footage lanes force local-only (`cut/common.py` `force_local_only`)". Section 7: say the Editor role passes `ask=False` and uses lane `real-footage-studio`.

### W3. The engine needs a `script-v1` with a mandatory end question; the plan has no such input
Plan section: 5.2 (`/draft`), 8.3 (Film), 8.1 (Today script card with "a hook and three to five lines").
Evidence: `ENG/03-pipelines/cut/assemble.py:281` `SCRIPT_KEYS` and `:284` `set_script`; `ENG/assets/raw/real-footage/day-01/script.json` shows keys `schema, day, title, hook, ending, lines`; line ids `L\d+`; `ending.line` must be the last line; `ENG/03-pipelines/cut/common.py:296-302` `CARD_MAX = 70` and `ending_text` read `script["ending"]["line"]` (a `StopIteration` if absent). The recipe requires the end-question card. Take choice matches spoken words against these lines.
Why it matters: "Today script card with three to five lines" and the teleprompter must produce this exact shape, including an ending line of at most 70 characters for the card. A free-form script from Director will fail ingest or take choice.
Smallest fix: section 8.1 and 5.2: "Director writes `script-v1` (hook, lines L1..Ln, ending.line = last line, end card text of 70 characters or fewer); the bridge validates it with `engine cut script` before the phone shows it".

### W4. `timeline-v1` to `edl-v1` is not an adapter; the EDL is a derived output
Plan section: 6.1 ("The bridge holds an adapter between `timeline-v1` and the engine's `edl-v1` plus `blocks.json`"), 4 ("The bridge converts to and from ticks"), 11 (risk 5).
Evidence:
- `ENG/03-pipelines/cut/edl.py:254` `build_edl` takes picked takes, picks, line order, a loudness curve, restore/decisions/cut/tight lines and returns the EDL (`edl.py:~340` `{"schema": "edl-v1", ...}`). Cut points are searched on the audio level and moved to quiet points (`cut_point`, `quiet_point`, `edl.py:42-64`), so an edit given as ticks is not stored; it is re-derived. A trim by thumb at an exact tick is moved.
- `edl-v1` stores seconds in three places: `segments` (`src_in`, `src_out`), `words` (`s`, `e`, `src_s`, `src_e`) and `cuts` (`out_t`, `src_before`, `src_after`). The three field names in section 4 are only the `cuts` entries.
- The engine's change vocabulary is `--cut A-B`, restore at a time, `--pick LINE=TAKE`, `--hook`, `--decide`, `--recipe`, "tighten the opening", "end on the question card" (`run.py` `revise`, `parse_note`, `parse_cut`). `ENG/03-pipelines/cut/studio.py:273-327` `diff` marks lengthening, moving, reordering, adding a clip and retyping the end card as `unsupported`.
- Every `revise` runs `produce()` (staging dir, HyperFrames render, QC, a new pack) and a finished version is never overwritten (`run.py:374-404`); `blocks.json` is made by `render.py` `make_plan` (`:122`) from the EDL, not read in.
Why it matters: ops `trim` (drag a handle, any tick), `set_text` for arbitrary overlays and `toggle_overlay` have no engine call. The phone's draft timeline and the Mac's master EDL can disagree on cut points, which the plan only partly covers under captions in 5.3.
Smallest fix: section 6.1: "`timeline-v1` is the source of truth for the draft. The adapter turns ops into engine inputs (`cut`, `restore`, `pick`, `hook`, `recipe`). A `trim` that no engine input expresses is stored as `cut` plus `restore` or is refused. The master EDL is read back and replaces the draft's cut points". Add the engine unsupported list to 6.3.

### W5. The draft-path steps are not subcommands; "call the steps from a short script" is the only route and it is unspecified
Plan section: 5.3, 11 (risk 4), 10 (Phase 0).
Evidence: `ENG/03-pipelines/cut/cli.py:208-304` lists `run`, `revise`, `studio`, `where`, `studio-apply`, `recipes`, `replay`, `swap-footage`, `assemble`, `script`, `status`, `rehearsal`, `seeded`, `recover`, `approval-demo`. None stops before render. `run_day` -> `produce` -> `_produce` does ingest, transcribe, take choice, EDL, render, scan, QC and pack in one function (`run.py:406-560`). Only `replay` rebuilds an EDL without a model, and it needs a finished version's `inputs.json` and `edl.json` (`run.py` `replay`). The step functions (`transcript`, `take_choice`, `edlmod.build_edl`, `timing.loudness`) are importable Python in `ENG/03-pipelines/cut/` but are not a public API and take engine-internal dicts.
Smallest fix: section 5.3 and risk 4: name the calls (`ing.ingest`, `run.transcript`, `run.take_choice`, `edl.build_edl`) and say the bridge imports them from the worktree path. State that a dependency on private functions is accepted for the prototype, and that the copy-into-`bridge/` fallback is taken if `_produce` is split upstream.

### W6. "Key-word box captions" as "the one caption style" are not a small change; the engine captions are phrase cards
Plan section: 13 table (Phase 1 row), 13.1 ("Key-word box captions ... v1 as the one caption style"), 5.3.
Evidence: `ENG/03-pipelines/cut/recipes.py:93` the daily recipe says "phrase cards; blank during a silence; aim for a new card every 2.5 s (QC limit stays 4.5 s)". `ENG/03-pipelines/cut/render.py:122-160` `make_plan` builds the fixed `daily-v1` HyperFrames blocks; its `boxes` option (`render.py:123-127,154-158`) is fixed-text cards ("Our daily loop", "Checks we ran") for the acceptance script, not per-word key boxes. `grep` for "stop word" or "key word" in `render.py` finds nothing. The QC checks captions for size, contrast, line count and safe zone (`recipes.py:46`), so a new style must pass them.
Smallest fix: 13.1: mark the box style as a new HyperFrames block and a new caption-cue builder (Create), with a QC check against `recipes.py:46`; and say whether the engine's phrase-card style stays as the master fallback.

### W7. The first-cut time target depends on an HDR conversion and an upload the plan does not time
Plan section: 5.3 (Draft "under 60 s after upload ends"), 10 (Phase 1 "under 60 s from Done to playback").
Evidence: ingest transcodes to a working wav and checks the file hash (`ingest.py:52-100`); HDR input needs `avconvert` (`assemble.py:106-115`), and `avconvert` is a full re-encode. Upload of a 65 MB clip is outside "after upload ends" but inside "from Done to playback" in Phase 1. Neither the HDR conversion time nor the CTC cold start is in the fact table.
Smallest fix: Phase 1 target: "60 s after upload ends, SDR input"; add "cold CTC start measured separately".

### W8. Sections 9.1 and 13.3 cite engine rules that are close but not the same
Plan section: 13.3 ("The engine rule stays: under 30 posts, the loop says 'not tuned' and changes no writing rule"), 13.3 hook check ("hook text of 7 words or fewer, visible by 0.5 s, held 1.5 s").
Evidence: `ENG/03-pipelines/learn/PIPELINE.md:23` and `learn/review.py:22,130` tie "not tuned" to judge calibration ("until 30 posts hold both a judge score and a lift"). The 7 words, 0.5 s, 1.5 s rule is in `cut/recipes.py:49` (a recipe check) and `script/PIPELINE.md:62` says "7 words or fewer on screen, 2 seconds or less spoken", a different second number.
Smallest fix: 13.3: quote the source for each rule (`learn/PIPELINE.md:23`, `cut/recipes.py:49`, `script/PIPELINE.md:62`) and say which of the two hook rules the app checks.

---

## NIT

### N1. Two funnels, not one
Plan section: 5.2 ("A funnel already runs on this Mac on port 10000"). `tailscale serve status` shows Funnel on for both `:10000` (proxy to `127.0.0.1:11455`) and `:8443`. The rule "use serve, never funnel" is right. Say "funnels run on 10000 and 8443". Also note that `tailscale serve --https=8840` is free: no entry uses 8840.

### N2. "Engine time unit" row names three fields as if they were the whole format
Plan section 4. See W4: fields `src_before`, `src_after`, `out_t` exist only in `cuts`. Say "`edl-v1` stores float seconds in `segments`, `words` and `cuts`".

### N3. ffmpeg version is pinned lower than the machine
Plan section 4 (ffmpeg row). `ENG/02-stack/versions.lock.json:11-13` pins ffmpeg 9.0.2 (exact) with a `-version` probe; `ffmpeg -version` prints 9.1. The doctor probe may fail from a worktree. Add "the engine's lock says 9.0.2; the machine has 9.1; the bridge does not run the engine doctor".

### N4. `GET /brand` is new work, not an existing file
Plan section 13.1. The files named exist (`ENG/05-brand/brand.json`, `fonts/`, `safe-zones.json`, `lexicon.txt`). The endpoint is not in the table in 5.2. Add it there.

### N5. `hook_format` and `intel/rules.py:101`
Plan section 13.3. `HOOK_TYPES` is at `ENG/03-pipelines/intel/rules.py:101` (confirmed, 8 entries). `hook_format` appears nowhere in `03-pipelines` (`grep` finds no hit), so it is a proposed field; the plan marks it "Added in the engine worktree", which is fine. No change needed other than listing it under Modify.

### N6. Proposed files and endpoints are not marked Create, Modify or Delete (reported once)
Sections 5.1, 5.2 and 10 list `bridge/`, `studio.sqlite`, `ops.jsonl`, `THIRD_PARTY.md`, `timeline-v1` and many endpoints without a Create/Modify/Delete mark. Add one column. Individual paths are not flagged.

### N7. `plant-stager-ios` signing source
Plan section 3 and 10. `/Users/zero-suminc./projects/plant-stager-ios/ios/project.yml` exists and holds team `95537YH484`. The plan's claim is correct. Nothing to fix.

---

## Not checked (so the plan reader does not assume it was)
- HyperFrames render time and QC time per step (no source holds them; see W1).
- Whether iOS 26 camera defaults to HDR on Devin's phone (assumed from the clip; B1).
- `yt-dlp` watchlist behaviour and the `research/` files (outside engine code).
- `treg`, `marketingskills` and `hyperframes` clones in `/Users/zero-suminc./projects/tools/third-party/` were listed only.
