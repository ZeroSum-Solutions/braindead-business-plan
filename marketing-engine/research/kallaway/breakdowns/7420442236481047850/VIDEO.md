---
videomd: 1
name: '7420442236481047850'
description: 'Kallaway presents Alex Lab, a Russian engineer building a working Iron Man suit, using split-screen real workshop footage over Kallaway on camera in a 46 s story. Made with (inferred): film / TV footage 67%, live action 20%, AI-generated video 7%, 3D render 6%'
source:
  file: 7420442236481047850.mp4
  sha256: 7a97bda823823aff691f019ae855b2b0ad69c5b09a620c300df1420d7d9efd74
  duration: 46.547
  size: 1080x1920
  fps: 23.976
  aspect: '9:16'
shots: 50
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  film_footage: 0.6676
  live_action: 0.1989
  ai_video: 0.0735
  cg_3d: 0.06
confidence: 0.668
readers:
- tools
- agent
open_questions: 40
generator:
  name: rea-video
  version: 0.1.0
---

# 7420442236481047850.mp4

**Verdict** (inferred): Mixed production: live action or AI, to confirm 74% + live action 20% + 3D render 6%; overlays: styled text, text labels, static graphics, subtitles, title (composited in code / an editor); real material used: clip from a film / series (31.1s), live footage (9.3s); audio: voice + 6 sound effects; packaging: styled text ×9, text labels ×125, 4 sound effects land on text / sticker pops
**What it says**: Kallaway presents Alex Lab, a Russian engineer building a working Iron Man suit, using split-screen real workshop footage over Kallaway on camera in a 46 s story.
**Narrative**: #01-05 grab attention → #06-11 turn → #12-16 set the scene → #17-35 show evidence → #36-43 turn → #44-50 deliver the conclusion
**Made with** (inferred, by duration): film / TV footage 67%, live action 20%, AI-generated video 7%, 3D render 6%
**Remake**: 3 3D render shots + 3 AI video shots → 4 generation units, 4 MiniMax H3 / H3 Max calls; live action 11 shots → 2 scenes, 2 camera setups; film / TV footage 33 shots → cut from the source
**Real material to collect**: 44 shots (87% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- Shot #1 (0.0–0.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #2 (0.4–1.3s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #3 (1.3–2.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #4 (2.0–2.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #5 (2.9–3.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #7 (4.4–5.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #8 (5.4–6.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #9 (6.1–7.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- 32 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 4821 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 830 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 305 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 312 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1163 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 1045 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 3946 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 3467 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 323 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 667 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 202985 | Full raw data · for programs; a model rarely needs it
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
