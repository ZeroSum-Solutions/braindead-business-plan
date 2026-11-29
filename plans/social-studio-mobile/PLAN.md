# Social Studio: plan for the mobile prototype

Date: 2026-11-28. Status: plan, nothing built yet. Revision 2, after the review round in section 14.
Folder: `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/`

Read first: `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/SCOPE.md`. It wins over this file. Its rules that matter here:

- This is a prototype for education. It runs on Devin's Mac and his own iPhone. Nothing is posted or distributed.
- Any open-source code, private study clone or reverse-engineering result may be used. `THIRD_PARTY.md` lists what a later product would have to replace.
- Posting is simulated. The plan must name the stand-in data for the learning loop (section 9).
- No new paid vendor without Devin. No billed Anthropic or OpenAI API. Secrets come from ZS Vault only.

Wire formats (upload headers, request bodies, event shapes) are in `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/BUILD-SPEC.md`. This file holds the decisions.

How this plan was made: one context-rich brief (`concepts_brief.md`), two independent council proposals (`council-sol.md` by GPT-6.2 Sol, `council-neon.md` by Gemini 4 Neon), five research files (`research/`), a merge by Claude, then one round of six fresh-context reviewers (Elephant-Goldfish method, files in `review/`). Section 14 records what the review changed.

---

## 1. What we are building

An iPhone app, Social Studio, where Devin runs his whole short-video loop without leaving the app:

1. **See** what is working for other creators.
2. **Plan** a campaign and today's script.
3. **Film** in the app, with the script as a teleprompter.
4. **Edit**: an agent makes the first cut with captions.
5. **Touch up** with a thumb, or by telling the agent.
6. **Schedule and post** to a simulated feed.
7. **Measure** how each video did.
8. **Learn**: the results change the next script and the next cut.

**Done means**, one pass through all eight steps:

1. Devin opens Discover and turns an outlier into a script. The 7-day campaign holds that script.
2. He films it. A captioned first cut plays in under 60 s from the Done tap, upload included, on home Wi-Fi, for a clip of up to 60 s.
3. He fixes the cut with his thumb, schedules it, and it lands in the simulated feed with a scoreboard row.
4. After three videos with the same kind of fix, the next cut shows a learned default with a Revert button.
5. The next 7-day plan shows a hook weight that changed because of a number, with a chip that cites the number.

## 2. The short version

| Topic | Decision |
|---|---|
| Where work runs | Split. The phone films and previews. The Mac transcribes, picks takes, cuts and renders the master. |
| Phone client | Native SwiftUI, iOS 26. |
| Phone to Mac | One new small HTTP service on the Mac, `studio-bridge`, reached over Tailscale Serve. It runs under launchd. |
| Engine | The existing marketing engine, in its own git worktree at a pinned commit. The worktree exists because the cut code needs two small changes, and so that a trend refresh never writes to the live engine (section 5.1). |
| Edit model | `timeline-v1`. Words, takes and pads are the truth. Clips and captions are computed on the Mac. One list of edits is shared by thumb and agent. |
| Agent | One agent the user talks to, **Reel**. Four internal roles do the work and show as status chips. |
| Trends | Free sources only in v1: engine data on disk, `intel run`, and a creator watchlist through `yt-dlp`. |
| Posting | A local publisher and a sandbox feed with a demo clock. No real account. |
| Learning | Real signals first: Devin's own edits, his ratings, and public numbers from reference creators. Simulated numbers carry a SIMULATED badge and change no real rule. |
| Navigation | Four tabs and one bottom bar that turns into the Reel chat, as in APE SHIP's approved design. Film and Touch-up are full-screen. |
| Build order | Phase 0 (checks) and five build phases, about 18.5 working days. Each build phase ends with a demo on the iPhone. |

## 3. What the council decided

Both members read the same brief and answered alone. Where they differed, the pick and the reason are below. Rows marked (R) changed in the review round.

| Question | Sol | Neon | Chosen | Why |
|---|---|---|---|---|
| Where work runs | Split, Mac cuts | Split, Mac cuts | Split | Agreed. |
| Phone client | Native SwiftUI | Native SwiftUI | Native SwiftUI | Agreed. A signing setup that works exists in `/Users/zero-suminc./projects/plant-stager-ios`. |
| Transport | Same Wi-Fi, pinned certificate | Tailscale Serve | Tailscale Serve | The Mac and `iphone193` are both on the tailnet. HTTPS with no certificate work. |
| Edit model (R) | One track, integer frames | Three tracks, 120,000 ticks per second | Ticks; words, takes and pads as the truth | Ticks cost nothing. The review showed that storing clips and word flags side by side lets them disagree, so clips are now computed. |
| Agents | One "Producer" | One chief plus four workers | One visible agent, four internal roles | Devin talks to one agent. The roles are prompts and tool sets in the bridge. |
| Stand-in for metrics (R) | Seeded rehearsal data | Thumb diffs, judges, simulated metrics | Edits and ratings first, public creator numbers second, simulated third | The first two are real. Simulated numbers only test the measure code. |
| Storage (R) | Separate store, engine read-only | Inside the engine's `data/_sandbox/` | Worktree for cut code and trend rows; learned values in the prototype's own store | Learned values never go into tracked engine files. The live engine is never written to. |
| Transcript on the phone | None | iOS `SpeechAnalyzer` draft | None in v1 | The Mac transcribes the real clip in 1.2 s. |
| Agent transport | Bridge | Bridge | Bridge. The OpenMausBot relay is not used | The relay has no video upload or resume. The engine's MausBot team is left alone. |
| Inventive idea | Film the missing shot | Thumb-diff distillation | Both | Thumb-diff is in phase 5. The missing shot is v2. |

## 4. Facts checked for this plan

Each fact was checked with a command on 2026-11-28, on Devin's MacBook Pro. "Engine" means `/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.

