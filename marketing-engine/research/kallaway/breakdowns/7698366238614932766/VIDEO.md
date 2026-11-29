---
videomd: 1
name: '7698366238614932766'
description: 'A 84 s news explainer on Elon Musk''s Terafab chip factory: split-screen b-roll over Kallaway on camera, scale numbers first, a "master plan" mechanism second, a hard opinion stop. Made with (inferred): 3D render 48%, live action 22%, film / TV footage 21%, code / template render 6%, still image + pan/zoom 3%'
source:
  file: 7698366238614932766.mp4
  sha256: 99d549d78917642008d42824808e95b676cbfe3233eacb836f5ddb452d4b15b9
  duration: 83.959
  size: 1080x1920
  fps: 23.976
  aspect: '9:16'
shots: 65
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  cg_3d: 0.4774
  live_action: 0.2151
  film_footage: 0.2096
  code_render: 0.0641
  still_motion: 0.0338
confidence: 0.651
readers:
- tools
- agent
open_questions: 36
generator:
  name: rea-video
  version: 0.1.0
---

# 7698366238614932766.mp4

**Verdict** (inferred): Mixed production: 3D render 48% + live action 22% + film / TV footage 21% + code / template render 6% + still image + pan/zoom 3%; overlays: styled text, text labels, static graphics, subtitles, title (composited in code / an editor); real material used: live footage (18.1s), clip from a film / series (17.6s); audio: voice + 7 sound effects; packaging: 5 subtitle lines, styled text ×13, text labels ×168, 5 sound effects land on text / sticker pops
**What it says**: A 84 s news explainer on Elon Musk's Terafab chip factory: split-screen b-roll over Kallaway on camera, scale numbers first, a "master plan" mechanism second, a hard opinion stop.
**Narrative**: #01-07 grab attention → #08-13 add information → #14-15 show evidence → #16-19 turn → #20-23 set the scene → #24-32 show evidence → #33-37 add information → #38-44 deliver the conclusion → #45-54 show evidence → #55-65 deliver the conclusion
**Made with** (inferred, by duration): 3D render 48%, live action 22%, film / TV footage 21%, code / template render 6%, still image + pan/zoom 3%
**Remake**: 33 3D render shots → 15 generation units, 15 MiniMax H3 / H3 Max calls; live action 13 shots → 1 scene, 2 camera setups; code render / screen capture 2 shots → 1 code project (2 parts); still-image move / static frame 2 shots → rebuilt locally; film / TV footage 15 shots → cut from the source
**Real material to collect**: 28 shots (42% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- Shot #1 (0.0–0.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #3 (1.1–1.8s): 3D render at only 46% confidence, runner-up AI-generated video
- Shot #4 (1.8–2.5s): 3D render at only 45% confidence, runner-up AI-generated video
- Shot #6 (3.5–4.3s): 3D render at only 58% confidence, runner-up AI-generated video
- Shot #14 (8.3–13.3s): code / template render at only 51% confidence, runner-up screen recording / screenshot
- Shot #17 (18.4–19.9s): 3D render at only 47% confidence, runner-up AI-generated video
- Shot #18 (19.9–21.7s): 3D render at only 54% confidence, runner-up AI-generated video
- Shot #20 (22.9–23.6s): 3D render at only 42% confidence, runner-up AI-generated video
- 28 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 5979 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 1171 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 340 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 372 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1888 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 1174 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 3914 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 12965 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 479 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 666 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 304932 | Full raw data · for programs; a model rarely needs it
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
