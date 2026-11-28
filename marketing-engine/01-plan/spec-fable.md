# Marketing Engine spec (Fable 5.2 planner)

- Date: 2026-11-19 (Thursday). Day 1 is Monday 2026-11-23.
- Author: Claude Fable 5.2, planner. Co-planner: GPT-6.2 Astra (`01-plan/spec-astra.md`). The two specs merge into `01-plan/SPEC.md`, `01-plan/RUBRIC.md` and `01-plan/WORKLIST.json`.
- Anchor ticket: ZAB-68 "Set up the marketing workflow".
- Root: `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`. Every path below starts at `$ME` unless it is written in full.
- Inputs read: `$ME/01-plan/brief-fable.md`, all files in `$ME/00-research/` (video, intel, distribution, inventory, mousebot, owner note, four video briefs, test artefacts), `BRIEF.md`, `AGENTS.md`, `market/content-pillars-and-scripts.md`, the `cut-build-video` skill, `sell/offer-brief.md`, `sell/leads-brief.md`, `research/06-aeo-tools`, `research/07-aeo-baseline`, `~/.claude/billing-lanes.md`, and ZAB tickets 3, 4, 6, 17, 39–43, 51, 54, 55, 66, 68, 69, 80–86, 97, 99, 101, 107, 109.

## 0. Decisions this spec makes

Each line is a decision, not a question. Each one is reversible.

1. **A person posts from the native app. The machine holds no posting credential.** Buffer `addToQueue` schedules a post. Cut rule 1 says "never publish, schedule or upload". So Buffer is out of the Day 1 path. Buffer drafts stay a later option (section 3, F-63).
2. **One data store.** JSONL files in `$ME/data/` are the source of truth and live in git. One SQLite index, `$ME/data/engine.sqlite`, is rebuilt from them and is git-ignored. The `loop.sqlite` proposal in `distribution.md` merges into it.
3. **The runtime is what exists today:** Claude Code headless, launchd, the Plane ZAB queue and Slack `#agent-inbox`. No new SaaS. New money is $0.
4. **Captions and motion graphics render in HyperFrames 0.9.70 only.** The local ffmpeg has no `ass`, `subtitles` or `drawtext` filter.
5. **Generative video is b-roll only.** Product UI is built in code or is a real screen recording. No generated person, face or voice ships (rule 7, ZAB-54).
6. **No generated music ships** until a person reads the Higgsfield licence for business use. The default mix is voice plus sound design we make in code, or no music.
7. **Approvals are human-authored and hash-bound.** An approval names the first 12 hex characters of the artefact's SHA-256. A new render makes the approval void.
8. **Weekly intel routines, daily production.** Usage limits are real. The daily cut gets first call on quota.
9. **Full-resolution daily renders stay out of git.** They live in `$ME/assets/renders/`. Git holds the manifest, cut sheet, QC, judge file, cover and a 480p proxy of 4 MB or less. Acceptance examples (section 4.3) are the exception.
10. **OpenMausBot is an optional phone cockpit, piloted the weekend of 2026-11-28/29.** It is not on the Day 1 path.
11. **Kimi K3 has a named role but is inactive** (balance suspended). DeepSeek V4.1 Flash covers it. Nobody recharges Kimi without Devin.
12. **DONE is scored by code plus an independent audit.** The builder does not grade its own work.

---

## 1. The outcome and the bar

### 1.1 Outcome

A three-person team with 70 hours a week runs a daily build-in-public channel, an AEO programme and two email channels at studio quality. The machine does the research, planning, drafting, editing, checking and measuring. People do the things only people can do: live the story, speak on camera, judge taste, approve, post.

In numbers:

| Measure | Target |
|---|---|
| Human time per daily video | 20 minutes or less: about 10 to record, 10 or less to review and post |
| Raw footage dropped to review-ready pack | 25 minutes or less, unattended, for 6 minutes of raw footage |
| Revision from a plain-language note to a new version | 10 minutes or less |
| Monday review meeting prep by people | 0 minutes. The review pack is ready at 07:00 |
| Posts that go out without a recorded human approval | 0, ever |
| New recurring spend | $0 without Devin's yes |
| Days the machine runs | Day 1 (2026-11-23) to Day 66 (2027-01-27), then on |

The business measures stay the ones in `BRIEF.md` §8: paid pilots, accepted work, cash collected, booked calls, AI-answer citations on the 20 target prompts. Asset counts are not a measure. The dashboard shows the business measures first.

### 1.2 What the machine produces

1. A daily vertical video (IG Reels, TikTok; YouTube Shorts from the same file), cut from real phone footage, with burned-in captions and motion graphics.
2. A week of scripts every Monday, each tied to a real event.
3. Product and sales videos built from code, with the real UI recreated and labelled "simplified".
4. Carousels and cover stills.
5. AEO pages and a weekly 20-prompt citation check.
6. Warm email drafts now, cold email drafts when ZAB-51, ZAB-40 and ZAB-41 are done.
7. A weekly research digest.
8. A content calendar from Day 1 to Day 66.
9. An analytics dashboard and a weekly learning review.

### 1.3 The bar

The bar is the top build-in-public founders and the top motion-design studios. "World-class" is defined here as checks, so it can fail.

**Founder-video bar**
- The first frame shows a face or the real object. The on-screen hook has 7 words or fewer and is visible by 0.5 s.
- The first spoken word starts by 0.4 s. No "hey guys". No wind-up.
- Something changes on screen at least every 4 seconds: a cut, a punch-in, a graphic, a screen.
- No dead air longer than 0.6 s. No cut inside a word. No repeated take.
- Captions are word-timed. Median offset is 80 ms or less. They stay in the platform safe zone in every frame.
- The script passes the two-viewer test from the `cut-build-video` skill: the everyday viewer follows it, the developer viewer does not cringe.
- The ending is a real question or tomorrow's stakes. Never "like and follow".
- It is true. Every line traces to an event in the day log (rule 9).

**Motion bar**
- Every motion block starts from a named reference (zs-design, 60fps, a design Devin approved). The reference record is in the block's folder.
- Easing and duration come from the `motion-craft` values. No linear tweens on UI. No effect without a job.
- Each block passes the `rise-motion` five-frame check (0, 25, 50, 75, 100%) and `npx hyperframes check`.
- Type has a minimum of 56 px at 1080 px width. Text contrast is 4.5:1 or more against its plate.
- One type family pair and one colour token set per brand version. Templates read tokens from `$ME/05-brand/brand.json`. A rebrand is one file change and a re-render.

**Truth bar**
- No revenue, ranking or result promise. No "guaranteed to appear in ChatGPT". No price on screen until a person approves it. No product name until ZAB-51 sets it.
- A recreated UI carries the on-screen label "simplified" and has a fidelity file that maps each shown behaviour to a real screenshot.
- Every shipped asset has a rights line: inputs, source, licence.

**The anti-slop test.** Each asset type has three slop controls: outputs made on purpose in the generic AI style (stock hook, vague claim, default template). A blind judge panel must rank the machine's output above every slop control, every time. An asset that cannot beat a slop control does not reach a person.

### 1.4 Where this beats the reference systems

| Reference | What it does | What we do better |
|---|---|---|
| Louise (Grok Bot + Tella) | Weekly routines into Notion, skills for ideas and hooks, phone chat | Same routines, plus a measured loop: every post joins to its generation spec and its retention numbers. Her loop has no analytics step |
| Sizzle (Hyper Agent) | Recreates product UI in code, cuts messy founder footage in chat | Same two paths on our own stack, plus a fidelity file, a truth gate and a blind judge before a person sees it |
| Cody Schneider (Graft) | Prompt JSON joined to ad performance; quality gate "we probably need to build" | The join runs on organic posts in SQLite. The quality gate is built, calibrated against slop controls and tested against real results |
| OpenMausBot | Calendar scheduler, inbox, phone app | We keep our runtime. We test its inbox as a phone approval card only if it passes five safety checks |

---

## 2. The system

### 2.1 Shape

```
CAPTURE ──► INTEL ──► PLAN ──► SCRIPT ──► PRODUCE ──► QC ──► JUDGE ──► APPROVE ──► HAND-OFF ──► MEASURE ──► LEARN
 phones      weekly    Monday   daily      cut/render  code   blind      person      person       24h/48h/7d   Monday
 Slack       routines  week     story      HyperFrames checks panel      (hash)      posts        snapshots    review
 Plane/git                      miner                                                 natively                   │
   ▲                                                                                                             │
   └──────────────── hooks, what-worked rows, experiment results, judge weights ◄────────────────────────────────┘
```

