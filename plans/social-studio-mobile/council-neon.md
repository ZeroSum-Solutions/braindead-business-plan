# Social Studio (Mobile Prototype): Council Proposal

Author: Gemini 4 Neon (independent council member). Date: 2026-11-28.
Sources checked on disk: `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/SCOPE.md`, `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/concepts_brief.md`, `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/research/04-local-inventory.md`, `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/research/03-landscape.md`, `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/`, `/Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/`, `/Users/zero-suminc./projects/plant-stager-ios/`, `/Users/zero-suminc./projects/clones/savee-ios-clone/`, `/Users/zero-suminc./projects/mish/`, `/Users/zero-suminc./projects/tools/third-party/`, and `/Users/zero-suminc./.claude/skills/100m-leads/SKILL.md`. Note: `research/01-videos.md` and `research/02-channels.md` were not present on disk at writing time.

**Prototype scope note (stated once):** Per `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/SCOPE.md`, this is an education prototype that stays on Devin's Mac and iPhone and never posts publicly. Open-source licences (including AGPL/GPL), private study-clone reuse, and social-platform app reviews are not blockers here. Every borrowed piece goes into `THIRD_PARTY.md` so any future commercial build knows what to replace. Subscription CLI model lanes only (no billed `api.anthropic.com` or `api.openai.com`), paid data vendors stay optional, and all secrets come from ZS Vault.

---

## 1. Answers to the Ten Open Questions

### Q1. Where does work run?
- **Pick:** **Split compute.** Phone owns capture, instant touch-up preview, and rough draft transcription. Mac owns AI first cut, CTC forced word alignment, HyperFrames master render, QC, judge panel, trend intel, and the learning loop.
- **Reason:** Code inspection of `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/08-audit/acceptance-02/result.md` shows a clean Mac `cut run` took 34 min 23 s and a `cut revise` took 12 min 4 s (`wall_s: 724.1`), driven by `libx264`, HyperFrames frame capture, and OCR/Whisper QC. Waiting 12 minutes after a thumb trim kills mobile UX. Putting `AVMutableComposition` preview and native SwiftUI caption overlays directly on the iPhone gives 60 fps, 0-second preview over the locally captured clip. Putting master render on the Mac solves the hard fact that `/opt/homebrew/bin/ffmpeg` (9.1) lacks `drawtext`, `subtitles`, and `ass` filters, so burned-in captions must go through HyperFrames (`npx hyperframes@0.9.70`) on the Mac.
- **Away from Mac:** The iPhone connects over Tailscale Serve HTTPS (already proven in `/Users/zero-suminc./projects/plant-stager-ios/ios/project.yml` via `https://devdevs-mac-mini-worker.tail908c18.ts.net:...`). When the Mac is asleep or unreachable, the phone works offline in Capture + Local Preview + Draft Queue mode: cached daily scripts drive the teleprompter, iOS 26 `SpeechAnalyzer` builds an instant word-level rough transcript, thumb edits write to a local op log, and pending uploads/render jobs auto-sync on reconnect.
- **Strongest argument against it:** Dual preview/render parity drift. SwiftUI caption overlays and `AVMutableComposition` cuts will not match HyperFrames HTML/GSAP kerning, scrim luminance, or easing pixel-for-pixel. You mitigate this by exporting `05-brand/brand.json` and `05-brand/safe-zones.json` into the iOS bundle and labelling local previews `DRAFT PREVIEW` until the Mac master replaces them.

### Q2. What is the phone client?
- **Pick:** **Native SwiftUI (iOS 26, Swift 6, `xcodegen`)**, reusing the signing/build setup from `/Users/zero-suminc./projects/plant-stager-ios/ios/project.yml` (team `95537YH484`) and shell/grid/token code from `/Users/zero-suminc./projects/clones/savee-ios-clone/App/Stash/Sources/`.
- **Reason:** Native SwiftUI gives direct `AVCaptureSession` recording to local disk, zero-copy `AVMutableComposition` scrubbing, native `SpeechAnalyzer`, native ActivityKit Live Activities (Dynamic Island render progress), and exact visual fidelity to `/Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/DESIGN.md`. React Native or Expo adds native-bridge friction around frame-accurate `AVMutableComposition` timelines and custom camera/teleprompter overlays. A `WKWebView` / PWA editor hits unverified WebCodecs support inside `WKWebView` (`research/03-landscape.md` §3.1) and weak background upload handling for 500 MB `.MOV` files.
- **Strongest argument against it:** Native SwiftUI cannot execute HyperFrames HTML motion blocks directly on the scrubbing canvas and is iOS-only. If Devin later wants cross-platform Android or live HTML motion-block playback during scrubbing, we either embed a transparent synced `WKWebView` overlay or rebuild the UI layer.

### Q3. How does the phone talk to the engine?
- **Pick:** **A new thin Python FastAPI/Starlette service (`studio-bridge`, ~600 lines) on the Mac, bound to `127.0.0.1:8840`, exposed only over Tailscale Serve HTTPS**, using REST for commands/reads, SSE (`GET /v1/events?since=<seq>`) for streamed agent replies and job progress, tus-style 4 MB chunked HTTP upload (`POST/PATCH /v1/uploads/:id`) for raw video, and HTTP `Range` streaming for video playback.
- **Reason:** Code inspection of `/Users/zero-suminc./projects/tools/third-party/OpenMausBot/companion/src/routes.ts` (lines 191-200) shows OpenMausBot's phone relay is a default-deny chat allowlist whose upload/download routes accept images and `.mp3/.wav` only (no `.mp4/.mov` video, no resumable upload, no custom EDL routes), its local clone has no `ios/` app directory, and the daemon is not running. A thin Python bridge lives inside the same Python 3.12 environment as `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/`, calls `_lib/data.py` under `data/.writer.lock`, invokes `bin/engine` subprocesses for heavy media stages, enforces `_lib/models.py` subscription-only lanes, and uses Tailscale Serve for valid iOS HTTPS certificates plus one Keychain bearer token from ZS Vault.
- **Strongest argument against it:** It introduces one new daemon (`launchd` plist) to keep alive instead of piggybacking on OpenMausBot's pairing UI and chat store. If OpenMausBot also runs ZAB marketing jobs simultaneously, both share the Mac's writer lock (`data/.writer.lock`) and per-day `day_lock` (`03-pipelines/cut/run.py`), which prevents corruption but can queue interactive requests behind a batch run.

### Q4. The touch-up editor
- **Pick:** **A JSON timeline (`timeline-v1`) extending `edl-v1` + `blocks-v1` with OpenCut's 120,000 ticks/sec integer clock (`OpenCut-app/OpenCut`), 3 typed tracks (`video`, `overlay`, `audio`), and one append-only Operation Log (`ops.jsonl`) shared by finger edits and agent edits.**
- **Reason:** Existing `edl-v1` (`03-pipelines/cut/edl.py`) uses float seconds rounded to 30 fps and supports one footage lane only; `studio.py` forbids clip reorder, lengthening, and overlay moves. Adopting integer `MediaTime` (120,000 ticks/sec = 4,000 ticks/frame at 30 fps, exact at 23.976/29.97/60 fps) eliminates rounding drift across phone preview and Mac render. Compiling `timeline-v1` back to `edl-v1` + `plan.json` lets the existing HyperFrames renderer and QC checks work unchanged.
- **What a finger can do in v1 (6 thumb-first actions):**
  1. Tap any word in the synced transcript strip to cut or restore it (snaps to quiet points via `edl.py` loudness curve by default).
  2. Drag left/right clip handles to trim in/out (word-safe snap on by default; long-press toggle for free frame trim).
  3. Split at playhead or delete a segment.
  4. Swap takes per script line (`L3-t1` / `L3-t2` / `L3-t3` from `inputs.json`).
  5. Edit hook and end-question text inline, and slide overlay start/end pills inside visible safe-zone guides (`05-brand/safe-zones.json`).
  6. Toggle punch-in zoom (`1.0x` / `1.08x`) per segment and switch selectable recipes (`daily`, `retake-ladder`, `one-take`, plus R5/R6/R12 layers).
