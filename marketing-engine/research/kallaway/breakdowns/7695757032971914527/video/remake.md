---
videomd: 1
part: remake
tokens: 9649
---

## Remake plan

### Step by step

This is a film commentary / film-clip montage. Do the steps in this order; the detail for each is in the matching subsection below. 28% of the time is a 3D / animation; its steps are included.

1. **Write the content**: write yours in the same 9 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (clip from a film / series, live footage) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway
3. **Generate**: 10 calls (22 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Live shots**: 7 shots to film yourself; camera and light under “Shoot” below
6. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
7. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 8 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
8. **Edit**: follow the order and lengths in the shot list; the original has 59 shots at 1.4s each; 14 transitions under “Edit”
9. **Subtitles and styled text**: timing and style under “Packaging layer”
10. **Music**: find a track at the same tempo and mood (source: to confirm, about 122 BPM, F major)
11. **Sound effects**: 10; place similar ones from a library at the times under “Sound”
12. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**15 3D render shots → 10 generation units, 10 MiniMax H3 / H3 Max calls; live action 7 shots → 1 scene, 3 camera setups; code render / screen capture 3 shots → 1 code project (2 parts); film / TV footage 34 shots → cut from the source**

### Generation units

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #6 | 3.6–4.2s | generate 4s, trim to 0.6s | reference images |
| G2 | #14, #16 | 9.8–10.9s, 12.1–13.9s | generate 4s, trim to 3.0s | reference images |
| G3 | #21 | 20.0–21.8s | generate 4s, trim to 1.8s | reference images |
| G4 | #24 | 23.9–24.6s | generate 4s, trim to 0.6s | reference images |
| G5 | #26 | 26.5–27.0s | generate 4s, trim to 0.5s | reference images |
| G6 | #34, #35 | 41.8–45.5s | 3.8s | reference images |
| G7 | #39 | 50.3–51.3s | generate 4s, trim to 1.0s | reference images |
| G8 | #43 | 55.1–56.3s | generate 4s, trim to 1.2s | reference images |
| G9 | #48, #49 | 59.8–63.3s | generate 4s, trim to 3.5s | reference images |
| G10 | #56–#58 | 73.5–79.9s | generate 7s, trim to 6.4s | reference images |

**Why it is split this way**

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the text label on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

**Frames to make first (15)**

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #6 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_006_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot006.png` |
| #14 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_014_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot014.png` |
| #16 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_016_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot016.png` |
| #21 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #14 (locks Kane Kallaway look and outfit); `shots/shot_021_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot021.png` |
| #24 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #14 (locks Kane Kallaway look and outfit); `shots/shot_024_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot024.png` |
| #26 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #14 (locks Kane Kallaway look and outfit); `shots/shot_026_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot026.png` |
| #34 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_034_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot034.png` |
| #35 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_035_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot035.png` |
| #39 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_039_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot039.png` |
| #43 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #14 (locks Kane Kallaway look and outfit); `shots/shot_043_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot043.png` |
| #48 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #14 (locks Kane Kallaway look and outfit); `shots/shot_048_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot048.png` |
| #49 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #14 (locks Kane Kallaway look and outfit); `shots/shot_049_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot049.png` |
| #56 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #14 (locks Kane Kallaway look and outfit); `shots/shot_056_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot056.png` |
| #57 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #14 (locks Kane Kallaway look and outfit); `shots/shot_057_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot057.png` |
| #58 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #14 (locks Kane Kallaway look and outfit); `shots/shot_058_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot058.png` |

- **#6 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium shot, subject in the upper left of the frame, camera push-in. Full-screen b-roll: Full-screen black satellite render with solar panels, face circle top-left
- **#14 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen, b-roll top half: Full-screen planet and orbit ring render, face circle; Kallaway talking to camera in the bottom half
- **#16 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium shot, subject in the upper left of the frame, camera push-in. Full-screen b-roll: Satellite over Earth limb render, face circle
- **#21 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #14's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen, b-roll top half: Satellite cutaway render showing the AI chips; Kallaway talking to camera in the bottom half
- **#24 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #14's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Split screen, b-roll top half: Satellite in orbit render, top half; Kallaway talking to camera in the bottom half
- **#26 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #14's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen, b-roll top half: Black device render in blue light, top half; Kallaway talking to camera in the bottom half
- **#34 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium shot, subject in the upper left of the frame, camera pull-out. Full-screen b-roll: Satellite beaming a light cone to Earth, face circle
- **#35 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the upper middle of the frame, camera pull-out. Full-screen b-roll: Earth seen through a telescope-lens ring, face circle
- **#39 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium shot, subject in the upper left of the frame, camera pull-out. Full-screen b-roll: Earth at night, glowing city lights, face circle
- **#43 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #14's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Split screen, b-roll top half: Satellite render in black space, face circle; Kallaway talking to camera in the bottom half
- **#48 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #14's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen, b-roll top half: Camera-lens ring render; Kallaway talking to camera in the bottom half
- **#49 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #14's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen, b-roll top half: Black satellite render; Kallaway talking to camera in the bottom half
- **#56 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #14's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Split screen, b-roll top half: Earth wireframe globe render; Kallaway talking to camera in the bottom half
- **#57 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #14's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen, b-roll top half: Earth globe render; Kallaway talking to camera in the bottom half
- **#58 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #14's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen, b-roll top half: Small Earth globe render; Kallaway talking to camera in the bottom half

**G1 · shots #6 · 0.6s**

- reference images: source frames of shots #6 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-screen b-roll: Full-screen black satellite render with solar panels, face circle top-left (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · shots #14, #16 · 3.0s**

- reference images: source frames of shots #14, #16 (subtitles erased)

- these shots are separated by inserts in the cut: generate them together and put the inserts back in the edit
- Acting #14: excited (medium) (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen, b-roll top half: Full-screen planet and orbit ring render, face circle; Kallaway talking to camera in the bottom half (composition: <Picture 1>)
[Shot 2] At 00:01.126, the camera cuts to: Full-screen b-roll: Satellite over Earth limb render, face circle (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · shots #21 · 1.8s**

- reference images: source frames of shots #21 (subtitles erased)
- Acting #21: excited (medium) (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen, b-roll top half: Satellite cutaway render showing the AI chips; Kallaway talking to camera in the bottom half (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · shots #24 · 0.6s**

- reference images: source frames of shots #24 (subtitles erased)
- Acting #24: excited (medium) (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen, b-roll top half: Satellite in orbit render, top half; Kallaway talking to camera in the bottom half (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G5 · shots #26 · 0.5s**

- reference images: source frames of shots #26 (subtitles erased)
- Acting #26: excited (medium) (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen, b-roll top half: Black device render in blue light, top half; Kallaway talking to camera in the bottom half (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G6 · shots #34, #35 · 3.8s**

- reference images: source frames of shots #34, #35 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-screen b-roll: Satellite beaming a light cone to Earth, face circle (composition: <Picture 1>)
[Shot 2] At 00:02.711, the camera cuts to: Full-screen b-roll: Earth seen through a telescope-lens ring, face circle (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G7 · shots #39 · 1.0s**

- reference images: source frames of shots #39 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-screen b-roll: Earth at night, glowing city lights, face circle (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G8 · shots #43 · 1.2s**

- reference images: source frames of shots #43 (subtitles erased)
- Acting #43: excited (medium) (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen, b-roll top half: Satellite render in black space, face circle; Kallaway talking to camera in the bottom half (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G9 · shots #48, #49 · 3.5s**

- reference images: source frames of shots #48, #49 (subtitles erased)
- Acting #48: excited (medium) (expression in the first frame, see “Acting and emotion”)
- Acting #49: excited (medium) (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen, b-roll top half: Camera-lens ring render; Kallaway talking to camera in the bottom half (composition: <Picture 1>)
[Shot 2] At 00:01.376, the camera cuts to: Split screen, b-roll top half: Black satellite render; Kallaway talking to camera in the bottom half (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G10 · shots #56–#58 · 6.4s**

- reference images: source frames of shots #56, #57, #58 (subtitles erased)
- Acting #56: excited (medium) (expression in the first frame, see “Acting and emotion”)
- Acting #57: excited (medium) (expression in the first frame, see “Acting and emotion”)
- Acting #58: excited (medium) (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen, b-roll top half: Earth wireframe globe render; Kallaway talking to camera in the bottom half (composition: <Picture 1>)
[Shot 2] At 00:02.377, the camera cuts to: Split screen, b-roll top half: Earth globe render; Kallaway talking to camera in the bottom half (composition: <Picture 2>)
[Shot 3] At 00:03.587, the camera cuts to: Split screen, b-roll top half: Small Earth globe render; Kallaway talking to camera in the bottom half (composition: <Picture 3>)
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

**S1**: shots #10, #20, #25, #29, #33, #50, #59 (11.6s on screen); home studio, dark, window blind, lamp
- Lighting: night / low-light ambient, no dedicated fill, key light frame left, warm (about 3000–4000K)
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in/static: shots #10, #20, #29, #59, 3.92s on screen, shoot about 11.9s
- Setup close-up · fixed camera (tripod / mount / on the desk) · static: shots #25, #33, 3.46s on screen, shoot about 7.5s
- Setup close-up · handheld · pull-out: shots #50, 4.21s on screen, shoot about 6.2s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #15 (10.9–12.1s)
- Part 2: shots #30, #31 (33.3–36.2s)

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- UI / document: HTML / CSS cards and layout matched to the frame (radius, shadow, type sizes), elements enter with spring(); a real UI can be screen-recorded
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #15 | 10.9–12.1s | UI / document | Full-screen b-roll: Pelican 4 satellite render on black with big bold "Pelican 4" title card | pull out 32%/s, picture drifts down, rotates | ground #000002 · #1b1a20 #ececec #61585b #3a3542 · drawn #efedeb #8d7568 #b8b2ab #433a4c | Pelican 4 |
| #30 | 33.3–34.0s | vector shapes | Split screen, b-roll top half: Satellite map with yellow change-detection boxes and face circle; Kallaway talking to camera in the bottom half | picture drifts right | white | 02 / collect |
| #31 | 34.0–36.2s | data chart | Split screen, b-roll top half: Ship detection graphic: yellow box and OIL TANKER data label on teal sea; Kallaway talking to camera in the bottom half | static frame, elements move inside it | ground #1c5564 · #0e0c0f #272426 #797b79 #5d4a3c · drawn #0e0c0c #88827a #b88945 | OIL TANKER / 30.390 / 30.390913, 32.31 |

**Picture scenes** (a new scene whenever what is drawn moves or changes shape as a whole inside a shot. `frames/` holds first / middle / last full-size frames per scene, `scene_XX_layer.png` the drawn layer of the middle frame (background and text removed, alpha by how strongly it stands out), `frames/points/scene_XX.json` samples of that layer, one `x y r g b a` per row with x, y in 0–1. Place particles, trace lines or redraw shapes from these instead of guessing from a description. `track` in `frames/scenes.json` follows the layer's centre and spread over time)

| Scene | Shot | Time | Ground | Background glow | Drawn colours | Pieces | Area (x0 y0 x1 y1) | Motion |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #15 | 10.9–12.1s | #000000 | #807d7d, centre (0.45, 0.47), radius 0.16 | #e1dfda #957d72 #453b4a | 183 | 0.08 0.08 0.90 0.60 | zoom out 28%/s, turns anticlockwise 3.7°/s, pans (-2.1%, +0.5%)/s, points wander |

When built, score it with `rea-video compare original remake --scenes frames/scenes.json -o dir` (each side's drawn layer is taken against its own ground, so a new ground colour still compares) and fix the lowest-scoring scenes first, from `compare_worst.jpg`.

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #15 10.9–12.1s · 2 events**

- Ground #000002; other main colours #1b1a20 #ececec #61585b #3a3542; drawn layer #efedeb #8d7568 #b8b2ab #433a4c
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 17%–29%, y 4%–10% · #26231a · [crop](shots/shot_015_st_01.jpg)
- S2. never moves: shape / text block · x 6%–13%, y 6%–19% · #89858a · [crop](shots/shot_015_st_02.jpg)
- S3. never moves: shape / text block · x 36%–41%, y 6%–10% · #273248 · [crop](shots/shot_015_st_03.jpg)
- S4. never moves: shape / text block · x 36%–41%, y 11%–16% · #451f1a · [crop](shots/shot_015_st_04.jpg)
- [crop L1](shots/shot_015_ly_01.jpg) [crop L2](shots/shot_015_ly_02.jpg) · Continuous layer: 8% of the frame moves through the whole shot (x 13%–93%, y 10%–72%), e.g. drifting gradients, particle flow, breathing glow
1. 10.99–11.86s · middle (x 11%–100%, y 31%–79%) · changes, moves leftward, ease-in-out · #010104 · text “Pelican 4 / satellites / can do” · [crop](shots/shot_015_el_01.jpg)
2. 11.46–11.86s · middle left (x 0%–4%, y 57%–64%) · appears, scales up, linear · #7d7d7d · [crop](shots/shot_015_el_02.jpg)

**Motion #30 33.3–34.0s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #31 34.0–36.2s · 6 events**

- Ground #1c5564; other main colours #0e0c0f #272426 #797b79 #5d4a3c; drawn layer #0e0c0c #88827a #b88945
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 49%–53%, y 25%–26% · #5d6671 · [crop](shots/shot_031_st_01.jpg)
- S2. never moves: shape / text block · x 0%–100%, y 50%–100% · #0c0a0a · text “real time data / on military positioning / or even” · [crop](shots/shot_031_st_02.jpg)
- S3. never moves: shape / text block · x 91%–93%, y 81%–84% · #0c090b · [crop](shots/shot_031_st_03.jpg)
- S4. never moves: shape / text block · x 91%–100%, y 85%–86% · #131116 · [crop](shots/shot_031_st_04.jpg)
- S5. never moves: shape / text block · x 93%–98%, y 91%–95% · #110c0b · [crop](shots/shot_031_st_05.jpg)
- S6. never moves: shape / text block · x 76%–87%, y 95%–100% · #0b090a · [crop](shots/shot_031_st_06.jpg)
- [crop L1](shots/shot_031_ly_01.jpg) [crop L2](shots/shot_031_ly_02.jpg) · Continuous layer: 13% of the frame moves through the whole shot (x 20%–100%, y 14%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 34.02–35.82s · top (x 22%–100%, y 4%–48%) · changes, moves rightward, ease-out · #235765 · text “OIL TANKER / 30.390 / 30.390913, 32.31” · [crop](shots/shot_031_el_01.jpg)
2. 34.02–35.82s · middle right (x 73%–100%, y 56%–77%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #2e251a · [crop](shots/shot_031_el_02.jpg)
3. 34.15–34.68s · top (x 31%–67%, y 8%–26%) · changes, moves leftward, linear · #546561 · [crop](shots/shot_031_el_03.jpg)
4. 34.22–34.68s · middle (x 31%–71%, y 31%–42%) · changes, moves rightward, linear · #5d6d57 · [crop](shots/shot_031_el_04.jpg)
5. 35.28–36.15s · bottom right (x 80%–100%, y 80%–100%) · changes, moves downward, ease-in · #282120 · [crop](shots/shot_031_el_05.jpg)
6. 35.62–35.88s · bottom right (x 62%–89%, y 86%–100%) · changes, moves leftward, ease-in · #27232c · [crop](shots/shot_031_el_06.jpg)

### Film / TV source

- These shots are cut from existing films or series: find the same clips in the source and cut them; rights belong to the studio and commercial use needs a licence. Without the source, shoot them yourself with the same shot size, camera setup and lighting, or approximate them with AI

- 0.0–3.6s 5 shots
- 4.2–7.4s 3 shots
- 8.3–9.8s 3 shots
- 13.9–18.8s 3 shots
- 21.8–23.9s 2 shots
- 27.0–32.4s 2 shots
- 36.2–40.2s 1 shot
- 45.5–50.3s 3 shots
- 51.3–55.1s 3 shots
- 56.3–59.8s 4 shots
- 67.5–73.5s 5 shots

### Real material in the picture (the original files are needed)

41 shots, 54.39s (67%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **clip from a film / series** (whole frame): shots #1–#5, #7–#9, #11–#13, #17–#19, #22, #23, #27, #28, #32, #36–#38, #40–#42, #44–#47, #51–#55, 42.8s in all
- **live footage** (whole frame): shots #10, #20, #25, #29, #33, #50, #59, 11.6s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

**all 46 shots**

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #2 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #3 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #4 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #5 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #10 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #11 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #12 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #13 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #14 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #17 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #18 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #19 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #20 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #21 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #22 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #23 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #24 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #25 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #26 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #27 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #28 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #29 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #30 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #31 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #32 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #33 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #41 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #42 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #43 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #44 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #45 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #46 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #47 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #48 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #49 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #50 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |
| #51 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #52 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #53 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #54 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #55 | Kallaway (bottom half) | excited (medium) | — | — | — | actor plays it |
| #56 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #57 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #58 | Kallaway (bottom half) | excited (medium) | — | — | — | expression in the first frame |
| #59 | Kallaway | excited (medium) | eyes wide at times, eyebrows raised, smiling while speaking, looks into lens | hand gestures with both hands, small head nods, leans slightly | fast, energetic, near-constant pace, no pauses | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change
