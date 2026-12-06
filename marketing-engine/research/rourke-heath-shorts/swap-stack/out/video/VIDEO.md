---
videomd: 1
name: video
description: 'Before/after stack: an AI-swapped version of one handheld take plays on top and the ''Original'' below, under a fixed two-line header; then a short webcam-card walkthrough of the tool. Made with (inferred): AI-generated video 79%, screen recording / screenshot 21%'
source:
  file: video.mp4
  sha256: 18e93437b8d6307be8b8cb7688b26fed13566cd9955dcb53e08f47c9df2bc8c6
  duration: 39.272
  size: 1080x1920
  fps: 29.97
  aspect: '9:16'
shots: 5
lang: en
made_mix:
  ai_video: 0.7867
  screen_capture: 0.2133
confidence: 1.0
readers:
- tools
- agent
- human
open_questions: 1
generator:
  name: rea-video
  version: 0.1.0
---

# video.mp4

**Verdict** (inferred): Mixed production: AI-generated video 79% + screen recording / screenshot 21%; overlays: styled text, subtitles, title (composited in code / an editor); real material used: UI screenshot (8.4s); audio: voice + 7 sound effects; packaging: styled text ×2, text labels ×29, 1 sound effects land on text / sticker pops
**What it says**: Before/after stack: an AI-swapped version of one handheld take plays on top and the 'Original' below, under a fixed two-line header; then a short webcam-card walkthrough of the tool.
**Narrative**: #01 grab attention → #02-03 show evidence → #04 add information → #05 deliver the conclusion
**Made with** (inferred, by duration): AI-generated video 79%, screen recording / screenshot 21%
**Remake**: 4 AI video shots → 4 generation units, 4 MiniMax H3 / H3 Max calls; code render / screen capture 1 shot → 1 code project
**Real material to collect**: 1 shots (21% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ…

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 568 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 210 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 78 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 400 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 379 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/packaging.md | 1126 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 3521 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 732 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 63109 | Full raw data · for programs; a model rarely needs it
shots/ | - | contact sheet, first and last frame of each shot · checking by eye
storyboard.jpg | - | storyboard of the whole video · the whole video at a glance
stems/ | - | voice, music and effects stems · listening, remaking the sound
sfx/ | - | a clip of each sound effect · finding matching effects
packaging/ | - | subtitle files, packaging timeline, sticker frames · remaking subtitles and packaging
audio.png | - | waveform and beat chart · seeing the rhythm
```

## How to read

- One shot per line: `#<n> start-end (s) | key value | …`. A key ending in `~` is the tools' inference; keys without it are visible on screen or measured directly.
- `story` job in the story and the point · `seen` what is on screen · `act` acting (emotion, strength, face) · `camera` camera move · `overlay` overlays · `made~` how it was made (inferred) · `material~` where the material came from (inferred) · `remake` remake route · `flag` needs a second look
- Full detail for a shot is in `video/shots/<n>.md` (e.g. `video/shots/07.md`).
- What is “seen” can be checked against the frames; what is “inferred” is the tools' and image readers' judgement, with the basis in each shot file. When they disagree, trust the frames.
