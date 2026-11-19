# Video production stack: research and tests (Nov 2026)

Written 2026-11-19 for ZAB-68 (marketing workflow) and the related video tickets. Scope: daily 30-60 s vertical
build-in-public founder videos, plus product/sales videos and motion graphics, on one M4 Max (48 GB) Mac.
Source of the four briefs: `video-briefs/`. Test files: `video-tests/` (listed at the end).

How to read this: **TESTED** = I ran it on this machine today. **CLAIM** = from a web source or a brief, not run.
Web sources are mostly vendor blogs and affiliate sites; where I could, I used the vendor's own docs.

## 1. Headline verdict

1. **Build the daily pipeline local and free; use paid tools only where they save a human review step.** The
   local chain (auto-editor or ffmpeg silence cuts, whisper.cpp word timestamps, HyperFrames captions and
   graphics, ffmpeg or HyperFrames export) ran end to end today on a test clip in under 10 s of compute per step.
2. **Tella (the Louise video) is the best paid option and the briefs undersell it.** Its own changelog shows an
   agent, MCP edit tools, silence/filler removal, 9:16 safe zones and direct publish to Instagram and TikTok
   (Sep 30 to Nov 13, 2026). But it is a new paid seat ($13 or $19 per user per month, billed annually) and
   rule "no new paid subscription without asking" applies. Recommend a one-seat trial request, not a default.
3. **Sizzle's idea is right (rebuild the UI as code), but we do not need Hyper Agent.** HyperFrames already does
   `capture <url>` and renders HTML to MP4 (both TESTED). It is free (Apache 2.0).
4. **Cody's AI avatar UGC ads are blocked by our own rule** (`cut-build-video` rule 7: no AI avatars or
   AI-generated people, ZAB-54 open). Paid ads are tabled in BRIEF.md. Keep the idea of a static/short ad skill;
   drop the avatar part.
5. **Higgsfield on subscription credits covers almost every generative step** (video, voice via ElevenLabs v4,
   music via ElevenLabs Music, images, reframe, upscale). That beats the metered Kie.ai route in Cody's brief.
6. **Hard limits found by testing:** (a) generative video garbles any UI text, so product screens must be built
   in code, never generated; (b) this machine's Homebrew ffmpeg has no `ass` or `drawtext` filter, so ffmpeg
   cannot burn captions here; (c) amplitude-based silence cutting ate quiet words, so every machine cut needs a
   human check against a cut sheet.

## 2. What is installed (TESTED, 2026-11-19)

| Item | Result |
|---|---|
| `higgsfield account status` | devszerosum@gmail.com, ultra plan, 5,476.34 credits at start. The balance is shared with other sessions (GPT Image 2.0 spends at 6.5 each kept appearing), so do not plan on an exact figure. |
| `higgsfield model list --video` | 44 video job types, including Seedance 2.0 / 2.5 / 2.0 Mini, Kling 2.6 / 3.0 / 3.0 Omni / 3.0 Turbo / 4.0 / 4.0 Flash, Veo 3.1 / 3.1 Lite, Wan 2.6 / 2.7 / 3.0 / 3.0 Prime, MiniMax H3 / H3 Max, Grok Video 1.5, Happy Horse, FLUX 3 Video (+Edit), Gemini Omni Flash 1.1/1.2, Topaz upscale, video upscale, background remover. |
| Higgsfield audio models | `elevenlabs_v4`, `elevenlabs_v4_turbo`, `elevenlabs_music_v2`, `elevenlabs_music_v2_5`, `inworld_text_to_speech`, `qwen_audio_tts`, `seed_audio`, `sonilo_music`, `mirelo_text_to_audio`, `text2speech_v2`, plus data jobs `speech2text` and `clip_transcriber`. `higgsfield voices list` shows 24+ preset voices (cloned voices would show as type `element`). |
| Higgsfield workflows | `marketing_studio_video`, `marketing_studio_v2_video`, `marketing_studio_v2_reference2video`, `reframe`, `dubbing`, `voice_change`, `draw_to_video`, `kling3_0_motion_control`, `cinematic_studio_*`. UNTESTED. |
| `hyperframes` | Not on PATH, but `npx hyperframes` works: v0.9.70. `doctor`: Node 24, Chrome, FFmpeg 9.0.2, whisper-cpp, Docker all OK. Missing (optional): Kokoro TTS, MusicGen. Skills `hyperframes*`, `media-use`, `general-video` are installed in `~/.claude/skills`. |
| `ffmpeg` / `ffprobe` | 9.0.2 at `/opt/homebrew/bin`. Has `libx264`, `h264_videotoolbox`, `hevc_videotoolbox`, `prores_videotoolbox`. **No `ass`, `subtitles` or `drawtext` filter** (burn-in failed with "No option name near cap.ass"). HyperFrames warns loudness numbers are only comparable on ffmpeg 8.0.1. |
| whisper.cpp | `whisper-cli` at `/opt/homebrew/bin`. Models found: `ggml-large-v3-turbo.bin` (1.6 GB, in `~/.cache/high-frequency/weights/ggerganov/whisper.cpp/.../`), plus small and base in a client audit folder. Metal GPU is used. |
| Python | `faster-whisper` 1.2.1 installed. `mlx-whisper` is not installed (weights `mlx-community/whisper-large-v3-turbo` are cached, no runner). `mlx` module missing. |
| `auto-editor` | Not installed; `uvx auto-editor` works (v29.3.1, native binary download). |
| Local TTS / music | Kokoro-82M weights cached in `~/.cache/huggingface` but `kokoro_onnx` not installed. OmniVoice weights cached. ACE-Step 1.5 only partly cached. macOS `say` works (used as test speech). |
| Other | `yt-dlp`, `magick`, `deno`, `bun`, `uv`, `pipx` present. `sox`, `piper` missing. |
| Paper MCP | Failed to connect this session (ECONNREFUSED). Not needed for the video stack; flag for whoever uses it. |

