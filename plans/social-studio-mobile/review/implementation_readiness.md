# Implementation readiness review: Social Studio mobile PLAN.md

Reviewer: Implementation Readiness Goldfish. Mode: REVIEW. Scope: phase 0 and phase 1 first, then phases 2 to 5 as far as they change what phase 0 and 1 must build.
Scope rules from SCOPE.md applied: no licence, App Store, multi-user or real-posting findings.

Verdict: a builder cannot start phase 1 tomorrow without guessing. Six BLOCK items below are interface or order gaps on the phase 0 and phase 1 path. The plan is strong on goals and risks. It is thin on wire formats and on the seam between `timeline-v1` and the engine.

Files read to check claims: `PLAN.md`, `SCOPE.md`, `council-neon.md`, `council-sol.md`, engine `03-pipelines/cut/{PIPELINE.md,edl.py,studio.py,run.py,assemble.py,ingest.py}`, `03-pipelines/_lib/paths.py`, `05-brand/brand.json`, `/Users/zero-suminc./projects/plant-stager-ios/ios/project.yml`, `tailscale serve status`, `git check-ignore` on the engine tree.

---

## BLOCK

### B1. Phase 1 needs `timeline-v1`, but the adapter is built in phase 2 (sections 5.2, 6.1, 10)
- Phase 1 lists "bridge with health, upload, draft, media and events". `POST /v1/projects/:id/draft` "returns `timeline-v1`", and the phone player builds the cut from it. Phase 2 lists "`timeline-v1` adapter, ops endpoint" on the Mac. The engine speaks `edl-v1` (float seconds, `src_in`/`src_out`, `cuts[]`) and `blocks.json`. Nothing says how phase 1 produces a timeline without the adapter.
- `GET /v1/projects/:id/timeline` is in the table with no phase.
- No endpoint creates a project (`POST /v1/projects` is missing). Who mints `project_id` (`p_2026-11-28_a` in the example) and when is not stated.
- The engine is organised by lane and integer day (`assets/raw/<lane>/dayNN/source.json`, `script.json`, `07-outputs/<lane>/dayNN/vN/`, `cm.lane()`, `--day NN`). A script's `day` must equal the `--day` argument (`assemble.set_script`). The plan never says how a bridge project maps to a lane and a day.
- A builder must decide: which half of the adapter (edl to timeline, read only) lands in phase 1, the lane name, and day allocation.

Fix: In section 10 move "edl-v1 to timeline-v1 read adapter" and `GET .../timeline` into phase 1; keep "timeline to edl compiler" in phase 2. Add `POST /v1/projects` (body: `script_id`, returns `project_id`) to the 5.2 table. Add one sentence to 5.1: "Each project is one engine day in lane `studio`; the bridge allocates the next unused integer day; `project_id` to `(lane, day)` is a row in `studio.sqlite`."

### B2. Upload protocol is not defined, and the background-upload design contradicts itself (sections 5.2, 8.3, 11 risk 3, 10 phase 0)
- Section 5.2 lists `POST /v1/uploads`, `PATCH /v1/uploads/:id`, `POST .../finish` "in 4 MB chunks". Missing: request body of the POST (project, size, sha256, content type), the offset header on PATCH, the response (committed offset), the way a client asks "how much do you have" after a crash (a `HEAD` or `GET /v1/uploads/:id`), chunk size rules for the last chunk, duplicate-chunk behaviour, and the error codes.
- Section 8.3 says the upload "survives the app going to the background". On iOS only a background `URLSession` does that, and it runs one task per request from a file. Sixty-odd sequential 4 MB `PATCH` tasks cannot be chained while the app is suspended, because the app is only woken briefly at the end of each task. Neon and Sol both flagged this as "subject to test"; the plan does not pick a design.
- Risk 3's test says "kill the app at half way, reopen". Force-quitting from the app switcher cancels every background `URLSession` task by design. The test would fail for a reason that has nothing to do with the bridge.
- Risk 3 is a phase 0 test, but it needs a phone-side uploader and a bridge upload endpoint. Phase 0 is "half a day".
- A builder must invent the protocol, the iOS design, and the test.

