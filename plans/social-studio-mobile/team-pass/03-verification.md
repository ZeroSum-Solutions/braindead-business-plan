# Social Studio verification, environment and topology · MAD-35 (Lauren)

Brownfield gap report. All FACT lines were run on Devin's MacBook Pro on 2026-11-28. "Worktree" means `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass` (branch `team/social-studio-pass`, from main `08596ce`). "Engine" means its `marketing-engine/`. Scratch files (clips, timing scripts) are in the run's temp folder and are not kept. Nothing was written to the engine, the main checkout or Devin's phone.

## 1. What exists

| Thing | Path | State |
|---|---|---|
| Plan, spec, scope | `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/{PLAN,BUILD-SPEC,SCOPE}.md` | Read. BUILD-SPEC says "not reviewed" (line 3). Reviewed in section 5. |
| Engine unit tests | `marketing-engine/03-pipelines/cut/tests/` (10 files) | `bin/engine test --only pipelines/cut` runs 133 tests in 2.4 s. 132 pass, 1 fails (see gap 7). |
| Engine health check | `bin/engine doctor` | FAIL on 3 lines (gap 4). Not called by `cut run` (grep of `03-pipelines/cut/*.py`: only `rehearsal*.py` mention it). |
| Engine env guard | `03-pipelines/_lib/envsafe.py` (`clean_env`) | Child processes get a cleaned environment. Doctor line `child-env` is ok. |
| iOS project to copy | `/Users/zero-suminc./projects/plant-stager-ios/ios/project.yml` | xcodegen 2.49.0 generates it; Xcode 27.2 builds it. |
| Signing | Keychain, Xcode | 3 valid identities (Apple Development, Developer ID, Apple Distribution), team `95537YH484`. |
| Phone | `xcrun devicectl list devices` | "Devin Wiggins's iPhone", iPhone 18 Pro Max, `available (paired)`. |
| Verify script, CI, bridge, app | none | Not created yet. `/Users/zero-suminc./projects/social-studio` and `.../social-studio-engine` do not exist (kept that way by rule). |

## 2. Facts checked (PLAN.md sections 4 and 5)

FACT = command run on 2026-11-28. "Holds" = the plan line is right. "Differs" = it is not.