| Fact | Result |
|---|---|
| Real phone footage | `assets/raw/2026-11-19/IMG_0306.MOV`: 1080 x 1920, 30 fps, 28.84 s, 65 MB. It is **HDR** (HEVC 10-bit, HLG, bt2020). |
| The engine refuses HDR | `03-pipelines/cut/ingest.py` raises "Film again with HDR off". So the app must record SDR, and the test clip needs an SDR copy first. |
| Transcribe on the Mac | `whisper-cli` with large-v3-turbo on that clip, one whole-file run: 1.2 s. The engine also runs word alignment through `uv` with torch. That step is **not timed yet**. |
| 480p proxy on the Mac | `ffmpeg` with `h264_videotoolbox`: 2.2 s. |
| Full engine cut | From `08-audit/acceptance-02/result.md`: the good v1 run took 34 min 23 s after five failed attempts. The revision took 724 s against a 600 s limit, and its QC failed (42 of 52 checks). The file gives wall times only, so which step is slow is **not known**. |
| Engine time unit | `edl-v1` stores float seconds. |
| Engine layout | Work is keyed by a lane and an integer day (`--lane`, `--day NN`), not by project. Real footage must sit in a lane named `real-footage` or `real-footage-<name>`. |
| Cut settings | In `03-pipelines/cut/edl.py`, `PRE_ROLL = 0.25`, `LINE_PAD = 0.12` and `KEEP_PAD = 0.15` are constants. `build_edl` takes `max_pause`, `zoom_alternate`, `tight_lines`, `picks`, `cut` and `restore` as arguments. A `TIGHT` set (0.15, 0.06, 0.08) can be switched on per line. |
| No-model cut | `bin/engine cut run --no-model` picks takes by score with no Opus call. Real footage in a private lane also forces this (`force_local_only` in `cut/common.py`). |
| Learn and brand files | `03-pipelines/learn/lift.py`, `03-pipelines/learn/experiments.py` and `05-brand/lexicon.txt` exist. Recipes `daily`, `one-take` and `retake-ladder` are in `cut/recipes.py`. Caption phrases are grouped by `phrases()` in `cut/pack.py` (4 words at most). `cut seeded` and `cut recipes` are real subcommands. |
| Engine edit commands | `cut revise` takes `--cut A-B`, `--pick L3=L3-t2`, `--hook`, `--decide` and `--note`. `cut replay` rebuilds a cut from stored inputs with no model call. |
| Script format | The engine wants `script-v1` JSON with keys `schema, day, title, hook, ending, lines`. `ending` names the line used for the end card (70 characters at most). |
| Brand files | `05-brand/brand.json`, `05-brand/fonts/` (four `.woff2` files), `safe-zones.json`. iOS cannot load `.woff2`. |
| Engine roles | `04-agents/roles/` already has `intel-scout.md`, `scriptwriter.md`, `planner.md`, `editor.md` and `analyst.md`. |
| Ratings | `00-research/reference-videos/picks.json` holds 42 LOVE, 23 LIKE and 26 SKIP ratings from Devin, each with measured pacing. |
| Tailscale | Running. `devins-macbook-pro` and `iphone193` are on the tailnet. Two **funnels** (public) already run, on ports 10000 and 8443. Port 8840 is free. |
| ffmpeg | Version 9.1 at `/opt/homebrew/bin/ffmpeg` has no `drawtext`, `subtitles` or `ass` filter. The engine pins 9.0.2. |
| APE SHIP design rule | `plans/ape-ship-mobile/DESIGN.md` line 10, Devin's words: "We dont need two bars one right above the other". Line 255: "There is one bottom bar per screen." |

Not checked, treat as unknown: the time of the alignment step, the time of a master render on its own, per-call prices of Monid and ScrapeCreators. Phase 0 measures the first two.

## 5. Architecture

```
 iPhone (SwiftUI)                         MacBook Pro
 ┌───────────────────────────┐   HTTPS    ┌─────────────────────────────────────┐
 │ Camera + teleprompter     │  Tailscale │ studio-bridge (Python, FastAPI)     │
 │ Touch-up + native preview │ ─────────► │  REST, upload, media, events        │
 │ One bottom bar / Reel     │ ◄───────── │  one media-job queue                │
 │ Today, Discover, Plan,    │   events   ├─────────────────────────────────────┤
 │ Learn                     │            │ Roles: Scout, Director, Editor,     │
 │ Local store: clips,       │            │ Analyst (subscription model CLIs)   │
 │ last timeline, uploads    │            ├─────────────────────────────────────┤
 └───────────────────────────┘            │ Engine worktree (cut code, pinned)  │
                                          │ Its own copy of the intel data      │
                                          ├─────────────────────────────────────┤
                                          │ whisper-cli · ffmpeg · HyperFrames  │
                                          │ yt-dlp                              │
                                          └─────────────────────────────────────┘
```

### 5.1 Where things live

| Thing | Path |
|---|---|
| New repo: app and bridge | `/Users/zero-suminc./projects/social-studio/` with `ios/` and `bridge/` |
| Engine worktree | `/Users/zero-suminc./projects/social-studio-engine/`, a worktree of `/Users/zero-suminc./projects/zs-agent-business` on a local branch `social-studio`, cut from a pinned commit. The two code changes are commits on that branch. The engine sits at `marketing-engine/` inside it. It is outside the new repo, so no checkout is nested in another. |
| Media, state, learned values | `/Users/zero-suminc./Library/Application Support/Social Studio/` (uploads, proxies, masters, `studio.sqlite`, `overrides.json`) |
| Borrowed code list | `/Users/zero-suminc./projects/social-studio/THIRD_PARTY.md` |

**Why a worktree.** Two reasons.

The cut code needs two changes that must not touch the live engine:

1. `build_edl` gets `pre_roll`, `line_pad` and `keep_pad` as arguments (today they are constants).
2. `build_edl` gets a per-line pad override, so a thumb can set the air before and after one line.

And a trend refresh (`bin/engine intel run`) appends rows to `data/*.jsonl`. It runs in the worktree, so those rows land there and not in the live engine.

**Rules for the worktree.**

- The bridge imports the engine's Python functions from it. Each engine call gets the learned values from `overrides.json` as arguments. The loop never writes a learned value into a tracked engine file.
- Before each job the bridge checks a hash of the protected files (`recipes.py` and the truth rules). A changed hash stops the job.
- `/assets` is git-ignored, so the worktree starts without it. The bridge creates a private `assets/` there. Fonts come from the tracked `05-brand/fonts/`.
- Each project is one engine day in lane `real-footage-studio`. The bridge allocates the next unused day and keeps `project_id → (lane, day)` in `studio.sqlite`. A re-take is a new project.
- Discover and Plan read the **worktree's** `data/*.jsonl`. Those rows start as the live engine's rows at the pinned commit, and Refresh adds to them. Rows the live engine gains later do not show until the branch is moved to a newer commit. That is accepted for a prototype.
- `hook_format` labels live in `studio.sqlite`, keyed by the hook's row id. The engine's row format is not changed.
- The live engine is never written to. Phase 0 proves it with a hash of the live tree before and after one draft and one master.

### 5.2 studio-bridge

One Python process under launchd (`com.zs.social-studio-bridge`). It listens on `127.0.0.1:8840`. `tailscale serve --bg --https=8840 http://127.0.0.1:8840` exposes it to the tailnet only.

- **Never a funnel.** Two funnels already run on this Mac. At start the bridge reads `tailscale funnel status` and refuses to serve if port 8840 is in it.
- **Token.** Every request carries a bearer token. `bridge pair` makes it, stores it in ZS Vault, and prints one QR code with the base URL and the token. The phone keeps it in the Keychain. The bridge reads it at start through `zsvault run --env`. There is no rotation screen in v1.
- **Media links** are short-lived signed URLs, because the iOS video player does not send the bearer header.
- **Awake.** The bridge holds `caffeinate -i` while a job runs. Each job writes a heartbeat, so a stopped job shows as "interrupted, resume".