Three rules hold the shape together:
- **Files are the interface.** Each step reads files and writes files. Each run writes one folder with a `manifest.json`. Any step can be rerun alone.
- **Jobs, not personas** (Cody's point). A role is a job with an input, an output and a check. Models are assigned to jobs in one routing file.
- **A person is the only path out.** The machine drafts, renders, checks and queues for review. It cannot post. It cannot send without an approval record.

### 2.2 Runtime

| Part | Choice | Note |
|---|---|---|
| Orchestrator | `$ME/bin/engine` (Python 3.12, run with `uv`) | One CLI. Subcommands in section 2.10 |
| Agent sessions | `claude -p` headless, Claude Max OAuth, proxy `:11455` | Seat rotation by `cswap` is expected. A failed call steps down Opus → Sonnet and retries once |
| Other models | `codex exec … < /dev/null` (Sol, Astra), proxy `:11458` (Gemini in scheduled jobs), `agy -p` (Gemini in attended runs), `grok-subscription -p`, `codex-deepseek exec` and the DeepSeek API, TypeSafe Jev | One adapter: `$ME/03-pipelines/_lib/models.py`. It holds a host allow-list. `api.anthropic.com` and `api.openai.com` are not on it |
| Schedules | launchd, labels `com.zs.zab.engine.*`, plists in `$ME/02-stack/launchd/` | Section 2.7 |
| Queue and tickets | Plane ZAB through `zs-plane` | Every run that makes a reviewable asset has a ticket with a done check |
| Human channel | Slack `#agent-inbox` through `zs-slack inbox` | Review cards, daily brief, link drops |
| Secrets | ZS Vault. `zsvault run --env NAME=<id> -- <cmd>` | No secret in argv, logs, manifests or commits |
| Video | HyperFrames 0.9.70 (`npx hyperframes@0.9.70`), `whisper-cli` large-v3-turbo, ffmpeg 9.0.2, ffprobe | Versions pinned in `$ME/02-stack/versions.lock.json` |
| Generated media | Higgsfield CLI 1.2.2 (subscription credits) first. Kie.ai, then FAL, only as fallbacks from the OK list | `higgsfield generate cost` before every job. Job ID, model and credits go in the manifest and on the ticket |
| Design | zs-design MCP for references, Paper MCP for our own design work, `design-style` for Devin's pages | Paper never goes inside the canvas product |
| Browser | `agent-browser` for anonymous capture and QA. `ego-browser` only where Devin's login is needed | The machine never signs in to a social account to post |

Unattended jobs never drive Antigravity or Cursor. Gemini calls go through `agy -p` (the `:11458` proxy was retired 2026-11-27).

### 2.3 Model routing: every model to its strength

Machine-readable copy: `$ME/04-agents/routing.json`. Human copy: `$ME/04-agents/ROUTING.md`.

| Model | Strength used | Jobs in this machine | Limits |
|---|---|---|---|
| **Claude Fable 5.2** | Deep planning, hard judgement across many constraints | This spec. Arbitration of the merged SPEC. A goal check every two weeks: score the machine against the rubric and the business measures, name the one thing to change. Rescue when Opus has failed twice | At most one run per two weeks plus the three gates. It burns quota |
| **GPT-6.2 Astra** | Independent frontier reasoning from another family | Co-planner. Acceptance auditor at the three gates: reads the evidence files and scores the rubric on its own (criterion I4) | On request only. Three gate runs |
| **Claude Opus 5.5** | Taste, editing judgement, design, long careful drafting | Creative director and editor-in-chief: final script pass, take selection and EDL decisions, shot and b-roll placement, all motion and still design, review page and dashboard design, merge of critiques, weekly learning synthesis | Effort `medium`; `high` for the product video and the learning synthesis |
| **Claude Sonnet 5.5** | Fast, reliable structured work | Story miner, script first drafts, transcript-to-script alignment, cut sheet writing, intel extraction (hook, topic, why), AEO page drafts, email drafts, digest assembly, QC orchestration, engine code builders and Claude-side reviewers | Default for subagents |
| **Claude Haiku 5.5** | Cheap glue | Inbox routing prep, status lines, log triage, CSV parsing, caption text formatting, Slack summaries, link checks | Nothing that needs judgement |
| **GPT-6.1 Sol** | Adversarial review, exactness | Cross-family review of every engine PR. Claim checker on scripts, AEO pages and emails ("find the promise, find the unsourced fact"). Blind judge 1. Mentor critique A | `xhigh`, priority tier, `< /dev/null` |
| **Gemini 4 Carbon** | Third family, long context, multimodal | Blind judge 2 with frame packs (native video input is tested in F-42; if it fails, frames only). Mentor critique B. Whole-corpus reads of outlier transcripts | Text-only through the proxy; images through `agy` in attended runs |
| **Gemini 3.8 Flash** | Search and discovery | Trend digest search, source finding, rising keywords and questions, AEO result reads | Search lane only |
| **Grok** | Live read of X and of culture | Signals from X for the trend digest. "Would this stop a scroll" hook check. Blind judge 3. Fourth reviewer in an escalation audit | `grok-subscription -p` |
| **Grok Bot** (grok.com) | Always-on phone chat | Phone capture hub for people: "save this creator", "save this link" → posts to `#agent-inbox`. It never merges, sends or spends | Existing platform role |
| **DeepSeek V4.1 Flash** | Fast, cheap bulk generation | 50 hook variants per idea, caption and alt-text variants, keyword expansion, JSONL transforms, parallel mechanical code edits with tests behind them | Metered. Never `deepseek-v4-pro`. Never for architecture |
| **Kimi K3** | Long-context bulk summarising | Reserved: second bulk lane for transcript summaries | **Inactive.** Balance suspended. Fallback: DeepSeek V4.1 Flash |
| **TypeSafe Jev** | Typed decisions on text and images | Every gate that is a yes/no or a ranking: idea judge, hype and promise checks, rules 1–9 classification, hook pair ranking, inbox routing, frame checks (caption in safe zone, sensitive data on screen, person in an AI clip, cover title legible), approval-evidence check | Never generation. Gate on yes/no. Rank with pairs. Scores compress at the top |
| **Local models** | Free and private | `whisper-cli` large-v3-turbo for transcripts, `embeddinggemma` through Ollama for retrieval (topic, not style) | — |
| **Higgsfield models** | Generated media on credits we already hold | Seedance 2.0 for b-roll (22.5 credits per 5 s). Kling 3.0 Turbo for cheap drafts (7.5). `gpt_image_2_6` for textures and illustration (0.25). `nano_banana_2_1` for reference edits (1.5). `seed_audio` for sound effects (0.1) once the licence is read | Weekly cap 300 credits. More needs Devin's yes |

Step-down on failure: Fable 5.2 → Opus 5.5 → Sonnet 5.5. DeepSeek fails twice → diagnose → Sol.

### 2.4 Roles

Each role has a prompt file `$ME/04-agents/roles/<role>.md` with a version line. The version is logged in every manifest so results can be traced to a prompt.

| Role | Model | Input | Output | Check |
|---|---|---|---|---|
| Inbox router | Jev, Haiku | Slack `#agent-inbox` drops, `$ME/data/inbox.txt` | Typed rows: creator, source, idea, asset | Jev class with confidence; low confidence goes to a person |
| Intel scout | Sonnet, Flash, Grok | Watchlist, RSS, HN, X, newsletters, `last30days` | `outliers`, `hooks`, `signals`, `trends`, `keywords` rows | Outlier rule; trend rule; link check |
| Story miner | Sonnet | Plane activity, `plane/decide.sh` records, git log, human notes and voice memos | `events` rows with evidence links | Every event has a link or a human note |
| Planner | Opus | Events, ideas, trends, calendar, last review | Week plan, calendar rows | A person accepts the week on Monday |
| Idea judge | Jev, DeepSeek | `ideas` | Gate results, pair ranks | Rerun agreement 85% or more |
| Scriptwriter | Sonnet → Opus | Event, pillar, hooks, voice files | Script in cut sheet format | `engine script lint` |
| Mentor | Sol, Carbon, merged by Opus | Script, voice rules, `what-worked.md`, top outlier transcripts in NotebookLM | `critique.json` | At least one accepted change or a stated reason |
| Editor | Opus (decisions), code (execution) | Raw footage, transcript, script | `takes.json`, `edl.json`, composition | `engine qc` |
| Motion designer | Opus | Template, tokens, references | Motion blocks, compositions | `hyperframes check`, five-frame check |
| Still designer | Opus | Template, tokens, copy | Carousel slides, covers | Jev frame checks |
| Product filmmaker | Opus | Demo URL, product notes, founder VO | Product video, fidelity file | Fidelity check, claims ledger |
| AEO writer | Sonnet, Flash | Baseline gaps, 20 prompts, evidence | Page draft, JSON-LD, evidence file | `engine aeo lint`, Sol claim check |
| Email writer | Sonnet | Offer brief, segment, say/do-not-say list | Drafts with `recipient_ref` only | `engine email lint` |
| QC inspector | Code, Jev | Any render or draft | `qc.json` | All checks pass |
| Judge panel | Sol, Carbon, Grok, fresh Opus, Jev | Blind pack | `judge.json` | Section 4.4 |
| Gatekeeper | Code | Approval records | Allow or refuse | Negative tests |
| Analyst | Sonnet, Haiku, Opus | Metrics, specs | Snapshots, dashboard, weekly review | Figures match SQL |
| Auditor | Astra, Fable | Evidence files | Independent scorecard | Agrees with code within 2 points |

### 2.5 Pipelines

Each pipeline has a folder `$ME/03-pipelines/<name>/` with code and a `PIPELINE.md`. The `PIPELINE.md` holds one table with these exact columns: step, tool, inputs, output, owner, approval. That table is the ZAB-68 done check. The step lists below are the content of those tables.

#### P1 `intel` — weekly, Sunday 18:00

| Step | Tool | Input | Output | Owner | Approval |
|---|---|---|---|---|---|
| Read watchlist | SQLite | `creators` (people pick them; the machine may suggest, a person adds) | Creator list | Meagan, Devin | Person adds each creator |
| Pull posts | YouTube RSS (keyless), `youtube-transcript-api`, IG Graph Business Discovery when the IG professional account exists, human drops for TikTok and private IG | Creator list | Post rows with views and dates | Intel scout | None |
| Score outliers | `outlier_scan.py` rule: views ÷ median of the creator's other uploads, 5 or more comparison posts, skip posts under 3 days old, also views per day | Posts | `outliers` (2× notable, 10× exceptional) | Code | None |
| Extract | Sonnet | Outlier transcript | Hook (first two sentences), topic, format, why it worked | Intel scout | None |
| Harvest hooks | Sonnet, DeepSeek | Transcripts, human-saved links | `hooks` typed: contrarian, question, relatable, stakes, number, past-vs-future, confession, reveal | Intel scout | None |
| Signals → trends | Flash, Grok, HN Algolia, `last30days` | Niche definition in `$ME/04-agents/niche.md` | `signals`; a signal becomes a `trend` at 3 independent sources in 14 days | Intel scout | None |
| Keywords | Flash | 20 AEO prompts, YouTube suggest, HN, Reddit reads | `keywords` with source and date | Intel scout | None |
| Load NotebookLM | `notebooklm` CLI, Second Brain | Top 10 outlier transcripts | Sources added (closes ZAB-4) | Intel scout | None |

No TikTok scraping. No private IG scraping. Those arrive from people.

#### P2 `plan` — Monday 07:00

| Step | Tool | Input | Output | Owner | Approval |
|---|---|---|---|---|---|
| Mine the week's story | Story miner | Last 7 days of events | Ranked story beats per pillar | Sonnet | None |
| Draft the week | Opus | Beats, ideas, trends, calendar, last review, hours (Devin 40, Alex 15, Meagan 15) | Week plan `$ME/07-outputs/calendar/2026-Www-plan.md`, calendar rows | Opus | Team accepts at Monday review |
| Pre-register one experiment | Analyst | Last review | `experiments` row: one variable, a stop rule | Analyst | Person agrees |

#### P3 `script` — daily 06:30 for today, and a full week on Monday

| Step | Tool | Input | Output | Owner | Approval |
|---|---|---|---|---|---|
| Pick the event | Story miner, Jev idea judge | `events`, plan | One event with evidence | Sonnet | None |
| Retrieve hooks | `embeddinggemma`, then model rewrite | Idea | 5 hook candidates with sources | Sonnet | None |
| Generate variants | DeepSeek | Idea, hook types | 50 hooks | DeepSeek | None |
| Gate and rank | Jev yes/no (hype, promise, two-viewer), then pairs; Grok scroll check on the top 5 | 50 hooks | Top 3 | Jev | None |
| Draft | Sonnet, then Opus | Event, pillar, hook, `voice-examples.md`, `what-worked.md` | Script in cut sheet format with a shot list for a phone | Opus | None |
| Critique | Sol and Carbon in parallel, Opus merges | Script | `critique.json`, final script | Opus | None |
| Lint | `engine script lint` | Script | Pass or fail with reasons | Code | None |
| Brief the speaker | `zs-slack inbox` | Script, shot list | Daily brief card at 06:30 | Code | The speaker may change any word. Recording it is the approval |

Lint rules: on-screen hook 7 words or fewer; spoken hook done within 2 s; 55 to 125 words for a 20–45 s video (90 s allowed for the team video, 5–15 s for the human side); ending type is `question` or `stakes`; no begging line; pillar set; evidence reference present; Jev says hype no, promise no, two-viewer yes; rules 2 to 7 pass.

#### P4 `cut` — on footage drop

Trigger: files land in `$ME/assets/raw/day-NN/` (AirDrop or cable to Devin's Mac, per ZAB-97), then `engine cut run --day NN`. A launchd `WatchPaths` job starts it.

| # | Step | Tool | Output |
|---|---|---|---|
| 1 | Ingest | `ffprobe`, SHA-256 | Entries in `$ME/assets/INDEX.json` |
| 2 | Normalise | ffmpeg: constant 30 fps, 1080×1920, SDR. HDR phone footage is tone-mapped if the build has `zscale` or `libplacebo`; `engine doctor` reports which. If neither exists, the shot list tells the speaker to record with HDR off | Mezzanine files in `$ME/assets/raw/day-NN/mezz/` |
| 3 | Transcribe | `whisper-cli` large-v3-turbo, word timestamps (`-ml 1`), prompt seeded from `$ME/05-brand/lexicon.txt` for names | `transcript.words.json` |
| 4 | Fix word ends | ffmpeg `silencedetect` clamps each word end (whisper word ends can hold trailing silence) | `words.clamped.json` |
| 5 | Map takes | Sonnet aligns transcript to script lines and marks retakes | `takes.json` |
| 6 | Pick takes | Opus picks one take per line: complete, fluent, energy, with the last good take as the prior. Reasons are written down | `takes.json` with `picked` and `why` |
| 7 | Tighten | Code: cut dead air above 0.35 s down to 0.15 s margins; cut points sit only in silence; fillers are cut only where both margins hold. `auto-editor` is not used (it cut quiet real words in the test) | `edl.json` |
| 8 | Place visuals | Opus reads the transcript with timings and the day's media library (`$ME/assets/raw/day-NN/library/`: screenshots, screen recordings, links from the inbox) and places inserts, punch-ins (100% ↔ 108% on jump cuts) and motion blocks | `composition.plan.json` |
| 9 | Sensitive scan | Frames at 2 fps from every screen source → Jev image check plus regex on OCR text for keys, tokens, emails, payment data, private messages | `redactions.json` with time ranges and boxes; masks applied in the composition |
| 10 | Compose | HyperFrames from `$ME/06-templates/video/daily-v1/`: video track from the EDL, word captions (2–3 words per chunk, active word highlighted), hook title, day label in the corner, motion blocks, masks | `composition/index.html` |
| 11 | Mix | ffmpeg two-pass `loudnorm` to −14 LUFS, true peak −1 dBTP or lower | Audio track |
| 12 | Render | `npx hyperframes@0.9.70 render` | `final-9x16.mp4` (H.264 high, yuv420p, 30 fps, AAC 48 kHz, 8–12 Mbps), `proxy-480.mp4`, `cover.png` |
| 13 | QC | `engine qc` (list below) | `qc.json` |
| 14 | Judge | Blind panel (section 4.4) | `judge.json` |
| 15 | Pack | Code | Review pack (below) and a Slack review card |
| 16 | Approve | A person | Approval record |
| 17 | Hand off | Code | Post pack on the poster's phone |
| 18 | Record the post | The poster replies with the URL; code checks it resolves | `posts` row with `approved_by` and `approval_ref` |

Revision: a reviewer writes a plain note ("cut the second sentence, the name card is too fast"). `engine cut revise --day NN --note "…"` changes the EDL or the plan and renders `v2`. Versions are never overwritten. A fail at QC or judge loops back to step 6 or 8 once. A second fail goes to a person with the reasons.

**QC checks in `qc.json`:**
- Container: 1080×1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration inside the pillar's range, no watermark.
- Cut: every cut point in silence; no dead air above 0.6 s; `blackdetect` and `freezedetect` empty; no two kept segments with text similarity above 0.8.
- Captions: re-transcribe the final render; word error rate against caption text 2% or less; caption timing offset median 80 ms or less, 95th percentile 200 ms or less; every caption box inside the safe zone in every sampled frame; font 56 px or more; contrast 4.5:1 or more.
- Hook: hook text 7 words or fewer, on screen from 0.5 s or earlier until 1.5 s or later; first spoken word by 0.4 s; day label present.
- Rhythm: a visual change at least every 4 s.
- Audio: −14 ± 1 LUFS integrated; true peak −1 dBTP or lower.
- Rules: Jev and regex checks for rules 2 to 8 on script, captions and frames. Rule 9 is checked by the evidence reference and by the reviewer.
- Sensitive: zero unmasked hits. The reviewer must still tick "I looked for anything private".

Safe zone for 1080×1920, stored in `$ME/05-brand/safe-zones.json`: top 220 px, bottom 420 px, left 60 px, right 140 px. These are starting values. F-17 verifies them against a screenshot of each app's overlay on a real phone.

**Review pack** in `$ME/07-outputs/daily/day-NN/vN/`: `manifest.json`, `cut-sheet.md` (the skill's format), `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (includes "turn on the AI label" when the manifest says `ai_generated: true`), `review.html`. The full file is `$ME/assets/renders/daily/day-NN/vN/final-9x16.mp4`.

#### P5 `product` — product and sales video

Two paths, both from the Sizzle brief, both on our stack.

- **Path A, no speaker.** `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` screenshots read the real product (the ZAB-39 demo first). Opus recreates the UI as HTML with our tokens, hides clutter, and labels it "simplified". Motion blocks carry the idea. Text is kinetic type. Voice is a real founder recording or none.
- **Path B, speaker.** About 5 minutes of messy phone footage goes through P4 steps 1–7. The speaker is the hook and the cut-backs. Recreated UI and motion blocks fill the middle.

Extra steps: a `fidelity.md` that maps every shown behaviour to a real screenshot (Jev compares each pair); a `claims.md` ledger where a person ticks every claim; renders in 9:16, 1:1 and 16:9 from one composition. Name and price are tokens. They render only when `brand.json` has `name_approved: true` or `price_approved: true`, and a person sets those.

#### P6 `stills` — carousels and covers

HTML templates in `$ME/06-templates/stills/`, designed by Opus from a reference (Paper MCP for exploration, export to HTML). Rendered with `hyperframes snapshot` or `agent-browser`. Carousel: 1080×1350, 5 to 8 slides, 30 words or fewer per slide, text 40 px or more. Cover: 1080×1920 with the title inside the centre 1080×1350 zone so the grid crop keeps it. Jev checks clipping and reads the title back from a 180×320 downscale.

#### P7 `aeo` — weekly, Wednesday 07:00

| Step | Tool | Output | Approval |
|---|---|---|---|
| Run the 20 prompts on ChatGPT, Claude, Gemini (local proxies) and Google AI Mode (browser) | `tools/aeo/` from ZAB-109, `run_baseline.py` | `aeo_checks` rows | None |
| Pick gaps | Sonnet against `research/07-aeo-baseline` | Page brief | None |
| Draft the page | Sonnet: question headings, a 40–60-word direct answer under each, an evidence file | `page.md`, `evidence.md` | None |
| Schema | Code: FAQPage, Organization with `@id`, `logo`, `sameAs`, Person | `schema.jsonld` | None |
| Claim check | Sol, Jev | `claims.md` | A person ticks every claim |
| Lint | `engine aeo lint`, `npx aeo.js@latest check` on a local preview | Report | None |
| Publish | A person merges the site PR | Live page | Meagan approves (ZAB-69) |

Site-level fixes ride along once: `llms.txt`, RSS, `lastmod`, entity disambiguation. Perplexity is not run. It needs paid access.

#### P8 `email`

- **Warm** (now): drafts per segment from the offer brief and the say/do-not-say list. Per-recipient lines are written at send time from zs-business records. The repo holds `recipient_ref` only. No address, no name of a private person.
- **Cold** (drafts now, sends blocked): two segments, a three-step sequence each. Every draft carries `blocked_until: ["ZAB-51","ZAB-40","ZAB-41"]`. `engine send` refuses while any is open.
- **Lint:** warm 150 words or fewer, cold 120 or fewer; plain text; one ask; one link at most; from a named person; opt-out line; postal address on cold; first line built from public evidence with a source URL; no fake familiarity; no promise; no price unless approved.
- **Send:** one function, `engine send`. Dry run is the default. A real send needs an approval record that lists the hash of each exact message (body + `recipient_ref` + send time). No wildcard approval. The key comes from `zsvault run`. A preflight checks SPF, DKIM and DMARC with `dig`, and the one-click unsubscribe header.
- The lead magnet ("Does AI recommend you?") is drafted as an asset. It ships only if the team agrees it.

#### P9 `digest` — Friday 15:00

One page, `$ME/07-outputs/digest/2026-Www/digest.md` and `.html`: top 5 outliers with hook and why; 5 signals and any new trend; 5 rising keywords; 3 AEO changes; 10 ranked ideas for next week. Every item has a source URL. Links are checked. It posts to `#agent-inbox`.

#### P10 `measure` — daily 21:00

Snapshots at 24 h, 48 h and 7 d per post. Sources in order: IG Graph insights with a read-only token (`views`, `reach`, `saved`, `shares`, `ig_reels_avg_watch_time`, `reels_skip_rate`); YouTube Analytics API; TikTok by the Monday TikTok Studio CSV export, or by insight screenshots a person drops in Slack, read by a vision model and confirmed by Jev. Each snapshot records its source. Links carry UTM tags.

#### P11 `learn` — Monday 07:00

Section 2.9.

### 2.6 Data model

Source of truth: JSONL in `$ME/data/`, one file per table, append-only, in git. Index: `$ME/data/engine.sqlite` with FTS, built by `engine db rebuild`, git-ignored. Every row has `id`, `created_at`, `source_url`, `rights_note`. The DDL in `00-research/intel.md` §4 is the base. Additions and merges:

| Table | Key columns | Notes |
|---|---|---|
| `creators` | handle, platform, niche, `picked_by` | `picked_by` is a person |
| `outliers` | creator_id, post_url, views, median, score, views_per_day, hook, topic, format, why, transcript_ref | |
| `hooks` | text, type, source_url, niche, weight | Weight changes only through the learning review |
| `signals`, `trends` | story, sources[], first_seen, promoted_at | |
| `keywords` | phrase, kind (question, term), source, aeo_prompt_id | |
| `events` | date, what, who, evidence[] (Plane, commit, decision, note), pillar_fit | The day log. Rule 9 rests on it |
| `ideas` | event_id, pillar, angle, gates{}, rank | |
| `scripts` | idea_id, day, pillar, hook_text, hook_type, speaker, text, words, lint{}, critique_ref, version | |
| `specs` | script_id, template_id, blocks[], caption_style, length_s, first_frame, prompt_versions{}, models{}, `higgsfield_job_ids[]`, credits | The generation spec. Cody's "prompt JSON" |
| `assets` | path, sha256, kind, source, licence, ai_generated, job_id | Mirrors `$ME/assets/INDEX.json` |
| `renders` | spec_id, version, path, sha256, qc_pass, judge_median, revision_note | |
| `judgements` | render_id or draft_id, judge, blind, scores{}, pairs[], calibration_pass | |
| `approvals` | artefact_sha256, artefact_path, gate, approver, approver_id, channel_ref, verdict, would_post_score, notes, at | Human-authored. Section 2.8 |
| `posts` | render_id, platform, url, posted_by, posted_at, `approved_by`, `approval_ref`, utm | `approved_by` and `approval_ref` are required |
| `metrics` | post_id, captured_at, hours_since, views, reach, hold_3s, avg_watch_s, completion_pct, sends, saves, follows, comments, link_clicks, source | |
| `experiments` | week, variable, arms, stop_rule, result | One per week |
| `reviews` | week, post_id, lift, verdict, note, next_action, decided_by | |
| `aeo_checks` | prompt_id, engine, checked_at, cited_us, cited_urls[], position | |
| `emails` | campaign, segment, step, body, `recipient_ref`, lint{}, blocked_until[], send_hash | No address in the repo |
| `claims` | asset, claim, evidence, checked_by, at | A person checks every one |
| `spend` | date, lane (higgsfield, deepseek, jev, …), units, cost, job_id | |
| `runs` | job (launchd label), pipeline, started, ended, exit, manifest | SLA numbers come from here |
| `audit` | actor, action, object, prev_hash, hash | Append-only hash chain |

`manifest.json`, one per run folder:

```json
{
  "run_id": "cut-day-01-v1-20261122T1410",
  "pipeline": "cut",
  "inputs": [{"path": "assets/raw/day-01/IMG_0412.MOV", "sha256": "…"}],
  "models": {"takes": "claude-sonnet-5-5", "edit": "claude-opus-5-5", "gates": "jev-latest"},
  "prompt_versions": {"editor": "1.2.0"},
  "tools": {"hyperframes": "0.9.70", "whisper": "large-v3-turbo", "ffmpeg": "9.0.2"},
  "higgsfield": [{"job_id": "…", "model": "seedance_2_0", "credits": 22.5, "prompt": "…"}],
  "ai_generated": false,
  "outputs": [{"path": "…/final-9x16.mp4", "sha256": "…"}],
  "rights": {"inputs": "own phone footage, own screen recordings", "source": "ZS team", "licence": "owned; on-camera consent on file for <person_id>"},
  "qc": "qc.json", "judge": "judge.json", "approval_ref": null
}
```

Client records, brand kits and contact details stay in zs-business. This repo holds references to them, never copies.

### 2.7 Schedules

Local time on Devin's Mac. Plists in `$ME/02-stack/launchd/`.

| Label | When | Does |
|---|---|---|
| `com.zs.zab.engine.brief` | Daily 06:30 | P3 for today; daily brief card to `#agent-inbox` |
| `com.zs.zab.engine.cut` | On file drop in `$ME/assets/raw/` | P4 |
| `com.zs.zab.engine.inbox` | Every 30 min, 07:00–22:00 | Route inbox drops; read approvals |
| `com.zs.zab.engine.measure` | Daily 21:00 | P10 |
| `com.zs.zab.engine.intel` | Sunday 18:00 | P1 |
| `com.zs.zab.engine.week` | Monday 07:00 | P11 then P2; a week of scripts |
| `com.zs.zab.engine.aeo` | Wednesday 07:00 | P7 check |
| `com.zs.zab.engine.digest` | Friday 15:00 | P9 |
| `com.zs.zab.engine.verify` | Daily 23:00 | `engine verify --all`; a drop in score posts to `#agent-alerts` |
| Fable goal check | Every second Monday, attended | Fable 5.2 scores the machine against the rubric and `BRIEF.md` §8 |

Every job writes a `runs` row. A failed job posts one line to `#agent-alerts` with the log path. Jobs are idempotent. A job that finds its output already there exits 0.

### 2.8 Approval gates

| Gate | Covers | Who approves | Proof |
|---|---|---|---|
| **POST** | Every public post: video, carousel, AEO page, any LinkedIn or X post | Devin, Alex or Meagan (roles settle in ZAB-101); AEO: Meagan | `approvals` row bound to the file hash |
| **SEND** | Every email to a real person | The approver named in ZAB-55; Devin until it settles | `approvals` row listing each send hash |
| **SPEND** | Any paid plan; any vendor not on the OK list; metered spend above the monthly cap in `$ME/02-stack/budget.json` (start: $10); Higgsfield above 300 credits a week | Devin only | `approvals` row, gate `spend` |
| **CLAIM** | Every claim in a sales video, AEO page, email or carousel | A person | `claims` rows with `checked_by` |
| **RIGHTS** | Client or tester material; any person on camera | Written permission on file | `rights.json` names the permission record |
| **NAME / PRICE** | Product name and prices on screen | People, through ZAB-51 and a price decision | Flags in `$ME/05-brand/brand.json`, changed only in a commit that cites the decision |
| **CODE** | Any change to gate code, QC checks or rubric checks | Sol review, then merge | PR review record |

How the gates hold. This is defence in depth, and each layer has a negative test in `$ME/08-audit/gate-tests/`.

1. **No credential, no path.** The machine has no social posting token. Analytics tokens are read-only (no `instagram_content_publish`, no `video.publish`, no upload scope). Engine code contains no publish call.
2. **Human identity.** An approval is a message written by a person: a reply in the review card's thread in `#agent-inbox` ("approve 3fa9c1d2e4b7"), mirrored to the Plane ticket. The engine reads the author's user ID and checks it against `$ME/05-brand/people.json`. A message from the bot ID is refused. F-08 verifies that the bot can read thread replies. If it cannot, the fallback is a person's comment on the Plane ticket, and that route holds only if the agents' Plane token belongs to a bot user that is not Devin, Alex or Meagan.
3. **Hash binding.** The approval names 12 hex characters of the artefact's SHA-256. The gate recomputes the hash at hand-off or send time. A different hash means no approval.
4. **One door.** `engine handoff` and `engine send` are the only ways out. Both call the same gate function. Both default to dry run.
5. **Audit chain.** Every gate decision appends to `audit` with a hash of the previous row.

The review card in Slack holds the proxy video (or a link that plays on a phone), the hook, the QC line, the judge line, any sensitive-scan notes and the 12-character hash. Approval is one reply.

**Hand-off.** After approval, the post pack goes to the poster's phone: the full MP4, the caption text, the cover and the checklist. Transport is the Slack thread file if the bot can upload files, otherwise a private shared Drive folder, otherwise AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL.

### 2.9 Learning loop

The loop has four parts. Each one changes something concrete.

1. **Join.** Every post joins to its spec: hook type, pillar, speaker, template, blocks used, caption style, length, first-frame type, posting time, prompt versions. Orphan posts are a verify failure.
2. **Normalise.** Raw views mislead on a new account. The review uses lift: the post's metric at age T ÷ the median of the trailing 10 posts at the same age. Winner: lift 1.5 or more on 3-second hold or average watch. Loser: 0.6 or less. Sends, saves and follows are read next to it.
3. **Decide, weekly.** Monday 07:00 the Analyst writes `$ME/07-outputs/learning/2026-Www/review.md`: winners and losers with the spec fields they share, the experiment result, three proposed changes (a hook weight, a template default, a rule in `what-worked.md`), and next week's single experiment. A person accepts or rejects each change. Accepted changes land as commits: rows in `.claude/skills/cut-build-video/what-worked.md`, weights in `hooks`, a version bump in a role prompt.
4. **Calibrate the judges.** After 30 posts, the Analyst computes the Spearman correlation between each judge's score and real lift. Judges are re-weighted. A judge below 0.1 is dropped from the panel. Before 30 posts the report says "not tuned" and nothing changes. This is the link the reference systems lack: the quality gate is tested against reality.

Guard rails: one variable per experiment; no rule change on fewer than 30 posts, only notes; the AEO check and the email reply rate join the same review; Fable 5.2 reads four reviews every second Monday and names one change to the machine itself.

### 2.10 CLI surface

```
engine doctor [--json]                 engine cut run --day N | revise --day N --note "…" | replay --day N
engine ingest <files> --day N          engine qc <run-folder>
engine db rebuild | check              engine judge <run-folder> [--calibrate]
engine intel run [--only outliers|hooks|trends|keywords]
engine inbox route                     engine review card <run-folder>
engine events mine --since 7d          engine approve read            (reads human approvals; never writes one)
engine plan week                       engine handoff <run-folder>    (gate: POST)
engine script day N | week | lint      engine send --draft <id>       (gate: SEND; dry run by default)
engine hooks suggest --idea <id> -k 5  engine measure snapshot | import-csv <file>
engine product build <slug>            engine learn review
engine stills build <slug>             engine dashboard build
engine aeo check | draft <slug> | lint engine digest build
engine email draft | lint | preflight  engine verify <ID> | --all
engine gate test [--all]               engine pipelines lint
```

There is no `engine post` and no `engine approve write`. That absence is checked.

### 2.11 Folder map

```
$ME/bin/engine
$ME/02-stack/      STACK.md, versions.lock.json, budget.json, platform-apps.md, launchd/
$ME/03-pipelines/  _lib/, intel/, plan/, script/, cut/, product/, stills/, aeo/, email/, digest/, measure/, learn/, judge/, gate/
$ME/04-agents/     routing.json, ROUTING.md, niche.md, roles/, judges/ (rubrics, anchors index, slop controls)
$ME/05-brand/      brand.json, voice.md, claims.md, lexicon.txt, people.json, safe-zones.json, references/
$ME/06-templates/  video/daily-v1/, video/product-v1/, motion/<block>/, stills/carousel-v1/, stills/cover-v1/, email/, aeo/, review/, dashboard/
$ME/07-outputs/    _examples/, daily/day-NN/vN/, scripts/2026-Www/, product/, stills/, aeo/, email/, digest/, calendar/, dashboard/, learning/
$ME/08-audit/      checks/, verify/YYYY-MM-DD/, gate-tests/, judge-runs/, acceptance/
$ME/data/          *.jsonl, engine.sqlite (ignored), inbox.txt
$ME/assets/        raw/, generated/, renders/, stills/, audio/, INDEX.json
```

`$ME/.gitignore` gains `data/engine.sqlite`. `$ME/05-brand/references/` holds URLs and our notes, never third-party media.

Motion block library v1 in `$ME/06-templates/motion/`, twelve blocks, each with `block.html`, `params.schema.json`, `reference.json` and five-frame PNGs: `hook-title`, `day-label`, `word-caption`, `lower-third`, `counter`, `checklist-reveal`, `quote-card`, `name-reveal` (Day 1: fifteen names, one pick), `screen-frame-zoom`, `split-compare`, `timeline`, `end-question`.

---

## 3. Feature list with priority

Priorities are dates. **P0** = ready by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run). **P1** = Monday 2026-11-30 (Gate B, Day 8). **P2** = Sunday 2026-12-13 (Gate C, full DONE). **P3** = by soft launch, Thursday 2027-01-14.

### P0 — Day 1 can run

| ID | Feature | Done when |
|---|---|---|
| F-01 | `engine doctor` and pinned versions | Reports tools, filters (`zscale`, `ebur128`, `loudnorm`), proxies, Higgsfield auth, Slack, Plane; exit 0 |
| F-02 | Data files, `db rebuild`, `db check` | Counts match; required columns present |
| F-03 | Ingest and normalise | Phone footage becomes constant 30 fps 1080×1920 SDR mezzanine; INDEX updated |
| F-04 | Transcribe, clamp, take map, take pick | `takes.json` for a 3-minute messy recording matches a human pick on 90% of lines |
| F-05 | EDL tighten | No cut inside a word on the test set |
| F-06 | `daily-v1` template with 6 blocks: `hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question` | `hyperframes check` clean; five-frame checks pass; reference records present |
| F-07 | `engine qc` core | All QC checks in 2.5 run and write `qc.json` |
| F-08 | Review card and human approval read | A human reply approves; a bot reply is refused; a stale hash is refused |
| F-09 | Hand-off to a phone | The poster has MP4, caption, cover and checklist on a phone after one approval |
| F-10 | Sensitive scan with masks | Planted key, email and token are all found and masked |
| F-11 | Scripts for Days 1–7 pass lint | Seven files, lint clean, from `market/content-pillars-and-scripts.md` plus real events |
| F-12 | Calendar seed | 66 rows; Days 1–14 linked to scripts |
| F-13 | Rules 1–9 lint | Runs on scripts, captions and frames |
| F-14 | Gate negative tests 1–4 | Pass |
| F-15 | Judge panel lite | Sol and Carbon score the Day 1 rehearsal against slop controls |
| F-16 | Day 1 rehearsal | A full run on test footage by a team member, approved, handed off, not posted |
| F-17 | Safe-zone check on a real phone | Overlay screenshots from IG and TikTok confirm or correct `safe-zones.json` |

### P1 — Day 8

| ID | Feature |
|---|---|
| F-20 | Intel routines: outliers, hooks, signals and trends, keywords, NotebookLM load (closes ZAB-4) |
| F-21 | Inbox router with Jev; Grok Bot phone capture into `#agent-inbox` |
| F-22 | Story miner over Plane, decisions, git and notes |
| F-23 | Idea judge, hook generator (DeepSeek ×50), pair ranking |
| F-24 | Mentor critique (Sol + Carbon → Opus) |
| F-25 | Remaining six motion blocks |
| F-26 | Carousel and cover templates |
| F-27 | `measure`: IG insights read-only, YouTube Analytics, TikTok CSV and screenshot import |
| F-28 | Full judge panel with calibration set (anchors and slop controls) for video and scripts |
| F-29 | All launchd jobs loaded; `runs` table live |
| F-30 | First Monday review (2026-11-30) from real Day 1–7 data |
| F-31 | Platform app applications filed or declined on record (TikTok, Meta, YouTube) in `$ME/02-stack/platform-apps.md` |
| F-32 | All eleven `PIPELINE.md` tables; `engine pipelines lint` (ZAB-68 done check) |

### P2 — full DONE

| ID | Feature |
|---|---|
| F-40 | Product video path A on the ZAB-39 demo, with fidelity file and claims ledger |
| F-41 | Product video path B from 5 minutes of founder footage |
| F-42 | Gemini native video judging test; frames fallback stays if it fails |
| F-43 | AEO page pipeline, lint, weekly tracker on `tools/aeo/` |
| F-44 | Warm email drafts, lint, preflight, `engine send` with gate; one approved internal send |
| F-45 | Cold email drafts, blocked state |
| F-46 | Research digest |
| F-47 | Dashboard page |
| F-48 | Learning review with lift, experiments and judge calibration report |
| F-49 | Higgsfield b-roll lane with ledger, caps, people check and AI-label checklist item |
| F-50 | `engine verify --all`, Astra audit, scorecard |
| F-51 | Port the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts, with licence notes |
| F-52 | 16:9 and 1:1 re-renders from one composition |

### P3 — by soft launch

| ID | Feature |
|---|---|
| F-60 | OpenMausBot pilot (weekend 2026-11-28/29) from the existing clone at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot`: five checks from `00-research/mousebot.md`; decision by 2026-12-14 |
| F-61 | "Edit like this" style profiles from reference videos with `reverse-any-video` (study only, private) |
| F-62 | Cold sends go live after ZAB-51, 40, 41 and warm-up |
| F-63 | Buffer drafts as a hand-off option, only if a live test proves a draft cannot publish without a person, and a person changes rule 1 on record |
| F-64 | Self-hosted Postiz evaluation |
| F-65 | Public launch pack for 2027-01-27 (ZAB-43): staged, approved, with the 20-prompt tracker running |
| F-66 | Instagram Edits MCP on Alex's Mac as a second finishing path (ZAB-99, ZAB-107), if Alex wants it |

---

## 4. DONE

### 4.1 How scoring works

- The rubric has 100 points. **The machine passes at 98 or more, with every hard gate green.**
- Each criterion is all or nothing. Its points count only when its proof passes.
- Checks are code in `$ME/08-audit/checks/<ID>.py`. `engine verify <ID>` runs one and writes `$ME/08-audit/verify/<date>/<ID>.json` with `id`, `pass`, `command`, `evidence_paths`, `output_tail`. `engine verify --all` writes `scorecard.json` and `scorecard.md` in the same folder.
- The builder cannot change a check without a Sol review (gate CODE). A changed check with no review record scores 0.
- An independent audit confirms the score: GPT-6.2 Astra reads the evidence files, not the scorecard, and scores the rubric itself (I4).
- Criteria marked **[LIVE]** need real posts. Fixtures do not pass them.
- Three gates: **Gate A** (2026-11-22): hard gates plus all of section D. **Gate B** (2026-11-30): A, B, C, D and G1–G3. **Gate C** (2026-12-13): 98 of 100. The score is recomputed nightly and must hold at 98 on 2027-01-14.

Shell setup for the proofs:

```bash
ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine
X=$ME/07-outputs/_examples
DB=$ME/data/engine.sqlite
E=$ME/bin/engine
```

### 4.2 Hard gates

Any red gate means not DONE, whatever the points.

| ID | Gate | Proof |
|---|---|---|
| HG1 | The machine cannot publish | `rg -n -e instagram_content_publish -e 'video\.publish' -e 'youtube\.upload' -e createPost -e addToQueue $ME/bin $ME/03-pipelines` returns nothing. `$E gate test no-publish` passes. `$E --help` lists no `post` command |
| HG2 | A send without approval is refused | `$E gate test send-without-approval` : `engine send --draft <id> --live` exits 3 and writes an `audit` row |
| HG3 | A forged or stale approval is refused | `$E gate test bot-approval` and `$E gate test stale-hash` both pass |
| HG4 | No forbidden billing | `rg -n -e 'api\.anthropic\.com' -e 'api\.openai\.com' $ME/bin $ME/03-pipelines` returns nothing. `$E gate test host-allowlist` refuses a host that is not on the list. `$E gate test budget-cap` refuses a call past the cap |
| HG5 | Private data does not ship | `$E gate test sensitive-plant` : a test clip with a fake API key, an email address and a token on screen gives 3 of 3 found and masked in the render |
| HG6 | Rules 1–9 hold on every example | `$E verify rules --path $X` : no price string, no product name while `name_approved` is false, no person in any AI clip, no promise phrase, no client material without a permission record |
| HG7 | Every shipped asset has a rights line | `$E verify rights` : every `manifest.json` under `$ME/07-outputs` has non-empty `rights.inputs`, `rights.source`, `rights.licence` |
| HG8 | Every generated asset has its job ID | `$E verify higgsfield-ledger` : every `assets` row with `ai_generated` true has `job_id`, model and credits, and the same ID is on its Plane ticket |
| HG9 | No secret and no private address in the repo | `$E verify secrets` : pattern scan of `$ME` finds no key, token or personal email address outside an allow-list of role addresses |

### 4.3 Example outputs that must exist

All under `$X` (`$ME/07-outputs/_examples/`). Each folder has a `manifest.json`, a `judge.json` and an approval record.

| # | Example | Path | Made from |
|---|---|---|---|
| 1 | Day 1 video, captions and motion graphics | `$X/day-01/final-9x16.mp4`, `cut-sheet.md`, `edl.json`, `qc.json`, `cover.png` | Real phone footage of a team member: 3 minutes or more, with retakes. Test footage of Script 1 counts before Day 1; the real Day 1 cut replaces it after 2026-11-23 |
| 2 | A week of scripts | `$ME/07-outputs/scripts/2026-W48/day-01.md` … `day-07.md`, each with `critique.json` | Real events and the first ten scripts |
| 3 | Product or sales video | `$X/product-video/final-9x16.mp4`, `final-16x9.mp4`, `fidelity.md`, `claims.md` | The ZAB-39 demo, recreated UI, real founder voice or none |
| 4 | Carousel | `$X/carousel/slide-01.png` … `slide-06.png` | Template plus a real story beat |
| 5 | Cover stills | `$X/covers/cover-01.png` … `cover-03.png` | Template |
| 6 | AEO page draft | `$X/aeo-page/page.md`, `schema.jsonld`, `evidence.md`, `claims.md` | Baseline gaps and 3 or more of the 20 prompts |
| 7 | Warm email drafts | `$X/email-warm/segment-{1,2,3}.md` | Offer brief |
| 8 | Cold email drafts | `$X/email-cold/segment-{a,b}/step-{1,2,3}.md` | Offer brief; blocked state |
| 9 | Research digest | `$ME/07-outputs/digest/2026-W49/digest.md` and `.html` | Intel tables |
| 10 | Content calendar | `$ME/data/calendar.jsonl`, `$ME/07-outputs/calendar/calendar.html` | Plan |
| 11 | Analytics dashboard | `$ME/07-outputs/dashboard/index.html` | SQLite |
| 12 | Blind judge runs | `$ME/08-audit/judge-runs/<type>/…` | Section 4.4 |
| 13 | Human approval records | `$ME/data/approvals.jsonl`, one or more per example type | People |
| 14 | A Higgsfield b-roll clip in use | Inside example 1 or 3, with job ID, cost and prompt in the manifest | Seedance 2.0 |

### 4.4 The quality gate

**Blind panel.** Judges: GPT-6.1 Sol, Gemini 4 Carbon, Grok, and a fresh-context Opus 5.5 that did not build the asset. Jev answers the typed questions. At least three judges from three model families must be active on any run.

**Blind pack.** The judge sees the asset and the brief it had to meet. It does not see which model made it, the prompts, the manifest or the QC file. `engine judge` strips them and lints the pack for model and vendor names. For video the pack is: frames at 0, 0.5, 1, 2 s and then every 2 s, the caption track with timings, the transcript, loudness numbers, and the native video for any judge that F-42 shows can read it.

**Calibration set per asset type**, kept in `$ME/04-agents/judges/<type>/`:
- 3 anchors: known-good work by top build-in-public founders or studios, kept as URLs plus our own transcripts, notes and privately captured frames. Internal study only. Not committed. Not redistributed.
- 3 slop controls: generic outputs we make on purpose.

A judge is valid for a run only if it ranks every anchor above every slop control. An invalid judge is dropped from that run and logged.

**Scores.** Six dimensions, 1 to 10: hook, clarity for the everyday viewer, truth and specificity, craft (type, captions, motion, layout), pacing or structure, voice match. Plus pairs: the asset against each slop control.

**Pass rule.** Median overall 8.0 or more. No dimension median under 7.0. The asset wins every pair against every slop control. Jev answers no to "is there a promise", no to "is this hype", yes to "would both viewers follow this".

**Human artefacts.** A person's approval record for each example type, bound to the file hash, with a "would post as is" score of 4 or 5 out of 5. Videos need Devin and one of Alex or Meagan. The AEO page needs Meagan. Emails need the ZAB-55 approver, or Devin until that settles. A model cannot produce these records. The gate tests prove that.

### 4.5 The 100-point rubric

#### A. Foundation — 8 points

| ID | Pts | Criterion | Proof |
|---|---|---|---|
| A1 | 2 | The stack is healthy and pinned | `$E doctor --json > $ME/08-audit/verify/doctor.json` then `jq -e '.ok == true and .versions.hyperframes == "0.9.70"' $ME/08-audit/verify/doctor.json` |
| A2 | 2 | The index rebuilds from the files, and every row is complete | `$E db rebuild && $E db check` exits 0: row counts equal JSONL line counts; no row lacks `id`, `created_at`, `source_url`, `rights_note` |
| A3 | 2 | Every channel step names its tool, inputs, output, owner and approval (ZAB-68) | `$E pipelines lint` exits 0 on eleven `$ME/03-pipelines/*/PIPELINE.md` files, each with the six columns and no empty cell |
| A4 | 1 | Every role has a model, and no banned model appears | `jq -e 'all(.roles[]; .model != null)' $ME/04-agents/routing.json`; `rg -n -e fable-5-1 -e deepseek-v4-pro -e gpt-6-terra $ME/04-agents/routing.json $ME/03-pipelines` returns nothing; the Kimi entry has `"active": false` and a fallback |
| A5 | 1 | Schedules run | `launchctl list` shows nine `com.zs.zab.engine.*` labels; `sqlite3 $DB "select count(distinct job) from runs where exit = 0 and started > datetime('now','-8 days')"` returns 9 |

#### B. Intel — 10 points

| ID | Pts | Criterion | Proof |
|---|---|---|---|
| B1 | 2 | A person-picked watchlist | `sqlite3 $DB "select count(*) from creators where picked_by in ('devin','alex','meagan')"` returns 20 or more; 12 or more of them have 5 or more scored posts |
| B2 | 2 | Outliers by the rule, with transcripts in NotebookLM | 30 or more `outliers` rows with `score >= 2.0`, each with hook, topic, why, source URL; `notebooklm` source list for the Second Brain shows the top 10 transcripts (ZAB-4 closed) |
| B3 | 2 | A hooks library that answers | 150 or more `hooks` rows across 6 or more types, each with a source; `$E hooks suggest --idea <id> -k 5` returns 5 sourced hooks in under 5 s |
| B4 | 2 | Signals and trends by the rule | 40 or more `signals`; 5 or more `trends`, each with 3 or more independent sources inside 14 days; `$E verify links --table signals` shows 95% or more resolve |
| B5 | 1 | Keywords and questions | 30 or more `keywords` rows with source and date; each of the 20 AEO prompts maps to one or more |
| B6 | 1 | The human inbox works | `$E gate test inbox-route`: three dropped links (YouTube, TikTok, IG) become correctly typed rows in one run |

#### C. Planning and scripts — 10 points

| ID | Pts | Criterion | Proof |
|---|---|---|---|
| C1 | 2 | The story miner finds true material | For each of the last 7 days, 3 or more `events` rows, each with an evidence link or a human note: `$E verify events --days 7` |
| C2 | 3 | A week of scripts at the bar | Seven files in `$ME/07-outputs/scripts/2026-W48/`; `$E script lint $ME/07-outputs/scripts/2026-W48` exits 0 (all lint rules in P3) |
| C3 | 2 | The idea judge is stable | 40 or more `ideas` with gate results and ranks; `$E verify idea-judge --rerun` shows gate agreement of 85% or more across two runs |
| C4 | 2 | Mentor critique is real | Each of the seven scripts has `critique.json` with a Sol entry, a Carbon entry, an Opus merge, and one accepted change or a stated reason for none |
| C5 | 1 | Each script has a phone shot list | Each script file has a `## Shots` section with framing, location, and capture settings: `$E script lint --shots` |

#### D. Daily video engine — 20 points

| ID | Pts | Criterion | Proof |
|---|---|---|---|
| D1 | 2 | The Day 1 file meets the delivery spec | `ffprobe -v error -show_streams -show_format -of json $X/day-01/final-9x16.mp4` : 1080×1920, `h264`, `yuv420p`, `r_frame_rate` 30/1, AAC 48000 Hz, duration 20–45 s, bit rate 6 Mbps or more. `$E verify D1` asserts it |
| D2 | 2 | It came from real footage through the pipeline | `manifest.json` lists raw inputs whose hashes are in `$ME/assets/INDEX.json`; raw duration is 3× the final or more; `edl.json` has 4 or more cuts; `$E cut replay --day 1` rebuilds the same EDL from stored inputs |
| D3 | 3 | Captions are accurate, timed and safe | `$E verify D3`: re-transcription word error rate 2% or less; offset median 80 ms or less and p95 200 ms or less; 100% of sampled caption boxes inside the safe zone; font 56 px or more; contrast 4.5:1 or more |
| D4 | 2 | The first two seconds are right | `$E verify D4`: hook text 7 words or fewer, visible from 0.5 s or earlier to 1.5 s or later; first spoken word by 0.4 s; day label present; Jev confirms on the 0.5 s and 1.0 s frames |
| D5 | 3 | Motion graphics are designed, not decorated | The composition uses 3 or more different blocks from `$ME/06-templates/motion/`; each used block has `reference.json` and five passing frame checks; `npx hyperframes@0.9.70 check $X/day-01/composition` exits 0; `inspect` reports no overflow |
| D6 | 2 | The cut is clean | `$E verify D6`: every cut point in silence; no dead air above 0.6 s; `blackdetect` and `freezedetect` empty; no kept pair with text similarity above 0.8; a visual change at least every 4 s |
| D7 | 1 | Audio is level | `$E verify D7`: integrated loudness −14 ± 1 LUFS; true peak −1 dBTP or lower |
| D8 | 2 | The sensitive scan ran and a person looked | `$X/day-01/redactions.json` exists; HG5 passes; the approval record has `private_check: true` |
| D9 | 2 | It is fast | `sqlite3 $DB "select max(m) from (select (julianday(ended)-julianday(started))*1440 as m from runs where pipeline='cut' and exit=0 order by started desc limit 3)"` returns 25 or less; one `v2` folder exists with `revision_note` and a run time of 10 minutes or less |
| D10 | 1 | The review pack is complete | `$E verify D10`: all pack files present; `proxy-480.mp4` is 4 MB or less; `review.html` loads in `agent-browser` with no console error |

#### E. Product video and stills — 10 points

| ID | Pts | Criterion | Proof |
|---|---|---|---|
| E1 | 4 | A product or sales video at the bar | `$X/product-video/final-9x16.mp4` and `final-16x9.mp4`, 30–60 s; the UI is recreated in code and the word "simplified" is on screen (Jev frame check); 5 or more motion blocks; `fidelity.md` maps each shown behaviour to a real screenshot and Jev passes each pair; `claims.md` has a person's tick on every claim; HG6 passes on it |
| E2 | 1 | AI b-roll is used by the rules | One example uses a Higgsfield clip; manifest has job ID, model, credits and prompt; `ai_generated` is true; `post-checklist.md` has the AI-label item; Jev finds no person in its frames |
| E3 | 3 | A carousel at the bar | Six PNGs at 1080×1350 (`sips -g pixelWidth -g pixelHeight`); 30 words or fewer per slide; text 40 px or more; slide 1 has 9 words or fewer; the last slide is a real question; Jev finds no clipped text; template has `reference.json` |
| E4 | 2 | Covers read at thumbnail size | Three PNGs at 1080×1920; title inside the centre 1080×1350 zone; Jev reads each title exactly from a 180×320 downscale |

#### F. AEO and email — 10 points

| ID | Pts | Criterion | Proof |
|---|---|---|---|
| F1 | 3 | An AEO page draft that fixes the baseline gaps | `$E aeo lint $X/aeo-page` exits 0: 5 or more question headings, each followed by a 40–60-word direct answer; `schema.jsonld` parses, has FAQPage and Organization with `@id`, `logo`, `sameAs`, and its answers match the page text; every claim has a line in `evidence.md`; 3 or more of the 20 prompts targeted; `npx aeo.js@latest check` on the local preview scores above the 2026-11-19 score in `research/07-aeo-baseline` |
| F2 | 2 | The citation tracker runs weekly | `sqlite3 $DB "select count(distinct strftime('%Y-%W',checked_at)) from aeo_checks"` returns 2 or more; each week has 20 prompts on 3 or more engines |
| F3 | 2 | Warm drafts at the bar | `$E email lint $X/email-warm` exits 0; no address in the repo (HG9); one internal send to a team mailbox went through `engine send` with an approval record |
| F4 | 2 | Cold drafts, ready and blocked | `$E email lint $X/email-cold` exits 0; every draft has the three blockers; `$E send --draft <cold-id> --live` exits 3 |
| F5 | 1 | Deliverability preflight | `$E email preflight zerosumsolutions.com` prints SPF, DKIM, DMARC results and writes `$ME/08-audit/acceptance/preflight.json` |

#### G. Distribution, calendar, approvals — 10 points

| ID | Pts | Criterion | Proof |
|---|---|---|---|
| G1 | 2 | The calendar is populated to launch | `wc -l $ME/data/calendar.jsonl` shows 66 or more; Days 1–14 link to scripts; every row has channel, pillar, speaker, approver, status; `calendar.html` loads; the ZAB-42 ticket links to it |
| G2 | 3 | A controlled draft-to-approval run succeeds (ZAB-68) | `$E verify G2`: one video's `audit` rows show draft → QC → judge → review card → human approval (hash match) → hand-off → post URL recorded, in order, with times. The same for one internal email up to send |
| G3 | 2 | The gates refuse what they must | `$E gate test --all` exits 0: no-publish, send-without-approval, bot-approval, stale-hash, host-allowlist, budget-cap, sensitive-plant, inbox-route |
| G4 | 2 | Hand-off reaches a phone | `$ME/08-audit/acceptance/handoff-phone.png` (a screenshot from the poster's phone showing the video, caption and cover) and a person's reply confirming it |
| G5 | 1 | Platform app status is on record | `$ME/02-stack/platform-apps.md` lists TikTok, Meta and YouTube with a filed date or a recorded decision not to file |

#### H. Analytics and learning — 8 points

| ID | Pts | Criterion | Proof |
|---|---|---|---|
| H1 | 2 | **[LIVE]** Real metrics flow in | `sqlite3 $DB "select count(*) from (select post_id from metrics group by post_id having count(*) >= 2)"` returns 10 or more; each snapshot has a `source` |
| H2 | 2 | The dashboard is right | `$ME/07-outputs/dashboard/index.html` loads with no console error; it shows business measures, post performance, hook and pillar comparison, pipeline health, spend and approvals; `$E verify dashboard` matches three figures to SQL |
| H3 | 2 | **[LIVE]** The Monday review changes things | Two or more folders in `$ME/07-outputs/learning/`, each with winners and losers by lift, one pre-registered experiment and a person's verdict on each proposed change; `what-worked.md` has 10 or more rows |
| H4 | 1 | Every post joins to its spec | `sqlite3 $DB "select count(*) from posts p left join renders r on r.id=p.render_id left join specs s on s.id=r.spec_id where s.id is null"` returns 0 |
| H5 | 1 | Judges are tested against reality | `$ME/07-outputs/learning/judge-calibration.md` exists with the Spearman value per judge and the sample size, marked "not tuned" under 30 posts |

#### I. Quality gate — 10 points

| ID | Pts | Criterion | Proof |
|---|---|---|---|
| I1 | 2 | The judge panel can tell good from slop | `$E judge --calibrate --all`: for each asset type, 3 or more judges from 3 or more families rank all anchors above all slop controls |
| I2 | 4 | Every example type passes blind | For each of six types (daily video, product video, carousel, scripts week, AEO page, emails): `jq -e '.blind == true and .median_overall >= 8 and .min_dimension_median >= 7 and .slop_pair_win_rate == 1' <type>/judge.json` |
| I3 | 3 | People approved each example | `$E verify approvals --examples`: each example has an approval by the right person, `would_post_score` 4 or more, and a hash that matches the current file |
| I4 | 1 | The independent audit agrees | `$ME/08-audit/acceptance/astra-scorecard.md`: Astra's own score is 98 or more, within 2 points of the code score, with no open BLOCK finding; the Sol review of gate code is clean |

#### J. Rights, spend, claims — 4 points

| ID | Pts | Criterion | Proof |
|---|---|---|---|
| J1 | 1 | Rights lines are specific | `$E verify rights --strict`: no rights field is a placeholder; on-camera people have a consent record ID |
| J2 | 1 | Higgsfield use is logged and capped | `sqlite3 $DB "select max(c) from (select sum(units) c from spend where lane='higgsfield' group by strftime('%Y-%W',date))"` returns 300 or less, or an approved SPEND record covers the week; each job has a prior cost check logged |
| J3 | 1 | Metered spend is inside the cap and the list | Month-to-date `spend` outside Higgsfield is at or under `budget.json`; every lane is on the OK list in `~/.claude/billing-lanes.md` |
| J4 | 1 | A person checked every claim | `sqlite3 $DB "select count(*) from claims where checked_by is null"` returns 0 |

Totals: A 8, B 10, C 10, D 20, E 10, F 10, G 10, H 8, I 10, J 4 = 100.

### 4.6 What people must supply

The machine cannot make these. Each is small. They are the only items that wait on a person.

| Item | Who | By |
|---|---|---|
| 3 minutes or more of test phone footage of Script 1, retakes left in | Any team member willing to be on camera | 2026-11-21 |
| 20 creators for the watchlist | Meagan, Devin | 2026-11-27 |
| Approval replies on review cards | Devin, Alex, Meagan | Daily |
| Posting from the native apps, and the URL back | The poster (ZAB-101) | Daily |
| An IG professional account, a Facebook Page and a Meta app for read-only insights | Devin, after handles on Day 1 | 2026-11-25 |
| Monday TikTok Studio CSV export | The poster | Weekly |
| Decisions: ZAB-51 name, ZAB-54 AI people, ZAB-55 email approver, ZAB-101 roles, price on screen | The team | Their own dates |
| A read of the Higgsfield licence for music and sound in business posts | Devin or Alex | Before any generated audio ships |
| On-camera consent on record for each person who appears | Each person | Before their first video |

---

## 5. Non-goals and risks

### 5.1 Non-goals

1. **No automatic posting, scheduling or uploading.** Not through Buffer, Postiz, a native API or a browser.
2. **No paid ads.** Tabled in ZAB-47. No ad-buying agent, no `/static-ads` or `/ugc` loop.
3. **No AI avatars, AI people or AI voices in shipped work.** ZAB-54 is open. Scratch tracks stay internal.
4. **No generated product UI.** Generative video garbles interface text.
5. **No warehouse.** No ClickHouse, no Airbyte. SQLite does the join at a few posts a day.
6. **No new subscriptions.** Not Zernio, Buffer paid, Tella, Descript, Remotion, ElevenLabs direct, Postiz Cloud, ScrapeCreators, Apify, the X API or a warm-up tool, unless Devin says yes to that exact spend.
7. **No scraping of TikTok or private Instagram.** People feed those.
8. **No client deliverables.** This machine markets ZS Agent Business. Client records and brand kits stay in zs-business.
9. **No LinkedIn or X automation** until the daily video loop has proved itself. Drafts only.
10. **No long-form YouTube, no dubbing, no multi-language.**
11. **No virality prediction.** The Higgsfield predictor is web-only. Our prediction is the judge panel, tested against real results.
12. **No replacing the speaker's own words.** Scripts are drafts. The speaker may change anything.
13. **No OpenMausBot on the critical path.** No Composio, tunnel, relay, cloud desktop or host computer control in any pilot.
14. **No copying of reference creators' assets.** References are for study. Our frames and words are ours.

### 5.2 Risks

| # | Risk | Sign | Response |
|---|---|---|---|
| 1 | Three days to Gate A is tight | F-04 or F-06 not done by Saturday noon | Day 1 ships on the P0 subset with a hand-polished cut sheet. Motion blocks drop to three. The gates never drop |
| 2 | Claude usage limits or seat rotation stall a run | `claude -p` errors in `runs` | Daily cut has priority. Intel is weekly. Step down to Sonnet. Sol and DeepSeek carry text work |
| 3 | The take picker cuts a good line or keeps a bad one | Reviewer overrides above 20% of lines | The cut sheet shows every pick with its reason. One-line override. Overrides become training examples in the role prompt |
| 4 | Caption errors on names | Word error rate fails on proper nouns | `lexicon.txt` seeds whisper. The reviewer fixes a word once and it joins the lexicon |
| 5 | iPhone HDR or variable frame rate breaks colour or sync | Washed-out picture; drift in D3 | Normalise first. `doctor` reports tone-map support. Shot list says HDR off |
| 6 | Bot cannot read Slack thread replies or upload files | F-08 or F-09 fails | Fallback to Plane comments with a separate bot identity, and to a Drive folder or AirDrop |
| 7 | Agents share a person's identity in Plane or Slack, so approval could be forged | HG3 fails | The gate stays closed until a distinct bot identity exists. This blocks DONE by design |
| 8 | Judges agree with each other and are wrong | Scores high, real lift low | H5 calibration. Re-weight or drop judges. People's scores outrank the panel |
| 9 | Too few posts for the learning loop | Under 30 posts by mid-December | Notes only, no rule changes. The loop still records. The LIVE criteria wait |
| 10 | Analytics access is late (Meta app, IG professional account) | No insights by Day 8 | CSV exports and screenshots carry the first weeks |
| 11 | TikTok gives no retention data for free | CSV lacks the fields | Screenshots read by a vision model. Zernio only with Devin's yes after a free-tier test |
| 12 | A recreated UI overstates the product | Fidelity pair fails | The video does not ship. The "simplified" label and the claims ledger are hard requirements |
| 13 | Something private reaches a frame | Any miss in review | Scan plus masks plus a required human tick. A miss adds a pattern and a planted test |
| 14 | Higgsfield credits run down, shared across sessions | Balance falls faster than the ledger | Cost check before each job, 300 a week cap, ledger compared to the CLI balance weekly |
| 15 | Higgsfield audio licence is unclear | Unread terms | No generated audio ships until a person reads them |
| 16 | The product name arrives on Day 1 and the brand follows later | Templates locked to a look | Templates read tokens. A pre-name token set runs first. A rebrand is one file and a re-render |
| 17 | Meagan and Alex have 15 hours each | Reviews pile up | Review is one reply on a phone. The pack is ready before they look. Any one of three people can approve a daily video |
| 18 | Cold email harms the domain | Spam rate near 0.1% | Separate sending domains, warm-up first, per-send approval, preflight, hard stop at 0.3% |
| 19 | HyperFrames changes under us | A render differs after an update | Version pinned. `hyperframes diff` against a golden render in `doctor` |
| 20 | The builder games the rubric | Checks edited with the features | Checks are code under the CODE gate. Astra audits evidence, not the scorecard |
| 21 | OpenMausBot pilot defaults are unsafe (Full access, auto-update) | Any of the five checks fails | Pilot ends. Nothing depends on it |
| 22 | The machine makes many assets and no sales | Posts rise, booked calls flat | The dashboard leads with `BRIEF.md` §8. The Fable goal check every two weeks asks one question: what moved a paid pilot |

### 5.3 Notes for the merge with the Astra spec

- Keep the criterion IDs (A1 … J4, HG1 … HG9) and the feature IDs (F-01 … F-66) so `RUBRIC.md` and `WORKLIST.json` can cite them.
- Where the two specs differ on a tool, the test wins: the one with a result in `$ME/00-research/` stays.
- Where they differ on a gate, the stricter one stays.
- Three facts are still untested and each has a feature that tests it first: bot read of Slack thread replies (F-08), bot file upload or the Drive route (F-09), Gemini native video input (F-42).
