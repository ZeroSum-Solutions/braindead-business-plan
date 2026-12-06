---
videomd: 1
name: '7686279705795841310'
description: 'Kane announces that ChatGPT (GPT-6 Astra in Codex) can now edit video by controlling DaVinci Resolve over an MCP, calls it a seminal moment, admits the edits are imperfect, and tells video creators to Made with (inferred): 3D render 31%, screen recording / screenshot 30%, live action 23%, code / template render 11%, film / TV footage 4%, AI-generated video 1%'
source:
  file: 7686279705795841310.mp4
  sha256: cf9b7965b5522fb538b4c740d06709c94f0747e90671b2ac4c64bd070a9555df
  duration: 80.455
  size: 1080x1920
  fps: 23.976
  aspect: '9:16'
shots: 63
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  cg_3d: 0.309
  screen_capture: 0.3027
  live_action: 0.2291
  code_render: 0.1094
  film_footage: 0.0352
  ai_video: 0.0145
confidence: 0.598
readers:
- tools
- agent
open_questions: 37
generator:
  name: rea-video
  version: 0.1.0
---

# 7686279705795841310.mp4

**Verdict** (inferred): Mixed production: 3D render 31% + screen recording / screenshot 30% + live action 23% + code / template render 11% + film / TV footage 4% + AI-generated video 1%; overlays: text labels, static graphics, subtitles, title (composited in code / an editor); real material used: UI screenshot (24.4s), live footage (18.4s), clip from a film / series (2.8s), screen recording (1.7s); audio: voice + music 105.5BPM (to confirm, leaning stock library music) + 13 sound effects; packaging: text labels ×138, 6 sound effects land on text / sticker pops
**What it says**: Kane announces that ChatGPT (GPT-6 Astra in Codex) can now edit video by controlling DaVinci Resolve over an MCP, calls it a seminal moment, admits the edits are imperfect, and tells video creators to
**Narrative**: #01-11 grab attention → #12-29 add information → #30-32 set the mood → #33-42 show evidence → #43-49 turn → #50-60 deliver the conclusion → #61-63 call to action
**Made with** (inferred, by duration): 3D render 31%, screen recording / screenshot 30%, live action 23%, code / template render 11%, film / TV footage 4%, AI-generated video 1%
**Remake**: 15 3D render shots + 2 AI video shots → 10 generation units, 10 MiniMax H3 / H3 Max calls; live action 14 shots → 1 scene, 4 camera setups; code render / screen capture 30 shots → 1 code project (11 parts); film / TV footage 2 shots → cut from the source
**Real material to collect**: 37 shots (57% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- Shot #1 (0.0–1.6s): 3D render at only 51% confidence, runner-up AI-generated video
- Shot #2 (1.6–2.5s): Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the fil…
- Shot #3 (2.5–3.2s): Tools say 3D render, the image review says AI-generated video; on the AI / live-action axis the fusion follows the tools (eval-calibrated): …
- Shot #4 (3.2–4.2s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #6 (6.3–8.3s): screen recording / screenshot at only 49% confidence, runner-up code / template render
- Shot #8 (9.7–10.2s): screen recording / screenshot at only 35% confidence, runner-up AI-generated video
- Shot #9 (10.2–10.8s): screen recording / screenshot at only 40% confidence, runner-up code / template render
- Shot #11 (11.8–13.1s): screen recording / screenshot at only 49% confidence, runner-up AI-generated video
- 29 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 5756 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 779 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 323 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 774 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1883 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 1044 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 3920 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 15822 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 407 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 605 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 404447 | Full raw data · for programs; a model rarely needs it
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