Fix: Add a 5.2.1 "Upload protocol" block: `POST /v1/uploads {project_id, size, sha256, name}` returns `{upload_id, offset:0}`; `PATCH /v1/uploads/:id` with headers `Upload-Offset: <n>` and `Content-Length`, returns `204` with `Upload-Offset: <new>`; `HEAD /v1/uploads/:id` returns `Upload-Offset`; wrong offset returns `409` with the right offset; `finish` returns `200` or `422 sha_mismatch`. State the iOS design: one background-session `uploadTask(with:fromFile:)` for the remaining bytes (server accepts a single large PATCH from an offset), resumed after relaunch by `HEAD`. Rewrite risk 3: "Start a 250 MB upload on mobile data, switch to another app and lock the phone, and separately kill the process from Xcode (not the app switcher); relaunch; `HEAD` gives the offset; upload completes; SHA-256 matches." State that force-quit from the switcher is a known stop. Move risk 3 to the end of phase 1 (it needs the phase 1 uploader) or give phase 0 a full day.

### B3. Phase 1 has no script source and no capture contract (sections 8.1, 8.3, 10 phase 1, 4)
- Phase 1 includes "Today script card" and a teleprompter. Scripts and campaigns are phase 3 (`/v1/scripts` under Director). The only script source on disk is `07-outputs/scripts/2026-W48/day-0N.md` (Markdown), and the engine wants `script-v1` JSON with keys `schema, day, title, hook, ending, lines` (`assemble.SCRIPT_KEYS`), line ids `L1..Ln`, and an `ending` that passes `cm.ending_problem` (a question card). The plan does not name `script-v1`, the source of the phase 1 script, or the Markdown to JSON conversion.
- Film capture is not specified for the engine's needs:
  - One continuous recording or one file per line or per take? "One line at a time, with a take counter per line. Tap to mark a good take" implies markers, but no field carries them and the engine's `take_choice` picks takes from the transcript and `script.json`, not from markers. What consumes the marker?
  - The engine refuses HDR footage (`ingest.py`: "Film again with HDR off") and fixes `FPS = 30` (`cm.FPS`). iPhone cameras record HDR (HLG) by default and can record 60 fps. Section 3 and 6.1 say the phone "can film 60". The plan never says the app must lock SDR, 30 fps and the codec.
  - Audio: sample rate and the mic route are not stated.
  - Is the on-phone file used as is, with source time zero at the file start? The engine's `assemble` creates its own SDR source. If the engine's source time and the phone file's time differ by even a few frames (container start offset, transcode), every `in`/`out` tick in `timeline-v1` points at the wrong frame on the phone. Nothing says the phone file is the single time base.
- A builder must make all of these design calls.

Fix: Add a "Capture contract" paragraph to 8.3 and 5.3: "The app records one continuous file per project, 1080x1920, 30 fps, SDR (`activeColorSpace = .sRGB`, HDR video off), HEVC or H.264, stereo AAC 48 kHz. Take marks are saved as a sidecar `markers.json` `[{line, take, t}]` and are sent with the upload; v1 stores them and does not use them in the cut (the engine picks takes). The engine ingests the phone file as the source; timeline ticks are relative to that file; phase 0 test: first word start from the engine equals the phone-file time within 1 frame." Add `GET /v1/scripts/today` to phase 1, returning `script-v1`, served in phase 1 from a converted `day-0N.md` fixture; Director replaces it in phase 3. State that the script's `ending` must pass `ending_problem`.

### B4. The caption contract is undefined, and the brand-font claim is false as written (sections 5.3, 6.1, 13.1, 10 phase 1)
- Phase 1 demo: "plays the captioned draft", "captions drawn by SwiftUI", and section 13 says the two renderers "read the same file" (`GET /brand`). Nothing defines the shared algorithm that makes the phone captions match HyperFrames:
  - How words group into phrases, where lines break, line width, which word gets the box (section 13.1 says "longest non-stop word, a number always wins": the stop-word list, ties and a phrase with a number and a longer word are not defined), the box colours and radii, the position and safe zone.
  - Today both sides would reimplement this, so the "same line breaks" check in risk 2 depends on two independent implementations agreeing.
