# Mousebot / "OpenMouse" research: what it is, whether we use it

Written 2026-11-19 by a research subagent for ZAB-68 (marketing machine). Nothing was installed. Only
read-only commands ran (`gh api`, `npm view`, crawl4ai, WebFetch, `ls`, `plutil`).
Source brief: `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/video-briefs/2026-11-19-zs-agent-business-yt-vpqgxzmckju.md`.

## 1. Verdict in five lines

1. The project is **OpenMausBot** (brand "MausBot", formerly "OpenGrokBot"). "Mousebot" is the video captions' spelling and
   "OpenMouse" is the owner's guess. "Maus" is German for mouse. Repo: `https://github.com/milind-soni/OpenMausBot`. Site: `https://mausbot.com` (also `openmausbot.com`).
2. It is real, active and popular: Apache-2.0, 25,576 stars, 3,619 forks, pushed 2026-11-19, release v0.1.170 on 2026-11-19 (about 170 releases in 100 days).
3. It can run our marketing agents (schedules, group chats, a Chief of Staff bot, skills, MCP, headless CLI), but it is **v0.1.x, ships unattended
   auto-updates, defaults every bot to Full access, and has no OS sandbox**. That conflicts with our "a person approves every post, send and spend" rule unless we
   tighten it by hand.
4. It does **not** beat Claude Code + launchd + the Plane queue as the engine. Our stack already has the video/image skills, billing guards, hooks and audit trail.
5. **Recommended role: optional phone and approval cockpit, pilot only, after the core pipeline runs. Not the scheduler, not the orchestrator, not on the critical path for Day 1 (Mon 2026-11-23).** Mine its free MIT playbooks now.

## 2. Identity and facts (checked 2026-11-19)

