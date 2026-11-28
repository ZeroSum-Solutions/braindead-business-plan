# Social studio mobile: landscape research

Checked on 2026-11-28. Scope: open-source editors, phone-editor parity, on-phone tech, schedulers and platform APIs, trend intel, open content agents. Elephant-Goldfish skipped as asked.

How to read this file:
- GitHub numbers (stars, licence, last push, latest release) come from `gh repo view` run on 2026-11-28. Source for those rows: `https://github.com/<owner>/<repo>`.
- Web claims carry the URL I read and "(checked 2026-11-28)".
- "NOT VERIFIED" marks claims I could not confirm from a primary source. "CONFLICT" marks two sources that disagree.
- Some pages were read through a summarising fetch tool, not word for word. Treat exact numbers from those as "per the page as summarised" and re-check before you build on them.

---

## 1. Open-source video editors and what we can lift

### 1.1 OpenCut (the one Devin named)

| Fact | Value | Source (checked 2026-11-28) |
|---|---|---|
| Licence | MIT | https://github.com/OpenCut-app/OpenCut |
| Stars | 99,523 | same |
| Last push | 2026-09-24 | same |
| Latest release | v0.3.0, 2026-04-15 | https://github.com/OpenCut-app/OpenCut/releases/tag/v0.3.0 |
| Repo layout today | `apps/{api,desktop,web}`, `crates/`, Cargo workspace, moon/proto toolchain | `gh api repos/OpenCut-app/OpenCut/contents` |
| Status | README says "OpenCut is being rewritten from the ground up". The previous version lives at `opencut-app/opencut-classic` (MIT, 302 stars, last push 2026-05-17) "which is the one to reach for today". opencut.app still runs classic. The rewrite sits at new.opencut.app. | https://github.com/OpenCut-app/OpenCut (README) and https://github.com/opencut-app/opencut-classic |
| Contributions | Not taking outside contributions yet while architecture is designed | README |

