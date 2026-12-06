---
videomd: 1
name: video
description: 'Three-layer stack tutorial: typed shot-script prompt on top, the AI transition result in the middle, arched webcam card at the bottom; ends on a ''Comment "AI"'' keyword CTA with a prompt PDF. Made with (inferred): AI-generated video 48%, screen recording / screenshot 40%, code / template render 12%'
source:
  file: video.mp4
  sha256: b872b465bafceaf57e612fcdf06f522e3b63cab65de323aa8d480e5c2ea53512
  duration: 52.417
  size: 720x1280
  fps: 24.0
  aspect: '9:16'
shots: 7
lang: en
made_mix:
  ai_video: 0.4801
  screen_capture: 0.399
  code_render: 0.1208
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

**Verdict** (inferred): Mixed production: AI-generated video 48% + screen recording / screenshot 40% + code / template render 12%; overlays: text labels, subtitles, title (composited in code / an editor); real material used: UI screenshot (20.9s), screen recording (2.5s); audio: voice + 17 sound effects; packaging: 6 subtitle lines, text labels ×328, 6 sound effects land on text / sticker pops
**What it says**: Three-layer stack tutorial: typed shot-script prompt on top, the AI transition result in the middle, arched webcam card at the bottom; ends on a 'Comment "AI"' keyword CTA with a prompt PDF.
**Narrative**: #01 grab attention → #02-03 show evidence → #04-05 add information → #06-07 call to action
**Made with** (inferred, by duration): AI-generated video 48%, screen recording / screenshot 40%, code / template render 12%
**Remake**: 3 AI video shots → 3 generation units, 3 MiniMax H3 / H3 Max calls; code render / screen capture 4 shots → 1 code project
**Real material to collect**: 3 shots (45% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- Shot #4 (25.2–27.3s): photo / image: real material or generated, to confirm
- Shot #5 (27.3–31.2s): embedded video clip, photo / image: real material or generated, to confirm
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ…

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 755 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 237 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 83 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 549 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 480 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/packaging.md | 4615 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 3908 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 744 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 160780 | Full raw data · for programs; a model rarely needs it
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
