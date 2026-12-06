---
videomd: 1
name: video
description: 'Older (April 2024) hard 50/50 split: Photoshop screen recording on top, full-width talking head below, one feature in 23 s. Made with (inferred): screen recording / screenshot 66%, still image + pan/zoom 32%, static hold 2%'
source:
  file: video.mp4
  sha256: d3a762c08d69fdbea070e49c771e3c32b0806d179ac7047a6b4a666d36da2114
  duration: 22.991
  size: 1080x1920
  fps: 29.838
  aspect: '9:16'
shots: 8
lang: en
made_mix:
  screen_capture: 0.6618
  still_motion: 0.3178
  static_hold: 0.0204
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

**Verdict** (inferred): Mixed production: screen recording / screenshot 66% + still image + pan/zoom 32% + static hold 2%; overlays: styled text, text labels, static graphics, subtitles, title (composited in code / an editor); real material used: UI screenshot (15.2s), photo (7.3s), screen recording (2.7s); audio: voice + music 130.8BPM (to confirm, leaning stock library music) + 6 sound effects; packaging: 8 subtitle lines, styled text ×1, text labels ×8, 3 sound effects land on text / sticker pops
**What it says**: Older (April 2024) hard 50/50 split: Photoshop screen recording on top, full-width talking head below, one feature in 23 s.
**Narrative**: #01 grab attention → #02-04 add information → #05-06 show evidence → #07-08 call to action
**Made with** (inferred, by duration): screen recording / screenshot 66%, still image + pan/zoom 32%, static hold 2%
**Remake**: code render / screen capture 4 shots → 1 code project; still-image move / static frame 4 shots → rebuilt locally
**Real material to collect**: 7 shots (98% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again

## Open questions

- Shot #3 (5.9–6.7s): embedded video clip: real material or generated, to confirm
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ…
- music source to confirm: most likely stock library music (52%); how to check is under “Sound”

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 773 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 214 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 72 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 756 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 381 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/packaging.md | 1121 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 1843 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 581 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 105005 | Full raw data · for programs; a model rarely needs it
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
