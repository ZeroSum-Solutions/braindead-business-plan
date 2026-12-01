---
videomd: 1
part: remake
tokens: 9007
---

## Remake plan

### Step by step

This is a talking head. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 6 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (UI screenshot, screen recording) needs the original files, listed under “What to prepare”
3. **Shoot**: 4 scenes, shoot each scene in one go; phone held vertical, mostly medium close-up; light: soft frontal light (flat light) — a large source from the camera side, almost no shadow on the subject: facing a window, a ring light, or a big softbox behind the camera, 18-inch ring light or a diffused LED panel just behind and above the phone; grade: natural (close to the original colours) (setups under “Shoot”)
4. **Generate**: 8 calls (14 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
5. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
6. **Voice**: the original is human recording; record it yourself or use TTS; 10 lines with their pace in the script table under “Sound”
7. **Edit**: follow the order and lengths in the shot list; the original has 48 shots at 1.4s each; 6 transitions under “Edit”
8. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
9. **Music**: find a track at the same tempo and mood (source: to confirm, about 157 BPM, C major)
10. **Sound effects**: 2; place similar ones from a library at the times under “Sound”
11. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**10 3D render shots + 2 AI video shots → 8 generation units, 8 MiniMax H3 / H3 Max calls; live action 30 shots → 4 scenes, 10 camera setups; code render / screen capture 6 shots → 1 code project (5 parts)**

### Generation units

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #2 | 2.3–3.1s | generate 4s, trim to 0.8s | reference images |
| G2 | #4 | 3.9–4.8s | generate 4s, trim to 0.9s | reference images |
| G3 | #8 | 9.5–10.4s | generate 4s, trim to 0.9s | reference images |
| G4 | #14 | 16.7–17.8s | generate 4s, trim to 1.1s | reference images |
| G5 | #29 | 37.5–39.8s | generate 4s, trim to 2.4s | reference images |
| G6 | #35, #37, #38 | 46.9–48.2s, 48.8–50.3s | generate 4s, trim to 2.8s | reference images |
| G7 | #41, #42 | 55.0–57.6s | generate 4s, trim to 2.5s | reference images |
| G8 | #46, #48 | 61.8–62.1s, 62.8–64.8s | generate 4s, trim to 2.3s | reference images |

**Why it is split this way**

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; the voice was recorded by a person: record it separately and mix it in rather than having the video model speak, so copy and timing stay editable
- Packaging: the text label, subtitle, styled text on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

**Frames to make first (12)**

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #2 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_002_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot002.png` |
| #4 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_004_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot004.png` |
| #8 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_008_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot008.png` |
| #14 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_014_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot014.png` |
| #29 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_029_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot029.png` |
| #35 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_035_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot035.png` |
| #37 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_037_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot037.png` |
| #38 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_038_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot038.png` |
| #41 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_041_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot041.png` |
| #42 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_042_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot042.png` |
| #46 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_046_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot046.png` |
| #48 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_048_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot048.png` |

- **#2 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: glossy 3D mascot or product render: white cat mascot with glasses that turn into sunglasses (Agentforce cast)
- **#4 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: glossy 3D mascot or product render: Agentforce character line-up (robots, a dog, a cat) with "Agentforce" logo animating in
- **#8 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: glossy blue "Activate Agent" button graphic with cursor
- **#14 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: glossy 3D mascot or product render: Salesforce cloud logo with blue robot mascot waving
- **#29 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. close-up, subject in the upper middle of the frame. Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: video call grid with two women (Zoom-style stock)
- **#35 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: purple neon mountains with an Agentforce wordmark and timer 05:56
- **#37 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: bar chart of calls by category (analytics dashboard)
- **#38 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: blue histogram chart (analytics dashboard)
- **#41 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: bridge skyline with a CG drone robot flying
- **#42 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: robot finger touching a glowing circuit
- **#46 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: robot hand fist-bumping a human hand
- **#48 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject centred in frame, camera pull-out. Full-screen skyline at sunset with the blue Agentforce wordmark animating in (brand end card)

**G1 · shots #2 · 0.8s**

- reference images: source frames of shots #2 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background slightly soft.
[Shot 1] Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: glossy 3D mascot or product render: white cat mascot with glasses that turn into sunglasses (Agentforce cast) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · shots #4 · 0.9s**

- reference images: source frames of shots #4 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background slightly soft.
[Shot 1] Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: glossy 3D mascot or product render: Agentforce character line-up (robots, a dog, a cat) with "Agentforce" logo animating in (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · shots #8 · 0.9s**

- reference images: source frames of shots #8 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background slightly soft.
[Shot 1] Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: glossy blue "Activate Agent" button graphic with cursor. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · shots #14 · 1.1s**

- reference images: source frames of shots #14 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background slightly soft.
[Shot 1] Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: glossy 3D mascot or product render: Salesforce cloud logo with blue robot mascot waving (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G5 · shots #29 · 2.4s**

- reference images: source frames of shots #29 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background slightly soft.
[Shot 1] Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: video call grid with two women (Zoom-style stock) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G6 · shots #35, #37, #38 · 2.8s**

- reference images: source frames of shots #35, #37, #38 (subtitles erased)

- these shots are separated by inserts in the cut: generate them together and put the inserts back in the edit

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background slightly soft.
[Shot 1] Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: purple neon mountains with an Agentforce wordmark and timer 05:56. (composition: <Picture 1>)
[Shot 2] At 00:01.251, the camera cuts to: Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: bar chart of calls by category (analytics dashboard) (composition: <Picture 2>)
[Shot 3] At 00:01.960, the camera cuts to: Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: blue histogram chart (analytics dashboard) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G7 · shots #41, #42 · 2.5s**

- reference images: source frames of shots #41, #42 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background slightly soft.
[Shot 1] Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: bridge skyline with a CG drone robot flying. (composition: <Picture 1>)
[Shot 2] At 00:01.668, the camera cuts to: Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: robot finger touching a glowing circuit. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G8 · shots #46, #48 · 2.3s**

- reference images: source frames of shots #46, #48 (subtitles erased)

- these shots are separated by inserts in the cut: generate them together and put the inserts back in the edit

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background slightly soft.
[Shot 1] Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: robot hand fist-bumping a human hand. (composition: <Picture 1>)
[Shot 2] At 00:00.292, the camera cuts to: Full-screen skyline at sunset with the blue Agentforce wordmark animating in (brand end card). (composition: <Picture 2>)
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

**S1**: shots #1, #7, #9, #11, #12, #15 (9.01s on screen); Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: Salesforce event footage on an indoor football field: hosts and a guest at a table on a turf field with a circular inset of Kallaway and a red arrow "THIS", then "FUTURE BUSINESS" text
- Lighting: soft frontal light (flat light), key light frontal, warm (about 3000–4000K)
- Setup medium shot · moving camera (gimbal / handheld pan) · pull-out/push-in: shots #1, #9, #11, #12, 6.01s on screen, shoot about 14.0s
- Setup medium close-up · fixed camera (tripod / mount / on the desk) · static: shots #7, 1.08s on screen, shoot about 3.1s
- Setup medium close-up · moving camera (gimbal / handheld pan) · pull-out: shots #15, 1.92s on screen, shoot about 3.9s

**S2**: shots #3, #5, #6, #16–#21, #24, #26, #28, #30–#34, #39, #40, #43, #45 (30.7s on screen); Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: stock-style footage: close-up LED screen of code text "Opportunity... accountIds.add"
- Lighting: night / low-light ambient, no dedicated fill, key light frame left, three-quarter front, warm (about 3000–4000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in/static: shots #3, #6, #18, #19, #24, #28, #32–#34, #39, 12.55s on screen, shoot about 32.6s
- Setup medium close-up · fixed camera (tripod / mount / on the desk) · static: shots #16, #26, #30, #43, 5.26s on screen, shoot about 13.3s
- Setup close-up · fixed camera (tripod / mount / on the desk) · static: shots #5, #40, #45, 5.8s on screen, shoot about 11.8s
- Setup close-up · moving camera (gimbal / handheld pan) · pull-out/push-in/static: shots #17, #20, #21, 5.84s on screen, shoot about 11.8s
- Setup extreme close-up · moving camera (gimbal / handheld pan) · pull-out: shots #31, 1.25s on screen, shoot about 3.3s

**S3**: shots #10, #44 (3.54s on screen); Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: Salesforce event footage on an indoor football field: top-down drone shot of people at tables on a turf field
- Lighting: soft frontal light (flat light), key light frontal, warm (about 3000–4000K)
- Setup medium shot · moving camera (gimbal / handheld pan) · pull-out/push-in: shots #10, #44, 3.54s on screen, shoot about 7.5s

**S4**: shots #13 (1.29s on screen); Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: Salesforce event footage on an indoor football field: blurred close-up of a man looking down
- Lighting: three-quarter key + fill (standard set-up), key light frame right, three-quarter front, warm (about 3000–4000K)
- Setup extreme close-up · moving camera (gimbal / handheld pan) · pan / track: shots #13, 1.29s on screen, shoot about 3.3s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #22, #23 (28.5–31.2s); #22 use real screen recordings
- Part 2: shots #25 (32.1–33.4s); #25 use real screen recordings
- Part 3: shots #27 (34.5–35.7s); #27 use real screen recordings
- Part 4: shots #36 (48.2–48.8s)
- Part 5: shots #47 (62.1–62.8s)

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
| #22 | 28.5–30.4s | UI / document | Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: Salesforce Agent Builder "Start with a Skill / Create from Scratch" screen | pull out 2%/s, picture drifts right | ground #f9fcfd · #181619 #2a2523 #8e7562 #594a44 · drawn #fcfcfc #b98554 #817f80 #8f6144 | Select Type / Start with a Skill / Create from Scra / Select Typee / Create from Scrat / What is the agent's role? |
| #23 | 30.4–31.2s | vector shapes | Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: blue circular robot head icon with a mouse cursor on white. | push in 2%/s, picture drifts up | white, blue | — |
| #25 | 32.1–33.4s | UI / document | Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: Agent instructions document with pre-qualification matching text | static | ground #262629 · #f8f9fb #171519 #7a736f #e0e4e5 · drawn #f9f9f9 #b37d53 #7e604e #8d8a8a | ew Agent / Pre-qualification Matching / Ad / Agentforce generated a topic label, description, and instructions based on the actions. Review and modify / as needed. Learn More in Salesforce Help. / Select the actions you want to include in your topic. You can make any modifications after saving the topic. |
| #27 | 34.5–35.7s | data chart | Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half: spreadsheet of candidate resumes and roles | picture drifts up | white | -le / Data / lools / Extensions / Help / 100% |
| #36 | 48.2–48.8s | data chart | Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half graphic: white node network diagram with a central chip | picture drifts left | white | Proactive. / ngagement / Individual / Campa / Unified Indv / Contact Point |
| #47 | 62.1–62.8s | vector shapes | Split screen: top half b-roll, bottom half Kallaway on camera in a dark hoodie and cap in a dark studio with caption words in gold/yellow. Top half graphic: cyan particle hologram of a hand and rings | static frame, elements move inside it | cyan, white, orange | supercharge yours.. |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #22 28.5–30.4s · 6 events**

- Ground #f9fcfd; other main colours #181619 #2a2523 #8e7562 #594a44; drawn layer #fcfcfc #b98554 #817f80 #8f6144
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: horizontal line · x 7%–100%, y 0%–1% · #002c5f · [crop](shots/shot_022_st_01.jpg)
- S2. never moves: shape / text block · x 0%–100%, y 4%–18% · #fdfdfd · text “Select Type / Start with a Skill / Create from Scra” · [crop](shots/shot_022_st_02.jpg)
- S3. never moves: shape / text block · x 82%–91%, y 14%–15% · #fdfdfd · text “Create from Scra / Create from Scrat / Create from Scrato” · [crop](shots/shot_022_st_03.jpg)
- S4. never moves: horizontal line · x 0%–100%, y 19%–21% · #fdfdfd · text “What is the agent's role?” · [crop](shots/shot_022_st_04.jpg)
- S5. never moves: shape / text block · x 0%–100%, y 22%–31% · #fdfdfd · text “What is the agent's role? / You are a| / Global company policies and guardrails specified by your administrator are automatically applied to this agent.” · [crop](shots/shot_022_st_05.jpg)
- S6. never moves: shape / text block · x 0%–100%, y 32%–87% · #fcfcfc · text “Global company policies and guardrails specified by your administrator are automatically applied to this agent. / So we're building / a recruiter agent” · [crop](shots/shot_022_st_06.jpg)
- S7. never moves: shape / text block · x 42%–58%, y 55%–60% · #181313 · text “a recruiter agent” · [crop](shots/shot_022_st_07.jpg)
- S8. never moves: shape / text block · x 0%–71%, y 76%–100% · #201b18 · [crop](shots/shot_022_st_08.jpg)
- [crop L1](shots/shot_022_ly_01.jpg) [crop L2](shots/shot_022_ly_02.jpg) · Continuous layer: 26% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 28.55–29.49s · bottom right (x 62%–91%, y 80%–98%) · changes, moves rightward, ease-out · #1b1819 · [crop](shots/shot_022_el_01.jpg)
2. 28.55–28.62s · bottom (x 53%–73%, y 96%–100%) · disappears, instant · #966d4f · [crop](shots/shot_022_el_02.jpg)
3. 28.69–28.89s · top right (x 73%–100%, y 11%–12%) · disappears, linear · #9dc9e0 · [crop](shots/shot_022_el_03.jpg)
4. 29.49–30.35s · top left (x 2%–62%, y 22%–28%) · changes, scales up, ease-in-out · #bcbcbc · text “What is the agent's role? / You are a| / You are a recruiter.Talk to|” · [crop](shots/shot_022_el_04.jpg)
5. 29.55–30.35s · top (x 0%–100%, y 2%–4%) · appears, linear · #022e61 · text “Agent / w Agent / ew Agent” · [crop](shots/shot_022_el_05.jpg)
6. 30.02–30.35s · bottom right (x 82%–100%, y 62%–80%) · changes, moves upward, ease-in-out · #7b5b4a · [crop](shots/shot_022_el_06.jpg)

**Motion #23 30.4–31.2s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #25 32.1–33.4s · 4 events**

- Ground #262629; other main colours #f8f9fb #171519 #7a736f #e0e4e5; drawn layer #f9f9f9 #b37d53 #7e604e #8d8a8a
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 0%–8%, y 1%–2% · #3c4658 · text “ew Agent” · [crop](shots/shot_025_st_01.jpg)
- S2. never moves: shape / text block · x 9%–11%, y 35%–38% · #fdfdfd · [crop](shots/shot_025_st_02.jpg)
- S3. never moves: shape / text block · x 64%–71%, y 62%–68% · #83856d · [crop](shots/shot_025_st_03.jpg)
- S4. never moves: shape / text block · x 62%–67%, y 71%–76% · #0c0a0f · [crop](shots/shot_025_st_04.jpg)
- S5. never moves: shape / text block · x 0%–78%, y 76%–100% · #1f1a19 · [crop](shots/shot_025_st_05.jpg)
- S6. never moves: shape / text block · x 58%–67%, y 78%–81% · #191518 · [crop](shots/shot_025_st_06.jpg)
- S7. never moves: shape / text block · x 80%–87%, y 91%–97% · #191418 · [crop](shots/shot_025_st_07.jpg)
- S8. never moves: shape / text block · x 96%–100%, y 95%–99% · #19171b · [crop](shots/shot_025_st_08.jpg)
- [crop L1](shots/shot_025_ly_01.jpg) [crop L2](shots/shot_025_ly_02.jpg) · Continuous layer: 17% of the frame moves through the whole shot (x 7%–100%, y 51%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 32.18–32.25s · middle (x 7%–96%, y 32%–48%) · changes, instant · #d0d0d0 · text “Instructions / and help them find the best fit of the available job postings. /  If the candidate wants to apply then submit the candidate to the job posting.” · [crop](shots/shot_025_el_01.jpg)
2. 32.18–32.85s · middle right (x 58%–100%, y 56%–77%) · changes, moves downward, ease-out · #3a3331 · [crop](shots/shot_025_el_02.jpg)
3. 32.25–33.18s · bottom right (x 80%–100%, y 98%–100%) · disappears, moves rightward, ease-out · #672e26 · [crop](shots/shot_025_el_03.jpg)
4. 33.12–33.32s · bottom right (x 64%–100%, y 80%–95%) · appears, slides downward, ease-in · #716252 · [crop](shots/shot_025_el_04.jpg)

**Motion #27 34.5–35.7s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #36 48.2–48.8s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #47 62.1–62.8s · 0 events**

- No element motion measured (still picture or only slight changes)

### Real material in the picture (the original files are needed)

36 shots, 51.05s (79%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **live footage** (whole frame): shots #1, #3, #5–#7, #9–#13, #15–#21, #24, #26, #28, #30–#34, #39, #40, #43–#45, 44.5s in all
- **UI screenshot** (whole frame): shots #22, #25, #27, 4.4s in all
- **screen recording** (part of the frame): shots #22, #25, #27, #37, #38, 5.9s in all
- **screen recording** (part of the frame x0% y0% w100% h50%): shots #27, 1.2s in all
- **UI screenshot** (part of the frame x0% y0% w100% h54%): shots #36, 0.6s in all

### Reference material to prepare for the remake

These shots were generated or filmed; the items below appear in them and should be prepared as reference images / props for the remake (they are not embedded real pixels):

- **UI reference recording**: shots #29, 2.4s in all
- **logo / brand reference**: shots #48, 2.0s in all