| Plan line | Check | Result |
|---|---|---|
| 79 clip is HDR, 28.84 s, 65 MB | `ffprobe` on `marketing-engine/assets/raw/2026-11-19/IMG_0306.MOV` in the main checkout | **Holds.** HEVC `yuv420p10le`, `arib-std-b67`, 1080x1920, 30 fps, 28.84 s, 65,023,005 bytes. Audio is **stereo** 48 kHz AAC. All 9 real clips in `2026-11-17` and `2026-11-19` are HLG HDR; the longest is 112.5 s (`IMG_0309`). There is no SDR real clip. |
| 80 engine refuses HDR; SDR copy needed | `cut/ingest.py:48-49`; `cut.assemble.sdr_copy()` on IMG_0306 | **Holds.** The converter exists: `assemble.sdr_copy` (macOS `avconvert`) made an SDR copy in 4.2 s: H.264, `bt709`, 1080x1920, 30 fps, **stereo** AAC. It still triggers a re-encode in ingest (gap 2). |
| 81, 69 transcribe "1.2 s" | `whisper-cli` large-v3-turbo, one whole-file run on IMG_0306 audio | **Holds for that call:** 1.18 s and 1.51 s. **It is not the engine's path.** |
| 81 alignment "not timed" | `timing.transcribe_timed()` (the engine's real call) on the same clip, then on a 58 s clip | **Differs by 10x.** 29 s clip: 33.8 s first run (uv built torch), 13.7 s warm. 58 s clip: 15.9 s and 15.7 s; an instrumented run took 18.8 s: 11 `whisper-cli` spawns 11.8 s, one `uv run torch` CTC call 6.8 s. |
| 82 480p proxy 2.2 s | `ffmpeg ... h264_videotoolbox` scale 480 on the 28.8 s SDR copy | **Holds, faster:** 1.4 s. |
| 83 acceptance-02 times | Read `08-audit/acceptance-02/result.md` earlier in this pass | Not re-run (34 min). Plan wording matches the file. |
| 84 `edl-v1` float seconds | `cut/edl.py:340` | **Holds** (`"schema": "edl-v1"`, `duration` in seconds). |
| 85 lane and day | `cut/common.py:89-98` (`raw_dir`, `work_dir`); `cli.py:110` | **Holds.** Path is `<root>/assets/raw/<lane>/day-NN`. |
| 86 constants `PRE_ROLL`, `LINE_PAD`, `KEEP_PAD`; `TIGHT` | `edl.py` constants; `build_edl` signature | **Holds.** `build_edl(...)` has no pad argument. |
| 87 no-model cut | `cut/cli.py:211` `--no-model`; `common.force_local_only` | **Holds.** |
| 88-92 learn files, recipes, `phrases()`, script-v1 keys, roles | `ls`; `cut/assemble.py:281` `SCRIPT_KEYS` | **Hold.** |
| 91 four `.woff2` fonts | `ls 05-brand/fonts` | **Holds** (also `LICENSES.md`). |
| 93 picks 42/23/26 | Read earlier | **Holds** (91 picks). |
| 94 Tailscale, 2 funnels, 8840 free | `tailscale serve status`, `tailscale funnel status`, `lsof -iTCP:8840` | **Holds.** Funnels: `:10000` -> `127.0.0.1:11455` (the Claude proxy) and `:8443` -> `127.0.0.1:8000`. 8840 is free. Tailnet name is `tail908c18`. |
| 95 ffmpeg 9.1, no drawtext/subtitles/ass; pin 9.0.2 | `ffmpeg -filters`; `02-stack/versions.lock.json`; `bin/engine doctor` | **Holds, and worse:** no `zscale` or `libplacebo` either (doctor `tone-map: no`). Doctor FAILS on ffmpeg, ffprobe (9.1 vs exact 9.0.2) and whisper-cli (1.9.6 vs exact 1.9.5_2). |
| 96 APE SHIP rule | `plans/ape-ship-mobile/DESIGN.md` lines 10 and 255 | **Holds** (main checkout). |
| 115 HyperFrames | `npx` cache; doctor line `hyperframes-golden-diff` | **Holds.** 0.9.70 is cached; golden diff passes (SSIM mean 0.9996 over 60 frames). Not on PATH (the engine calls `npx hyperframes@0.9.70`). A 0.9.77 is also cached; never call it bare. |
| 125 worktree of the main repo | `git worktree list` in the main checkout | **Feasible.** 2 worktrees exist already, no `social-studio*` branch. This worktree is 512 MB. 183 GiB free. The engine is a subfolder of the repo (`marketing-engine/`), so the worktree is the whole repo. |
| 136 trend refresh appends to tracked `data/*.jsonl` | `git ls-files marketing-engine/data` | **Holds.** 45 tracked files; `data/.writer.lock` is git-ignored. |
| 142 `/assets` ignored, worktree starts without it | `git check-ignore -v marketing-engine/assets/raw` | **Holds** (`.gitignore:2`). Main's `assets/` is 5.7 GB. |
| 150 launchd label, port | `launchctl list \| grep social-studio` | Nothing loaded: label free. 57 `com.zs.*` jobs run. |
| 152 funnel check at start | `tailscale funnel status` | **Works** from the shell; it prints the two funnels above. |
| 155 `caffeinate -i` | `which caffeinate`; `pmset -g` | Present. System sleep is set to 0 (never) now, display sleep 90 min, on AC. It is a laptop: a closed lid sleeps it (see topology). |
| 63 signing works | `security find-identity -v -p codesigning`; `xcodegen generate` + `xcodebuild build` on a copy | **Holds for compile.** Copy of `project.yml` generated in <1 s and built for the simulator, unsigned, in 65 s, `BUILD SUCCEEDED`. **Not proven:** a signed install of a new bundle ID (needs one device build; I did not install on the phone). |
| 193 "warm worker" | Read `cut/timing.py`, `grep` for a worker | **Differs.** None exists. `ctc_worker.py` runs only as a one-shot `uv run --no-project --with torch --with transformers` subprocess. |
| 193 steps callable apart | Script calling `ingest.ingest`, `timing.transcribe_timed`, `assemble.sdr_copy` with `ZS_ENGINE_ROOT` set to a scratch folder | **Holds.** Run apart, with no tracked file changed (`git status` clean before and after). Two catches: a scratch root needs its own `05-brand/lexicon.txt` and `02-stack/versions.lock.json` (it raised `FileNotFoundError` without them), and lane and root are read from process-wide env on every call (gap 5). I did not run `take_choice` or `build_edl` apart. |

Tools, versions: ffmpeg/ffprobe 9.1, whisper-cli 1.9.6, uv 0.13.10, python3 3.12.13, node 24.22.1, yt-dlp 2026.11.23, xcodegen 2.49.0, Xcode 27.2 (27B52), tailscale 1.102.2, `zsvault`, `qrencode`, `caffeinate`, `avconvert` all present. `hyperframes` is not on PATH.

## 3. Gaps (ranked)

**1. The draft engine budget is already spent. High.** FACT: on a 58 s clip the engine's transcript step costs 16-19 s (11 whisper spawns 11.8 s + CTC alignment 6.8 s). If the capture is HEVC or stereo, ingest re-encodes for 10.1 s more (gap 2). That is 26-29 s of the 30 s "engine steps alone" target (`PLAN.md:190`), before take choice, `build_edl` and caption layout. Take choice and `build_edl` were not timed. The plan's "warm worker" (`PLAN.md:193`) is new code, not an existing function. The plan's risk 1 (`PLAN.md:503`) already says time it, but the "1.2 s" figure at lines 69 and 81 will mislead a builder.
- Fill: DECISION (Lauren, 2026-11-28): change `PLAN.md` line 69 "The Mac transcribes the real clip in 1.2 s." to "The Mac transcribes a 58 s clip in about 16 s through the engine's own path (per-line whisper plus CTC alignment); one whole-file whisper call takes 1.2 s for a 29 s clip." Change line 81 the same way and replace "not timed yet" with the 6.8 s CTC figure. Phase 0 keeps its job: time the whole draft, and decide between the warm worker and one whole-file whisper call.

**2. The capture contract forces a re-encode. High.** FACT (`BUILD-SPEC.md:17-18`, `cut/ingest.py:21-28,68-73`): ingest skips its re-encode only for H.264, yuv420p, 1080x1920, 30 fps and AAC mono. Measured on a 58 s clip: H.264 mono 0.2 s; HEVC stereo 10.1 s (libx264 crf14 preset medium). The engine's own SDR copy is stereo too. Addy's review reached the same point from the risk side (`04-risk-review.md`, item 3).
- Fill: DECISION (Lauren, 2026-11-28): change `BUILD-SPEC.md` line 17 "HEVC 8-bit or H.264" to "H.264 8-bit", and line 18 "AAC, 48 kHz" to "AAC, 48 kHz, mono (one channel; the app records one mic channel)". Change `PLAN.md` line 339 the same way. If the phone cannot write mono AAC, the Mac adds a stereo-to-mono audio-only step (`-c:v copy`), not a video re-encode: ASSUMPTION, needs the phase 0 check.

**3. No 60 s SDR test clip exists, and the first-word check has no ground truth. High.** FACT: all 9 real clips are HDR; the plan's phase 0 asks Devin to "film one 60 s SDR clip" (`PLAN.md:461`) and BUILD-SPEC section 2 asks the first word to match "within one frame" without saying against what. FACT: `start_time` of audio and video is 0.000 in IMG_0306, its SDR copy and my test files, so offset drift is not seen on these.
- Fill: a fixture that needs no person (section 4): SDR H.264 mono, 57.7 s, made from IMG_0306's speech looped twice over a `testsrc2` picture. I built it in the scratch folder (ffmpeg commands in section 4). Its speech belongs to Devin, so it stays out of git, at `/Users/zero-suminc./Library/Application Support/Social Studio/fixtures/sdr60.mov`. DECISION (Lauren): the one-frame check uses a second fixture made with macOS `say` plus `adelay` (the engine's own rehearsal does this), so the true onset is known by construction. This is a phase 0 ticket.

