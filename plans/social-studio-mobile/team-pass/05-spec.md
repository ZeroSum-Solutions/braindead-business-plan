# Social Studio — build spec (as cut by Rick), 2026-11-28

Author: Matt (MAD-38). Inputs: `01-essence.md`, `02-research.md`, `03-verification.md`, `04-risk-review.md`, `constraints.md`, `scout/references.md`, board answers on MAD-32. Labels: FACT (source, date), ASSUMPTION, DECISION (who, date). SCOPE.md wins over everything here. Nothing below edits PLAN.md or BUILD-SPEC.md; ticket 01 applies the change lines.

Files: `P` = `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/PLAN.md`, `B` = same folder `BUILD-SPEC.md`.

## 1. What gets built

Film once on the phone, get a captioned cut in under a minute, fix it with a thumb, and watch the app stop making the fixes you keep making. iPhone SwiftUI app plus a Mac `studio-bridge` (Python 3.12, FastAPI, `127.0.0.1:8840`, tailnet Serve only). Discover, Plan and Schedule are thin stubs. The master (HyperFrames) is built; the approval digest is built only as far as "Post to local feed" needs it.

**16 builder days** (DECISION Matt, 2026-11-28): Rick's 15.5 plus 0.5 for phase 0 additions (script step, H.264 mono check, fixtures, `cut studio` compare). FACT: PLAN §10 says 18.5 (`P` L446–497); Rick's cut is `01-essence.md`.

## 2. Phase 0 first, with the stop rule

1. Ticket 01: apply the change lines (§4).
2. Ticket 02: scaffold, verify script, fixtures, pins.
3. Ticket 03: **rate nine no-model first cuts.** The nine real clips are `IMG_0284–0286` (2026-11-17) and `IMG_0306–0311` (2026-11-19) under `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/raw/` (FACT, listed 2026-11-28; all HDR HLG, 18–113 s). Each runs `cut assemble` (SDR copy), a script step (`cut script <file> --day --lane`), then `cut run --no-model --local-only`. Devin rates each LOVE, LIKE or SKIP.
4. **STOP RULE:** if most of the nine are SKIP, stop and tell Devin before phase 1. Also stop if 60 s fails with H.264 mono and draft priority, and Devin refuses an idle-Mac target.
5. M1 feel test (10 min, owner): `day01` v1 against v2 side by side. If Devin cannot feel 0.1–0.3 s, replace the three defaults with what the log shows he fixes.
6. Tickets 04 and 05: timing script with exit codes; device install and capture check. Ticket 06 waits for 03, 04 and 05.

**Private lane rule** (FACT, `cut/common.py` `require_private_lane`, 2026-11-28): lanes must match `real-footage(-[a-z0-9-]+)?`. DECISION board 2026-11-28: days 51–59 and the fixture day 70 use lane `real-footage-ss-p0`; day 01 keeps `real-footage`. Ticket 02 adds an engine ignore rule for the whole `07-outputs/real-footage*/` lane (pack JSON and HTML are not ignored today) and rewrites the nine `footage-index.json` paths to absolute ones. Ticket 03 copies the day-01 assets (main checkout only) into the worktree for M1. Packs, scripts and ratings live under `~/Library/Application Support/Social Studio/p0/`. Ticket 03 is High: real footage.

FACT (engine read 2026-11-28): `cut run` is script-led (`run.py:411` reads `script.json`; `take_choice` maps takes to script lines), so each clip needs a `script.json` written from its transcript. `cut assemble` prints this step. No script-free path exists. FACT: `day01/v1` used a model or score fallback, so no true no-model cut was ever rated (`02-research.md`).

## 3. Phases, tickets, days

| Phase | Days | Tickets |
|---|---|---|
| 0 | 2.0 | 01 change lines (0.25), 02 scaffold (0.5), 03 nine cuts (0.25), 04 timing (0.5), 05 device capture (0.5) |
| 1 | 5.0 | 06 pairing and boundary (1), 07 upload, resume, Photos picker, script step (1.25), 08 draft worker (1.75), 09 draft player and progress UI (1) |
| 2 | 4.0 | 10 timeline ops and undo (1.5), 11 Touch-up screen (1.25), 12 Reel proposals and master (1.25) |
| 3 | 1.5 | 13 read-only Discover, Plan, Schedule stubs |
| 4 | 1.0 | 14 Post to feed and rating |
| 5 | 2.5 | 15 distiller and baseline replay (1.25), 16 Revert and change log (0.75), 17 Learn charts (0.5) |