- The `timeline-v1` example has `{"kind": "word-captions", "style": "daily"}`, while 13.1 makes "key-word box" the one v1 style. The two disagree. The existing HyperFrames `daily-v1` template has no key-word box style; a new block in `06-templates/motion/` is needed, and that block is not in any phase's Mac list.
- `overlays[].start/end` do not say whether they are source or output ticks. The words are in source ticks. After a `cut_word`, output time changes. The player needs one defined function from source tick to output time.
- The master has `day-label` and `end-question` overlays (the engine blocks); `timeline-v1` has only `hook-title` and `word-captions`. The draft and master will differ on every video, not only "a little". `script-v1` requires an `ending` question card.
- Brand fonts: `brand.json` lists `.woff2` files. iOS Core Text cannot load WOFF2. And the file paths in `brand.json` read `assets/fonts/...`, but `marketing-engine/assets/fonts/` does not exist (the real files are in `05-brand/fonts/`, and `assets/` is git-ignored, so a worktree never has it). So "one brand kit, same file, both renderers" does not work for fonts without a conversion step.

Fix: In 6.1, state that the bridge computes caption phrases and puts them in the draft response: `captions: [{id, start_out, end_out, lines:[[word_id,...],...], key_word_id}]` in output ticks; the phone draws exactly these and never groups words itself. Specify the stop-word list file path in the engine worktree. Change the example to `"style": "keyword-box"` and list `day-label` and `end-question` overlay kinds. Add a sentence: "Overlay `start`/`end` are output ticks; word `in`/`out` are source ticks; output time of a kept word is the sum of the durations of earlier kept clips." In 13.1 add the font steps: "`GET /v1/brand` serves tokens plus TTF/OTF copies of the fonts (converted once from the woff2 files in `05-brand/fonts/`); the phone registers them with `CTFontManagerRegisterFontsForURL`." Add to phase 1 Mac list: "new HyperFrames block `keyword-box-captions` (or phase 2 if the master keeps `daily` until then, and say so)".

### B5. The ops endpoint and sync rules are not specified (sections 5.2, 6.2, 5.4, 10 phase 2)
- Missing for `POST /v1/projects/:id/ops`: request body, response body, the base `rev` a client must send, what happens when the client is behind (offline thumb edits "sync later", section 5.4), idempotency key for retried posts, and how a batch from Producer lands while the phone holds unsynced thumb ops.
- `timeline-op-v1` has `kind`, `target`, `before`, `after`, but no per-kind payload. For example `trim`: which clip, which edge, in ticks? `swap_take`: line and take ids? `set_recipe`: which names are valid? `toggle_overlay`: which overlay id? `cut_word` after its effect on `video[]` clips: does the server split `c1` into two clips? Who writes the new `in`/`out`?
- The engine places each cut in a silent frame, on the 30 fps grid, with padding (`edl.py`: `quiet_point`, `cut_point`, `KEEP_PAD`, `LINE_PAD`). Tapping a word on the phone needs new cut points, and the phone has no loudness data. So offline "Thumb edits ... work and sync later" and the "zero wait" thumb edit cannot compute the right cut. Either the phone sends the op and waits, or `timeline-v1` must carry silent-point data.
- Undo is "append the reverse edit". There is no redo, and the phase 2 demo says "undoes that batch once, reapplies it". Is redo a new op of kind `redo`, or a re-post of the original batch? Endpoint?
- Producer chat history, the phone's queued ops and ops per project live in `studio.sqlite` and `ops.jsonl`; the `studio.sqlite` tables are not listed.