**4. `engine doctor` fails on this Mac, and the worktree would inherit the pins. High.** FACT: `bin/engine doctor` result `FAIL: version:ffmpeg, version:ffprobe, version:whisper-cli`. `versions.lock.json` says "A person changes a pin; agents do not." Doctor does not block `cut run`, so drafts still run, but the plan quotes "engine pins 9.0.2" (`PLAN.md:95`) and master QC and loudness claims rest on pinned tools.
- Fill: DECISION needed from Devin (Question 1). Until then: ASSUMPTION that the branch `social-studio` records the installed tool versions in its own `versions.lock.json` as one reviewed commit, and `verify --tier mac` runs `bin/engine doctor` and lists the three lines instead of hiding them.

**5. Lane and root are process-wide; the bridge imports engine functions. Medium.** FACT (`cut/common.py:42-56`, `_lib/paths.py`): `ZS_CUT_LANE` and `ZS_ENGINE_ROOT` are read from `os.environ` on every call. The bridge queue runs one heavy job at a time (`PLAN.md:182`), which makes this safe only if nothing else in the bridge calls engine code while a job runs (health, discover, refresh).
- Fill: DECISION (Lauren): each engine job runs as one child process of `uv run --no-project --python 3.12 python -m ...` with lane and root set for that child only. The extra start time was not measured (ASSUMPTION: under 1 s). It makes the "hash of the live tree" check meaningful. Needs one line in `PLAN.md` section 5.2: "Engine steps run in a child process per job; lane and root are set only in that child."