## 3. Tests run and what they showed

Test clip: 19.9 s synthetic speech (macOS `say`, 1080x1920 solid background) with two "um", one "uh" and two long
pauses. Real recordings will behave differently (see risks). Script: `video-tests/rough-cut-pipeline.py`.

| # | Test | Result |
|---|---|---|
| T1 | `whisper-cli` large-v3-turbo, word timestamps (`-ml 1`) | 19.9 s of audio in **1.3 s** (1.6 s wall). Word-level JSON worked. Whisper **kept** the fillers ("um", "uh") with default settings, so a word-list filler cut is possible. Caution: a word's end time can include the silence after it ("marketing" 4.65-7.07 s), so word times alone leave dead air. |
| T2 | `auto-editor` 29.3.1, `--edit audio:threshold=4% --margin 0.15sec` | 19.9 s to 13.8 s in **0.6 s**. **But it also removed quiet real words** ("today", "adds captions"), found by re-transcribing the output. Threshold must be tuned per mic and the result reviewed. |
| T3 | Filler removal: whisper word list, regex on um/uh/er/hmm, ffmpeg `select`/`aselect` | Worked (fillers dropped, audio and video stay in sync). |
| T4 | ffmpeg caption burn-in (`ass` filter) | **Failed**: filter missing in this ffmpeg build. Needs a different ffmpeg build or HyperFrames. |
| T5 | HyperFrames: new vertical composition (1080x1920) with the cut video, word-synced uppercase captions (3 words per card) and a progress bar. `hyperframes check` then `render` | Check caught a real bug (a CSS `scaleX` clashing with a GSAP tween), fixed, then passed (one craft warning: last line on screen only 0.57 s). Render: 12.8 s video in **6.8 s** (hardware GPU), 31 s wall including start-up. Output H.264 1080x1920 30 fps + AAC, 614 KB. |
| T6 | `hyperframes capture https://zerosumsolutions.com` | 59 s wall. 14 screenshots, 31 assets, 3 sections, fonts (Newsreader, Geist, Geist Mono). The tool itself warned the capture was thin (2 assets dropped). Good as a brand and token source; not a logged-in app capture. |
| T7 | Higgsfield `seedance_2_0` text-to-video, 5 s, 9:16, 720p, audio off, `--wait` | Completed in **146 s**, cost estimate 22.5 credits, **job ID `10da2f31-23c1-4de7-8667-0359e395939b`** (2026-11-19 09:55 UTC). Output 720x1280, 24 fps, H.264. Lighting and depth of field were convincing. **The laptop screen text was gibberish** ("Cardgyn", scrambled calendar). Conclusion: b-roll yes, product UI never. Note: `--mode fast` returned "Not found" on this account, so only `std` was usable. |
| T8 | Credit estimates (`higgsfield generate cost`, 5 s unless noted) | Seedance 2.0 **22.5**; Seedance 2.5 **35** (8 s 1080p: **128**); Kling 4.0 **16.25** (10 s 1080p: 32.5); Kling 4.0 Flash 15; Kling 3.0 Turbo **7.5**; Veo 3.1 (8 s) **32**; Veo 3.1 Lite (8 s) **12**; Wan 3.0 8.75; Wan 3.0 Prime 15; MiniMax H3 10; Grok Video 1.5 22.5; Happy Horse 12.5; GPT Image 2.0 **6.5**; ElevenLabs Music v2.5 (30 s) **4.36**; Seed Audio 0.1. |