What the v0.3.0 release notes say about the engine (https://github.com/OpenCut-app/OpenCut/releases/tag/v0.3.0):
- Time is an integer tick count, `MediaTime`, at 120,000 ticks per second (defined in Rust). Frame rates are rationals. 23.976 = 5,005 ticks/frame, 29.97 = 4,004, 30 = 4,000. All timecode maths is in Rust, exposed through WASM.
- Tracks are typed: `SceneTracks` has `overlay`, `main` (one `VideoTrack`) and `audio`.
- The WebGL renderer was replaced by a Rust/wgpu compositor compiled to WASM (compositor, effects, masks, gpu, time crates).
- Features listed in 0.3.0: masks, keyframe graph editor (bezier easing), speed and volume with pitch hold, canvas backgrounds, custom canvas size, stickers, import of transcript files for captions, auto-captions, multi-select move.
- Ripple editing is diff-based (`src/lib/ripple/`).

Mobile and agent/MCP:
- Mobile: the rewrite plan draws Web, Desktop, Android and iOS all on one Rust core (tracking issue #811, updated 2026-09-08, https://github.com/OpenCut-app/OpenCut/issues/811). No shipped mobile app. Open issues ask for a native mobile app (#14), Flutter (#241) and a pivot to desktop with Rust (#881). Issue #897 is "field notes from shipping mobile touch editing on the classic editor" (https://github.com/OpenCut-app/OpenCut/issues/897).
- MCP/agent: planned, not shipped as far as I can see. Issue #811 lists "MCP server: for AI agents", "Headless mode", "Editor API", "Plugin system", "Scripting tab". Issue #867 "M1: Engine Core + Editor API + Plugin API + MCP Server + Headless Runtime" is closed (https://github.com/OpenCut-app/OpenCut/issues/867). NOT VERIFIED: whether closed means delivered. I did not read its body or the code. Issue #868 is a third-party RFC for an agent bridge (https://github.com/OpenCut-app/OpenCut/issues/868).
- Reuse verdict: lift the data model ideas (tick-based `MediaTime`, typed tracks, command/ripple pattern). Do not depend on the engine yet: it is mid-rewrite, closed to contributions, and its mobile path is a plan. Classic is a React web editor that runs in a browser; usable as a reference for touch editing.

### 1.2 Other candidates

| Project | Licence | Stars | Last activity | What we could lift | Risk |
|---|---|---|---|---|---|
| openfilm/openfilm | MIT | 9,660 | pushed 2026-11-27, v0.4.1, repo created 2026-10-04 | An agent-plus-editor design: agent and human edit the same files; editors (Screening, Edit, Canvas, Color); exports to Final Cut, Premiere, Resolve; installs as a skill via `npx skills add openfilm/openfilm` (needs Node 22.2+ and ffmpeg). Source: https://github.com/openfilm/openfilm (README) | Young (about 2 months old). Desktop app is macOS/Windows; no mobile. |
| browser-use/video-use | MIT | 31,687 | pushed 2026-10-08 | Claude Code skill: cuts filler words, 30 ms audio fades at cuts, burns subtitles, spawns sub-agents for HyperFrames/Remotion/Manim overlays, self-checks every cut, keeps `project.md` session memory. Needs an ElevenLabs key for transcription. Source: https://github.com/browser-use/video-use | Depends on ElevenLabs (metered). Pattern is the value, not the code. |
| heygen-com/hyperframes | Apache-2.0 | 91,710 | pushed 2026-11-28 | Already installed. HTML-to-video renderer for overlays and captions on the Mac. Source: https://github.com/heygen-com/hyperframes | Not an editor. |
| 0xsline/OpenChatCut | AGPL-3.0 | 3,382 | pushed 2026-11-12, v0.2.17 | Conversational editor with multitrack timeline, MCP, Remotion rendering. Source: https://github.com/0xsline/OpenChatCut | AGPL: copying code into a closed app is a problem. Study only. |
| pireel/pireel | AGPL-3.0 | 1,521 | v2026.11 | Captions, cuts, B-roll, export to Premiere/Resolve, MCP. https://github.com/pireel/pireel | AGPL. |
| MartinDelophy/ai-video-editor | MIT | 1,016 | pushed 2026-11-28, v1.0.12 | "Creators and AI agents edit the same real timeline", local first. https://github.com/MartinDelophy/ai-video-editor | Small, young. NOT VERIFIED beyond the description. |
| ronak-create/FableCut | MIT | 829 | pushed 2026-11-27, v1.21.0 | Zero-dependency browser editor with JSON timeline, MCP and REST, live reload. A clean example of a JSON timeline an agent can drive. https://github.com/ronak-create/FableCut | Small, young. |
| FireRedTeam/FireRed-OpenStoryline | Apache-2.0 | 3,758 | pushed 2026-07-31 | Agent plans edits with LLM, tool orchestration, human in the loop, reusable "Style Skills". https://github.com/FireRedTeam/FireRed-OpenStoryline | Python research code; stale-ish. |
| AIEraDev/Clypra | MIT | 3,389 | pushed 2026-11-28, v1.6.9, created 2026-04-26 | Tauri v2 + Rust + React 19 editor. README says iOS and Android "via Capacitor". Multi-track timeline, VideoToolbox decode. https://github.com/AIEraDev/Clypra | Mobile claim only from README; I did not run it. Telemetry is built in. NOT VERIFIED that mobile builds work. |
| omni-media/omniclip | MIT | 1,473 | pushed 2026-11-27, no release | Browser editor. Stack NOT VERIFIED (I believe WebCodecs; not read from the repo). https://github.com/omni-media/omniclip | Small; no releases. |
| diffusionstudio/core | MPL-2.0 | 1,250 | last release v1.1.1 2024-10-29, pushed 2025-11-18 | WebCodecs compositing engine in TypeScript. https://github.com/diffusionstudio/core | Release stale for 13 months. MPL-2.0 is file-level copyleft. |
| remotion-dev/remotion | Custom "Remotion License" | 76,241 | v4.0.547, 2026-11-24 | React-to-video. Free for individuals, for-profit organisations up to 3 employees, non-profits, evaluation. Company licence for larger for-profits. Forbidden: copying or modifying Remotion to sell your own derivative. https://github.com/remotion-dev/remotion/blob/main/LICENSE.md | Licence terms depend on team size. A render server for Devin's own use fits the free tier (my reading, not legal advice). A product that sells Remotion-based rendering to others may not. |
| motion-canvas/motion-canvas | MIT | 20,437 | last release v3.17.2 2024-12-14, pushed 2026-07-02 | Code-drawn animation. https://github.com/motion-canvas/motion-canvas | Animation tool, not an editor. Slow release cadence. |
| redotvideo/revideo | MIT | 4,248 | pushed 2026-07-15, no release tag | Programmatic video library (I believe a Motion Canvas fork: NOT VERIFIED). https://github.com/redotvideo/revideo | No tagged releases. |
| etro-js/etro | GPL-3.0 | 1,158 | v0.14.1 2026-08-12 | Browser video-editing library. https://github.com/etro-js/etro | GPL-3.0 limits reuse. |
| mltframework/mlt | LGPL-2.1 | 1,889 | v7.42.0 2026-10-03 | Multimedia framework behind Shotcut and Kdenlive. Good server-side renderer for XML timelines. https://github.com/mltframework/mlt | C library; no mobile story that I verified. |
| mltframework/shotcut | GPL-3.0 | 15,820 | v26.11.15 2026-11-16 | Desktop editor. Reference UX only. https://github.com/mltframework/shotcut | GPL. |
| KDE/kdenlive | GPL-3.0 | 6,208 | pushed 2026-11-28 | Desktop editor on MLT. Reference only. https://github.com/KDE/kdenlive | GPL. |
| olive-editor/olive | GPL-3.0 | 9,166 | pushed 2024-12-05, no release | Reference only. https://github.com/olive-editor/olive | Stale since Dec 2024. |
| mifi/lossless-cut | GPL-2.0 | 46,493 | v3.70.2 2026-10-28 | Lossless trim/cut with ffmpeg. Idea: stream-copy cuts for speed. https://github.com/mifi/lossless-cut | GPL. |
| WyattBlue/auto-editor | Unlicense | 6,195 | v31.10.0 2026-11-23, pushed 2026-11-28 | Silence/motion-based auto-cut engine. Public domain, so you can lift code freely. https://github.com/WyattBlue/auto-editor | None on licence. Command-line tool, not a library for iOS. |
| modelscope/FunClip | MIT | 6,650 | v2.2.1 2026-09-01 | FunASR transcript plus LLM-assisted clipping with Gradio UI. https://github.com/modelscope/FunClip | Chinese-first ASR (FunASR). |

Mobile editor options (SDKs and widgets):

| Project | Licence | Stars | Last activity | Note |
|---|---|---|---|---|
| hm21/pro_video_editor (Flutter) | BSD-3-Clause | 100 | v2.55.0, pushed 2026-11-27 | Widget, active. https://github.com/hm21/pro_video_editor |
| LeGoffMael/video_editor (Flutter) | MIT | 500 | pushed 2025-04-12 | Stale. https://github.com/LeGoffMael/video_editor |
| maitrungduc1410/react-native-video-trim | MIT | 178 | v8.3.1 2026-11-13 | Trim UI only. https://github.com/maitrungduc1410/react-native-video-trim |
| Banuba ve-sdk-react-native / flutter | repo shows MIT (React Native) | 16 / 30 | pushed 2026-11 | Wrapper repos for a commercial SDK. The SDK itself needs a licence token (my understanding, NOT VERIFIED). https://github.com/Banuba/ve-sdk-react-native |
| imgly/vesdk-ios-build | "other" (commercial) | 115 | pushed 2026-11-04 | Commercial SDK. https://github.com/imgly/vesdk-ios-build |
| iOS Swift timeline repos (VideoEditorSwiftUI 56 stars, YiVideoEditor 138, mini-cut 90) | mixed | small | all last pushed 2021-2023 | I found no maintained open-source CapCut-like editor for native iOS. Search: `gh search repos "ios video editor swift"`, 2026-11-28. |

Takeaway for section 1: there is no maintained open-source CapCut-like iPhone editor. The reusable parts are (a) timeline data models and agent-editable JSON timelines (OpenCut, FableCut, OpenFilm), (b) auto-cut logic (auto-editor, video-use), (c) server render (HyperFrames, ffmpeg, MLT).

---

## 2. Parity targets: CapCut mobile and Instagram Edits

Sources are weaker here. Meta's own pages were not read directly; CapCut's official page returned 404 (https://www.capcut.com/tools/video-editor-app, 2026-11-28). Treat lists as indicative.

### 2.1 Instagram Edits (feature facts)

From NapoleonCat's walkthrough, dated 28 July 2025 (https://napoleoncat.com/blog/instagram-edits/, checked 2026-11-28):
- Multi-track timeline with layers; add clips from gallery or camera, reorder, split; timeline zoom for frame-precise edits.
- Speed and volume per layer.
- Layer types: text, audio, captions, voiceover, stickers, sound effects, visual effects, transitions, overlays.
- Keyframes for movement, focus or opacity.
- Custom filter presets; brightness, contrast, saturation.
- Text animation (fade in, typewriter), fonts, outline, shadow, background.
- Green screen; AI cutout of a subject.
- Audio: trending music, SFX, voiceover recording, voice effects, beat markers, "Cut silences" for voiceovers.
- Planning: Ideas tab (sticky notes, saved reels and audio), Inspiration tab (trending audio), Projects tab with folders and templates, Insights tab.
- Export: save to device or open in Instagram; drafts.

From Hypebeast, published 2026-06-12 (https://hypebeast.com/2026/6/instagram-edits-app-adds-beat-markers-and-ai-tools, checked 2026-11-28): automatic beat markers; preset animations imitating camera movement; Inspirations tab; conversational AI assistant that brainstorms and analyses performance; 4K export without watermark; clips up to 10 minutes; live insights dashboard. The Meta December 2025 update is described as adding a frame-accurate timeline, auto-enhance, green screen and transitions (via search snippet of https://about.fb.com/news/2025/04/introducing-edits-streamlined-video-creation-app/, NOT read in full).

CONFLICT/gap: NapoleonCat (July 2025) lists keyframes; a JPost snippet earlier described keyframes as "in development". I did not find a Meta page that settles the date they shipped.

Not found: whether Edits can schedule posts. NapoleonCat says scheduling goes through a separate tool.

### 2.2 CapCut mobile (indicative only)

Secondary sources (https://apps.apple.com/us/app/-/id1500855883 listing via search snippet, Hollyland guide, blog reviews; all checked 2026-11-28):
- Auto captions (speech recognition) exist; free-tier limits unclear.
- Silence/filler removal exists ("auto cut"); one blog puts it behind Pro. CONFLICT between sources.
- Beat sync (cuts and transitions matched to music tempo).
- Keyframe animation listed as an advanced feature in the App Store listing.
- Templates are a core short-form feature.
- Pro price about $7.99 per month from one blog: NOT VERIFIED against an official page.
- I found no source for a feature called "Smart Cut".

### 2.3 Parity checklist for a touch-up editor (my synthesis)

Must have: trim, split, reorder, speed, volume, text and caption layer with styles, auto-captions from transcript, silence cut, music with beat markers, a few transitions, vertical 9:16 export, drafts.
Should have: keyframes on position/scale/opacity, templates for recurring formats, cutout/green screen, voiceover.
Skip for a prototype: AR effects, 4K, collaboration, a large effects library.

---

## 3. On-phone video tech in late 2026

### 3.1 Choices at a glance

| Layer | Option | Facts | Source (checked 2026-11-28) |
|---|---|---|---|
| Native capture and edit | AVFoundation (`AVCaptureSession`, `AVMutableComposition`, `AVAssetExportSession`) with VideoToolbox hardware codecs | Apple platform frameworks. I did not re-read Apple docs today; this is standing knowledge. | NOT VERIFIED today |
| ffmpeg on phone | FFmpegKit retired; continuation `arthenica/ffmpeg-kit-next` | Original repo README: "Update (July 2026) ... `FFmpegKit` has been officially retired." Continuation is FFmpegKitNext by the original author, LGPL-3.0, 213 stars, v9.0.2 published 2026-10-24, "distributed as source only", supports iOS, React Native, Flutter. | https://github.com/arthenica/ffmpeg-kit and https://github.com/arthenica/ffmpeg-kit-next |
| ffmpeg-kit forks | `akashskypatel/ffmpeg-kit-extended` (68 stars, Flutter and React Native plugin, pushed 2026-11-27); `ffmpegkit-maintained/ffmpeg` (26 stars, Android-focused, pushed 2026-11-24); `yuroyami/KiteFFmpeg` (14 stars, Kotlin multiplatform) | Small community forks; none vetted. | `gh search repos ffmpeg-kit --sort updated`, 2026-11-28 |
| "Retired in 2025" | I could not confirm the 2025 date from the sources I read; the README I read carries a July 2026 update. Standing memory says the retirement notice came in early 2025 and prebuilt binaries were pulled. | NOT VERIFIED |
| Web path | WebCodecs in iOS Safari | Caniuse shows iOS Safari full support from 26.0 and partial 16.4 to 18.7 (video only). The `VideoEncoder` page shows support from 16.4. The two pages disagree for 16.4-18.7. | https://caniuse.com/webcodecs and https://caniuse.com/mdn-api_videoencoder (CONFLICT) |
| WKWebView | Whether WKWebView exposes WebCodecs the same as Safari | Not addressed by any source I found. Test on device. | NOT VERIFIED |
| Mux/demux in JS | Mediabunny | MPL-2.0, 7,568 stars, v1.66.5 on 2026-11-26. "Pure TypeScript media toolkit for reading, writing, and converting video and audio files, directly in the browser." | https://github.com/Vanilagy/mediabunny |
| Mux/demux in JS | mp4box.js | BSD-3-Clause, 2,487 stars, v2.6.0 on 2026-11-20 | https://github.com/gpac/mp4box.js |
| React Native camera | react-native-vision-camera | MIT, 9,668 stars, v5.2.5 on 2026-11-25 | https://github.com/mrousavy/react-native-vision-camera |
| React Native drawing | @shopify/react-native-skia | MIT, 8,794 stars, v3.13.1 on 2026-11-25 | https://github.com/Shopify/react-native-skia |
| React Native animation | Reanimated | MIT, 11,103 stars, 4.8.0 on 2026-11-19 | https://github.com/software-mansion/react-native-reanimated |
| Cross-platform shells | Expo (MIT, 53,836 stars, pushed 2026-11-28); Capacitor (MIT, 17,156 stars, 8.6.3 on 2026-11-25) | Both active. | https://github.com/expo/expo and https://github.com/ionic-team/capacitor |
| Trim UI | react-native-video-trim | MIT, 178 stars, v8.3.1 on 2026-11-13 | https://github.com/maitrungduc1410/react-native-video-trim |

### 3.2 Speech to text

- WhisperKit (now in repo `argmaxinc/argmax-oss-swift`): MIT, 6,477 stars, v1.1.1 on 2026-10-08. "On-device Speech AI for Apple Silicon". https://github.com/argmaxinc/WhisperKit (redirects), checked 2026-11-28. Per Argmax it reaches back to iOS 17 and supports about 100 languages (https://www.argmaxinc.com/blog/apple-and-argmax via search result, NOT read in full).
- Apple SpeechAnalyzer / SpeechTranscriber: iOS 26, macOS 26 and later, on-device, system-managed model. About 10 languages per Argmax.
- Benchmarks CONFLICT. Argmax, June 2025, M4 Mac mini, macOS 26 beta: Apple 14.0 error rate at speed factor 70; whisper-small.en 12.8 at 35; whisper-base.en 15.2 at 111. Inscribe, July 2026, LibriSpeech: Apple 2.12% WER (clean) and 4.56% (other) versus WhisperKit Whisper Small 3.74% and 7.95%, with Apple about 3x faster on M2 Pro. Sources: https://www.gigazine.net/gsc_news/en/20260714-apple-speech-analyzer-benchmark/ and https://macrumors.com/2025/06/18/apple-transcription-api-faster-than-whisper (via search results, checked 2026-11-28). No independent long-form benchmark found. Test on Devin's own talking-head clips.

### 3.3 On-device LLM

- Apple Foundation Models framework ships with iOS 26 and gives apps access to the on-device Apple Intelligence model with no inference cost; structured output is mentioned by developers. Source: https://www.apple.com/newsroom/2025/09/apples-foundation-models-framework-unlocks-new-intelligent-app-experiences/ (checked 2026-11-28, via search snippet). The parameter count (about 3B), context window and any MLX Swift detail: NOT VERIFIED in this pass.
- Practical line (my assessment): on-device LLM is fine for short jobs (caption polish, hook rewrite, tags). Hook scoring across a long transcript and anything needing a large model belongs on the Mac or a hosted model.

### 3.4 What fits where (my assessment)

| Job | On phone | On Mac server |
|---|---|---|
| Record, preview, trim, split, reorder, speed, volume, text and caption layers, 1080x1920 export | Yes (AVFoundation) | Not needed |
| First AI edit: silence cut, filler removal, hook and clip picking | Possible but heavy; start with a plan JSON produced on the Mac | Yes: whisper.cpp or WhisperKit on the Mac, LLM, ffmpeg cuts |
| Captions as HTML/animated overlays | No | Yes: HyperFrames (ffmpeg 9.1 lacks drawtext, ass, subtitles filters, so burned-in captions must go through HyperFrames or another renderer) |
| Transcription of a 30 to 60 s clip | Yes (WhisperKit or SpeechAnalyzer) | Yes |
| Face-tracked reframe, long source to clips | No | Yes (OpenShorts-style) |
| Generative b-roll, music, voice | No | Via Higgsfield or other lane |
| Posting, schedule, analytics pull | No (phone only triggers) | Yes (Postiz plus own jobs) |

Reach: the Mac is reachable from the phone over Tailscale (Devin has it installed). I did not test throughput.

---

## 4. Schedulers and publishing/insights APIs

### 4.1 Open-source schedulers

| Project | Licence | Stars | Last activity | Facts | Risk |
|---|---|---|---|---|---|
| gitroomhq/postiz-app | AGPL-3.0 | 42,564 | v2.26.0 on 2026-11-13, pushed 2026-11-27 | Docs say it schedules to 34 social platforms (the CLI page says 28+: CONFLICT). Self-hostable (Postgres, Redis, storage). Public API (`POST /posts` with `now` and `schedule`, `POST /upload`, `GET /integrations`). CLI `npm install -g postiz` with `posts:create`, `posts:list`, `analytics:platform`, `analytics:post`, `upload`, `clipping:create` (long YouTube video to short clips). Agent skill: `npx skills add gitroomhq/postiz-agent`. README links an MCP server page (https://postiz.com/mcp) that I did not read. Create-post API limit: 90 per hour on self-host (100 on cloud), tunable with `API_LIMIT`. Self-hosting means you register your own developer app on each platform and pass its review. Sources: https://github.com/gitroomhq/postiz-app, https://docs.postiz.com/introduction, https://docs.postiz.com/cli/introduction.md, https://docs.postiz.com/public-api/introduction.md | AGPL: fine for internal use; if the app is offered to others over a network, source obligations apply. Heavy stack for a prototype. TikTok media must come from a public HTTPS URL on a verified domain (https://docs.postiz.com/providers/tiktok.md). |
| inovector/mixpost (Lite) | MIT | 3,971 | v2.6.0 on 2026-03-16 | Laravel app; repo is the free "Lite" version of the commercial Mixpost Pro. Pro/Enterprise features are paid (https://github.com/inovector/mixpost). | Lite is feature-limited; I did not list its platforms; last release 8 months old. |
| Others | not surveyed | | | OpenShorts mentions Upload-Post as its poster; Blotato `contentskills` (AGPL, 214 stars) wraps Blotato's service. https://github.com/mutonby/openshorts, https://github.com/blotato/contentskills | Not evaluated. |

### 4.2 Official APIs: what one developer can do with their OWN accounts

Honest summary first: each platform lets the developer post to their own account in some form, but the gate differs. Where I lack the primary line, I say so.

**Instagram (Graph API / Instagram Platform)**
- Account: publishing targets an Instagram professional account (Business or Creator). The page does not say a Facebook Page is always needed; the Facebook Login path uses a Page token, the Instagram Login path uses an Instagram User token. If the connected Page requires Page Publishing Authorization, you cannot publish until PPA is done. Source: https://developers.facebook.com/docs/instagram-platform/content-publishing/ (checked 2026-11-28).
- Permissions: Instagram Login path `instagram_business_basic` + `instagram_business_content_publish`; Facebook Login path `instagram_basic` + `instagram_content_publish` + `pages_read_engagement`. Same page.
- Reels: create container with `media_type=REELS` and a public `video_url`; poll container status about once a minute for up to 5 minutes; unpublished containers expire after 24 hours. Same page. Reel video specs (duration, size, aspect) were NOT on the page I read.
- Resumable upload (`rupload.facebook.com`) is "only for apps that have implemented Facebook Login for Business". Same page.
- No native scheduling parameter on that page: scheduling is done by your own app. Same page.
- Rate limit: the page says 100 API-published posts per rolling 24 hours, carousels count as one, but its carousel section says 50. CONFLICT inside one page. Check live with `GET /<IG_ID>/content_publishing_limit`.
- Dev mode: an app in Development mode can request permissions only from role users (admins, developers, testers) at standard or advanced access; live mode plus App Review is needed for non-role users. Source: https://developers.facebook.com/docs/development/build-and-test/app-modes. The page does not say in so many words that role users skip App Review. My reading: posting to your own account as an app role user should not need review; test this on day one. NOT VERIFIED end to end.
- Insights: on 2025-04-21 Meta deprecated `impressions` (media and user), `plays`, `clips_replays_count` and `ig_reels_aggregated_all_plays_count` and introduced `views` for feed, story and reels. `ig_reels_avg_watch_time`, saves and shares remain documented for reels. Sources: https://developers.facebook.com/docs/instagram-platform/changelog and https://developers.facebook.com/docs/instagram-platform/reference/instagram-media/insights/ (via search results; the direct reference pages returned 404 when I fetched, so metric names are from snippets). CONFLICT: one snippet still described `impressions` for reels. Re-check the live reference.

**TikTok (Content Posting API and Display API)**
- Unaudited clients: all content is restricted to private viewing (`SELF_ONLY`); the account must be private at posting; up to 5 users may post in a 24-hour window; only an audit lifts this. A per-creator cap of "typically around 15 posts per day" applies to all clients. The page does not mention a sandbox; test-only clients are not allowed. Source: https://developers.tiktok.com/doc/content-sharing-guidelines (checked 2026-11-28).
- Setup needs a developer account, a public HTTPS site for terms and privacy, domain verification, and scopes `video.publish`, `video.upload`, `user.info.basic` (Postiz setup list: https://docs.postiz.com/providers/tiktok.md).
- Meaning for Devin: with no audit he can post his own videos to his own account only as private drafts-style posts, which is enough to demo the pipeline but not to publish publicly. The audit takes days to weeks per third-party guides (NOT VERIFIED from TikTok).
- Analytics: `video.list` (v1 page notes a v2 `/v2/video/list/`) returns the user's public videos, with `view_count` and other fields when requested. https://developers.tiktok.com/doc/tiktok-api-v1-video-list/ (via search result). Scopes and approval for v2 were NOT VERIFIED. The Research API is for approved researchers, not creators (https://developers.tiktok.com/docs/en/research-api-faq).

**YouTube (Data API v3 and Analytics API)**
- Default quota: 10,000 units per day for most endpoints, plus 100 `search.list` calls and 100 `videos.insert` calls per day. More quota needs an audit. Source: https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits (checked 2026-11-28).
- Private-until-audited rule: the fetch tool reported that this page says uploads from unverified projects "aren't restricted to private viewing mode". I recall an older rule that unverified projects created after 2020-07-28 are forced to private. CONFLICT with my memory; NOT VERIFIED either way. Test one Short upload from a fresh project before you design around it.
- Analytics: the Analytics API exposes `views` and `engagedViews`. Meta-style change: Shorts `views` now counts starts and replays, and `engagedViews` keeps the old definition. Owners can query both. Source: https://developers.google.com/youtube/analytics/metrics (via search result; the definition of `engagedViews` was updated 2026-06-25 per the revision history). Whether `yt-analytics.readonly` on your own channel needs an audit: NOT VERIFIED.

**LinkedIn**
- Posting needs the Share on LinkedIn product, which grants `w_member_social`, added from the Products tab of an app (https://developer.linkedin.com/documents/share-api). The Videos API flow is initialize, upload in 4 MB parts, finalize (https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/videos-api). Whether this is self-serve for a personal profile without review: NOT VERIFIED. Reading posts back (`r_member_social`) is a private permission, so analytics for personal posts are likely blocked.

**X**
- Pay-per-use only. Post create $0.015 per request; post create with a URL $0.200; post read $0.005 per resource; user read $0.010 per resource; reads capped at 3 million per billing cycle; credits bought upfront; spending limit available; no free tier described. Source: https://docs.x.com/x-api/getting-started/pricing.md (checked 2026-11-28). A third-party summary says the $200/month Basic plan was retired after 2026-06-01: NOT VERIFIED from X. Media upload price not listed on the page.
- Cheap and open to a single developer. Posting a few videos a week is cents per month.

Summary table (own account, no app review, my best reading):

| Platform | Post own video, no review | Pull own metrics, no review | Main gate |
|---|---|---|---|
| Instagram | Likely yes as a role user in dev mode (test) | Likely yes (insights for own professional account) | Professional account, public video URL, PPA, 100/50 per day limit |
| TikTok | Only private (`SELF_ONLY`) until audit | `video.list` for own videos (scope approval NOT VERIFIED) | Audit |
| YouTube | Yes within 100 uploads/day quota (private-until-audit rule unresolved) | Analytics API for own channel (audit need NOT VERIFIED) | Possible forced-private for unverified projects |
| LinkedIn | Probably, via Share on LinkedIn (NOT VERIFIED) | Probably no | Private read permission |
| X | Yes, pay per call | Reads cost per resource | Credits |

---

## 5. Trend and creator intelligence

| Source | What it is | Cost | API shape | Notes and risk | Source (checked 2026-11-28) |
|---|---|---|---|---|---|
| Monid (monid.ai) | "The tool layer for AI agents: 4,200+ tools from 110+ providers behind one key and one balance, paid per call." Pay as you go, no subscription; $1 free credit, no card. Discover and inspect are free; only "run" is billed and the price shows before the call. | Per-endpoint; I could not see prices (they sit in per-group markdown pages) | REST `https://api.monid.ai` with Bearer key; OpenAPI at `https://monid.ai/openapi.json`; CLI `npm i -g @monid-ai/cli`; remote MCP `https://mcp.monid.ai/v1` | Catalog counts: Social Media 1,385 endpoints; Lead Gen 796; Scrapers 1,633; Data 257. Company research: Company Search & Enrichment (311), Funding & Investors (40). People: People Search & Enrichment (106), LinkedIn (64); providers include ContactOut, Hunter, People Data Labs. Social: TikTok (202), Instagram (104), YouTube (71, with transcripts), Reddit (42), Facebook (41), Threads (17), X appears only under other pages. Provider names such as TikHub (914 endpoints), Apify (62), SerpApi show it resells third-party scrapers, so ToS and uptime risk pass through. | https://monid.ai and https://monid.ai/tools |
| ScrapeCreators | Social scraping API, 38 APIs (TikTok, Instagram, YouTube, Facebook, X, LinkedIn, Reddit, Pinterest, Threads, ad libraries) | Free 100 credits (up to 1,200 more via promos); $47 for 25,000 credits ($1.88 per 1k); $497 for 500,000 ($0.99 per 1k); credits do not expire; cached results free | GET with `x-api-key`; MCP at `https://api.scrapecreators.com/mcp`; CLI; Claude Code skill; OpenAPI | Scraping: platform ToS risk sits with the user. | https://scrapecreators.com |
| Apify actors | Marketplace; many TikTok trend actors | About $0.50 to $1.70 per 1,000 results for common ones; some listings $15 to $100 per 1,000; Apify free plan charges more per result | Run via API or MCP | Prices vary per actor and change; ToS risk. | https://apify.com/clockworks/tiktok-trends-scraper/pricing and https://apify.com/data_xplorer/tiktok-trends (via search, prices as snippets) |
| YouTube Data API | Official; trending (`videos.list` chart `mostPopular`), search, channel data | Free within 10,000 units per day; `search.list` capped at 100 calls per day by default (see section 4) | REST with API key | Official and ToS-clean. Unit cost per call NOT VERIFIED today. | https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits |
| Google Trends API | Official alpha since 2025-07-24; 5 years of data, region breakdown; no "Trending Now" | Free, but limited rolling access; "most applicants should expect to wait" | Alpha sign-up form | No 2026 status found. Do not plan on access. | https://developers.google.com/search/blog/2025/07/trends-api and https://developers.google.com/search/apis/trends |
| Reddit Data API | Official | Free tier for approved non-commercial use at 100 queries per minute per client ID, per secondary sources; commercial pricing negotiated; a quoted $0.24 per 1,000 calls is NOT official | OAuth | Secondary sources disagree on 60 vs 100 QPM and on cutoff dates (a "closes October 31" and "free tier ends March 2027" claim); none came from Reddit. NOT VERIFIED. | https://www.techloy.com/reddit-api-pricing-in-2026-complete-guide-for-developers-and-businesses/ and https://data365.co/blog/reddit-api-pricing |
| TikTok Creative Center | Public trend pages (hashtags, sounds) | Free in a browser | none official | I found no source on its terms of service about scraping. NOT VERIFIED. | not researched beyond Apify actor listings |
| Exa | Search API | NOT VERIFIED (pricing not checked) | | Devin already owns Firecrawl and `zs-scrape`; Exa adds little for social trends. | not researched |
| Firecrawl and `zs-scrape` (owned) | Page scraping | Already paid for | | Good for blogs, news, public pages; weak for logged-in social feeds. | AGENTS.md |

Other creator-data vendors that came up in search but were not evaluated: Modash (Discovery API from $16,200 per year, 3,000 credits per month, annual commitment), CreatorDB (from $79 per month, MCP), influData, Influencers.club (MCP). Source: https://www.modash.io/influencer-marketing-api/pricing and https://www.contentgrip.com/creatordb-creator-data-mcp/ (search results, checked 2026-11-28). They sell influencer discovery; the price scale is wrong for a prototype.

ToS note (my assessment, not legal advice): official APIs (YouTube Data, X, Instagram Graph, TikTok Display) are the safe lane. Scrapers (ScrapeCreators, Apify, Monid-resold) carry platform ToS risk; keep them for public data (trend, competitor), never for logging into Devin's accounts.

---

## 6. Open "content agent" systems worth copying

| Project | Licence | Stars | Last activity | What it does | What to lift | Risk |
|---|---|---|---|---|---|---|
| mutonby/openshorts | MIT | about 10,000 | pushed 2026-11-27 | Long video to 9:16 shorts: AI moment detection, face tracking, subtitles, dubbing; stacks two speakers; API and MCP server; hosted tier from $12/mo; self-host on Docker needs 8 GB+ RAM; 5 to 8 minutes per 8-minute video on CPU; bring your own Gemini, ElevenLabs, fal.ai keys; auto-posting through Upload-Post. https://github.com/mutonby/openshorts | Clip-selection prompt, face-tracked crop, caption-on-seam layout, MCP endpoint | Autopilot (analytics-driven scheduling) is paid-cloud only per README; no analytics loop in the open code that I saw. |
| SamurAIGPT/AI-Youtube-Shorts-Generator | MIT | 6,607 | pushed 2026-11-24 | YouTube URL to ranked shorts; per clip: viral score, hook line, reason; scores hooks, emotional peaks, quotable lines; chunks videos over 30 min with overlap; dedupes overlaps; local mode uses yt-dlp, faster-whisper, ffmpeg/OpenCV. https://github.com/SamurAIGPT/AI-Youtube-Shorts-Generator | Hook and virality scoring rubric and JSON output shape | Default mode depends on the vendor's MuAPI. Scores are LLM opinions, not measured results. |
| browser-use/video-use | MIT | 31,687 | pushed 2026-10-08 | Claude Code edit skill (see section 1) | Skill layout, self-evaluation at cut boundaries, `project.md` memory | ElevenLabs dependency. |
| modelscope/FunClip | MIT | 6,650 | v2.2.1 2026-09-01 | ASR plus LLM clipping | Transcript-driven clip UI idea | FunASR bias to Chinese. |
| harry0703/MoneyPrinterTurbo | MIT | 146,068 | v1.3.11 2026-11-23 | Topic to short video (script, stock footage, voice, subtitles). https://github.com/harry0703/MoneyPrinterTurbo | Faceless-video pipeline | Stock-footage generation, not the "film in-app" flow. |
| RayVentura/ShortGPT | MIT | 8,215 | last release v0.3.0 2025-02-10 | YouTube Shorts/TikTok automation framework | Reference only | Stale since Feb 2025. |
| FireRedTeam/FireRed-OpenStoryline | Apache-2.0 | 3,758 | pushed 2026-07-31 | Agent plans edits, tool orchestration, human in the loop, Style Skills | The "Style Skill" idea (brand edit style as reusable skill) | Research-grade. |
| openfilm/openfilm | MIT | 9,660 | 2026-11-27 | See section 1 | Agent and human share one file set | Young. |
| NousResearch/hermes-agent | MIT | 266,648 | v0.23.5 2026-11-28 | General agent runtime; Postiz lists it as a supported agent | Runtime to host the content agent | Not content-specific. |
| openclaw/openclaw | MIT | 395,366 | v2026.11.10 2026-11-25 | General agent runtime; Postiz lists it as a supported agent | Same | Not content-specific. |
| blacktwist/social-media-skills | MIT | 688 | pushed 2026-11-05 | Agent skills for social content | Prompt and skill ideas | Not read. |

Closed analytics loop: none of the READMEs I read describe an open-source agent that measures posts and feeds results back into its next plan. OpenShorts keeps autopilot in its paid cloud. That loop is where Devin's existing Python marketing engine (intel, script, cut, measure, learn) is ahead of anything I found. NOT VERIFIED beyond README skims; I did not read the code.

---

## Recommended building blocks

One pick per layer, with the runner-up. Picks assume: iPhone only for the prototype, Devin as the only user, the Mac as the brain.

1. **Capture**
   - Pick: native Swift, `AVCaptureSession` in a SwiftUI app.
   - Why: no bridge, direct control of codec, orientation and file handoff; the same framework later feeds `AVMutableComposition`. I did not verify Apple docs today.
   - Runner-up: Expo dev build with react-native-vision-camera 5.x (MIT, v5.2.5, 2026-11-25). Choose it if a JS-only team wants the timeline UI in React Native.

2. **On-device edit (touch-up timeline)**
   - Pick: `AVMutableComposition` plus VideoToolbox, with our own JSON timeline modelled on OpenCut's ideas (integer ticks at 120,000 per second, typed tracks) and the agent-editable JSON shape seen in FableCut and OpenFilm.
   - Why: no maintained open-source iPhone editor exists (section 1), so build thin and keep the timeline as plain JSON an agent can also edit.
   - Runner-up: web editor in WKWebView or Capacitor using WebCodecs and Mediabunny (MPL-2.0). Risk: WebCodecs in WKWebView is NOT VERIFIED; iOS Safari support is full only from 26.0.

3. **Server render (Mac over Tailscale)**
   - Pick: ffmpeg 9.1 for cuts, concat, audio fades and encode, with HyperFrames for captions and animated overlays; use auto-editor (Unlicense) logic for silence cuts.
   - Why: already installed. ffmpeg lacks drawtext, ass and subtitles filters here, so text must go through HyperFrames.
   - Runner-up: Remotion (free for an individual or a for-profit with up to 3 employees; check headcount and do not resell it). Second runner-up: MLT for XML timelines (LGPL-2.1).

4. **Transcript**
   - Pick: WhisperKit on the phone for short clips, whisper.cpp on the Mac for long sources and the final pass.
   - Why: both local and free; WhisperKit is MIT, v1.1.1 on 2026-10-08, and works back to iOS 17.
   - Runner-up: Apple SpeechAnalyzer (iOS 26 and later, system model). Benchmarks conflict on accuracy; test on Devin's own audio.

5. **Schedule and publish**
   - Pick: self-hosted Postiz (AGPL-3.0, v2.26.0, public API plus CLI plus agent skill) as the scheduler, with the phone talking to the Mac only.
   - Why: gives scheduling, a posting API and analytics pulls without writing 5 platform clients. The cost: register your own developer apps; TikTok stays private-only until audit; Instagram needs a public video URL.
   - Runner-up: a thin own publisher over the official APIs (Instagram Graph, YouTube Data, X pay-per-use) for the 2 or 3 platforms the demo needs. Mixpost Lite (MIT) is a weaker third option.

6. **Metrics**
   - Pick: official insights APIs (Instagram `views`, `reach`, `saved`, `shares`, `ig_reels_avg_watch_time`; YouTube Analytics `views` and `engagedViews`; TikTok `video.list`) pulled into the existing marketing engine's `measure` and `learn` steps, with Postiz `analytics:post` as a shortcut.
   - Why: first-party numbers on own accounts, no ToS risk. Re-check the Instagram metric list live (impressions and plays were deprecated 2025-04-21).
   - Runner-up: ScrapeCreators for public per-video stats where an official metric is gated (for example before the TikTok audit).

7. **Trend intel**
   - Pick: ScrapeCreators (cheap per call, MCP, free 100 credits) plus the official YouTube Data API for trending, feeding the existing `intel` step.
   - Why: low cost ($0.99 to $1.88 per 1,000 calls), no minimum, simple key. Scraper ToS risk stays on public data only.
   - Runner-up: Monid (one key, 4,200+ tools, MCP, $1 free credit) for breadth, including company and people research. Per-endpoint prices were not visible; read the group pages before committing. Apify actors are the third option for one-off pulls.

Agent layer (not asked as a layer but implied): copy the clip-ranking rubric from AI-Youtube-Shorts-Generator and the self-check and project-memory pattern from video-use; run them as skills on Hermes or Claude Code against the Mac render server. Keep the closed analytics loop in Devin's own engine, since no open project had one.

## What I could not verify (collected)

- OpenCut: whether the MCP/headless work (issue #867, closed) shipped in code; any real mobile build.
- Omniclip, Revideo and Clypra internals and the Clypra mobile claim; I read descriptions and READMEs only.
- FFmpegKit retirement date in 2025; I only saw the July 2026 README notice.
- WebCodecs inside WKWebView; Apple Foundation Models parameter count and context window; MLX Swift.
- CapCut official feature and pricing pages (404); Meta's Edits pages; keyframes shipping date in Edits.
- Instagram: Reel video specs, the 100 vs 50 per day conflict, the full current insights metric list, and whether role users truly skip App Review for publishing.
- TikTok: v2 `video.list` scopes and approval, audit lead time. YouTube: the private-until-audit rule, `yt-analytics.readonly` audit need. LinkedIn: self-serve `w_member_social` for a personal profile.
- X: whether the $200 Basic plan is gone.
- Monid per-endpoint prices; Exa pricing; TikTok Creative Center terms; Reddit official limits and dates.
- Postiz MCP server details (page not read) and the 34 vs 28+ platform count.
