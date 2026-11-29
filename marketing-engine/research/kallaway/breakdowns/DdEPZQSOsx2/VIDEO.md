---
videomd: 1
name: ddepzqsosx2
description: 'A history-of-formats explainer: 2021-2024 social media was entertainment vs education, 2024 added storytelling, and in 2026 AI split education into eduslop (dead), tactical education (needs novelty) a Made with (inferred): code / template render 70%, live action 30%'
source:
  file: DdEPZQSOsx2.mp4
  sha256: d0e334a87363c6464dbfd2cbf6d40e85c823fc249eaa05257ab2cd457579152c
  duration: 91.208
  size: 1080x1920
  fps: 24.0
  aspect: '9:16'
shots: 17
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  code_render: 0.7008
  live_action: 0.2992
confidence: 0.725
readers:
- tools
- agent
open_questions: 8
generator:
  name: rea-video
  version: 0.1.0
---

# DdEPZQSOsx2.mp4

**Verdict** (inferred): Mixed production: code / template render 70% + live action 30%; overlays: text labels, subtitles, title (composited in code / an editor); real material used: embedded video clip (41.8s), live footage (27.3s), UI screenshot (22.2s), AI-generated image (15.6s), screen recording (4.5s); audio: voice + 17 sound effects; packaging: 12 subtitle lines, text labels ×60, 2 sound effects land on text / sticker pops
**What it says**: A history-of-formats explainer: 2021-2024 social media was entertainment vs education, 2024 added storytelling, and in 2026 AI split education into eduslop (dead), tactical education (needs novelty) a
**Narrative**: #01-02 grab attention → #03-05 set the scene → #06-07 add information → #08 set the scene → #09 turn → #10-12 add information → #13-14 deliver the conclusion → #15-16 add information → #17 call to action
**Made with** (inferred, by duration): code / template render 70%, live action 30%
**Remake**: live action 7 shots → 1 scene, 2 camera setups; code render / screen capture 10 shots → 1 code project (8 parts)
**Real material to collect**: 17 shots (100% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures

## Open questions

- Shot #4 (11.4–15.8s): live action at only 49% confidence, runner-up AI-generated video
- Shot #8 (29.8–31.8s): live action at only 59% confidence, runner-up AI-generated video
- Shot #10 (47.4–51.0s): live action at only 50% confidence, runner-up AI-generated video
- Shot #12 (55.5–59.6s): live action at only 52% confidence, runner-up AI-generated video
- Shot #14 (63.2–67.4s): live action at only 51% confidence, runner-up AI-generated video
- Shot #15 (67.4–71.4s): embedded video clip: real material or generated, to confirm
- Shot #16 (71.4–78.8s): live action at only 53% confidence, runner-up AI-generated video
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ…

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 1794 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 1149 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 237 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 330 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 974 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 1316 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 2327 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 3867 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 557 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 805 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 172444 | Full raw data · for programs; a model rarely needs it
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
