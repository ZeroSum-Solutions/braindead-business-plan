# Local inventory: what the marketing engine can use on this Mac today

Checked: 2026-11-19, on this Mac (M4 Max, 48 GB, macOS 26). Each row was verified with a command run in this session.
No secret values were read or printed. Higgsfield was checked with `account status`, `model list` and `generate cost` only (no job was created, so no credits were spent and no job ID exists yet).

## 1. Summary table

| Tool | Works | Evidence (command, short output) | Cost lane | Best use in the engine |
|---|---|---|---|---|
| Higgsfield CLI 1.2.2 | YES | `higgsfield account status` -> `devszerosum@gmail.com, ultra plan, 5476.34 credits`. `model list --json`: 45 image, 45 video, 13 3D, 10 audio, 3 data models | Subscription credits (first media route) | All generated stills, b-roll, avatar/UGC video, voice, music. Log job IDs on the ZAB ticket |
| Higgsfield cost probe | YES | `generate cost seedance_2_5 --prompt t --duration 5 --resolution 720p` -> `35 credits`; `nano_banana_2_1` -> `1.5`; `gpt_image_2_6` -> `0.25`. Seedance 2.5 has `draft` mode and `generate_audio` | Free to ask | Budget each run before it starts: about 156 Seedance 5 s clips, or thousands of stills, on the current balance |
| Higgsfield voices + audio models | YES | `higgsfield voices list` -> presets (Grady, Ainsley, Brielle, Holden, Arthur, Faye, Archie...). Models `elevenlabs_v4`, `elevenlabs_v4_turbo`, `elevenlabs_music_v2_5`, `seed_audio`, `inworld_text_to_speech`, `speech2text`, `clip_transcriber` | Subscription credits | Narration and music with no ElevenLabs key. `elevenlabs_v4` takes `--dialogue`, not `--prompt` (cost probe error said so) |
| Higgsfield video workflows | YES | `workflow list`: Cinema Studio 2.5/3.0/3.5/4.0, Marketing Studio (image, product shot), `ad_multiplier`, `ad_multiplier_v2`, `hf_mult_motion_control`, `hf_mult_replace_object` | Subscription credits | Ad variants and UGC/product ads (the Cody Schneider `/ugc` and `/static-ads` jobs) without Kie/FAL spend |
| HyperFrames CLI 0.9.70 (`npx hyperframes`) | YES | `npx --yes hyperframes --version` -> `0.9.70`; `doctor`: Chrome, ffmpeg 9.0.2, Docker running, whisper-cpp present (`/opt/homebrew/bin/whisper-cli`), 139 GB free. Fails: Kokoro TTS and MusicGen (optional). "2 HyperFrames skills out of date" | Free, local (Apache 2.0) | Deterministic captions, motion graphics, UI-rebuild scenes, 9:16 renders. The code-rendered half of every video |
| HyperFrames skills (`hyperframes*`, `media-use`, `general-video`) | YES (listed) | `~/.claude/skills/hyperframes-cli/SKILL.md` read; 9 hyperframes skills plus media-use, general-video | Free | Authoring rules. Run `npx hyperframes skills update` first (2 out of date) |
| `ffmpeg` / `ffprobe` 9.0.2, `yt-dlp` | YES | `ffmpeg -encoders` -> `libx264`, `h264_videotoolbox`, `hevc_videotoolbox`, `prores_videotoolbox`. `yt-dlp` at `/opt/homebrew/bin` | Free | Cuts, silence removal, loudness, hardware encode, reference download |
| premium-video-engine | PARTLY | Private repo `wiggdevin/premium-video-engine` (pushed 2026-10-13); not cloned under `~/projects`. Cloned shallow to scratchpad: `orchestrate.py` (video.json -> VoiceBox narration -> b-roll -> HyperFrames -> MP4) and `faceless_short.sh` | Free, local | Pattern for a manifest-driven pipeline. Needs a VoiceBox service at `127.0.0.1:17493` (`curl` -> `000`, not running) and a MoneyPrinterTurbo checkout (not present). Reuse the `video.json` manifest idea, not the stack |
| Mishh Mashh `od` (repo `~/projects/mish`) | PARTLY | Source `od` fails: `ERR_MODULE_NOT_FOUND @mish/contracts` (no `node_modules`, read-only repo). Packaged app works: `ELECTRON_RUN_AS_NODE=1 "/Applications/Mishh Mashh.app/Contents/MacOS/Mishh Mashh" ".../app/prebundled/daemon/daemon-cli.mjs" --help` lists `od media generate --surface image/video/audio`, `od media auth higgsfield`, `od media scaffold`, `od research search`, `od export` | Subscription (Higgsfield) via daemon | The media runtime ZAB's canvas calls over HTTP. Needs the daemon running (not running now). On PATH, `od` is `/usr/bin/od` (octal dump), not this tool |
| Paper MCP (`http://127.0.0.1:29979/mcp`) | YES after start | It was down because Paper.app was closed. `open -a Paper` -> port 29979 LISTEN; `POST initialize` -> `serverInfo paper-desktop 0.5.19`. `GET` returns 404 (normal) | Free (desktop app) | Our own design work: cover, carousel and thumbnail layouts. NOT inside the canvas product (ToS). This session's MCP client stayed disconnected: run `/mcp` reconnect, or start a new session. Paper must stay open |
| zs-design MCP | YES | `check_access`: refero, mobbin, 60fps, awwwards, zs-lib, 36 saved refs, 98 catalog entries OK. Top-level `gateway` flag false although "gateway HTTP 200" (cosmetic) | Free | Reference-first rule: every cover, carousel or page starts from a real reference |
| ZS Vault (`zsvault search`) | YES | Present (names only): `kie_ai_api_key`, `kie_ai_generation`, `fal_key`, `eleven_labs_api`, `elevenlabs`, `deepseek`, `firecrawl`, `resend`, `apify`, `higgsfield`. Absent: tella, vidiq, heygen, buffer, instantly, openrouter (only a PDF-unlock note) | n/a | Keys exist for the Kie and FAL fallbacks and for Resend (email send). Tella, VidIQ, HeyGen, any scheduler = not owned = new spend |
| ElevenLabs key | KEY PRESENT, not called | `eleven_labs_api` in vault. Not called (metered, not on the OK list in `billing-lanes.md` as read) | Metered, not on OK list | Skip. Use `elevenlabs_v4` inside Higgsfield instead (same voices, subscription lane) |
| Kie.ai / FAL | KEYS PRESENT, not called | `kie_ai_api_key`, `fal_key` in vault. Both are on the OK list ("second after Higgsfield") | Metered | Fallback only when Higgsfield lacks a model or is rate-limited |
| Grok Bot.app | PARTLY | `/Applications/Grok Bot.app` v1.1.0, bundle `com.anysphere.sand`, productName "Grok Bot desktop agent", URL schemes `grokbot://` and `sand://`. Not running. Support dir `~/Library/Application Support/Grok Bot` and `grok-bot-computer-use` | Subscription (Grok) | Human-facing agent hub. No documented CLI or MCP for other agents. Agents reach the bot through Slack (`zs-slack`) and T3 relay (see `~/.claude/docs/agents-reference.md`), not a direct call. `grok-subscription` is the scriptable lane |
| OpenMausBot (what the owner calls "OpenMouse") | NOT INSTALLED | Not on this Mac (`find` found nothing). GitHub `milind-soni/OpenMausBot`: Apache-2.0, 25,575 stars, release v0.1.170 published 2026-11-19 (`gh repo view`) | Free; uses existing Claude/Codex/Grok logins | The "Mousebot" of video vPQGXZMCkJU (spelled Mousebot in captions). See section 3 |
| Slack `zs-slack` | EXISTS | `~/bin/zs-slack` usage: `zs-slack <alerts\|prs\|bugs\|inbox> "msg"`. Not posted (no test noise) | Free | Approval requests and status to #agent-inbox; the human-approval step of every post |
| Plane `zs-plane` | YES | `zs-plane next` -> `project ZAB`; `zs-plane show ZAB-68` -> state Todo, "Done when each channel step names its tool, inputs, output, owner and approval requirement, and a controlled draft-to-approval run succeeds" | Free | Tickets, done checks, job-ID logging. ZAB-68's done check is the engine's acceptance test |
| NotebookLM CLI | YES | `notebooklm -p devszerosum list` returned the notebook table | Free | Research store; add the four video briefs and the final audit as sources |
| TypeSafe Jev | YES | `jev_list_models` -> `jev-latest` (2026-10-22), `jev-preview`. zs-design reports `jev key present` | Free tier lane | Hook scoring, pillar routing, claim-vs-evidence check, and visual QA of rendered frames (`images`) |
| Claude models | YES | `claude -p --model fable` -> `OK`, resolved to `claude-fable-5-2`; `--model opus` -> OK; `--model claude-haiku-5-5` -> OK. (Sonnet 5.5 is this session's model) | Max subscription | Fable 5.2: plan and done-definition. Opus 5.5: scripts, design, review. Sonnet/Haiku: bulk drafts, triage |
| GPT-6.1 Sol | YES | `codex exec --skip-git-repo-check -m gpt-6.1-sol` -> `OK` | Codex subscription | Independent review of Claude-built code; script critique |
| GPT-6.2 Astra | YES | `codex exec --skip-git-repo-check -m gpt-6.2-astra` -> `OK` (34,807 tokens of overhead for a one-word answer) | Codex subscription (on request only) | Planning and done-definition with Fable (owner asked for it) |
| Gemini 4 Carbon | YES | `agy -p='Reply with the single word OK' --model gemini-4-carbon-high` -> `OK` | Gemini Ultra subscription | Third-family review; text only |
| Grok (`grok-subscription`) | YES | `grok-subscription -p "..."` -> `OK` | SuperGrok subscription | Trend and X-side research; contrarian hook ideas |
| DeepSeek (`codex-deepseek`) | YES | `codex-deepseek exec --skip-git-repo-check` -> `OK` (model `deepseek-flash`) | Metered, OK list | Bulk mechanical generation: 30 hook variants, caption batches |
| Kimi K3 | NO | `kimi-k3 --oneshot` -> `provider.api_error: account ... suspended due to insufficient balance` (matches the 2026-09-10 note in billing-lanes) | Metered, suspended | Skip. Do not recharge without Devin |
| Browsers | YES | `agent-browser` at `/opt/homebrew/bin`, `ego-browser` at `~/.local/bin`, `tailscale` at `~/bin` | Free | EGO Lite for logged-in posting screens; agent-browser for QA of pages |
| Instagram Edits MCP `metapilot-native` | NO (other Mac) | Connected on Alex's Mac, not this one | Free | The `cut-build-video` skill depends on it. On this Mac use HyperFrames + ffmpeg instead |
| Activepieces MCP | NO | Failed to connect at session start (ECONNREFUSED) | n/a | Not needed; skip |

## 2. Gotchas found while checking

1. `od` on PATH is `/usr/bin/od` (octal dump). Use the packaged-app command above or put a wrapper in `~/bin` (ticket work, not done here).
2. Paper MCP failure cause: Paper.app was closed (port 29979 only listens while it runs). Fix: `open -a Paper`. I started it. A running Claude session must reconnect the server.
3. `codex exec` outside a trusted dir needs `--skip-git-repo-check`. `agy -p` needs `-p='text'` form (it swallowed `--model` as the prompt otherwise).
4. Higgsfield `elevenlabs_v4` needs `--dialogue`. `generate cost` catches parameter errors for free: run it before every real job.
5. VoiceBox (`127.0.0.1:17493`) and MoneyPrinterTurbo are not running or present, so premium-video-engine cannot run as is. Higgsfield audio replaces VoiceBox.
6. Kimi K3 is suspended (billing). Kokoro TTS and MusicGen are not installed (optional fallbacks).
7. HyperFrames reports 2 skills out of date. Run `npx hyperframes skills update`.

## 3. Web research (sources and dates)

- OpenMausBot is the project the video calls "Mousebot". GitHub `milind-soni/OpenMausBot`: Apache-2.0, 25,575 stars, latest release v0.1.170 on 2026-11-19 (checked with `gh repo view`). A review (published 2026-08-27, promotional blog by a course seller) says it reuses existing Claude/Codex/Grok CLI logins, stores data locally, gets 500+ app connectors through Composio, and failed an agent-to-agent tag test: https://aisuccesslabjuliangoldie.com/blog/openmausbot/ . Other coverage: https://www.scriptbyai.com/openmausbot-grok-bot-alternative/ , https://andrew.ooo/posts/openmausbot-review-open-source-grok-bot-alternative/ .
- HyperFrames vs Remotion (HeyGen's own guide, so biased): Apache 2.0, HTML/GSAP, local + HeyGen cloud + Cloud Run + Lambda; Remotion has a custom licence (paid above three people) and a more mature Lambda story: https://hyperframes.heygen.com/guides/hyperframes-vs-remotion
- Postiz (open source, AGPL per one listing, self-host): 32 platforms including TikTok, Instagram, YouTube, X, LinkedIn; `schedule` or `now` post types; 90 create-post calls per hour self-hosted: https://docs.postiz.com/public-api/introduction . Cloud Standard plan listed at $29 per month with 5 channels (third-party page checked 2026-11-09): https://enterprisedna.co/directories/open-source/postiz . A listing also describes a Postiz agent CLI: https://www.sourcepulse.org/projects/30612985
- TikTok Content Posting API: unaudited API clients can post only as private, 403 `unaudited_client_can_only_post_to_private_accounts`, at most 5 users per 24 h until an audit passes (review takes days to two weeks): https://developers.tiktok.com/docs/en/content-posting-api-reference-direct-post and https://developers.tiktok.com/docs/en/content-sharing-guidelines . Postiz says the same: https://docs.postiz.com/providers/tiktok
- Tella MCP (`https://api.tella.com/mcp`): API, webhooks and MCP included on every plan including the free trial; tools include `remove_silences` (800/500/300 ms modes) and `remove_fillers`; it edits footage already in a Tella workspace, it does not generate video: https://www.tella.com/docs/mcp-server , https://www.tella.com/agents/instinct , changelog entry 2026-07-10.

## 4. What beats the video briefs' suggestions

| Brief suggests | Better here | Why |
|---|---|---|
| Louise: Tella MCP for cuts and silence removal (new vendor) | ffmpeg `silencedetect` plus whisper-cpp transcript cuts, rendered through HyperFrames. Tella's free trial is fine for one comparison test | Already installed, no new account, scriptable and testable offline. Tella only edits clips inside Tella |
| Louise: Notion databases for hooks and outliers | A git-tracked `hooks.jsonl` in this repo plus Plane tickets and NotebookLM | Diffable, no new tool, the agents already read it. Notion is optional |
| Sizzle/Hyper Agent: rebuild the product UI as a stylised canvas | HyperFrames compositions built from our real canvas UI (HTML) plus Paper layouts. Same result, no vendor | HyperFrames renders HTML to MP4 deterministically; our canvas is already HTML |
| Cody Schneider: ElevenLabs voice clone, Seedance avatar via metered tools; $4-5 per UGC ad | Higgsfield `ad_multiplier_v2`, Marketing Studio, `seedance_2_5` (35 credits for a 5 s 720p clip with audio), `elevenlabs_v4` | Same models on the subscription lane, so no per-call bills. Kie/FAL stay as fallback |
| Cody: Airbyte to ClickHouse warehouse; ad API write-only | Not needed at launch. Ads are tabled (BRIEF). Keep the rule: agents read only from a local `metrics/` store, never the platform APIs | Warehouse is for paid spend we do not have |
| Mousebot as the agent hub | Do not adopt it as a dependency. Keep the existing lane: Claude Code and Codex, T3, `zs-plane`, `zs-slack`. Install OpenMausBot only if the owner wants its calendar and mobile UI | It is 0.1.x, agent-to-agent handoff failed in a review, and our approval gate is Slack and Plane, which already work |
| Direct posting from an agent | Draft package to #agent-inbox, a person approves, then post by hand in EGO Lite, or via Postiz after a one-account test | TikTok blocks public posting until an audit. Instagram needs a business account for API publishing. Approval is the hard rule anyway |

## 5. Gaps and next steps

1. Run `npx hyperframes skills update`; render one 9:16 test (captions + whisper-cpp transcript) to prove the local path.
2. Probe a real Higgsfield job: one `nano_banana_2_1` still (1.5 credits) and one `seedance_2_5` draft; record job IDs.
3. Reconnect Paper MCP in the next session (`/mcp`) and build one cover layout in Paper, with a zs-design reference first.
4. Start the Mishh Mashh daemon only if the canvas needs `od media generate`; otherwise call `higgsfield` directly.
5. Decide on a scheduler (needs spend approval if Postiz Cloud; self-hosted Postiz needs Docker, which is running). Check Instagram business-account status first.
6. Ask Devin only for: new paid tools (Tella, VidIQ, Postiz Cloud) and recharging Kimi.
