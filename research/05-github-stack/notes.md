# GitHub stack for the full build: research list

Researched 2026-11-17 for Devin's request: find the repos that can be put together into a working
prototype for test and experiment. After testing, we write our own plan and code. Every licence
is checked against the GitHub API, so we know which repos we can use as a base.

**Files:** `repos.md` (this list), `repos.csv` (spreadsheet), `repos.json` (all fields),
`raw/` (the research notes per area), `build_list.py` (merge, re-check and render).
This file (`notes.md`) is the hand-written head of `repos.md`; edit it here, not in `repos.md`.

**Rerun:** `python3 research/05-github-stack/build_list.py research/05-github-stack/raw` re-checks
every repo with `gh api` (about 6 minutes). `--render` rebuilds `repos.md` only.

**Method:** five research agents (canvas, video and 3D, websites and AEO, back office, platform
and agents) plus a gap search for Higgsfield-style canvases. Searches with `gh search repos`,
"open source alternative to X" lists and known projects. Nothing was cloned, starred or forked.

## How to read the licence classes
- **base:** MIT, Apache-2.0, BSD, ISC, MPL-2.0 for the whole repo, and no catch was found.
  We may copy, change and sell it. Keep the licence text and copyright notice.
- **base-core:** the core is MIT or Apache-2.0, but one folder (`ee/`, `enterprise/`, `pro/`) has
  commercial terms. Use the core; do not copy that folder.
- **test-only:** GPL and AGPL (copyleft), source-available (BSL, FSL, ELv2, Sustainable Use,
  custom), non-commercial model weights, or no licence file (all rights reserved). Run it in the
  prototype to learn; do not put its code in the product. A GPL tool that runs as a separate
  service (ComfyUI) can stay a service, but get a check before we sell anything built on it.
- **Model repos:** the licence shown is for the code. Weights often have other terms. Check the
  weights licence on the model card before a generated asset is sold.

## Top picks per part of the build

**Canvas (board and flow views):** keep Excalidraw and `@xyflow/react` (both MIT). Read
SamurAIGPT/Vibe-Workflow, ddcat-ai/open-ai-canvas and neuregex/freefield (all MIT) for the
Higgsfield-style node flow on top of an infinite canvas. BeatAPI/BeatDesign (Apache-2.0) and
clawnify/OpenDesign for AI design agents on a canvas. HBAI-Ltd/Toonflow-app (MIT) for the
storyboard flow. fabric.js or react-konva (MIT) if an artboard needs real image editing.
rembg (MIT) for background removal. yjs (MIT) if two people edit one board.

**Video, voice and 3D:** HyperFrames (Apache-2.0, already in house) for renders. OpenCut (MIT) as
a timeline editor. MoneyPrinterTurbo (MIT) as a reference for script → voice → captions → video.
whisperX (BSD-2) and faster-whisper (MIT) for captions. chatterbox (MIT) and kokoro (Apache-2.0)
for voice. Wan2.2, LTX-2 and LongCat-Video for local video generation (check weights).
TRELLIS.2 (MIT) and TripoSR for image-to-3D. three.js, react-three-fiber and model-viewer to show 3D.
InfiniteTalk and LatentSync for talking heads (test-only until the weights are checked).

**Websites and AEO:** Puck (MIT) as the visual page editor. Payload (MIT) as the CMS. Astro (MIT)
for fast static sites. elmohq/elmo (MIT) to track AI-answer citations. Unlighthouse (MIT) and
Lighthouse CI (Apache-2.0) for site audits. bolt.diy and open-lovable (MIT) for prompt-to-site.
Caddy (Apache-2.0) with on-demand TLS for customer domains. Webstudio (AGPL) and vercel/platforms
(no licence) are good to study, test-only.

