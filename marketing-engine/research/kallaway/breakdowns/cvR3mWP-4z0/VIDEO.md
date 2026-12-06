---
videomd: 1
name: cvr3mwp-4z0
description: 'Business-of-celebrity explainer: Neymar''s Saudi deal is $300M but the perks (paid posts, jet, mansion, cars) are bigger; a thesis that the Saudis buy influence, then a running list of perks. Same temp Made with (inferred): film / TV footage 54%, live action 38%, screen recording / screenshot 5%, AI-generated video 2%, 3D render 2%'
source:
  file: cvR3mWP-4z0.mp4
  sha256: f89880e791fa3786ac4cda9f1be222bfd32700ab644f9fcfc8d135e48450bec2
  duration: 57.098
  size: 1080x1920
  fps: 23.976
  aspect: '9:16'
shots: 52
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  film_footage: 0.5405
  live_action: 0.3769
  screen_capture: 0.0453
  ai_video: 0.0219
  cg_3d: 0.0153
confidence: 0.699
readers:
- tools
- agent
open_questions: 37
generator:
  name: rea-video
  version: 0.1.0
---

# cvR3mWP-4z0.mp4

**Verdict** (inferred): Mixed production: live action or AI, to confirm 56% + live action 38% + screen recording / screenshot 5% + 3D render 2%; overlays: styled text, text labels, static graphics, subtitles, title (composited in code / an editor); real material used: clip from a film / series (30.9s), live footage (21.5s), screen recording (3.5s), UI screenshot (2.6s); audio: voice + music 137.8BPM (to confirm, leaning stock library music) + 2 sound effects; packaging: 32 subtitle lines, styled text ×5, text labels ×177, 2 sound effects land on text / sticker pops
**What it says**: Business-of-celebrity explainer: Neymar's Saudi deal is $300M but the perks (paid posts, jet, mansion, cars) are bigger; a thesis that the Saudis buy influence, then a running list of perks. Same temp
**Narrative**: #01-04 grab attention → #05 set the scene → #06 turn → #07-10 add information → #11 grab attention → #12-13 add information → #14 show evidence → #15 add information → #16 show evidence → #17 add information → #18 show evidence → #19 add information → #20-23 show evidence → #24 turn → #25 add information → #26 show evidence → #27 deliver the conclusion → #28-30 add information → #31 turn → #32-34 add information → #35-37 show evidence → #38 turn → #39 show evidence → #40-41 add information → #42-44 show evidence → #45 add information → #46-49 show evidence → #50-52 deliver the conclusion
**Made with** (inferred, by duration): film / TV footage 54%, live action 38%, screen recording / screenshot 5%, AI-generated video 2%, 3D render 2%
**Remake**: 2 AI video shots + 1 3D render shot → 1 generation unit, 1 MiniMax H3 / H3 Max call; live action 17 shots → 1 scene, 1 camera setup; code render / screen capture 1 shot → 1 code project; film / TV footage 31 shots → cut from the source
**Real material to collect**: 50 shots (98% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- Shot #2 (1.5–3.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #4 (4.5–5.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #5 (5.5–6.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #7 (7.1–7.7s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #8 (7.7–8.2s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #9 (8.2–8.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #10 (8.8–9.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas…
- Shot #12 (10.9–12.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dram…
- 29 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 4690 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 1061 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 220 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 648 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1346 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 849 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4400 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 6114 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 339 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 695 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 268499 | Full raw data · for programs; a model rarely needs it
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
