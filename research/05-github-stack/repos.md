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

## Counts

354 repos. 256 base, 12 base-core, 86 test-only. 182 are MIT (base or base-core).

| Area | Repos | Base | Base-core | MIT | Test-only |
|---|---|---|---|---|---|
| Canvas and media workflows | 77 | 57 | 1 | 45 | 19 |
| Video, voice, avatars and 3D | 77 | 57 | 0 | 32 | 20 |
| Websites, CMS and AEO/SEO | 72 | 55 | 5 | 42 | 12 |
| Booking, CRM, email and automation | 59 | 26 | 3 | 21 | 30 |
| SaaS platform, agents and MCP | 69 | 61 | 3 | 42 | 5 |

## MIT log: free to use as a base

Every repo whose code we may copy, change and sell under MIT. Keep the copyright notice and
the licence text in anything we ship. Base-core rows: use the core, not the named folder.

**Canvas and media workflows** (45): [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw), [OpenCut-app/OpenCut](https://github.com/OpenCut-app/OpenCut), [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE) (core), [pixijs/pixijs](https://github.com/pixijs/pixijs), [xyflow/xyflow](https://github.com/xyflow/xyflow), [fabricjs/fabric.js](https://github.com/fabricjs/fabric.js), [danielgatis/rembg](https://github.com/danielgatis/rembg), [yjs/yjs](https://github.com/yjs/yjs), [HBAI-Ltd/Toonflow-app](https://github.com/HBAI-Ltd/Toonflow-app), [plait-board/drawnix](https://github.com/plait-board/drawnix), [konvajs/konva](https://github.com/konvajs/konva), [puckeditor/puck](https://github.com/puckeditor/puck), [ostris/ai-toolkit](https://github.com/ostris/ai-toolkit), [retejs/rete](https://github.com/retejs/rete), [projectstorm/react-diagrams](https://github.com/projectstorm/react-diagrams), [jagenjo/litegraph.js](https://github.com/jagenjo/litegraph.js), [SVG-Edit/svgedit](https://github.com/SVG-Edit/svgedit), [nhn/tui.image-editor](https://github.com/nhn/tui.image-editor), [plasmicapp/plasmic](https://github.com/plasmicapp/plasmic), [antvis/X6](https://github.com/antvis/X6), [konvajs/react-konva](https://github.com/konvajs/react-konva), [jerosoler/Drawflow](https://github.com/jerosoler/Drawflow), [mcmonkeyprojects/SwarmUI](https://github.com/mcmonkeyprojects/SwarmUI), [ZhengPeng7/BiRefNet](https://github.com/ZhengPeng7/BiRefNet), [viliusle/miniPaint](https://github.com/viliusle/miniPaint), [D3voz/openjutsu](https://github.com/D3voz/openjutsu), [scaleflex/filerobot-image-editor](https://github.com/scaleflex/filerobot-image-editor), [ddcat-ai/open-ai-canvas](https://github.com/ddcat-ai/open-ai-canvas), [chrisjpatty/flume](https://github.com/chrisjpatty/flume), [neuregex/freefield](https://github.com/neuregex/freefield), [mrslimslim/gpt-image-canvas](https://github.com/mrslimslim/gpt-image-canvas), [higgsfield-ai/cli](https://github.com/higgsfield-ai/cli), [SamurAIGPT/Vibe-Workflow](https://github.com/SamurAIGPT/Vibe-Workflow), [excalidraw/excalidraw-room](https://github.com/excalidraw/excalidraw-room), [Anil-matcha/Open-AI-Design-Agent](https://github.com/Anil-matcha/Open-AI-Design-Agent), [fancyboi999/Loomic](https://github.com/fancyboi999/Loomic), [vcmf/dim0](https://github.com/vcmf/dim0), [Xiangyu-CAS/codex-canvas](https://github.com/Xiangyu-CAS/codex-canvas), [clawnify/OpenDesign](https://github.com/clawnify/OpenDesign), [Gianluca-Improta/cinekive](https://github.com/Gianluca-Improta/cinekive), [clawnify/OpenStudio](https://github.com/clawnify/OpenStudio), [TechBeme/open-higgsfield](https://github.com/TechBeme/open-higgsfield), [p4inz-code/kanvaz](https://github.com/p4inz-code/kanvaz), [opencanvasai/OpenCanvas](https://github.com/opencanvasai/OpenCanvas), [AlbionaHoti/refgarden](https://github.com/AlbionaHoti/refgarden)

**Video, voice, avatars and 3D** (32): [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo), [mrdoob/three.js](https://github.com/mrdoob/three.js), [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp), [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber), [airbnb/lottie-web](https://github.com/airbnb/lottie-web), [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox), [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper), [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas), [ffmpegwasm/ffmpeg.wasm](https://github.com/ffmpegwasm/ffmpeg.wasm), [playcanvas/engine](https://github.com/playcanvas/engine), [SWivid/F5-TTS](https://github.com/SWivid/F5-TTS), [Zulko/moviepy](https://github.com/Zulko/moviepy), [microsoft/TRELLIS](https://github.com/microsoft/TRELLIS), [microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2), [rhasspy/piper](https://github.com/rhasspy/piper), [playcanvas/supersplat](https://github.com/playcanvas/supersplat), [pmndrs/drei](https://github.com/pmndrs/drei), [meituan-longcat/LongCat-Video](https://github.com/meituan-longcat/LongCat-Video), [mutonby/openshorts](https://github.com/mutonby/openshorts), [RayVentura/ShortGPT](https://github.com/RayVentura/ShortGPT), [VAST-AI-Research/TripoSR](https://github.com/VAST-AI-Research/TripoSR), [Anil-matcha/AI-Youtube-Shorts-Generator](https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator), [mifi/editly](https://github.com/mifi/editly), [midrender/revideo](https://github.com/midrender/revideo), [sparkjsdev/spark](https://github.com/sparkjsdev/spark), [mkkellogg/GaussianSplats3D](https://github.com/mkkellogg/GaussianSplats3D), [donmccurdy/glTF-Transform](https://github.com/donmccurdy/glTF-Transform), [VAST-AI-Research/TripoSG](https://github.com/VAST-AI-Research/TripoSG), [LottieFiles/dotlottie-web](https://github.com/LottieFiles/dotlottie-web), [xzdarcy/react-timeline-editor](https://github.com/xzdarcy/react-timeline-editor), [ClipsAI/clipsai](https://github.com/ClipsAI/clipsai), [ievgennaida/animation-timeline-control](https://github.com/ievgennaida/animation-timeline-control)

**Websites, CMS and AEO/SEO** (42): [abi/screenshot-to-code](https://github.com/abi/screenshot-to-code), [strapi/strapi](https://github.com/strapi/strapi) (core), [withastro/astro](https://github.com/withastro/astro), [TryGhost/Ghost](https://github.com/TryGhost/Ghost), [payloadcms/payload](https://github.com/payloadcms/payload), [medusajs/medusa](https://github.com/medusajs/medusa) (core), [lissy93/web-check](https://github.com/lissy93/web-check), [firecrawl/open-lovable](https://github.com/firecrawl/open-lovable), [stackblitz-labs/bolt.diy](https://github.com/stackblitz-labs/bolt.diy), [decaporg/decap-cms](https://github.com/decaporg/decap-cms), [stackblitz/bolt.new](https://github.com/stackblitz/bolt.new), [keystonejs/keystone](https://github.com/keystonejs/keystone), [BuilderIO/builder](https://github.com/BuilderIO/builder), [prevwong/craft.js](https://github.com/prevwong/craft.js), [Nutlope/llamacoder](https://github.com/Nutlope/llamacoder), [sanity-io/sanity](https://github.com/sanity-io/sanity), [arthelokyo/astrowind](https://github.com/arthelokyo/astrowind), [Pagefind/pagefind](https://github.com/Pagefind/pagefind), [unlayer/react-email-editor](https://github.com/unlayer/react-email-editor), [harlan-zw/unlighthouse](https://github.com/harlan-zw/unlighthouse), [hunvreus/pagescms](https://github.com/hunvreus/pagescms), [iamvishnusankar/next-sitemap](https://github.com/iamvishnusankar/next-sitemap), [Nutlope/self.so](https://github.com/Nutlope/self.so), [sveltia/sveltia-cms](https://github.com/sveltia/sveltia-cms), [Thinkmill/keystatic](https://github.com/Thinkmill/keystatic), [towfiqi/serpbear](https://github.com/towfiqi/serpbear), [usewaypoint/email-builder-js](https://github.com/usewaypoint/email-builder-js), [eliasdabbas/advertools](https://github.com/eliasdabbas/advertools), [harlan-zw/nuxt-seo](https://github.com/harlan-zw/nuxt-seo), [onvoyage-ai/gtm-engineer-skills](https://github.com/onvoyage-ai/gtm-engineer-skills), [unjs/unhead](https://github.com/unjs/unhead), [StJudeWasHere/seonaut](https://github.com/StJudeWasHere/seonaut), [yaojingang/GEOInflow](https://github.com/yaojingang/GEOInflow), [elmohq/elmo](https://github.com/elmohq/elmo), [ai-search-guru/getcito-worlds-first-open-source-aio-aeo-or-geo-tool](https://github.com/ai-search-guru/getcito-worlds-first-open-source-aio-aeo-or-geo-tool), [cxcscmu/AutoGEO](https://github.com/cxcscmu/AutoGEO), [mverab/eGEOagents](https://github.com/mverab/eGEOagents), [rubenmarcus/aeo.js](https://github.com/rubenmarcus/aeo.js) (core), [IamRamgarhia/All-In-One-Free-SEO-Tool](https://github.com/IamRamgarhia/All-In-One-Free-SEO-Tool), [alexpospekhov/searchstack-aeo](https://github.com/alexpospekhov/searchstack-aeo), [anyin-ai/aperture](https://github.com/anyin-ai/aperture), [hellowalt/aeo-radar](https://github.com/hellowalt/aeo-radar)

**Booking, CRM, email and automation** (21): [calcom/cal.diy](https://github.com/calcom/cal.diy), [novuhq/novu](https://github.com/novuhq/novu) (core), [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) (core), [activepieces/activepieces](https://github.com/activepieces/activepieces) (core), [temporalio/temporal](https://github.com/temporalio/temporal), [krayin/laravel-crm](https://github.com/krayin/laravel-crm), [resend/react-email](https://github.com/resend/react-email), [mjmlio/mjml](https://github.com/mjmlio/mjml), [nodemailer/nodemailer](https://github.com/nodemailer/nodemailer), [postalserver/postal](https://github.com/postalserver/postal), [botpress/botpress](https://github.com/botpress/botpress), [axllent/mailpit](https://github.com/axllent/mailpit), [hatchet-dev/hatchet](https://github.com/hatchet-dev/hatchet), [papercups-io/papercups](https://github.com/papercups-io/papercups), [surveyjs/survey-library](https://github.com/surveyjs/survey-library), [inovector/mixpost](https://github.com/inovector/mixpost), [vocodedev/vocode-core](https://github.com/vocodedev/vocode-core), [marmelab/atomic-crm](https://github.com/marmelab/atomic-crm), [bolna-ai/bolna](https://github.com/bolna-ai/bolna), [dennisklappe/CloudMeet](https://github.com/dennisklappe/CloudMeet), [clawnify/OpenSalon](https://github.com/clawnify/OpenSalon)

**SaaS platform, agents and MCP** (42): [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents), [langflow-ai/langflow](https://github.com/langflow-ai/langflow), [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers), [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT), [BerriAI/litellm](https://github.com/BerriAI/litellm) (core), [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills), [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI), [LibreChat-AI/LibreChat](https://github.com/LibreChat-AI/LibreChat), [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph), [CopilotKit/CopilotKit](https://github.com/CopilotKit/CopilotKit), [langfuse/langfuse](https://github.com/langfuse/langfuse) (core), [stanford-oval/storm](https://github.com/stanford-oval/storm), [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents), [ComposioHQ/composio](https://github.com/ComposioHQ/composio), [better-auth/better-auth](https://github.com/better-auth/better-auth), [openai/openai-agents-python](https://github.com/openai/openai-agents-python), [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk), [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai), [ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui), [wasp-lang/open-saas](https://github.com/wasp-lang/open-saas), [nextjs/saas-starter](https://github.com/nextjs/saas-starter), [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk), [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway), [assistant-ui/assistant-ui](https://github.com/assistant-ui/assistant-ui), [tambo-ai/tambo](https://github.com/tambo-ai/tambo), [VoltAgent/voltagent](https://github.com/VoltAgent/voltagent), [mcp-use/mcp-use](https://github.com/mcp-use/mcp-use), [anthropics/claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python), [vercel/next-forge](https://github.com/vercel/next-forge), [vercel/nextjs-subscription-payments](https://github.com/vercel/nextjs-subscription-payments), [ixartz/SaaS-Boilerplate](https://github.com/ixartz/SaaS-Boilerplate), [openai/openai-agents-js](https://github.com/openai/openai-agents-js), [punkpeye/fastmcp](https://github.com/punkpeye/fastmcp), [stripe/ai](https://github.com/stripe/ai), [docker/mcp-gateway](https://github.com/docker/mcp-gateway), [stripe-samples/subscription-use-cases](https://github.com/stripe-samples/subscription-use-cases), [resend/resend-mcp](https://github.com/resend/resend-mcp), [makerkit/nextjs-saas-starter-kit-lite](https://github.com/makerkit/nextjs-saas-starter-kit-lite), [EnesCinr/twitter-mcp](https://github.com/EnesCinr/twitter-mcp), [zhongweili/nanobanana-mcp-server](https://github.com/zhongweili/nanobanana-mcp-server), [useautumn/typescript](https://github.com/useautumn/typescript), [Insightful-Pipe/google-my-business-mcp-server](https://github.com/Insightful-Pipe/google-my-business-mcp-server)

## Other permissive licences (Apache-2.0, BSD, MPL-2.0, ISC)

Also free to use as a base. Apache-2.0 adds a patent grant and asks us to keep NOTICE
files and mark changed files. MPL-2.0 asks us to share changes to its own files only.

**Canvas and media workflows** (13): [nexu-io/open-design](https://github.com/nexu-io/open-design) (Apache-2.0), [penpot/penpot](https://github.com/penpot/penpot) (MPL-2.0), [invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI) (Apache-2.0), [onlook-dev/onlook](https://github.com/onlook-dev/onlook) (Apache-2.0), [GrapesJS/grapesjs](https://github.com/GrapesJS/grapesjs) (BSD-3-Clause), [facebookresearch/sam2](https://github.com/facebookresearch/sam2) (Apache-2.0), [vladmandic/sdnext](https://github.com/vladmandic/sdnext) (Apache-2.0), [toeverything/blocksuite](https://github.com/toeverything/blocksuite) (MPL-2.0), [silvia-odwyer/photon](https://github.com/silvia-odwyer/photon) (Apache-2.0), [diffusionstudio/core](https://github.com/diffusionstudio/core) (MPL-2.0), [BeatAPI/BeatDesign](https://github.com/BeatAPI/BeatDesign) (Apache-2.0), [whystrohm/shotkit](https://github.com/whystrohm/shotkit) (Apache-2.0), [Pointa-Labs/basehalf](https://github.com/Pointa-Labs/basehalf) (Apache-2.0)

**Video, voice, avatars and 3D** (25): [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) (Apache-2.0), [huggingface/diffusers](https://github.com/huggingface/diffusers) (Apache-2.0), [hpcaitech/Open-Sora](https://github.com/hpcaitech/Open-Sora) (Apache-2.0), [BabylonJS/Babylon.js](https://github.com/BabylonJS/Babylon.js) (Apache-2.0), [m-bain/whisperX](https://github.com/m-bain/whisperX) (BSD-2-Clause), [QwenAudio/CosyVoice](https://github.com/QwenAudio/CosyVoice) (Apache-2.0), [nari-labs/dia](https://github.com/nari-labs/dia) (Apache-2.0), [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2) (Apache-2.0), [Wan-Video/Wan2.1](https://github.com/Wan-Video/Wan2.1) (Apache-2.0), [lllyasviel/FramePack](https://github.com/lllyasviel/FramePack) (Apache-2.0), [zai-org/CogVideo](https://github.com/zai-org/CogVideo) (Apache-2.0), [theatre-js/theatre](https://github.com/theatre-js/theatre) (Apache-2.0), [Lightricks/LTX-Video](https://github.com/Lightricks/LTX-Video) (Apache-2.0), [Lightricks/LTX-2](https://github.com/Lightricks/LTX-2) (Apache-2.0), [hexgrad/kokoro](https://github.com/hexgrad/kokoro) (Apache-2.0), [MeiGen-AI/InfiniteTalk](https://github.com/MeiGen-AI/InfiniteTalk) (Apache-2.0), [google/model-viewer](https://github.com/google/model-viewer) (Apache-2.0), [kijai/ComfyUI-WanVideoWrapper](https://github.com/kijai/ComfyUI-WanVideoWrapper) (Apache-2.0), [bytedance/LatentSync](https://github.com/bytedance/LatentSync) (Apache-2.0), [nerfstudio-project/gsplat](https://github.com/nerfstudio-project/gsplat) (Apache-2.0), [hao-ai-lab/FastVideo](https://github.com/hao-ai-lab/FastVideo) (Apache-2.0), [ali-vilab/VACE](https://github.com/ali-vilab/VACE) (Apache-2.0), [genmoai/mochi](https://github.com/genmoai/mochi) (Apache-2.0), [ModelTC/LightX2V](https://github.com/ModelTC/LightX2V) (Apache-2.0), [vis-three/vis-three](https://github.com/vis-three/vis-three) (MPL-2.0)

**Websites, CMS and AEO/SEO** (18): [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) (Apache-2.0), [caddyserver/caddy](https://github.com/caddyserver/caddy) (Apache-2.0), [coollabsio/coolify](https://github.com/coollabsio/coolify) (Apache-2.0), [Dokploy/dokploy](https://github.com/Dokploy/dokploy) (Apache-2.0 core; not this part: a /proprietary folder may have other terms), [GoogleChrome/lighthouse](https://github.com/GoogleChrome/lighthouse) (Apache-2.0), [apify/crawlee](https://github.com/apify/crawlee) (Apache-2.0), [saleor/saleor](https://github.com/saleor/saleor) (BSD-3-Clause), [wandb/openui](https://github.com/wandb/openui) (Apache-2.0), [dyad-sh/dyad](https://github.com/dyad-sh/dyad) (Apache-2.0 core; not this part: src/pro is not open), [tinacms/tinacms](https://github.com/tinacms/tinacms) (Apache-2.0), [givanz/VvvebJs](https://github.com/givanz/VvvebJs) (Apache-2.0), [GoogleChrome/lighthouse-ci](https://github.com/GoogleChrome/lighthouse-ci) (Apache-2.0), [AnswerDotAI/llms-txt](https://github.com/AnswerDotAI/llms-txt) (Apache-2.0), [vercel-labs/coding-agent-template](https://github.com/vercel-labs/coding-agent-template) (Apache-2.0), [google/schema-dts](https://github.com/google/schema-dts) (Apache-2.0), [yaojingang/GEORank](https://github.com/yaojingang/GEORank) (Apache-2.0), [GEO-optim/GEO](https://github.com/GEO-optim/GEO) (Apache-2.0), [dodopayments/dualmark](https://github.com/dodopayments/dualmark) (Apache-2.0)

**Booking, CRM, email and automation** (8): [livekit/livekit](https://github.com/livekit/livekit) (Apache-2.0), [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) (BSD-2-Clause), [triggerdotdev/trigger.dev](https://github.com/triggerdotdev/trigger.dev) (Apache-2.0), [livekit/agents](https://github.com/livekit/agents) (Apache-2.0), [polarsource/polar](https://github.com/polarsource/polar) (Apache-2.0), [dograh-hq/dograh](https://github.com/dograh-hq/dograh) (BSD-2-Clause), [domainaware/parsedmarc](https://github.com/domainaware/parsedmarc) (Apache-2.0), [warmbly/warmbly](https://github.com/warmbly/warmbly) (Apache-2.0)

**SaaS platform, agents and MCP** (22): [mem0ai/mem0](https://github.com/mem0ai/mem0) (Apache-2.0), [agno-agi/agno](https://github.com/agno-agi/agno) (Apache-2.0), [OpenBMB/ChatDev](https://github.com/OpenBMB/ChatDev) (Apache-2.0), [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher) (Apache-2.0), [simstudioai/sim](https://github.com/simstudioai/sim) (Apache-2.0), [mastra-ai/mastra](https://github.com/mastra-ai/mastra) (Apache-2.0 core; not this part: ee/ folders (auth, agent-builder, editor) are enterprise), [PrefectHQ/fastmcp](https://github.com/PrefectHQ/fastmcp) (Apache-2.0), [vercel/ai](https://github.com/vercel/ai) (Apache-2.0), [vercel/chatbot](https://github.com/vercel/chatbot) (Apache-2.0), [maximhq/bifrost](https://github.com/maximhq/bifrost) (Apache-2.0), [traceloop/openllmetry](https://github.com/traceloop/openllmetry) (Apache-2.0), [Helicone/helicone](https://github.com/Helicone/helicone) (Apache-2.0), [boxyhq/saas-starter-kit](https://github.com/boxyhq/saas-starter-kit) (Apache-2.0), [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge) (Apache-2.0), [openlit/openlit](https://github.com/openlit/openlit) (Apache-2.0), [supabase/mcp](https://github.com/supabase/mcp) (Apache-2.0), [vercel/ai-elements](https://github.com/vercel/ai-elements) (Apache-2.0), [vercel/workflow](https://github.com/vercel/workflow) (Apache-2.0), [openmeterio/openmeter](https://github.com/openmeterio/openmeter) (Apache-2.0), [google/adk-js](https://github.com/google/adk-js) (Apache-2.0), [inngest/agent-kit](https://github.com/inngest/agent-kit) (Apache-2.0), [OpenRouterTeam/ai-sdk-provider](https://github.com/OpenRouterTeam/ai-sdk-provider) (Apache-2.0)

## Full list by area

Use: **base** = free to build on. **base-core** = free to build on outside the named folder.
**test-only** = run and learn from it; do not ship its code. Fit 5 = drop-in for our build.
Stars, last push and archived come from the GitHub API on 2026-11-17.

### Canvas and media workflows (77)

| Repo | Part | What it gives us | Licence | Use | Fit | Stars | Last push |
|---|---|---|---|---|---|---|---|
| [Mixar-AI/mixar-app](https://github.com/Mixar-AI/mixar-app) | 3D and moodboard | Blender-based AI 3D suite with agent, moodboard and layer painting. | GPL-3.0. GPL-3.0 copyleft. | test-only | 2 | 610 | 2026-11-16 |
| [vladmandic/sdnext](https://github.com/vladmandic/sdnext) | AI UI | All-in-one image and video generation web UI with many model backends. | Apache-2.0 | base | 2 | 7,380 | 2026-11-16 |
| [mcmonkeyprojects/SwarmUI](https://github.com/mcmonkeyprojects/SwarmUI) | AI UI | Modular Stable Diffusion UI with a ComfyUI backend, batch grids and API. | MIT | base | 2 | 4,792 | 2026-11-12 |
| [ddcat-ai/open-ai-canvas](https://github.com/ddcat-ai/open-ai-canvas) | AI canvas | Open infinite-canvas studio for AI film work: multimodal generation, storyboard, asset management, agent workflows. | MIT | base | 5 | 1,901 | 2026-11-18 |
| [BeatAPI/BeatDesign](https://github.com/BeatAPI/BeatDesign) | AI canvas | Local-first AI canvas and timeline driven by any MCP agent; pitched as a Higgsfield alternative. | Apache-2.0 | base | 5 | 366 | 2026-11-04 |
| [mrslimslim/gpt-image-canvas](https://github.com/mrslimslim/gpt-image-canvas) | AI canvas | Local AI image canvas built on tldraw. | MIT | base | 3 | 741 | 2026-08-27 |
| [Tenney95/AI-Canvas-tauri](https://github.com/Tenney95/AI-Canvas-tauri) | AI canvas | Free infinite canvas for AI short drama: scripts, storyboards, image/video generation, ComfyUI and MCP. | AI Canvas Tauri Source-Available License. Not OSI open source: reading and studying allowed, commercial redistribution, white-label and SaaS use forbidden. | test-only | 3 | 384 | 2026-11-18 |
| [vcmf/dim0](https://github.com/vcmf/dim0) | AI canvas | Real-time collaborative AI canvas with notes, mini-apps and agents on one board. | MIT | base | 3 | 209 | 2026-11-04 |
| [Xiangyu-CAS/codex-canvas](https://github.com/Xiangyu-CAS/codex-canvas) | AI canvas | Infinite-canvas plugin for Codex with separated layers and smear-to-edit masks. | MIT | base | 3 | 166 | 2026-11-04 |
| [Pointa-Labs/basehalf](https://github.com/Pointa-Labs/basehalf) | AI canvas | Folder-as-canvas AI whiteboard, mind map and BYOK generation studio for you and agents. | Apache-2.0 | base | 2 | 17 | 2026-11-13 |
| [fancyboi999/Loomic](https://github.com/fancyboi999/Loomic) | AI canvas agent | Chat-driven image and video generation on an infinite canvas, Lovart/Canva-AI alternative. | MIT | base | 4 | 322 | 2026-09-30 |
| [11cafe/jaaz](https://github.com/11cafe/jaaz) | AI canvas agent | Local multimodal creative assistant on an infinite canvas (Canva/Lovart style) with agent and image/video tools. | Jaaz Community/Commercial dual licence. API reports NOASSERTION. Free for individuals; organisations only unmodified for non-commercial use; modification, team hosting, redistribution need a paid licence. | test-only | 3 | 6,751 | 2026-03-02 |
| [nexu-io/open-design](https://github.com/nexu-io/open-design) | AI design agent | Local-first collaborative AI design workspace producing prototypes, websites, decks, motion. | Apache-2.0 | base | 3 | 108,169 | 2026-11-18 |
| [Anil-matcha/Open-AI-Design-Agent](https://github.com/Anil-matcha/Open-AI-Design-Agent) | AI design agent | Open design agent that generates images, video and layouts, Lovart/Krea-agent alternative. | MIT | base | 3 | 490 | 2026-10-01 |
| [invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI) | AI image canvas | Apache-licensed creative engine with a unified canvas, layers, masks, inpainting and node workflows. | Apache-2.0 | base | 4 | 29,112 | 2026-11-18 |
| [neuregex/freefield](https://github.com/neuregex/freefield) | AI media canvas | Open-source Higgsfield on ComfyUI: about 120 image, video, VFX and audio apps on open-weight models, with a web UI and server. | MIT | base | 5 | 1,560 | 2026-11-18 |
| [wide-trace/open-higgsfield](https://github.com/wide-trace/open-higgsfield) | AI media canvas | Next.js studio for image and video generation: one prompt bar, per-model settings, run history. | None (all rights reserved). No LICENSE file: all rights reserved. Study only. | test-only | 4 | 6,271 | 2026-09-17 |
| [SegFault42/HeliosGen](https://github.com/SegFault42/HeliosGen) | AI media canvas | Self-hosted generative AI desktop app, a Higgsfield/OpenArt/Freepik alternative (Next.js + desktop build). | None (all rights reserved). No LICENSE file: all rights reserved. Ships a prebuilt .dmg; run from source only, in a sandbox. | test-only | 3 | 3,429 | 2026-09-17 |
| [D3voz/openjutsu](https://github.com/D3voz/openjutsu) | AI media canvas | One-click character swap for videos, a local Higgsfield Genjutsu alternative on ComfyUI (Next.js app). | MIT | base | 3 | 2,456 | 2026-10-30 |
| [clawnify/OpenStudio](https://github.com/clawnify/OpenStudio) | AI media studio | AI image studio with gallery and node workflows on Preact, Hono and SQLite. | MIT | base | 3 | 73 | 2026-11-17 |
| [TechBeme/open-higgsfield](https://github.com/TechBeme/open-higgsfield) | AI media studio | Open Higgsfield alternative for image and video generation through Freepik, Gemini, Vertex and Vercel AI Gateway. | MIT | base | 3 | 50 | 2026-11-18 |
| [SamurAIGPT/Vibe-Workflow](https://github.com/SamurAIGPT/Vibe-Workflow) | AI node canvas | Node-based AI image and video pipeline builder, alternative to Weavy, Krea Nodes, Freepik Spaces and Flora. | MIT | base | 5 | 646 | 2026-09-17 |
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | AI node canvas | The standard node-graph engine for local image, video and 3D diffusion workflows with an HTTP/WebSocket API. | GPL-3.0. GPL-3.0: strong copyleft. Run it as a separate backend service; embedding its code would make our code GPL. | test-only | 4 | 147,407 | 2026-11-18 |
| [Comfy-Org/ComfyUI_frontend](https://github.com/Comfy-Org/ComfyUI_frontend) | AI node canvas | Official ComfyUI web frontend (Vue + LiteGraph fork) to study node UX and workflow JSON. | GPL-3.0. GPL-3.0 copyleft. | test-only | 3 | 2,133 | 2026-11-18 |
| [opencanvasai/OpenCanvas](https://github.com/opencanvasai/OpenCanvas) | AI node canvas | BYOK Higgsfield/Weavy/ComfyUI alternative with canvas and nodes. | MIT | base | 3 | 46 | 2026-07-22 |
| [HBAI-Ltd/Toonflow-app](https://github.com/HBAI-Ltd/Toonflow-app) | AI storyboard | Script, storyboard, character/scene assets, image and video generation on an infinite canvas with agents and MCP. | MIT | base | 4 | 22,138 | 2026-11-16 |
| [higgsfield-ai/cli](https://github.com/higgsfield-ai/cli) | Media provider | Official Higgsfield CLI for jobs and models; the API we already pay for. | MIT | base | 4 | 720 | 2026-10-22 |
| [xeronsh/KomaSlate](https://github.com/xeronsh/KomaSlate) (archived) | Storyboard | Local-first, non-destructive AI storyboard workspace with shot retakes and versions. | None (all rights reserved). No LICENSE file (NOTICE only): all rights reserved. Study only. | test-only | 4 | 414 | 2026-11-13 |
| [whystrohm/shotkit](https://github.com/whystrohm/shotkit) | Storyboard | Claude Code storyboard skill: a one-line brief or a footage folder becomes a shot board. | Apache-2.0 | base | 3 | 26 | 2026-11-16 |
| [ostris/ai-toolkit](https://github.com/ostris/ai-toolkit) | brand model training | LoRA training toolkit for brand-style and product models. | MIT | base | 2 | 12,656 | 2026-11-16 |
| [fabricjs/fabric.js](https://github.com/fabricjs/fabric.js) | canvas engine | Mature canvas object model with SVG import/export, filters and text; basis of many Canva-like editors. | MIT | base | 5 | 31,562 | 2026-11-17 |
| [konvajs/konva](https://github.com/konvajs/konva) | canvas engine | 2D canvas scene-graph framework for artboards, layers, transforms and export. | MIT | base | 5 | 14,996 | 2026-11-16 |
| [konvajs/react-konva](https://github.com/konvajs/react-konva) | canvas engine | React bindings for Konva to build artboard and design editors in JSX. | MIT | base | 5 | 6,448 | 2026-10-15 |
| [pixijs/pixijs](https://github.com/pixijs/pixijs) | canvas engine | Fast WebGL 2D renderer for heavy boards, effects and video layers. | MIT | base | 3 | 48,805 | 2026-11-17 |
| [yjs/yjs](https://github.com/yjs/yjs) | collaboration | CRDT library for multiplayer boards and flows. | MIT | base | 4 | 23,077 | 2026-11-16 |
| [penpot/penpot](https://github.com/penpot/penpot) | design editor | Full open-source Figma-like design tool; good source of design-file model and self-host option. | MPL-2.0 | base | 3 | 62,492 | 2026-11-18 |
| [xyflow/xyflow](https://github.com/xyflow/xyflow) | flow editor | React Flow and Svelte Flow node-graph libraries; our chosen flow view base. | MIT | base | 5 | 39,071 | 2026-11-17 |
| [retejs/rete](https://github.com/retejs/rete) | flow editor | Framework for visual programming and node editors with dataflow engine. | MIT | base | 3 | 12,318 | 2026-10-25 |
| [chrisjpatty/flume](https://github.com/chrisjpatty/flume) | flow editor | React node editor with typed ports and a logic runner. | MIT | base | 3 | 1,630 | 2026-04-12 |
| [projectstorm/react-diagrams](https://github.com/projectstorm/react-diagrams) | flow editor | React diagramming library with custom nodes and links. | MIT | base | 2 | 9,439 | 2025-04-03 |
| [jagenjo/litegraph.js](https://github.com/jagenjo/litegraph.js) | flow editor | Node graph engine and editor (ComfyUI's original base). | MIT | base | 2 | 8,185 | 2024-08-01 |
| [antvis/X6](https://github.com/antvis/X6) | flow editor | SVG/HTML diagram library with ports, groups and minimap. | MIT | base | 2 | 6,768 | 2026-11-13 |
| [jerosoler/Drawflow](https://github.com/jerosoler/Drawflow) | flow editor | Tiny dependency-free flow library. | MIT | base | 2 | 6,172 | 2024-10-19 |
| [viliusle/miniPaint](https://github.com/viliusle/miniPaint) | image editor | Browser image editor with layers, filters and effects. | MIT | base | 3 | 3,501 | 2026-11-09 |
| [scaleflex/filerobot-image-editor](https://github.com/scaleflex/filerobot-image-editor) | image editor | Embeddable crop, resize, filter and annotate image editor. | MIT | base | 3 | 1,932 | 2026-06-16 |
| [SVG-Edit/svgedit](https://github.com/SVG-Edit/svgedit) | image editor | Browser SVG editor for logo and vector tweaks. | MIT | base | 2 | 7,903 | 2026-08-05 |
| [silvia-odwyer/photon](https://github.com/silvia-odwyer/photon) | image editor | Rust/WASM image processing for fast in-browser filters. | Apache-2.0 | base | 2 | 3,916 | 2026-09-18 |
| [nhn/tui.image-editor](https://github.com/nhn/tui.image-editor) (archived) | image editor | Full-featured canvas image editor with filters. | MIT | base | 1 | 7,666 | 2023-11-20 |
| [Acly/krita-ai-diffusion](https://github.com/Acly/krita-ai-diffusion) | inpainting | Krita plugin for inpaint, outpaint and live painting through ComfyUI; reference for layer/mask flows. | GPL-3.0. GPL-3.0 copyleft. | test-only | 2 | 10,915 | 2026-11-06 |
| [danielgatis/rembg](https://github.com/danielgatis/rembg) | masking | Background removal tool and API; one-step cutouts for product shots. | MIT | base | 4 | 25,559 | 2026-11-06 |
| [facebookresearch/sam2](https://github.com/facebookresearch/sam2) | masking | Segment Anything 2 for click-to-mask selection in images and video. | Apache-2.0 | base | 4 | 20,182 | 2026-05-30 |
| [ZhengPeng7/BiRefNet](https://github.com/ZhengPeng7/BiRefNet) | masking | High-resolution segmentation for clean cutouts. | MIT | base | 3 | 4,422 | 2026-10-25 |
| [imgly/background-removal-js](https://github.com/imgly/background-removal-js) | masking | In-browser background removal. | AGPL-3.0. AGPL-3.0 network clause; commercial licence sold by IMG.LY. | test-only | 2 | 7,377 | 2025-07-18 |
| [karakeep-app/karakeep](https://github.com/karakeep-app/karakeep) | moodboard | Self-hostable bookmark-everything app with AI tagging, images and full-text search; reference-saving base. | AGPL-3.0. AGPL-3.0 network clause. | test-only | 3 | 30,667 | 2026-11-15 |
| [Gianluca-Improta/cinekive](https://github.com/Gianluca-Improta/cinekive) | moodboard | Local-first cinematic still archive with SigLIP semantic search over frames. | MIT | base | 3 | 111 | 2026-10-20 |
| [p4inz-code/kanvaz](https://github.com/p4inz-code/kanvaz) | moodboard | Offline infinite reference board for images, video, 3D and annotations. | MIT | base | 3 | 49 | 2026-11-16 |
| [linkwarden/linkwarden](https://github.com/linkwarden/linkwarden) | moodboard | Collaborative bookmark manager that archives pages. | AGPL-3.0. AGPL-3.0 network clause. | test-only | 2 | 20,468 | 2026-11-18 |
| [AlbionaHoti/refgarden](https://github.com/AlbionaHoti/refgarden) | moodboard | Spatial reference explorer with source-linked collections. | MIT | base | 2 | 37 | 2026-09-19 |
| [clawnify/OpenDesign](https://github.com/clawnify/OpenDesign) | social template editor | Canva-like social graphics editor on Fabric.js, Preact, Hono and SQLite. | MIT | base | 4 | 132 | 2026-11-17 |
| [shaongitbd/doory](https://github.com/shaongitbd/doory) | social template editor | Open Canva alternative editor. | Attribution Assurance License. API reports NOASSERTION. BSD-style with mandatory visible attribution (splash/banner naming the author) in binaries; not in the permissive list. | test-only | 3 | 2,775 | 2026-11-14 |
| [hyscaler/HyCanvas](https://github.com/hyscaler/HyCanvas) | social template editor | Self-hostable Canva alternative: graphics, slides, video, whiteboards, docs. | AGPL-3.0. AGPL-3.0: network use requires publishing source of modified versions. | test-only | 3 | 295 | 2026-11-18 |
| [polotno-project/polotno-studio-app](https://github.com/polotno-project/polotno-studio-app) | template editor | Desktop design editor with a built-in MCP server for agents; built on the commercial Polotno SDK. | None (all rights reserved). No LICENSE file; depends on the paid Polotno SDK, so treat as test-only. | test-only | 2 | 7 | 2026-11-12 |
| [diffusionstudio/core](https://github.com/diffusionstudio/core) | video compositing | Browser video compositing engine on WebCodecs for in-canvas timeline and export. | MPL-2.0 | base | 4 | 1,250 | 2025-11-18 |
| [OpenCut-app/OpenCut](https://github.com/OpenCut-app/OpenCut) | video editor | Open CapCut-style browser video editor; timeline UI reference. | MIT | base | 3 | 98,790 | 2026-09-24 |
| [puckeditor/puck](https://github.com/puckeditor/puck) | web builder | Visual editor for React; drag components onto pages for our website step. | MIT | base | 4 | 13,729 | 2026-11-17 |
| [onlook-dev/onlook](https://github.com/onlook-dev/onlook) | web builder | AI-first visual editor that edits real React/Tailwind code on a canvas. | Apache-2.0 | base | 3 | 27,254 | 2026-11-17 |
| [GrapesJS/grapesjs](https://github.com/GrapesJS/grapesjs) | web builder | Embeddable drag-and-drop web page and email template builder. | BSD-3-Clause | base | 3 | 26,419 | 2026-11-13 |
| [plasmicapp/plasmic](https://github.com/plasmicapp/plasmic) | web builder | Visual builder for React sites and apps. | MIT | base | 3 | 7,170 | 2026-11-17 |
| [webstudio-is/webstudio](https://github.com/webstudio-is/webstudio) | web builder | Open Webflow alternative visual site builder. | AGPL-3.0. AGPL-3.0 network clause. | test-only | 2 | 9,177 | 2026-11-18 |
| [silexlabs/Silex](https://github.com/silexlabs/Silex) | web builder | Online visual static-site builder. | AGPL-3.0 | test-only | 2 | 3,042 | 2026-11-13 |
| [excalidraw/excalidraw-mcp](https://github.com/excalidraw/excalidraw-mcp) | whiteboard agents | MCP app that lets an agent draw on Excalidraw with streaming. | None (all rights reserved). No LICENSE file in the repo, so rights are not granted; treat as test-only. | test-only | 4 | 5,689 | 2026-03-24 |
| [excalidraw/excalidraw-room](https://github.com/excalidraw/excalidraw-room) | whiteboard collab | Websocket room server for Excalidraw live collaboration. | MIT | base | 3 | 543 | 2024-07-12 |
| [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | whiteboard engine | Hand-drawn infinite whiteboard React component; our chosen board view base. | MIT | base | 5 | 135,894 | 2026-11-17 |
| [tldraw/tldraw](https://github.com/tldraw/tldraw) | whiteboard engine | Most polished infinite-canvas SDK with agent starter kits; strong alternative to Excalidraw. | tldraw licence (custom). Source-available: dev use free; production needs a paid or trial licence key and shows a watermark. Not OSI open source. | test-only | 3 | 51,471 | 2026-11-18 |
| [plait-board/drawnix](https://github.com/plait-board/drawnix) | whiteboard engine | All-in-one open whiteboard (mind map, flowchart, freehand) built on Plait. | MIT | base | 3 | 15,081 | 2026-09-08 |
| [toeverything/blocksuite](https://github.com/toeverything/blocksuite) | whiteboard engine | Editor toolkit with edgeless (infinite canvas) mode and CRDT collaboration. | MPL-2.0 | base | 3 | 6,092 | 2026-11-16 |
| [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE) | whiteboard engine | Notion plus Miro style workspace with edgeless canvas; reference for board UX. | MIT core; not this part: packages/backend and packages/common/native have their own licence | base-core | 2 | 74,619 | 2026-11-17 |

### Video, voice, avatars and 3D (77)

| Repo | Part | What it gives us | Licence | Use | Fit | Stars | Last push |
|---|---|---|---|---|---|---|---|
| [vis-three/vis-three](https://github.com/vis-three/vis-three) | 3d editor | Three.js-based framework with a visual scene editor. | MPL-2.0 | base | 2 | 392 | 2026-11-06 |
| [microsoft/TRELLIS](https://github.com/microsoft/TRELLIS) | 3d generation | Structured-latent image/text-to-3D with Gaussian, mesh and radiance outputs. | MIT | base | 5 | 14,338 | 2026-10-27 |
| [microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | 3d generation | Image-to-3D generating high-res textured PBR assets; newer than TRELLIS. | MIT | base | 5 | 12,983 | 2026-07-10 |
| [VAST-AI-Research/TripoSR](https://github.com/VAST-AI-Research/TripoSR) | 3d generation | Fast single-image to 3D mesh in under a second. | MIT | base | 4 | 7,419 | 2026-06-04 |
| [Tencent-Hunyuan/Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) | 3d generation | Hunyuan3D 2.0 image-to-3D shape and texture generation. | Tencent Hunyuan 3D Community Licence. Same territorial and MAU limits as 2.1. | test-only | 3 | 15,487 | 2025-10-28 |
| [facebookresearch/sam-3d-objects](https://github.com/facebookresearch/sam-3d-objects) | 3d generation | Meta SAM 3D: single-image object reconstruction to textured 3D. | SAM License (Meta). Custom Meta licence covering code and weights; read for commercial limits. | test-only | 3 | 7,695 | 2026-06-02 |
| [Tencent-Hunyuan/Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) | 3d generation | Open image-to-3D with PBR textures, high-quality meshes. | Tencent Hunyuan 3D 2.1 Community Licence. Code and weights: not valid in EU, UK, South Korea; MAU limit; use restrictions. | test-only | 3 | 4,479 | 2025-10-17 |
| [Stability-AI/stable-fast-3d](https://github.com/Stability-AI/stable-fast-3d) | 3d generation | Fast image-to-3D mesh with UVs and materials. | Stability AI Community Licence. Weights and code: free for research and for commercial use under USD 1M annual revenue; above that an enterprise licence is needed. | test-only | 3 | 1,940 | 2025-01-22 |
| [VAST-AI-Research/TripoSG](https://github.com/VAST-AI-Research/TripoSG) | 3d generation | Higher-quality image-to-3D shape generation with rectified flow. | MIT | base | 3 | 1,923 | 2025-04-18 |
| [nerfstudio-project/gsplat](https://github.com/nerfstudio-project/gsplat) | 3d reconstruction | CUDA Gaussian splat training library with permissive licence. | Apache-2.0 | base | 3 | 5,912 | 2026-09-19 |
| [graphdeco-inria/gaussian-splatting](https://github.com/graphdeco-inria/gaussian-splatting) | 3d reconstruction | Original 3D Gaussian Splatting training code. | Inria and MPII Gaussian-Splatting licence. Non-commercial research use only. | test-only | 2 | 24,498 | 2025-10-17 |
| [mrdoob/three.js](https://github.com/mrdoob/three.js) | 3d web | Standard WebGL/WebGPU 3D library. | MIT | base | 5 | 118,788 | 2026-11-18 |
| [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) | 3d web | React renderer for three.js; fits our React canvas. | MIT | base | 5 | 33,797 | 2026-10-21 |
| [pmndrs/drei](https://github.com/pmndrs/drei) | 3d web | Helper components for react-three-fiber (controls, loaders, staging). | MIT | base | 5 | 10,174 | 2026-11-17 |
| [google/model-viewer](https://github.com/google/model-viewer) | 3d web | Web component to show glTF models with AR; easiest 3D preview card. | Apache-2.0 | base | 5 | 8,345 | 2026-11-16 |
| [playcanvas/supersplat](https://github.com/playcanvas/supersplat) | 3d web | Browser editor for Gaussian splats (crop, clean, export). | MIT | base | 4 | 10,677 | 2026-11-17 |
| [sparkjsdev/spark](https://github.com/sparkjsdev/spark) | 3d web | Fast three.js Gaussian splat renderer. | MIT | base | 4 | 3,917 | 2026-10-20 |
| [donmccurdy/glTF-Transform](https://github.com/donmccurdy/glTF-Transform) | 3d web | JS/CLI toolkit to optimise, compress and edit glTF files on the server. | MIT | base | 4 | 2,085 | 2026-10-20 |
| [BabylonJS/Babylon.js](https://github.com/BabylonJS/Babylon.js) | 3d web | Full 3D engine with inspector and node material editor. | Apache-2.0 | base | 3 | 26,391 | 2026-11-17 |
| [playcanvas/engine](https://github.com/playcanvas/engine) | 3d web | WebGL/WebGPU game and 3D engine with an editor ecosystem and splat support. | MIT | base | 3 | 17,324 | 2026-11-18 |
| [mkkellogg/GaussianSplats3D](https://github.com/mkkellogg/GaussianSplats3D) | 3d web | three.js Gaussian splat viewer; older but common. | MIT | base | 3 | 2,970 | 2025-10-19 |
| [MeiGen-AI/InfiniteTalk](https://github.com/MeiGen-AI/InfiniteTalk) | avatars | Audio-driven talking video with unlimited length, built on Wan. | Apache-2.0 | base | 4 | 8,421 | 2026-05-22 |
| [bytedance/LatentSync](https://github.com/bytedance/LatentSync) | avatars | Diffusion lip-sync that dubs a video to new audio. | Apache-2.0 | base | 4 | 6,290 | 2025-06-20 |
| [KlingAIResearch/LivePortrait](https://github.com/KlingAIResearch/LivePortrait) | avatars | Animates a still portrait from a driving video; fast and efficient. | MIT (code). Code is MIT but it depends on InsightFace models that are non-commercial; replacing them is needed for commercial use. GitHub API shows NOASSERTION. | test-only | 3 | 19,523 | 2026-06-01 |
| [TMElyralab/MuseTalk](https://github.com/TMElyralab/MuseTalk) | avatars | Real-time lip-sync for talking-head video from audio. | MIT (code). Code MIT per LICENSE; weights and dependencies (whisper, dwpose, face-parse) have own terms. Last push Sep 2025. | test-only | 3 | 6,975 | 2025-09-26 |
| [Tencent-Hunyuan/HunyuanVideo-Avatar](https://github.com/Tencent-Hunyuan/HunyuanVideo-Avatar) | avatars | Audio-driven multi-character avatar video generation. | Tencent Hunyuan Community Licence. Not valid in EU, UK, South Korea; MAU and use limits. | test-only | 3 | 2,221 | 2025-12-16 |
| [OpenTalker/SadTalker](https://github.com/OpenTalker/SadTalker) | avatars | Single image plus audio to talking head. | Apache-2.0 (with third-party components). API shows NOASSERTION; file is Apache-2.0 except third-party components. Last push Jun 2024. | test-only | 2 | 14,211 | 2024-06-26 |
| [Rudrabha/Wav2Lip](https://github.com/Rudrabha/Wav2Lip) | avatars | Classic lip-sync model; still a baseline. | None (all rights reserved). API shows no licence; README says personal, research and non-commercial use only for the released weights. | test-only | 1 | 13,283 | 2025-06-22 |
| [ffmpegwasm/ffmpeg.wasm](https://github.com/ffmpegwasm/ffmpeg.wasm) | browser video | FFmpeg compiled to WebAssembly for in-browser transcoding, trimming and export. | MIT | base | 4 | 17,968 | 2026-09-29 |
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | captions | Fast CTranslate2 Whisper transcription, good default server-side STT. | MIT | base | 5 | 26,844 | 2026-11-12 |
| [m-bain/whisperX](https://github.com/m-bain/whisperX) | captions | Word-level timestamps and speaker diarisation on top of Whisper for caption timing. | BSD-2-Clause | base | 5 | 25,443 | 2026-11-12 |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | captions | C++ Whisper port for local or WASM transcription. | MIT | base | 4 | 55,280 | 2026-11-18 |
| [mltframework/shotcut](https://github.com/mltframework/shotcut) | desktop editor | Mature desktop video editor on the MLT engine; reference for features, not embeddable in a web app. | GPL-3.0. GPL-3.0 copyleft. | test-only | 1 | 15,717 | 2026-11-17 |
| [KDE/kdenlive](https://github.com/KDE/kdenlive) | desktop editor | KDE desktop non-linear editor on MLT; reference only. | GPL-3.0. GPL-3.0 copyleft. | test-only | 1 | 6,137 | 2026-11-18 |
| [lllyasviel/FramePack](https://github.com/lllyasviel/FramePack) | long video | Next-frame-section video generation that makes long clips on small VRAM. | Apache-2.0 | base | 4 | 17,362 | 2025-10-16 |
| [meituan-longcat/LongCat-Video](https://github.com/meituan-longcat/LongCat-Video) | long video | 13.6B model for text, image and video-continuation, built for minutes-long video. | MIT | base | 4 | 9,515 | 2026-11-15 |
| [SkyworkAI/SkyReels-V2](https://github.com/SkyworkAI/SkyReels-V2) | long video | Infinite-length video generation via autoregressive diffusion forcing; best fit for long video. | Skywork Community Licence. Repo has no standard LICENSE file; README points to Skywork Community License (commercial use allowed, with terms; check the weights card). | test-only | 4 | 7,820 | 2026-01-29 |
| [mutonby/openshorts](https://github.com/mutonby/openshorts) | long-to-clips | Self-hosted Opus Clip-style app: clips, captions, vertical reframe and posting. | MIT | base | 5 | 8,934 | 2026-11-18 |
| [Anil-matcha/AI-Youtube-Shorts-Generator](https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator) | long-to-clips | Cuts long videos into vertical shorts with LLM highlight picking and face-aware crop. | MIT | base | 4 | 6,210 | 2026-11-12 |
| [ClipsAI/clipsai](https://github.com/ClipsAI/clipsai) | long-to-clips | Python library that finds clips in long video and resizes to vertical with speaker tracking. | MIT | base | 3 | 575 | 2024-01-17 |
| [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | motion tooling | Renders After Effects Lottie animations in the browser. | MIT | base | 3 | 32,495 | 2025-09-01 |
| [LottieFiles/dotlottie-web](https://github.com/LottieFiles/dotlottie-web) | motion tooling | Lightweight dotLottie player (WASM, canvas) for animated assets in pages and canvas. | MIT | base | 3 | 951 | 2026-11-18 |
| [theatre-js/theatre](https://github.com/theatre-js/theatre) | motion tooling | Animation toolbox with a visual timeline editor for three.js and DOM, useful as a keyframe editor. | Apache-2.0 | base | 2 | 13,039 | 2024-08-14 |
| [huggingface/diffusers](https://github.com/huggingface/diffusers) | pipeline | Standard Python library to run Wan, LTX, CogVideoX, Hunyuan and image models. | Apache-2.0 | base | 5 | 34,937 | 2026-11-18 |
| [kijai/ComfyUI-WanVideoWrapper](https://github.com/kijai/ComfyUI-WanVideoWrapper) | pipeline | ComfyUI nodes for Wan, VACE, InfiniteTalk and more; common way to run these models. | Apache-2.0 | base | 4 | 6,818 | 2026-11-13 |
| [hao-ai-lab/FastVideo](https://github.com/hao-ai-lab/FastVideo) | pipeline | Inference and training acceleration framework for video diffusion models. | Apache-2.0 | base | 3 | 4,825 | 2026-11-17 |
| [ModelTC/LightX2V](https://github.com/ModelTC/LightX2V) | pipeline | Fast inference framework (quantisation, caching) for Wan and other video models. | Apache-2.0 | base | 3 | 3,011 | 2026-11-18 |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | programmatic video | Already in house: HTML-to-video composition and render framework. | Apache-2.0 | base | 5 | 86,136 | 2026-11-18 |
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | programmatic video | React-based programmatic video rendering to MP4; large ecosystem of templates, captions and Lambda rendering. | Remotion custom licence. Free only for individuals, for-profit orgs up to 3 employees, non-profits; larger companies need a paid Company License; may not resell a Remotion derivative. Test-only for a SaaS. | test-only | 4 | 73,974 | 2026-11-17 |
| [midrender/revideo](https://github.com/midrender/revideo) | programmatic video | Motion Canvas fork built as a library with a headless render API for programmatic video from code. | MIT | base | 4 | 4,219 | 2026-07-15 |
| [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | programmatic video | TypeScript generator-based animation engine with a live editor that renders explainer-style video. | MIT | base | 3 | 20,014 | 2026-07-02 |
| [Zulko/moviepy](https://github.com/Zulko/moviepy) | programmatic video | Python library to cut, concatenate, title and composite video with scripts; handy glue for agent-made video. | MIT | base | 3 | 15,164 | 2026-08-26 |
| [mifi/editly](https://github.com/mifi/editly) | programmatic video | Declarative JSON/JS video editing with ffmpeg: clips, transitions, titles and audio. | MIT | base | 3 | 5,629 | 2025-05-12 |
| [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | short-form automation | One-prompt topic-to-short-video: script by LLM, stock b-roll, TTS, subtitles and render. | MIT | base | 5 | 144,277 | 2026-11-18 |
| [RayVentura/ShortGPT](https://github.com/RayVentura/ShortGPT) | short-form automation | Framework for automated short and video content: script, voice, captions, b-roll. | MIT | base | 3 | 8,177 | 2025-02-10 |
| [FujiwaraChoki/MoneyPrinterV2](https://github.com/FujiwaraChoki/MoneyPrinterV2) | short-form automation | Automates YouTube Shorts, Twitter bot, affiliate and outreach flows with LLM and TTS. | AGPL-3.0. AGPL-3.0: network clause forces source release if offered as a service. | test-only | 2 | 32,473 | 2026-09-15 |
| [xzdarcy/react-timeline-editor](https://github.com/xzdarcy/react-timeline-editor) | timeline component | React drag-and-drop multi-track timeline component to build our own editor. | MIT | base | 4 | 801 | 2026-01-25 |
| [ievgennaida/animation-timeline-control](https://github.com/ievgennaida/animation-timeline-control) | timeline component | Canvas-based animation timeline control (keyframes, groups) for web. | MIT | base | 2 | 470 | 2024-07-21 |
| [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox) | tts | Open TTS with voice cloning and emotion control, includes watermarking. | MIT | base | 5 | 27,899 | 2026-11-04 |
| [hexgrad/kokoro](https://github.com/hexgrad/kokoro) | tts | Tiny 82M TTS model with fast, good English voices; browser version via kokoro-js. | Apache-2.0 | base | 5 | 10,211 | 2025-08-06 |
| [QwenAudio/CosyVoice](https://github.com/QwenAudio/CosyVoice) | tts | Multilingual TTS with zero-shot cloning and streaming. | Apache-2.0 | base | 4 | 24,434 | 2026-05-25 |
| [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) | tts | Strong multilingual TTS and voice cloning. | Fish Audio Community Licence. Code and weights: free for research and non-commercial; limited commercial use under a revenue threshold; offering a hosted service needs a separate licence. | test-only | 3 | 33,768 | 2026-11-14 |
| [nari-labs/dia](https://github.com/nari-labs/dia) | tts | Dialogue-style multi-speaker TTS with non-verbal sounds. | Apache-2.0 | base | 3 | 19,411 | 2025-11-19 |
| [SWivid/F5-TTS](https://github.com/SWivid/F5-TTS) | tts | Zero-shot voice cloning TTS with flow matching. | MIT | base | 3 | 15,616 | 2026-11-03 |
| [index-tts/index-tts](https://github.com/index-tts/index-tts) | tts | IndexTTS2 zero-shot TTS with duration control and emotion. | bilibili Model Use License. Free to use commercially except above 100M monthly users or RMB 1B revenue; cannot be used to train other AI models except non-commercial ones. Check terms before use. | test-only | 2 | 25,170 | 2026-09-29 |
| [rhasspy/piper](https://github.com/rhasspy/piper) (archived) | tts | Small fast offline TTS; the original is archived. | MIT | base | 2 | 11,338 | 2025-08-26 |
| [ali-vilab/VACE](https://github.com/ali-vilab/VACE) | video editing | All-in-one video creation and editing model for reference, inpainting and extension. | Apache-2.0 | base | 3 | 4,067 | 2025-10-17 |
| [openvideodev/react-video-editor](https://github.com/openvideodev/react-video-editor) | video editor | React timeline video editor (OpenVideo, formerly designcombo) with captions, transitions and export. | OpenVideo custom licence. Remotion-style terms: free for individuals, for-profit orgs up to 3 employees and non-profits; bigger companies pay; no reselling a derivative. Test-only. | test-only | 4 | 1,840 | 2026-06-30 |
| [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2) | video generation | Open text/image-to-video model family (A14B MoE, 5B TI2V) with ComfyUI support. | Apache-2.0 | base | 5 | 18,743 | 2026-09-21 |
| [Lightricks/LTX-Video](https://github.com/Lightricks/LTX-Video) | video generation | Real-time-class DiT video model for text/image-to-video. | Apache-2.0 | base | 5 | 11,422 | 2026-11-02 |
| [Lightricks/LTX-2](https://github.com/Lightricks/LTX-2) | video generation | Lightricks next-gen open video model with audio; fast, runs on consumer GPUs. | Apache-2.0 | base | 5 | 10,290 | 2026-11-12 |
| [Wan-Video/Wan2.1](https://github.com/Wan-Video/Wan2.1) | video generation | Previous Wan generation: T2V/I2V 1.3B and 14B plus VACE editing. | Apache-2.0 | base | 4 | 17,455 | 2026-03-05 |
| [zai-org/CogVideo](https://github.com/zai-org/CogVideo) | video generation | CogVideoX text/image-to-video models with diffusers support. | Apache-2.0 | base | 3 | 13,211 | 2025-11-04 |
| [Tencent-Hunyuan/HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo) | video generation | 13B open text-to-video model with strong quality. | Tencent Hunyuan Community Licence. Code and weights under the same licence: does not apply in EU, UK or South Korea; needs a licence from Tencent above 100M monthly active users; use limits and no use to improve other models. | test-only | 3 | 12,792 | 2026-10-08 |
| [genmoai/mochi](https://github.com/genmoai/mochi) | video generation | Mochi 1 10B text-to-video model. | Apache-2.0 | base | 3 | 3,768 | 2026-10-22 |
| [Tencent-Hunyuan/HunyuanVideo-I2V](https://github.com/Tencent-Hunyuan/HunyuanVideo-I2V) | video generation | Image-to-video variant of HunyuanVideo. | Tencent Hunyuan Community Licence. Same territory and MAU limits as HunyuanVideo; weights same terms. | test-only | 3 | 1,856 | 2026-04-07 |
| [hpcaitech/Open-Sora](https://github.com/hpcaitech/Open-Sora) | video generation | Open Sora-style video generation training and inference stack. | Apache-2.0 | base | 2 | 29,946 | 2026-04-09 |

### Websites, CMS and AEO/SEO (72)

| Repo | Part | What it gives us | Licence | Use | Fit | Stars | Last push |
|---|---|---|---|---|---|---|---|
| [elmohq/elmo](https://github.com/elmohq/elmo) | AEO | Open-source AEO/GEO tracker for brand mentions in AI answers; closest drop-in for our visibility report. | MIT | base | 5 | 662 | 2026-11-17 |
| [AnswerDotAI/llms-txt](https://github.com/AnswerDotAI/llms-txt) | AEO | Reference spec and tools for llms.txt. | Apache-2.0 | base | 4 | 2,691 | 2026-09-24 |
| [google/schema-dts](https://github.com/google/schema-dts) | AEO | TypeScript types for schema.org JSON-LD. | Apache-2.0 | base | 4 | 1,263 | 2026-11-01 |
| [yaojingang/GEOInflow](https://github.com/yaojingang/GEOInflow) | AEO | Self-hosted web and AI-crawler analytics for GEO (bot log analysis). | MIT | base | 4 | 858 | 2026-11-14 |
| [mverab/eGEOagents](https://github.com/mverab/eGEOagents) | AEO | GEO/AEO agent set; useful for the AEO writer agent. | MIT | base | 4 | 219 | 2026-11-11 |
| [rubenmarcus/aeo.js](https://github.com/rubenmarcus/aeo.js) | AEO | Generates llms.txt, schema and AEO files for a site at build time. | MIT core; not this part: MIT only in package.json, no LICENSE file | base-core | 4 | 148 | 2026-11-14 |
| [dodopayments/dualmark](https://github.com/dodopayments/dualmark) | AEO | Serves each page in human and markdown form for AI agents. | Apache-2.0 | base | 4 | 124 | 2026-09-15 |
| [harlan-zw/nuxt-seo](https://github.com/harlan-zw/nuxt-seo) | AEO | Nuxt SEO and AEO module set (sitemap, schema, llms). | MIT | base | 3 | 1,462 | 2026-11-17 |
| [onvoyage-ai/gtm-engineer-skills](https://github.com/onvoyage-ai/gtm-engineer-skills) | AEO | Claude Code skills for website AEO/GEO. | MIT | base | 3 | 1,364 | 2026-10-11 |
| [yaojingang/GEORank](https://github.com/yaojingang/GEORank) | AEO | GEO ranking platform. | Apache-2.0 | base | 3 | 540 | 2026-11-11 |
| [ai-search-guru/getcito-worlds-first-open-source-aio-aeo-or-geo-tool](https://github.com/ai-search-guru/getcito-worlds-first-open-source-aio-aeo-or-geo-tool) | AEO | Open-source AI search optimisation tool with tracking. | MIT | base | 3 | 430 | 2026-11-05 |
| [firecrawl/create-llmstxt-py](https://github.com/firecrawl/create-llmstxt-py) | AEO | Generates llms.txt from a site via Firecrawl. | None (all rights reserved). No LICENSE in repo | test-only | 3 | 327 | 2025-06-02 |
| [alexpospekhov/searchstack-aeo](https://github.com/alexpospekhov/searchstack-aeo) | AEO | Open AEO/GEO/SEO stack with monitoring. | MIT | base | 3 | 115 | 2026-09-29 |
| [AI2HU/gego](https://github.com/AI2HU/gego) | AEO | Tracks brand mentions across LLMs. | GPL-3.0 | test-only | 3 | 110 | 2026-07-23 |
| [databluedev/searchmirror](https://github.com/databluedev/searchmirror) | AEO | Self-hosted rank tracker and AI-visibility monitor. | AGPL-3.0. AGPL network clause | test-only | 3 | 110 | 2026-10-01 |
| [anyin-ai/aperture](https://github.com/anyin-ai/aperture) | AEO | AI visibility monitoring and analytics. | MIT | base | 3 | 31 | 2026-07-21 |
| [hellowalt/aeo-radar](https://github.com/hellowalt/aeo-radar) | AEO | Monitor brand visibility across AI engines. | MIT | base | 3 | 26 | 2026-07-01 |
| [GEO-optim/GEO](https://github.com/GEO-optim/GEO) | AEO | Original GEO research code and benchmark. | Apache-2.0 | base | 2 | 351 | 2025-10-30 |
| [cxcscmu/AutoGEO](https://github.com/cxcscmu/AutoGEO) | AEO | Research framework that rewrites content for generative engines. | MIT | base | 2 | 238 | 2026-06-14 |
| [abi/screenshot-to-code](https://github.com/abi/screenshot-to-code) | AI builder | Screenshot or video to HTML/Tailwind/React code; useful for reference-to-site step. | MIT | base | 4 | 81,282 | 2026-11-15 |
| [firecrawl/open-lovable](https://github.com/firecrawl/open-lovable) | AI builder | Clones or recreates any site as a React app from a URL; good for importing a customer's existing site. | MIT | base | 4 | 28,923 | 2026-10-09 |
| [stackblitz-labs/bolt.diy](https://github.com/stackblitz-labs/bolt.diy) | AI builder | Prompt-to-full-stack-app builder in the browser with any LLM; base for the guided site-drafting flow. | MIT | base | 4 | 20,104 | 2026-11-17 |
| [Nutlope/self.so](https://github.com/Nutlope/self.so) | AI builder | LinkedIn/resume to personal site generator; matches the solo-operator portfolio case. | MIT | base | 4 | 3,112 | 2026-10-26 |
| [wandb/openui](https://github.com/wandb/openui) | AI builder | Describe a UI and see it render live; converts to React/Svelte/HTML. | Apache-2.0 | base | 3 | 22,766 | 2026-11-05 |
| [dyad-sh/dyad](https://github.com/dyad-sh/dyad) | AI builder | Local open-source v0/Lovable-style app builder to study or adapt. | Apache-2.0 core; not this part: src/pro is not open | base-core | 3 | 22,315 | 2026-11-17 |
| [Nutlope/llamacoder](https://github.com/Nutlope/llamacoder) | AI builder | Small Claude-Artifacts-style code generator; simple reference for prompt-to-app UI. | MIT | base | 3 | 7,167 | 2026-10-22 |
| [vercel-labs/coding-agent-template](https://github.com/vercel-labs/coding-agent-template) | AI builder | Multi-agent coding platform on Vercel Sandbox; pattern for running site-building agents in sandboxes. | Apache-2.0 | base | 3 | 1,801 | 2026-08-25 |
| [stackblitz/bolt.new](https://github.com/stackblitz/bolt.new) | AI builder | Original bolt.new; superseded by bolt.diy but still the reference. | MIT | base | 2 | 16,603 | 2024-12-17 |
| [NowSquare/VoxelSite](https://github.com/NowSquare/VoxelSite) | AI builder | AI website builder for self-hosted PHP; small and young. | AGPL-3.0 | test-only | 2 | 26 | 2026-10-26 |
| [tldraw/make-real](https://github.com/tldraw/make-real) (archived) | AI builder | Draw a UI and make it real; archived demo. | None (all rights reserved). No LICENSE in repo; archived; treat as test-only | test-only | 1 | 5,412 | 2026-02-18 |
| [medusajs/medusa](https://github.com/medusajs/medusa) | Commerce | Headless commerce for the store side. | MIT core; not this part: files under ENTERPRISE-LICENSE.md | base-core | 3 | 37,298 | 2026-11-18 |
| [saleor/saleor](https://github.com/saleor/saleor) | Commerce | Headless GraphQL commerce platform. | BSD-3-Clause | base | 3 | 23,583 | 2026-11-17 |
| [vendurehq/vendure](https://github.com/vendurehq/vendure) | Commerce | TypeScript headless commerce. | GPL-3.0 or Vendure Commercial License. Dual licence; GPL copyleft unless you buy commercial | test-only | 2 | 8,604 | 2026-11-17 |
| [saleor/storefront](https://github.com/saleor/storefront) | Commerce | Next.js storefront for Saleor. | FSL-1.1-ALv2. Functional Source License; converts to Apache-2.0 after two years; not usable to build a competing product | test-only | 2 | 1,649 | 2026-11-17 |
| [agamm/pseo-next](https://github.com/agamm/pseo-next) | Content | Next.js programmatic SEO template. | None (all rights reserved). No LICENSE in repo | test-only | 2 | 64 | 2026-06-28 |
| [payloadcms/payload](https://github.com/payloadcms/payload) | Headless CMS | Next.js-native CMS with website, ecommerce and multi-tenant templates; best stack base. | MIT | base | 5 | 45,876 | 2026-11-18 |
| [tinacms/tinacms](https://github.com/tinacms/tinacms) | Headless CMS | Git-backed CMS with visual editing for Markdown sites. | Apache-2.0 | base | 4 | 13,879 | 2026-11-18 |
| [hunvreus/pagescms](https://github.com/hunvreus/pagescms) | Headless CMS | Simple Git-based CMS for GitHub-hosted sites; fits generated customer sites. | MIT | base | 4 | 4,236 | 2026-10-16 |
| [Thinkmill/keystatic](https://github.com/Thinkmill/keystatic) | Headless CMS | Git-based CMS in the repo with TypeScript API; light option for generated sites. | MIT | base | 4 | 2,520 | 2026-11-17 |
| [strapi/strapi](https://github.com/strapi/strapi) | Headless CMS | Popular headless CMS. | MIT core; not this part: ee/ is enterprise | base-core | 3 | 73,511 | 2026-11-17 |
| [directus/directus](https://github.com/directus/directus) | Headless CMS | Database-first headless CMS and admin. | Monospace Sustainable Core License 1.0 (MSCL-1.0-GPL). Source-available; bars Competing Use that resells the software; license-key features protected | test-only | 3 | 38,750 | 2026-11-17 |
| [decaporg/decap-cms](https://github.com/decaporg/decap-cms) | Headless CMS | Git-based CMS for static sites. | MIT | base | 3 | 19,491 | 2026-11-17 |
| [sveltia/sveltia-cms](https://github.com/sveltia/sveltia-cms) | Headless CMS | Modern Git-based CMS, Decap successor. | MIT | base | 3 | 3,101 | 2026-11-17 |
| [TryGhost/Ghost](https://github.com/TryGhost/Ghost) | Headless CMS | Publishing and membership platform with blog and newsletter. | MIT | base | 2 | 55,847 | 2026-11-18 |
| [keystonejs/keystone](https://github.com/keystonejs/keystone) | Headless CMS | Node headless CMS with GraphQL. | MIT | base | 2 | 9,994 | 2026-11-18 |
| [sanity-io/sanity](https://github.com/sanity-io/sanity) | Headless CMS | Sanity Studio source (backend is hosted). | MIT | base | 2 | 6,395 | 2026-11-18 |
| [caddyserver/caddy](https://github.com/caddyserver/caddy) | Multi-tenant hosting | On-demand TLS lets us serve customers' custom domains from one proxy. | Apache-2.0 | base | 4 | 79,152 | 2026-11-14 |
| [vercel/platforms](https://github.com/vercel/platforms) | Multi-tenant hosting | Next.js multi-tenant starter with subdomain routing; reference for per-customer sites. | None (all rights reserved). No LICENSE in repo; all rights reserved by default | test-only | 4 | 6,727 | 2026-07-08 |
| [coollabsio/coolify](https://github.com/coollabsio/coolify) | Multi-tenant hosting | Self-hosted PaaS for deploying customer sites. | Apache-2.0 | base | 3 | 66,201 | 2026-11-17 |
| [Dokploy/dokploy](https://github.com/Dokploy/dokploy) | Multi-tenant hosting | Self-hosted PaaS with Docker and domains. | Apache-2.0 core; not this part: a /proprietary folder may have other terms | base-core | 3 | 38,584 | 2026-11-18 |
| [prevwong/craft.js](https://github.com/prevwong/craft.js) | Page editor | React drag-and-drop page editor framework; low-level, less active. | MIT | base | 3 | 8,769 | 2025-02-14 |
| [givanz/VvvebJs](https://github.com/givanz/VvvebJs) | Page editor | Vanilla JS drag-and-drop page builder library. | Apache-2.0 | base | 3 | 8,735 | 2026-07-01 |
| [unlayer/react-email-editor](https://github.com/unlayer/react-email-editor) | Page editor | Drag-and-drop email editor component. | MIT | base | 3 | 5,259 | 2026-11-01 |
| [usewaypoint/email-builder-js](https://github.com/usewaypoint/email-builder-js) | Page editor | Block-based email template builder; useful for the email part. | MIT | base | 3 | 1,785 | 2026-02-09 |
| [BuilderIO/builder](https://github.com/BuilderIO/builder) | Page editor | Visual dev SDKs for React/Vue/Svelte/Qwik; needs Builder.io cloud for the editor. | MIT | base | 2 | 8,891 | 2026-11-17 |
| [easyblockshq/easyblocks](https://github.com/easyblockshq/easyblocks) | Page editor | Open visual builder framework; stale. | AGPL-3.0. Last push 2024-08 | test-only | 2 | 582 | 2024-08-15 |
| [iamvishnusankar/next-sitemap](https://github.com/iamvishnusankar/next-sitemap) | SEO | Sitemap and robots generator for Next.js. | MIT | base | 3 | 3,751 | 2026-05-13 |
| [unjs/unhead](https://github.com/unjs/unhead) | SEO | Head, meta and JSON-LD management for any framework. | MIT | base | 3 | 1,313 | 2026-11-18 |
| [GoogleChrome/lighthouse](https://github.com/GoogleChrome/lighthouse) | SEO audit | Core performance, SEO and accessibility audit engine. | Apache-2.0 | base | 5 | 31,151 | 2026-11-18 |
| [harlan-zw/unlighthouse](https://github.com/harlan-zw/unlighthouse) | SEO audit | Runs Lighthouse across a whole site; fits the site audit report. | MIT | base | 5 | 4,957 | 2026-11-17 |
| [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | SEO audit | Local crawler that turns pages into LLM-ready markdown. | Apache-2.0 | base | 4 | 87,498 | 2026-11-17 |
| [GoogleChrome/lighthouse-ci](https://github.com/GoogleChrome/lighthouse-ci) | SEO audit | Runs Lighthouse on every publish. | Apache-2.0 | base | 4 | 7,154 | 2026-11-17 |
| [StJudeWasHere/seonaut](https://github.com/StJudeWasHere/seonaut) | SEO audit | Open-source SEO crawler and issue report. | MIT | base | 4 | 872 | 2026-10-08 |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | SEO audit | Crawl and extract API; self-hostable. | AGPL-3.0. AGPL network clause | test-only | 3 | 202,719 | 2026-11-18 |
| [apify/crawlee](https://github.com/apify/crawlee) | SEO audit | Crawling library for site audits and scrapes. | Apache-2.0 | base | 3 | 26,487 | 2026-11-18 |
| [towfiqi/serpbear](https://github.com/towfiqi/serpbear) | SEO audit | Keyword rank tracking app. | MIT | base | 3 | 2,188 | 2026-10-30 |
| [eliasdabbas/advertools](https://github.com/eliasdabbas/advertools) | SEO audit | Python crawl, sitemap and log analysis for SEO. | MIT | base | 3 | 1,508 | 2026-06-30 |
| [IamRamgarhia/All-In-One-Free-SEO-Tool](https://github.com/IamRamgarhia/All-In-One-Free-SEO-Tool) | SEO audit | Self-hosted bundle of 99 SEO tools. | MIT | base | 3 | 130 | 2026-10-30 |
| [lissy93/web-check](https://github.com/lissy93/web-check) | SEO audit | One-page site analyser (DNS, headers, SEO signals). | MIT | base | 2 | 35,544 | 2026-11-13 |
| [withastro/astro](https://github.com/withastro/astro) | Site stack | Content-first framework; fast static output good for AEO pages. | MIT | base | 4 | 64,026 | 2026-11-18 |
| [arthelokyo/astrowind](https://github.com/arthelokyo/astrowind) | Site stack | Astro + Tailwind small-business and marketing site template. | MIT | base | 4 | 6,142 | 2026-09-12 |
| [Pagefind/pagefind](https://github.com/Pagefind/pagefind) | Site stack | Static search for generated sites. | MIT | base | 2 | 5,567 | 2026-11-14 |

### Booking, CRM, email and automation (59)

| Repo | Part | What it gives us | Licence | Use | Fit | Stars | Last push |
|---|---|---|---|---|---|---|---|
| [activepieces/activepieces](https://github.com/activepieces/activepieces) | automation | No-code automation with an MCP server and embeddable pieces. | MIT core; not this part: packages/ee is commercial | base-core | 5 | 25,597 | 2026-11-18 |
| [triggerdotdev/trigger.dev](https://github.com/triggerdotdev/trigger.dev) | automation | Background jobs and long-running AI workflows in TypeScript. | Apache-2.0 | base | 5 | 16,779 | 2026-11-17 |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | automation | Visual workflow automation with 400+ integrations and AI nodes. | NOASSERTION (Sustainable Use License). Fair-code: internal/own use OK, no reselling as a hosted automation service; .ee files commercial. | test-only | 4 | 210,895 | 2026-11-18 |
| [windmill-labs/windmill](https://github.com/windmill-labs/windmill) | automation | Scripts, flows and apps engine with workers. | NOASSERTION (AGPL-3.0 mostly, Apache-2.0 parts, proprietary EE). Mixed; backend AGPL, enterprise code proprietary. | test-only | 3 | 18,624 | 2026-11-18 |
| [hatchet-dev/hatchet](https://github.com/hatchet-dev/hatchet) | automation | Durable task queue and workflow engine for agents. | MIT | base | 3 | 8,304 | 2026-11-17 |
| [inngest/inngest](https://github.com/inngest/inngest) | automation | Event-driven durable functions and workflows. | NOASSERTION (SSPL-1.0 with Apache-2.0 future license). SSPL; SDKs are separately licensed and permissive. | test-only | 3 | 6,053 | 2026-11-18 |
| [temporalio/temporal](https://github.com/temporalio/temporal) | automation | Durable execution platform for long-running workflows. | MIT | base | 2 | 24,466 | 2026-11-18 |
| [calcom/cal.diy](https://github.com/calcom/cal.diy) | booking | MIT scheduling engine (Cal.com community edition): booking pages, availability, calendar sync, embeds. | MIT | base | 5 | 50,153 | 2026-11-13 |
| [alextselegidis/easyappointments](https://github.com/alextselegidis/easyappointments) | booking | Self-hosted appointment booking with services, providers and a public booking widget. | GPL-3.0. Copyleft; run as separate service only. | test-only | 3 | 4,494 | 2026-11-16 |
| [dennisklappe/CloudMeet](https://github.com/dennisklappe/CloudMeet) | booking | Small Calendly alternative on Cloudflare Workers with Google/Outlook calendar sync. | MIT | base | 3 | 558 | 2026-11-14 |
| [lukevella/rallly](https://github.com/lukevella/rallly) | booking | Group scheduling polls (find a meeting time) with a clean Next.js UI. | AGPL-3.0. AGPL network clause. | test-only | 2 | 5,365 | 2026-11-17 |
| [clawnify/OpenSalon](https://github.com/clawnify/OpenSalon) | booking | Appointment booking app for salons/service businesses; small reference for a service-business vertical. | MIT | base | 2 | 69 | 2026-11-17 |
| [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) | chat | Customer chat, shared inbox and website widget with AI agent support. | MIT core; not this part: enterprise/ is commercial | base-core | 4 | 40,076 | 2026-11-18 |
| [botpress/botpress](https://github.com/botpress/botpress) | chat | Chatbot and agent platform. | MIT | base | 3 | 15,003 | 2026-11-17 |
| [hexabot-ai/Hexabot](https://github.com/hexabot-ai/Hexabot) | chat | Open-source AI chatbot builder with channels. | FCL-1.0-ALv2. Fair Core License; non-compete for 2 years, then Apache-2.0. | test-only | 2 | 1,166 | 2026-11-17 |
| [papercups-io/papercups](https://github.com/papercups-io/papercups) | chat | Simple embeddable chat widget; older reference. | MIT | base | 1 | 6,123 | 2024-02-15 |
| [warmbly/warmbly](https://github.com/warmbly/warmbly) | cold-email | Cold email outreach and inbox warm-up platform. | Apache-2.0 | base | 4 | 1,060 | 2026-11-18 |
| [docusealco/docuseal](https://github.com/docusealco/docuseal) | contracts | Document signing and forms. | AGPL-3.0. AGPL network clause. | test-only | 2 | 19,084 | 2026-11-16 |
| [documenso/documenso](https://github.com/documenso/documenso) | contracts | E-signature for client contracts. | AGPL-3.0. AGPL network clause. | test-only | 2 | 15,815 | 2026-11-18 |
| [twentyhq/twenty](https://github.com/twentyhq/twenty) | crm | Modern open-source CRM with objects, pipelines, workflows and API. | NOASSERTION (AGPL-3.0 + commercial files). Mostly AGPLv3; some files under a commercial licence, some packages MIT. | test-only | 5 | 61,098 | 2026-11-18 |
| [marmelab/atomic-crm](https://github.com/marmelab/atomic-crm) | crm | Small React-admin CRM (contacts, deals, notes, tasks) on Supabase; easy to fork into our back office. | MIT | base | 5 | 1,446 | 2026-11-17 |
| [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | crm | Laravel CRM with leads, pipelines, quotes and email. | MIT | base | 3 | 24,178 | 2026-11-17 |
| [frappe/crm](https://github.com/frappe/crm) | crm | Lightweight Frappe CRM with leads, deals and a clean Vue UI. | AGPL-3.0. AGPL network clause. | test-only | 3 | 4,004 | 2026-11-17 |
| [espocrm/espocrm](https://github.com/espocrm/espocrm) | crm | Full-featured CRM with workflows, email and calendar. | AGPL-3.0. AGPL network clause. | test-only | 3 | 3,635 | 2026-11-17 |
| [SuiteCRM/SuiteCRM](https://github.com/SuiteCRM/SuiteCRM) | crm | Mature sales/marketing CRM suite. | AGPL-3.0. AGPL network clause. | test-only | 2 | 5,869 | 2026-11-04 |
| [monicahq/monica](https://github.com/monicahq/monica) | crm | Personal CRM for relationships; relevant for contact-memory ideas. | AGPL-3.0. AGPL network clause. | test-only | 1 | 25,799 | 2026-10-28 |
| [domainaware/parsedmarc](https://github.com/domainaware/parsedmarc) | deliverability | Parses DMARC reports; basis for SPF/DKIM/DMARC monitoring. | Apache-2.0 | base | 3 | 1,320 | 2026-11-16 |
| [axllent/mailpit](https://github.com/axllent/mailpit) | email-dev | Local SMTP sink and mail viewer for testing email flows. | MIT | base | 3 | 10,968 | 2026-11-17 |
| [knadh/listmonk](https://github.com/knadh/listmonk) | email-marketing | Fast self-hosted newsletter and campaign manager with templates and API. | AGPL-3.0. AGPL network clause. | test-only | 4 | 24,362 | 2026-11-15 |
| [useplunk/plunk](https://github.com/useplunk/plunk) | email-marketing | Email platform for transactional, campaigns and automations on top of SES. | AGPL-3.0. AGPL network clause. | test-only | 4 | 5,612 | 2026-11-17 |
| [mautic/mautic](https://github.com/mautic/mautic) | email-marketing | Marketing automation: segments, drip campaigns, forms, landing pages. | NOASSERTION (GPL-3.0). LICENSE file is GPLv3. | test-only | 3 | 11,001 | 2026-11-17 |
| [pentacent/keila](https://github.com/pentacent/keila) | email-marketing | Newsletter tool with a visual editor and forms. | AGPL-3.0. AGPL network clause. | test-only | 3 | 2,269 | 2026-11-17 |
| [resend/react-email](https://github.com/resend/react-email) | email-templates | React components and renderer for building HTML email templates. | MIT | base | 5 | 19,971 | 2026-11-17 |
| [mjmlio/mjml](https://github.com/mjmlio/mjml) | email-templates | Responsive email markup language that compiles to safe HTML. | MIT | base | 4 | 18,298 | 2026-11-17 |
| [nodemailer/nodemailer](https://github.com/nodemailer/nodemailer) | email-transactional | Standard Node SMTP sending library. | MIT | base | 4 | 17,715 | 2026-11-16 |
| [usesend/useSend](https://github.com/usesend/useSend) | email-transactional | Open-source Resend/SendGrid alternative on your own SES account. | AGPL-3.0. AGPL network clause. | test-only | 3 | 4,814 | 2026-11-17 |
| [postalserver/postal](https://github.com/postalserver/postal) | email-transactional | Self-hosted mail delivery server (own SMTP infrastructure). | MIT | base | 2 | 16,965 | 2026-11-16 |
| [surveyjs/survey-library](https://github.com/surveyjs/survey-library) | forms | JSON-driven form and survey rendering library (React/JS). | MIT | base | 4 | 4,931 | 2026-11-17 |
| [formbricks/formbricks](https://github.com/formbricks/formbricks) | forms | Surveys and in-product questionnaires with SDKs. | NOASSERTION (AGPL-3.0 + ee dir + MIT packages). AGPLv3; apps/web/modules/ee commercial; JS/API client packages permissive. | test-only | 3 | 13,254 | 2026-11-18 |
| [baptisteArno/typebot.io](https://github.com/baptisteArno/typebot.io) | forms | Conversational form/chatbot builder with embeddable widget. | FSL-1.1-Apache-2.0. Functional Source License: no competing commercial use for 2 years, then Apache-2.0. | test-only | 3 | 10,637 | 2026-11-07 |
| [OpnForm/OpnForm](https://github.com/OpnForm/OpnForm) | forms | Form builder with conditional logic; good model for onboarding questionnaire. | NOASSERTION (AGPL-3.0 + Enterprise dir). AGPLv3; api/app/Enterprise dir commercial. | test-only | 3 | 4,019 | 2026-11-16 |
| [heyform/heyform](https://github.com/heyform/heyform) | forms | Conversational form builder. | AGPL-3.0. AGPL network clause. | test-only | 2 | 9,080 | 2026-11-16 |
| [midday-ai/midday](https://github.com/midday-ai/midday) | invoicing | Invoicing, time tracking and finance for freelancers. | AGPL-3.0. AGPL network clause; last push mid-2026. | test-only | 3 | 15,125 | 2026-06-13 |
| [invoiceninja/invoiceninja](https://github.com/invoiceninja/invoiceninja) | invoicing | Invoices, quotes, payments and client portal. | Elastic License 2.0. ELv2: cannot offer as hosted/managed service. | test-only | 3 | 10,603 | 2026-11-16 |
| [akaunting/akaunting](https://github.com/akaunting/akaunting) | invoicing | Free accounting and invoicing software. | NOASSERTION (BSL-1.1). Business Source License with usage limits. | test-only | 2 | 10,317 | 2026-11-17 |
| [crater-invoice-inc/crater](https://github.com/crater-invoice-inc/crater) | invoicing | Invoicing app for small businesses. | AGPL-3.0. Stale since 2024. | test-only | 1 | 8,363 | 2024-08-10 |
| [LinkStackOrg/LinkStack](https://github.com/LinkStackOrg/LinkStack) | link-in-bio | Self-hosted link-in-bio page builder. | AGPL-3.0. AGPL network clause. | test-only | 2 | 3,954 | 2026-10-26 |
| [dubinc/dub.link](https://github.com/dubinc/dub.link) | links | Short links and attribution analytics. | NOASSERTION (AGPL-3.0 + ee dirs). AGPLv3 outside (ee) directories, which are commercial. | test-only | 2 | 25,195 | 2026-10-27 |
| [novuhq/novu](https://github.com/novuhq/novu) | notifications | Notification infrastructure: email, SMS, in-app, chat with workflow editor. | MIT core; not this part: enterprise/ packages are proprietary | base-core | 3 | 40,349 | 2026-11-18 |
| [getlago/lago](https://github.com/getlago/lago) | payments | Usage-based billing engine for metered tiers. | AGPL-3.0. AGPL network clause. | test-only | 3 | 10,895 | 2026-11-17 |
| [polarsource/polar](https://github.com/polarsource/polar) | payments | Payments, subscriptions and billing for digital products. | Apache-2.0 | base | 3 | 10,495 | 2026-11-18 |
| [gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app) | social | Social media scheduler with AI helpers across many networks. | AGPL-3.0. AGPL network clause. | test-only | 5 | 41,855 | 2026-11-18 |
| [inovector/mixpost](https://github.com/inovector/mixpost) | social | Self-hosted social media scheduling (Laravel). | MIT | base | 3 | 3,946 | 2026-03-16 |
| [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) | voice | Framework for real-time voice and multimodal agents. | BSD-2-Clause | base | 5 | 17,317 | 2026-11-17 |
| [livekit/agents](https://github.com/livekit/agents) | voice | Realtime voice agents framework on LiveKit with telephony. | Apache-2.0 | base | 5 | 15,274 | 2026-11-18 |
| [dograh-hq/dograh](https://github.com/dograh-hq/dograh) | voice | Open-source voice agent builder (Vapi alternative) with workflow editor. | BSD-2-Clause | base | 4 | 6,194 | 2026-11-16 |
| [livekit/livekit](https://github.com/livekit/livekit) | voice | Open-source WebRTC server underneath LiveKit Agents. | Apache-2.0 | base | 3 | 22,267 | 2026-11-17 |
| [bolna-ai/bolna](https://github.com/bolna-ai/bolna) | voice | Voice agent orchestration with telephony. | MIT | base | 3 | 830 | 2026-11-18 |
| [vocodedev/vocode-core](https://github.com/vocodedev/vocode-core) | voice | Older voice agent toolkit. | MIT | base | 1 | 3,807 | 2024-11-15 |

### SaaS platform, agents and MCP (69)

| Repo | Part | What it gives us | Licence | Use | Fit | Stars | Last push |
|---|---|---|---|---|---|---|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | agency-agents | Large set of marketing skills (CRO, copy, SEO, email) that an agent team can load. | MIT | base | 4 | 61,089 | 2026-11-18 |
| [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) | agency-agents | Prompt library of role-based agents for a full AI agency (design, marketing, sales, ops). | MIT | base | 3 | 169,066 | 2026-11-09 |
| [mastra-ai/mastra](https://github.com/mastra-ai/mastra) | agent-framework | TypeScript agent framework with workflows, memory, evals, MCP and a studio; best fit for a Next.js stack. | Apache-2.0 core; not this part: ee/ folders (auth, agent-builder, editor) are enterprise | base-core | 5 | 29,592 | 2026-11-18 |
| [vercel/ai](https://github.com/vercel/ai) | agent-framework | AI SDK: streaming, tool calls, agents and UI hooks across all model providers. | Apache-2.0 | base | 5 | 28,058 | 2026-11-18 |
| [anthropics/claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python) | agent-framework | Claude Agent SDK for Python: the Claude Code loop, tools, hooks and MCP as a library. | MIT | base | 4 | 8,573 | 2026-11-18 |
| [openai/openai-agents-js](https://github.com/openai/openai-agents-js) | agent-framework | OpenAI Agents SDK for TypeScript: handoffs, guardrails, tracing, MCP support. | MIT | base | 4 | 4,029 | 2026-11-18 |
| [anthropics/claude-agent-sdk-typescript](https://github.com/anthropics/claude-agent-sdk-typescript) | agent-framework | Claude Agent SDK for TypeScript. | Anthropic commercial terms (LICENSE.md, no SPDX). Use is governed by Anthropic Commercial Terms of Service, not an open-source licence | test-only | 4 | 1,890 | 2026-11-17 |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | agent-framework | Role-based multi-agent crews; fast way to prototype a content, SEO and sales team. | MIT | base | 3 | 61,058 | 2026-11-18 |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | agent-framework | Stateful graph orchestration for multi-step agents with human-in-the-loop and checkpoints. | MIT | base | 3 | 45,096 | 2026-11-18 |
| [agno-agi/agno](https://github.com/agno-agi/agno) | agent-framework | Python agent runtime with memory, knowledge, teams and a ready AgentOS API. | Apache-2.0 | base | 3 | 43,226 | 2026-11-18 |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | agent-framework | Batteries-included long-horizon agent harness with planning, sub-agents and file memory. | MIT | base | 3 | 31,382 | 2026-11-18 |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | agent-framework | OpenAI Agents SDK for Python with the same primitives. | MIT | base | 3 | 30,745 | 2026-11-18 |
| [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | agent-framework | Typed Python agent framework with validation, MCP and durable execution. | MIT | base | 3 | 21,266 | 2026-11-18 |
| [VoltAgent/voltagent](https://github.com/VoltAgent/voltagent) | agent-framework | TypeScript agent framework with observability console and workflows. | MIT | base | 3 | 10,993 | 2026-11-06 |
| [google/adk-js](https://github.com/google/adk-js) | agent-framework | Google Agent Development Kit for TypeScript. | Apache-2.0 | base | 2 | 1,483 | 2026-11-18 |
| [mem0ai/mem0](https://github.com/mem0ai/mem0) | agent-memory | Memory layer for agents (per-customer facts and preferences); we already run a mem0-style store. | Apache-2.0 | base | 3 | 69,161 | 2026-11-17 |
| [CopilotKit/CopilotKit](https://github.com/CopilotKit/CopilotKit) | agent-ui | React toolkit for in-app copilots with generative UI and shared agent state (AG-UI). | MIT | base | 5 | 38,781 | 2026-11-18 |
| [assistant-ui/assistant-ui](https://github.com/assistant-ui/assistant-ui) | agent-ui | React chat components for AI assistants with streaming, tools, attachments and thread storage. | MIT | base | 5 | 13,300 | 2026-11-18 |
| [vercel/chatbot](https://github.com/vercel/chatbot) | agent-ui | Full Next.js chatbot template on the AI SDK with auth, persistence and artifacts. | Apache-2.0 | base | 4 | 21,061 | 2026-11-03 |
| [ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui) | agent-ui | Open protocol for connecting agents to front ends (events, state, tool UI). | MIT | base | 4 | 20,154 | 2026-11-18 |
| [vercel/ai-elements](https://github.com/vercel/ai-elements) | agent-ui | shadcn-style component library for AI chat, reasoning, tool and workflow UIs. | Apache-2.0 | base | 4 | 2,530 | 2026-10-14 |
| [LibreChat-AI/LibreChat](https://github.com/LibreChat-AI/LibreChat) | agent-ui | Self-hosted multi-model chat app with agents, MCP and artifacts; reference or embed. | MIT | base | 3 | 47,297 | 2026-11-17 |
| [tambo-ai/tambo](https://github.com/tambo-ai/tambo) | agent-ui | React SDK where an agent picks and renders your components (generative UI) with MCP. | MIT | base | 3 | 11,224 | 2026-11-18 |
| [open-webui/open-webui](https://github.com/open-webui/open-webui) | agent-ui | Self-hosted chat UI with RAG, tools and MCP. | Open WebUI License (BSD-3-Clause plus branding-preservation clause). Branding (name, logo) must stay unless you hold an enterprise licence | test-only | 2 | 158,986 | 2026-11-18 |
| [better-auth/better-auth](https://github.com/better-auth/better-auth) | auth | TypeScript auth framework with organisations and teams, Stripe plugin and account deletion. | MIT | base | 5 | 30,770 | 2026-11-18 |
| [stripe-samples/subscription-use-cases](https://github.com/stripe-samples/subscription-use-cases) | billing | Stripe reference code for fixed and usage-based subscriptions, trials and refunds. | MIT | base | 3 | 909 | 2026-05-01 |
| [vercel/workflow](https://github.com/vercel/workflow) | durable-workflows | Durable workflow SDK for long-running agent jobs (retry, resume, sleep) on Vercel/Next.js. | Apache-2.0 | base | 4 | 2,522 | 2026-11-18 |
| [inngest/agent-kit](https://github.com/inngest/agent-kit) | durable-workflows | Multi-agent networks in TypeScript with deterministic routing, runs on Inngest. | Apache-2.0 | base | 2 | 964 | 2026-04-29 |
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | llm-gateway | OpenAI-compatible proxy over 100+ models with virtual keys, budgets, spend tracking per customer. | MIT core; not this part: litellm/enterprise is commercial | base-core | 5 | 63,466 | 2026-11-18 |
| [maximhq/bifrost](https://github.com/maximhq/bifrost) | llm-gateway | Fast LLM gateway plus MCP gateway with budgets, virtual keys and caching. | Apache-2.0 | base | 4 | 9,706 | 2026-11-18 |
| [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway) | llm-gateway | AI gateway with routing, fallbacks and guardrails across 200+ models. | MIT | base | 3 | 13,404 | 2026-05-25 |
| [OpenRouterTeam/ai-sdk-provider](https://github.com/OpenRouterTeam/ai-sdk-provider) | llm-gateway | OpenRouter provider for the Vercel AI SDK (one key, many models, per-call cost). | Apache-2.0 | base | 3 | 698 | 2026-11-16 |
| [langfuse/langfuse](https://github.com/langfuse/langfuse) | llm-observability | LLM tracing, cost per user, prompts and evals; self-hostable. | MIT core; not this part: ee/ folders are commercial | base-core | 4 | 37,578 | 2026-11-18 |
| [Helicone/helicone](https://github.com/Helicone/helicone) | llm-observability | LLM proxy and observability with cost, caching and per-user limits. | Apache-2.0 | base | 3 | 6,287 | 2026-11-17 |
| [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix) | llm-observability | LLM tracing and evals UI. | Elastic License 2.0 (ELv2). Cannot be offered as a hosted service to third parties | test-only | 2 | 12,341 | 2026-11-18 |
| [traceloop/openllmetry](https://github.com/traceloop/openllmetry) | llm-observability | OpenTelemetry instrumentation for LLM calls. | Apache-2.0 | base | 2 | 7,541 | 2026-11-18 |
| [openlit/openlit](https://github.com/openlit/openlit) | llm-observability | OpenTelemetry-native LLM monitoring and GPU/cost tracking. | Apache-2.0 | base | 2 | 3,088 | 2026-11-17 |
| [stripe/ai](https://github.com/stripe/ai) | mcp-billing | Official Stripe agent toolkit and MCP server so agents can create products, links and refunds. | MIT | base | 4 | 2,072 | 2026-11-18 |
| [ComposioHQ/composio](https://github.com/ComposioHQ/composio) | mcp-gateway | Hosted tool and auth layer with 1000+ toolkits (Gmail, LinkedIn, GBP) for agents. | MIT | base | 3 | 31,155 | 2026-11-18 |
| [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge) | mcp-gateway | MCP and A2A gateway with registry, auth and rate limits. | Apache-2.0 | base | 3 | 4,846 | 2026-11-17 |
| [docker/mcp-gateway](https://github.com/docker/mcp-gateway) | mcp-gateway | Docker MCP gateway to run and isolate MCP servers. | MIT | base | 2 | 1,640 | 2026-10-26 |
| [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk) | mcp-sdk | Official MCP TypeScript SDK to build servers and clients. | MIT/Apache-2.0 | base | 5 | 13,780 | 2026-11-10 |
| [PrefectHQ/fastmcp](https://github.com/PrefectHQ/fastmcp) | mcp-sdk | Fast Pythonic framework to build MCP servers and clients, with auth and proxying. | Apache-2.0 | base | 4 | 28,640 | 2026-11-18 |
| [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) | mcp-sdk | Official MCP Python SDK. | MIT | base | 4 | 24,891 | 2026-11-17 |
| [punkpeye/fastmcp](https://github.com/punkpeye/fastmcp) | mcp-sdk | TypeScript framework for MCP servers with sessions, auth and streaming. | MIT | base | 4 | 3,290 | 2026-11-18 |
| [mcp-use/mcp-use](https://github.com/mcp-use/mcp-use) | mcp-sdk | Full-stack MCP framework including MCP Apps (UI in chat) and agent client. | MIT | base | 3 | 10,991 | 2026-11-18 |
| [resend/resend-mcp](https://github.com/resend/resend-mcp) | mcp-server | Official Resend MCP server to send email and manage audiences and broadcasts. | MIT | base | 4 | 584 | 2026-11-18 |
| [supabase/mcp](https://github.com/supabase/mcp) | mcp-server | Official Supabase MCP server so agents can create projects, run SQL and manage branches. | Apache-2.0 | base | 3 | 3,018 | 2026-11-18 |
| [Insightful-Pipe/google-my-business-mcp-server](https://github.com/Insightful-Pipe/google-my-business-mcp-server) | mcp-server | MCP server for Google Business Profile (reviews, posts, performance); tiny but on-topic. | MIT | base | 3 | 5 | 2026-10-10 |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | mcp-server | Reference MCP servers (fetch, filesystem, git, memory) and a catalogue. | MIT/Apache-2.0 | base | 2 | 92,077 | 2026-11-18 |
| [EnesCinr/twitter-mcp](https://github.com/EnesCinr/twitter-mcp) | mcp-server | MCP server to post and search on X; pattern for a social-publish tool. | MIT | base | 2 | 411 | 2026-11-03 |
| [zhongweili/nanobanana-mcp-server](https://github.com/zhongweili/nanobanana-mcp-server) | mcp-server | MCP server for Gemini image generation; example for wrapping Kie.ai/Higgsfield as MCP. | MIT | base | 2 | 409 | 2026-10-20 |
| [flexprice/flexprice](https://github.com/flexprice/flexprice) | metering-billing | Usage-based pricing and credits engine with plans, wallets and invoices. | AGPL-3.0. AGPL network clause | test-only | 3 | 6,876 | 2026-11-18 |
| [openmeterio/openmeter](https://github.com/openmeterio/openmeter) | metering-billing | Usage metering and entitlements for AI/API products, aggregates events into limits and invoices. | Apache-2.0 | base | 3 | 2,454 | 2026-11-17 |
| [useautumn/typescript](https://github.com/useautumn/typescript) | metering-billing | Official TypeScript SDK for Autumn, the hosted pricing, usage-limit and entitlement layer over Stripe. | MIT | base | 3 | 30 | 2026-07-21 |
| [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) | multi-agent-company | Original role-based multi-agent software-company framework (PM, architect, engineer). | MIT | base | 2 | 71,333 | 2026-01-21 |
| [OpenBMB/ChatDev](https://github.com/OpenBMB/ChatDev) | multi-agent-company | Multi-agent virtual software company with roles; pattern reference for an agent org. | Apache-2.0 | base | 2 | 34,790 | 2026-11-06 |
| [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher) | research-agent | Autonomous web research agent that writes cited reports; reusable for market and AEO research. | Apache-2.0 | base | 3 | 30,768 | 2026-11-12 |
| [stanford-oval/storm](https://github.com/stanford-oval/storm) | research-agent | Researches a topic and writes a Wikipedia-style cited article; basis for long-form content. | MIT | base | 2 | 31,906 | 2025-09-30 |
| [wasp-lang/open-saas](https://github.com/wasp-lang/open-saas) | saas-starter | Free full-stack SaaS template with auth, Stripe subscriptions, credits, admin and AI-app example. | MIT | base | 5 | 16,355 | 2026-11-11 |
| [nextjs/saas-starter](https://github.com/nextjs/saas-starter) | saas-starter | Official Next.js starter: Stripe subscriptions, teams and roles, email auth, dashboard. | MIT | base | 4 | 16,258 | 2025-12-11 |
| [ixartz/SaaS-Boilerplate](https://github.com/ixartz/SaaS-Boilerplate) | saas-starter | Next.js SaaS boilerplate with multi-tenancy, teams, roles, Stripe and i18n. | MIT | base | 3 | 7,490 | 2026-11-01 |
| [boxyhq/saas-starter-kit](https://github.com/boxyhq/saas-starter-kit) | saas-starter | Enterprise-leaning Next.js SaaS kit with teams, RBAC, SSO, audit logs and Stripe. | Apache-2.0 | base | 3 | 4,973 | 2026-07-20 |
| [makerkit/nextjs-saas-starter-kit-lite](https://github.com/makerkit/nextjs-saas-starter-kit-lite) | saas-starter | Free lite version of the Makerkit Supabase and Next.js SaaS kit (paid tier has the full feature set). | MIT | base | 3 | 466 | 2026-10-15 |
| [vercel/next-forge](https://github.com/vercel/next-forge) | saas-starter | Production Turborepo template for Next.js apps (auth, payments, CMS, analytics). | MIT | base | 2 | 7,789 | 2026-05-28 |
| [vercel/nextjs-subscription-payments](https://github.com/vercel/nextjs-subscription-payments) (archived) | saas-starter | Older Next.js, Supabase and Stripe subscription starter, archived; read for the Stripe webhook pattern. | MIT | base | 2 | 7,709 | 2025-01-23 |
| [simstudioai/sim](https://github.com/simstudioai/sim) | visual-agent-builder | Visual agent workflow builder with many integrations and MCP. | Apache-2.0 | base | 3 | 30,155 | 2026-11-18 |
| [langgenius/dify](https://github.com/langgenius/dify) | visual-agent-builder | LLM app platform with RAG, workflows and agents. | Dify modified Apache-2.0. Multi-tenant hosting needs written permission; frontend logo and copyright cannot be removed | test-only | 2 | 161,393 | 2026-11-18 |
| [langflow-ai/langflow](https://github.com/langflow-ai/langflow) | visual-agent-builder | Visual builder for agent and RAG flows with API export. | MIT | base | 2 | 156,733 | 2026-11-18 |