- **How finger edits and agent edits share one history:** Every change, whether a thumb drag or an agent call ("tighten opening to under 3 s"), appends a typed, reversible `TimelineOp` (`op_id`, `parent_op_id`, `actor`, `kind`, `target`, `before`, `after`, `reason`, `ts`) to `ops.jsonl`. Undo/Redo on the phone walks that single log regardless of actor. Multi-op agent edits group under one `batch_id` so Devin can inspect highlighted timeline diffs and undo an entire agent pass in one tap. Rendering a master writes an immutable `vN/` folder, preserving `cut/run.py`'s never-overwrite invariant.
- **Strongest argument against it:** Allowing manual trims and splits can bypass `edl.py`'s strict script-alignment and word-safe silence guarantees, breaking deterministic `cut replay`. You mitigate this by snapping manual edits to word boundaries by default and marking free-trim overrides as `manual_override: true` so QC flags rather than crashes.

### Q5. The agents
- **Pick:** **One user-facing Chief (`Studio`) inside the morphing bottom bar, routing to 4 small backend workers: `Scout` (trends/intel), `Director` (campaigns/scripts), `Editor` (cuts/touch-ups/QC), and `Analyst` (simulated metrics/judge panel/learning).**
- **Reason:** `09-mausbot/WORKFLOW.md` has 10 roles and `ape-ship-mobile/PLAN.md` has 8 roles. Both are overbuilt for a single-user prototype. Five total units (1 router + 4 workers) cover every stage of the 8-step loop without multiplying prompt maintenance:
  - `Studio` (Sonnet 5.5 for fast routing, Opus 5.5 for complex replies): sole voice/text chat interface; emits typed generative cards (`card-v1`) and surfaces worker status in the top pill.
  - `Scout` (Sonnet 5.5 + Python collectors): runs `intel/`, `last30days-skill`, `claude-video`, and `reverse-engineer-marketing` Stage 6 content teardowns.
  - `Director` (Opus 5.5 + `plan/`, `script/`, `social`, `100m-leads`): turns trends and active learned rules into campaigns, 7-day calendars, hooks, and teleprompter scripts.
  - `Editor` (Opus 5.5 + `cut/`, `qc/`): picks takes, builds v1 `timeline-v1`, translates natural-language touch-up asks into `TimelineOp` batches, and runs HyperFrames renders and QC.
  - `Analyst` (deterministic Python `measure/`, `learn/` + blind 3-family `judge/` panel): runs simulated posting metrics, computes lift, updates A/B experiments, and drafts proposed learning rules.
- **What the user sees:** One chat sheet (`Studio`), a single-line status pill for active background work ("Editor · rendering master · 65%"), and typed cards. Never multi-room bot chatter.
- **Strongest argument against it:** Four specialist workers still add handoff serialization compared to one monolithic agent with tools. This stays clean because workers pass typed files (`script.json`, `timeline.json`, `rules.jsonl`), never free-form summaries.

### Q6. Trends
- **Pick:** **Zero-spend local-first stack as default:** `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/intel/` (YouTube RSS, HN Algolia, YouTube suggest, Google Trends, `yt-dlp` intake; 136 outliers, 145 hooks, 99 trends already on disk) + `/Users/zero-suminc./projects/tools/third-party/last30days-skill/` (Reddit, X, YouTube, HN, Polymarket scored by engagement) + **iOS Share Extension → `/Users/zero-suminc./projects/tools/third-party/claude-video/` (`/watch`) + `yt-dlp`** for 1-tap breakdown of any TikTok, Reel, or Short Devin shares from his phone. ScrapeCreators ($0 free tier, then $0.99-$1.88/1k calls) and Monid ($1 free credit) stay behind an optional `CollectorPlugin` toggle.
- **Reason:** Costs $0 on day one, reuses live data already sitting in `marketing-engine/data/`, respects `SCOPE.md`'s rule that paid vendors are optional, and applies `/Users/zero-suminc./projects/tools/third-party/marketingskills/skills/reverse-engineer-marketing/SKILL.md` Stage 6 (split a creator's uploads into top third vs bottom third, count hook/pacing traits) on watched channels. The iOS Share Extension solves TikTok/Instagram discovery naturally while Devin scrolls those apps anyway, without brittle headless-cookie scraping.
- **Strongest argument against it:** Without ScrapeCreators or Monid, TikTok and Instagram trend discovery is pull-by-share rather than automated morning polling, skewing automatic feeds toward YouTube, X, Reddit, and HN.

### Q7. Schedule and post, simulated
- **Pick:** **A built-in Local Publisher + vertical "Sandbox Feed" inside `studio-bridge`**, keeping `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/gate/`'s SHA-256 byte-bound press-and-hold approval flow and enforcing platform caption/aspect rules from `/Users/zero-suminc./projects/tools/third-party/marketingskills/skills/social/references/platform-limits.md`.
- **Reason:** Self-hosting Postiz (`gitroomhq/postiz-app`) requires Postgres + Redis + worker containers and expects real platform OAuth apps—it has no native "simulated social feed" target and adds heavy ops work for zero prototype gain. A ~250-line Local Publisher inside `studio-bridge` gives a real time-triggered job queue, byte-bound approval receipts, a **Fast-Forward Clock** button (to jump +24 h / +48 h / +7 d during demos), a native 9:16 Sandbox Feed player with toggleable TikTok/Reels/Shorts UI safe-zone overlays, and automatic `post-receipt` writes into `data/_sandbox/posts.jsonl`. Behind a `PublisherAdapter` interface, Postiz (`POST /posts`) or official APIs can swap in later without touching the iOS client.
- **Strongest argument against it:** Skipping Postiz means the prototype does not battle-test real OAuth token refresh, multipart upload limits, or platform container polling. Those are explicitly out of scope in `SCOPE.md` and belong to a future shipping build.

### Q8. The self-improvement loop without real posts
- **Pick:** **A three-signal Synthetic Performance Proxy (badged `SIMULATED` everywhere) wired directly into `measure/`, `learn/`, and `intel/feedback.py`, combined with real human edit-distance telemetry (`ops.jsonl`).**
  - **Stand-in metrics:** (1) Deterministic `qc/checks.py` craft score (0-100); (2) Blind 3-family judge panel (`03-pipelines/judge/`: Claude Opus 5.5, GPT-6.1/6.2 Sol, Gemini 4 Neon) ranking the cut head-to-head against 3 real public creator outlier videos (`data/outliers.jsonl` / `PLAYBOOK.md`) + 3 slop controls to estimate `three_sec_hold`, `avg_watch_s`, and `share_intent`; (3) Devin's real taste signals—his 1-tap `LOVE/LIKE/SKIP` rating and his **Thumb Edit Distance** (how many manual overrides he made to the AI's v1 cut).
  - **Allowed autonomous changes (bounded, 1-tap reversible):** Hook-class retrieval priors, numeric EDL pacing defaults (`pre_roll`, `max_pause`, `line_pad`, `zoom`) within `edl.py` safety bounds, default recipe recommendation per pillar, and drafting weekly A/B experiments (`experiments.py`, status `proposed`).
  - **Human-gated changes (1-tap Accept card):** Activating/retiring editorial rules in `04-agents/skills/feedback/rules.jsonl`, starting/stopping an A/B experiment, editing voice/brand tokens, or changing judge thresholds.
  - **How the user sees it learned:** Weekly "What Changed & Why" diff card on the Learn screen, inline `RULE fb_...` / `AUTO` provenance chips on new scripts and timelines, active experiment progress bar, and a "Thumb Edits per Video" downward trend chart.
- **Strongest argument against it:** Goodhart's Law—optimizing for an LLM judge panel can create polished, judge-pleasing videos that real viewers ignore. Anchoring every blind ballot to real public outlier videos and weighting Devin's real thumb edit-distance + `LOVE/SKIP` ratings cuts that risk sharply, while `learn/calibrate.py`'s Spearman check stays ready for real platform metrics later.

### Q9. Relation to APE SHIP
- **Pick:** **Standalone iPhone app target (`SocialStudio`, bundle `com.zerosumsolutions.socialstudio`) built as the working vertical slice for APE SHIP Journey J2 ("Reel + Loop"), sharing `ape-ship-mobile/DESIGN.md` tokens, Swift UI packages, and the typed card contract.**
- **Reason:** `/Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/PLAN.md` covers 8 agents, Shopify/Etsy, Stripe, sponsor deals, PRD generation, and a web canvas, with 10 unlogged conflicts in §0. Tying Social Studio to that scope delays an iPhone build by months. Building Social Studio standalone in modular Swift packages (`StudioDesignKit`, `StudioCardKit`, `StudioCaptureKit`, `StudioTimelineKit`) puts a real app on Devin's phone in days, and lets APE SHIP import those exact packages as Journey J2 later.
- **Strongest argument against it:** Two backend APIs (`studio-bridge` vs future APE SHIP cloud portal) risk wire-format drift. Defining `StudioTransport` as a Swift protocol and reusing `PLAN.md` §6's exact `{type, payload, blocking, risk}` card envelope keeps migration cheap.

