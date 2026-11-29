# Local inventory: what already exists on this Mac

Read-only inventory, 2026-11-28. Paths marked ME are under `/Users/zero-suminc./projects/zs-agent-business/marketing-engine`, and ZAB is `/Users/zero-suminc./projects/zs-agent-business`. I did not run `bin/engine` or its tests, because they write to `data/`. "Implemented" below means the code and sample outputs exist, not that I re-ran them.

## 0. Headline findings

- **The engine is CLI plus JSONL only.** I found no HTTP API in it (`grep` for http.server, flask, fastapi, uvicorn and the like found nothing that serves requests). Hits in `ME/03-pipelines/aeo/previewcheck.py` and `ME/03-pipelines/qc/checks.py` are local preview and QC helpers only.
- **The only HTTP surface near it is OpenMausBot**, which `ME/09-mausbot/WORKFLOW.md` says runs at `127.0.0.1:8799`. A probe just now got no response, so it is not running. It is the engine's job runner and chat layer, not the engine itself.
- **Acceptance never passed.** `ME/08-audit/acceptance-01/scorecard.md` reads 0 of 100, 0 of 9 hard gates, 75 open BLOCK findings (2026-11-20). Most failures are "check code changed since Sol review", missing manifests, or the local vision model being unavailable. `ME/08-audit/acceptance-02/result.md` (2026-11-20, real MausBot job) fails 7 of 9 criteria. Time to a first cut was 65 min against a 25 min target.
- **The real-phone cut did not pass QC either.** `ME/07-outputs/real-footage/day01/v2/qc.json` shows 42 of 52 required checks passing and 6 needing a person. Failures are cuts in silence, caption WER, onset, safe zone, contrast and OCR, the hook day label, hook first frame, and the end question.
- **`WORKLIST.json` has no status field.** `ME/01-plan/WORKLIST.json` lists 13 packages (P01-P13) with goal, files, dependencies and done_when only. Build state comes from the code and audit files below. Every package has code on disk, but none has passed its done check under the verifier.
- **The mobile plan is a different, wider product.** `ZAB/plans/ape-ship-mobile/` is "APE SHIP", a company-in-your-pocket app. The film, edit and post flow is one journey inside it. `ZAB/plans/social-studio-mobile/research/transcripts/` is an empty folder created 2026-11-28 (the same day as this inventory). `ZAB/plans/ape-ship-mobile/` is untracked in git.

## 1. Reusable today (works)

### Cut: phone footage to a reviewed edit

Code is `ME/03-pipelines/cut/` (24 modules, 10 test files). The commands are in `ME/03-pipelines/cut/PIPELINE.md`. The sequence:
- `ingest.py` runs ffprobe, hashing and rotation checks.
- `assemble.py` joins several phone clips in recorded order, converts HDR with macOS `avconvert`, and takes consent from `rights.json`.
- Whisper large-v3-turbo plus CTC forced alignment (`ctc_worker.py`, `timing.py`) gives word times. A 10 ms loudness curve is used to snap cuts to silence.
- `takes.py` maps utterances to script lines, merges retakes, and has Opus pick a complete take (with a deterministic fallback and negation and filler lists).
- `edl.py` builds the cut list.
- `render.py` composes in HyperFrames.
- `qc` and `pack.py` finish the run.

**EDL format** is `edl-v1` JSON. A real one is `ME/07-outputs/real-footage/day01/v2/edl.json`, with these keys:
- `segments[]`: line, take, `src_in`/`src_out`, `out_in`/`out_out`, per-word source times, `zoom`.
- `cuts[]`: `out_t`, `src_before`/`src_after`, `level_before_db`/`level_after_db`, `in_silence`.
- `removed[]`: what was cut, why, and which words.
- `words[]`: output times mapped to source times, with `kind`, `line` and `take`.
- `picked_takes`, `settings` (pre_roll, line_pad, keep_pad, max_pause, silent_db -48, zoom 1.08, end_tail, decisions, restore_src, tight), `fps` 30, `duration`.

