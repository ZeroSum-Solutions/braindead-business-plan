---
videomd: 1
name: '7259928144126283050'
description: 'Kallaway explains Fable''s "The Simulation", an AI system that auto-generates South Park episodes, using a split screen of show clips and demo footage over him on camera. Made with (inferred): film / TV footage 31%, live action 30%, screen recording / screenshot 21%, 3D render 12%, AI-generated video 7%'
source:
  file: 7259928144126283050.mp4
  sha256: 50f1f7b94506ae8956432bf27bc68b278d041ea0e724ac59624c7ef78da12c18
  duration: 79.204
  size: 1080x1920
  fps: 23.976
  aspect: '9:16'
shots: 51
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  film_footage: 0.3149
  live_action: 0.2986
  screen_capture: 0.2059
  cg_3d: 0.1153
  ai_video: 0.0653
confidence: 0.611
readers:
- tools
- agent
open_questions: 32
generator:
  name: rea-video
  version: 0.1.0
---

# 7259928144126283050.mp4

**Verdict** (inferred): Mixed production: film / TV footage 31% + live action 30% + screen recording / screenshot 21% + 3D render 12% + AI-generated video 7% (38% of the duration lacks evidence for live action vs AI, to confirm); overlays: styled text, text labels, static graphics, subtitles, title (composited in code / an editor); real material used: clip from a film / series (24.9s), live footage (23.6s), UI screenshot (16.3s), screen recording (6.6s); audio: voice + music 166.7BPM (to confirm, leaning stock library music) + 4 sound effects; packaging: 136 subtitle lines, styled text ×3, text labels ×79, 2 sound effects land on text / sticker pops
**What it says**: Kallaway explains Fable's "The Simulation", an AI system that auto-generates South Park episodes, using a split screen of show clips and demo footage over him on camera.
**Narrative**: #01-03 grab attention → #04-12 set the scene → #13-36 add information → #37-41 show evidence → #42-47 turn → #48-51 deliver the conclusion
**Made with** (inferred, by duration): film / TV footage 31%, live action 30%, screen recording / screenshot 21%, 3D render 12%, AI-generated video 7%
**Remake**: 3 3D render shots + 5 AI video shots → 4 generation units, 4 MiniMax H3 / H3 Max calls; live action 19 shots → 1 scene, 3 camera setups; code render / screen capture 6 shots → 1 code project (6 parts); film / TV footage 18 shots → cut from the source
**Real material to collect**: 44 shots (85% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- Shot #2 (0.4–1.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #4 (2.0–5.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #6 (6.3–6.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #7 (6.9–8.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #9 (9.4–11.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas…
- Shot #10 (11.0–11.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dram…
- Shot #11 (11.5–15.6s): screen recording / screenshot at only 60% confidence, runner-up code / template render
- Shot #13 (16.3–17.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dram…
- 24 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 4878 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 1137 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 322 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 646 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1677 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 1043 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4608 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 8113 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 514 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 653 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 299087 | Full raw data · for programs; a model rarely needs it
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