### Q10. Build order
- **Pick:** **Five small vertical-slice phases (12 focused build days total), starting with a 2-day Phase 1 that proves Capture → Upload → Mac Cut → Phone Playback first.**
  - Phase 1 (Days 1-2): Teleprompter capture → chunked Tailscale upload → Mac `cut run --local-only` → phone playback.
  - Phase 2 (Days 3-5): Instant `AVMutableComposition` touch-up timeline + `Studio` agent chat + shared `ops.jsonl` undo + async HyperFrames master render & Live Activity.
  - Phase 3 (Days 6-7): Trends (`intel` + `last30days` + Share Extension) + Campaign/Island Calendar + AI script generation (`Director`).
  - Phase 4 (Days 8-9): Byte-bound hold-to-approve (`gate`) + Local Publisher scheduler + Fast-Forward clock + vertical Sandbox Feed with safe-zone chrome.
  - Phase 5 (Days 10-12): Synthetic Proxy + blind 3-family Judge Panel + Thumb-Diff Distillation + `learn/` experiments + Learn tab with visible rule provenance.
- **Strongest argument against it:** Phase 1 starts at step 3 (Film) using an existing script (`07-outputs/scripts/2026-W48/day-01.md`) rather than step 1 (Trends). We front-load Capture → Cut → Playback because video transfer, alignment, and rendering are the highest technical risks; de-risking them in 48 hours avoids building planning chrome on an unproven video pipeline.

---

## 2. Architecture

### Component Split (Phone vs Mac)

| Component | Runs on | Responsibility | Reused base |
|---|---|---|---|
| `StudioShell` | iPhone | Morphing bottom pill (`DESIGN.md` States 1-3), H1 Now Stage, Island Calendar, sheets, haptics | `/Users/zero-suminc./projects/clones/savee-ios-clone/App/Stash/Sources/Shell/CompactShell.swift`, `Design/Tokens.swift`, `Components/MasonryGrid.swift` |
| `StudioCapture` | iPhone | 9:16 `AVCaptureSession` recording (1080p, 30 fps, SDR/bt709), scrolling teleprompter strip, multi-take tagging | Pattern from `/Users/zero-suminc./projects/plant-stager-ios/ios/PlantStager/Features/Spots/CameraMeter.swift` |
| `StudioPreview` | iPhone | Real-time 60 fps `AVMutableComposition` playback over local raw or downloaded 480p proxy; native SwiftUI overlay compositor (`hook-title`, `word-caption`, `day-label`, `end-question`) reading `brand.json` + `safe-zones.json`; iOS 26 `SpeechAnalyzer` draft transcript | Apple `AVFoundation`, `SpeechAnalyzer`; tokens from `marketing-engine/05-brand/` |
| `StudioTimeline` | iPhone | Local `timeline-v1` + `ops.jsonl` state engine, 6 thumb gestures, shared undo/redo stack, offline draft queue in App Group storage | Tick model from `OpenCut-app/OpenCut` (`120,000 ticks/s`), op-log pattern from `openfilm/openfilm` |
| `StudioShareExt` & `StudioWidgets` | iPhone | iOS Share Extension for 1-tap TikTok/IG/YouTube link drop; ActivityKit Dynamic Island / Lock Screen Live Activity for Mac render progress | Extension & widget targets in `/Users/zero-suminc./projects/plant-stager-ios/ios/project.yml` and `savee-ios-clone` |
| `studio-bridge` | Mac | FastAPI + uvicorn service on `127.0.0.1:8840`, exposed via `tailscale serve --https=8840`. Auth via Keychain bearer token (ZS Vault). Handles REST, resumable SSE, chunked uploads, HTTP `Range` media serving, and Local Publisher scheduler + Fast-Forward clock | New (~600 lines Python 3.12, `uv`, `launchd`) |
| `AgentRouter` | Mac | `Studio` Chief + 4 workers (`Scout`, `Director`, `Editor`, `Analyst`). Calls subscription CLIs strictly through `_lib/models.py` (`claude -p`, `codex exec`, `agy -p`, `grok-subscription`). Checks quota via `codexbar usage --format json`. Streams `card-v1` over SSE | `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/_lib/models.py`, `04-agents/roles/*.md`, `CodexBar` |
| `MediaWorker` | Mac | Single-lane cut/render queue honoring `day_lock` (`cut/run.py`). Runs fast EDL pass (`ingest` + `whisper-cli` + CTC `timing.py` + `takes.py` + `edl.py` -> returns `timeline-v1` in <30 s) separately from heavy Master Render (`assemble_video` + `HyperFrames 0.9.70` + 2-pass `loudnorm` + `qc` + `pack`) | `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/cut/`, `qc/`, `06-templates/video/daily-v1/`, `06-templates/motion/*` |
| `IntelWorker` | Mac | Runs scheduled & on-demand trend collection, creator outlier scoring, `last30days-skill`, `claude-video` `/watch`, and `reverse-engineer-marketing` Stage 6 content teardowns | `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/intel/`, `tools/third-party/last30days-skill`, `tools/third-party/claude-video`, `marketingskills` |
| `LearningWorker` | Mac | Runs Local Publisher clock triggers, 3-signal Synthetic Proxy, blind 3-family Judge Panel, `measure/`, `learn/` (`lift.py`, `experiments.py`, `calibrate.py`, `review.py`), Thumb-Diff Distiller, and `intel/feedback.py` (`rules.jsonl`) | `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/{judge,measure,learn,gate}/`, `intel/feedback.py` |
| `DataStore` | Mac | Reads existing `marketing-engine/data/*.jsonl` (live intel/calendar/scripts); writes prototype runs into segregated `marketing-engine/data/_sandbox/*.jsonl` + `engine-sandbox.sqlite` under `.writer.lock`, keeping real production ledgers untouched | `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/_lib/data.py`, `data/schema.json` |

### Data Contracts (Named Formats)

1. **`script-v1` (JSON):** Daily filming and teleprompter contract. Keys: `schema`, `script_id`, `campaign_id`, `day`, `pillar`, `format`, `recipe_id`, `hook`, `lines[{id, text, shot, target_s}]`, `ending_question`, `applied_rules[{id, rule}]`, `source_trend_id`. Matches `marketing-engine/03-pipelines/script/` and `cut/run.py`.
2. **`upload-v1` (HTTP chunk protocol):** `POST /v1/uploads` (metadata: `project_id`, `take_id`, `bytes`, `sha256`, `fps`, `duration_s`) -> `upload_id`; `PATCH /v1/uploads/:id` with `Upload-Offset` and 4 MB body + `X-Chunk-SHA256`; `POST /v1/uploads/:id/complete` verifies whole-file SHA-256 and registers in `assets.jsonl`.
3. **`timeline-v1` (JSON):** Shared phone/Mac edit document (superset of `edl-v1` + `blocks-v1`). Keys: `schema: "timeline-v1"`, `project_id`, `version`, `timebase: 120000`, `fps: {num: 30, den: 1}`, `recipe_id`, `base_edl_sha256`, `tracks: {video: Segment[], overlay: OverlayBlock[], audio: AudioClip[]}`, `words[]` (source + output ticks, `line`, `take`, `kind`), `removed[]`, `candidates: {line_id: TakeCandidate[]}`, `settings` (`edl.py` params), `head_op_id`. Compiles deterministically down to `edl-v1` (`edl.json`) and HyperFrames `plan.json`.
4. **`timeline-op-v1` (JSONL — `ops.jsonl`):** Shared append-only edit history for both thumb and agent. One JSON line per op: `op_id`, `parent_op_id`, `batch_id`, `actor` (`"user"` or `"agent:editor"`), `kind` (`cut_word`, `restore_word`, `trim`, `split`, `delete_seg`, `swap_take`, `edit_overlay`, `move_overlay`, `set_zoom`, `set_recipe`), `target`, `before`, `after`, `manual_override: bool`, `reason`, `ts`.
5. **`review-pack-v1` (immutable folder `vN/`):** Existing `cut/run.py` bundle: `manifest.json`, `edl.json`, `timeline.json`, `ops.jsonl`, `blocks.json`, `qc.json`, `judge.json`, `captions.vtt`, `cover.png`, `proxy-480.mp4`, `final-9x16.mp4`, `rights.json`. Served over HTTP with `ETag` and `Accept-Ranges: bytes`.
6. **`card-v1` (SSE event stream):** `GET /v1/events?since=<seq>` emits `{seq, ts, event_type, worker, job_id?, progress?, card?: {type, id, payload, blocking, risk, digest_sha256?}}`. Closed card types matching `ape-ship-mobile/PLAN.md` §6: `chips`, `script_card`, `edit_diff`, `post_preview`, `approval_ticket`, `experiment_card`, `learning_diff`, `job_progress`.
7. **`sandbox-post-v1` & `sandbox-metric-v1` (JSONL):** Same column schemas as `marketing-engine/data/schema.json` (`posts`, `specs`, `metrics`, `judgements`, `experiments`, `reviews`), isolated under `data/_sandbox/` and stamped `store: "sandbox"` and `source: "sim_proxy_v1"`.
8. **`feedback-rule-v1` (JSONL):** Exact `intel/feedback.py` append-only event log (`event: add|accept|retire`, `id`, `rule`, `applies_to`, `source_kind`, `source_name`, `source_ref`, `accepted_by`, `why`).