**Back office:** cal.diy (MIT; this is the renamed calcom/cal.com) for booking. atomic-crm (MIT)
for a light CRM. Activepieces (MIT core) for automation. pipecat (BSD-2) and LiveKit Agents
(Apache-2.0) for a voice receptionist. react-email and MJML (MIT) for email templates. Trigger.dev
(Apache-2.0) for background jobs. Twenty (AGPL), Postiz (AGPL), listmonk (AGPL) and n8n (Sustainable
Use) are strong to test, but test-only.

**Platform and agents:** open-saas (MIT) as the SaaS starter: auth, Stripe, admin. better-auth (MIT)
for accounts and orgs. Vercel AI SDK (Apache-2.0) and Mastra (Apache-2.0 core) for agents.
LiteLLM and Langfuse (MIT core) for the model gateway and traces. assistant-ui and CopilotKit (MIT)
for the agent chat UI. MCP python-sdk, typescript-sdk and fastmcp for the MCP tools.

## Suggested prototype assembly (for test, not the product)
1. **Shell:** open-saas (MIT) with better-auth: sign-up, the three tiers in Stripe test mode, an
   admin page. Goal: see how much of the portal a starter gives us.
2. **Guided setup:** a Mastra or AI SDK agent behind assistant-ui asks the business questions and
   writes a brief. Goal: test the question flow and the brief format.
3. **Site draft:** the brief goes to bolt.diy or open-lovable, and the result loads into Puck for
   edits; Astro output, served by Caddy on a test subdomain. Goal: time from brief to an editable site.
4. **AEO:** elmo tracks citations for the test business; Unlighthouse audits the draft site.
5. **Booking and CRM:** cal.diy for the booking page; atomic-crm (or Twenty, test-only) for contacts;
   Activepieces sends the follow-up drafts to a person for approval.
6. **Canvas:** run Vibe-Workflow and freefield next to our Excalidraw + xyflow build to compare the
   flow UX; ComfyUI as a separate service for local image flows; OpenCut and HyperFrames for video.
7. **Agents and tools:** LiteLLM in front of the models, Langfuse for traces, MCP servers built with
   fastmcp for the canvas and business-brief tools.

All of this runs on test data. No real client data, no sends and no spend (BRIEF.md §6).

## Caveats and gaps
- **Weights (from agent memory, not checked):** LivePortrait, MuseTalk and SadTalker depend on
  non-commercial face models. F5-TTS weights are CC-BY-NC. FramePack and every Tencent Hunyuan
  model: the Tencent licence does not apply in the EU, UK or South Korea and has user limits.
  Wav2Lip weights are non-commercial. sam2 and BiRefNet weights are not checked.
- **Commercial catches:** Remotion and OpenVideo are free only for teams of about 3 or fewer.
  tldraw needs a paid key in production. Jaaz forbids changes by organisations. The Claude Agent
  SDK for TypeScript is under Anthropic's commercial terms (we already use Claude under them).
  Dify blocks multi-tenant hosting without permission. Open WebUI must keep its branding.
- **Moved or missing:** calcom/cal.com now redirects to calcom/cal.diy (MIT). The Autumn core
  repo and microsoft/agent-framework returned 404. Tempo and Rallly's old org were not found.
- **Archived (still listed for study):** xeronsh/KomaSlate, nhn/tui.image-editor, rhasspy/piper,
  tldraw/make-real, vercel/nextjs-subscription-payments.
- **Not pushed in 18 months:** 20 repos (for example litegraph.js, Drawflow, SadTalker, bolt.new,
  craft.js, papercups, crater). Kept only where they are still the standard or a useful reference.
- **No licence, run in a sandbox only:** wide-trace/open-higgsfield, SegFault42/HeliosGen (ships a
  prebuilt .dmg: build from source instead), xeronsh/KomaSlate. These are real source repos
  (checked for fake-star lures), but all rights are reserved.
- **Thin areas:** cold-email sending and AI receptionist searches found few strong open repos.
  Expect to build those parts ourselves on pipecat or LiveKit and a mail API.