Fix: Add a 6.2.1 with: `POST /v1/projects/:id/ops` body `{base_rev, client_id, ops:[...]}`; reply `{rev, ops_applied:[...with server-computed in/out], timeline}` or `409 {rev, timeline}`; ops carry an `op_id` the server de-duplicates. Per-kind payload table (field names, units). State: "`cut_word` and `restore_word` are applied on the server only; the phone shows the word struck through at once and the server returns the true cut points; offline, only `set_text`, `toggle_overlay` and `set_recipe` are queued." Add `POST /v1/projects/:id/undo` and `/redo` that append reverse and re-apply ops for a `batch_id`. List the `studio.sqlite` tables.

### B6. The timeline to engine mapping is the hardest part of phase 2 and is not designed (sections 6.1, 6.3, 10 phase 2, 11 risks 4 and 5)
- The engine has no "render this EDL" entry point. Its edit interface is `cut revise` with `--note`, `--cut A-B`, `--pick L3=L3-t2`, `--hook "..."`, `--decide`, and `studio-apply` (which only reads "a clip trimmed or removed" and "the hook retyped"). `revise` makes a new immutable version `vN` and took 12 min 4 s in the audit run. Free trim by tick, `set_recipe`, `toggle_overlay`, caption style, pace toggle (tight, normal, loose) and eyes-closed preview have no engine primitive named.
- The word-safe rules can refuse a cut ("refused if it cannot, or a cut would leave silence"). The plan says the rules "stay in force" but not what the phone sees on refusal, and not whether a thumb trim is snapped to a silent frame or rejected.
- Engine versions (`v1`, `v2`) and timeline `rev` (14) are different counters. Which master belongs to which `rev` is not stated, so the "DRAFT chip goes away when the master lands" has no rule for a master that finishes after more edits.
- Risk 5 says "Replay ten sequences through ops, timeline and `edl-v1`" but not who owns the test data or what "no lost negation" is run against (the engine has `cut seeded` for this; not cited).

Fix: Replace "adapter" in 6.1 with a table: op kind, engine call (`--cut`, `--pick`, `--hook`, `--note restore ...`, recipe flag), refusal handling. State: "ops with no engine call (arbitrary trim ticks, overlay toggle, pace) are applied to the draft timeline only and snapped to the nearest silent frame by the bridge; the master is built from the ops that map; the others are listed on the card as 'draft only'." Add a master record: `{master_id, based_on_rev, engine_version}` and rule: "a master older than the current `rev` shows STALE, not done". Point risk 5 at `bin/engine cut seeded` and `cut replay` as the check.

---

## WARN

### W1. Events: only job events are defined (section 5.2)
`job-event-v1` has `stage/state/progress/message`. `GET /v1/events` also carries "agent messages", the Producer reply "streams over events", and cards (script, timeline batch, trend, proposed change). No event type field, no stream-chunk shape, no card payload shapes, and `seq` scope (global or per project) is not said. Neon's `card-v1` was dropped. Also missing: how long events are kept, SSE heartbeat (an idle Tailscale proxy can drop a quiet stream), and what the phone does in the background (SSE stops when the app is suspended; resume by `since`).
Fix: add `event_type` (`job`, `message_delta`, `message_done`, `card`) to the shape, a card type list with required fields, "`seq` is global, monotonic, stored in `studio.sqlite`, kept 7 days", "server sends a `:ping` comment every 15 s".

### W2. Media serving and playback on iOS (sections 5.2, 5.3)
- "HTTP Range" is named, not specified. `AVPlayer` needs `206` with `Content-Range`, `Accept-Ranges: bytes`, a stable `Content-Length`, and a file that is not still being written (the master must be published by atomic rename; the engine already says it does that for `final-9x16.mp4`). Say which FastAPI/Starlette call serves it (`FileResponse` supports Range in current Starlette; confirm the pinned version).
- The bearer token is required on every request, but `AVURLAsset` and `AsyncImage` do not send an `Authorization` header by default. The builder must choose between `AVURLAssetHTTPHeaderFieldsKey`, a short-lived signed URL, or a resource-loader delegate.
- Section 5.3 says the phone never downloads the clip, but master and Feed playback do stream. Say which file the Feed plays and where the phone caches it.
Fix: add a "Media serving" line with those three decisions. Pick signed URLs (`/v1/media/:id?sig=&exp=`, 10 min) as the single rule.

