---
videomd: 1
name: '7243957380323478830'
description: 'Messi''s Inter Miami deal as a business puzzle: he refused $1.7B (Saudi), and Miami''s counter-offer stacked streaming, apparel and ownership shares, then ends by asking whether every other star could d Made with (inferred): live action 36%, AI-generated video 25%, film / TV footage 24%, code / template render 6%, 2D animation 5%, screen recording / screenshot 4%'
source:
  file: 7243957380323478830.mp4
  sha256: d39a6b788d5863475d229486b5e94264fcdd0da1b4fd0edef7a724227fd0bfce
  duration: 86.962
  size: 1080x1920
  fps: 23.976
  aspect: '9:16'
shots: 63
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  live_action: 0.3578
  ai_video: 0.2494
  film_footage: 0.2403
  code_render: 0.0623
  anim_2d: 0.0456
  screen_capture: 0.0446
confidence: 0.651
readers:
- tools
- agent
open_questions: 41
generator:
  name: rea-video
  version: 0.1.0
---

# 7243957380323478830.mp4

**Verdict** (inferred): Mixed production: live action or AI, to confirm 51% + live action 36% + code / template render 6% + screen recording / screenshot 4% + AI-generated video 3%; overlays: styled text, text labels, static graphics, subtitles, title (composited in code / an editor); real material used: live footage (31.1s), clip from a film / series (20.9s), UI screenshot (3.9s), screen recording (1.3s); audio: voice + music 92.3BPM (to confirm, leaning stock library music) + 4 sound effects; packaging: 51 subtitle lines, styled text ×3, text labels ×82, 4 sound effects land on text / sticker pops
**What it says**: Messi's Inter Miami deal as a business puzzle: he refused $1.7B (Saudi), and Miami's counter-offer stacked streaming, apparel and ownership shares, then ends by asking whether every other star could d
**Narrative**: #01-05 grab attention → #06-09 set the scene → #10-11 turn → #12-13 show evidence → #14 set the scene → #15 turn → #16-17 set the scene → #18 turn → #19-25 add information → #26-29 show evidence → #30-32 add information → #33 turn → #34-36 add information → #37-38 show evidence → #39-40 add information → #41 show evidence → #42 turn → #43 deliver the conclusion → #44-49 show evidence → #50 add information → #51-53 show evidence → #54-55 turn → #56-62 add information → #63 call to action
**Made with** (inferred, by duration): live action 36%, AI-generated video 25%, film / TV footage 24%, code / template render 6%, 2D animation 5%, screen recording / screenshot 4%
**Remake**: 3 2D animation shots + 16 AI video shots → 12 generation units, 12 MiniMax H3 / H3 Max calls; live action 21 shots → 1 scene, 4 camera setups; code render / screen capture 7 shots → 1 code project (5 parts); film / TV footage 16 shots → cut from the source
**Real material to collect**: 40 shots (64% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- Shot #2 (2.4–3.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #3 (3.5–4.8s): 2D animation rests on a single image reader (the tools cannot measure this class): 2D animation is easily confused with code-driven motion g…
- Shot #4 (4.8–5.8s): 2D animation rests on a single image reader (the tools cannot measure this class): 2D animation is easily confused with code-driven motion g…
- Shot #6 (7.2–9.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas …
- Shot #7 (9.0–11.1s): Tools say AI-generated video, the image review says still image + pan/zoom; on the AI / live-action axis the fusion follows the tools (eval…
- Shot #8 (11.1–12.0s): Tools say AI-generated video, the image review says still image + pan/zoom; on the AI / live-action axis the fusion follows the tools (eva…
- Shot #9 (12.0–13.0s): photo / image: real material or generated, to confirm
- Shot #13 (15.3–16.6s): screen recording / screenshot at only 39% confidence, runner-up 3D render
- 33 more, see the `flag` lines in `video/timeline.md`

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 5449 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 1597 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 302 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 709 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 1905 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 1306 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 4469 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 11673 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 537 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 685 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 295353 | Full raw data · for programs; a model rarely needs it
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
