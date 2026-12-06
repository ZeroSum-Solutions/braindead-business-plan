---
videomd: 1
name: '7470255441038134571'
description: 'Salesforce-supplied promo: Kallaway narrates a 20-minute agent-build challenge on a football field over press footage, stock and brand 3D mascots; the brand is named at 0.04 s and the CTA is the brand Made with (inferred): live action 69%, 3D render 16%, screen recording / screenshot 7%, AI-generated video 5%, code / template render 3%'
source:
  file: 7470255441038134571.mp4
  sha256: b861dede2651fa82b967cd33d27464ca16cd1c39a33251af5f142bf5b58458ee
  duration: 64.815
  size: 1080x1920
  fps: 23.976
  aspect: '9:16'
shots: 48
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  live_action: 0.6873
  cg_3d: 0.1609
  screen_capture: 0.0676
  ai_video: 0.0502
  code_render: 0.0341
confidence: 0.652
readers:
- tools
- agent
open_questions: 13
generator:
  name: rea-video
  version: 0.1.0
---

# 7470255441038134571.mp4

**Verdict** (inferred): Mixed production: live action 69% + 3D render 16% + screen recording / screenshot 7% + AI-generated video 5% + code / template render 3%; overlays: styled text, text labels, static graphics, subtitles, title (composited in code / an editor); real material used: live footage (44.5s), screen recording (5.9s), UI screenshot (5.0s); references to prepare for the remake: UI reference recording (1 shots), logo / brand reference (1 shots); audio: voice + music 156.6BPM (to confirm, leaning stock library music) + 2 sound effects; packaging: 20 subtitle lines, styled text ×3, text labels ×127
**What it says**: Salesforce-supplied promo: Kallaway narrates a 20-minute agent-build challenge on a football field over press footage, stock and brand 3D mascots; the brand is named at 0.04 s and the CTA is the brand
**Narrative**: #01-08 grab attention → #09-22 set the scene → #23-31 add information → #32-37 show evidence → #38-41 deliver the conclusion → #42-48 call to action
**Made with** (inferred, by duration): live action 69%, 3D render 16%, screen recording / screenshot 7%, AI-generated video 5%, code / template render 3%
**Remake**: 10 3D render shots + 2 AI video shots → 8 generation units, 8 MiniMax H3 / H3 Max calls; live action 30 shots → 4 scenes, 10 camera setups; code render / screen capture 6 shots → 1 code project (5 parts)
**Real material to collect**: 36 shots (79% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- Shot #2 (2.3–3.1s): 3D render at only 48% confidence, runner-up AI-generated video
- Shot #4 (3.9–4.8s): Tools say AI-generated video, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): …
- Shot #22 (28.5–30.4s): screen recording / screenshot at only 56% confidence, runner-up code / template render
- Shot #29 (37.5–39.8s): Tools say AI-generated video, the image review says screen recording / screenshot; on the AI / live-action axis the fusion follows the to…
- Shot #35 (46.9–48.2s): 3D render at only 49% confidence, runner-up AI-generated video
- Shot #37 (48.8–49.5s): 3D render at only 38% confidence, runner-up AI-generated video
- Shot #38 (49.5–50.3s): 3D render at only 48% confidence, runner-up code / template render
- Shot #41 (55.0–56.7s): 3D render at only 45% confidence, runner-up AI-generated video
- 5 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 4226 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 816 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 375 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 629 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1395 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 928 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4346 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 9019 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 382 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 612 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 262403 | Full raw data · for programs; a model rarely needs it
shots/ | - | contact sheet, first and last frame of each shot · checking by eye
storyboard.jpg | - | storyboard of the whole video · the whole video at a glance
stems/ | - | voice, music and effects stems · listening, remaking the sound
sfx/ | - | a clip of each sound effect · finding matching effects
packaging/ | - | subtitle files, packaging timeline, sticker frames · remaking subtitles and packaging
frames/ | - | picture scenes: full-size frames, the drawn layer cut out and sampled, measurements · remaking rendered pictures
audio.png | - | waveform and beat chart · seeing the rhythm
```

## How to read

- One shot per line: `#<n> start-end (s) | key value | …`. A key ending in `~` is the tools' inference; keys without it are visible on screen or measured directly.
- `story` job in the story and the point · `seen` what is on screen · `act` acting (emotion, strength, face) · `camera` camera move · `overlay` overlays · `made~` how it was made (inferred) · `material~` where the material came from (inferred) · `remake` remake route · `flag` needs a second look
- Full detail for a shot is in `video/shots/<n>.md` (e.g. `video/shots/07.md`).
- What is “seen” can be checked against the frames; what is “inferred” is the tools' and image readers' judgement, with the basis in each shot file. When they disagree, trust the frames.