**6. A public funnel exposes the Claude subscription proxy. High (outside this project).** FACT: `tailscale funnel status` lists `https://devins-macbook-pro.tail908c18.ts.net:10000` proxying `http://127.0.0.1:11455`, which `~/AGENTS.md` names as the Claude proxy. Port 8443 is also public (to 127.0.0.1:8000). I did not change anything. See Question 3.

**7. A clean worktree fails one engine test. Low.** FACT: `bin/engine test --only pipelines/cut` -> 133 tests, 1 failure: `test_review_fixes.py:259 test_intact_pack_verifies` ("file missing" under `assets/raw/day-01/`). The worktree has no git-ignored `assets/`.
- Fill: `verify` compares the failing test names with `checks/known-failures.txt` (one line now, with this reason) instead of excluding the file. A different failure, or this one passing, makes verify fail until the list is edited, so the list cannot rot.

**8. The plan skips an engine round trip that already exists. Medium.** FACT: `cut studio`, `cut where` and `cut studio-apply` exist (`cut/cli.py`, `cut/studio.py`): an export and a "hand edits become a change request" import. The plan does not mention them. See Idea 1.

**9. The bridge's two Python worlds are not stated. Medium.** FACT: the engine is stdlib-only Python 3.12 run by `uv run --no-project`; CTC alignment needs torch through a separate uv environment. FastAPI needs its own venv. `PLAN.md:140` says "the bridge imports the engine's Python functions", which works with `sys.path` only if the bridge also runs on 3.12 and never imports torch. ASSUMPTION: bridge venv on 3.12, engine imported by path inside the child process of gap 5.

## 4. The verify command (proposal)

One command proves a ticket. The script is `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/03-verify.proposal.sh`. It goes to `social-studio/scripts/verify.sh` after G2.

