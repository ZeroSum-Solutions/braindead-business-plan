---
videomd: 1
name: '7690630566726618399'
description: 'Brand-brief explainer for Gemini Live: Kallaway demonstrates a voice-built brand-partnership content pipeline across Google Workspace in 119 s; reach is paid, shares are near zero. Made with (inferred): live action 51%, 3D render 23%, screen recording / screenshot 17%, AI-generated video 6%, code / template render 3%'
source:
  file: 7690630566726618399.mp4
  sha256: 5f5aac8267e0892cbc09700dc5c935c5d361b30d14bce76a3080d24f776dcfb5
  duration: 119.328
  size: 1080x1920
  fps: 23.976
  aspect: '9:16'
shots: 54
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  live_action: 0.5117
  cg_3d: 0.2279
  screen_capture: 0.1688
  ai_video: 0.0587
  code_render: 0.0329
confidence: 0.626
readers:
- tools
- agent
open_questions: 23
generator:
  name: rea-video
  version: 0.1.0
---

# 7690630566726618399.mp4

**Verdict** (inferred): Mixed production: live action 51% + 3D render 23% + screen recording / screenshot 17% + AI-generated video 6% + code / template render 3%; overlays: styled text, text labels, static graphics, subtitles, title (composited in code / an editor); real material used: live footage (61.1s), screen recording (44.7s), UI screenshot (26.1s); references to prepare for the remake: UI reference recording (4 shots), logo / brand reference (1 shots); audio: voice + music 191.4BPM (to confirm, leaning stock library music) + 8 sound effects; packaging: 32 subtitle lines, styled text ×2, text labels ×443, 6 sound effects land on text / sticker pops
**What it says**: Brand-brief explainer for Gemini Live: Kallaway demonstrates a voice-built brand-partnership content pipeline across Google Workspace in 119 s; reach is paid, shares are near zero.
**Narrative**: #01-04 grab attention → #05-12 set the scene → #13-25 show evidence → #26-48 add information → #49-54 call to action
**Made with** (inferred, by duration): live action 51%, 3D render 23%, screen recording / screenshot 17%, AI-generated video 6%, code / template render 3%
**Remake**: 13 3D render shots + 4 AI video shots → 10 generation units, 10 MiniMax H3 / H3 Max calls; live action 27 shots → 5 scenes, 10 camera setups; code render / screen capture 10 shots → 1 code project (8 parts)
**Real material to collect**: 46 shots (89% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- Shot #1 (0.0–3.3s): 3D render at only 52% confidence, runner-up AI-generated video
- Shot #6 (9.9–12.5s): Tools say AI-generated video, the image review says screen recording / screenshot; on the AI / live-action axis the fusion follows the tool…
- Shot #8 (14.4–15.4s): screen recording / screenshot at only 54% confidence, runner-up code / template render
- Shot #9 (15.4–16.8s): screen recording / screenshot at only 53% confidence, runner-up code / template render
- Shot #10 (16.8–17.3s): 3D render at only 53% confidence, runner-up code / template render
- Shot #11 (17.3–18.6s): screen recording / screenshot at only 55% confidence, runner-up code / template render
- Shot #14 (23.9–25.8s): 3D render at only 53% confidence, runner-up AI-generated video
- Shot #16 (28.5–30.2s): screen recording / screenshot at only 48% confidence, runner-up code / template render
- 15 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 4853 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 1036 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 306 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 779 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 2137 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 1003 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4335 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 13471 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 671 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 673 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 480010 | Full raw data · for programs; a model rarely needs it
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
