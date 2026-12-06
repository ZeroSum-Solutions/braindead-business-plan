---
videomd: 1
part: remake
tokens: 10070
---

## Remake plan

### Step by step

This is a film commentary / film-clip montage. Do the steps in this order; the detail for each is in the matching subsection below. 32% of the time is a talking head; its steps are included.

1. **Write the content**: write yours in the same 7 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (clip from a film / series, live footage, screen recording, UI screenshot) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway; product and logo references under “Reference material to prepare”
3. **Generate**: 7 calls (7 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Shoot**: phone held vertical, mostly close-up; light: low key (subject lit on its own, background held black) — one tightly controlled key lights only the subject, one LED with a gridded softbox / snoot, from the front-side; grade: natural (close to the original colours) (setups under “Shoot”)
6. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
7. **Voice**: where the original voice comes from is to confirm; record it yourself or use TTS; 17 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
8. **Edit**: follow the order and lengths in the shot list; the original has 70 shots at 1.3s each; 6 transitions under “Edit”
9. **Subtitles and styled text**: timing and style under “Packaging layer”
10. **Music**: find a track at the same tempo and mood (source: to confirm, about 80 BPM, C major)
11. **Sound effects**: 1; place similar ones from a library at the times under “Sound”
12. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**5 3D render shots + 3 AI video shots → 7 generation units, 7 MiniMax H3 / H3 Max calls; live action 16 shots → 1 scene, 2 camera setups; code render / screen capture 10 shots → 1 code project (8 parts); film / TV footage 36 shots → cut from the source**

### Generation units

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #6, #7 | 3.6–4.9s | generate 4s, trim to 1.3s | reference images |
| G2 | #12 | 9.7–10.8s | generate 4s, trim to 1.1s | reference images |
| G3 | #22 | 18.7–19.6s | generate 4s, trim to 0.9s | reference images |
| G4 | #32 | 36.5–37.0s | generate 4s, trim to 0.5s | reference images |
| G5 | #39 | 45.1–46.3s | generate 4s, trim to 1.2s | reference images |
| G6 | #64 | 81.9–82.5s | generate 4s, trim to 0.6s | reference images |
| G7 | #69 | 90.0–91.5s | generate 4s, trim to 1.5s | reference images |

**Why it is split this way**

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; the voice was recorded by a person: record it separately and mix it in rather than having the video model speak, so copy and timing stay editable
- Packaging: the text label, sticker on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

**Frames to make first (8)**

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #6 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_006_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot006.png` |
| #7 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_007_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot007.png` |
| #12 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_012_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot012.png` |
| #22 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #12 (locks Kane Kallaway look and outfit); `shots/shot_022_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot022.png` |
| #32 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #12 (locks Kane Kallaway look and outfit); `shots/shot_032_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot032.png` |
| #39 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #12 (locks Kane Kallaway look and outfit); `shots/shot_039_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot039.png` |
| #64 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #12 (locks Kane Kallaway look and outfit); `shots/shot_064_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot064.png` |
| #69 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #12 (locks Kane Kallaway look and outfit); `shots/shot_069_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot069.png` |

- **#6 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium shot, subject in the upper left of the frame, camera push-in. Full-screen b-roll: Full-screen glowing blue-orange brain scan render, face in a small circle at top-left
- **#7 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium shot, subject in the upper left of the frame. Full-screen b-roll: Full-screen colourful brain scan render with a face circle at top-left
- **#12 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen, b-roll top half: Lab device readout UI (4.91 / 20.76 oxygen) in the top half; Kallaway talking to camera in the bottom half
- **#22 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #12's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen, b-roll top half: Retro Pong TV render on an orange set, score 2-0; Kallaway talking to camera in the bottom half
- **#32 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #12's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen, b-roll top half: Gemini chat window, "Hi I'm Gemini" greeting, top half; Kallaway talking to camera in the bottom half
- **#39 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #12's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen, b-roll top half: Handwritten digit "4" recognition demo; Kallaway talking to camera in the bottom half
- **#64 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #12's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen, b-roll top half: Device readout UI 4.91 / 20.76; Kallaway talking to camera in the bottom half
- **#69 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #12's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Split screen, b-roll top half: Green lab-device display with live readouts; Kallaway talking to camera in the bottom half

**G1 · shots #6, #7 · 1.3s**

- reference images: source frames of shots #6, #7 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-screen b-roll: Full-screen glowing blue-orange brain scan render, face in a small circle at top-left (composition: <Picture 1>)
[Shot 2] At 00:00.626, the camera cuts to: Full-screen b-roll: Full-screen colourful brain scan render with a face circle at top-left (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · shots #12 · 1.1s**

- reference images: source frames of shots #12 (subtitles erased)
- Acting #12: excited (medium) (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen, b-roll top half: Lab device readout UI (4.91 / 20.76 oxygen) in the top half; Kallaway talking to camera in the bottom half (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · shots #22 · 0.9s**

- reference images: source frames of shots #22 (subtitles erased)
- Acting #22: excited (medium) (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen, b-roll top half: Retro Pong TV render on an orange set, score 2-0; Kallaway talking to camera in the bottom half (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · shots #32 · 0.5s**

- reference images: source frames of shots #32 (subtitles erased)
- Acting #32: excited (medium) (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen, b-roll top half: Gemini chat window, "Hi I'm Gemini" greeting, top half; Kallaway talking to camera in the bottom half (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G5 · shots #39 · 1.2s**

- reference images: source frames of shots #39 (subtitles erased)
- Acting #39: excited (medium) (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen, b-roll top half: Handwritten digit "4" recognition demo; Kallaway talking to camera in the bottom half (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G6 · shots #64 · 0.6s**

- reference images: source frames of shots #64 (subtitles erased)
- Acting #64: excited (medium) (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen, b-roll top half: Device readout UI 4.91 / 20.76; Kallaway talking to camera in the bottom half (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G7 · shots #69 · 1.5s**

- reference images: source frames of shots #69 (subtitles erased)
- Acting #69: excited (medium) (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen, b-roll top half: Green lab-device display with live readouts; Kallaway talking to camera in the bottom half (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**Prompt guides for MiniMax H3 / H3 Max**

- https://huggingface.co/MiniMaxAI/MiniMax-H3/raw/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- https://huggingface.co/MiniMaxAI/MiniMax-H3/raw/main/docs/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md
- https://platform.minimax.io/docs/api-reference/video-generation-v2-create
- https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide.md

### Shooting scenes

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #9, #13, #14, #23, #28, #31, #36, #41, #42, #46, #48, #52, #57, #60, #67, #70 (29.82s on screen); home studio, lower half of the split screen, dark, window blind and practical lamp left
- Lighting: low key (subject lit on its own, background held black), key light frame left, warm (about 3000–4000K)
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in: shots #9, #13, #14, #28, #31, #36, #41, #42, #46, #48, #57, #67, #70, 23.77s on screen, shoot about 49.8s
- Setup close-up · handheld · pan / track/push-in/static: shots #23, #52, #60, 6.05s on screen, shoot about 12.0s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #8 (4.9–5.9s)
- Part 2: shots #15 (12.6–13.2s)
- Part 3: shots #24 (21.9–23.1s)
- Part 4: shots #33 (37.0–38.4s); #33 use real screen recordings
- Part 5: shots #38 (44.1–45.1s)
- Part 6: shots #44, #45 (52.1–54.9s)
- Part 7: shots #50, #51 (62.1–64.8s)
- Part 8: shots #59 (76.0–77.5s)

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- kinetic type: Word-by-word spring() entrances (offset + scale + opacity), highlight boxes on key words; match font, size and leading from the frame
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #8 | 4.9–5.9s | kinetic type | Full-screen b-roll: Black card with the single word "human" and a face circle; motion text graphic | static frame, elements move inside it | ground #000002 · #222222 #2d2f2e #3d3b39 #f6f6f6 · drawn #443f3c #fafafa #9c6e4f #a6afb2 | — |
| #15 | 12.6–13.2s | vector shapes | Split screen, b-roll top half: Black field of binary digits / particles in the top half; Kallaway talking to camera in the bottom half | picture drifts right | ground #000002 · #0e0c0f #1e1b1d #5d514a #3c3232 · drawn #b37b49 #847771 #51433d #c6cccd | brand new |
| #24 | 21.9–23.1s | kinetic type | Full-screen b-roll: Full-screen "Why" text over a circuit-board brain graphic with face circle | push in 5%/s, picture drifts up | ground #000002 · #b7bcb9 #a39f92 #8d8075 #1d1918 · drawn #b9bdba #a6a193 #96795f | — |
| #33 | 37.0–38.4s | data chart | Split screen, b-roll top half: Gemini "Generating" screen recording, top half; Kallaway talking to camera in the bottom half | static frame, elements move inside it | ground #fcfcfc · #110f12 #392e2e #674c3e #b7bab9 · drawn #0d0a0d #f8f7f7 #1d1819 | KITH / Please think as long as needed and use all relevant data sources / to provide a thorough, actionable strategy.Provide a through / report and a table with summary / Please think as long as needed and use all relevant data sources. / to provide a thorough, actionable strategy. Provide a through |
| #38 | 44.1–45.1s | vector shapes | Split screen, b-roll top half: Green LED-grid / matrix graphic; Kallaway talking to camera in the bottom half | push in 1%/s, picture drifts up | green, white | KITH |
| #44 | 52.1–53.6s | kinetic type | Split screen, b-roll top half: Red vs blue power-comparison graphic with big numbers (supercomputer vs brain); Kallaway talking to camera in the bottom half | pull out 4%/s, picture drifts down | white, blue, red | KITH / SYSTEMERROR |
| #45 | 53.6–54.9s | vector shapes | Split screen, b-roll top half: "SYSTEM ERROR" glitch card; Kallaway talking to camera in the bottom half | push in 2%/s, picture drifts up | white, orange, blue | KITH / a complex task. |
| #50 | 62.1–63.1s | data chart | Split screen, b-roll top half: Green data / waveform visualization; Kallaway talking to camera in the bottom half | push in 31%/s, picture drifts left | cyan, white, orange | 93 |
| #51 | 63.1–64.8s | data chart | Split screen, b-roll top half: Green waveform visualization; Kallaway talking to camera in the bottom half | picture drifts left | white, orange | KITH / 75 / 53 |
| #59 | 76.0–77.5s | vector shapes | Split screen, b-roll top half: Green LED-grid graphic; Kallaway talking to camera in the bottom half | pull out 2%/s, picture drifts down | green | KITH |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #8 4.9–5.9s (dissolve in) · 3 events**

- Ground #000002; other main colours #222222 #2d2f2e #3d3b39 #f6f6f6; drawn layer #443f3c #fafafa #9c6e4f #a6afb2
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 36%–45%, y 7%–15% · #343a4a · [crop](shots/shot_008_st_01.jpg)
- S2. never moves: shape / text block · x 6%–27%, y 8%–24% · #6b6967 · [crop](shots/shot_008_st_02.jpg)
- S3. never moves: shape / text block · x 89%–92%, y 45%–50% · #1f1f1c · [crop](shots/shot_008_st_03.jpg)
- S4. never moves: shape / text block · x 89%–91%, y 52%–58% · #1e1e1e · [crop](shots/shot_008_st_04.jpg)
- Continuous layer: 1% of the frame moves through the whole shot (x 16%–73%, y 10%–45%), e.g. drifting gradients, particle flow, breathing glow
1. 4.95–5.61s · top left (x 16%–44%, y 4%–21%) · changes, moves leftward, ease-out · #523c2d · [crop](shots/shot_008_el_01.jpg)
2. 4.95–5.41s · middle (x 9%–91%, y 24%–75%) · changes, moves rightward, ease-in-out · #2e2e2d · text “human / brain cells” · [crop](shots/shot_008_el_02.jpg)
3. 5.75–5.81s · middle (x 16%–84%, y 30%–54%) · changes, instant · #3f3e3c · text “human / brain cells” · [crop](shots/shot_008_el_03.jpg)

**Motion #15 12.6–13.2s · 10 events**

- Ground #000002; other main colours #0e0c0f #1e1b1d #5d514a #3c3232; drawn layer #b37b49 #847771 #51433d #c6cccd
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 65%–100%, y 51%–57% · #1b1b2c · [crop](shots/shot_015_st_01.jpg)
- S2. never moves: shape / text block · x 35%–65%, y 52%–55% · #cb9214 · text “brand new” · [crop](shots/shot_015_st_02.jpg)
- S3. never moves: shape / text block · x 65%–100%, y 56%–66% · #4a494f · [crop](shots/shot_015_st_03.jpg)
- S4. never moves: shape / text block · x 0%–32%, y 56%–87% · #8b7a70 · [crop](shots/shot_015_st_04.jpg)
- S5. never moves: shape / text block · x 38%–44%, y 56%–61% · #1a2827 · [crop](shots/shot_015_st_05.jpg)
- S6. never moves: shape / text block · x 32%–40%, y 63%–72% · #201c1b · [crop](shots/shot_015_st_06.jpg)
- S7. never moves: shape / text block · x 88%–96%, y 67%–72% · #4c4b6c · [crop](shots/shot_015_st_07.jpg)
- S8. never moves: shape / text block · x 91%–100%, y 72%–79% · #233a46 · [crop](shots/shot_015_st_08.jpg)
- [crop L1](shots/shot_015_ly_01.jpg) [crop L2](shots/shot_015_ly_02.jpg) · Continuous layer: 16% of the frame moves through the whole shot (x 0%–100%, y 1%–97%), e.g. drifting gradients, particle flow, breathing glow
1. 12.70–13.10s · top right (x 78%–100%, y 1%–4%) · appears, slides leftward, ease-in-out · #585858 · [crop](shots/shot_015_el_01.jpg)
2. 12.70–13.10s · top (x 2%–96%, y 29%–36%) · appears, slides leftward, ease-in · #5a5a5a · [crop](shots/shot_015_el_02.jpg)
3. 12.70–13.10s · middle right (x 80%–93%, y 41%–44%) · appears, slides leftward, ease-in-out · #3d3d3d · [crop](shots/shot_015_el_03.jpg)
4. 12.70–13.10s · middle (x 51%–78%, y 49%–51%) · appears, slides leftward, ease-in · #484849 · [crop](shots/shot_015_el_04.jpg)
5. 12.70–13.10s · bottom right (x 38%–100%, y 65%–96%) · changes, moves upward, linear · #684430 · [crop](shots/shot_015_el_05.jpg)
6. 12.70–13.04s · bottom right (x 60%–100%, y 84%–100%) · changes, moves upward, ease-out · #0f0c0f · [crop](shots/shot_015_el_06.jpg)
7. 12.77–13.10s · top (x 27%–84%, y 5%–8%) · appears, slides leftward, ease-in · #575757 · [crop](shots/shot_015_el_07.jpg)
8. 12.90–13.10s · top right (x 82%–100%, y 25%–28%) · appears, slides rightward, ease-in · #414141 · [crop](shots/shot_015_el_08.jpg)
9. 12.90–13.10s · middle right (x 73%–100%, y 45%–48%) · appears, slides rightward, linear · #6d6d6d · [crop](shots/shot_015_el_09.jpg)
10. 13.04–13.10s · middle right (x 78%–93%, y 38%–40%) · appears, instant · #494949 · [crop](shots/shot_015_el_10.jpg)

**Motion #24 21.9–23.1s · 1 events**

- Ground #000002; other main colours #b7bcb9 #a39f92 #8d8075 #1d1918; drawn layer #b9bdba #a6a193 #96795f
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- [crop L1](shots/shot_024_ly_01.jpg) [crop L2](shots/shot_024_ly_02.jpg) · Continuous layer: 41% of the frame moves through the whole shot (x 4%–98%, y 5%–75%), e.g. drifting gradients, particle flow, breathing glow
1. 21.96–22.10s · top (x 29%–47%, y 10%–22%) · disappears, unfolds upward (draw-on / grow / wipe), instant · #6d4e3e · [crop](shots/shot_024_el_01.jpg)

**Motion #33 37.0–38.4s · 6 events**

- Ground #fcfcfc; other main colours #110f12 #392e2e #674c3e #b7bab9; drawn layer #0d0a0d #f8f7f7 #1d1819
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 0%–100%, y 50%–100% · #0b0a0b · text “AI models / take so much / KITH” · [crop](shots/shot_033_st_01.jpg)
- [crop L1](shots/shot_033_ly_01.jpg) [crop L2](shots/shot_033_ly_02.jpg) · Continuous layer: 24% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 37.06–37.73s · top left (x 0%–22%, y 14%–35%) · changes, moves leftward, ease-in-out · #fdfdfd · text “the strategy effectively: / 1. Target Audience: / sustainability)?” · [crop](shots/shot_033_el_01.jpg)
2. 37.06–37.73s · top (x 20%–80%, y 24%–34%) · disappears, moves rightward, linear · #f98886 · text “Generati / 3.Budget for Expansion: Do you have a set investment range for market entry? / 4. Timeline: Are you aiming for a launch within a specific timeframe?” · [crop](shots/shot_033_el_02.jpg)
3. 37.13–37.73s · top right (x 80%–100%, y 19%–35%) · changes, unfolds downward (draw-on / grow / wipe), ease-in-out · #fdfdfd · [crop](shots/shot_033_el_03.jpg)
4. 37.60–37.93s · top left (x 11%–38%, y 16%–17%) · appears, slides rightward, ease-in-out · #d0d0d0 · text “1. Target Audience: / youfocusing / broader luxury sneaker market?” · [crop](shots/shot_033_el_04.jpg)
5. 37.60–38.33s · bottom right (x 87%–100%, y 62%–85%) · changes, moves upward, ease-in-out · #452f25 · [crop](shots/shot_033_el_05.jpg)
6. 38.20–38.33s · top (x 40%–82%, y 25%–28%) · appears, slides rightward, instant · #dfdfdf · text “Generati” · [crop](shots/shot_033_el_06.jpg)

**Motion #38 44.1–45.1s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #44 52.1–53.6s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #45 53.6–54.9s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #50 62.1–63.1s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #51 63.1–64.8s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #59 76.0–77.5s · 0 events**

- No element motion measured (still picture or only slight changes)

### Film / TV source

- These shots are cut from existing films or series: find the same clips in the source and cut them; rights belong to the studio and commercial use needs a licence. Without the source, shoot them yourself with the same shot size, camera setup and lighting, or approximate them with AI

- 0.0–3.6s 5 shots
- 6.7–9.7s 2 shots
- 13.2–18.7s 6 shots
- 23.1–27.4s 3 shots
- 28.7–33.6s 2 shots
- 38.4–40.0s 2 shots
- 42.3–44.1s 1 shot
- 46.3–47.5s 1 shot
- 50.5–52.1s 1 shot
- 57.1–59.2s 1 shot
- 60.7–62.1s 1 shot
- 67.3–71.4s 4 shots
- 73.7–76.0s 1 shot
- 78.7–81.9s 3 shots
- 82.5–84.8s 2 shots
- 88.5–90.0s 1 shot

### Real material in the picture (the original files are needed)

55 shots, 77.33s (83%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **clip from a film / series** (whole frame): shots #1–#5, #10, #11, #16–#21, #25–#27, #29, #30, #34, #35, #37, #40, #43, #47, #49, #53–#56, #58, #61–#63, #65, #66, #68, 44.5s in all
- **live footage** (whole frame): shots #9, #13, #14, #23, #28, #31, #36, #41, #42, #46, #48, #52, #57, #60, #67, #70, 29.8s in all
- **screen recording** (part of the frame): shots #12, #32, #33, 3.0s in all
- **UI screenshot** (whole frame): shots #33, 1.4s in all

### Reference material to prepare for the remake

These shots were generated or filmed; the items below appear in them and should be prepared as reference images / props for the remake (they are not embedded real pixels):

- **UI reference recording**: shots #39, #64, #69, 3.3s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

**all 64 shots**

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #2 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #3 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #9 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #10 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #11 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #12 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #13 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #14 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #15 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #16 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #17 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #18 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #19 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #20 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #21 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #22 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #23 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #25 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #26 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #27 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #28 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #29 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #30 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #31 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #32 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #33 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #34 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #35 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #36 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #37 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #38 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #39 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #40 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #41 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #42 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #43 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #44 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #45 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #46 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #47 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #48 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #49 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #50 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #51 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #52 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #53 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #54 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #55 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #56 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #57 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #58 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #59 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #60 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #61 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #62 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #63 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #64 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #65 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #66 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #67 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #68 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #69 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #70 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change