| Call | What it runs | Time (est.) | Who calls it |
|---|---|---|---|
| `scripts/verify.sh` | dotenv guard, keyless step, bridge tests, contract tests, engine pin and clean-tracked check, 133 engine cut tests, `xcodegen` + simulator build | 1.5 min (build 65 s, tests 3 s: measured) | Builder, and CI (calls this exact line, repeats no step) |
| `--tier mac` | fast + `engine doctor` + engine steps on `sdr60.mov` + `bridge/scripts/phase0.py` | 2 min | Builder, on the Mac |
| `--tier device` | mac + install on the paired phone + Done-to-playback stopwatch | human present | Devin or Builder, phase gates |
| `--ticket P1-3` | any tier + `checks/P1-3.sh`, the check named in the ticket's "Done when" | adds the ticket's check | Every ticket |

Rules in the script (each is tested by a case in `--selftest`):

- **Dotenv guard.** FACT: `find` over the worktree and the plant-stager-ios copy found no `.env*` file. The script fails if any `.env*` other than `.env.example` exists in the repo or the engine worktree. Test: I put a `.env.local` in a scratch repo and the run stopped with exit 1.
- **Keyless.** Command: `grep -rhoE "(os\.environ(\.get)?\(|os\.environ\[|os\.getenv\()[\"'][A-Z0-9_]+" --include=*.py <paths> | sed -E "s/.*[\"']//" | sort -u`. FACT: the whole engine reads **57** env names (list incl. `ANTHROPIC_API_KEY`, `PLANE_API_KEY`, `SLACK_TOKEN`, `SERVICE_PASSWORD`); `03-pipelines` reads **19**; `cut` + `_lib` read **3** (`ZS_CUT_LANE`, `ZS_CUT_LOCAL_ONLY`, `ZS_ENGINE_ROOT`). The script unsets every name found, then runs each step under `env -i` with only `PATH`, `HOME`, `TMPDIR`, `LANG` and `ZS_SCRAPE_NO_FIRECRAWL=1`. Selftest printed `unset 19 env var names read by the code`. The grep must also run on `bridge/` and the Swift `ProcessInfo...environment[...]` reads once code exists. Count goes in the log so a new read shows as a changed number.
- **A skipped check is a failure.** Missing fixture, missing phone or missing tool exits non-zero with the reason. No "SKIP = green".
- **CI.** One job calls `scripts/verify.sh` (fast tier only; whisper, `avconvert` and the phone are not on GitHub runners). ASSUMPTION: macOS runner for the simulator build, PR out of draft only, per `~/AGENTS.md` CI-cost rule.
- **No billed call can happen.** `env -i` removes `ANTHROPIC_API_KEY`; `bin/engine doctor` line `hosts` already checks the logged model-call hosts (FACT: "no denied host, no billed key").

Fixture commands (run, outputs kept in scratch): `ffmpeg -i IMG_0306.MOV -vn -ac 2 -ar 48000 a2.wav`; `ffmpeg -stream_loop 1 -i a2.wav -t 57.68 loop.wav`; `ffmpeg -f lavfi -i testsrc2=size=1080x1920:rate=30 -i loop.wav -t 57.68 -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -ac 1 h264_mono.mov`.

## 5. BUILD-SPEC.md testability review

Pass = a command can prove it. Fix = change needed before a ticket can name a check. "Addy" = already in `04-risk-review.md`; not repeated.