## 4. Ranked recommendation per pipeline step

Cost key: **FREE** = local or open source; **SUB** = inside a subscription we already pay (Higgsfield ultra);
**NEW** = new paid subscription (needs approval); **METERED** = per-use API (only vendors on the billing-lanes OK list).

### 4.1 Capture
1. Phone or Mac camera plus screen recording, native 9:16 for the talking head. FREE.
2. Tella recorder (screen + cam, 9:16 canvas, safe-zone guides added Nov 6). NEW. Only if the Tella trial is approved.
3. Instagram Edits (free app; the `metapilot-native` MCP exists only on Alex's Mac). Treat it as Alex's finishing
   tool, not the pipeline's backbone, because the pipeline must run on this machine and in CI-like loops.

### 4.2 Rough cut (silence, fillers, takes)
1. **FREE, tested:** `auto-editor` (silence) + whisper.cpp large-v3-turbo (word timestamps, filler list) +
   a cut sheet (JSON: kept ranges, dropped ranges, reason). Mandatory human review of the cut sheet before render.
   Improve on T2: use ffmpeg `silencedetect` or whisper's VAD flag for boundaries, and keep a margin of 0.15 s or more.
2. **NEW, strongest paid option:** Tella agent and MCP. Per its changelog (CLAIM, vendor): silence and filler removal in
   the API/MCP (Jul 10 and Nov 6, 2026), batched edits (up to 200 per call, Aug 21), agent in public beta
   (Oct 16), credits 4,500/month on Pro and 9,000 on Premium. Pro $13 and Premium $19 per user per month,
   billed annually (tella.com/pricing, fetched 2026-11-19; the page does not say which plan carries MCP access).
3. NEW: Descript (Underlord). Prices disagree across sources ($16-24 Hobbyist to $50-65 Business per editor per month);
   AI edits cost credits. Skip: no advantage over Tella for our case.
4. Other free option seen: `erm` (faster-whisper plus three audio detectors for fillers that Whisper hides). Try it
   only if Whisper keeps missing fillers on real footage.
- Not recommended for transcription: Parakeet (faster on short clips per one M4 test, 0.5 s vs 1.0 s, but about 25 languages and weaker
  on noisy multi-speaker audio in a user report). Whisper large-v3-turbo is already fast enough (15x real time here).

### 4.3 Captions
1. **FREE, tested:** HyperFrames HTML captions from whisper word timestamps (word or 3-word cards, our brand font).
   ~450 caption and transition blocks in its registry (`npx hyperframes add`; per repo README, 86.7k stars at capture).
   The `embedded-captions` route is the matching skill.
2. Tella captions (Nov 13: outline, background, borders; SRT/VTT download) or Instagram Edits auto-captions as a
   human fallback. FREE (Edits) or NEW (Tella).
3. Avoid: ffmpeg burn-in on this machine (no libass). Fix only if wanted: `brew install ffmpeg-full` or a static build.

### 4.4 Motion graphics and titles
1. **HyperFrames** (FREE, Apache 2.0, no per-render fees; deterministic frame-by-frame render in headless Chrome + FFmpeg;
   `check`, `snapshot`, `inspect`, `diff` give agents verification gates). TESTED.
2. Remotion (React). Mature and widely compared as more polished, but source-available: free only for individuals and
   companies of up to 3 people; above that $25 per seat per month (Creators) or $0.01 per render with a $100 monthly
   minimum (Automators); Enterprise from $500 per month (remotion.dev/docs/license/pricing.md, fetched 2026-11-19).
   Our team is three friends today, so it is free now but would flip to paid with a fourth person. Use it only if a HyperFrames
   result is visibly worse on a specific effect.
3. Motion Canvas (MIT, TypeScript canvas, procedural). Smaller ecosystem (~8k weekly npm downloads per a 2026 blog vs
   ~60k for Remotion; low-confidence figures). Best for diagrams and explainers; not needed.
- Note: community comparisons call HyperFrames "token hungry" and less polished on design than Remotion (anecdotal, one thread).
  Counter: use the `design-style` skill and registry blocks, and gate every render on `hyperframes check`.

### 4.5 Product UI recreation for demo videos (the Sizzle step)
1. **HyperFrames `capture` + agent-built HTML recreation**, with our own tokens (zs-design). TESTED for capture (T6).
   For logged-in canvas-app flows: drive the real app with `agent-browser` (headless, on a demo account), save DOM,
   screenshots and text, then have the agent rebuild each screen as a HyperFrames HTML component (hide secrets, show
   the key action, animate the cursor). This is exactly what the Sizzle brief describes at 01:36-01:54 and 03:56.
2. Real screen recording (Tella, QuickTime, `ffmpeg` avfoundation) with HyperFrames overlays (zoom, callouts, captions).
   Best for the daily build video because "nothing faked" is voice rule 9.
3. **Do not use generative video for UI** (T7: garbled text).
- Guardrail copied from the Sizzle brief's open question: a recreated UI is stylized, so label it ("simplified") and have
  a person check that it does not misstate product behavior. Use a dedicated demo account for any login.

### 4.6 AI b-roll and generative video
All on **SUB** (Higgsfield credits). Log every job ID in the post's cut sheet. Rules: no AI-generated people (rule 7,
ZAB-54 open), no UI text, label as AI on the platforms (see 6).
1. **Seedance 2.0** at 720p for realistic desk, hands-free scene and abstract b-roll: 22.5 credits per 5 s (TESTED, 146 s).
   Up to 9 image refs, 3 video refs, 3 audio refs; 480p to 4K; 4-15 s.