| Endpoint group | Purpose | Phase |
|---|---|---|
| `GET /v1/health` | Reachable, engine commit, free disk, job queue. | 1 |
| `GET /v1/brand` | Brand tokens, safe zones and TTF copies of the fonts. | 1 |
| `GET /v1/scripts/today` | Today's script as `script-v1`. A converted fixture in phase 1; Director writes it from phase 3. | 1 |
| `POST /v1/projects` | Make a project from a script. Returns `project_id`. | 1 |
| `/v1/uploads` | Resumable upload (offset headers, SHA-256 at the end). | 1 |
| `POST /v1/projects/:id/draft`, `GET …/timeline` | Fast path. Returns `timeline-v1`. | 1 |
| `GET /v1/media/:id` | Proxy and master files with HTTP Range. | 1 |
| `GET /v1/events?since=<seq>` | Server-sent events: jobs, agent text, cards. | 1 |
| `POST …/ops`, `…/undo`, `…/redo`, `…/final` | Edits, undo, redo, and the "Looks good" mark. | 2 |
| `POST …/proposals/:id/keep`, `…/drop` | Keep or drop an agent's proposed batch. | 2 |
| `POST …/master` | Slow path. Runs in the job queue. | 2 |
| `POST /v1/reel/messages` | A message to Reel, with the playhead time. | 2 |
| `GET /v1/discover`, `POST /v1/discover/refresh` | Outliers and the Rising list; refresh. | 3 |
| `/v1/campaigns`, `/v1/scripts`, `POST /v1/plan/tomorrow` | Plan and scripts. | 3 |
| `/v1/schedule`, `/v1/approvals`, `/v1/sandbox/advance`, `/v1/feed`, `…/rating` | Simulated posting and ratings. | 4 |
| `/v1/learn/summary`, `/v1/learn/changes/:id/accept`, `…/revert` | The learning loop. | 5 |

**Three locks, each with one job.**

| Lock | Covers | Held for |
|---|---|---|
| The engine's own `data/.writer.lock` | Engine table appends | The engine handles it. |
| A timeline lock per project | One edit append | Milliseconds. |
| One media-job queue for the whole bridge | Draft, master and refresh jobs, one heavy job at a time | The job. |

A master render takes a snapshot of the timeline revision, runs without the timeline lock, writes into its own folder and publishes by an atomic rename. So Touch-up never freezes behind a render.

### 5.3 The two cut paths

| Path | Steps | Time target | What the phone shows |
|---|---|---|---|
| Draft | upload, ingest, transcript, alignment, take choice by score, cut list, caption layout | under 60 s from the Done tap, upload included, home Wi-Fi, clip up to 60 s. The engine steps alone: under 30 s warm. | The cut plays from the clip the phone already holds. A DRAFT chip sits on the player. |
| Master | assemble, HyperFrames captions and motion, loudness to -14 LUFS, QC | Set in phase 0 from a measurement. Pass mark: under 5 minutes. | Queued, rendering (stage and ETA), done, or failed QC with the failed checks listed. |

**The draft path makes no model call.** The bridge calls the engine's functions (`ingest`, the transcript and alignment steps, take choice by score, `build_edl`) with the model switched off. A warm worker keeps the alignment model loaded, so only the first job after a restart pays the cold start.

**One layout, two painters.** The Mac computes the caption phrases, the line breaks and every cut point, and puts them in the timeline. The phone and HyperFrames only draw what they are given. Neither wraps text or picks a cut point. This removes the drift the review found between the two renderers.

**The master is tied to a revision.** Every master records the timeline revision and hash it was built from. The DRAFT chip clears only when the master's revision equals the current one. Otherwise the player says "Master is from an older edit" with one Re-render button.

**Scheduling does not wait for a master.** An approval binds to the master when a current one exists. If none exists, it binds to the draft (timeline revision, source SHA-256 and caption). The feed then plays the draft.

**Fallback, decided by phase 0.** If one master of the test clip cannot be built from the steps below `cut run` in under 5 minutes, v1 uses one renderer: the phone exports the final file (`AVAssetExportSession` with the same caption layout), and the Mac does loudness and QC on it. HyperFrames motion waits for v2.

### 5.4 When the phone cannot reach the Mac

The phone tells three faults apart and names each one:

| What the phone sees | Message |
|---|---|
| No network, or Tailscale is off on the phone | "No connection to your tailnet" |
| Tailscale works, the Mac does not answer | "Your Mac is not answering. It may be asleep." |
| The Mac answers, the bridge does not | "Your Mac is awake, but Studio is not running" |

- Filming works. The clip is saved and the upload is queued.
- Today's script, the calendar and the last feed are read from a local cache.
- Touch-up, a first cut, Reel and a master need the Mac. Cut points depend on audio level data that only the Mac holds, so v1 has no offline editing.

## 6. The edit model

### 6.1 timeline-v1

Time is an integer count of ticks, 120,000 per second (the scheme OpenCut uses). No floats.

```json
{
  "schema": "timeline-v1",
  "project_id": "p_0007",
  "rev": 14,
  "out_fps": 30,
  "sources": [{"id": "s1", "sha256": "…", "duration": 3460800, "fps": 30}],
  "lines": [{"id": "L1", "take": "L1-t2", "lead_pad": 20000, "tail_pad": 16000, "tight": false}],
  "words": [{"id": "w12", "line": "L1", "take": "L1-t2", "text": "I",
             "in": 748000, "out": 760000, "kept": true}],
  "clips": [{"id": "c1", "source": "s1", "in": 728000, "out": 800000, "line": "L1", "out_start": 0}],
  "captions": [{"id": "k1", "start": 20000, "end": 140000, "lines": [["w12", "w13"], ["w14"]]}],
  "overlays": [{"id": "o1", "kind": "hook-title", "text": "I rebuilt my editor in a day", "start": 0, "end": 300000}],
  "captions_on": true,
  "zoom": true,
  "recipe": "daily"
}
```

**What is the truth.** `lines` (the take and the pads for each script line), `words` (with `kept`), the hook text, `captions_on`, `zoom` and `recipe`. Edits change only these.

**What is computed.** `clips`, `captions` and overlay times. The bridge works them out with the engine's `build_edl` after every edit and sends them read only. The engine places each cut in a quiet frame; the phone never does.

**Time rules.**

- Source ticks count from the first video frame of the uploaded file. The phone plays that same file, so both sides share one time base.
- Clip edges sit on source frame boundaries (4,000 ticks at 30 fps). The bridge snaps them.
- `words` and `clips` use source ticks. `captions`, overlays and `out_start` use output ticks.
- Overlay kinds in v1: `hook-title`, `day-label`, `end-question`. These are the engine's own blocks, so the draft and the master show the same cards.