| Fact | Value | Source |
|---|---|---|
| Name | OpenMausBot / MausBot; formerly OpenGrokBot; org "Supamaus Software Private Limited" (trademark holder) | README, LICENSING.md |
| Repo | `milind-soni/OpenMausBot`, created 2026-08-11 | `gh api repos/milind-soni/OpenMausBot` |
| Stars / forks / open issues | 25,576 / 3,619 / 1,245 | same, 2026-11-19 |
| Licence | Apache-2.0, except `enterprise/` (source-available; production use needs a licence key; hosting for third parties needs a partner deal) | https://github.com/milind-soni/OpenMausBot/blob/main/LICENSING.md |
| Trademark | "OpenMausBot" and "MausBot" names and mascot are trademarks; a product built on it needs its own name | LICENSING.md |
| Last commit | 2026-11-19T08:43Z (merged PRs numbered past #6600; 553 PRs merged since 2026-11-12) | `gh api .../commits`, GitHub search |
| Latest release | v0.1.170, 2026-11-19T07:51Z. Assets: arm64 and x64 `.dmg`/`.zip`, Windows `.exe`, Ubuntu `.deb`/AppImage, `openmausbot-0.1.170.tgz` | `gh api .../releases/latest` |
| npm | `openmausbot@0.1.170`, Apache-2.0, one maintainer (`milindsoni`) | `npm view openmausbot` |
| Stack | TypeScript (62 MB), Electron + React 19 + Vite, Node 24+, pnpm | repo languages, README |
| Creator | Milind Soni (6,756 of the commits), about 5 other regular contributors | `gh api .../contributors` |
| Sponsors | boat.dev (cloud computers), ModelGo (inference) | README |
| Companion repos | `milind-soni/openmausbot-teams` (MIT, 106 stars, community playbooks), `milind-soni/openmausbot-releases` (signed macOS builds) | `gh search repos` |
| Lookalikes (avoid) | `OpenMausBot/OpenMausBot` (MIT, 11 stars, "download" repo), several forks and `-cn` copies. README warns of unrelated crypto tokens using the name. Install only from the `milind-soni` repo or npm. | `gh search repos openmausbot` |

Why the video briefs got it wrong: the auto-captions heard "Mousebot" and "mousebot.com" (really `mausbot.com`). The guest "Milind" is the real creator. "Top trending on
GitHub last week" is plausible; the repo is 3 months old, not new.

## 3. Install on macOS (not done; for the build phase)

Three routes, from the README and docs:

1. **Signed, notarized DMG** (Apple silicon): `https://github.com/milind-soni/OpenMausBot/releases/latest/download/OpenMausBot.dmg` (324 MB). Drag to Applications.
   The harness server is embedded. It needs at least one logged-in agent CLI (`claude`, `codex` or `grok`); they appear in the model picker.
2. **npm, terminal or server:** `npx openmausbot` or `npm i -g openmausbot`, then `openmausbot serve --no-open`. Phone options: `--tailscale`, `--lan`, `--public-url`
   (own cloudflared/Caddy), `--domain`, `--relay` (project relay, E2E encrypted) or `--tunnel` (project-run web address after `account login`).
3. **From source:** `git clone`, `pnpm install`, `pnpm dev:server` (127.0.0.1:8799), `pnpm dev` (5199), `pnpm dev:desktop`.
   VPS one-liner: `curl -fsSL .../deploy/install.sh | sudo sh -s -- --domain maus.example.com` (Ubuntu 22.04/24.04, 2 CPU, 4 GB). Also Docker (`compose.yaml`).

Prerequisites on this Mac: Node v24.22.1 and pnpm exist (mise shims). `openmausbot` and `opencode` are not installed. Tailscale.app and a `~/bin/tailscale` wrapper exist.
Disk: 139 GB free.

## 4. Architecture

- **Two processes.** A React app (port 5199) sends typed HTTP commands to a harness server on `127.0.0.1:8799` and folds one SSE stream. The harness owns every agent
  process. Drivers in `server/drivers/` normalise each provider's protocol (Claude stream-JSON, Codex JSON-RPC, ACP for others). The driver list includes
  Claude, Codex, Grok, Antigravity, Cerebras, Groq, Mistral, Ollama, OpenRouter, ModelGo, MiniMax, Pi, Meta/Muse, Kimi-style OpenAI-compatible endpoints and custom ACP engines. The site says "16 agent engines".
- **Models and billing.** Bots run the real `claude`, `codex` and `grok` CLIs under your own login, so it uses subscription lanes. Important code detail
  (`server/drivers/claude-billing.ts`): if `ANTHROPIC_API_KEY` is in the child environment, `claude -p` bills per token. On this Mac that variable is **unset** (checked), as are
  `ANTHROPIC_BASE_URL`, `OPENAI_API_KEY` and `XAI_API_KEY`. Keep it that way for any pilot. "Free anonymous OpenCode models" and "Antigravity" from the video are optional engines.
- **Computers.** Three per-bot options: cloud Linux desktop (Boat, **paid after trial**), isolated Local VM, or this computer through Cua Driver (MIT, bundled; needs macOS
  Accessibility and Screen Recording, opt-in). The built-in browser is Electron's Chromium driven by CDP.
- **Apps.** Composio (managed project service or your own `ak_` key) for Gmail, Slack, GitHub, Notion and hundreds more; any MCP server; AgentMail/AgentPhone/Telnyx cards for bot inboxes and numbers.
- **Routines and triggers.** Cron (5-field, IANA zone), weekday sets, intervals of 5 to 1,440 minutes, one-time, webhooks (local receiver on 127.0.0.1:8800), and
  Composio app events. Overlapping runs are skipped, not queued. "Checks" are plain code that run before any model call, so quiet ticks cost nothing. Routines made by teams arrive **paused**.
  Calendar view and run history exist. The scheduler only runs while the app/server is up (laptop sleep stops it unless on a server or Cloud plan).
- **Multi-agent.** Rooms with a Chief of Staff bot that hands out work (`coordinate_bots`), departments, group channels, "Auto" routing by a small decision model (Cloudflare Workers
  AI, **TypeSafe Jev** or OpenRouter, in `docs/decision-model.md`), parallel room jobs on by default. Peer-to-peer reliability is the weak spot: independent reviews report bot-to-bot tagging misfires, and issue #6404 asks for cross-audience coordination.
- **Skills and memory.** Per-bot `SOUL.md`, `MEMORY.md` and skills. The switch `claudeUserSkills` (off by default) makes Claude bots also load `~/.claude/skills`; `claudeUserMcp` (off) loads personal Claude Code MCP servers. Team packages are Markdown with YAML frontmatter (format in `openmausbot-teams/FORMAT.md`).
- **Control from outside.** `openmausbot mcp` (stdio MCP: list bots, read transcripts, create bots and channels, send work, wait, switch models, interrupt; **cannot** approve, delete, change credentials or touch computers).
  `openmausbot run "<bot>" "<job>" --json --export ./out` and `team apply team.yaml` for scripts and CI, with exit codes (0 done, 1 failed, 2 usage). Tokens are scoped, expiring and revocable.
- **Phone.** iOS and Android apps pair by QR code from Settings > Phone & devices. Routes: Tailscale, LAN, your own HTTPS, or the project's relay/tunnel. Known issues: #4127 (iPhone cannot enter a credential on a self-hosted server), #5144 (Headscale pairing).
- **Usage caps.** Daily/monthly dollar and token caps per server and per bot; on a subscription, cap tokens (docs/usage-caps.md). Not set by default.
- **Memory of state.** Everything lives in `~/.openmausbot` (transcripts as NDJSON, config, per-bot folders). Daily backups only on paid Cloud plans.

## 5. Security posture

Documented by the project (`SECURITY.md`, `docs/approval-levels.md`):
- Harness binds 127.0.0.1 only. Packaged builds allow anonymous loopback **reads**; changes need a per-launch desktop capability or a paired session. Any local OS user can read.
- **Every new bot and thread starts at Full access** (the engine's most permissive mode). In Full access, profile changes, routine actions, team setup, bot deletion and skill authoring
  apply without a second approval. Sends through connected apps (email, messages, posts, payments) follow a per-bot "Sending on your behalf" setting: "Ask every time" requires consent,
  "Send without asking" **or no setting at all** sends with no daily limit. Questions and missing credentials still reach you.
- No OS sandbox: agents run real CLIs with your privileges; a Full-access bot can read your Keychain-stored OpenMausBot session like any of your files.
- Secrets: the packaged desktop app uses an OS-encrypted store; `openmausbot setup`/server saves keys in a `0600` plaintext `config.json`; OpenCode provider keys, per-engine keys and MCP header values stay plaintext everywhere.
- Computer control (Cua) is opt-in, macOS Accessibility/Screen Recording based. Remote exposure options: tunnel, relay, Tailscale (Funnel for webhooks), LAN, your own proxy.
- Anonymous PostHog analytics, **on by default**, off in Settings > General.

Independent audit found in the repo (issue #4716, opened 2026-11-06 against v0.1.144; static review, partly "untested"; status of fixes not verified by me):
no backdoor, bundled keys or exfiltration hosts found. High items: Windows/AppImage updates lack a signature check; **unattended auto-install with no way to disable or pin updates**;
connected-app content passes in plaintext through a project-run Cloudflare Worker (managed Composio); Full access by default; Cloud sign-in lends the computer and copies `.env` files; an admin can open
a customer's Cloud session. Medium: broker check-in on every launch with no off switch, `@devs` sends a report with no confirmation, analytics on before consent, MCP servers inheriting other providers' keys, helper models sending room/email content to a second provider.
macOS updates do pass a real signature gate. No CVE or GitHub security advisory is published (`gh api .../security-advisories` returned none).

Fit with our hard rules (BRIEF.md section 6, AGENTS.md): to comply, any pilot needs: approval level **Ask for approval**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed
Composio, no `--tunnel`/`--relay`, no Cloud plan or Boat, no Antigravity or Cursor engine (our rule: they are human-driven GUI tools, never in an unattended loop), computer control off, usage caps set in tokens, no `ANTHROPIC_API_KEY`.
The unattended auto-updater is the one item we cannot turn off in the desktop app. A pinned npm run (`npx openmausbot@0.1.170`) avoids the Electron updater; whether it is fully update-free is **unverified**.

## 6. What is already on this Mac

| Check | Result |
|---|---|
| `/Applications`, `~/Applications` for mouse/maus | none. Only `Grok Bot.app` and `Tailscale.app` |
| Homebrew formulae/casks | `tailscale-app` only. Nothing for maus |
| `~/.openmausbot`, `~/Library/Application Support/*aus*`, `~/projects/*maus*`, Downloads | none |
| `openmausbot`, `opencode` on PATH | not found |
| launchd (`com.zs.*`, any maus/grok) | none for either |
| Docker | OrbStack running; only `cwtest-*` Chatwoot containers (unrelated, started minutes ago by another job). No maus containers |
| Tailscale | App installed; `~/bin/tailscale` wrapper present (1.102.2 per `tailscale version` output header) |

So the owner "started setting up" in the sense of reading about it: **no OpenMausBot artefact exists locally**. The installed bot app is xAI/Cursor's **Grok Bot.app**, not Maus.

## 7. Head-to-head for the marketing-engine job

Grok Bot.app facts (read locally): bundle `com.anysphere.sand`, display name "Grok Bot", `CFBundleShortVersionString` 1.1.0, Electron, team ID `DCNK4UB866`; Application Support folder
shows a sign-in (`desktop-status.json`: signedIn true, appVersion 0.79.4, last start 2026-11-14), not running now, no launchd job. I did not open the app, so its bots, routines and account are **unverified**.
xAI docs (https://docs.x.ai/grok-bot/get-started, fetched 2026-11-19): Bots work on one shared cloud computer per account, approval cards, saved-login Vault, routines (limits not listed), Team Bots,
requires cloud data storage. MausBot's own comparison claims up to 50 routines per bot and "Auto Review" approvals; treat as vendor claims.

| Criterion | Claude Code + launchd + Plane queue (today) | Grok Bot.app (installed) | OpenMausBot (not installed) |
|---|---|---|---|
| Cost / billing lane | Max OAuth, proxy lanes, guard hooks; no new spend | SuperGrok/X plan already held | Free app; model use rides the same Claude/Codex/Grok seats; Cloud $15/$49/$99 per month and Boat are **new spend** (ask) |
| Scheduling | launchd + `claude -p`; durable, survives app restarts; no calendar UI | Routines in cloud, run with laptop closed | Cron/webhook/app-event, calendar UI; stops when the app sleeps unless on a server |
| Multi-agent | Subagents, T3 graph, Workflow scripts; per-agent model routing already built | One shared computer; group chats of 2 to 6 bots | Chief of Staff, rooms, departments, per-bot model; peer coordination reported flaky |
| Video / image production | `higgsfield` CLI, hyperframes, media-use, general-video, ffmpeg skills; job IDs logged | None of these tools | Would have to call our CLIs through a bot shell; no native media pipeline |
| Approval of every public post and send | Hooks and Plane "Needs human"; Slack #agent-inbox; explicit | Approval cards, drafts without sending | Cards exist but **default is Full access and sends are not gated unless set** |
| Phone approval UX | Slack on phone only | iOS/Android apps | iOS/Android apps, QR pairing; some pairing bugs |
| Audit trail | Git, Plane comments, receipts, transcripts | In xAI's cloud | NDJSON transcripts in `~/.openmausbot` |
| Data location | Local plus our existing vendors | **Cloud storage required** | Local; optional third-party services (Composio worker, relay, analytics) |
| Stability | Our own; changes are logged and reviewed | Vendor product, v1.1.0 | v0.1.x, about 2 releases a day, auto-update with no off switch, 1,245 open issues |
| Fit for Day 1 (Mon 2026-11-23) | Ready | Ready but cloud-bound | Adds an unproven dependency 4 days out |

Where OpenMausBot is genuinely better than our stack: a single phone-and-desktop surface with approval cards, a drag calendar of routines with on/off toggles, org-chart view of bots,
per-bot memory, and a ready community catalogue of team playbooks. Those are UI and convenience gains, not capability gains.

## 8. Recommendation

**Role: optional approval cockpit and phone surface for the marketing machine. Pilot in the build phase, behind a decision gate. No role on the Day 1 critical path.**

1. **Engine stays ours.** Daily vertical video, AEO pages and email drafts run as headless Claude Code jobs on launchd, queued through ZAB tickets and `zs-plane`, with outputs in
   `marketing-engine/07-outputs/` and an approval card posted to `zs-slack inbox`. Nothing posts or sends without a person.
2. **Pilot (one ZAB ticket, time-boxed to Sat/Sun 2026-11-28/29 so it cannot block launch):** install the v0.1.170 signed DMG or pinned `npx openmausbot@0.1.170 serve --no-open --tailscale`,
   engines `claude` and `codex` only, with every setting in section 5 applied first. Build two bots only: a "Content Chief" that drives `openmausbot run` against our scripts, and a read-only "QA" bot. Prove:
   (a) a scheduled routine fires; (b) an approval card appears on the phone; (c) a send attempt is refused without a card; (d) no `api.anthropic.com` traffic and no `ANTHROPIC_API_KEY` in the child env; (e) token caps stop a runaway bot.
   Done when all five pass with command output, or the pilot is closed with the failing item named.
3. **Decision gate (about 2026-12-14):** keep it as the phone surface only if the pilot passed and the release cadence has not broken our config. If the auto-updater breaks a check, drop it; we lose nothing.
4. **Free wins now (no install):** read `openmausbot-teams` playbooks `100x-marketing` (campaign-sprint, experiment-review, positioning-brief) and `seo-growth` (content-brief, keyword-opportunity-map, technical-seo-triage), MIT licensed:
   https://github.com/milind-soni/openmausbot-teams. Port the ideas into our `.claude/skills` and `04-agents/`, keeping our voice rules.
5. **Not worth adopting:** Cloud plans, Boat cloud computers, managed Composio, local computer control, Antigravity/Cursor engines, the free anonymous OpenCode models for brand copy.
6. **Escalate to Devin only if** the pilot needs paid Cloud/Boat/Composio (new spend) or a client's data (not applicable here).

## 9. What beats the video brief, and why

- **Name and source:** the brief could not name the repo; it is `milind-soni/OpenMausBot`, Apache-2.0, with a real install path (Section 3). "Mousebot.com" is `mausbot.com`.
- **"Free, almost infinite usage" via Open Code free models and Antigravity:** poor fit. Anonymous free models are not our quality bar, and Antigravity is, per our own rule, a human-driven GUI tool that must not run unattended.
  Antigravity inside Maus also has open stall reports (#6136). Our Opus 5.5 / Sonnet 5.5 / Sol lanes with logged job IDs are stronger and already paid for.
- **"Replace a QA team with 10 parallel bots":** we already have `site-qa` and `agent-browser` fan-out, with verification. Ten Maus bots on one Max seat would draw the same quota pool as everything else we run, and `cswap` rotation does not know about them.
- **Publishing through Netlify:** unnecessary; we publish to our own sites. Hosted plan prices the host quoted ($15 or higher) are real ($15/$49/$99 a month on https://mausbot.com/pricing, 2026-11-19). The team plan ($40 base) is **unverified**; I did not open the Team tab.
- **One-click import from Grok Bot:** useful only if our installed Grok Bot.app holds bots worth moving; not checked.
- **Risk the video skips:** Full access by default, unattended auto-updates, project-run relay services, no sandbox. The video's "QR pairing" warning (do not show the code) is the only security note it gives.
- **Better method for the "agent inbox" idea:** our Plane "Needs human" state plus `zs-slack inbox` already gives an approval queue with an audit trail. The cockpit is a nicer surface, not a better mechanism.

## 10. Open questions (could not close without installing or opening apps)

1. Is the pinned npm run free of the Electron auto-updater? (Likely, unverified.)
2. Which of the #4716 audit items were fixed between v0.1.144 and v0.1.170?
3. What bots, routines and account does the installed Grok Bot.app hold? What are its routine limits on our plan?
4. Does the `claude` CLI spawned by Maus inherit our `cswap` seat and proxy settings the same way our terminals do? Does a 10-bot run trip Max limits?
5. Team plan price and what "Slack-like humans and bots" costs. Not needed for the pilot.

## 11. Sources (all fetched 2026-11-19)

- Repo and API: https://github.com/milind-soni/OpenMausBot (README, SECURITY.md, LICENSING.md, NOTICE, docs/headless-cli.md, mcp-server.md, approval-levels.md, routine-schedules.md, computer-use-integration.md, opencode-go.md, usage-caps.md, feature-flags.md, analytics.md, phone-relay-server.md, deploy-vps.md, multi-device.md, memory.md, server/drivers/claude-billing.ts). Via `gh api repos/milind-soni/OpenMausBot` and `/releases`, `/commits`, `/contributors`.
- Security audit issue: https://github.com/milind-soni/OpenMausBot/issues/4716 (opened 2026-11-06, one follow-up comment).
- Community playbooks: https://github.com/milind-soni/openmausbot-teams
- Package: https://www.npmjs.com/package/openmausbot (`npm view`)
- Site and pricing: https://mausbot.com/pricing ; comparison post https://mausbot.com/blog/grok-bot-vs-openmausbot (dated 2026-08-23, updated 2026-11-16; vendor source, treat claims about Grok Bot as biased)
- Listing: https://alternativeto.net/software/openmausbot/about/ ; roundup index via web search (aitoolly, bitdoze, inside.com.tw) used only to find the name; star counts there conflict, GitHub API is authoritative
- xAI Grok Bot: https://docs.x.ai/grok-bot/get-started
- Local: `/Applications/Grok Bot.app/Contents/Info.plist`, `~/Library/Application Support/Grok Bot/desktop-status.json`, `~/.claude/billing-lanes.md`, `~/AGENTS.md`
- Raw copies of the docs read are in the session scratchpad (`.../scratchpad/maus/`), not kept in the repo.
