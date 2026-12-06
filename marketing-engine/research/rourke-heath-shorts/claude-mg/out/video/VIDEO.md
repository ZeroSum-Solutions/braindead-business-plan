---
videomd: 1
name: video
description: 'Hard 50/50 split on a light theme: code-rendered motion graphics in the top half, full-width talking head below, pointing up at the graphics; promotes making motion graphics with Claude Code and Hyper Made with (inferred): code / template render 51%, screen recording / screenshot 49%'
source:
  file: video.mp4
  sha256: abaca61d6a56c1937b0b73086c10d85e415c73de973c7f9e77bfbb1bd753d8fc
  duration: 31.7
  size: 1080x1920
  fps: 60.0
  aspect: '9:16'
shots: 6
lang: en
made_mix:
  code_render: 0.5063
  screen_capture: 0.4937
confidence: 1.0
readers:
- tools
- agent
- human
open_questions: 3
generator:
  name: rea-video
  version: 0.1.0
---

# video.mp4

**Verdict** (inferred): Mixed production: code / template render 51% + screen recording / screenshot 49%; real material used: UI screenshot (15.7s); audio: voice + 11 sound effects; packaging: 3 subtitle lines, 1 sound effects land on text / sticker pops
**What it says**: Hard 50/50 split on a light theme: code-rendered motion graphics in the top half, full-width talking head below, pointing up at the graphics; promotes making motion graphics with Claude Code and Hyper
**Narrative**: #01 grab attention → #02-04 show evidence → #05 set the scene → #06 add information
**Made with** (inferred, by duration): code / template render 51%, screen recording / screenshot 49%
**Remake**: code render / screen capture 6 shots → 1 code project
**Real material to collect**: 1 shots (49% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures

## Open questions

- Shot #4 (11.2–14.3s): photo / image: real material or generated, to confirm
- Shot #5 (14.3–16.1s): photo / image: real material or generated, to confirm
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ…

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 619 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 197 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 85 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 438 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 317 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/packaging.md | 200 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 3239 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 612 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 79988 | Full raw data · for programs; a model rarely needs it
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
