---
videomd: 1
part: remake
tokens: 3455
---

## Remake plan

### Step by step

This is a film commentary / film-clip montage. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Collect material**: the real material in the picture (clip from a film / series, live footage) needs the original files, listed under “What to prepare”
2. **Film clips**: the clips and lengths are under “Film / TV source” below; check that you have the right to use them
3. **Write the content**: write yours in the same 6 steps as the original (narrative line under “Content and structure”)
4. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 12 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
5. **Edit**: follow the order and lengths in the shot list; the original has 50 shots at 0.9s each; 20 transitions under “Edit”
6. **Subtitles and styled text**: timing and style under “Packaging layer”
7. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**3 3D render shots + 3 AI video shots → 4 generation units, 4 MiniMax H3 / H3 Max calls; live action 11 shots → 2 scenes, 2 camera setups; film / TV footage 33 shots → cut from the source**

### Generation units

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #15 | 11.3–12.5s | generate 4s, trim to 1.2s | reference images |
| G2 | #41 | 37.3–39.0s | generate 4s, trim to 1.7s | reference images |
| G3 | #43 | 39.5–40.5s | generate 4s, trim to 0.9s | reference images |
| G4 | #45–#47 | 41.5–43.9s | generate 4s, trim to 2.4s | reference images |

**Why it is split this way**

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the text label on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

**Frames to make first (6)**

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #15 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_015_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot015.png` |
| #41 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_041_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot041.png` |
| #43 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_043_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot043.png` |
| #45 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_045_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot045.png` |
| #46 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_046_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot046.png` |
| #47 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_047_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot047.png` |

- **#15 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top: dark smoky render of a chained armoured bust with glowing blue eye; bottom: Kallaway
- **#41 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Top: "ALEX LAB" channel logo on a blueprint wall; bottom: Kallaway
- **#43 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Top: purple-chrome helmet close-up; bottom: Kallaway
- **#45 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Top: dark glossy helmet, studio render look; bottom: Kallaway
- **#46 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Top: helmet with chains and rim light; bottom: Kallaway
- **#47 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top: finished suit hanging on chains, dark smoke; bottom: Kallaway

**G1 · shots #15 · 1.2s**

- reference images: source frames of shots #15 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background slightly soft.
[Shot 1] Top: dark smoky render of a chained armoured bust with glowing blue eye; bottom: Kallaway. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · shots #41 · 1.7s**

- reference images: source frames of shots #41 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background slightly soft.
[Shot 1] Top: "ALEX LAB" channel logo on a blueprint wall; bottom: Kallaway. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · shots #43 · 0.9s**

- reference images: source frames of shots #43 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background slightly soft.
[Shot 1] Top: purple-chrome helmet close-up; bottom: Kallaway. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · shots #45–#47 · 2.4s**

- reference images: source frames of shots #45, #46, #47 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background slightly soft.
[Shot 1] Top: dark glossy helmet, studio render look; bottom: Kallaway. (composition: <Picture 1>)
[Shot 2] At 00:01.001, the camera cuts to: Top: helmet with chains and rim light; bottom: Kallaway. (composition: <Picture 2>)
[Shot 3] At 00:01.710, the camera cuts to: Top: finished suit hanging on chains, dark smoke; bottom: Kallaway. (composition: <Picture 3>)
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

**S1**: shots #21, #22, #25, #28, #33, #37, #44, #48 (6.3s on screen); Alex garage workshop, tool walls, welding, blue light
- Lighting: soft key plus warm practical background
- Setup close-up · moving camera (gimbal / handheld pan) · push-in/static: shots #21, #22, #25, #28, #33, #37, #44, #48, 6.3s on screen, shoot about 22.3s

**S2**: shots #6, #11, #17 (2.96s on screen); Studio set, dark bookshelf, warm practicals
- Lighting: soft key plus warm practical background
- Setup close-up · moving camera (gimbal / handheld pan) · push-in: shots #6, #11, #17, 2.96s on screen, shoot about 9.0s

### Film / TV source

- These shots are cut from existing films or series: find the same clips in the source and cut them; rights belong to the studio and commercial use needs a licence. Without the source, shoot them yourself with the same shot size, camera setup and lighting, or approximate them with AI

- 0.0–3.8s 5 shots
- 4.4–8.3s 4 shots
- 8.9–11.3s 3 shots
- 12.5–13.7s 1 shot
- 15.4–18.1s 3 shots
- 19.6–22.4s 2 shots
- 23.0–25.1s 2 shots
- 26.0–30.8s 4 shots
- 31.6–34.5s 3 shots
- 35.3–37.3s 3 shots
- 39.0–39.5s 1 shot
- 44.7–46.5s 2 shots

### Real material in the picture (the original files are needed)

44 shots, 40.33s (87%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **clip from a film / series** (whole frame): shots #1–#5, #7–#10, #12–#14, #16, #18–#20, #23, #24, #26, #27, #29–#32, #34–#36, #38–#40, #42, #49, #50, 31.1s in all
- **live footage** (whole frame): shots #6, #11, #17, #21, #22, #25, #28, #33, #37, #44, #48, 9.3s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #6 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #11 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #17 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #21 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #22 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #25 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #28 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #33 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #37 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #44 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #48 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