### System Diagram

```text
+-----------------------------------------------------------------------+
|  iPhone (SocialStudio.app - SwiftUI / iOS 26 / Swift 6)               |
|                                                                       |
|  [Now Stage / Island Cal] [Trends & Plan] [Camera + Teleprompter]     |
|  [Touch-Up Studio: AVMutableComposition + SwiftUI Overlays + OpsLog]  |
|  [Sandbox Feed & Learn]   [Morphing Studio Bar + Typed Card Sheet]    |
|  [Share Extension]        [ActivityKit Live Activity]                 |
|        |                                    ^                         |
|        | Offline Queue (App Group SQLite)   | Local SpeechAnalyzer    |
+--------|------------------------------------|-------------------------+
         |  HTTPS over Tailscale Serve (*.ts.net:8840) + Bearer Token
         |  - REST JSON (script-v1, timeline-v1, ops, sandbox, learn)
         |  - Resumable 4 MB Upload (upload-v1) & Range MP4 Streaming
         |  - SSE Stream (card-v1, job progress, agent replies)
         v
+-----------------------------------------------------------------------+
|  Mac (studio-bridge - FastAPI :8840 via launchd)                      |
|                                                                       |
|  +------------------------+   +------------------------------------+  |
|  | AgentRouter            |   | Local Publisher + Sandbox Clock    |  |
|  | Studio (Chief)         |   | - gate SHA-256 hold approvals      |  |
|  |  -> Scout   (intel)    |   | - scheduled slot runner            |  |
|  |  -> Director(plan/scr) |   | - Fast-Forward (+24h/+48h/+7d)     |  |
|  |  -> Editor  (cut/ops)  |   +------------------------------------+  |
|  |  -> Analyst (learn)    |                                           |
|  +-----------+------------+                                           |
|              | (strictly via _lib/models.py - subscription CLIs only) |
|              v                                                        |
|     [claude -p | codex exec | agy -p | grok-subscription]             |
|                                                                       |
|  +--------------------+  +--------------------+  +-----------------+  |
|  | MediaWorker        |  | IntelWorker        |  | LearningWorker  |  |
|  | - whisper-cli+CTC  |  | - intel/ (YT/HN)   |  | - judge/ (3-fam)|  |
|  | - takes.py, edl.py |  | - last30days-skill |  | - Thumb-Diff    |  |
|  | - HyperFrames 0.9  |  | - claude-video     |  | - measure/      |  |
|  | - ffmpeg loudnorm  |  | - rev-eng-mktg S6  |  | - learn/ (lift, |  |
|  | - qc/ (52 checks)  |  | - (opt) ScrapeCr.  |  |   exp, review)  |  |
|  +---------+----------+  +---------+----------+  +--------+--------+  |
|            |                       |                      |           |
|            v                       v                      v           |
|  +-----------------------------------------------------------------+  |
|  | marketing-engine/ Storage (serialized via .writer.lock/day_lock)|  |
|  | - assets/raw/<lane>/ & 07-outputs/<lane>/dayNN/vN/ (packs)      |  |
|  | - data/*.jsonl (read live intel/cal)                            |  |
|  | - data/_sandbox/*.jsonl + engine-sandbox.sqlite (prototype rw)  |  |
|  | - 04-agents/skills/feedback/rules.jsonl (accepted rules)        |  |
|  +-----------------------------------------------------------------+  |
+-----------------------------------------------------------------------+
```

### Observability & Quota Guardrails
- Every stage logs structured rows to `data/_sandbox/runs.jsonl` (`run_id`, `stage`, `wall_s`, `exit_code`, `model`, `host`, `error`) and emits stage transitions over SSE so the phone always shows exact status (never an infinite spinner).
- Every rendered version writes `manifest.json` (SHA-256 verified) and `qc.json` (52 checks), surfaced as a green/amber/red pill inside Touch-Up Studio.
- Before heavy multi-model calls (script critique, 3-family judge panel), `AgentRouter` checks `/opt/homebrew/bin/codexbar usage --format json` (cached 5 min) and steps down `Opus -> Sonnet -> Haiku` or deterministic fallback (`takes.py` score fallback, pure-code `edl.py`) if a subscription window exceeds 85%.

---

## 3. Feature List by Screen

Navigation follows `/Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/DESIGN.md`: full-bleed `#0E0E0E` dark ground, Geist / Geist Mono, one floating glass bottom pill with 5 slots (`Home`, `Studio` [morphs into agent chat], `Film` [+], `Trends`, `Feed/Learn`), no nested menus deeper than 2 levels.

### Screen 1: Home / Today (`Now Stage` + `Island Calendar`)
- **v1 (Must):**
  - "Needs You" single full-width deck card (swipeable: pending approvals, ready-to-review cuts, proposed learning rules) — reuses `DESIGN.md` H1 + `/Users/zero-suminc./projects/clones/savee-ios-clone/App/Stash/Sources/Shell/CompactShell.swift`.
  - Collapsible 2-week Island Calendar header showing filming slots, scheduled sandbox posts, and red "needs you" dots — reuses `DESIGN.md` C1/C2 + `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/plan/` (`calendar.jsonl`).
  - Active Worker Status Strip (1 live gradient ring `#7B61FF -> #3DD6F5 -> #FF7AD9` on the lead running worker, ETA, % progress) — reuses `DESIGN.md` Live Accent + SSE `job_progress` card.
  - Daily filming commitment counter (e.g. `1 / 1 daily video filmed`, `4-day streak`, inspired by Rule of 100 inputs-you-control) — reuses `/Users/zero-suminc./.claude/skills/100m-leads/SKILL.md`.
  - Recent drafts 2-column flush masonry grid below the fold (2 pt `#000000` seam, square corners) — reuses `/Users/zero-suminc./projects/clones/savee-ios-clone/App/Stash/Sources/Components/MasonryGrid.swift`.
- **v2 (Should):**
  - Morning 20-second voice brief from `Studio` (Apple on-device TTS / `AVSpeechSynthesizer`) — reuses `ape-ship-mobile/PLAN.md` §3 J2.
  - Dynamic Island + Lock Screen Live Activity showing Mac HyperFrames render progress — reuses `DESIGN.md` C3 + Widget target pattern in `/Users/zero-suminc./projects/plant-stager-ios/ios/project.yml`.
- **Cut:**
  - Multi-workspace team inbox, Shopify/Stripe business revenue tiles, sponsor deal rows (`ape-ship-mobile/PLAN.md` J3/J4).