### W3. Live Activity cannot be driven by the plan's architecture (section 5.3)
"Progress on the project card and a Live Activity" for a background master render needs push updates (ActivityKit push token, APNs, a server-side key). The bridge has no APNs path, and the app is suspended while the Mac renders for minutes. Foreground-only updates would defeat the point.
Fix: either cut the Live Activity from v1 ("progress on the project card while the app is open; a local notification when the master lands, scheduled by polling `GET /v1/events` on app wake") or add an APNs section. Choose one.

### W4. Engine worktree and bridge concurrency are not ready to run (sections 5.1, 5.2, 11 risk 4, risk 1)
- `/Users/zero-suminc./projects/zs-agent-business` is the git root; `marketing-engine/` is a subfolder (6.2 GB). A worktree at `/Users/zero-suminc./projects/social-studio/engine/` puts the engine at `engine/marketing-engine/`. Say so and set `ZS_ENGINE_ROOT` (`_lib/paths.py` supports it).
- `assets/` is git-ignored (`.gitignore: /assets`), so the worktree has no `assets/`, no fonts, and no raw footage. Which engine paths need `assets/` during a draft cut is not listed. The engine runs through `uv run ... python 3.12`; first runs of CTC alignment fetch `torch` and `transformers` through `uv --with` and a model. A cold phase 0 run is far slower than 30 s, and the plan's 1.2 s figure is whisper only.
- Risk 1 tests a 28.8 s clip with "under 30 s"; the phase 1 target is "under 60 s after upload ends for a 60 s clip". The test does not cover the target clip length.
- Risk 1 (time the steps apart) depends on risk 4 (can the steps be called apart). Both are phase 0 and the order is 1 then 4.
- "One write lock per project" does not cover the engine's global `data/*.jsonl` single-writer rule (Neon's R7, `data/.writer.lock`). The learning loop and the sandbox write the engine data from several projects.
- A pinned worktree has the committed `data/*.jsonl`; the plan says 136 outliers and 145 hooks "on disk today" for Discover. Those are tracked (checked), but any later engine commit is not picked up. Say how the pin moves.
Fix: in 5.1 give the engine path, `ZS_ENGINE_ROOT`, and the bootstrap line (`uv run` warm-up, model download). Swap the order: risk 4 first, then 1. Time risk 1 on a 60 s clip, warm and cold. Add: "writes to engine `data/` go through one bridge-wide lock".

### W5. Estimates do not match the work after section 13 (sections 10, 13)
- Phase 0 (half a day) holds: repo, worktree, xcodegen project, risk 1, risk 3 (needs a phone app and an upload endpoint), risk 4. See B2.
- Phase 1 (3 days) holds: bridge (health, upload, draft, media, events), draft pipeline, `/brand` with font conversion, a new key-word caption renderer on the phone, camera, teleprompter, local store, QR pairing, Tailscale setup, upload and background session, player with synced captions. That is a week for one builder.
- Phase 2 (3 days) holds: ops engine, compiler, master render, Editor role with model calls, word strip, trim handles, take swap, hook edit, undo, Producer bar, plus section 13 items (playhead notes, caption and pace toggles, eyes-closed and sound-off preview).
- Phase 3 (2 days) holds: Scout, Director, trends, campaigns, scripts, watchlist refresh, Discover, Plan, script cards, plus about 14 section 13 items, including a hook builder with four formats, a three-question Jev check, a script linter, a 3-turn review loop, `hook_format` added to the engine and applied to 145 hooks, a per-format median of the last 40 uploads (the on-disk data holds 26 creators and 136 outliers; whether it has 40 uploads per format is not checked), travels badge, spike or steady chip.
- Section 13 says "about two days" are added "15 rough days in all", but section 10 still says days 1 to 13. The two contradict.
Fix: re-baseline in section 10 with a single table (phase, days, items). Suggested: phase 0 one day; phase 1 four to five days (move key-word box style and `/brand` fonts to phase 2 unless the daily style is acceptable for phase 1); phase 2 four days; phase 3 split into 3a (Discover, scripts, hook builder, linter) and 3b (baselines, travels, review loop, NEW slot), with 3b moved to v2 if time is short. State the total and update the line in section 13.

