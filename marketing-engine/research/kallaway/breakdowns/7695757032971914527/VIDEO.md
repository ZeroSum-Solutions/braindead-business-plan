---
videomd: 1
name: '7695757032971914527'
description: 'Kallaway explains Planet Labs'' Pelican 4 on-board-AI satellites with the same split-screen template, but the script is a capability list with a thin objection and no number reveal or physical oddity. Made with (inferred): film / TV footage 53%, 3D render 28%, live action 14%, code / template render 5%'
source:
  file: 7695757032971914527.mp4
  sha256: 0c094d687ad34849694d22cce86fa15154f90b090ed86a04a6ef93abb53e2f22
  duration: 80.747
  size: 1080x1920
  fps: 23.976
  aspect: '9:16'
shots: 59
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  film_footage: 0.53
  cg_3d: 0.2769
  live_action: 0.1436
  code_render: 0.0496
confidence: 0.667
readers:
- tools
- agent
open_questions: 48
generator:
  name: rea-video
  version: 0.1.0
---

# 7695757032971914527.mp4

**Verdict** (inferred): Mixed production: live action or AI, to confirm 67% + 3D render 28% + code / template render 5%; overlays: text labels, static graphics, subtitles, title (composited in code / an editor); real material used: clip from a film / series (42.8s), live footage (11.6s); audio: voice + music 121.6BPM (to confirm, leaning stock library music) + 10 sound effects; packaging: text labels ×116, 5 sound effects land on text / sticker pops
**What it says**: Kallaway explains Planet Labs' Pelican 4 on-board-AI satellites with the same split-screen template, but the script is a capability list with a thin objection and no number reveal or physical oddity.
**Narrative**: #01-06 grab attention → #07-11 show evidence → #12-16 set the scene → #17-21 add information → #22-32 show evidence → #33-46 add information → #47-49 deliver the conclusion → #50-55 turn → #56-59 deliver the conclusion
**Made with** (inferred, by duration): film / TV footage 53%, 3D render 28%, live action 14%, code / template render 5%
**Remake**: 15 3D render shots → 10 generation units, 10 MiniMax H3 / H3 Max calls; live action 7 shots → 1 scene, 3 camera setups; code render / screen capture 3 shots → 1 code project (2 parts); film / TV footage 34 shots → cut from the source
**Real material to collect**: 41 shots (67% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- Shot #1 (0.0–1.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #2 (1.1–1.7s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #3 (1.7–2.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #4 (2.1–2.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #5 (2.8–3.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #7 (4.2–4.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #8 (4.5–6.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #9 (6.4–7.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- 40 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 5748 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 864 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 299 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 705 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1697 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 900 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 3780 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 9661 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 463 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 683 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 241327 | Full raw data · for programs; a model rarely needs it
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
