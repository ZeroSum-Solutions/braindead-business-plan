---
videomd: 1
name: ddjw4ciok6h
description: 'A 76 s education reel presenting the ''format pyramid'' (facts, explanation, application, stories) and a rising red saturation line, with 12 format names shown as reel-thumbnail cards. Made with (inferred): code / template render 71%, live action 29%'
source:
  file: DdJW4CIOK6H.mp4
  sha256: 59d480dbee288c72ed2d9fe1d89be2b69e7659310b474b61f77b9dc2f853c0c0
  duration: 76.458
  size: 1080x1920
  fps: 24.0
  aspect: '9:16'
shots: 23
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  code_render: 0.7144
  live_action: 0.2856
confidence: 0.775
readers:
- tools
- agent
open_questions: 8
generator:
  name: rea-video
  version: 0.1.0
---

# DdJW4CIOK6H.mp4

**Verdict** (inferred): Mixed production: code / template render 71% + live action 29%; real material used: UI screenshot (23.0s), live footage (21.8s); audio: voice + music 129.2BPM (to confirm, leaning stock library music) + 14 sound effects; packaging: 45 subtitle lines, 3 sound effects land on text / sticker pops
**What it says**: A 76 s education reel presenting the 'format pyramid' (facts, explanation, application, stories) and a rising red saturation line, with 12 format names shown as reel-thumbnail cards.
**Narrative**: #01 grab attention → #02 add information → #03 set the scene → #04 Real reel exampl… → #05 add information → #06 set the scene → #07 Examples for lay… → #08 add information → #09 set the scene → #10 Examples for lay… → #11 add information → #12 set the scene → #13 Examples for lay… → #14-15 add information → #16 Pivots to satura… → #17 The red-line mec… → #18 add information → #19 show evidence → #20 add information → #21 deliver the conclusion → #22 call to action → #23 deliver the conclusion
**Made with** (inferred, by duration): code / template render 71%, live action 29%
**Remake**: live action 9 shots → 1 scene, 1 camera setup; code render / screen capture 14 shots → 1 code project (9 parts)
**Real material to collect**: 15 shots (59% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures

## Open questions

- Shot #5 (11.7–14.0s): live action at only 56% confidence, runner-up AI-generated video
- Shot #7 (16.3–20.5s): embedded video clip: real material or generated, to confirm
- Shot #11 (28.8–32.6s): live action at only 60% confidence, runner-up AI-generated video
- Shot #16 (52.0–54.0s): live action at only 55% confidence, runner-up AI-generated video
- Shot #18 (58.3–60.4s): live action at only 51% confidence, runner-up AI-generated video
- Shot #20 (63.8–66.1s): live action at only 55% confidence, runner-up AI-generated video
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ…
- music source to confirm: most likely stock library music (60%); how to check is under “Sound”

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 1968 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 1021 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 232 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 681 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1255 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 931 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 1801 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 3288 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 449 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 682 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 176948 | Full raw data · for programs; a model rarely needs it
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
