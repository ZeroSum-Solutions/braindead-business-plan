---
videomd: 1
name: ai-video
description: 'Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.; Full-frame AI-generated clip (Wan 2.1 output): astronaut riding a horse on the moon with Earth in the sky. Made with (inferred): code / template render 67%, live action 26%, AI-generated video 5%, screen recording / screenshot 1%, 3D render 1%'
source:
  file: ai-video.mp4
  sha256: f9f17d547e7f8d0f1724f4df63c6b56a9afcaba100f6d03d9b4f3d6a729fc405
  duration: 2239.867
  size: 1920x1080
  fps: 30.0
  aspect: '16:9'
shots: 198
lang: en
made_mix:
  code_render: 0.6693
  live_action: 0.2598
  ai_video: 0.0546
  screen_capture: 0.0106
  cg_3d: 0.0057
confidence: 1.0
readers:
- tools
- agent
- human
open_questions: 22
generator:
  name: rea-video
  version: 0.1.0
---

# ai-video.mp4

**Verdict** (inferred): Mixed production: code / template render 67% + live action 26% + AI-generated video 5% + screen recording / screenshot 1% + 3D render 1%; overlays: styled text, text labels, static graphics, static sticker, subtitles, title (composited in code / an editor); real material used: live footage (581.9s), UI screenshot (23.8s); audio: voice + 6 sound effects; packaging: 270 subtitle lines, styled text ×1, text labels ×910, stickers / GIFs ×3, 2 sound effects land on text / sticker pops
**Made with** (inferred, by duration): code / template render 67%, live action 26%, AI-generated video 5%, screen recording / screenshot 1%, 3D render 1%
**Remake**: 20 AI video shots + 3 3D render shots → 14 generation units, 16 MiniMax H3 / H3 Max calls; live action 113 shots → 4 scenes, 13 camera setups; code render / screen capture 62 shots → 1 code project (18 parts)
**Real material to collect**: 117 shots (27% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- Shot #14 (84.8–85.9s): embedded video clip: real material or generated, to confirm
- Shot #15 (85.9–86.7s): embedded video clip: real material or generated, to confirm
- Shot #16 (86.7–87.2s): embedded video clip: real material or generated, to confirm
- Shot #17 (87.2–118.1s): embedded video clip: real material or generated, to confirm
- Shot #18 (118.1–118.9s): embedded video clip: real material or generated, to confirm
- Shot #19 (118.9–119.5s): embedded video clip: real material or generated, to confirm
- Shot #20 (119.5–119.9s): embedded video clip: real material or generated, to confirm
- Shot #21 (119.9–120.9s): embedded video clip: real material or generated, to confirm
- 14 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 12944 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 87 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 67 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 380 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 8532 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 763 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4617 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 39112 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 676 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 1457208 | Full raw data · for programs; a model rarely needs it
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