DECISION Rick: real filming starts at the end of phase 2, one video a day for three days; phases 3–4 run meanwhile. Seeded demo is the fallback.

## 4. Change lines (exact)

### Researcher (`02-research.md` §5)
- **R1** `P` §10 phase 0, after the SDR-copy line: add "Import the nine real clips (SDR copy, then script step). Devin rates each no-model first cut LOVE, LIKE or SKIP. If most are SKIP, stop and tell Devin before phase 1."
- **R2** `P` §9.1 rule: add "Phases 2 to 4 only log fixes (all op kinds). The automatic move is built in phase 5 only if the log meets the pass line on the owner sheet."
- **R3** `P` §10 phase 5 "Done when": after "in a unit test" add "and on Devin's real log if the pass line is met; if not, the card says 'not enough repeats yet'".
- **R4** Scout change 1: change "never found by loudness" to "found from aligned word gaps and `MAX_PAUSE`; levels only place the cut inside the gap, as the engine does".
- **R5** Scout change 6 / `P` §8.3 Film: change "A 6-minute take…" to "Each line is saved before the next shows; one tap goes back a line."
- **R6** `P` §10 phase 0: add the L2 capture setting (H.264 mono) and the combined `say` plus clap/flash fixture (L4, A2).

### Scout (kept)
- **S1** `P` §8.4 v1 row 1: add "Cut 4 pauses, 2 fillers", shown as a list; one tap restores each. Pauses are gaps between aligned word times above the pad; fillers come from `takes.FILLERS` (`takes.py:17`).
- **S2** `P` L190 Draft row: change to "take choice by score, cut list (pauses from word gaps, fillers from `takes.FILLERS`), caption layout".
- **S3** `P` §10 phase 2 "Done when": add "force-quit during a thumb edit, relaunch: same timeline, undo stack and playhead".
- **S4** `P` §12: add row `auto-edit` (LochlanMacQueen): read `speech_spans` only; GPL-3.0 against Apache-2.0, allowed by SCOPE.md; entry in `THIRD_PARTY.md`.

### Rick: SCOPE against PLAN
- **K1** `P` §9 table rank 4 and L491 (simulated generator): change to "use `data/_rehearsal` (24 posts, 75 metric rows, `bin/engine learn review --rehearsal`); no new generator".
- **K2** `P` §12: name the growth skills `marketing-loops`, `social`, `reverse-engineer-marketing`.
- **K3** `P` §12: add the Postiz note; OpenChatCut, VoiceStudio and palmier-pro read "not evaluated".
- **K4** `P` §9 / §13: add "virality predictor not used in v1".
- **K5** `P` §10 durations: phase 0 "2 d", phase 3 "1.5 d", phase 4 "1 d", phase 5 "2.5 d", total "16 d"; the `P` L54 build order says "~16 days".