**Words used here.** A *line* is one script line. A *take* is one filmed attempt at a line. A *pad* is the air kept before or after a line. A *recipe* is one of the engine's named edit formats (`daily`, `one-take`, `retake-ladder`). v1 ships one caption style, the engine's phrase cards.

Audio follows the video clips. There is no separate audio track in v1.

### 6.2 One history for thumb and agent

Every change is one row in `ops.jsonl`, appended and never edited. The bridge is the only writer.

| Edit | What it changes | Engine input it becomes |
|---|---|---|
| `cut_word`, `restore_word` | `words[].kept` | `cut`, `restore` (the `revise --cut` path) |
| `swap_take` | `lines[].take` | `picks` (`--pick`) |
| `set_pad` | `lines[].lead_pad` or `tail_pad` | The new per-line pad argument |
| `set_tight` | `lines[].tight` | `tight_lines` |
| `set_text` | The hook text | `--hook` |
| `set_zoom`, `captions_on`, `set_recipe` | The three flags | `zoom_alternate`, a render flag, the recipe |

Every edit therefore has an engine input, and the draft and the master come from the same `build_edl` call. Each row also carries `op_id`, `batch_id`, `actor` (`thumb` or `reel`), `before`, `after`, `reason` and `ts`.

**Rules for more than one writer.**

1. Every edit names the revision it was made on. If the timeline has moved, the bridge answers "stale" with the current timeline, and the phone shows it. Nothing is merged silently.
2. Reel's output is a **proposal**, not an edit. It stays outside the list, shown as a highlighted preview. It becomes edits only when Devin taps Keep. If its targets changed meanwhile, the proposal is marked stale and Devin asks again.
3. Undo means "undo my last batch". It is refused, with a message, if a target has changed since. Redo runs the same check.
4. The engine's word-safe rules stay in force. If an edit would cut inside a word, drop a "not" or leave a silence, the bridge refuses it with the reason, and the word goes back on the phone.
5. A **"Looks good"** button in Touch-up marks the final revision of a cut. The learning loop reads that mark.

### 6.3 What a thumb can do

| Version | Actions |
|---|---|
| v1 | Tap a word to cut or restore it. Drag a line's edge to set its pad, in frame steps. Tighten a line. Swap the take of a line. Edit the hook text. Captions and zoom on or off. Change the recipe. Undo and redo. |
| v2 | Reorder lines. Punch-in zoom at a point. A B-roll track. "Film the missing shot". A caption style picker. |
| Cut | Free multi-track editing, keyframes, colour, transitions. This is not a CapCut clone. |

## 7. Agents

Devin sees one agent, **Reel**. Reel is the producer agent in APE SHIP's approved design, and it takes the slot in the bottom bar that Ham holds there. Devin types or speaks. Reel answers with text and typed cards.

Inside the bridge, Reel hands work to four roles. Each role is a prompt, a tool list and a model lane. Each starts from the engine's own role file in `04-agents/roles/`. They show in the app only as a status chip, for example "Editor: choosing takes".

| Role | Owns | Starts from | Model lane |
|---|---|---|---|
| Scout | Trends, outliers, the Rising list | `intel-scout.md` | Sonnet 5.5; Gemini 3.8 Flash for search |
| Director | Campaign, calendar, today's script, hooks | `planner.md`, `scriptwriter.md` | Opus 5.5 |
| Editor | Turning a spoken note into a proposed batch | `editor.md` | Sonnet 5.5; no model on the draft path |
| Analyst | Edit diffs, the weekly review, proposed changes | `analyst.md` | Sonnet 5.5 |

Models run through the subscription command lines (`claude -p`, `codex exec`, `agy`). Chat history lives in `studio.sqlite` and is replayed on each call. Jev, the typed-decision tool already used on this Mac, classifies the 145 stored hooks by format once in phase 3. Nothing else in v1 calls a judge.

**What Reel does without being asked.** These two chains are what makes the app agent driven and not five manual screens:

1. **After Done:** Reel chains the draft, a caption and a proposed slot into one "Ready to schedule" card on Today.
2. **"Plan tomorrow":** one action on Today runs Scout and then Director on the current data and lands tomorrow's script card.

If the model quota is out, both chains say so on the card, and the draft cut still works because it uses no model.

## 8. Features, by screen

Four tabs: **Today, Discover, Plan, Learn.** One bottom bar per screen. It holds the tabs and turns into the Reel chat, as `/Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/DESIGN.md` defines it. Film and Touch-up are full-screen and have no tab bar. Colours, fonts and card look come from that file, unchanged.

### 8.1 Today

| Version | Feature |
|---|---|
| v1 | Today's script card with its hook and three to five lines. One button: Film. |
| v1 | Work in progress: draft ready, master state, "Ready to schedule", scheduled posts with their status (draft, approved, scheduled, posted, measured). |
| v1 | "Plan tomorrow" action. Mac status, with the three states from section 5.4. |
| v2 | A two-week strip calendar. A streak count. Overnight preparation with a morning approval. |

### 8.2 Discover (see)

