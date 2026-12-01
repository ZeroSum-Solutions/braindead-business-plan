---
videomd: 1
name: db-zjhiuxp3
description: 'A 118 s education reel that teaches a 4-step ''illusion of novelty'' storytelling framework (new reveal, contrast framing, urgency, bullseye proof) using a running drinking-water example, built from mot Made with (inferred): code / template render 73%, live action 27%'
source:
  file: Db-zJhiuXP3.mp4
  sha256: 557181e8d90650ab80bc37477dbb934028596adb9fe8401af40b1a4e52ef1437
  duration: 118.285
  size: 1080x1920
  fps: 23.976
  aspect: '9:16'
shots: 25
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  code_render: 0.731
  live_action: 0.269
confidence: 0.824
readers:
- tools
- agent
open_questions: 2
generator:
  name: rea-video
  version: 0.1.0
---

# Db-zJhiuXP3.mp4

**Verdict** (inferred): Mixed production: code / template render 73% + live action 27%; real material used: live footage (31.8s), UI screenshot (22.9s), embedded video clip (4.7s); audio: voice + music 120.2BPM (to confirm, leaning stock library music) + 33 sound effects; packaging: 70 subtitle lines, 6 sound effects land on text / sticker pops
**What it says**: A 118 s education reel that teaches a 4-step 'illusion of novelty' storytelling framework (new reveal, contrast framing, urgency, bullseye proof) using a running drinking-water example, built from mot
**Narrative**: #01 grab attention → #02 add information → #03 set the scene → #04 Before/after exa… → #05-07 set the scene → #08 Shows why the ol… → #09 show evidence → #10 set the scene → #11 add information → #12-13 show evidence → #14-16 add information → #17 show evidence → #18 set the scene → #19 show evidence → #20 add information → #21 show evidence → #22 add information → #23 deliver the conclusion → #24-25 call to action
**Made with** (inferred, by duration): code / template render 73%, live action 27%
**Remake**: live action 10 shots → 1 scene, 2 camera setups; code render / screen capture 15 shots → 1 code project (10 parts)
**Real material to collect**: 13 shots (46% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures

## Open questions

- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ…
- music source to confirm: most likely stock library music (60%); how to check is under “Sound”

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 2171 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 1163 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 232 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 926 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1492 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 956 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 2603 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 8670 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 690 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 702 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 231952 | Full raw data · for programs; a model rarely needs it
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