2. **Kling 4.0** (16.25 per 5 s, 32.5 per 10 s at 1080p; 9:16 and 21:9; text-to-video, image-to-video, reference-to-video, video-edit).
   One comparison reports Kling led on text rendering and framing; UNTESTED here. Cheapest quality tier.
3. **Veo 3.1 Lite** (12 credits per 8 s) for cheap native-audio clips; Veo 3.1 (32 per 8 s) when dialogue-like audio matters.
   Reviews rate Veo's audio best; no source gives a trustworthy lip-sync ranking (clipspeed and others, vendor-written).
4. Seedance 2.5 (35 per 5 s; 128 for 8 s at 1080p): newer, longer (4-30 s per a vendor comparison), but 5x the price of Kling 3.0 Turbo.
   Use for a hero shot only.
5. Cheap drafts: Kling 3.0 Turbo 7.5, Wan 3.0 8.75.
- Budget sense: 5,300 credits is about 235 Seedance 2.0 clips or about 440 Veo Lite clips, shared with other sessions and with images.
- Cody's trick (generate 480p, upscale with ffmpeg, add blur; brief 33:33) is a cost hack for metered Seedance. On Higgsfield, use
  `video_upscale` or Topaz if needed; check cost first.

### 4.7 Voice
1. **The founders' own voices** for all build-in-public videos (the brand is three real friends).
2. For explainers or product videos only: **ElevenLabs v4 via Higgsfield** (SUB; params need a `dialogue` array).
   `seed_audio` costs 0.1 credit and is useful for scratch tracks. Cloned voices only with the person's written consent.
3. FREE local fallback: Kokoro-82M (weights already cached; install `kokoro-onnx soundfile`, which HyperFrames `doctor` also suggests).
   macOS `say` for timing drafts only.
- Not used: HeyGen avatar voice, Hyper Agent voice (Sizzle brief names no voice tool).

### 4.8 Music and sound
1. Platform libraries inside the app at posting time (TikTok limits the Commercial Music Library to Business accounts; Meta's
   Sound Collection for Instagram and Facebook business use; Adobe help page, fetched 2026-11-19). A human adds it when posting. FREE.