### W6. The thumb-diff distiller has no definition, and its demo cannot be verified as written (sections 9.1, 9.2, 10 phase 5)
- "Diff" classes, the matching rule ("the same kind of diff in three of the last four videos"), the units, and the clamp ranges ("the engine's own safe ranges") are not defined. The demo "from 0.25 s to 0.16 s" does not match an engine constant: `PRE_ROLL = 0.25`, `TIGHT["pre_roll"] = 0.15`.
- Baseline: "the agent's first cut" vs ops with `actor = producer`. When Devin says "use take 2" and Producer applies it, the edit is Devin's intent but not a thumb edit. Does it count as a thumb diff?
- "When Devin approves a cut" has no event: approval in section 8.5 is a post approval (phase 4), not a cut approval, and it is bound to bytes, not to a timeline `rev`.
- The phase 5 demo needs three videos with the same trim. That is three films, drafts and approvals. No seeded fixture or script is given, so the demo is slow and hard to repeat.
Fix: add a 9.1 table: diff kind, measure, rule, the engine constant it sets, clamp range. Define "approved cut" as "the `rev` that a master is built from and that is later approved in Queue". Count `actor=thumb` ops only; count a producer batch only if Devin kept it. Add a fixture command (`studio-bridge seed-diffs`) that writes three approved `ops.jsonl` histories, so the demo and a unit test can run without filming.

### W7. Acceptance checks are missing or not measurable (sections 10, 5.3, 11)
- Phase 1 "under 60 s from Done to playback" has no method (who starts the clock, which clip length, which network). The example clip is 28.8 s; the target says 60 s.
- Caption sync on the phone has no pass rule (word-caption start within one frame of the word start?).
- Phase 2 undo has no check beyond "undo once". Add "replay equals the pre-batch timeline byte for byte".
- Phase 4: "platform limits checked" has no limits table (caption length, hashtag count, duration per platform). The `POST /v1/approvals` body and what "bytes" means (master file SHA-256 plus caption text plus platform) are not defined.
- Phase 3 demo: "goes straight into the camera with it loaded" needs a Director model call and its failure path; no behaviour is given if the quota is out (risk 7 only logs usage).
Fix: for each phase add a "Done when" line with a command or an observable value, for example "`curl .../v1/health` returns `engine_commit`; `pytest bridge/tests` passes; stopwatch 60 s clip, Wi-Fi, three runs, median under 60 s".

---

## NIT

- N1. Section 5.2 and 13.1: `GET /brand` has no `/v1` prefix and is not in the endpoint table.
- N2. Section 6.1 example: `duration: 3460800` is 28.84 s at 120,000 ticks per second; the clip is 28.8 s (3,456,000). Use a consistent number.
- N3. Section 5.2: the QR payload (base URL plus token) and where the QR is shown on the Mac are not stated. State: `https://devins-macbook-pro.tail908c18.ts.net:8840` and the token, printed by `bridge pair` in the terminal.
- N4. Section 5.2: write the exact command, `tailscale serve --bg --https=8840 http://127.0.0.1:8840`, and note that the Mac sleeping drops the service. Add `caffeinate -s` or "Mac must be awake" to the start step. The current `tailscale serve status` shows 3443 tailnet-only and a funnel on 10000; 8840 is free.
- N5. Section 5.2: "started by hand in v1" and the token "stored in ZS Vault": say whether the bridge reads it through `zsvault run --env` at start.
- N6. Section 7: the model call for Producer runs through `claude -p`; per-turn session state (history, tool results) is not placed. Say it lives in `studio.sqlite` and is replayed on each call.
- N7. Section 8.3: "scrolls at reading speed" and "one line at a time" read as two different teleprompter modes. Pick one and give the words-per-minute default.
- N8. Section 14 is a placeholder ("Section filled in after the Goldfish review"); fill it from this review when the fixes land.
- N9. Section 12 licence column is outside this review's scope; no action.