### Screen 2: Trends & Plan (`See` + `Plan`)
- **v1 (Must):**
  - Outlier & Hook Feed: filterable cards showing creator outliers (`2x` notable, `10x` exceptional), hook class (8 classes), spoken opener quote, and why it worked — reuses `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/intel/` (`data/outliers.jsonl`, `hooks.jsonl`, `trends.jsonl`).
  - On-demand Topic Trend Scan ("What's moving in AI agents this week?") — reuses `/Users/zero-suminc./projects/tools/third-party/last30days-skill/skills/last30days/scripts/last30days.py`.
  - 1-Tap "Turn Into Script" button on any trend/outlier: runs `Director` with `social` 3-second hook rules + no-AI-tells + active `rules.jsonl`, returns a `script-v1` card with inline `RULE fb_...` provenance badges — reuses `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/script/`, `/Users/zero-suminc./projects/tools/third-party/marketingskills/skills/social/SKILL.md`, `intel/feedback.py`.
  - Campaign Builder (simple 7-day campaign object: goal, 3 pillars, recipe mix, daily slots, `give:ask >= 3:1` check) — extends `marketing-engine/03-pipelines/plan/` + `/Users/zero-suminc./.claude/skills/100m-leads/SKILL.md`.
  - iOS Share Extension ("Send to Social Studio") to drop any TikTok/IG/YouTube URL from outside the app; `Scout` extracts transcript + frames + hook class — reuses ShareExtension shape from `/Users/zero-suminc./projects/clones/savee-ios-clone/` + `/Users/zero-suminc./projects/tools/third-party/claude-video/` + `intel/intake.py`.
- **v2 (Should):**
  - Creator Channel Teardown card (top third vs bottom third trait comparison on a watched channel) — reuses `/Users/zero-suminc./projects/tools/third-party/marketingskills/skills/reverse-engineer-marketing/SKILL.md` Stage 6.
  - Optional ScrapeCreators / Monid toggle for automated TikTok/IG creator feed polling (`research/03-landscape.md` §5).
  - Reference Video Style Picker showing the 19 recipes from `03-pipelines/cut/recipes.py` with Devin's `picks.json` scores.
- **Cut:**
  - Automated browser-cookie scraping of logged-in Instagram/TikTok feeds; NotebookLM export; AEO/SEO pages and cold email drafts (`marketing-engine/03-pipelines/aeo/`, `email/`).

### Screen 3: Camera & Teleprompter (`Film`)
- **v1 (Must):**
  - Full-bleed 9:16 1080p 30 fps SDR recorder with front/back toggle, framing grid, and live audio meter — reuses `AVCaptureSession` pattern from `/Users/zero-suminc./projects/plant-stager-ios/ios/PlantStager/Features/Spots/CameraMeter.swift`.
  - Top glass Teleprompter Strip bound to `script-v1`: highlights current line (`L1`, `L2`, ...), tap or swipe to advance line, shows shot prompt and target seconds (`2.0 s hook`), plus take counter (`L2 · Take 2`).
  - Instant Stop-and-Send: saves clip locally, runs quick iOS 26 `SpeechAnalyzer` draft transcript, and starts background chunked upload (`upload-v1`) to `studio-bridge` so Devin can keep filming take 2 without waiting.
  - Multi-clip Session Tray: import existing clips from Camera Roll or combine 2-5 clips recorded in one session — maps to `bin/engine cut assemble` (`03-pipelines/cut/assemble.py`).
- **v2 (Should):**
  - Voice-paced auto-scrolling teleprompter driven by live `SpeechAnalyzer` word matching.
  - Auto-retake detector: pausing and restarting a line automatically tags `L2-t1`, `L2-t2` markers in clip metadata before upload.
  - Framing ghost overlay: translucent last frame from Day N-1 to keep a locked series frame (`PLAYBOOK.md` P11).
- **Cut:**
  - AR beauty filters, green-screen/AI subject cutout, 4K60 ProRes capture, dual-camera simultaneous recording.

### Screen 4: Touch-Up Studio (`Edit` + `Touch Up`)
- **v1 (Must):**
  - Real-time 60 fps `AVMutableComposition` 9:16 player with native SwiftUI overlays (`hook-title`, `word-caption`, `day-label`, `end-question`) and toggleable TikTok/IG/Shorts safe-zone guides (`05-brand/safe-zones.json`).
  - Synced Transcript Word Rail: tap any word to cut/restore (with greyed strikethrough for removed fillers/pauses); shows line markers (`L1`..`L7`) — backed by `timeline-v1` + `03-pipelines/cut/edl.py`.
  - Mini 3-Track Touch Timeline (`Video`, `Overlays`, `Audio` waveform): drag in/out handles (word-safe snap), split at playhead, delete segment, toggle `1.0x / 1.08x` punch-in zoom — tick model from `OpenCut-app/OpenCut`, op log from `openfilm/openfilm`.
  - Line Take Switcher sheet: tap any line chip to preview and swap alternate recorded takes (`L3-t1`, `L3-t2`) — backed by `inputs.json` candidates from `03-pipelines/cut/takes.py`.
  - Inline Hook & End-Question Editor with live brand-rule linting (`<=7 words`, sentence case, no exclamation marks, banned words from `05-brand/voice.md` & `claims.md`).
  - Recipe Selector (`daily`, `retake-ladder`, `one-take` + R5/R6/R12 layers) — backed by `03-pipelines/cut/recipes.py`.
  - Shared Undo/Redo & Edit History drawer showing both thumb ops and `Editor` agent batch ops from `ops.jsonl`, with 1-tap revert on any agent pass.
  - Background **Render Master** button + QC Badge (`48/52 pass`, tap to inspect failures + sensitive-frame redaction checklist) — triggers Mac HyperFrames `06-templates/video/daily-v1/` + `03-pipelines/cut/render.py` + `03-pipelines/qc/`.
- **v2 (Should):**
  - Split-stack R4 layout (screen recording on top 60%, face below 40%) and R14 Stakes Title / R15 Running Tracker motion blocks (`03-pipelines/cut/recipes.py` build queue).
  - B-roll insert track (pick from local Camera Roll or request a clip via Mish daemon `/Users/zero-suminc./projects/mish/apps/daemon/src/media/`).
  - Background music track with auto-ducking and beat markers (`03-pipelines/cut/render.py` audio filter chain).
  - Speed control (`0.5x` - `2.0x`) and per-overlay position/scale keyframes.
- **Cut:**
  - Multi-layer CapCut effects/stickers library, color grading LUT curves, AI voice cloning/dubbing (`voicestudio`), collaborative multiplayer timelines.

### Screen 5: Schedule, Sandbox Feed & Learn (`Post` + `Measure` + `Learn`)
- **v1 (Must):**
  - Post Preview & Byte-Bound Approval Sheet: 9:16 final master playback, editable IG/TikTok/Shorts captions validated against `marketingskills/skills/social/references/platform-limits.md`, cover thumbnail (`cover.png`), proposed slot picker, SHA-256 12-hex digest, and 0.8 s press-and-hold red control — reuses `DESIGN.md` hold-to-approve + `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/gate/`.
  - Scheduled Queue + **Fast-Forward Clock** button (`+24 h`, `+48 h`, `+7 d`) so Devin can fire scheduled posts and age them through simulated metric windows on demand — new Local Publisher in `studio-bridge`.
  - Vertical Sandbox Feed: full-screen swipeable 9:16 feed showing Devin's simulated published posts interleaved with benchmark outlier reference cards, complete with simulated 24 h / 48 h / 7 d metrics and 1-tap `LOVE / LIKE / SKIP` self-rating.
  - Learn Dashboard (`SIMULATED` banner): KPI strip (median 3 s hold lift, avg watch lift, QC pass rate, **Thumb Edits per Video**), active weekly A/B experiment bar (`Arm A` vs `Arm B` against stop rule), Judge Panel breakdown (3 model families with timestamped cites), and "Proposed Changes" list with 1-tap `Accept` / `Reject` / `Retire` writing to `rules.jsonl` — reuses `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/learn/` (`lift.py`, `experiments.py`, `review.py`), `judge/`, and `intel/feedback.py`.
- **v2 (Should):**
  - Interactive metric Q&A ("Why did stakes endings beat questions?") using typed chart cards — pattern from `/Users/zero-suminc./projects/tools/opendashboards` and `mish/packages/genui-catalog`.
  - Side-by-side Version Compare (scrub `v1` AI cut vs `v2` user touch-up with diff highlights).
  - Optional Postiz adapter export (`POST /posts`) or iOS native Share Sheet handoff if Devin ever wants to move a pack out to a real app.
