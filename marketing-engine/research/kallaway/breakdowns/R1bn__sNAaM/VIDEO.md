---
videomd: 1
name: r1bn-snaam
description: 'On-camera b-roll explainer: Nolan refuses CGI, so he really blew things up; five stunts in a countdown ending on a hospital explosion. Hooks on a famous film scene plus a surprising director fact. Made with (inferred): film / TV footage 73%, live action 27%'
source:
  file: R1bn__sNAaM.mp4
  sha256: 212845816dbb1a892ee5fcfafcb4089b6d22ded72275046f62654b8c0b7228ff
  duration: 59.893
  size: 1080x1920
  fps: 23.976
  aspect: '9:16'
shots: 52
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  film_footage: 0.7347
  live_action: 0.2653
confidence: 0.706
readers:
- tools
- agent
open_questions: 41
generator:
  name: rea-video
  version: 0.1.0
---

# R1bn__sNAaM.mp4

**Verdict** (inferred): Mixed production: live action or AI, to confirm 76% + live action 24%; overlays: text labels, static graphics, subtitles, title (composited in code / an editor); real material used: clip from a film / series (44.0s), live footage (15.9s); audio: voice + music 117.5BPM (to confirm, leaning stock library music) + 2 sound effects; packaging: 25 subtitle lines, text labels ×52, 1 sound effects land on text / sticker pops
**What it says**: On-camera b-roll explainer: Nolan refuses CGI, so he really blew things up; five stunts in a countdown ending on a hospital explosion. Hooks on a famous film scene plus a surprising director fact.
**Narrative**: #01-03 grab attention → #04 set the scene → #05-06 grab attention → #07-09 add information → #10 turn → #11 add information → #12-15 show evidence → #16 grab attention → #17-19 show evidence → #20 turn → #21-27 add information → #28 grab attention → #29-33 show evidence → #34 turn → #35 add information → #36 turn → #37-40 show evidence → #41 add information → #42-43 show evidence → #44 add information → #45-47 show evidence → #48 turn → #49 add information → #50-52 deliver the conclusion
**Made with** (inferred, by duration): film / TV footage 73%, live action 27%
**Remake**: live action 14 shots → 1 scene, 2 camera setups; film / TV footage 38 shots → cut from the source
**Real material to collect**: 52 shots (100% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again

## Open questions

- Shot #2 (0.3–0.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #3 (0.9–1.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #4 (1.8–3.0s): Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the fil…
- Shot #5 (3.0–3.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #6 (3.8–4.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #8 (5.8–6.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #9 (6.5–7.2s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #11 (8.1–9.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas…
- 33 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 4705 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 1112 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 209 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 640 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1326 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 865 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 2970 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 3333 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 359 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 678 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 179340 | Full raw data · for programs; a model rarely needs it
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
