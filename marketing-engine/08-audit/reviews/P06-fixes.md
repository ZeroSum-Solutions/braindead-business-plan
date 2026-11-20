# P06 fixes after the Sol review

Package P06, cut pipeline, QC and review pack. Reviewer: GPT-6.1 Sol (`P06-sol.md`). Fixed on 2026-11-19.
Root: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine`.

Numbering: Sol's final list holds 8 BLOCK and 19 WARN items. B1 to B8 and W1 to W19 follow Sol's order. The file:line is the key.
All 27 items were real. None was false. Verdicts: CONFIRMED (reproduced or read in code), PARTLY (real, but a limit remains, stated).

Ownership note: `.gitignore` is not owned by P06. P06 changed it earlier (`!07-outputs/**/*.mp4`). W19 needed a further change
(`07-outputs/**/final-9x16.mp4` ignored again). The orchestrator must carry that line into the commit.

Evidence after the fixes (fresh run, all three versions rebuilt from the old outputs removed):
- `bin/engine cut run --day 01`: v1 QC PASS 57/57, 135 s. v2 (`--pick L3=L3-t3`) PASS 57/57 in 125 s. v3 (`restore the word at 00:08`) PASS 57/57 in 126 s.
- Unit tests, run from `03-pipelines`: `qc/tests` 54 OK, `cut/tests` 48 OK. `engine pipelines lint` ok. `engine scan secrets` clean.
- `cut seeded`: ALL CAUGHT (noise-gated negation, EDL negation refusal, planted secret masked and gone on rescan, planted name fails rule 6).
- `cut approval-demo`: v1 approval allows v1, fails on v2; tick follows the ledger only. `cut recover`: killed render replays to one file. `cut replay`: identical EDL, 0 model calls.

## BLOCK

B1 `qc/checks.py:334` quiet-word check never compares source with cut. CONFIRMED.
Fix: `edl.py` classifies every dropped word. A negation raises `CutError`. A content word needs `--decide TAKE:word:reason`. A filler or repeat is recorded in `edl["removed"][*].words`. New check `truth.removed_words` re-reads every spoken word of the chosen takes (`inputs.json` `picked_takes`) against the cut. `truth.negation` and `truth.quiet_words` take the decisions.
Evidence: `cut seeded` case `edl_negation` (negation built=False, filler built=True) and `negation` (gated audio fails QC). Tests in `qc/tests/test_checks.py` and `cut/tests/test_review_fixes.py`.

B2 `qc/checks.py:403` any truthy `human_tick` passes. CONFIRMED.
Fix: the pack file is ignored. New `qc/tick.py::verify_tick(final, store, people, rehearsal=)` counts only a gate-ledger approval of the exact final bytes: registered request listing the video sha256, no newer registration for the target, a `slack_thread` card, a current approve row from an allowed person, an `approval.recorded` audit row, clean `cross_check`, valid audit chain. `qc_pack(..., store=None)` leaves the tick a human item. The review page checkbox is a reminder only (`tick-reminder-v1`).
Evidence: `qc/tests/test_tick.py` (9 tests: forged tick.json, forged approval row without audit, v1 approval on v2, changed bytes, wrong person, no store, broken store). `approval-demo.json` `tick_follows_ledger_only: true`.

B3 `sensitive.py:140` masks cover only +-0.26 s around sampled hits. CONFIRMED.
Fix: scan at 2 fps plus a dense 10 fps pass (`DENSE_FPS`) around every mask; masks grow until the dense frames on both edges are clean (`mask_loop`). The seeded secret test asserts mask coverage over the whole planted span and checks the dense frames.
Evidence: seeded `secret`: first-pass hits at 5.5 s and 6.5 s, masked 8, unmasked 0, control 0 hits. v1 `sensitive.hits`: 0 unmasked over 44 frames.

B4 `run.py:207` pack holds an unmasked proxy of the whole original and the whole transcript. CONFIRMED.
Fix: the pack no longer has the full original. It has `original-excerpts-360.mp4` (2 s each side of every cut, merged, scanned and masked at full size, then reduced) plus `excerpts.json` (intervals and cuts). `inputs.json` is `cut-inputs-v2`: only the picked takes and a `transcript_ref`; the full transcript stays in `assets/renders/day-NN/_cache/transcript-<sha8>.json`, outside the pack. `redactions.json` carries the excerpt scan (`excerpts.video_sha256`, stats). QC check `sensitive.excerpts`. `verify_pack` hashes it.
Evidence: v3 pack file list; `sensitive.excerpts` 0 residual hits over 41 frames. The review page compare section plays the excerpts (`srcToX`, `xToSrc`, `replayCut`), opened in headless Chromium with no console errors.

B5 `qc/runner.py:39` QC trusts an existing `redactions.json`. CONFIRMED.
Fix: `ck.sensitive(red, video_sha=, duration=, tick=)` fails when the scan sha256 differs from the final's, when frame coverage is below the duration-based minimum, when OCR is incomplete or when the Jev frames did not all run.
Evidence: negative tests (stale sha, zero frames, Jev not ok) in `test_checks.py`. v1: `sensitive.file` bound to the final sha, `sensitive.coverage` 44 of 44 (41 needed), `sensitive.jev` 8 of 8.

B6 `run.py:140` no lock on version allocation. CONFIRMED.
Fix: `day_lock` (`fcntl.flock` on `<day_out_dir>/.lock`, reentrant; clears stale `.staging-v*`). A version builds in `.staging-vN-<pid>` and is renamed into place only when whole; a version is done only when `manifest.json` exists and is never replaced.
Evidence: lock tests in `cut/tests/test_review_fixes.py` (second holder blocked, stale staging cleared, rename never replaces). `cut recover`: killed render leaves no file in the output dir; replay gives one `final-9x16.mp4`. No output holds a `.staging` path.

B7 `timing.py:211` CTC subprocess inherits parent credentials. CONFIRMED.
Fix: `ctc_align` runs through `cm.sh` (envsafe `tool_env()`). A static test proves every `subprocess` call in `cut/` and `qc/` passes `env=` (`qc/pixels.py` ffmpeg grab now has `env=dict(os.environ)`; it is a uv child that cannot import `_lib`). A sentinel test sets `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` and a token and checks no child sees them.
Evidence: `ChildEnvironment` tests. Observation, not P06's file: `_lib/envsafe._SECRET_NAME` does not match names such as `TAILSCALE_AUTHKEY`. The test therefore checks the sentinel names and `ANTHROPIC*` / `OPENAI*` only. The owner of `_lib` should add `AUTHKEY`.

B8 `run.py:253` every non-rehearsal source becomes `postable: true`. CONFIRMED.
Fix: `rights_for` keeps the source's `postable` and consent. It sets postable only when the licence says consent is recorded and not "NOT recorded". A swap without `--consent` stays not postable. Consent text is no longer asserted unconditionally.
Evidence: tests in `test_review_fixes.py`. Rehearsal `rights.json`: `internal_rehearsal: true`, scope "not postable".

## WARN

W1 `run.py:158` overrides validated only for global existence. CONFIRMED.
Fix: `--pick` must name a take of that line and a complete take (coverage 1.0, no unheard words). `parse_decide` rejects an empty word. A missing word needs a `--decide`.
Evidence: `cut revise --pick L3=L3-t2` now stops: "take L3-t2 is not a complete take of L3 (coverage 0.818; words not heard: ['short', 'every'])". The acceptance v2 uses L3-t3, which is complete.

W2 `run.py:152` revision reuses an old transcript after a footage swap. CONFIRMED.
Fix: the source sha256 is compared with the base version. A changed source drops picks and restore points and re-transcribes into a sha-keyed cache (`transcript-<sha8>.json`).
Evidence: test in `test_review_fixes.py`; the `say(...)` message "the footage changed since the base version".

W3 `render.py:165` caption phrases overlap in the proof shot. CONFIRMED, and found a second cause during the real run.
Fix: `BLOCK_PATCHES` patch the built HyperFrames word-caption composition (`compositions/word-caption.html`): a chunk never starts arriving before the last one is gone (`prevEnd`); the arrival is shortened to fit the chunk (`d: ed`) and the exit starts after the arrival (`t0 + ed`). Without that, a 0.28 s one-word chunk ("simple.") started its exit inside its own 0.45 s arrival tween, was never faded out, and sat under every later chunk. `chunk_schedule` mirrors the arithmetic; `caption-schedule.json` is written at render time and shipped. Each patch must match exactly once or the build stops. The patch first ran against `index.html` and failed ("found 0 times"); it now acts on the composition file.
Evidence: new QC checks `captions.schedule`, `captions.no_overlap`, `captions.late`, `captions.no_overlap_frames` (19 of 19 clean), `captions.ocr` (now fails on stray text from another chunk). Tests in `test_review_fixes.py` and `test_checks.py`.

W4 `runner.py:43` WER and timing use cues regenerated from the EDL. CONFIRMED.
Fix: `captions.vtt` is read and compared with the cues; the schedule is checked against the cues; rendered frames are read by OCR (`captions.ocr`) at the middle of each chunk and just after each arrival. Offset is measured against the independent re-transcription and an independent loudness onset check.
Evidence: v1 `captions.vtt` 20 blocks 0 differ, `captions.schedule` 20 chunks 62 words, `captions.offset` median 7 ms p95 17 ms, `captions.onset` median 4 ms p95 10 ms.

W5 `checks.py:252` frames with no detected caption box were discarded. CONFIRMED.
Fix: a sample frame with no caption box fails (`safe_zone_check` counts frames with no caption); sampling comes from the schedule so every chunk is sampled. The search runs over the whole caption area.
Evidence: v1 `captions.safe_zone` "20/20 frames inside ...; 0 with no caption". Negative test present.

W6 `pixels.py:79` contrast assumed white text. CONFIRMED.
Fix: the measurement takes the white and the violet (#847dff) pixels separately, each at its own luminance (5th percentile foreground) against the 95th-percentile background. The scrim in `render.py` (`SCRIM`) was darkened so violet reaches 4.5:1.
Evidence: v1 `captions.contrast` worst 4.72:1 (white 18:1). It is a thin margin on rehearsal footage; recorded as a watch item in `human-open.json`.

W7 `checks.py:399` zero scanned frames can pass. CONFIRMED.
Fix: see B5. Coverage, OCR and Jev completeness are required.
Evidence: negative tests; v1 `sensitive.coverage`, `sensitive.jev`.

W8 `checks.py:377` the nine-rule table is not a complete gate. CONFIRMED.
Fix: `ck.rules(...)` gives every rule an evidenced check with evidence in the table. Rule 1 is shown by a static scan of `cut/` and `qc/` for publish paths. Rules 2, 3, 6 scan text and frames. Rule 4 checks no other-business name. Rule 5 checks consent in `rights.json`. Rule 7 is a Jev first-frame judgment, with a human item when Jev is down. Rule 8 is the sensitive scan. Rule 9 checks each script line's `evidence_ref`. A rule that needs a person enters `needs_person`.
Evidence: v1 `qc.json` `rules` table (nine rules, evidence per rule); `rules.publish_scan` 25 files 0 hits; `rules.staged` "0/7 script lines..." handled for rehearsal.

W9 `checks.py:307` day-label regex accepted "DAY 61". CONFIRMED.
Fix: strict match of "DAY 01" on a 4x upscaled crop, light and negated, at several times. A loose read only raises a warning item, never a pass.
Evidence: v1 `hook.day_label` "DAY 01". Tests for "DAY 61".

W10 `checks.py:57` D1 gaps. CONFIRMED (watermark: PARTLY).
Fix: High profile required; bitrate required and within 8 to 12 Mbps; the proxy is required and 4 MB or less at 480x854; the watermark check reads the four corners of sampled frames (12 corner reads) instead of metadata tags.
Evidence: v1 `container.*` all ok (bitrate 9.04 Mbps, profile High). Limit: a corner read cannot prove the absence of a watermark elsewhere in the frame.

W11 `checks.py:286` D4 never checked the first frame; begging regex too narrow. CONFIRMED.
Fix: `hook.first_frame_content` (pixel spread) and `hook.first_frame` (Jev image judgment, subject probability). Jev down gives a human item, never a pass. The ending check covers the spoken ending and the displayed question and rejects follow requests. During the final run the Jev image reference was rejected until it also appeared in the state; fixed in `first_frame_checks`.
Evidence: v1 `hook.first_frame` p=0.81, `rules.ai_person` p=0.11, `hook.first_frame_content` 10.8, `ending.no_begging` clean. Tests with "Follow me?".

W12 `review.template.html:273` cut replay played through discarded footage. CONFIRMED.
Fix: the original side is `original-excerpts-360.mp4`, which holds only the 2 s windows; `srcToX` and `xToSrc` map between source time and excerpt time and `replayCut` plays each cut's before and after windows together.
Evidence: opened `v3/review.html` in headless Chromium: page renders, no console errors, replay and "play both" buttons clicked without error. Limit: headless Chromium here does not decode the H.264 videos, so playback itself was not seen.

W13 `run.py:98` "restore the word at 00:12" failed on empty removals. CONFIRMED.
Fix: the acceptance chain now has a real removal. v2 uses L3-t3 (its "Ah." filler is cut). v3 is `restore the word at 00:08`, which restores "Ah." (`change-request-v3.json`: resolved at 8.07 s, src 94.33 s). Restoring a leading filler that is not a cut still reports "the cut has no removed stretch to restore".
Evidence: `change-request-v3.json` (`v1_unchanged: true`, 126.5 s, within limit). v3 QC 57/57.

W14 `review.template.html:322` shell command built with double quotes. CONFIRMED.
Fix: `shq()` single-quote escaping for the note, the pick and the hook.
Evidence: template source; page opens and the revise box builds.

W15 `run.py:303` `verify_pack` did not require full manifest coverage. CONFIRMED.
Fix: `PACK_FILES` must all be listed in `manifest.outputs` with matching hashes; the QC file's structure and its sha binding to the final are validated; the final video may be absent only when `final_absent` is stated (ignored finals).
Evidence: v3 `cut status`: checked 21, missing 0, ok true. Tamper tests (emptied outputs, edited qc.json, swapped video) fail.

W16 `qc/cli.py:17` QC rerun overwrote a finished pack. CONFIRMED.
Fix: when `manifest.json` exists, `engine qc run` writes `qc-rerun-<time>.json` in the work folder and leaves the pack unchanged.
Evidence: test; message "the pack is finished and unchanged".

W17 `ingest.py:47` no HDR handling. CONFIRMED.
Fix: ffprobe transfer and primaries are read; HDR (PQ or HLG, bt2020) is refused with capture instructions (zscale is not assumed).
Evidence: tests in `test_core.py` and `test_review_fixes.py`.

W18 `qc/tests/test_checks.py:24` weak tests. CONFIRMED.
Fix: negative cases for container, WER, offset, onset, loudness, peak, caption geometry, contrast, font, repeated take, dead air, hook length, begging ending, VTT, schedule, tick, tamper. The seeded negation test now also runs through the production editing path (`seeded_edl`). The suites now hold 54 QC tests and 48 cut tests, plus the seeded runs.
Evidence: test runs above.

W19 `.gitignore:9` blanket MP4 exception. CONFIRMED.
Fix: finals (`07-outputs/**/final-9x16.mp4`, about 26 MB each) are ignored again; the small review proxies (1.7 MB) and excerpts (0.35 MB) stay. A pack without its final verifies as `final_absent` and the final's sha256 stays in `manifest.json` and `qc.json`. `git check-ignore` confirms it; `git ls-files --others` shows 6 mp4 files, all small. File not owned by P06 (see top).

## Not verified by a real run or by a person
- Headless Chromium here cannot decode H.264, so compare and replay playback was not watched.
- Contrast margin is thin: violet text measures 4.72:1 against the 4.5:1 limit on the rehearsal footage.
- Jev answered the first-frame and AI-person questions on a terminal replay; a person must confirm on real phone footage.
- The privacy tick, the 90 s reviewer test, the safe-zone phone check, phone footage and approval stay open in `07-outputs/acceptance-01/day01/human-open.json`.

## Round 2 (fix loop cluster 3): W10 full-frame watermark read

- W10 (watermark: PARTLY). The corner OCR missed a vendor mark placed mid-frame. `03-pipelines/qc/checks.py` now also OCRs the whole frame (2x, gray, tesseract psm 11) at 0.5, 3, 6, 9, 12, 15 and 18 s (under the duration) and matches `VENDOR_RE` (editor and stock vendor names); corner reads keep `WATERMARK_RE`, so caption words in the caption band do not trip it. `08-audit/checks/D1.py` repeats the same full-frame read at up to 7 times. Test: `test_mid_frame_vendor_mark_fails_but_caption_handles_do_not` in `qc/tests/test_checks.py` (47 pass). Status: fixed. D1 changed, so its Sol record needs the orchestrator's confirm pass.