- **Cut:**
  - Live Instagram/TikTok/YouTube OAuth posting flows, comment/DM inbox management, paid ad buying, multi-account agency switching.

### Global Surface: Morphing `Studio` Agent Bar & Typed Card Sheet
- **v1 (Must):**
  - State 1 collapsed 5-slot glass pill -> State 2 expanded ask field -> State 3 docked `Studio` chat sheet (`DESIGN.md` Bottom Bar), with push-to-talk dictation (`SpeechAnalyzer`), text input, and closed typed-card renderer (`chips`, `script_card`, `edit_diff`, `post_preview`, `approval_ticket`, `experiment_card`, `learning_diff`).
  - Context awareness: asking "cut that stumble right here" while on Touch-Up Studio automatically attaches the current playhead timestamp (`t=12.4s`) and active `timeline-v1` head op (`studio.py` `where` pattern).
- **v2 (Should):**
  - Full-duplex voice stage with barge-in (`ape-ship-mobile/DESIGN.md` V1) using Apple on-device speech.
- **Cut:**
  - Paid real-time voice API vendors, wake-word listening, unconstrained HTML/JS generative UI.

### Tech Debt Ledger (`THIRD_PARTY.md` for a Future Product)
Borrowing freely now speeds up the prototype, and `THIRD_PARTY.md` tracks what a commercial build must replace:
- From `savee-ios-clone`: replace/clean any copied shell code and pass the `grep -riE "savee|stash"` gate from `savee-ios-clone/COPYRIGHT.md`.
- Any AGPL/GPL snippets studied or borrowed (Postiz schemas, OpenChatCut/palmier-pro ideas): clean-room rewrite before shipping externally.
- Local Publisher + Synthetic Proxy: keep behind `PublisherAdapter` and `MetricsSourceAdapter` interfaces so official platform APIs (Instagram Graph, YouTube Analytics, TikTok Display) replace simulated metrics cleanly.

---

## 4. The Self-Improvement Loop in Detail

The loop adapts `/Users/zero-suminc./projects/tools/third-party/marketingskills/skills/marketing-loops/SKILL.md`'s 9-part loop anatomy and `/Users/zero-suminc./.claude/skills/100m-leads/SKILL.md`'s `More -> Better -> New` diagnostic order on top of `marketing-engine/03-pipelines/{measure,learn,judge}/` and `intel/feedback.py`.

### 4.1 Data In (Four Grounded Inputs, Zero Fake Live Claims)
Every figure carries `source` and `store: "sandbox"`. Missing reads store `null` (`"unavailable"`), never `0`.