| Version | Feature |
|---|---|
| v1 | Outlier list from the engine data (26 creators, 136 outliers, 145 hooks on disk today). Each card: thumbnail, hook text, hook class, hook format, views against the creator's median, and the engine's flag (2x notable, 10x exceptional). |
| v1 | Filter by hook class (the engine's 8 `HOOK_TYPES`) and by hook format (the new 4-value field: problem, list, contrarian, secret reveal). |
| v1 | "Rising" list from the engine's `trends` and `keywords` rows. Refresh runs `bin/engine intel run` and the `yt-dlp` watchlist read, both in the worktree. Each row shows the date it was fetched. |
| v1 | "Turn into today's script" on any outlier. |
| v2 | Share a link into the app (the engine's `intel intake` already files public video links). Per-format baselines, spike or steady chip, comments per view, "travels" badge, SEEN or INFERRED pill, hook bank as structures. |
| Optional, needs spend | Monid or ScrapeCreators for Instagram and TikTok numbers. |

### 8.3 Film

| Version | Feature |
|---|---|
| v1 | Full-screen vertical camera, front or back. Teleprompter near the lens: one script line at a time, tap to move on, with a take counter per line. Audio level meter. |
| v1 | **Capture contract:** one continuous file per project, 1080 x 1920, 30 fps, SDR (HDR video off), HEVC 8-bit or H.264, AAC 48 kHz. The app sets this itself; it does not depend on the phone's camera settings. |
| v1 | Upload starts at the Done tap as one file-backed background transfer. It resumes from the server's offset after the app is suspended or relaunched. Force-quitting from the app switcher stops it; that is how iOS works. One local notification says when the draft is ready. |
| v2 | Voice-paced teleprompter. Framing guide. A cue from Reel for a pickup shot. Take marks used by the cut. |
| Cut | Filters, beauty, multi-camera. |

### 8.4 Touch-up (edit)

Full-screen, opened from a project card.

| Version | Feature |
|---|---|
| v1 | The player fills the screen, with captions at their true size and the safe-zone overlay. One bottom sheet holds one strip: words grouped into line chips. Tap a word to cut it. Long-press a chip to swap the take. Drag a chip's edge to set the pad. |
| v1 | A mic button talks to Reel. Each note carries the playhead time, so "cut this" means the word under the playhead. Reel's answer arrives as a proposal that Devin keeps or drops. |
| v1 | A "…" menu: captions on or off, zoom on or off, recipe, **eyes-closed preview** (audio only) and **sound-off preview** (muted with captions). |
| v1 | "Looks good" marks the cut final. "Render master" starts the slow path. |
| v2 | Caption style picker with the key-word box style. Cover frame picker. Circle a spot and type the fix. |

Check for v1: every control is reachable with the right thumb on Devin's iPhone, and captions are shown at true size while editing.

### 8.5 Plan (plan, schedule, post)

Two parts: Campaigns and Feed. The queue of posts lives on Today.

| Version | Feature |
|---|---|
| v1 | Campaign: a goal, a pillar mix (a pillar is one of the content themes in the engine's calendar) and seven days of script cards made by Director. The engine has 66 calendar rows to start from. Edit or regenerate a day. |
| v1 | **Hook builder:** Devin picks one of the four formats and gets three variants on the script card. A code linter checks each: 7 words or fewer, a number or a named thing, no hype word from `05-brand/lexicon.txt`, and the on-screen text does not repeat the spoken line word for word. Every script is validated as `script-v1` before the phone shows it. |
| v1 | Schedule: pick a slot, edit one caption, hold to approve. The approval is bound by SHA-256 to the video (master or draft, section 5.3) and the caption. Changing one character voids it. |
| v1 | Feed: a vertical swipe player of "posted" videos. Demo clock: +24 h, +48 h, +7 d. After a post lands, Devin rates it **LOVE, LIKE or SKIP**. The cover of each post is the frame where the hook title is fully on screen. No model picks it. |
| v2 | Per-platform captions with limit checks. Drag to reschedule. Best-time hints. The NEW slot in each week. A 3-turn script review loop. |
| Cut | Real posting. Postiz. Comment inbox. |

The approval is a check inside the bridge that reuses the engine gate's digest rule. It does not go through the engine's Slack or MausBot carriers.

### 8.6 Learn (measure, learn)

| Version | Feature |
|---|---|
| v1 | **Scoreboard:** one row per post: format, hook line, hook class, hook format, duration, edits to final, share of the first cut kept, Devin's rating, and the simulated numbers. |
| v1 | Two real charts: edits per minute of video, learned defaults against day-1 defaults (section 9.3). |
| v1 | "What changed" card: the changes the app made on its own (each with Revert and its evidence) and the changes it proposes (each with Accept or Dismiss). |
| v1 | Simulated numbers per post: shares, saves, hold rate, non-follower reach, views. Each carries a SIMULATED badge. |
| v1 | Chips on new scripts and cuts that say which learned value shaped them, with the numbers behind it. |
| v2 | Taste duels, the cold-eye feed, borrowed histories, the predict-then-grade ledger (section 14). One A/B test. Judge panel. |

## 9. The self-improvement loop

Devin asked that the analytics improve the system. With no real posts there are no real audience numbers, so the loop ranks its signals by how real they are and says which change each one may drive.

| Rank | Signal | Real? | Drives |
|---|---|---|---|
| 1 | **Edit diffs.** The difference between the first cut and the revision Devin marked "Looks good". | Real | Cut defaults (tier 1). Proposed writing rules (tier 2). |
| 2 | **Devin's rating** of each post in the Feed: LOVE, LIKE, SKIP. | Real | Hook-class and hook-format weights. Default recipe per pillar. |
| 3 | **Public creator numbers.** Views against the creator's median, per hook class and format, from the engine's intel data. | Real, but other people's | Hook-class and hook-format weights. |
| 4 | **Simulated metrics.** A seeded generator gives each sandbox post numbers at 24 h, 48 h and 7 d. It has one **planted preference** (for example, hooks of 5 words or fewer get 1.5 times the hold rate). | Made up | Nothing real. It tests whether the engine's `lift.py` and `experiments.py` find the planted preference. |
| 5 | **Judge panel** (v2). | Model opinion | Off until a model family passes the test in section 11, risk 6. |

Ranks 2 and 3 are the path from a number to a script. Example: contrarian hooks run at 4 times the creator median in the watchlist, and Devin rated two of his three contrarian posts LOVE. Director's next 7-day plan weights contrarian up, and the script card carries a chip with those two numbers.

### 9.1 Edit-diff distillation

What counts as Devin's edit: every thumb edit, and every Reel proposal he kept. The diff is taken between the first cut and the "Looks good" revision.

| Diff kind | Measure | Sets | Range |
|---|---|---|---|
| Opening air | Final lead pad of line 1 | `pre_roll` | 0.10 to 0.40 s (the hook rule wants the first word by 0.4 s) |
| Join air | Median final pad between lines | `line_pad` | 0.04 to 0.20 s |
| Zoom | Zoom switched off or on | `zoom_alternate` | on or off |

These three are the complete set of automatic cut defaults in v1. The ranges are a new table in the bridge; the engine has none today.

**The rule.**

1. A default moves when the same diff kind appears in three of the last four videos, counting only videos cut **after** the last change to that default.
2. The new value is the **median of Devin's final values** over those videos. It is not a step from the old value, so it cannot ratchet down to the limit.
3. Nothing changes if the move is smaller than one frame (0.033 s).
4. After a Revert, that default is frozen for five videos and its evidence is dropped.
5. Before a change applies, the Analyst checks it on past projects it was not learned from (section 9.3). The card shows the result.

**If per-line pads fail in phase 0.** Risk 4 tests whether a per-line pad can keep the engine's quiet-frame cut placement. If it cannot, `set_pad` is dropped and the edge drag becomes "tighten this line". The loop then learns from those toggles: when Devin tightens line 1 in three of four videos, the opening default moves from the standard value (0.25 s) to the engine's `TIGHT` value (0.15 s). The demo card then reads "0.15 s (was 0.25 s)".

`studio-bridge seed-diffs` writes three finished edit histories, so the demo and a unit test run without filming three videos.

### 9.2 What the loop may change

| Tier | What | Signal | Limit |
|---|---|---|---|
| 1, automatic | The three cut defaults in 9.1 | Edit diffs | The ranges in 9.1. One-tap Revert. |
| 1, automatic | Hook-class and hook-format weights for script drafts | Public creator numbers and Devin's ratings | Between 0.5 and 2.0 times. One-tap Reset. |
| 1, automatic | Default recipe per content pillar | Devin's ratings | Preselected only. He can pick another in one tap. |
| 2, Devin taps | New or retired writing rules, for example "cap the hook at five words" | Edit diffs | Proposed as a card. Append-only, retire in one tap. |
| Never | Truth rules (no invented words, no dropped negation), contrast 4.5:1, safe zones, loudness | None | Fixed in the engine's `recipes.py`. The hash check in 5.1 guards them. |

The engine's "not tuned" rule (`learn/PIPELINE.md`: until 30 posts hold both a judge score and a lift) is about judge calibration and post results. It blocks only rules learned from **post results**. Rules learned from Devin's edits and ratings are allowed from day one, with the tiers above. Scheduled posts keep their approved video; a learned default never re-renders them.

All learned values live in one file, `overrides.json`, in the prototype's store.

### 9.3 The proof that it learned

"Edits per video goes down" is not proof on its own. It also falls when Devin is tired, films shorter scripts or stops fixing things. So the proof uses a fixed baseline:

- The draft cut is deterministic and takes seconds. For every project, the bridge builds it twice: once with the **day-1 defaults** and once with the **learned defaults**.
- For each, it counts how many edits separate that cut from Devin's final revision.
- The Learn chart shows both lines. Learning is real when the learned line sits below the day-1 line on videos the defaults were not learned from.

The same arithmetic runs before a tier-1 change applies: "tested on 5 videos it did not learn from, it makes 4 of your 6 pad edits for you and overshoots once". Until five projects exist, the card says "not enough videos yet" and the count rule in 9.1 decides alone.

## 10. Build phases

Days are rough working days for one builder. Total: about 18.5.

| Phase | Days | Ends with |
|---|---|---|
| 0. Checks before code | 1.5 | Four measured answers |
| 1. Film, cut, watch | 5 | A captioned draft on the iPhone |
| 2. Touch up | 4 | Thumb and voice edits, a master |
| 3. See and plan | 3 | Discover to script to camera |
| 4. Schedule and post | 2 | A post in the feed with a scoreboard row |
| 5. Measure and learn | 3 | A learned default and a number-driven weight |

**Phase 0: checks before code.**
- Create the repo, the worktree and the xcodegen project from `/Users/zero-suminc./projects/plant-stager-ios/ios/project.yml`.
- Make an SDR copy of `IMG_0306.MOV` with the engine's own converter, and film one 60 s SDR clip.
- Make the two engine changes from section 5.1 on the worktree branch.
- Run the tests for risks 1, 2, 4 and 9 in section 11, in the order 4, 1, 9, 2.
- **Done when:** a short script prints the draft time (cold and warm) and the master time for the 60 s clip, a hash of the whole live engine tree (ignored files included) is the same before and after, and the fallback in 5.3 is chosen or ruled out.

**Phase 1: film, cut, watch.**
- Mac: bridge under launchd with health, brand, today's script (fixture), projects, upload, draft, timeline, media and events. Pairing. The warm alignment worker.
- Phone: Today script card, camera with the capture contract and teleprompter, background upload, player that draws the Mac's caption layout, the three offline states.
- Demo: Devin reads three lines to the camera, taps Done, watches the progress, and plays the captioned draft.
- **Done when:** a stopwatch from the Done tap to playback is under 60 s on home Wi-Fi as the median of three runs with a 60 s clip; every caption starts within one frame of its first word; the tests for risks 3, 8 and 10 pass.

**Phase 2: touch up.**
- Mac: edits, proposals, undo and redo, "Looks good", master render tied to a revision, Reel with the Editor role.
- Phone: the Touch-up screen, the bottom bar that turns into Reel, the mic button, the two previews.
- Demo: Devin taps out two filler words, drags the opening tighter, tells Reel "use take 2 for line 3 and make the hook five words", keeps the proposal, undoes it, redoes it, marks the cut final and starts a master.
- **Done when:** after undo, the timeline equals the earlier one byte for byte; the test for risk 5 passes; a master older than the current revision shows as old.

**Phase 3: see and plan.**
- Mac: Scout and Director, Discover data and refresh, the Rising list, `hook_format` on the stored hooks, the hook builder and linter, campaigns, "Plan tomorrow".
- Phone: Discover, Plan campaigns, script cards.
- Demo: Devin opens Discover, filters to one hook format, taps "Turn into today's script", picks one of three hook variants and goes straight into the camera with it loaded.
- **Done when:** every script the phone shows passes `engine cut script` validation; the linter rejects a seeded bad hook; with the model quota forced out, the card says so and yesterday's script still loads.

**Phase 4: schedule and post.**
- Mac: the "Ready to schedule" chain, approvals, the schedule, the sandbox feed, the demo clock, ratings, the scoreboard.
- Phone: the schedule sheet, hold to approve, Feed with rating.
- Demo: after Done, the "Ready to schedule" card appears on its own. Devin edits the caption, holds to approve, changes one character and sees the approval void, approves again, schedules, taps +24 h, watches the video land in the Feed and rates it.
- **Done when:** the approval hash changes when one caption character changes; the scoreboard row holds every field in 8.6.

**Phase 5: measure and learn.**
- Mac: the diff distiller, `seed-diffs`, the day-1 baseline replay, hook weights from public numbers and ratings, the simulated generator with its planted preference, the change log with Revert, the Analyst role.
- Phone: the Learn tab, chips on scripts and cuts.
- Demo: after three videos where Devin tightened the opening, the app shows "Opening air set to 0.17 s (was 0.25 s), the median of your last 3 videos" with Revert. The next draft opens tighter. The next 7-day plan weights one hook format up and cites the two numbers behind it.
- **Done when:** the seeded histories produce exactly that card in a unit test; Revert freezes the default; the engine's lift code finds the planted preference in the simulated data.

**v2, after the loop works:** see the v2 rows in section 8 and the deferred ideas in section 14.

## 11. Risks, and the cheapest test for each

| # | Risk | Test | When |
|---|---|---|---|
| 4 | The engine's cut steps cannot be called apart, or a run changes the live engine. | In the worktree, call ingest, transcript, alignment, take choice and `build_edl` from a short script, with the new pad arguments. Pass: an `edl-v1` comes out, per-line pads are honoured, and a hash of the live engine tree is unchanged. If the steps cannot be called apart, copy the modules into `bridge/` and list them in `THIRD_PARTY.md`. | Phase 0, first |
| 1 | The draft path is slower than the parts suggest. Alignment and its cold start are not timed. | Time the steps on the 60 s SDR clip, cold and warm. Pass: under 30 s warm. If the upload eats the minute in phase 1, send a small audio file first and the video in the background. | Phase 0 |
| 9 | The master is too slow or fails QC. The last full run took 34 minutes and failed QC. | Build one master of the test clip from the steps below `cut run`. Record the time and the QC result. Pass: under 5 minutes. A fail switches v1 to the fallback in 5.3. | Phase 0 |
| 2 | Draft and master drift in time or in caption layout. | Film a clip with claps and a visible flash at planned cut points. Pass: phone draft, proxy and master agree within one frame at every cut and every caption change, and show the same line breaks. | Phase 0 (proxy), phase 1 (phone), phase 2 (master) |
| 3 | Big uploads fail or do not resume. | Start a 250 MB upload on mobile data, lock the phone, then kill the process from Xcode (not the app switcher) and relaunch. Pass: it resumes from the server's offset and the SHA-256 matches. | End of phase 1 |
| 10 | Background behaviour is assumed. | On the iPhone, put the app in the background during an upload and during a draft. Pass: the upload finishes and one local notification arrives. | Phase 1 |
| 8 | The Mac sleeps, or the bridge is down, and the phone waits for nothing. | Each of the three states in 5.4 shows within 3 s. Close the lid during a master: the job shows "interrupted, resume". The result decides whether the app must say "keep your Mac open or on power". | Phase 1 and 2 |
| 5 | Edits break the engine's word-safe rules or undo. | Replay ten mixed sequences of thumb edits and kept proposals, with the engine's `cut seeded` and `cut replay` as the check. Pass: exact undo, no lost negation, and ticks to seconds and back moves no cut. | Phase 2 |
| 7 | Model quota runs out in the middle of a session. | Log usage and Reel's reply time over one full cycle. The status chip shows at once. The draft path stays free of model calls. | Phase 2 |
| 6 | A judge panel rewards cuts Devin dislikes. | Run each judge family on six rated videos from `picks.json`. A family that does not rank all LOVE above all SKIP stays off. | v2 |

## 12. What is borrowed, and what feeds APE SHIP

Keep the list in `/Users/zero-suminc./projects/social-studio/THIRD_PARTY.md` as code comes in. The last column says what a later product would have to do, because the prototype's free licence rule does not carry over.

| Source | What we take | Licence | A product would have to |
|---|---|---|---|
| ZS marketing engine | Cut, intel, plan, script, measure, learn, gate; the role files | Devin's own | Nothing |
| HyperFrames | Master captions and motion | See its repo | Check the licence |
| OpenCut | The tick-based time model (idea, not code) | MIT | Nothing |
| whisper.cpp, ffmpeg, yt-dlp | Transcript, media work, public channel data | MIT, LGPL/GPL, Unlicense | Check ffmpeg build flags; yt-dlp use breaks platform terms |
| plant-stager-ios, Savee iOS clone | Project setup and signing; app shell patterns | Devin's own; private study clone | Replace anything taken from the clone |
| APE SHIP `DESIGN.md` | Tokens, the one bottom bar, typed cards, hold to approve | Devin's own | Nothing |
| marketingskills, treg (`rea-growth`), 100m-leads, last30days | Method and prompts for Scout and Director | MIT and others; treg is Apache-2.0 with a no-hosted-service term | Check each |

**Relation to APE SHIP.** APE SHIP is Devin's planned phone app for his whole agent business. Its video journey (J2) is this same loop, and its cut list dropped the in-app camera. This prototype is where that part gets tested.

| Module | Role |
|---|---|
| Film with teleprompter, Touch-up, `timeline-v1`, the edit list | Feeds APE SHIP J2 if it works here |
| Reel and the bottom bar | Same as APE SHIP |
| `studio-bridge` | Prototype only. APE SHIP talks to the zs-business portal API. |
| Sandbox feed, demo clock, simulated numbers | Prototype only |
| Script card, proposal card, trend card, learned-change card | New card types, proposed for the APE SHIP catalogue. The slot picker, post preview and crew progress cards are reused. |

## 13. What the references add

Neither council member saw this research. This section is a record of decisions. Sections 8 and 10 are the only list of what v1 builds. Sources: `research/01-videos.md` (six videos), `research/02-channels.md` (a separate study of nine channels and 45 videos; it does not change the engine's own data), `research/05-growth-and-hooks.md`.

**In v1** (already placed in sections 5 to 10):

| Idea | Source | Where |
|---|---|---|
| One brand kit, used by every output | Videos 1, 2, 4, 6 | `GET /v1/brand`, phase 1 |
| Edit by plain words with a timestamp | Video 4 | Playhead time on Reel notes, phase 2 |
| Eyes-closed and sound-off preview | Hooks video | Touch-up menu, phase 2 |
| Four hook formats with a builder | Hooks video | Plan, phase 3 |
| `hook_format` next to the engine's 8 `HOOK_TYPES` | Growth research | Discover filter and Learn, phase 3 |
| Checkable packaging rules, and no word-for-word repeat of the spoken hook | Channels, hooks video | The code linter, phase 3 |
| Outlier ratio with the engine's own flags (2x, 10x) | Channels | Discover cards. The study's 3x and 8x came from 45 videos, too few to change a default. |
| Per-post scoreboard | Channels | Learn, phase 4 |
| Metrics that match what platforms reward: shares, saves, hold rate, non-follower reach | Video 1 | The simulated fields, phase 5 |
| Compare the agent with what the person would do | Video 6 | The edit-diff measure, phase 5 |
| Scraped text is data, never an instruction | Video 3 | Rule: Scout returns typed fields only |
| No agent prompt holds a secret | Video 3 | Rule: the token lives in ZS Vault and the Keychain |

**In v2:**

| Idea | Note |
|---|---|
| Key-word box captions | Needs a new HyperFrames block and a QC check. v1 uses the engine's phrase cards. |
| Caption-style and pace toggles; agent-made toggles | "Tighten a line" covers pace in v1. |
| Three-question hook check and a 3-turn review loop, scored by Jev | Returns a probability; code applies the threshold. |
| Per-format baseline, spike or steady chip, comments per view | Discover depth. They do not feed the loop. |
| "Travels" badge | The repo says three or more channels, the video says two. Use three. |
| SEEN or INFERRED pill, hook bank as structures, curiosity-swing question, the NEW weekly slot | |
| A critic that scores the hook and each beat | The judge panel, behind section 11, risk 6. |
| Overnight preparation, cold-open hook reel, B-roll cutaways, voice-memo capture, cover variants | |
| Your own posts: top quarter against bottom half | Needs 20 posts. |
| Competitor teardown (`rea-growth`), cross-platform trend merge (`doomscroll`) | On fixture data. Live data is the spend item in section 15. |

**Cut:** unified inbox, DM triage, cross-posting, agency mode (nothing is posted and no real person is contacted). TubeLab search (paid). `make-ugc` captions (it calls a billed OpenAI API).

## 14. Review round

Six fresh-context reviewers read revision 1 on 2026-11-28: comprehension, implementation readiness, codebase details, design critic, zoom out and inventive catalyst. Their files are in `review/`. I checked the main claims against the engine code before acting; the checked facts are now in section 4. All fixes went in as one pass. There was no second review round, so **the designs marked "new" below have not been reviewed.**

### 14.1 The 16 blocking findings

| # | Reviewer | Finding | Outcome |
|---|---|---|---|
| 1 | Comprehension | "Done" promised a learned rule after one edit; the rule needs three videos. | Fixed. Section 1 is rewritten as one pass through all eight steps. |
| 2 | Comprehension | Section 13 added v1 items that sections 8 and 10 never absorbed; the days did not add up. | Fixed. Sections 8 and 10 are the only v1 list. Section 13 is a record. Phases re-estimated to 18.5 days. |
| 3 | Comprehension | Two stories about writing rules under 30 posts. | Fixed in 9.2: the 30-post rule blocks only rules learned from post results. |
| 4 | Readiness | Phase 1 needed the timeline but the adapter came in phase 2; no project endpoint; no project-to-day mapping. | Fixed in 5.1, 5.2 and phase 1. |
| 5 | Readiness | Upload protocol undefined; chained chunks cannot run in the background; the kill test fails by design. | Fixed in 8.3, risk 3 and `BUILD-SPEC.md`. |
| 6 | Readiness | No script source in phase 1; no capture contract. | Fixed: `GET /v1/scripts/today` from a fixture, and the capture contract in 8.3. Take marks wait for v2. |
| 7 | Readiness | Caption layout undefined; fonts are `.woff2`; overlay kinds and time units missing. | Fixed in 5.3 and 6.1. The Mac owns the layout. |
| 8 | Readiness | Edit endpoint, conflicts, undo and redo undefined; offline word cuts impossible. | Fixed in 6.2 and 5.4. Offline editing is cut from v1. |
| 9 | Readiness | No mapping from edits to engine calls; master not tied to a revision. | Fixed in 6.2 and 5.3. **New design.** |
| 10 | Codebase | The test clip is HDR and the engine refuses HDR. | Verified. Fixed in section 4, 8.3 and phase 0. |
| 11 | Codebase | The engine has no "project". | Verified. Fixed in 5.1. |
| 12 | Codebase | The "safe ranges" do not exist, and the cut defaults are constants. | Verified. Fixed in 5.1 and 9.1: three new `build_edl` arguments and a new range table. **New design.** |
| 13 | Codebase | The worktree path was wrong and it lacks untracked files. | Verified. Fixed in 5.1. |
| 14 | Design critic | Draft and master can drift in time and layout; the test came too late. | Fixed in 5.3 and 6.1; risk 2 now starts in phase 0. |
| 15 | Design critic | One edit list had no rule for two writers; a stale master could look final. | Fixed in 6.2 and 5.3, with the simpler option: reject on any conflict, and agent output as proposals. **New design.** |
| 16 | Zoom out | No analytics number changed anything in v1. | Fixed in section 9: a Drives column, ratings and public numbers set hook weights, and the phase 5 demo shows it. |

### 14.2 Other accepted changes

- **One bottom bar.** Revision 1 put an agent bar above the tab bar. That broke a rule Devin set in APE SHIP's design. Now: four tabs, one bar, Film and Touch-up full-screen, the queue on Today.
- **The agent is named Reel**, APE SHIP's producer, and it acts on its own in two places (section 7).
- **Three named locks** replace the per-project lock, which had the wrong scope.
- **The bridge runs under launchd**, holds the Mac awake during jobs, and the phone names three different faults.
- **The Live Activity is cut from v1.** It needs push notifications the bridge does not have.
- **Scheduling no longer waits for a master.**
- **Learning rule hardened:** median target, one-frame deadband, freeze after Revert, one knob per diff kind, the hook cap moved to "Devin taps".
- **Proof of learning** now uses a fixed day-1 baseline, not a falling edit count.
- **A "Rising" list** gives Discover real trend rows, using `intel run`, which already exists.
- **Scope trimmed.** Per-platform captions, the Discover stat chips, key-word box captions, the toggles, the Jev hook check and the review loop moved to v2. That pays for the baseline replay and the two agent chains.

### 14.3 Where reviewers disagreed

| Question | Views | Pick | Why |
|---|---|---|---|
| How much wire detail belongs in the plan | Readiness wanted full protocols; zoom out wanted them out | Decisions here, wire formats in `BUILD-SPEC.md` | Both get what they asked for. |
| The simulated generator | Catalyst: drop it. Zoom out: make it feed something | Keep it small, with a planted preference | It then tests real code, and the scope asks for a named stand-in. It still changes no real rule. |
| Proof of learning | Blind hold-out, fixed baseline, or replay on old videos | Fixed day-1 baseline, also used as the check before a change | One mechanism does both jobs and needs no secret from Devin. |
| Worktree or import from the live engine | Design critic and Sol: import read-only | Worktree | The cut code needs two changes, and a trend refresh must not write to the live engine. The cost: trend rows start from the pinned commit. |
| How heavy phase 1 is | Zoom out: plain upload and plain captions in phase 1; resume, event replay and the brand kit in phase 2 | Partly taken | The upload test moved to the end of phase 1 and phase 1 grew from 3 to 5 days. Resume and the brand kit stay in phase 1, because the offset protocol is simpler than chunks and the Mac-owned caption layout needs the fonts from day one. |
| A cover for each post | Zoom out: the brief's step 4 includes a cover; revision 1 had none in v1 | A fixed-rule cover in v1 | The frame where the hook title is on screen. The picker and variants stay in v2. |
| One renderer or two | Design critic: let the phone export the master | Two, with the Mac owning layout; one as the fallback | Risk 9 in phase 0 decides with a measurement. |

### 14.4 Ideas from the inventive reviewer

| Idea | Decision |
|---|---|
| Test each learned rule on videos it did not come from | **v1**, the arithmetic form, in 9.3. |
| Taste duels: two cuts, one swipe | v2. Best next step for a faster signal. |
| Cold-eye feed: Devin's own swipe-away times against real shorts | v2. |
| Borrowed histories: test rule-finding on real channels | v2. |
| Predict-then-grade ledger for Reel | v2. |
| Day-0 pace prior from `picks.json` | v2. A few hours of work when wanted. |

### 14.5 Not changed

- The transport, the split of work, the tick time base and the one visible agent stood up to review.
- Licence and App Store notes were out of scope by `SCOPE.md`.

## 15. Only Devin decides

One item, and it is optional: **paid trend data.** Monid, ScrapeCreators or a treg balance would add Instagram and TikTok numbers to Discover and let `rea-growth` run on live data. The plan works without them. Prices seen during research were not verified.

## 16. Sources

- Council: `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/council-sol.md`, `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/council-neon.md`
- Review: the six files in `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/review/`
- Brief, scope and wire formats: `concepts_brief.md`, `SCOPE.md`, `BUILD-SPEC.md` in the same folder
- Research: `research/01-videos.md` to `research/05-growth-and-hooks.md` in the same folder
- Engine: `/Users/zero-suminc./projects/zs-agent-business/marketing-engine` (pipeline notes in `03-pipelines/cut/PIPELINE.md`)
- APE SHIP: `/Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/PLAN.md` and `DESIGN.md`
- Method: `/Users/zero-suminc./projects/tools/third-party/elephant-goldfish-model`
