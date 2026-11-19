You are a planner defining an extremely ambitious but buildable "marketing machine" and video-production engine for ZS Agent Business, and exactly what DONE looks like. Context:
Project: ZS Agent Business (repo /Users/zero-suminc./projects/zs-agent-business, Plane project ZAB in ZS LazyGurl; read its BRIEF.md and AGENTS.md first). We are building a "marketing machine" + video-production engine for it, in /Users/zero-suminc./projects/zs-agent-business/marketing-engine. Anchor ticket ZAB-68 "Set up the marketing workflow"; related ZAB-17, 66, 80-86, 97, 99, 107, 40-43, 69, 109. Existing: market/content-pillars-and-scripts.md, .claude/skills/cut-build-video/ (Instagram Edits for Mac MCP 'metapilot-native' connected on Alex's Mac, not this one), research/06-aeo-tools, sell/. Channel plan: daily build-in-public vertical video on IG+TikTok from Day 1 = Mon 2026-11-23, AEO pages, warm then cold email; soft launch 2027-01-14, public 2027-01-27. Video research briefs (read them): /Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/video-briefs/*.md — Greg Isenberg x Louise (Grok Bot + Notion + Tella + VidIQ media machine), Mousebot (open-source Grok Bot copy, the owner calls it "OpenMouse" and started setting it up), Sizzle/Hyper Agent sales-video agent, Cody Schneider paid-ads agent (warehouse + static/UGC ad skills). Hard rules: a person approves every public post, send to a real person and new spend; no new paid subscription without asking; never billed api.anthropic.com/api.openai.com; metered vendors only from ~/.claude/billing-lanes.md OK list; Higgsfield subscription credits are the first media route (log job IDs); Paper MCP may be used for our own design work but NOT inside the canvas product (ToS). Machine: M4 Max 48GB macOS; tools on PATH include higgsfield CLI, claude, codex, agy/carbon, grok-subscription, kimi-k3, codex-deepseek, ffmpeg; skills include hyperframes*, higgsfield-*, media-use, general-video, last30days, 100m-leads/offers, design-taste-frontend, typesafe-jev.

Research summaries (full files in /Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/):
### mousebot
Findings are written to `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/mousebot.md`. Nothing was installed. I used only read-only commands, and I did not commit the file.

**Identity**
- "Mousebot" and "OpenMouse" are the real project **OpenMausBot** (brand MausBot, formerly OpenGrokBot). The captions misheard "mausbot.com". "Maus" is German for mouse.
- Repo: `github.com/milind-soni/OpenMausBot`. Apache-2.0, except an `enterprise/` folder that is source-available and needs a licence key for production.
- On 2026-11-19 it had 25,576 stars, 3,619 forks and 1,245 open issues. Created 2026-08-11, last pushed 2026-11-19, release v0.1.170 the same day, about 2 releases a day.
- npm has `openmausbot@0.1.170`.
- The names and mascot are trademarks of the maker (Supamaus Software), so a product built on it needs its own name.
- Avoid lookalike repos such as `OpenMausBot/OpenMausBot`. The README also warns about unrelated crypto tokens using the name.

**Install on macOS (for the build phase)**
- Route 1: signed and notarized `OpenMausBot.dmg` from GitHub releases. The server is embedded. It needs a logged-in `claude`, `codex` or `grok` CLI.
- Route 2: `npx openmausbot serve --no-open`. Phone options are `--tailscale`, `--lan`, `--public-url`, `--relay` or `--tunnel`.
- Route 3: build from source (Node 24+, pnpm), or the Docker/VPS installer.
- Node 24.22.1 and pnpm are already on this Mac.

**Architecture**
- A React/Electron app talks over HTTP and SSE to a harness server on `127.0.0.1:8799`. It spawns the real agent CLIs under your own logins.
- Each bot gets its own model, memory, skills and `SOUL.md`.
- Computers per bot: a Boat cloud Linux desktop (paid after trial), a local VM, or this Mac through the Cua driver. Composio supplies the connected apps.
- Scheduling: cron, interval, webhook and app-event routines, with a calendar. Routines from team packages arrive paused. Overlapping runs are skipped.
- Multi-agent: a Chief of Staff bot, rooms and departments. Independent reviews say bot-to-bot hand-offs are flaky.
- External control: `openmausbot mcp` and `openmausbot run|team apply --json` with exit codes. The MCP server cannot approve, delete or touch credentials.
- Phone: iOS and Android apps pair by QR code. Pairing bugs are open (#4127, #5144).
- Token and dollar usage caps exist but are off by default.

**Security**
- The server binds loopback only, but anonymous loopback reads are allowed.
- **Every new bot starts at Full access, with no OS sandbox.**
- Sends through connected apps (email, posts) are gated only by a per-bot "Sending on your behalf" setting. "Send without asking" or no setting at all sends with no daily limit.
- The desktop app installs updates unattended. A third-party audit (issue #4716, against v0.1.144, static review) says there is no way to pin or disable this. It also flagged connected-app content passing in plaintext through a project-run Cloudflare Worker, a check-in on every launch, and analytics on by default. I did not verify which items are fixed. No backdoor was found and no CVE is published.
- Billing: `claude -p` bills per token if `ANTHROPIC_API_KEY` is in the child environment. On this Mac that variable and `ANTHROPIC_BASE_URL`, `OPENAI_API_KEY` and `XAI_API_KEY` are all unset. Keep it that way.

**On this Mac**
- No OpenMausBot trace anywhere: no app, `~/.openmausbot`, brew package, launchd job, container or project folder. `openmausbot` and `opencode` are not on PATH.
- The owner "started setting up" in the sense of reading about it only.
- The installed bot app is `Grok Bot.app`: bundle `com.anysphere.sand`, version 1.1.0, signed in, last started 2026-11-14, not running now. I did not open it, so its bots, routines and account are unverified.
- Tailscale.app is installed.

**Head-to-head for the marketing job**
- **Claude Code + launchd + Plane queue** already has `higgsfield`, hyperframes, media-use and ffmpeg skills, billing guards, hooks, Slack alerts, an audit trail and no new spend. It lacks a calendar UI and a phone approval surface.
- **Grok Bot.app** has approval cards, routines and phone apps, but needs cloud data storage, uses one shared cloud computer, and has none of our media tools.
- **OpenMausBot** has a nicer calendar, approval cards, phone apps and an org-chart view. It is v0.1.x, defaults to Full access, auto-updates, and adds an unproven dependency 4 days before Day 1 (2026-11-23). Its cloud plans cost $15, $49 and $99 a month, which is new spend.
- Where it genuinely wins is UI convenience, not capability.

**Recommendation**
- **Role: optional approval and phone cockpit. Pilot only, not on the Day 1 critical path.**
- The engine stays Claude Code on launchd with the Plane queue. A person approves every post and send, with approval cards going to `zs-slack inbox`.
- Pilot it as one ZAB ticket on the weekend of 2026-11-28/29, using the signed DMG or a pinned `npx openmausbot@0.1.170 serve`. Apply these settings first:
  - engines `claude` and `codex` only
  - approval level Ask, and "Sending on your behalf" set to Ask every time
  - analytics off
  - no managed Composio, tunnel, relay, Cloud plan or Boat
  - no Antigravity or Cursor engine
  - computer control off
  - token caps set
- Done when all five checks pass with command output, or the pilot closes naming the failing one:
  - a scheduled routine fires
  - an approval card reaches the phone
  - a send attempt without a card is refused
  - there is no `ANTHROPIC_API_KEY` and no `api.anthropic.com` traffic
  - the token cap stops a runaway bot
- Decision gate around 2026-12-14. Keep it only if the pilot passes and updates have not broken our config.
- Free win now, no install: the MIT playbooks `100x-marketing` (campaign-sprint, experiment-review, positioning-brief) and `seo-growth` (content-brief, keyword-opportunity-map, technical-seo-triage) in `github.com/milind-soni/openmausbot-teams`. Port the ideas into our skills and agent definitions.

**What beats the video briefs, and why**
- "Free, almost infinite usage" through OpenCode free models and Antigravity does not fit us. Anonymous free models are below the brand-copy quality bar. Our own rule says Antigravity and Cursor are human-driven GUI tools and never run unattended. Maus also has open Antigravity stall reports (#6136).
- Our Opus 5.5, Sonnet 5.5 and Sol lanes with logged Higgsfield job IDs are stronger and already paid for.
- Ten parallel QA bots would share the same Max seat quota, and `cswap` rotation does not know about them. We already have `site-qa` and `agent-browser` fan-out with verification.
- The video's hosted price ("$15 or higher") is real: $15, $49 and $99 a month on `mausbot.com/pricing`. The $40 team plan is unverified.
- Netlify publishing is unnecessary because we publish to our own sites.
- Our Plane "Needs human" state plus `zs-slack inbox` already gives an approval queue with an audit trail. The cockpit is a nicer surface, not a better mechanism.
- The video skips the real risks: Full access by default, unattended updates, project-run relay services, no sandbox. Its only security note is not to show the QR code.

**Open questions (need an install or opening the apps)**
1. Is a pinned npm run free of the updater?
2. Which #4716 audit items were fixed by v0.1.170?
3. What does the installed Grok Bot.app hold?
4. Does the `claude` CLI that Maus spawns inherit our `cswap` seat and proxy settings the same way our terminals do?
5. What is the team plan price?

**Sources**
- `github.com/milind-soni/OpenMausBot` (README, `SECURITY.md`, `LICENSING.md`, docs, GitHub API)
- `github.com/milind-soni/OpenMausBot/issues/4716`
- `github.com/milind-soni/openmausbot-teams`
- `mausbot.com/pricing`
- `mausbot.com/blog/grok-bot-vs-openmausbot` (vendor-written)
- `docs.x.ai/grok-bot/get-started`
- `alternativeto.net/software/openmausbot/about/`
- `npm view openmausbot`

All fetched 2026-11-19. The report also cites local files.

### video
I wrote the full findings to `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/video.md`. Here is the dense summary.

## Verdict
Run the daily video pipeline locally and free. Use paid tools only where they save a human review step. I ran the local chain end to end today. Claims from the briefs and the web that I did not run are marked as claims in the file.

## What is installed and tested (2026-11-19)
- **Higgsfield:** the ultra plan had 5,476 credits at the start. The balance is shared with other sessions (they were spending GPT Image 2.0 credits at 6.5 each).
  - 44 video models are listed, including Seedance 2.0 and 2.5, Kling 4.0, Veo 3.1 and Wan 3.0.
  - The audio models include ElevenLabs v4 and ElevenLabs Music.
  - Workflows include `reframe`, `dubbing` and Marketing Studio (untested).
- **HyperFrames:** `npx hyperframes` works (v0.9.70), and its `doctor` check passes. It is Apache 2.0, with no per-render fees.
- **whisper.cpp:** large-v3-turbo transcribed 19.9 s of speech in 1.3 s with word timestamps. It kept "um" and "uh", so a filler cut by word list works.
- **`auto-editor` 29.3.1:** it ran through `uvx`. It cut the 19.9 s test clip to 13.8 s in 0.6 s, but the amplitude threshold also removed quiet real words, so every machine cut needs a human check against a cut sheet.
- **ffmpeg 9.0.2:** this Homebrew build has no `ass`, `subtitles` or `drawtext` filter, so ffmpeg cannot burn captions here. Do captions in HyperFrames.
- **Not installed:** `mlx-whisper`, Kokoro TTS (weights are cached, runner is not), `sox` and `piper`.
- **Paper MCP:** it failed to connect this session (ECONNREFUSED). The video stack does not need it.
- **HyperFrames render:** a 1080x1920 clip with word-synced captions (12.8 s) rendered in 6.8 s. The `check` step caught a real CSS/GSAP conflict, which I fixed.
- **HyperFrames `capture`:** on zerosumsolutions.com it returned 14 screenshots, 31 assets, fonts and sections in 59 s. The tool itself flagged the capture as thin.
- **Seedance 2.0 b-roll test:**
  - Job `10da2f31-23c1-4de7-8667-0359e395939b`, 5 s, 9:16, 720p, 22.5 credits, 146 s to finish.
  - The lighting looked convincing, but the laptop-screen text came out as gibberish. Generative video is for b-roll only, never product UI.
  - `--mode fast` returned "Not found" on this account, so only standard mode works.
  - I logged the job ID and a rights line on ZAB-68 as the repo rules require.

## Ranked picks per step
- **Rough cut:**
  1. `auto-editor` plus whisper.cpp plus a reviewed cut sheet (free).
  2. Tella agent and MCP (new paid seat).
  3. Descript (skip).
  - Parakeet is not worth switching to; Whisper is already about 15x real time here.
- **Captions:**
  1. HyperFrames from word timestamps (free).
  2. Tella or Instagram Edits captions as a human fallback.
- **Motion graphics:**
  1. HyperFrames (free).
  2. Remotion: free for up to 3 people, then $25 per seat per month or $0.01 per render with a $100 monthly minimum. A fourth teammate would flip it to paid.
  3. Motion Canvas: not needed.
- **Product UI demos:**
  1. HyperFrames `capture` plus an agent-built HTML recreation using our own design tokens.
  2. Real screen recording with HyperFrames overlays, which suits the daily build video because "nothing faked" is a voice rule.
  - Label any recreated UI as simplified.
- **AI b-roll (subscription credits, credit costs from `higgsfield generate cost`):**
  1. Seedance 2.0: 22.5 credits per 5 s.
  2. Kling 4.0: 16.25 per 5 s, 32.5 per 10 s at 1080p. Untested here.
  3. Veo 3.1 Lite: 12 per 8 s.
  4. Seedance 2.5: 35 per 5 s, 128 for 8 s at 1080p, for hero shots only.
  - Drafts: Kling 3.0 Turbo at 7.5, Wan 3.0 at 8.75.
- **Voice:**
  1. The founders' own voices.
  2. ElevenLabs v4 through Higgsfield for explainers only.
  3. Local Kokoro as a free fallback.
- **Music:**
  1. In-app platform libraries, added by a person when posting.
  2. ElevenLabs Music v2.5 through Higgsfield at 4.36 credits per 30 s.
  - Check which license tier covers output made through Higgsfield before using it on the business account.
- **Thumbnails and covers:**
  1. HyperFrames still frames (free).
  2. GPT Image 2.0 at 6.5 credits.
- **Reframing:** record vertical natively, or use HyperFrames. The Higgsfield `reframe` workflow is untested.
- **Publishing:**
  1. A person posts from the native app.
  2. Tella direct publish, with a human pressing publish.
  3. Postiz (self-hosted): not worth it before launch. TikTok API clients that have not passed TikTok's separate audit can only post privately.

## Verdict against the briefs
- **Tella (Louise video):** valid, and richer than the brief says. Its changelog (Sep to Nov 2026) shows the agent, MCP editing tools, silence and filler removal, 9:16 safe zones and direct publish to Instagram and TikTok. It costs $13 (Pro) or $19 (Premium) per user per month, billed annually, and the pricing page does not say which plan includes MCP access. The guest works at Tella and her results are self-reported. It needs a new paid seat, which needs approval, so I recommend an approval-gated one-seat trial rather than a dependency.
- **Mousebot:** orchestration only, not a video tool. It could schedule the daily job and hold the approval inbox.
- **Sizzle:** copy the method, not the product. HyperFrames already does the capture and the code-built UI, so we do not need Hyper Agent. The Sizzle video names no model or renderer, and its "free first video" is an affiliate-linked trial.
- **Cody Schneider (Graft):** mostly not for us now. Paid ads are tabled. AI avatar UGC ads break `cut-build-video` rule 7 (no AI avatars or AI-generated people, ZAB-54 open). Keep three ideas:
  - JSON prompt logging per generation.
  - A vision-model quality loop of 2-3 passes.
  - A swipe library of reference ads.

## What beats the briefs
- Higgsfield credits already cover video, voice, music and images. That is cheaper than the metered Kie.ai route in Cody's brief.
- HyperFrames gives deterministic, brand-consistent captions and graphics, with `check`, `snapshot` and `diff` gates that an agent can verify.
- A local whisper.cpp pipeline replaces the paid editing step for roughly 90% of cuts.

## Risks the pipeline must enforce
- The pipeline outputs a file plus a cut sheet and never posts.
- New spend needs approval: Tella, Descript, ElevenLabs direct, Remotion seats or a hosted scheduler.
- Label AI b-roll on TikTok and Instagram.
- Add a secret-scan step on terminal and dashboard frames.
- Pin the HyperFrames version per project.

## Not tested, in priority order
1. ElevenLabs voice and music through Higgsfield, and the Marketing Studio workflow.
2. Kling 4.0 against Seedance 2.0 on the same prompt.
3. A real recording instead of synthetic speech, to tune the silence threshold.
4. The `reframe` workflow.
5. A Tella trial, which needs approval.

## Files
- `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/video.md`
- `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/video-tests/seedance2-broll-9x16-5s.mp4`
- `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/video-tests/hyperframes-captioned-test-9x16.mp4`
- `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/video-tests/hyperframes-captioned-test.index.html`
- `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/video-tests/rough-cut-pipeline.py`

I did not commit the new files. Per the repo rules, docs and research go to `main`, so the parent run should commit them.

### distribution
Findings are in `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/distribution.md`. Nothing is committed. I ran no live tests, so every tool claim below comes from vendor docs, not from use. The unverified items are listed in section 9 of that file.

**Recommended stack: $0 new money**
- **Scheduler:** Buffer free plan (3 channels: IG, TikTok, YouTube). It has a GraphQL API at https://api.buffer.com, an API key on every plan, an MCP server and a CLI. `createPost` with `mode: addToQueue` accepts a public video URL, so the agent can drop a post in the queue but cannot publish it. That matches the approval rule.
- **Long-term option:** self-hosted Postiz (AGPL-3.0, Docker, MCP and API, analytics are daily totals only). File the TikTok, Meta and YouTube app applications now, because audits take weeks.
- **Analytics:** one local SQLite file. Tables are `generation_spec`, `post`, `metric_snapshot`, `review` and `aeo_check`. Snapshots run at 24h, 48h and 7d, with a Monday review.
- **LinkedIn and X:** manual or draft-only until the first approved post proves the loop.

**Platform approvals, the real schedule risk**
- A self-owned TikTok app posts private-only until it passes a separate audit. Limits are 5 users per 24h and no back-fill. This is from TikTok's docs.
- A hosted tool's already-audited app is the only way to a public TikTok on Day 1 (Mon 2026-11-23). Buffer or Zernio can do that. Postiz cannot until our audit clears.
- Meta Standard Access works for our own accounts and needs a Business or Creator account.
- The YouTube audit lock for projects created after 2020-07-28 comes from secondary sources. The audit-form URL returned 404.
- LinkedIn `w_member_social` is expected. Video may need partner access. Unverified.

**Analytics and the learning loop**
- Cody's "prompt JSON joined to performance" loop maps cleanly. His prompt JSON becomes our generation spec: hook, pillar, script and Higgsfield job ID. His performance table becomes `metric_snapshot`.
- UTM links give click and signup attribution without an ad platform.
- Organic signal lags, so the loop runs weekly, not daily. Ad spend gave him fast signal. We have none.
- Buffer's `aggregatedPostMetrics` returns totals only (posts, reactions, comments, plus more types only when every filtered channel supports them), and only with a personal API key. It does not give per-post retention.
- IG Graph API gives per-reel `views`, `reach`, `saved`, `shares`, `ig_reels_avg_watch_time` and `reels_skip_rate`, free.
- YouTube Analytics API gives `averageViewPercentage` and retention, free.
- TikTok retention is the gap. Zernio's docs list a retention curve (up to 61 points), completion rate and follows at T+24 to 48h. That is a vendor claim, so it needs a live test.
- Free fallback for TikTok: export CSV from TikTok Studio each Monday.

**New-money flags, all need Devin's yes**
- Zernio, about $18/mo for 5 channels (2 free, 3 at $6). Only if the TikTok retention test proves it worth paying.
- Buffer paid channels, about $5 per channel per month, if LinkedIn or X move in.
- X API: $0.015 per post, $0.200 per post with a URL, $0.001 per owned read.
- Sending mailboxes for ZAB-40/41, about $6 to $7.20 per user per month.
- Email warm-up or sending platforms (Instantly, Smartlead). Not priced. Skip unless manual warm-up fails.
- Not recommended: Mixpost Pro ($299 one-time), Ayrshare ($149 and up), Metricool Starter (EUR 16 and up). Metricool free has 20 posts per month and no LinkedIn or X.

**Email (ZAB-40/41)**
- Authentication: SPF, DKIM and DMARC on every sending domain, one-click unsubscribe, and a spam rate under 0.1% (hard limit 0.3%).
- Gmail and Yahoo bulk-sender rules date from 2024. Microsoft Outlook enforcement is reported from 2025-05-05, but sources disagree on details.
- Most deliverability sources I found are vendor marketing, so treat the numbers as directional and check Google's own sender guidelines before launch.
- Every send to a real person goes through a queue with a recorded human approval.
- Warmbly is Apache-2.0 and self-hostable per its vendor page. It is untested.

**AEO (ZAB-109)**
- No new vendor. Keep the research/06 picks (aeo.js, gtm audit, Aperture) and the research/07 20-prompt baseline.
- Add the `aeo_check` table (prompt, engine, cited us, cited URLs, position) to the same SQLite file, so citations join the Monday review.
- Metered engines only from the billing-lanes OK list.

**What beats the video briefs and why**
- A local SQLite store replaces ClickHouse and Airbyte. Our volume is a few posts a day, so it costs nothing to host and does the same join.
- Hosted publishers beat raw native APIs for Day 1, because their apps are already audited.
- Buffer's queue mode is the approval gate by design. Direct auto-publish is never used.
- Postiz stays as the $0, no-lock-in migration path.
- Native analytics APIs plus a Monday TikTok CSV cover the loop at $0. Zernio is a paid upgrade for TikTok retention, not a starting point.

**Unverified**
- Zernio's TikTok retention and follows data.
- Postiz hosted pricing (page saved, not read).
- Metricool MCP capability (page saved, not read).
- Buffer rate limits (the page failed to scrape).
- Buffer per-post retention fields.
- The YouTube audit rules.
- LinkedIn video access.
- Outlook enforcement details.
- Warmbly details.
- All email tool pricing.

**Live tests to run, each human-approved and not yet run**
- Buffer: connect one channel, create one draft in queue mode, and confirm it does not publish without a person.
- Buffer: run `aggregatedPostMetrics` after the first approved post.
- Zernio: one TikTok account on the free tier, reading analytics at T+48h.
- IG Graph: pull `ig_reels_avg_watch_time` for one reel.

**Sources:** the full list with dates is in section 10 of the file. They are the Buffer developer docs and API/MCP pages, the Zernio TikTok analytics docs, the Postiz docs, the TikTok, Meta, YouTube and X developer docs, and Google's bulk-sender guidance.

### intel
Full findings are in `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/intel.md`. A prototype script and a real scan output sit in `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/intel-prototypes/`. Nothing is committed. The repo has other writers, so the orchestrator should commit it.

**Verdict**

Louise's layer is the right shape: capture, weekly research routines, idea judge, hook advisor, script advisor, mentor critique, publish. Her implementation does not fit us. Four parts change.

1. **Database.** Louise uses Notion. We use append-only JSONL files in `marketing-engine/data/` as the source of truth, plus a git-ignored SQLite index with FTS (full-text search) rebuilt from them. Plane keeps tickets only: one ZAB ticket per script approved to film, plus the post link.
   - Plane is a tracker with a 60 requests/min API limit.
   - Notion would be a second login and quota for no gain.
2. **Data access.** Her private saved IG creators and TikTok collections have no official read route. Scraping with a logged-in session risks the account. We use a creator-list file plus a drop inbox (Slack `#agent-inbox` or a text file), and public or official data only.
3. **Cadence.** Her weekly limit is a token limit. We fetch and do the maths in scripts and call a model only for judgments. TypeSafe Jev costs about $0.00004 per call, so daily runs are free.
4. **Feedback loop.** Her flow ends at publish. We add a `posts`/`metrics` loop read from our own accounts, a Monday `what-worked.md` review, and a screenshot-to-numbers step for hold and watch time.

I also add an automatic rules gate on every idea and script. It checks the cut-build-video hard rules: no prices, no revenue promises, no AI avatars, no Alex's other business.

**Data routes, checked 2026-11-19**

- **YouTube RSS** (`feeds/videos.xml?channel_id=`): works with no key and no quota. It gives 15 uploads with view counts. It mixes Shorts with long videos and has no duration.
- **YouTube Data API v3:** free at 10,000 units/day. Add it only if RSS falls short. Avoid `search.list`: the docs say the default is 100 calls. No YouTube key is in the vault.
- **Transcripts:** `youtube-transcript-api` returned 28 caption snippets. `yt-dlp` auto-subs hit HTTP 429, so don't use them for captions. Local `whisper-cli` is the fallback.
- **Instagram:** `yt-dlp` fails (extractor marked broken). The official route is Graph API Business Discovery. It is free and reads other business/creator accounts' posts and counts. It needs our own IG professional account, a Facebook Page and a Meta app. Personal accounts return nothing and hidden likes come back empty. The docs don't state app review or rate limits, so test with a dev-mode app first.
- **TikTok:** `yt-dlp` on a profile fails with a misleading "private" error. The Research API is non-commercial researchers only. oEmbed works but gives no stats. The Display API `video.list` is fine for our own account's metrics.
- **Google Trends API:** still alpha and application-only. Don't plan on it.
- **Hacker News Algolia API:** free, works.
- **`last30days` skill:** ran in 37 s here with Reddit (keyless, 0 posts), YouTube, HN and GitHub. X, TikTok and IG need a login or key.
- **Paid options, not on the OK list:** ScrapeCreators gives 100 free credits with no card. After that it is about $1.88 per 1,000 requests. Apify is about $1.50–2.70 per 1,000 for Instagram and about $1.70 for TikTok. An `apify` vault entry exists, but both need Devin's yes first.

**Scoring and advice, tested**

- **Outlier score.** Views divided by the median of the creator's other uploads. It needs at least 5 comparison posts and ignores posts under 3 days old. It also reports views per day. This is the common formula in the outlier tools; their thresholds are about 2x notable and 10x exceptional.
- **Real scan.** The scan ran across 8 YouTube channels; the Nate B Jones handle returned 404 and was skipped.
  - Starter Story: 42x on "How I Made $1M Building 30 Micro-Apps".
  - AI Jason: 6x on "Jev + Treg is a crazy combo for automation", a tool we use.
  - Greg Isenberg: 4.1x.
  - Caveat: RSS mixes Shorts and long videos, so the baselines are rough.
- **Jev idea judge.** One call (860 tokens) scored five hooks from `voice-examples.md`. It put "Two of us voted one way…" at 1.88 and the "Day 12!" example at 0.97. It flagged the hype hook "will change your business forever" as hype at 0.97 and gave it a 0.30 stop-scroll score. It picked the florist hook as best overall once voice fit was added. Scores compress at the top, so use Jev to gate and rank pairs, not to predict views. Gate on the yes/no hype and promise checks.
- **Hook advisor.** Local `embeddinggemma` works, but its similarity tracks topic, not style: 0.285 between our "names" and "florist" hooks. So use embeddings to retrieve outlier hooks by topic, then have a model rewrite in our voice.
- **Mentor critique.** Our own version replaces "Miranda": the voice rules, `what-worked.md` and the top-10 outlier transcripts in the NotebookLM Second Brain (reachable; this also closes the ZAB-4 transcript requirement). GPT-6.1 Sol and Gemini 4 Carbon critique in parallel, then a Claude pass merges them.
- **Virality Predictor.** I ran it with a 6 s test clip. The CLI refuses it: `Model type "text" is not supported by generate create yet`, and cost estimation is unsupported. The model exists, so it can only run through the Higgsfield web UI (EGO Lite). Treat it as a pre-publish sanity check. Calibrate it on our first 20 posts against real hold and watch time, and keep it only if the rank order matches. The account has 5,476 credits.

**What beats the briefs**

- Fetching is done by code and judging by the model, so daily runs cost nothing.
- Official or public data replaces logged-in scraping.
- Outlier maths is visible and tunable by us.
- A metrics loop feeds the judges.
- Hard-rule gates run automatically on every idea and script.
- From Cody's brief take only two things: store each generation prompt as JSON next to the post, and add a vision-check loop before a person sees a cut. His warehouse and paid-ads stack aren't needed for organic content.

**Proposed data model**

- Nine tables: `creators`, `outliers`, `hooks`, `signals`/`trends`, `keywords`, `ideas`, `scripts`, `posts`, `metrics`.
- Every row carries `source_url` and `rights_note`.
- `posts` requires `approved_by` and `approval_ref`, so no post row exists without a person's approval. It also logs the Higgsfield job IDs.
- The DDL is in section 4 of `intel.md`.

**Open for a person, batched**

1. Yes or no on ScrapeCreators' free 100 credits for a two-week IG and TikTok test. Apify also needs a yes.
2. Meta app plus IG professional account, and a TikTok developer app. An agent can set both up through the sign-in ladder. A person only clears a checkpoint if one appears.
3. A free YouTube API key if RSS is not enough after week 1.
4. Alex, Meagan and Devin each drop one insights screenshot per post.

**Build order**

1. Seed 20 creators, schedule the daily scan, rebuild the index.
2. Hook harvest plus the Second Brain upload.
3. An `intel judge` command combining Jev and the rules gate.
4. A weekly digest and a metrics table ready before Day 1 on Mon 2026-11-23.
5. In week 2, Business Discovery and own-account metrics.

The Paper MCP failed to connect this session. It isn't needed for this layer.

### inventory
Inventory is written to `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/inventory.md` (full table, evidence, gotchas, source URLs). I did not commit it; the environment reports no git repo at the project root.

## What works today (each checked with a command)

**Yes:**
- **Higgsfield CLI 1.2.2:** ultra plan, **5,476 credits**. It lists 45 image, 45 video, 10 audio and 13 3D models. Seedance 2.5 costs 35 credits for a 5 s 720p clip with audio (about 156 clips on this balance) and has a draft mode. `nano_banana_2_1` costs 1.5 credits and `gpt_image_2_6` costs 0.25. I only probed costs, so no job was created and there are no job IDs yet.
- **Higgsfield audio and ad tools:** `elevenlabs_v4`, `elevenlabs_music_v2_5`, `seed_audio` and preset voices (no ElevenLabs key needed). Marketing Studio, `ad_multiplier_v2` and Cinema Studio workflows cover the UGC and static-ad jobs.
- **HyperFrames CLI 0.9.70:** `doctor` passes for Chrome, ffmpeg 9.0.2 (with VideoToolbox), whisper-cpp and Docker. It reports 2 skills out of date, so run `npx hyperframes skills update`. Kokoro TTS and MusicGen are not installed; both are optional.
- **Models:**
  - Claude: `fable` resolves to `claude-fable-5-2`; Opus and Haiku also answer.
  - Codex: `gpt-6.1-sol` and `gpt-6.2-astra` answer.
  - Gemini 4 Carbon (via `agy -p='…'`), Grok (`grok-subscription`) and DeepSeek Flash (`codex-deepseek`) answer.
  - TypeSafe Jev lists `jev-latest`.
- **Support tools:** zs-design MCP (refero, mobbin, awwwards and the zs-lib catalog all answer), `zs-plane` (ZAB-68's done check read), NotebookLM, `zs-slack` (exists, not posted to), `agent-browser`, `ego-browser`.
- **ZS Vault:** keys are present for Kie.ai, FAL, ElevenLabs, DeepSeek, Firecrawl, Resend and Apify. I did not call them.

**No or partly:**
- **Paper MCP:** it failed because Paper.app was closed. I ran `open -a Paper` and port 29979 now answers (`paper-desktop 0.5.19`). Paper has to stay open, and this session's MCP client needs a reconnect (`/mcp`) or a new session. Paper is for our own design work only, not inside the canvas product.
- **Mishh Mashh `od`:** the source checkout fails (`@mish/contracts` not installed), and `od` on PATH is `/usr/bin/od` (octal dump). The packaged app's daemon CLI works. It offers `od media generate --surface image|video|audio`, `od media auth higgsfield` and `od media scaffold`, but needs the daemon started first.
- **premium-video-engine:** a private repo (`wiggdevin/premium-video-engine`), not cloned locally. It runs a `video.json` manifest through VoiceBox, b-roll and HyperFrames. VoiceBox (127.0.0.1:17493) is not running and MoneyPrinterTurbo is missing, so it cannot run as is. Reuse the manifest idea; Higgsfield audio replaces VoiceBox.
- **Grok Bot.app 1.1.0:** a Cursor-derived Electron app (`grokbot://` and `sand://` URL schemes). I found no CLI or MCP for other agents to call it. Agents reach it through Slack or the T3 relay.
- **OpenMausBot:** not installed. It is the "Mousebot" of the video. GitHub `milind-soni/OpenMausBot` is Apache-2.0, has 25.6k stars and released v0.1.170 on 2026-11-19. It reuses existing Claude, Codex and Grok CLI logins.
- **Kimi K3:** suspended for insufficient balance (matches the billing-lanes note). Skip it and do not recharge without Devin.
- **Activepieces MCP:** did not connect at session start. Not needed.
- **Instagram Edits MCP (`metapilot-native`):** on Alex's Mac, not this one.

## What beats the video briefs' suggestions

1. **Tella and VidIQ (new spend):** replace them with ffmpeg silence detection, whisper-cpp cuts and a HyperFrames render, all installed and free. Tella's MCP is included on every plan (the free trial too) and has `remove_silences`, but it only edits clips already inside Tella. Run it as a one-off comparison at most.
2. **Notion hooks database:** use a git-tracked `hooks.jsonl` plus Plane and NotebookLM. It is diffable, agents already read it, and it adds no tool.
3. **Sizzle's rebuilt-UI video:** build the scenes from our real canvas HTML with HyperFrames. It is Apache-2.0 and deterministic, which is the same idea without the vendor.
4. **Cody's UGC and static ads:** use Higgsfield `ad_multiplier_v2`, Marketing Studio, Seedance 2.5 and `elevenlabs_v4`. These are the same models on the subscription lane instead of Cody's metered tools at about $4-5 per ad. Kie.ai and FAL stay as fallbacks. The Airbyte-to-ClickHouse warehouse is not needed while ads are tabled. Keep his rule that agents read from a local store, not the ad APIs.
5. **Mousebot as the hub:** don't make it a dependency. It is a 0.1.x release, one review says its agent-to-agent handoff failed, and our approval gate (Slack plus Plane) already works. Install it only if the owner wants its calendar and mobile UI.
6. **Direct posting:** TikTok's API forces posts to private until an audit passes. Unaudited clients can serve at most 5 users per 24 hours, and review takes days to two weeks. Plan on draft, a person approves in Slack, then manual post in EGO Lite. After a one-account test, self-hosted Postiz (32 platforms, scheduling API) is the candidate scheduler; the Postiz Cloud plan listed at $29 per month needs spend approval. Check the Instagram business-account status first.
7. **Voice:** skip the ElevenLabs vault key (metered, not on the OK list). The same voices run inside Higgsfield on subscription credits.

## Recommended next steps

1. Run `npx hyperframes skills update`, then render one 9:16 test with whisper captions.
2. Run one real Higgsfield still (`nano_banana_2_1`, 1.5 credits) and one Seedance draft. Log the job IDs on ZAB-68.
3. Reconnect Paper MCP and build one cover from a zs-design reference.
4. Start the Mishh Mashh daemon only if the canvas needs `od media generate`. Otherwise call `higgsfield` directly.
5. Take the ZAB-68 done check as the acceptance test: each channel step names its tool, inputs, output, owner and approval, and one draft-to-approval run succeeds.
6. Devin decisions needed only for new paid tools (Tella, VidIQ, Postiz Cloud) and a Kimi recharge.

Sources: https://hyperframes.heygen.com/guides/hyperframes-vs-remotion , https://docs.postiz.com/public-api/introduction , https://developers.tiktok.com/docs/en/content-posting-api-reference-direct-post , https://www.tella.com/docs/mcp-server , https://aisuccesslabjuliangoldie.com/blog/openmausbot/ , https://github.com/milind-soni/OpenMausBot (all fetched 2026-11-19). The Postiz, TikTok and Tella details are from docs plus third-party guides, and the OpenMausBot review is a promotional blog.

Write a spec with: (1) the outcome and the bar (world-class quality, not generic AI slop; think top build-in-public founders and top motion-design studios), (2) the system: agents/roles and which model does what (play every model to its strength: Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5, GPT-6.1 Sol, GPT-6.2 Astra, Gemini 4 Carbon, Gemini 3.8 Flash, Grok, Kimi K3, DeepSeek V4.1 Flash, TypeSafe Jev), tools per step, data model, schedules, approval gates, learning loop, (3) feature list with priority, (4) a DONE definition: a 100-point weighted rubric of observable, testable criteria, each with the exact check/command/artifact that proves it, including REAL example outputs that must exist (e.g. rendered Day-1 video cut from real or test footage with captions and motion graphics, a week of scripts, a generated product/sales video, carousel/cover stills, an AEO page draft, warm and cold email drafts, a research digest, a populated content calendar, an analytics dashboard page) and a quality gate (blind multi-model judge scores, human-approval artefacts). The machine passes at 98/100. (5) explicit non-goals and risks. Be concrete about file paths under /Users/zero-suminc./projects/zs-agent-business/marketing-engine. Must respect the hard rules (no public posts/sends/new spend without a person).