2. Generated beds: **ElevenLabs Music v2.5 via Higgsfield**, 4.36 credits for 30 s (SUB). ElevenLabs' Music Marketplace
   licensing page says its social tier is for personal channels and business use needs the Paid Marketing tier. **Check the
   license that applies to output made through Higgsfield before using it on the business account.** UNVERIFIED.
3. HyperFrames `beats` and `normalize-audio` for beat sync and loudness (CLAIM from the CLI help; not run).

### 4.9 Thumbnails and covers
1. **HyperFrames still frame** (`snapshot`) from the same brand template as the video: FREE, always on brand, versionable.
2. GPT Image 2.0 on Higgsfield (6.5 credits) for illustrative covers; the `higgsfield-youtube-thumbnail` skill exists for YouTube.
3. Paper MCP may be used for our own design drafts but not inside the canvas product (ToS); it was down today.

### 4.10 Reframing
1. Record vertical natively. 2. HyperFrames composition scales and crops a 16:9 recording into 9:16 with our safe-zone overlay (FREE).
3. Higgsfield `reframe` workflow (SUB, credits by duration). UNTESTED.

### 4.11 Publish and schedule (gated by "a person approves every public post")
1. **A person posts from the native app** (Instagram/TikTok scheduling inside the app), using the cut sheet: simplest, fully
   compliant, no API audit. FREE.
2. Tella direct publish (Instagram reels and trial reels Oct 30 and Nov 13, TikTok Sep 30; scheduling up to 30 days ahead):
   convenient, but only with a human pressing publish. NEW.
3. Postiz (AGPL-3.0, self-host, free) or a hosted scheduler: needs its own TikTok developer app. TikTok says unaudited API
   clients can only post privately, and audit is separate from app review (developers.tiktok.com, Direct Post reference,
   updated 2026-08-04). Not worth the effort before the Jan 27 launch.

## 5. Verdict against the four briefs

| Brief | What it suggests | Verdict |
|---|---|---|
| **Louise / Tella** (vKobP6DkC1E) | Tella MCP for media library, silence and filler removal, motion graphics, direct publish; Notion databases; Grok Bot as hub | Valid and now richer than the brief says (changelog). **Adopt the research and planning loop; use the Tella editor as an approval-gated trial, not a dependency.** Her results are self-reported and the guest works at Tella. Our local chain does the same cuts free. Beats-the-brief: HyperFrames gives deterministic captions and graphics under our brand, and Higgsfield gives b-roll the brief lacks. |
| **Mousebot / OpenMouse** (vPQGXZMCkJU) | Free open-source agent host with VMs, calendar, inbox | Orchestration only, not a video tool. Out of scope here. Fit with the video chain: it can schedule the daily job and hold the approval inbox. |
| **Sizzle** (5tfsjosgu6o) | Agent rebuilds product UI in code, adds motion, cuts founder footage | **Copy the method, not the product.** HyperFrames `capture` and HTML components are the open equivalent (tested). Add the stylization label. Hyper Agent's "free first video" is an affiliate-linked trial; no model or renderer is named in the video. |
| **Cody Schneider / Graft** (uJuxenfe-NU) | Warehouse plus static-ad and AI-avatar UGC skills; about $4-5 per UGC ad | **Mostly not for us now.** Paid ads are tabled; avatar UGC breaks rule 7. Keep: JSON prompt logging per generation (join to performance later), vision-model quality gate loop (2-3 passes), and the idea of a swipe library. Cost claims are the vendor's. |

## 6. Risks and rules the pipeline must enforce

- **Approval gates:** the pipeline outputs a file plus a cut sheet and never posts. Any publish tool (Tella, Postiz) stays
  behind a person.
- **New spend:** Tella, Descript, ElevenLabs direct, Remotion company license, hosted schedulers all need a yes. Higgsfield
  credits are already paid; log job IDs.
- **AI labels:** TikTok requires labels on realistic AI-generated video, audio or images (TikTok newsroom and policy summaries,
  2026); Instagram labels AI content and, since 2026-08-31 per one source, requires a label on profiles featuring AI-generated people.
  Label any generative b-roll.
- **Real-people footage:** rule 7 (no AI people), rule 8 (blur secrets on screen), rule 9 (nothing staged). Build a secret-scan
  step into the render gate (frames of terminals and dashboards).