### Lauren (`03-verification.md`)
- **L1** `P` L69 "The Mac transcribes the real clip in 1.2 s." → "The Mac transcribes a 58 s clip in 16 to 19 s." `P` L81 "whisper 1.2 s, alignment not timed yet" → "whisper 11.8 s (11 spawns) plus alignment 6.8 s on a 58 s clip". Use 16–19 s in every budget.
- **L2** `P` §5.2: add "Engine steps run in a child process per job, as `uv run --no-project --python 3.12 python -m …`; `ZS_CUT_LANE` and `ZS_ENGINE_ROOT` are set only in that child. The bridge venv is Python 3.12 and never imports torch."
- **L3** `P` §5.2: add "The bridge runs on this MacBook Pro, lid open, on power. It refuses a job with under 5 GB free."
- **L4** `B` §1: `<tailnet>` → `tail908c18`. Line 10: media URLs are signed with the separate media-signing key (A1), scoped to one immutable object; add a fixed test vector, an injectable clock, `exp` = unix seconds.
- **L5** `B` line 17 "HEVC 8-bit or H.264" → "H.264 8-bit". Line 18 "AAC, 48 kHz" → "AAC, 48 kHz, mono". `P` L339 the same. Add "audio and video `start_time` differ by under one frame (33 ms); the bridge refuses a file where they do not".
- **L6** `B` §3: `409` carries the right `Upload-Offset`; a repeated accepted range returns `204`; `finish` before `size` bytes returns `409`; maximum PATCH 8 MB; path `~/Library/Application Support/Social Studio/uploads/<upload_id>`.
- **L7** `B` §4: `source.json` gets `schema: raw-source-v1`, `day`, `kind` (`real_footage`), `file`, `sha256`. Caption lines are new code (`phrases()` at `cut/pack.py:18` has no word IDs or line breaks) with a parity test. `bridge/schemas/timeline-v1.json` is a phase 1 deliverable; every reply validates against it.
- **L8** `B` §5: `set_pad` → "phase 2, test after the engine change (`build_edl` has no pad arguments)". Negation test reuses `cut/tests/test_asked_cut.py:53 test_never_cuts_a_negation`.
- **L9** `B` §6: `qc` = list of `{check, ok}`; pass = all ok. The master time limit is an exit code in `phase0.py`.
- **L10** `B` §7: SSE framing `id: <seq>`, `event:`, `data:` JSON; `Last-Event-ID` resume; one example payload per `card_type`.
- **L11** `B` add rows: `GET /v1/health`, `/v1/brand`, `/v1/scripts/today`, `POST /v1/reel/messages`, `GET` master record, Range plus `403` on `GET /v1/media/:id`, `markers.json` upload with unit seconds, reply shapes of undo, redo, final, proposals keep/drop (undo needs `client_id`).
- **L12** `B` L96 → "The digest is `gate/envelope.py` `digest()` over an envelope with `payload.caption`, `destination = <platform>:<account>` and `files` hashed by the bridge from the stored draft or master. The phone's `video_sha256` is not trusted." One fixed test vector. Do not use `verify/decisions.py` or `intel/approval.py`.
- **L13** `B` §9: replace the table list with `bridge/migrations/0001.sql`, `PRAGMA user_version=1`, and a test that applies it to an empty database.
- **L14** `B` §10 "Prints" → "exits non-zero when a warm engine step exceeds 30 s, a master exceeds 5 min, the live-tree hash changes, or a step is missing". Cold = new process; warm = second job in the same process. Live-tree hash = `git ls-files` content hash plus (path, size, mtime) of ignored files.
- **L15** `P` L95 "ffmpeg 9.0.2" → "the versions in the social-studio branch's own `02-stack/versions.lock.json` (installed: ffmpeg 9.1, ffprobe 9.1, whisper-cli 1.9.6)"; one reviewed commit on that branch only.
- **L16** `P` §5.1: add `social-studio/ENGINE_PIN` (SHA), `checks/known-failures.txt` (`test_review_fixes.py:259 test_intact_pack_verifies`), `checks/fixtures.sha256`, and `scripts/verify.sh` as in `03-verify.proposal.sh`.

### Addy (`04-risk-review.md`)
- **A1** `B` §§1, 9, `P` §§5.1–5.2, 7: add a Serve/Funnel route-target check across every port (phone-only Serve; startup refuses any public route to the bridge), local revoke and re-pair, redacted query strings and headers, a separate media-signing key scoped to immutable IDs with authenticated renewal and signatures bound to the immutable object, private artifacts (including pack metadata) outside Git-visible paths, fixed argv with allowlisted environments, media workers isolated from provider CLIs, Reel with typed fields and no tool authority (pattern: `intel/judge.py:90–111`). Test: `test_boundary.py`.
- **A2** `B` §§3, 4, 7, `P` risks 3 and 10: add serialized durable offsets, bounded streaming with reserved disk, server-owned paths, media validation, idempotent finish and enqueue, snapshot resync for expired events, iOS session reattached before any remainder. Test: `test_upload.py`.
- **A3** `B` §§2, 10, `P` risks 1, 2, 4, 9: add preflight (8-bit H.264, portrait, 30 fps, mono AAC 48 kHz), source PTS and audio origin recorded, measured aligner and queue delay, one caption schedule for both painters, a draft timed during a master, recordings kept with the line to refilm, master QC reported apart from playback, full phone-export fallback timed.
- **A4** `B` §§5, 6, 8, 9: batch, head and receipt commit together; an identical retry is checked before the head; JSONL is an export; the approved snapshot is resolved server-side (immutable source, revision bytes, exact caption, simulated destination, canonical JSON); Feed resolves it; a newer master needs re-approval; failed-QC masters are labelled and never default. Test: `test_revisions.py`.
- **A5** `B` §5, `P` risks 5, 7, §§8.2, 9.3: cuts validate against the final snapped EDL; refresh is `intel run --skip-models --skip-demand --skip-transcripts` from the pinned root; hook classifier stays behind quota; holdout = disjoint source IDs; show evaluation count and "insufficient evidence". Test: `test_policy.py`.