1. **Deterministic Craft & QC Telemetry (`03-pipelines/qc/`):** 52 checks on the rendered `final-9x16.mp4` (`hook.visible <= 0.5 s`, `hook.words <= 7`, `cuts.silence`, `captions.wer`, `captions.contrast >= 4.5:1`, `safe_zone`, `audio.lufs == -14 +/- 1`, plus `PICKS.md` advisory pacing targets: first cut near `2.1 s`, opening cut faster than body, final hold `>= 3.0 s`).
2. **Blind 3-Family Judge Panel (`03-pipelines/judge/`):** On every sandbox publish, `LearningWorker` builds a blind pack with the rendered clip's sampled frames (6+ frames, first `<= 1 s`, max gap `8 s`) + timed `captions.vtt`, paired against **3 real public reference outlier videos** from `data/outliers.jsonl` / `PLAYBOOK.md` (with known public view-to-median ratios, e.g. 1.2x, 3.8x, 9.4x) and **3 slop controls** (`judge/matched.py`). Three distinct subscription families (Claude Opus 5.5, GPT-6.1/6.2 Sol, Gemini 4 Neon) score blindly on 6 dimensions (hook stop-power, clarity sound-off, pacing, authenticity/voice, proof specificity, ending pull) with mandatory frame/time citations, then rank the set.
3. **Human Edit-Distance Telemetry (`ops.jsonl` — Real Signal, Not Simulated):** Before publishing, `LearningWorker` diffs `ai_v1` (Editor's first cut) against `user_final` (the version Devin approved). It counts: total thumb ops, words restored, pauses restored (with duration and position), opening seconds trimmed, takes swapped, hook words changed, and recipe overrides.
4. **Explicit Human Taste & Creator Benchmarks:** Devin's 1-tap `LOVE (+2) / LIKE (+1) / SKIP (-1)` rating in the Sandbox Feed (same scale as `00-research/reference-videos/picks.json`), plus weekly public outlier trait shifts from `intel/` + `reverse-engineer-marketing` Stage 6.

### 4.2 Deterministic Computation (No Model Writes a Metric)
- **Synthetic Proxy Scoring (`sim_proxy_v1`):** Pure Python converts `(QC pass ratio, blind panel rank vs anchored real creator outliers, thumb edit penalty)` into reproducible simulated 24 h / 48 h / 7 d readings (`views`, `three_sec_hold`, `avg_watch_s`, `completion_rate`) written to `data/_sandbox/metrics.jsonl` when each window matures (or on Fast-Forward).
- **Lift & Classification (`learn/lift.py`):** Exact existing formula: `lift = metric_at_age_T / median(trailing 10 comparable earlier posts)` (same platform, format, duration band, window; minimum 3 comparables else `"unavailable"`). Winner `>= 1.5`, loser `<= 0.6`, mixed if split.
- **Volume-First Check (`100m-leads` Stage 7):** Before suggesting creative micro-tweaks, `Analyst` checks weekly output volume against Devin's target (e.g., `< 3 posts/week` flags a volume constraint first: *"More before Better: 2 posts this week; film 3 more before changing recipes"*).
- **Single-Variable Experiment Engine (`learn/experiments.py`):** Tests one spec field at a time (`ending_type`, `first_frame_type`, `hook_type`, `caption_style`, `template`) on its matched primary metric (`three_sec_hold` for hook/first-frame/template; `avg_watch_s` for ending/caption). Stop rule: 6 posts per arm (12 total), or 42 days, or early stop if an arm's first 3 posts all score lift `<= 0.6`.
- **Judge Calibration (`learn/calibrate.py`):** Computes Spearman rank correlation between each judge family's scores and Devin's `LOVE/LIKE/SKIP` + edit-distance acceptance rate (and later real platform lift once live posts exist). Below 30 paired posts, reports `"not tuned (N/30)"` and refuses to alter judge weights.

### 4.3 Loop Cadence & Guardrails (9-Part Anatomy from `marketing-loops`)
- **Check cadence:** Per-post on sandbox publish (Thumb-Diff + Judge Panel); weekly Monday 06:00 (or manual "Run Weekly Review" tap) for lift, experiments, and proposed rules.
- **Acts when:** (a) >= 3 consecutive posts share a recurring thumb-diff pattern, OR (b) >= 3 comparable posts finish a 7 d window with a clean winner/loser contrast (`review.py`), OR (c) a running experiment hits its stop rule. Otherwise logs `"checked, nothing to change"`.
- **Self-check:** Verifies `snapshot.py` input hashes, checks `data_quality` (missed/disputed windows excluded), verifies `min_baseline >= 3`, and checks that all 3 judge families passed calibration (`judge calibrate` against 3 Devin `LOVE` vs 3 `SKIP` anchors).
- **State / idempotency:** Append-only `data/_sandbox/{posts,metrics,experiments,reviews}.jsonl` and `04-agents/skills/feedback/rules.jsonl` with idempotency keys and `supersedes` pointers; cooldown of 7 days before re-proposing a rejected rule.
- **Stop / bail-out:** Halts auto-adjustments if a judge family fails calibration, if subscription quota > 85%, or if Devin taps the global "Freeze Learning" toggle.

### 4.4 What the Loop May Change

| Scope | Concrete Target | Authority | Bounds & Reversibility |
|---|---|---|---|
| **Tier 1: Autonomous** | Hook-class retrieval weights in `script/` (which of the 8 hook classes rank top-5 for `Director`) | Auto-applied, logged in `learning_deltas.jsonl` | Bounded `[0.5x, 2.0x]` weight; 1-tap Reset to uniform |
| **Tier 1: Autonomous** | Numeric `edl.py` pacing defaults (`pre_roll`, `line_pad`, `keep_pad`, `max_pause`, `zoom` on/off) | Auto-applied after 3 consistent thumb-diffs | Clamped inside `edl.py` safety ranges (e.g., `pre_roll` 0.12-0.35 s, `max_pause` 0.25-0.80 s); `-48 dBFS` silence rule never loosened; 1-tap Revert |
| **Tier 1: Autonomous** | Default recipe recommendation per content pillar (`daily`, `retake-ladder`, `one-take`) | Auto-suggested as pre-selected chip on Script Card | Devin can tap any other recipe in 1 tap |
| **Tier 1: Autonomous** | Draft next Monday review (`monday.md`), 3 proposed changes, and 1 proposed experiment | Written with `status: "proposed"` | Zero effect on scripts or cuts until accepted |
| **Tier 2: Human-Gated** | New or retired editorial rules in `04-agents/skills/feedback/rules.jsonl` (injected into `Director` and `Editor` prompts) | Proposed as a card; requires Devin's tap (`intel/feedback.py accept`) | Append-only; retirable in 1 tap with audit trail |
| **Tier 2: Human-Gated** | Start/stop an A/B experiment (`experiments.py`) | Proposed card; requires Devin's tap | One active experiment at a time |
| **Tier 2: Human-Gated** | Voice rules (`voice.md`), caption design tokens (`brand.json`), judge thresholds (`calibrate.py`), pillar drops | Proposed only (and judge tuning locked below 30 posts) | Explicit file diff preview + approval |
| **Forbidden (Never Changed)** | `recipes.py` `HARD_PREFIXES`: truth (no invented/cut words, negation guard), 4.5:1 contrast, safe zones, -14 LUFS loudness, withheld name/price flags | Hard-coded policy (`recipes.check_policy`) | Cannot be altered by any agent or learning run |

### 4.5 How the User Sees That It Learned
1. **Weekly "What Changed" Diff Card (Learn Screen):** Shows winners vs losers, the 3 proposed changes with linked post IDs and judge frame citations, and exact parameter diffs (`pre_roll: 0.25 s -> 0.16 s · based on your last 4 trims`). Every Tier 1 auto-change has a `Revert` button; every Tier 2 proposal has `Accept` / `Dismiss`.
2. **Inline Provenance Chips on New Scripts & Cuts:** On Day N's Script Card and Touch-Up header, compact mono badges state what memory shaped this draft—for example: `RULE fb_9c12a4 · Lead with verdict (<=5 words)` or `AUTO · Tight opening 0.15 s (from 4 thumb trims)`. Tapping a chip reveals the backing posts and lets Devin retire the rule right there.
3. **Touch-Up Effort Chart (Anti-Goodhart Proof):** The Learn screen plots **Thumb Edits per Video** and **% AI First-Cut Kept** alongside simulated hold/watch lift. Watching manual edits drop from 12 to 2 across 10 videos proves the system learned Devin's taste even without real social distribution.
4. **Live Experiment Progress Bar:** A compact two-arm tracker (`Ending test: Stakes 4/6 vs Question 4/6 · Stakes +0.42 lift · 2 posts to stop rule`) sits at the top of Learn and tags the active arm on today's Script Card.

---

## 5. Build Phases (Every Phase Ends with an iPhone Demo)

### Phase 1 (Days 1-2): Film -> Auto-Cut -> Watch on iPhone *(Small Vertical Slice)*
- **Goal:** Prove the hardest pipe end-to-end (capture, large upload over Tailscale, Mac cut, phone playback) before building any extra screens.
- **Mac build:** Minimal `studio-bridge` (`FastAPI` on `:8840` + `tailscale serve --https=8840`), bearer token from ZS Vault, `GET /v1/scripts/today` (reads existing `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/scripts/2026-W48/day-01.md`), `upload-v1` chunk receiver, `POST /v1/projects/:id/cut` calling `bin/engine cut assemble` + `cut run --local-only`, `GET /v1/events` SSE job status, and `Range` streaming of `proxy-480.mp4` + `edl.json`.
- **Phone build:** New `xcodegen` SwiftUI project (`SocialStudio`, copied from `/Users/zero-suminc./projects/plant-stager-ios/ios/project.yml` with `DESIGN.md` colors/fonts). Three bare screens only: Today Script card -> Camera + Teleprompter (`AVCaptureSession`) -> Playback viewer with progress status.
- **iPhone Demo:** Devin opens Social Studio on his iPhone over Wi-Fi or LTE, reads 3 script lines off the teleprompter, taps Done, watches live upload + Mac cut progress, and plays back the auto-cut, captioned `proxy-480.mp4` inside the app.

### Phase 2 (Days 3-5): Instant Touch-Up Timeline + Shared Agent Edit History
- **Goal:** Make editing feel fast (0 s local preview) and unify thumb edits with conversational agent edits.
- **Mac build:** Add `timeline-v1` compiler (`timeline <-> edl-v1` + `plan.json`), `ops.jsonl` sync endpoint (`POST /v1/projects/:id/ops`), fast-draft endpoint (returns `timeline-v1` after `whisper-cli` + CTC + `edl.py` in <30 s without waiting for HyperFrames), async Master Render endpoint (runs full HyperFrames + `loudnorm` + `qc`), and `Studio` + `Editor` agent SSE routes translating natural-language notes ("tighten opening under 3 s", "swap line 2 to take 2") into `TimelineOp` batches.
- **Phone build:** `StudioPreview` (`AVMutableComposition` + native SwiftUI overlays for `hook-title`, `word-caption`, `day-label`, `end-question` + safe-zone overlay + iOS 26 `SpeechAnalyzer` offline draft), 6 thumb editing gestures (word tap cut/restore, trim handles, split/delete, take switcher, inline hook edit, zoom/recipe toggle), morphing `Studio` bottom bar (`DESIGN.md` States 1-3), shared Undo/Redo history sheet, and ActivityKit Live Activity for Mac master renders.
- **iPhone Demo:** Devin opens his Phase 1 cut on his iPhone, taps out two filler words and drags a trim handle at 60 fps with zero wait, opens the `Studio` bar and says "use take 2 for line 3 and make the hook 5 words", sees the agent's batch highlight on the timeline, taps Undo once to verify clean rollback, reapplies, and triggers a background Mac HyperFrames master render while tracking progress on the Lock Screen.

### Phase 3 (Days 6-7): Trends, Share Extension & Campaign Planner (`See` + `Plan`)
- **Goal:** Close the front half of the loop so every film session starts from real trends and a real plan.
- **Mac build:** Wire `Scout` (`intel/` live JSONL + `last30days-skill` + `claude-video` `/watch` + `reverse-engineer-marketing` Stage 6 teardown) and `Director` (`plan/` + `script/` + `social` + `100m-leads` daily commitment + `intel/feedback.py` active rules). Expose `/v1/trends`, `/v1/intake`, `/v1/campaigns`, `/v1/scripts/generate`.
- **Phone build:** Trends & Plan screen (outlier/hook masonry & list cards, on-demand topic scan, 7-day Campaign builder, Script Cards with `RULE` badges), H1 Home Now Stage + collapsible 2-week Island Calendar (`DESIGN.md` C1/C2), and `StudioShareExt` (iOS Share Extension).
- **iPhone Demo:** Devin shares a public YouTube Short or TikTok URL from Safari/TikTok via the iOS Share Sheet into Social Studio, sees `Scout`'s hook/pacing breakdown appear in Trends, taps "Turn into today's script", reviews `Director`'s script card on the Island Calendar, and launches straight into the Camera teleprompter with that script loaded.

### Phase 4 (Days 8-9): Byte-Bound Approval, Local Scheduler & Sandbox Feed (`Post`)
- **Goal:** Make scheduling, approval, and posting feel completely real without touching live social accounts.
- **Mac build:** Wire `gate/` SHA-256 digest binding (`POST /v1/approvals/hold`), Local Publisher time-triggered queue (`POST /v1/schedule`), platform-limits validator (`social/references/platform-limits.md`), **Fast-Forward Clock** endpoint (`POST /v1/sandbox/advance`), and Sandbox Feed API writing `data/_sandbox/posts.jsonl` + `specs.jsonl`.
- **Phone build:** Post Preview & Hold-to-Approve sheet (0.8 s red border fill + ramp haptic, exact SHA-256 digest, caption editor, slot picker), Scheduled Queue view with Fast-Forward demo controls, and vertical swipeable Sandbox Feed player with TikTok/IG/Shorts safe-zone chrome toggles and `LOVE/LIKE/SKIP` rating buttons.
- **iPhone Demo:** Devin opens a rendered master, edits the IG/TikTok caption, press-and-holds 0.8 s to approve its exact bytes (then verifies editing 1 character voids approval and requires a fresh hold), schedules it for tomorrow 7 pm, taps "Fast-Forward +24 h", and watches it land live in the vertical Sandbox Feed.

### Phase 5 (Days 10-12): Self-Improvement Loop & Live Learning UI (`Measure` + `Learn`)
- **Goal:** Close the full 8-step loop so analytics and thumb diffs visibly improve the next script and edit.
- **Mac build:** Wire `LearningWorker`: blind 3-family Judge Panel (`judge/` on Sol, Neon, Opus anchored to 3 `outliers.jsonl` videos + 3 slop controls), Thumb-Diff Distiller (`diff(ai_v1, user_final)`), deterministic `sim_proxy_v1` metric generator at 24 h / 48 h / 7 d windows, `measure/` + `learn/` (`lift.py`, `experiments.py`, `calibrate.py`, `review.py`), Tier 1 auto-parameter updater with revert log, and `intel/feedback.py` rule accept/retire endpoints.
- **Phone build:** Learn tab (KPI strip + `SIMULATED` badge, Touch-Up Effort downward chart, active A/B experiment bar, Judge Panel frame-cited critique sheet, Weekly "What Changed" diff card with 1-tap `Accept` / `Revert`), plus inline `RULE` and `AUTO` chips wired onto Script Cards and Touch-Up headers.
- **iPhone Demo:** Devin fast-forwards 4 sandbox posts (seeded alongside the 24 existing rehearsal posts in `data/_rehearsal/` so baselines have >=3 comparables immediately), views the blind 3-family Judge breakdown and winning vs losing traits, sees `Analyst` propose a new hook rule and auto-tighten `pre_roll` from his thumb diffs, taps `Accept` on the rule, generates tomorrow's script, and sees the newly learned rule visibly applied and cited on the Script Card.

---

## 6. Top Risks and the Cheapest Test That Retires Each One

| # | Risk | Why it matters (verified evidence) | Cheapest test to retire it |
|---|---|---|---|
| **R1** | **Mac cut/render latency breaks mobile flow** | `acceptance-02/result.md` measured 34 min for v1 cut and 12 min (`724 s`) for v2 revise due to full HyperFrames + OCR QC on every edit. | **30-min benchmark (Day 1):** Run `timing.py` + `takes.py` + `edl.py` (skipping HyperFrames) on `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/raw/2026-11-19/IMG_0306.MOV` and verify `timeline-v1` returns in `< 30 s`, then verify `AVMutableComposition` plays those segments at 60 fps on Devin's iPhone. |
| **R2** | **Phone preview drifts from HyperFrames master** | SwiftUI overlays and HyperFrames HTML/GSAP (`06-templates/motion/word-caption/block.html`) are two render engines. | **1-hour frame diff (Day 3):** Feed `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/real-footage/day01/v2/edl.json` and `blocks.json` to both SwiftUI preview and HyperFrames; compare frames at `t=0.5 s` (hook) and `t=6.0 s` (caption) for safe-zone position, wrap count, and contrast `>= 4.5:1`. |
| **R3** | **Large `.MOV` uploads fail over cellular/Tailscale** | Raw phone clips are 200-500 MB (`assets/raw/` totals 1.3 GB for 9 clips); iOS suspends sockets when backgrounded. | **20-min field test (Day 1):** Turn Wi-Fi off on Devin's iPhone, upload a 250 MB clip over LTE to `studio-bridge` via `URLSession` background chunked upload, force-quit the app at ~50%, relaunch, and assert clean resume + matching SHA-256. |
| **R4** | **Thumb edits break `edl.py` word-safe invariants or undo history** | `edl.py` rejects mid-word cuts and dropped negations; `studio.py` only supported a narrow subset of edits. | **1-hour unit test suite (Day 3):** Replay 10 mixed sequences of finger ops (`cut_word`, `trim`, `split`, `undo`) and agent ops (`tighten opening`, `swap take`) through `ops.jsonl -> timeline-v1 -> edl-v1` and assert exact undo round-trip, zero lost negations, and clean `qc` pass. |
| **R5** | **Subscription CLI quota exhaustion or slow cold starts** | `models.py` runs `claude -p`, `codex exec`, `agy -p` per call; a 3-family blind judge pass + script critique can spike usage windows. | **30-min quota probe (Day 2):** Run one complete synthetic cycle (1 script + 1 cut take-pick + 3 editor chat turns + 1 blind 3-family judge run) while logging `/opt/homebrew/bin/codexbar usage --format json` before/after and wall-clock latency; enforce step-down and deterministic fallbacks when a window passes 85%. |
| **R6** | **Judge-panel Goodharting (optimizing for LLM slop)** | Without real views, an uncalibrated LLM judge can reward robotic hooks that Devin hates. | **1-hour calibration gate (Day 10):** Run the blind 3-family panel on 6 already-rated videos from `00-research/reference-videos/picks.json` (3 Devin `LOVE` high-outliers vs 3 `SKIP` low-outliers) using `bin/engine judge calibrate`; refuse to activate any judge family that fails to rank all 3 `LOVE` above all 3 `SKIP`. |
| **R7** | **Concurrent writes corrupt `marketing-engine/data/` JSONL** | `marketing-engine` is single-writer JSONL (`data/.writer.lock`), and `studio-bridge` serves async requests + background workers. | **15-min concurrency test (Day 1):** Fire 10 simultaneous write requests at `studio-bridge` targeting `data/_sandbox/` while verifying zero torn rows, zero `_quarantine/` files, and zero writes to live `data/*.jsonl`. |

---

## 7. One Inventive Idea: Thumb-Diff Distillation (Zero-Prompt Taste Learning That Feeds Back Into Filming)

Video editors let you tweak a timeline. Schedulers let you pick a slot. Dashboards show charts after the fact. None of those three tools learns from **what your thumb fixed**—so every new video starts from the same generic AI defaults, and you make the exact same trims every single day.

**Thumb-Diff Distillation** turns your normal touch-up edits into the highest-signal training loop in the entire app, even before a single video ever goes public:

1. **Every edit writes a diff, not just a video.** Because `Editor` (creating `v1`) and Devin's thumb (touching up `v1 -> v2`) both append to the same typed `ops.jsonl` over `timeline-v1`, the Mac automatically computes a structured **Thumb Diff** the moment Devin approves a cut:
   - *Pacing delta:* "Restored 0.6 s pause before punchline; trimmed 0.9 s off opening air."
   - *Take preference:* "Swapped out cleanest-audio take `L4-t2` for candid laugh take `L4-t1`."
   - *Hook rewrite:* "Cut hook from 7 words to 4 words; dropped setup clause."
   - *Caption/recipe override:* "Switched from `daily` to `retake-ladder`; moved day label after hook."
2. **After 3 matching diffs, the editor proposes a permanent habit.** `Analyst` clusters repeating thumb diffs across recent cuts and surfaces a single-tap card: *"In 3 of your last 4 videos, you cut openings under 1.8 s and left a 0.6 s beat before the final line. Lock both into your Editor defaults?"* One tap turns Devin's tacit taste into a bounded `edl.py` override + an active rule in `04-agents/skills/feedback/rules.jsonl`.
3. **Taste flows upstream into tomorrow's Camera & Teleprompter.** Most editing AI stops at the timeline. Here, the distilled habits change *how you film*:
   - If Devin repeatedly shortens written hooks on the timeline, `Director` automatically caps tomorrow's teleprompter Line 1 at 4-5 words.
   - If Devin consistently retakes Line 2 three times before getting a natural read, the teleprompter flags `L2` with a subtle cadence cue ("say it like a friend, 1 breath") and switches on multi-take auto-marking for that beat.
4. **A real, un-fakeable North Star metric for the prototype:** Alongside simulated view lift, the Learn screen tracks **Thumb Edits per Video** and **% of AI v1 Cut Kept Unchanged**. Watching manual touch-ups drop from ~12 edits on Day 1 to ~2 edits on Day 14 is concrete, objective proof—requiring zero live social APIs—that the studio actually gets smarter every time Devin uses it.