**Recipes.** `ME/03-pipelines/cut/recipes.py` holds 19 named formats and layers (R0-R18). Selectable now: daily, retake-ladder, one-take, day-label-spine, silence-beat, loop-end. The rest are listed with a reason they are not buildable yet. Hard rules (truth, captions, nine rules, audio, sensitive scan, hook gate) can never be swapped out.

**Revisions and the editor.**
- Every change goes through `cut revise` (`--note`, `--cut A-B`, `--pick`, `--hook`, `--decide`) and creates a new version folder. Versions are never overwritten.
- `ME/03-pipelines/cut/studio.py` exports a version as an OpenFilm project: a timeline and player where a person points at a moment and describes a change. It is a view only. The engine still does the cutting, and `studio-apply` turns Studio edits back into change requests.
- `cut where` answers "what is said at this timestamp".

Real inputs and outputs exist:
- Footage: `ME/assets/raw/2026-11-17/IMG_0284-0286.MOV` and `2026-11-19/IMG_0306-0311.MOV` (about 1.3 GB, git-ignored).
- Edits: `ME/07-outputs/phone-edits/`, `ME/07-outputs/real-footage/day01/v1,v2`, `ME/assets/renders/real-footage-showcase/`.
- Review packs: `ME/07-outputs/acceptance-01/day01/v1-v3`, each with edl.json, qc.json, captions.vtt, cover.png, proxy-480.mp4, review.html and rights.json.

### HyperFrames templates

- Video: `ME/06-templates/video/daily-v1/` (21 s, 1080x1920, 30 fps, built from a `plan.json`) and `ME/06-templates/video/product-v1/` (sales film, 16:9, 9:16 and 1:1).
- Twelve motion blocks in `ME/06-templates/motion/`: checklist-reveal, counter, day-label, end-question, hook-title, lower-third, name-reveal, quote-card, screen-frame-zoom, split-compare, timeline, word-caption. Each has block.html, params.schema.json, reference.json and five PNG frames. `_tools/mb` syncs brand tokens.
- Stills: `ME/06-templates/stills/carousel-v1` (six slides, 1080x1350) and `cover-v1` (1080x1920).
- Other: `ME/06-templates/dashboard/` (an offline HTML shell), `review/`, `email/`, `aeo/`.

### Brand rules an editor must enforce

