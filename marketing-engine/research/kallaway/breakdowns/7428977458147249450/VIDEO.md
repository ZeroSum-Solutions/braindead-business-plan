---
videomd: 1
name: '7428977458147249450'
description: 'Kallaway explains how Icon 3D-prints affordable homes, ending with the $25 per square foot and $99,000 numbers and a NASA Mars twist; the top half shows archviz renders and press footage while he talk Made with (inferred): 3D render 59%, live action 22%, screen recording / screenshot 9%, code / template render 6%, AI-generated video 4%'
source:
  file: 7428977458147249450.mp4
  sha256: 4b25919d1e693d585893b67ab86ed10511c0753859cd11ac6f208226e0588120
  duration: 60.394
  size: 1080x1920
  fps: 23.976
  aspect: '9:16'
shots: 58
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  cg_3d: 0.5863
  live_action: 0.2217
  screen_capture: 0.0932
  code_render: 0.0553
  ai_video: 0.0435
confidence: 0.603
readers:
- tools
- agent
open_questions: 37
generator:
  name: rea-video
  version: 0.1.0
---

# 7428977458147249450.mp4

**Verdict** (inferred): Mixed production: 3D render 59% + live action 22% + screen recording / screenshot 9% + code / template render 6% + AI-generated video 4%; overlays: text labels, static graphics, subtitles, title (composited in code / an editor); real material used: live footage (13.4s), UI screenshot (5.6s); audio: voice + music 80.7BPM (to confirm, leaning stock library music) + 5 sound effects; packaging: styled text ×1, text labels ×79, 1 sound effects land on text / sticker pops
**What it says**: Kallaway explains how Icon 3D-prints affordable homes, ending with the $25 per square foot and $99,000 numbers and a NASA Mars twist; the top half shows archviz renders and press footage while he talk
**Narrative**: #01-03 grab attention → #04-05 set the scene → #06 turn → #07-08 add information → #09 show evidence → #10-13 add information → #14-16 set the scene → #17-24 add information → #25-27 show evidence → #28 turn → #29-30 add information → #31-33 show evidence → #34 add information → #35-37 show evidence → #38 turn → #39-42 add information → #43-45 show evidence → #46-51 deliver the conclusion → #52 turn → #53-56 show evidence → #57-58 deliver the conclusion
**Made with** (inferred, by duration): 3D render 59%, live action 22%, screen recording / screenshot 9%, code / template render 6%, AI-generated video 4%
**Remake**: 37 3D render shots + 4 AI video shots → 16 generation units, 16 MiniMax H3 / H3 Max calls; live action 13 shots → 1 scene, 2 camera setups; code render / screen capture 4 shots → 1 code project (2 parts)
**Real material to collect**: 16 shots (32% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- Shot #1 (0.0–0.5s): 3D render at only 44% confidence, runner-up live action
- Shot #2 (0.5–1.6s): 3D render at only 51% confidence, runner-up live action
- Shot #3 (1.6–2.8s): 3D render at only 54% confidence, runner-up AI-generated video
- Shot #4 (2.8–3.6s): 3D render at only 52% confidence, runner-up AI-generated video
- Shot #5 (3.6–6.2s): 3D render at only 51% confidence, runner-up live action
- Shot #7 (6.8–7.6s): Tools say AI-generated video, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): …
- Shot #11 (10.3–10.6s): 3D render at only 56% confidence, runner-up AI-generated video
- Shot #13 (10.8–11.2s): 3D render at only 56% confidence, runner-up AI-generated video
- 29 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 4997 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 1131 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 291 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 660 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1490 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 1402 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 2788 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 13398 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 354 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 600 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 251593 | Full raw data · for programs; a model rarely needs it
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