- **Machine cuts need review:** T2 proved an amplitude cut removes quiet words. Output a cut sheet, require a human pass.
- **Tool drift:** HyperFrames is at v0.9.70 and moves fast; pin the version per project (`upgrade --project . --check`).
- **ffmpeg build:** no libass or drawtext here; do not write a pipeline step that depends on burning subtitles with ffmpeg.

## 7. Not tested (do these next, in order)

1. Higgsfield `elevenlabs_v4` and `elevenlabs_music_v2_5` end to end, and the `marketing_studio_video` workflow.
2. Kling 4.0 vs Seedance 2.0 on the same prompt (text rendering, hands, 9:16 framing).
3. A real recording (not synthetic speech): tune auto-editor threshold and compare with a VAD-based cut.
4. `reframe` workflow; Topaz upscale.
5. Tella free trial on one real video, via the owner's approval.
6. Install `kokoro-onnx` for a free voice fallback; try `ffmpeg-full` only if burn-in is wanted.

## 8. Test files (`video-tests/`)

- `seedance2-broll-9x16-5s.mp4`: Higgsfield job `10da2f31-23c1-4de7-8667-0359e395939b` (22.5 credits; shows the UI-text failure).
- `hyperframes-captioned-test-9x16.mp4` and `hyperframes-captioned-test.index.html`: HyperFrames render of the captioned,
  filler-cut test clip (the source is synthetic speech, so this proves the plumbing, not the final look).
- `rough-cut-pipeline.py`: whisper.cpp word timestamps plus filler cut (its last step, ffmpeg caption burn-in, fails on this ffmpeg;
  captions are done in HyperFrames instead).

## 9. Sources (fetched or searched 2026-11-19)

- Tella pricing: https://www.tella.com/pricing ; changelog: https://www.tella.com/docs/changelog.md ; agent: https://www.tella.com/agent ;
  agentic editing: https://www.tella.com/edit-with-ai/agentic-video-editing.md
- HyperFrames: https://github.com/heygen-com/hyperframes (Apache 2.0, 86.7k stars at capture); docs https://hyperframes.heygen.com
- Remotion license and pricing: https://www.remotion.dev/docs/license/pricing.md ; vs Motion Canvas: https://www.remotion.dev/docs/compare/motion-canvas
- Descript pricing reviews (conflicting): https://saascrmreview.com/?p=17083 , https://costbench.com/software/ai-video-generators/descript/
- Video model comparisons (vendor and reseller blogs, directional): https://www.krea.ai/blog/seedance-2-5-vs-veo-3-1-which-is-better-full-comparison-2026 ,
  https://www.cometapi.com/kling-4-0-vs-seedance-2-5/ , https://www.clipspeed.ai/blog/ai-video-native-audio.html
- Parakeet vs Whisper on Apple Silicon: https://soniqo.audio/benchmarks , https://spokenly.app/blog/parakeet-vs-whisper
- `erm` filler remover: https://pypi.org/project/erm/ ; auto-editor: https://github.com/WyattBlue/auto-editor
- Instagram Edits: https://planoly.com/blog/instagrams-edits-app-review , https://www.socialmediatoday.com/news/edits-gets-ig-links-weekly-ideas-and-new-video-effects-features/809644/
- TikTok Direct Post / audit: https://developers.tiktok.com/docs/en/content-posting-api-reference-direct-post
- Postiz vs Buffer vs Blotato: https://postiz.com/compare/postiz/buffer , https://docs.postiz.com/providers/tiktok
- ElevenLabs Music Marketplace licensing: https://elevenlabs.io/docs/overview/capabilities/music/marketplace ;
  TikTok Commercial Music Library note: https://helpx.adobe.com/premiere/mobile/add-audio/personal-versus-commercial-music-use.html
- AI labels: https://billo.app/blog/ai-labeling/ , https://newsroom.tiktok.com/tiktok-ssa-shares-more-ways-to-spot-shape-and-understand-ai-generated-content?lang=en-ZA
- Local checks: `higgsfield account|model|generate cost|voices|workflow`, `npx hyperframes doctor|check|render|capture`, `whisper-cli`, `uvx auto-editor`, `ffmpeg -filters`.
