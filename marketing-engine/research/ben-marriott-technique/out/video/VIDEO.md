---
videomd: 1
name: video
description: 'Presenter to camera (A-roll), medium close-up, soft window light, shallow depth of field.; Screen recording of the editing software showing the comp, keyframes or the graph editor''s speed curve. Made with (inferred): screen recording / screenshot 44%, 2D animation 31%, live action 18%, film / TV footage 7%, code / template render 1%'
source:
  file: video.mp4
  sha256: ba87e9dfacb561b7bc8fa1a7769f740d2b1694cbae16210c06892f31a8062190
  duration: 481.72
  size: 1920x1080
  fps: 25.0
  aspect: '16:9'
shots: 225
lang: en
made_mix:
  screen_capture: 0.4382
  anim_2d: 0.3071
  live_action: 0.1767
  film_footage: 0.0683
  code_render: 0.0098
confidence: 1.0
readers:
- tools
- agent
- human
open_questions: 25
generator:
  name: rea-video
  version: 0.1.0
---

# video.mp4

**Verdict** (inferred): Mixed production: screen recording / screenshot 44% + 2D animation 31% + live action 18% + film / TV footage 7% + code / template render 1%; overlays: animated sticker / GIF, styled text, text labels, static graphics, static sticker, subtitles, title (composited in code / an editor); real material used: UI screenshot (211.1s), live footage (85.1s), clip from a film / series (32.9s); audio: voice + 20 sound effects; packaging: 104 subtitle lines, styled text ×3, text labels ×70, stickers / GIFs ×11, 3 sound effects land on text / sticker pops
**Made with** (inferred, by duration): screen recording / screenshot 44%, 2D animation 31%, live action 18%, film / TV footage 7%, code / template render 1%
**Remake**: 69 2D animation shots → 24 generation units, 25 MiniMax H3 / H3 Max calls; live action 28 shots → 3 scenes, 5 camera setups; code render / screen capture 101 shots → 1 code project (18 parts); film / TV footage 27 shots → cut from the source
**Real material to collect**: 152 shots (68% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- Shot #97 (159.8–161.2s): embedded video clip: real material or generated, to confirm
- Shot #114 (201.4–202.0s): photo / image: real material or generated, to confirm
- Shot #120 (211.8–213.2s): embedded video clip: real material or generated, to confirm
- Shot #122 (215.0–219.2s): embedded video clip: real material or generated, to confirm
- Shot #123 (219.2–220.7s): photo / image: real material or generated, to confirm
- Shot #124 (220.7–222.1s): embedded video clip: real material or generated, to confirm
- Shot #126 (231.8–235.0s): photo / image: real material or generated, to confirm
- Shot #127 (235.0–235.7s): photo / image: real material or generated, to confirm
- 17 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 14831 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 87 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 113 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 600 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 8165 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 758 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4775 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 36181 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 563 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 824344 | Full raw data · for programs; a model rarely needs it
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
