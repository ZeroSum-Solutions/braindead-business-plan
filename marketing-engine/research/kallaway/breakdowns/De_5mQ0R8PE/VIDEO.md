---
videomd: 1
name: de-5mq0r8pe
description: 'A three-step tutorial on writing hooks: context, lean, contrarian snapback. Each step gets a chapter card, a mechanism and examples, then a fish analogy and a Vegas Sphere example lead to the god-tier Made with (inferred): code / template render 72%, live action 28%'
source:
  file: De_5mQ0R8PE.mp4
  sha256: 29e16b48042073026d950e678140089486b9a047df8e95effd21134d37be3f23
  duration: 134.16
  size: 1080x1920
  fps: 25.0
  aspect: '9:16'
shots: 29
scenes: 11
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  code_render: 0.723
  live_action: 0.277
confidence: 0.778
readers:
- tools
- agent
open_questions: 9
generator:
  name: rea-video
  version: 0.1.0
---

# De_5mQ0R8PE.mp4

**Verdict** (inferred): Mixed production: code / template render 72% + live action 28%; overlays: text labels, subtitles, title (composited in code / an editor); real material used: embedded video clip (53.9s), live footage (37.2s), UI screenshot (22.0s); audio: voice + music 90.7BPM (to confirm, leaning stock library music) + 32 sound effects; packaging: 33 subtitle lines, text labels ×79, 4 sound effects land on text / sticker pops
**What it says**: A three-step tutorial on writing hooks: context, lean, contrarian snapback. Each step gets a chapter card, a mechanism and examples, then a fish analogy and a Vegas Sphere example lead to the god-tier
**Narrative**: #01-04 grab attention → #05 set the scene → #06-09 add information → #10 show evidence → #11 add information → #12 turn → #13-19 add information → #20-22 turn → #23-25 add information → #26 deliver the conclusion → #27-29 call to action
**Made with** (inferred, by duration): code / template render 72%, live action 28%
**Remake**: live action 11 shots → 1 scene, 3 camera setups; code render / screen capture 18 shots → 1 code project (11 parts)
**Real material to collect**: 21 shots (74% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures

## Open questions

- Shot #1 (0.0–4.0s): embedded video clip: real material or generated, to confirm
- Shot #8 (24.2–31.2s): photo / image: real material or generated, to confirm
- Shot #9 (31.2–33.6s): live action at only 51% confidence, runner-up AI-generated video
- Shot #13 (48.2–50.2s): embedded video clip: real material or generated, to confirm
- Shot #19 (82.8–87.7s): live action at only 51% confidence, runner-up AI-generated video
- Shot #21 (89.2–92.5s): live action at only 48% confidence, runner-up AI-generated video
- Shot #27 (121.4–124.5s): live action at only 54% confidence, runner-up AI-generated video
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ…
- 1 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 2884 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/scenes.md | 310 | Scenes: the parts of a long video · read first for a long video, then open the shots you need
video/content.md | 1730 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 255 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 907 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1678 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 1394 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 3594 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 11748 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 836 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 802 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 265987 | Full raw data · for programs; a model rarely needs it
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