### Board
- **D1** `P` §5.3 (L188–201): add "A draft does not interrupt a running master; it goes next, ahead of any waiting master or refresh. The receipt shows the measured time, the queue wait and the slowest stage. If a busy Mac misses 60 s, v1 states an idle-Mac target. No audio-first path."
- **D2** `P` §5.4: add "Seeing the draft on reopen is the done check. The background notification needs its own device proof."
- **D3** `P` §5.2: add "Tailnet Serve only, never Funnel. The Funnel on port 10000 belongs to the Claude proxy; leave it alone."
- **D4** `P` §8.2 / §8.5: Discover, Plan, Schedule are stubs until film, fix and learn work.

## 5. Numbers and decisions

- Draft target: under 60 s, Done tap to first playable captioned frame, median of three fresh takes on an idle Mac, upload included. FACT (Lauren, 2026-11-28): 58 s clip transcribes in 16–19 s (15.9, 15.7, 18.8); H.264 mono ingest 0.2 s; 480p proxy 1.4 s; SDR copy 4.2 s (HDR clips only). ASSUMPTION: about 20 s engine plus upload fits 60 s on an idle Mac; ticket 08 measures it.
- Capacity (ASSUMPTION Matt, 2026-11-28): per-upload limit 1 GB; staging budget 20 GB; free-space floor 5 GB; partial lifetime 48 h (copies only; the phone keeps the original); 250 MB resume fixture.
- **Pass line** (DECISION Devin, board, 2026-11-28): same setting, same direction, at least one frame (0.033 s), in two of three real videos. Written before filming. It is the prototype gate for building the automatic move; once built, each setting follows PLAN §9.1's cadence (3 of the last 4 videos).
- Learning stays three settings: `pre_roll` 0.10–0.40 s, `line_pad` 0.04–0.20 s, zoom. All fix kinds are logged (M3).
- Approval digest (DECISION Matt, 2026-11-28): Rick cut the "approval-hash demo"; Addy and Lauren need bytes pinned for Post. Build `digest()` inside ticket 14 with no demo screen.
- No new paid vendor. No billed API. `ZS_SCRAPE_NO_FIRECRAWL=1` always. No push, deploy or contact.

## 6. Review tiers

Each ticket names its tier from `constraints.md`. Low: output check. Medium: one pass (acceptance, negative paths and user outcome, bar, standards). High: adds staff engineering, test engineering, security and web performance lenses. Mixed work is split, so UI and High logic are reviewed apart. Board 2026-11-28: ticket 03 is High (real footage); 02 and 04 use a synthetic fixture and stay Medium; 13 and 17 are fixture UI behind reviewed interfaces and stay Medium.

## 7. Ideas in scope now

R1 nine cuts (03), R2 `_rehearsal` (15), R3 "What you fixed" strip (11, 17), R4 Photos picker and script step (07), S1 pause/filler list (11), S2 force-quit test (10), S3 teleprompter tests shrunk (07), S4 `speech_spans` read, 2 h (08), L1 `cut studio` round trip, 2 h (04), L2 H.264 mono (05), L4/A2 `say` and clap/flash script (02), A1 slowest stage on the receipt (08), M1 feel test (03), M2 log first (15), M3 all fixes logged (10), M4 pass line (above), clap/flash failed-QC Post rehearsal (14; one extra 10 min device run).

## 8. Later (one list)

Taste duel (R5), caption style learning (S5), warm whisper/CTC worker (L3), `doctor` in `/v1/health` (L5), tap to compare (A3), Discover refresh and Rising, Scout role, hook_format Jev pass, hook builder and linter, campaigns, "Plan tomorrow", schedule sheet, caption edit, demo clock, "Ready to schedule" chain, simulated generator, planted preference, hook weights, master tied to a revision (unless risk 9 passes), Monid/ScrapeCreators/TubeLab, the 6-minute take, risk 6.
