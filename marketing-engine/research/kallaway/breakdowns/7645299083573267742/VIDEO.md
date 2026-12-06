---
videomd: 1
name: '7645299083573267742'
description: 'Kane says OpenAI just solved one of the most famous unsolved math problems, explains that the interesting part is how (not brute force but a chain of reasoning humans never tried), and frames it as th Made with (inferred): live action 34%, code / template render 27%, film / TV footage 19%, 3D render 12%, screen recording / screenshot 8%'
source:
  file: 7645299083573267742.mp4
  sha256: 10189643d1cecca16c554ad66a1cce95535a88accae6f5dd7d9d506e5a47e000
  duration: 72.698
  size: 1080x1920
  fps: 23.976
  aspect: '9:16'
shots: 58
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  live_action: 0.3362
  code_render: 0.2748
  film_footage: 0.1876
  cg_3d: 0.117
  screen_capture: 0.0843
confidence: 0.698
readers:
- tools
- agent
open_questions: 35
generator:
  name: rea-video
  version: 0.1.0
---

# 7645299083573267742.mp4

**Verdict** (inferred): Mixed production: live action 34% + code / template render 27% + film / TV footage 19% + 3D render 12% + screen recording / screenshot 8% (37% of the duration lacks evidence for live action vs AI, to confirm); overlays: animated sticker / GIF, styled text, text labels, static graphics, subtitles, title (composited in code / an editor); real material used: live footage (24.4s), clip from a film / series (13.6s), UI screenshot (6.1s), screen recording (6.1s); audio: voice + 5 sound effects; packaging: styled text ×5, text labels ×111, stickers / GIFs ×1, 3 sound effects land on text / sticker pops
**What it says**: Kane says OpenAI just solved one of the most famous unsolved math problems, explains that the interesting part is how (not brute force but a chain of reasoning humans never tried), and frames it as th
**Narrative**: #01-15 grab attention → #16-27 set the scene → #28-33 turn → #34-43 show evidence → #44-46 deliver the conclusion → #47-52 set the mood → #53-58 deliver the conclusion
**Made with** (inferred, by duration): live action 34%, code / template render 27%, film / TV footage 19%, 3D render 12%, screen recording / screenshot 8%
**Remake**: 7 3D render shots → 4 generation units, 4 MiniMax H3 / H3 Max calls; live action 20 shots → 1 scene, 6 camera setups; code render / screen capture 19 shots → 1 code project (9 parts); film / TV footage 12 shots → cut from the source
**Real material to collect**: 35 shots (61% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- Shot #3 (1.2–2.0s): Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the fil…
- Shot #4 (2.0–2.5s): Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the fil…
- Shot #5 (2.5–3.5s): Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the fil…
- Shot #6 (3.5–4.1s): Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the fil…
- Shot #8 (5.7–6.6s): 3D render at only 57% confidence, runner-up code / template render
- Shot #9 (6.6–8.5s): Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the fil…
- Shot #11 (9.2–10.0s): Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the f…
- Shot #13 (10.9–12.1s): Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the …
- 27 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 5244 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 1124 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 284 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 358 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1705 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 1081 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4129 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 12925 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 485 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 623 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 291838 | Full raw data · for programs; a model rarely needs it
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