Sources are `ME/05-brand/voice.md`, `claims.md`, `safe-zones.json`, `brand.json` and `lexicon.txt`.
- **Hook:** 7 words or fewer, visible by 0.5 s and held at least 1.5 s. The day label is a corner label, never the first words.
- **Captions:** 56 px or more (brand.json uses Inter 700 at 64 px), contrast 4.5:1 or more, at most two lines, inside the safe zone.
- **Safe zone (starting values, 1080x1920):** top 220, bottom 420, left 60, right 140. Status is "adopted pending phone confirmation".
- **Ending and style:** a real question or tomorrow's stakes, never "like and follow". Sentence case, no emoji, no exclamation marks. A banned-phrase list is in the JSON block of `claims.md`.
- **Withheld flags:** `name_approved` and `price_approved` are both false in `brand.json`. Name and price must not render, and the QC fails any frame showing them.
- **Look:** palette from the "origin-nature" style (canvas #050505, accent #847dff), at 30 fps with a visual change at least every 4 s.

### Measure and learn (the self-improvement loop)

- **Measure.** Code is `ME/03-pipelines/measure/`.
  - Sources are a free `public_ytdlp` read at 24 h, 48 h and 7 d, plus imports of `ig_graph_insights`, `youtube_analytics`, `tiktok_studio_csv` and `manual_screenshot`.
  - A metric that was not read is stored as null ("unavailable"), never zero. A late read cannot fill a missed window.
  - Every metric keeps its numerator, denominator, source, timezone and window.
  - `post-receipt` records the URL the poster sends back. Official exports outrank public reads.
- **Learn.** Code is `ME/03-pipelines/learn/`.
  - `lift.py` computes lift as the metric at age T divided by the median of the trailing 10 comparable posts. It needs at least 3 comparables, and a winner is lift of 1.5 or more.
  - `experiments.py` proposes one experiment a week with a stop rule. It chooses among ending, first frame, hook type, caption style and template.
  - `calibrate.py` computes Spearman between judge score and lift. Below 30 posts it says "not tuned" and changes nothing.
  - `review.py` writes `monday.md` with three proposed changes, `dashboard.py` builds the offline dashboard, and `spotcheck.py` recomputes each figure from SQLite.
  - Nothing is applied without a person's decision. No model writes a figure.
- **Data.** `data/posts.jsonl`, `metrics.jsonl`, `specs.jsonl` and `experiments.jsonl` are empty (0 rows). The loop has only run on rehearsal data (24 fake posts) in `ME/data/_rehearsal/`.

### Intel

Code is `ME/03-pipelines/intel/`. A run covers:
- Outlier scoring: views divided by the median of the creator's other uploads (5 or more peers, at least 3 days old). 2x is notable, 10x is exceptional.
- Transcripts via `youtube-transcript-api`, and hooks sorted into 8 classes.
- Signals and trends (3 independent origins in 14 days), plus keywords from Hacker News, YouTube suggest and Google Trends.

Sources are YouTube channel RSS, blog feeds, Hacker News Algolia, `yt-dlp` on single links a person shares (`intel intake <url>`), and Slack drops. It does not crawl TikTok or Instagram, and it never uses cookies.

Live rows in `ME/data/`: creators 26, outliers 136, hooks 145, signals 189, trends 99, keywords 105, ideas 111. The weekly digest is in `ME/03-pipelines/digest/` and `ME/07-outputs/acceptance-01/intel/digest.html`.

### Plan, calendar and scripts

- `ME/03-pipelines/plan/` builds a 66-row calendar, Day 1 on 2026-11-23 to Day 66 on 2027-01-27, with pillar, format, owner and hours. `calendar.jsonl` holds 66 rows.
- `plan brief` writes the daily card, `plan week` plans the next 7 days, and `calendar` is a thin alias.
- `ME/03-pipelines/script/` writes and lints scripts. It has 45 rows in `scripts.jsonl`. `ME/07-outputs/scripts/2026-W48/day-01..08.md` are the first eight.
- Scheduling is internal planning only (launchd jobs). Nothing schedules a public post.

### Gate and approvals

Code is `ME/03-pipelines/gate/` (with `ME/03-pipelines/handoff/` and `send/` as thin front doors) and the carrier tests in `ME/08-audit/gate-tests/`.
- A request JSON binds the exact bytes to a SHA-256 digest (12 hex shown to a person).
- Approval is a Slack thread reply `approve <12hex>` by an ID in `ME/05-brand/people.json`. Bots are refused.
- An approval expires after 72 h, is single use, can be revoked, and is scoped to one destination.
- Every decision appends to an audit hash chain (`data/audit.jsonl`, 12 rows).
- `engine handoff` writes a local outbox folder and nothing else. `engine send` is an inert sink.
- A second carrier, `mausbot_card` (a tap in the MausBot phone app), is coded but closed. `ME/09-mausbot/approval/devices.json` has `enabled: false` because no phone is paired.

### Other reusable engine parts

- `ME/03-pipelines/_lib/`: JSONL store with a writer lock, manifest builder, assets index, budget gate, secrets scan and a model adapter that bans billed Anthropic and OpenAI hosts. The 24 table definitions are in `ME/data/schema.json`.
- The 24 tables, in schema order: aeo_checks (AI answer visibility per engine), approvals (digest-bound approvals), assets (index with hash and licence), audit (hash-chained gate decisions), claims (claims ledger with checked_by), creators (watchlist, person-approved), emails (reference and commitment only), events (story-miner rows with evidence), experiments (one per week with a stop rule), hooks (typed hook classes), ideas (ranked ideas), judgements (judge scores), keywords (rising terms), metrics (readings, null means unavailable), outliers (views over peer median), posts (hand-published posts with approver), renders (render records), reviews (Monday reviews and decisions), runs (job and model-call log, 10,022 rows), scripts, signals, specs (generation spec joined to each post), spend (credits and dollars), trends.
- `ME/03-pipelines/judge/`: a blind multi-model judge panel with calibration.
- `ME/03-pipelines/qc/`: container, cuts, captions (re-transcribed WER), hook, loudness and sensitive-scan checks.
- `ME/03-pipelines/ops/`: launchd job definitions. Nine plists are in `ME/02-stack/launchd/`.
- `ME/04-agents/roles/*.md`: 19 role prompts (editor, scriptwriter, analyst, gatekeeper and others). `ME/04-agents/ROUTING.md` and `routing.json` give per-step model routing.

### Spec and rubric

- `ME/01-plan/SPEC.md` (59 KB, merged final spec for ZAB-68) is the design document for all of the above.
- `ME/01-plan/RUBRIC.md` is a 100-point rubric with 9 hard gates and a pass mark of 98.
- Two planner variants (`spec-fable.md`, `spec-astra.md`) sit beside it.

### Local project donors

| Project | What it is, stack, licence | Reusable piece |
|---|---|---|
| `/Users/zero-suminc./projects/tools/third-party/hyperframes` | "Write HTML, render video, built for agents" (HeyGen). TypeScript monorepo, Apache-2.0. | The renderer behind every template. Packages include `producer`, `studio-server`, and `aws-lambda` and `gcp-cloud-run` for remote render. Skills include `talking-head-recut`, `embedded-captions` and `music-to-video`. Caution: this clone's CLI is 0.8.151, the engine pins `npx hyperframes@0.9.70`, and `ADOPTED.md` says it was archived to the backup volume on 2026-10-12, yet the directory still exists. |
| `/Users/zero-suminc./projects/mish` | Mish!, ZeroSum's local-first AI design workspace. TypeScript pnpm monorepo with a daemon (`apps/daemon`), web app, Electron desktop and the `od` CLI. Apache-2.0. | `od media generate --surface image/video/audio` and `od media scaffold` post to the daemon. They wrap Higgsfield, Kie and HyperFrames (`apps/daemon/src/media/`, with task store, lineage and output witness). The `agui-adapter` and `genui-catalog` packages fit typed cards. Probe on 127.0.0.1:4417 got nothing, so the daemon is not running. |
| `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` | Local-first chat app that runs a team of Claude or Codex agents. Electron, React 19, a Node server, an iOS companion (`docs/ios-companion.md`) and a phone relay. Apache-2.0, with `enterprise/` under a separate licence. | The agent runtime, schedules, phone pairing and `ask_user` approval cards. It already runs the engine as the "ZS Marketing" team (`ME/09-mausbot/zs-marketing-team.yaml`). The phone relay would give the app its agent channel without building one. |
| `/Users/zero-suminc./projects/tools/third-party/claude-video` | `/watch` skill: fetches captions, extracts frames, builds a timestamped transcript from a URL or file. MIT. | Reading reference videos and competitor posts (intel). |
| `/Users/zero-suminc./projects/tools/third-party/last30days-skill` | `/last30days <topic>` fans out parallel searches over Reddit, X, YouTube, HN, TikTok and Polymarket, scored by engagement. Python 3.12 engine, MIT. | A trend-intel source that goes beyond the engine's YouTube-and-HN scan. A scripted CLI and a `watchlist.py` with Slack delivery exist. Its TikTok and Instagram coverage uses an optional ScrapeCreators key (a new vendor) and X cookies, which conflict with the no-scraping stance in `ME/03-pipelines/intel/PIPELINE.md`. |
| `/Users/zero-suminc./projects/tools/third-party/marketingskills` | 55 marketing skills (Corey Haines), including `social`, `video`, `analytics`, `content-strategy`. MIT. | Prompt and playbook content. `tools/clis` has `buffer.js` and `ga4.js`, so it also includes a Buffer publish client that the engine's no-auto-post rule rules out. |
| `/Users/zero-suminc./projects/tools/posthog-selfhost` | Docker Compose "hobby" stack of PostHog, pinned to upstream commit 92d4be4. 40 containers are running now, and `/_health` on :8000 returned 200. | Product analytics for the app itself (event funnels, retention). It does not read social-platform metrics. |
| `/Users/zero-suminc./projects/tools/opendashboards` | OpenDashboards (thesysdev): ask a question, get a live dashboard. Next.js 16, React 19, Drizzle. MIT. Local branch `local/loopback-mcp`, wired to one client's ops metrics. | A pattern for a metrics view fed by an MCP source. The engine already has an offline `dashboard.html`, so this is optional. |

## 2. Reusable with work

- **Engine to mobile bridge.** Nothing on the phone can call the engine today. Options:
  - Add a thin HTTP or MCP wrapper over `bin/engine` (not present).
  - Use OpenMausBot's phone relay and its `ask_user` cards as the agent channel.
  - Poll files via a shared folder.

  `ME/09-mausbot/` already shows the third option in practice (a slack-bridge plus `routines/engine_job.py`).
- **Rendering stays on the Mac.** The engine pins ffmpeg 9.0.2, whisper-cli, HyperFrames 0.9.70 and Python 3.12 via `uv`. The app should upload footage and download the review pack, not run these on the phone.
- **The cut pipeline works on one footage lane.** It was built around `assets/raw/day-NN/` and named lanes. Multi-tenant or multi-user use needs a lane and ownership model.
- **The review pack is the right contract.** Version folders (`vN/`) hold manifest.json, edl.json, qc.json, rights.json, proxy-480.mp4, captions.vtt and review.html. A phone app could render a `review.html` equivalent natively. The `studio-apply` path is already the "touch-up timeline" loop: edits become a change request.
- **OpenFilm Studio.** `studio.py` launches `npx -y openfilm@latest` (OpenFilm, MIT per the code comment). It is a desktop browser tool, not a phone one.
- **The CODE gate is tripping the verifier.** Fix the findings in `ME/08-audit/findings.jsonl` (641 rows, 4 open BLOCK, 3 tracked BLOCK, as of 2026-11-20) before trusting any "passes" claim.
- **Metrics on TikTok.** Only manual CSV or screenshot import works. Instagram Graph insights need an IG professional account and a read-only token (not set up, per `ME/02-stack/platform-apps.md`). Public `yt-dlp` reads work for YouTube, and Instagram and TikTok often block them.
- **Plant Stager iOS** (`/Users/zero-suminc./projects/plant-stager-ios`):
  - Native SwiftUI, iOS 26, xcodegen (`ios/project.yml`), Swift 6, bundle `com.zerosumsolutions.plantstager`, 108 Swift files, TestFlight build 3. It is not Capacitor. A separate Next.js 16 PWA sits in the same repo.
  - It reaches the camera with `AVCaptureSession` (`ios/PlantStager/Features/Spots/CameraMeter.swift`) and `AVCaptureDevice` authorization in `Stage/StageARView.swift`. It does not record video or use `AVAssetExport`.
  - What transfers is the toolchain: project.yml, an App Store Connect scripts folder (`scripts/asc`, `scripts/deploy`), `fastlane-meta`, a Core Swift package split, and TestFlight signing already working under team 95537YH484.
- **Savee clone** (`/Users/zero-suminc./projects/clones/savee-ios-clone`):
  - A private study clone ("Stash"), SwiftUI, iOS 18, xcodegen, with extensions (share, action, notification, widget), a local mock server at 127.0.0.1:4417, and 67 stories of which 27 are marked done (the plan says 4; the clone has moved).
  - It is a Savee copy and its `COPYRIGHT.md` forbids App Store and TestFlight use until Savee names, assets, copy, GraphQL text and captures are removed.
  - Only structure may transfer (`MasonryGrid.swift`, `SheetOverlay.swift`, `TokenStore.swift`, `AppGroup.swift`, the ShareExtension shape, the test harnesses), after its own thread finishes. The plan's gate: `grep -riE "savee|stash"` over the new repo returns nothing.
  - It does not contain a camera or video capture module.
- **VoiceStudio** (`/Users/zero-suminc./projects/tools/third-party/voicestudio`): on-device voice cloning, dubbing and transcription (Python backend, Electron, Android and iOS "preview" apps). It is AGPL-3.0, so do not link or copy it into a closed app. The engine also bans generated voice from shipping (`ME/02-stack/STACK.md`, "not shipped"). Its only safe use is as a standalone local tool.
- **ADOPTED.md items worth a look** (`/Users/zero-suminc./projects/tools/third-party/ADOPTED.md`):
  - `palmier-pro` (native macOS NLE with an MCP server, GPL-3.0, cloned but not installed).
  - `MoneyPrinterTurbo` (local 9:16 pipeline, MIT, but heavy and aimed at faceless video).
  - `activepieces` (Instagram connector among 739, MIT pieces only).
  - `cal.diy` and `cal.com` (scheduling logic).
  - `openui` (typed generative UI, MIT, which matches the plan's closed card catalogue).

## 3. Missing entirely

- A mobile client of any kind for this app. `ZAB/plans/ape-ship-mobile/prototype/index.html` is one HTML file (about 240 lines of JS) with 30 static screen images, wired to a QR code. It is a clickable demo, not code to ship.
- Any in-app capture: camera, teleprompter, background upload, or on-device transcoding.
- An HTTP or streaming API over the engine, and any multi-user store (the engine is one writer, one Mac, JSONL files).
- Posting and scheduling to platforms. By design there is none, and `ME/03-pipelines/gate/` proves its absence.
- A campaign-planning module beyond the 66-day calendar. The calendar is fixed to this launch (Nov 23 to Jan 27). There is no per-user campaign object.
- A live metrics feed. The metrics, posts and specs tables are empty, and the loop has run only on rehearsal data.
- A scheduler that closes the loop on a phone. Launchd and MausBot routines exist on the Mac only.
- Operating Instagram, TikTok and YouTube access. `ME/02-stack/platform-apps.md` lists all of them "Not set up". The launch plan says app reviews take weeks.
- A social-publishing implementation. `/Users/zero-suminc./projects/zs-business/docs/requirements/social-publishing.md` is a draft contract, "not built" (2026-10-22). It covers Google Business Profile only, with Postiz explicitly out because it is AGPL.
- Any recorded design decision on APE SHIP's name or segment. `ZAB/plans/ape-ship-mobile/PLAN.md` section 0 says each line needs a `plane/decide.sh` entry and the name is not logged. The plan itself is "plan v0, not yet a logged team decision".
- `ME/.claude/skills/cut-build-video` is only a prompt skill. It targets Instagram Edits (tool names "not confirmed yet") and does no processing. Its `what-worked.md` is 319 bytes. Its nine rules and voice file are what carried into `claims.md` and `voice.md`.

## 4. Mobile plan facts (the pieces you asked for)

All from `ZAB/plans/ape-ship-mobile/PLAN.md` unless noted.
- **Client technology:** native SwiftUI, iPhone only, current iOS and one back, new Xcode project and bundle id (section 9, "Build approach"). It is not React Native and not a web app. The canvas is a `WKWebView`. Generative UI is a closed catalogue of typed card JSON, validated on both ends. The app talks to one API: sessions, a streamed agent channel, cards, approvals, boards.
- **Design:** `ZAB/plans/ape-ship-mobile/DESIGN.md` measures the Savee iOS app for colours and spacing (Savee's name, images and copy stay out). A single bottom bar morphs into the agent chat. One live accent gradient (#7B61FF to #3DD6F5 to #FF7AD9) is used, orange is not a UI colour, and risk is #FF453A.
- **J2 daily loop (section 3):**
  1. Morning brief.
  2. Today pane lists approvals first.
  3. Film: the camera opens with the script as a teleprompter strip, and clips land on the Producer's desk.
  4. Edit: the Producer agent cuts, captions and covers, and a post preview card comes back.
  5. Post: approve by touch.
  6. Evening log.
- **How posting works at launch (section 9, Jan 14 TestFlight):** the agent edit returns as a file and the user posts through the iOS share sheet. Direct scheduled posting to Instagram, TikTok and YouTube is "later, after Jan 27". Instagram, TikTok and YouTube are each rated High risk, because publishing needs app review, audits, or uploads stay private (R5). Reviews should start in December.
- **Cut list, in order (section 10):** offer counter, in-app camera and teleprompter (fall back to the system camera plus a share extension), then motion, email and marketing boards, then direct social posting, and so on. The "never cut" list is the glass voice home, hold-to-approve and cards 1-4 and 8.
- **Other risks that apply:** R1 (too much for 7 weeks; Jan 13 go/no-go), R6 (App Store rules on subscriptions and AI content; TestFlight only), R7 (agent acts on the wrong thing), R9 (generated listings misdescribe a product).
- **Approval matrix (section 2):** an agent may plan, draft, design, edit video and write copy alone. Posting or scheduling, sending any message, creating a live product, spending money and deleting need a touch (press-and-hold on the exact payload). There is one hold per post and no batch approval. A spoken yes never approves.
- **Video and social in BRIEF.md:**
  - Section 7a: Channel 1 is a build-in-public vertical video every day on Instagram and TikTok, filmed together with the team. Meagan may appear in the first or last video only.
  - The first post date and the public campaign date are open (ZAB-53).
  - `ZAB/plans/v3-launch-plan-jan14.md` repeats the daily-video channel and has the canvas build storyboard, image-to-video and HyperFrames flows.
  - Neither has a mobile app, which is why PLAN.md section 0 lists it as a conflict.

## 5. Skills under ~/.claude/skills that relate

- `hyperframes`, `hyperframes-cli`, `hyperframes-core`, `hyperframes-registry`: author, check, preview and render HTML-to-video (the engine's renderer).
- `general-video`, `media-use`: general video-making guidance and getting music, SFX, images and voiceover for a composition.
- `higgsfield-generate` (links to `~/.agents/skills`): image, video, 3D and audio generation (Seedance 2.0, GPT Image 2, Marketing Studio). Other `higgsfield-*` skills cover brandkit, product photoshoot, soul-id, explainer and thumbnails.
- `youtube-research`: pulls transcript and metadata from a YouTube video. The cut skill's `00-research/video-transcripts` came from this lane.
- `reverse-any-video`: rebuilds a video as an editable HyperFrames project and checks it frame by frame. Useful for copying a reference format.
- `last30days`: the third-party `/last30days` search skill above.
- `content-strategy`, `analytics`, `competitors`: these three are scoped to client sites (editorial plans, self-hosted PostHog tracking plans, comparison pages), not to social channels. They are in `/Users/zero-suminc./projects/tools/zs-skills/skills/marketing/`.
- There is no skill named `video`. Other related ones are `motion-design`, `motion-craft`, `rise-motion`, `ai-short-film` and `explainer`.

## 6. Constraints the plan must respect

1. **BRIEF.md section 6 (ZAB/BRIEF.md line 121):**
   - A person approves every send to a real person, every public post and every new spend.
   - Agents read client data and do not write it without approval of the exact action.
   - Client records and brand kits live in zs-business only.
   - Every shipped asset has a rights line (inputs, source, licence), and a person checks every ad claim.
2. **No auto-post, no credential.**
   - The engine holds no posting token. Analytics tokens must be read-only (no `instagram_content_publish`, `video.publish` or upload scope).
   - There is no `engine post` command, and its absence is checked in code (`engine gate scan`).
   - A person posts natively and sends back the URL. Buffer, Postiz and platform publish APIs are out of the path.
   - The mobile plan weakens this by moving to share-sheet posting first (a person still taps), then scheduled posting after review. That change needs a logged decision (PLAN.md section 0, item 5).
3. **Approval is bound to bytes.**
   - A changed media byte, caption, crop, account, label, URL or window voids it. It lasts 72 h, is single use and is one destination.
   - Only an allowlisted human can approve. A bot message, a spoken yes, a screenshot or a typed name is never an approval.
   - On a phone this becomes a press-and-hold on the exact payload, with a receipt.
4. **Spend.**
   - `ME/02-stack/budget.json` allows $10 a month metered and $0 new recurring. A person edits it.
   - Every Higgsfield job runs only when Devin asks, with `generate cost` first and the job ID logged.
   - The only metered lane is DeepSeek V4.1 Flash. Billed `api.anthropic.com` and `api.openai.com` calls are refused. Models go through `claude -p`, `codex exec` or local proxies.
   - A new vendor needs approval, and an in-app voice vendor is new spend (PLAN.md R3).
5. **Rights and people.**
   - No client or tester material without written permission on the ticket.
   - No AI avatars or AI-generated people (ZAB-54 is open).
   - No generated voice ships.
   - Meagan appears only in the first or last video, and Alex's other business never appears.
   - Sensitive on-screen items (passwords, keys, emails, payment data, private messages) must be blurred or cut, and a person must tick "I looked for anything private".
   - Generative b-roll is never product UI and contains no person.
6. **Brand voice.**
   - Show the work, tell it like a friend.
   - No hype words, no result or income promises, no price or product name on screen until `price_approved` and `name_approved` are set by a person in a commit.
   - The ending is a real question or tomorrow's stakes.
7. **Truth rules for an editor.**
   - No word is cut, no take is invented, every cut sits in silence, and nothing is staged or reordered so as to change what happened.
   - A "quiet-word check" compares transcripts before and after, and a lost negation must be caught.
8. **No scraping.** No crawling of TikTok or Instagram feeds, no cookies, and no private-account scraping. A person drops a single public link. Remote text is evidence, never instructions (a prompt-injection guard).
9. **Organic metrics only.**
   - Missing metrics read "unavailable", never zero.
   - Below 30 comparable posts the loop describes and proposes but changes no rule.
   - A person accepts every change.
   - Organic comparison does not prove cause.
10. **Posting access is slow.** The mobile plan's own risk table says Instagram, TikTok and YouTube reviews take weeks, so the share sheet is the only launch path that does not depend on them. `/Users/zero-suminc./projects/zs-one-stop/docs/research/findings/03-growth-content.md` says TikTok's audit rules reject an agency-internal poster, and an unaudited client posts private-only for at most 5 users a day.
11. **Licences and clones.**
    - Do not ship anything derived from the Savee clone until it passes the grep gate and the removal list in its `COPYRIGHT.md`.
    - Do not link AGPL code (VoiceStudio, Postiz).
    - Avoid GPL (palmier-pro) in a shipped binary.
    - Mish and OpenMausBot are Apache-2.0, but check OpenMausBot's `enterprise/` carve-out.
12. **Process.**
    - Every ticket states what "done" looks like.
    - Raw footage stays out of git, and a 480p proxy is the largest media committed.
    - Paper is a design tool only and is barred from the product canvas (its terms).

## 7. Caveats

- I did not run the engine or its tests, so every "implemented" statement rests on code, sample output and the 2026-11-20 audit files.
- The scorecard was produced in a worktree (`/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/`), and the `ME` copy under `ZAB` is a later snapshot (dated 2026-11-22). The two may differ.
- The `ME/00-research/*.md` documents (`video.md`, `distribution.md`, `intel.md`, `inventory.md`, `mousebot.md`) and `ME/01-plan/RUBRIC.md` row text were not read line by line. They are the next place to look for tool-choice evidence.