| Section | Verdict | Proof path | Fix (exact change) |
|---|---|---|---|
| 1 pairing, auth | Fix | Contract test: no token and wrong token -> 401; media link with bad `sig` or past `exp` -> 403; QR payload parses. | Change `<tailnet>` to `tail908c18` (FACT, `tailscale serve status`). Add one fixed test vector for `HMAC-SHA256(token, id + exp)` and say the bridge takes "now" from an injectable clock. Say what `exp` is (unix seconds) and the separator in `id + exp`. |
| 2 capture contract | Fix | `ffprobe` on the file the app writes (device tier); first-word check on the `say` fixture (gap 3). | See gaps 2 and 3. Add: "audio and video `start_time` differ by less than one frame (33 ms); the bridge refuses a file where they do not." |
| 3 upload | Fix (after Addy's item 2) | `unittest` against an in-process server: offsets, 409, sha mismatch, repeated range. Kill-and-resume: `kill -9` the bridge mid-PATCH, restart, HEAD, finish. | Say where the right offset goes in a `409` (header `Upload-Offset`), the status of an accepted repeated range, and the error when `finish` runs before `size` bytes arrived. Add a maximum PATCH size and where bytes land (`~/Library/Application Support/Social Studio/uploads/<upload_id>`). Device test (airplane mode mid-upload) is manual, in the device tier. |
| 4 projects, draft, timeline | Fix | Two parallel `POST /v1/projects` get two different days; draft on the fixture gives a `timeline-v1` that validates. | `source.json` needs `schema: raw-source-v1`, `day`, `kind`, `file`, `sha256` (`cut/ingest.py:54-60`); any `kind` except `internal_rehearsal` is private (`common.py:58-61`). Say `kind: "real_footage"` (ASSUMPTION). `phrases()` (`cut/pack.py:18-28`) returns flat `{s, e, text}` with no word ids and no line breaks, so the caption lines of line 43 are new code and need their own test (line-break parity, `PLAN.md:505`). No schema file for `timeline-v1` exists: make `bridge/schemas/timeline-v1.json` a phase 1 deliverable and validate every reply against it. |
| 5 ops | Pass in principle, Fix for `set_pad` | Replay test: same ops on same base give the same timeline hash. Refusal of a negation cut reuses `cut/tests/test_asked_cut.py:53 test_never_cuts_a_negation`; `test_wordsafe.py` (13 tests) covers cut-point placement, not refusal. Ticks: 120,000 / 30 = 4,000 per frame, so "snapped to 4,000" is exactly one frame. | `set_pad` needs the engine change that does not exist (`build_edl` has no pad argument). Its test is a golden EDL from the changed engine, so it cannot be written before the code. Mark it "phase 2, test after change" in the spec. |
| 6 master | Fix | State machine test with a fake renderer; real render on the fixture in the mac tier (HyperFrames golden diff already passes). | Define `qc` as a list of `{check, ok}` and the pass mark as "all ok". Master time threshold goes in `phase0.py` as an exit code, not a print. |
| 7 events | Fix | Fake-clock test: `:ping` every 15 s, reconnect with `since=<seq>`, rows older than 7 days purged. | Add the SSE framing (`id: <seq>`, `event:`, `data:` JSON), `Last-Event-ID` handling, and one example payload for each of the five `card_type`s. |
| Missing shapes | Fix | None possible. | `PLAN.md:159-170` lists endpoints the spec never shapes: `GET /v1/health`, `/v1/brand`, `/v1/scripts/today` (the source of `script_id`, line 39), `POST /v1/reel/messages`, a `GET` for a master record, Range and the `403` on `GET /v1/media/:id`, the upload of `markers.json` and its time unit, and the reply shapes of `undo`, `redo`, `final` and `proposals/:pid/keep` and `drop` (line 76 also omits `client_id` for undo). Add one table row each before phase 1 tickets are written. |
| 8 approval | Fix | Not testable as written: "the engine gate's digest rule (confirm the function in phase 4)". | FACT (missed on my first read, found in the second-opinion check, then read): the rule exists. `03-pipelines/gate/envelope.py` builds one canonical JSON envelope (`schema, action, gate, target_ref, surface, account, audience, destination "<platform>:<account>", payload incl. caption, files, recipients, window`), re-hashes the files from disk, stores 64 hex and shows 12. DECISION (Lauren): change line 96 to "The digest is `gate/envelope.py` `digest()` over an envelope with `payload.caption`, `destination = <platform>:<account>` and `files` hashed by the bridge from the stored master or draft. The phone's `video_sha256` is not trusted." Add one fixed test vector. The `verify/decisions.py` and `intel/approval.py` digests are other rules; do not use them. |
| 9 tables | Fix | None possible: columns and types are not given. | Replace the list with `bridge/migrations/0001.sql`, `PRAGMA user_version=1`, and a test that opens an empty database and applies it. Phase 1 deliverable. |
| 10 phase 0 script | Fix | Run it. | "Prints" is not a check. Change to: exit non-zero when warm engine steps exceed 30 s, a master exceeds 5 min, the live-tree hash changes, or any step is missing. Define cold = a new process, warm = the second job in the same process (my data: uv cache cold 33.8 s vs 15.9 s). Say how the live-tree hash is taken: `git ls-files` content hash plus (path, size, mtime) of ignored files (ASSUMPTION; hashing 5.7 GB of `assets/` was not timed). |

## 6. Topology the Builder needs

Read from config and commands, not inferred. "To create" = does not exist yet.

| Piece | Where | Config file | Rule |
|---|---|---|---|
| Phone app | `iphone193` on the tailnet (100.88.47.60, online); Xcode sees one paired iPhone | `social-studio/ios/project.yml` (to create; copy `/Users/zero-suminc./projects/plant-stager-ios/ios/project.yml`, drop `PRICES_BASE_URL`, WeatherKit and App Group entitlements; add camera and microphone usage text and a background URL session) | Debug: automatic signing, team `95537YH484`. New bundle ID under `com.zerosumsolutions`. Release is not needed for a prototype. ASSUMPTION: `iphone193` is the paired phone (no command links the two names). |
| Bridge | The MacBook Pro `Devins-MacBook-Pro`, `127.0.0.1:8840` | `~/Library/LaunchAgents/com.zs.social-studio-bridge.plist` (to create; label free) | Loopback only. Token from `zsvault run --env STUDIO_TOKEN=<id>`. No `.env` file. Python 3.12 venv inside `social-studio/bridge/`. |
| Tailscale | Same Mac | `tailscale serve --bg --https=8840 http://127.0.0.1:8840` (daemon state; no repo file) | Tailnet only. Bridge start runs `tailscale funnel status` and exits if 8840 appears. Existing funnels `:10000` and `:8443` are not touched (gap 6). URL: `https://devins-macbook-pro.tail908c18.ts.net:8840`. |
| Engine worktree | `/Users/zero-suminc./projects/social-studio-engine/` (to create) | `git -C /Users/zero-suminc./projects/zs-agent-business worktree add -b social-studio /Users/zero-suminc./projects/social-studio-engine <pinned-sha>` | Record the SHA in `social-studio/ENGINE_PIN`; `verify` fails if HEAD differs. Two commits only (pad arguments, per-line pad). Tracked files outside `marketing-engine/data/` must be clean before every job (`git status --porcelain --untracked-files=no -- . ':(exclude)marketing-engine/data'`). `data/*.jsonl` is excluded on purpose: a trend refresh appends to it (`PLAN.md:136`). Create `assets/` there; it is git-ignored. |
| Engine job | A child process per job | none | `ZS_ENGINE_ROOT` = the worktree's `marketing-engine/`, `ZS_CUT_LANE=real-footage-studio`, `ZS_CUT_LOCAL_ONLY` set (private footage). |
| Media and state | `/Users/zero-suminc./Library/Application Support/Social Studio/` (does not exist; checked) | `studio.sqlite`, `overrides.json`, `fixtures/` | 183 GiB free (80% used). A 58 s HEVC file is 88 MB. Backups to `/Users/zero-suminc./Backups/social-studio/` with keep-last-N (`~/AGENTS.md` rule). The bridge `/v1/health` reports free disk and refuses an upload under 5 GB free (ASSUMPTION). |
| Fixture | `.../Social Studio/fixtures/sdr60.mov` (to create) | `sha256` recorded in `social-studio/checks/fixtures.sha256` | Never in git: it holds Devin's voice. |
| Awake | `caffeinate -i` while a job runs | in the bridge | FACT: system sleep is off now, but a closed lid on a MacBook still sleeps. The phone message "Your Mac may be asleep" (`PLAN.md:210`) is the only guard. See Question 2. |
| CI | GitHub-hosted | `social-studio/.github/workflows/verify.yml` (to create) | One step: `scripts/verify.sh`. |

## 7. Fill: what I did now, and what is open

Filled now (files under `team-pass/` only):
- This report, with every plan fact in sections 4 and 5 re-run.
- `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/03-verify.proposal.sh`: `bash -n` clean; guard and keyless steps run (guard stops on a `.env.local`; keyless unset 19 names). The other steps are untested because the repos do not exist.
- Exact plan changes: gap 1 (lines 69, 81), gap 2 (BUILD-SPEC lines 17-18, PLAN line 339), gap 5 (PLAN 5.2), and the table in section 5.

Second opinion (Gemini 4 Neon, once, 2026-11-28): 6 findings, each checked against the files. Accepted and fixed in this report and the script: the clean-tree check broke after a trend refresh; the approval digest rule exists in `gate/envelope.py`; the script lacked the known-failure list and the doctor, fixture-hash and full `phase0.py` steps in the `mac` tier; unknown `--tier` values passed; system `python3` was used instead of the bridge venv; spec gaps (endpoints, upload `409`, SSE framing, `phrases()` shape); the `test_wordsafe.py` mix-up. Not accepted: "zero tests found passes" (checked: `unittest discover` exits 5 on an empty folder). Kept, noted: `HOME` stays set under `env -i` because uv, Xcode and the keychain need it, so the keyless step proves "no key in the process environment", not "no key on disk".

Needs a ticket (after G2): `phase0.py` with exit codes; `timeline-v1.json` schema and `0001.sql`; the `say` fixture; `ENGINE_PIN`; `verify.yml`; known-failure list for gap 7; device signing check (one install of the new bundle ID on the paired phone).

## 8. Ideas (5)

1. **Use the engine's `cut studio` / `studio-apply` round trip for hand edits.** Evidence: both commands exist (`cut/cli.py`, `cut/studio.py`), and turn hand edits into a change request. Cost: about 2 hours to read and compare with the `ops` kinds. **In scope now** (it changes the phase 2 design, not the code).
2. **Record H.264 mono on the phone.** Evidence: ingest 0.2 s vs 10.1 s for HEVC stereo on 58 s. Cost: one capture setting; zero code. **In scope now** (gap 2 change lines).
3. **One warm process for whisper and CTC.** Evidence: 11 whisper spawns 11.8 s plus a 6.8 s torch start per clip; a loaded model could remove most of it. Cost: 1-2 days of new worker code. **Later**, after phase 0 shows whether 26-29 s is still too slow with H.264 mono.
4. **Ground-truth fixtures from macOS `say`.** Evidence: the engine's own rehearsal clip is made this way (`assets/raw/day-01/source.json`: "synthetic voice (macOS say)"). Cost: half a day. **In scope now** (phase 0 ticket; no person needed, no consent issue, can live in git).
5. **Show `engine doctor` in `/v1/health`.** Evidence: doctor already reports pins, tone-map, hosts and a HyperFrames golden diff in one run (FAIL on 3 lines today). Cost: 1 hour to call it and parse lines. **Later** (phase 1).

## 9. Questions for Devin

1. The engine's tool pins say ffmpeg 9.0.2 and whisper-cli 1.9.5_2, but this Mac has 9.1 and 1.9.6, so `engine doctor` fails. May the `social-studio` branch record the installed versions in its own copy of `versions.lock.json`? Assumed: yes, as one reviewed commit on that branch only.
2. Does the bridge run on this MacBook Pro, with the lid open on power, or on another Mac? Assumed: this MacBook Pro, as the plan says.
3. The public funnel on port 10000 forwards to the Claude proxy (`127.0.0.1:11455`). Is that on purpose? Assumed: it is not mine to change, and I left it alone.
