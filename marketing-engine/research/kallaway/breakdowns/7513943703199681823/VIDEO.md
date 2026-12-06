---
videomd: 1
name: '7513943703199681823'
description: 'Kallaway narrates a living-brain-cell computer story over a split screen: concrete lab b-roll on top, him on camera below, hard-hitting word captions, five numbers, a twist and a $35,000 product revea Made with (inferred): film / TV footage 48%, live action 32%, code / template render 12%, 3D render 4%, AI-generated video 4%, screen recording / screenshot 1%'
source:
  file: 7513943703199681823.mp4
  sha256: bc91e0265fa5b5a5f706ab8ffdac087e231b546e8dec9234979fea5906f0f41a
  duration: 93.594
  size: 1080x1920
  fps: 23.976
  aspect: '9:16'
shots: 70
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  film_footage: 0.4759
  live_action: 0.3186
  code_render: 0.1159
  cg_3d: 0.0397
  ai_video: 0.0352
  screen_capture: 0.0147
confidence: 0.652
readers:
- tools
- agent
open_questions: 65
generator:
  name: rea-video
  version: 0.1.0
---

# 7513943703199681823.mp4

**Verdict** (inferred): Mixed production: live action or AI, to confirm 83% + code / template render 12% + 3D render 4% + screen recording / screenshot 1%; overlays: animated sticker / GIF, styled text, text labels, static graphics, subtitles, title (composited in code / an editor); real material used: clip from a film / series (44.5s), live footage (29.8s), screen recording (3.0s), UI screenshot (1.4s); references to prepare for the remake: UI reference recording (3 shots); audio: voice + music 79.5BPM (to confirm, leaning stock library music) + 1 sound effects; packaging: styled text ×3, text labels ×106, stickers / GIFs ×1
**What it says**: Kallaway narrates a living-brain-cell computer story over a split screen: concrete lab b-roll on top, him on camera below, hard-hitting word captions, five numbers, a twist and a $35,000 product revea
**Narrative**: #01-09 grab attention → #10-18 set the scene → #19-40 add information → #41-51 show evidence → #52-61 turn → #62-66 show evidence → #67-70 deliver the conclusion
**Made with** (inferred, by duration): film / TV footage 48%, live action 32%, code / template render 12%, 3D render 4%, AI-generated video 4%, screen recording / screenshot 1%
**Remake**: 5 3D render shots + 3 AI video shots → 7 generation units, 7 MiniMax H3 / H3 Max calls; live action 16 shots → 1 scene, 2 camera setups; code render / screen capture 10 shots → 1 code project (8 parts); film / TV footage 36 shots → cut from the source
**Real material to collect**: 55 shots (83% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- Shot #1 (0.0–1.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #2 (1.1–1.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #3 (1.9–2.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #4 (2.8–3.2s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #5 (3.2–3.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #9 (5.9–6.7s): Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the fil…
- Shot #10 (6.7–8.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas…
- Shot #11 (8.6–9.7s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas…
- 57 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 6857 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 1231 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 357 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 648 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 2064 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 993 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 3872 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 10082 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 599 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 705 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 322499 | Full raw data · for programs; a model rarely needs it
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
