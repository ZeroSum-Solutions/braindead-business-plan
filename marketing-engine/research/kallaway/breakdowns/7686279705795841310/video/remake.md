---
videomd: 1
part: remake
tokens: 15810
---

## Remake plan

### Step by step

This is a 3D / animation. Do the steps in this order; the detail for each is in the matching subsection below. 30% of the time is a screen tutorial / software demo; its steps are included.

1. **Write the content**: write yours in the same 7 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage, clip from a film / series, UI screenshot, screen recording) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway
3. **Generate**: 10 calls (26 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Live shots**: 14 shots to film yourself; camera and light under “Shoot” below
6. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
7. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 9 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
8. **Edit**: follow the order and lengths in the shot list; the original has 63 shots at 1.3s each; 14 transitions under “Edit”
9. **Subtitles and styled text**: timing and style under “Packaging layer”
10. **Music**: find a track at the same tempo and mood (source: to confirm, about 106 BPM, F major)
11. **Sound effects**: 13; place similar ones from a library at the times under “Sound”
12. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**15 3D render shots + 2 AI video shots → 10 generation units, 10 MiniMax H3 / H3 Max calls; live action 14 shots → 1 scene, 4 camera setups; code render / screen capture 30 shots → 1 code project (11 parts); film / TV footage 2 shots → cut from the source**

### Generation units

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #1 | 0.0–1.6s | generate 4s, trim to 1.6s | reference images |
| G2 | #3 | 2.5–3.2s | generate 4s, trim to 0.7s | reference images |
| G3 | #22, #24 | 21.2–21.6s, 21.7–22.5s | generate 4s, trim to 1.2s | reference images |
| G4 | #29 | 28.7–32.1s | generate 4s, trim to 3.4s | reference images |
| G5 | #40, #41 | 45.4–48.9s | 3.5s | reference images |
| G6 | #44–#47 | 50.4–56.0s | 5.6s | reference images |
| G7 | #48 | 56.0–56.8s | generate 4s, trim to 0.8s | reference images |
| G8 | #50, #51 | 58.1–62.2s | generate 5s, trim to 4.0s | reference images |
| G9 | #54, #55 | 65.0–67.1s | generate 4s, trim to 2.1s | reference images |
| G10 | #59 | 72.8–75.8s | generate 4s, trim to 3.0s | reference images |

**Why it is split this way**

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the text label on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

**Frames to make first (17)**

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #1 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_001_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot001.png` |
| #3 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_003_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot003.png` |
| #22 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_022_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot022.png` |
| #24 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_024_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot024.png` |
| #29 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_029_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot029.png` |
| #40 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_040_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot040.png` |
| #41 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_041_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot041.png` |
| #44 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_044_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot044.png` |
| #45 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_045_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot045.png` |
| #46 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_046_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot046.png` |
| #47 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_047_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot047.png` |
| #48 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_048_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot048.png` |
| #50 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_050_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot050.png` |
| #51 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_051_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot051.png` |
| #54 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_054_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot054.png` |
| #55 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_055_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot055.png` |
| #59 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_059_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot059.png` |

- **#1 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: screen recording of a ChatGPT/Codex prompt box typing "take the sequence C1082-001, on pro project file, and trim" over a blue-red gradient; red headline bar. Bottom half: Kane on camera, hands moving, small white word caption "ChatGPT"
- **#3 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top half: dark shot of a silhouetted head with a yellow ball hanging on a drawn line, slow drift (looks like an AI or CG clip); headline bar fading out. Bottom: Kane
- **#22 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium shot, subject in the lower middle of the frame, camera pull-out. Top half: AI-generated cinematic clips (purple lightning storm; man in suit sitting before ruins) shown as the agent's B-roll. Bottom: Kane
- **#24 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: AI-generated cinematic clips (purple lightning storm; man in suit sitting before ruins) shown as the agent's B-roll. Bottom: Kane
- **#29 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Top half: dark screenshot of a Codex/ChatGPT text output or the "What should we build?" start screen; credit tag @ForwardEditor. Bottom: Kane
- **#40 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: top-down 3D city animation with a cursor ("3D animations"). Bottom: Kane
- **#41 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top half: pink sports car with neon green outline in a rounded card ("motion graphics"). Bottom: Kane
- **#44 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read
- **#45 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read
- **#46 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read
- **#47 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read
- **#48 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read
- **#50 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top half: photoreal house exterior and interior renders in a collage (automated video of architecture), credit tag. Bottom: Kane
- **#51 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top half: photoreal house exterior and interior renders in a collage (automated video of architecture), credit tag. Bottom: Kane
- **#54 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: game-engine character scenes (gold mage with staff; purple robot) with credit tag @jumperz. Bottom: Kane
- **#55 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: game-engine character scenes (gold mage with staff; purple robot) with credit tag @jumperz. Bottom: Kane
- **#59 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: 3D claw-machine animation with coloured balls. Bottom: Kane. Caption "into the"

**G1 · shots #1 · 1.6s**

- reference images: source frames of shots #1 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: screen recording of a ChatGPT/Codex prompt box typing "take the sequence C1082-001, on pro project file, and trim" over a blue-red gradient; red headline bar. Bottom half: Kane on camera, hands moving, small white word caption "ChatGPT". (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · shots #3 · 0.7s**

- reference images: source frames of shots #3 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: dark shot of a silhouetted head with a yellow ball hanging on a drawn line, slow drift (looks like an AI or CG clip); headline bar fading out. Bottom: Kane. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · shots #22, #24 · 1.2s**

- reference images: source frames of shots #22, #24 (subtitles erased)

- these shots are separated by inserts in the cut: generate them together and put the inserts back in the edit

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: AI-generated cinematic clips (purple lightning storm; man in suit sitting before ruins) shown as the agent's B-roll. Bottom: Kane. (composition: <Picture 1>)
[Shot 2] At 00:00.334, the camera cuts to: Top half: AI-generated cinematic clips (purple lightning storm; man in suit sitting before ruins) shown as the agent's B-roll. Bottom: Kane. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · shots #29 · 3.4s**

- reference images: source frames of shots #29 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: dark screenshot of a Codex/ChatGPT text output or the "What should we build?" start screen; credit tag @ForwardEditor. Bottom: Kane. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G5 · shots #40, #41 · 3.5s**

- reference images: source frames of shots #40, #41 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: top-down 3D city animation with a cursor ("3D animations"). Bottom: Kane. (composition: <Picture 1>)
[Shot 2] At 00:01.710, the camera cuts to: Top half: pink sports car with neon green outline in a rounded card ("motion graphics"). Bottom: Kane. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G6 · shots #44–#47 · 5.6s**

- reference images: source frames of shots #44, #45, #46, #47 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read. (composition: <Picture 1>)
[Shot 2] At 00:01.502, the camera cuts to: Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read. (composition: <Picture 2>)
[Shot 3] At 00:02.503, the camera cuts to: Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read. (composition: <Picture 3>)
[Shot 4] At 00:04.505, the camera cuts to: Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G7 · shots #48 · 0.8s**

- reference images: source frames of shots #48 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G8 · shots #50, #51 · 4.0s**

- reference images: source frames of shots #50, #51 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: photoreal house exterior and interior renders in a collage (automated video of architecture), credit tag. Bottom: Kane. (composition: <Picture 1>)
[Shot 2] At 00:02.461, the camera cuts to: Top half: photoreal house exterior and interior renders in a collage (automated video of architecture), credit tag. Bottom: Kane. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G9 · shots #54, #55 · 2.1s**

- reference images: source frames of shots #54, #55 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: game-engine character scenes (gold mage with staff; purple robot) with credit tag @jumperz. Bottom: Kane. (composition: <Picture 1>)
[Shot 2] At 00:01.335, the camera cuts to: Top half: game-engine character scenes (gold mage with staff; purple robot) with credit tag @jumperz. Bottom: Kane. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G10 · shots #59 · 3.0s**

- reference images: source frames of shots #59 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: 3D claw-machine animation with coloured balls. Bottom: Kane. Caption "into the". (composition: <Picture 1>)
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

**S1**: shots #2, #5, #7, #18, #20, #28, #31, #37, #42, #43, #49, #52, #56, #58 (18.43s on screen); Home studio, Window blinds with a lit lamp, shelving with bottles, cool teal LED strip, dark room
- Lighting: night / low-light ambient, no dedicated fill, key light frame left, three-quarter front, warm (about 3000–4000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · pull-out: shots #2, 0.88s on screen, shoot about 2.9s
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in/static: shots #5, #18, #31, #37, #42, #43, #52, 9.51s on screen, shoot about 23.5s
- Setup close-up · handheld · pan / track/push-in/static: shots #7, #20, #28, 2.88s on screen, shoot about 8.9s
- Setup close-up · fixed camera (tripod / mount / on the desk) · static: shots #49, #56, #58, 5.17s on screen, shoot about 11.2s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #6 (6.3–8.3s); #6 use real screen recordings
- Part 2: shots #8–#17 (9.7–15.3s); #8–#17 use real screen recordings
- Part 3: shots #19 (16.0–18.9s); #19 use real screen recordings
- Part 4: shots #21 (19.4–21.2s); #21 use real screen recordings
- Part 5: shots #23 (21.6–21.7s); #23 use real screen recordings
- Part 6: shots #25–#27 (22.5–27.7s); #25, #27 use real screen recordings
- Part 7: shots #30 (32.1–35.9s); #30 use real screen recordings
- Part 8: shots #32–#36 (37.8–40.8s)
- Part 9: shots #38, #39 (42.9–45.4s); #38, #39 use real screen recordings
- Part 10: shots #53 (63.3–65.0s); #53 use real screen recordings
- Part 11: shots #60–#63 (75.8–80.5s); #61 use real screen recordings

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame
- kinetic type: Word-by-word spring() entrances (offset + scale + opacity), highlight boxes on key words; match font, size and leading from the frame

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #6 | 6.3–8.3s | data chart | Full-frame screen recording of a Codex chat panel (blue message bubble reads "What you're watching is GPT-6 Astra in Codex ... controlling DaVinci Resolve using an MCP") on an orange-pink wallpaper, small round Kane face overlay top-left. | pull out 2%/s, picture drifts left | ground #1b1d1b · #131011 #02506d #2f3031 #4d4641 · drawn #484549 #e2554a #87879d #e1e1e1 | Offtine-A / it / Export |
| #8 | 9.7–10.2s | data chart | Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane. | pull out 74%/s, picture drifts right | white, orange | is GPT-6 Astra / @rewind02 / 01:00:00:12 |
| #9 | 10.2–10.8s | data chart | Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane. | push in 1%/s | ground #07090b · #1c1d1e #272727 #564842 #7d736e · drawn #977359 #564b47 #8196a4 | is GPT-6 Astra / @rewind02 / 01:00:11:00 |
| #10 | 10.8–11.8s | data chart | Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane. | push in 2%/s | ground #0d0c10 · #212224 #3d3c3b #655246 #817772 · drawn #a6724a #52453f #5a7791 #bec0bc | is GPT-6 Astra / A1 / VO / @rewind02 / God's green earth. / ts a gift that we so often overlo |
| #11 | 11.8–13.1s | data chart | Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane. | push in 2%/s | white, orange | ns / Master / @rewind02 / iste / RA /Gods Green Earth /Full Music v7 / Edited |
| #12 | 13.1–13.6s | data chart | Top half: DaVinci Resolve viewer showing a real clip (couple and child, ruins) with the edit page below; credit tag @rewind02. Bottom: Kane. | push in 2%/s | white, orange | DaVinci Resolve / @rewind02 / 01:00:11:00 |
| #13 | 13.6–13.8s | data chart | Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane. | push in 1%/s | ground #0e0d12 · #000002 #222022 #393232 #80746c · drawn #81766f #4c413e #a97045 #d0dbdb | DaVinci Resolve / Gods Green Earth / Full Music v7 / Editex / @rewind02 / Typo / 01:00:06:00 |
| #14 | 13.8–14.1s | data chart | Top half: DaVinci Resolve viewer showing a real clip (couple and child, ruins) with the edit page below; credit tag @rewind02. Bottom: Kane. | push in 2%/s | white, orange | using an MCP. / Typography sources / 01:00:06:00 / @rewind02 |
| #15 | 14.1–14.6s | vector shapes | Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane. | push in 1%/s | ground #0e0d12 · #000002 #222022 #3c3232 #5f4d45 · drawn #8f796a #434043 #83583a | using an MCP. / 01:00:34:0 / @rewind02 |
| #16 | 14.6–14.8s | vector shapes | Top half: DaVinci Resolve viewer showing a real clip (couple and child, ruins) with the edit page below; credit tag @rewind02. Bottom: Kane. | push in 2%/s | white | using an MCP. / 01:00:25:0 / @rewind02 |
| #17 | 14.8–15.3s | data chart | Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane. | static frame, elements move inside it | ground #0b0b0f · #000002 #1d1c1e #2c292a #524743 · drawn #81756e #4a403e #ac7348 #d2dbd8 | using an MCP. / 01:00:11: / @rewind02 |
| #19 | 16.0–18.9s | data chart | Top half: dark screenshot of a Codex/ChatGPT text output or the "What should we build?" start screen; credit tag @ForwardEditor. Bottom: Kane. | pull out 11%/s, picture drifts right | white, orange, red | ported but unplaced.Normal-speed listening remains unverified. / @ForwardEditor / Edit Anth / [on-screen prompt text]|
| #21 | 19.4–21.2s | data chart | Top half: DaVinci Resolve with an AI-generated monster-in-city clip in the viewer. Bottom: Kane. | picture drifts left | white, orange | @EHuanglu / Filmera_di., / Filmera_cI... / Filmera_cll... / Filmera_cli.. / Filmera_cl. |
| #23 | 21.6–21.7s | vector shapes | Top half: DaVinci Resolve with an AI-generated monster-in-city clip in the viewer. Bottom: Kane. | static frame, elements move inside it | white, orange | find B-roll, / @EHuangluytrames / Al Studio / 00:00:03:00 / Filmera_clip171_V1-0005.mp4 / 00:00 |
| #25 | 22.5–24.2s | data chart | Top half: dark screenshot of a Codex/ChatGPT text output or the "What should we build?" start screen; credit tag @ForwardEditor. Bottom: Kane. | picture drifts left | white, orange | with the BrollL / @ForwardEditor / Yesterday 1151 PM / [on-screen prompt text]|
| #26 | 24.2–26.3s | data chart | Top half: custom animation test, a red-and-black kanji tile morphing on a white rounded card inside an After Effects/Fusion window. Bottom: Kane. | pull out 29%/s, picture drifts right | white, orange | dno / Demo Scenes / @dashiAlxz / 0-358 / Color / Add L |
| #27 | 26.3–27.7s | data chart | Top half: Resolve Fairlight audio tracks with green clips being moved (the "mix the sound" beat). Bottom: Kane. | picture drifts left | orange, white | all / Gods Green Earth PLAYBACK7 / @rewind02 / rth / PLAYBACK7 / 00:00:00 / 01:00:17:00 |
| #30 | 32.1–35.9s | data chart | Top half: screenshot of Kane's own Instagram-style profile card (handle, posts, followers) over a gradient, used as the "creator" illustration. Bottom: Kane. | pull out 10%/s, picture drifts up, rotates | white, orange, red | 540 / following / followers / posts / Kallaway / Al School |
| #32 | 37.8–38.5s | kinetic type | Top half: third-party motion-graphics clip (white card with typing cursor "I", dial reading "202", glitch ASCII pixel field, halftone, "In 2025" type card); credit tag @habibepta. Bottom: Kane. | push in 1%/s, picture drifts left | white | In2024 / feels like |
| #33 | 38.5–39.2s | data chart | Top half: third-party motion-graphics clip (white card with typing cursor "I", dial reading "202", glitch ASCII pixel field, halftone, "In 2025" type card); credit tag @habibepta. Bottom: Kane. | static frame, elements move inside it | ground #000002 · #0d0c10 #251f22 #806c5f #4e4038 · drawn #f8f8f8 #877c74 #61483e #af7549 | self editing / @habibepta / 00 / x:737 y:418 / x:935 y:418 / x1155y.419 |
| #34 | 39.2–39.3s | vector shapes | Top half: third-party motion-graphics clip (white card with typing cursor "I", dial reading "202", glitch ASCII pixel field, halftone, "In 2025" type card); credit tag @habibepta. Bottom: Kane. | static | orange, white | self editing. / @habibepta / 000000X |
| #35 | 39.3–40.0s | data chart | Top half: third-party motion-graphics clip (white card with typing cursor "I", dial reading "202", glitch ASCII pixel field, halftone, "In 2025" type card); credit tag @habibepta. Bottom: Kane. | static frame, elements move inside it | ground #000204 · #110f12 #2c2225 #7f6c61 #54443e · drawn #f7f6f6 #867e76 #5b4841 #ac7248 | alien technology / @habibepta / x:737 y:418 / x1155y419 / x:935 y:418 / y:478 |
| #36 | 40.0–40.8s | vector shapes | Top half: third-party motion-graphics clip (white card with typing cursor "I", dial reading "202", glitch ASCII pixel field, halftone, "In 2025" type card); credit tag @habibepta. Bottom: Kane. | static frame, elements move inside it | white | alien technology |
| #38 | 42.9–44.4s | vector shapes | Top half: DaVinci Resolve with colour scopes / a purple creature render in the viewer ("long form video"). Bottom: Kane. | push in 2%/s | orange, white, blue | @EXM |
| #39 | 44.4–45.4s | data chart | Top half: DaVinci Resolve with colour scopes / a purple creature render in the viewer ("long form video"). Bottom: Kane. | push in 2%/s | white, orange | Iong form video, / 00:00:03:04 / Filmera_clip186_V1-0023.mp4 / Media / @EHuanglu / 00:00:46:22 |
| #53 | 63.3–65.0s | vector shapes | Top half: Blender window with a locomotive 3D model. Bottom: Kane. | static | white, orange | @tomkrcha |
| #60 | 75.8–78.2s | data chart | Top half: black frame with white wireframe rocket line art and the word STARSHIP (credit @flaceju). Bottom: Kane. | static frame, elements move inside it | ground #000002 · #0e0c0f #211e20 #3a3333 #5e4f47 · drawn #847972 #4f433e #a97046 #e1e4e1 | @flaceju / x885 y:93 / abibepta / FrontierAl. / In your hands. / // starship.starbase |
| #61 | 78.2–79.1s | vector shapes | Top half: web-page screenshot with text "products are b..." on white. Bottom: Kane. | pull out 5%/s, picture drifts right | white, orange | bepta / x911 y:139 / @habibepta / ontierAl / yourhands / Buid something Lovatin |
| #62 | 79.1–79.5s | vector shapes | Top half: white ASCII/pixel chain pattern on black (credit @habibepta). Bottom: Kane. | static frame, elements move inside it | white, orange | only get better / @habibepta |
| #63 | 79.5–80.5s | vector shapes | Top half: pixel-type "BUT" that dissolves into an eye close-up with the clip text "Most of them will fail." (text belongs to the third-party clip). Bottom: Kane. | static | white, orange | Most of them wil / @habibepta |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #6 6.3–8.3s · 4 events**

- Ground #1b1d1b; other main colours #131011 #02506d #2f3031 #4d4641; drawn layer #484549 #e2554a #87879d #e1e1e1
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- [crop L1](shots/shot_006_ly_01.jpg) [crop L2](shots/shot_006_ly_02.jpg) · Continuous layer: 46% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 6.41–6.74s · bottom (x 11%–96%, y 70%–80%) · disappears, moves rightward, ease-out · #676767 · text “Offtine-A / Medlos / Oggetto” · [crop](shots/shot_006_el_01.jpg)
2. 6.94–8.21s · middle (x 0%–100%, y 26%–57%) · changes, moves rightward, linear · #1c1c1b · text “ties / Effect Controls / Bin: TEMP” · [crop](shots/shot_006_el_02.jpg)
3. 7.07–8.21s · bottom (x 0%–100%, y 55%–100%) · appears, slides downward, ease-in-out · #025170 · text “that learn / (CC / how to use this” · [crop](shots/shot_006_el_03.jpg)
4. 7.07–7.94s · middle right (x 40%–100%, y 60%–68%) · disappears, moves rightward, ease-in-out · #17293a · text “(CC / Media of / Media-ht” · [crop](shots/shot_006_el_04.jpg)

**Motion #8 9.7–10.2s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #9 10.2–10.8s · 7 events**

- Ground #07090b; other main colours #1c1d1e #272727 #564842 #7d736e; drawn layer #977359 #564b47 #8196a4
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 4%–23%, y 2%–5% · #8d8f8f · text “@rewind02” · [crop](shots/shot_009_st_01.jpg)
- S2. never moves: shape / text block · x 34%–66%, y 53%–56% · #f9f6f9 · text “is GPT-6 Astra” · [crop](shots/shot_009_st_02.jpg)
- S3. never moves: vertical line · x 0%–3%, y 56%–79% · #756d67 · [crop](shots/shot_009_st_03.jpg)
- S4. never moves: shape / text block · x 6%–33%, y 56%–80% · #8b7a6d · [crop](shots/shot_009_st_04.jpg)
- S5. never moves: shape / text block · x 74%–85%, y 58%–65% · #212c44 · [crop](shots/shot_009_st_05.jpg)
- S6. never moves: shape / text block · x 88%–100%, y 59%–66% · #504e57 · [crop](shots/shot_009_st_06.jpg)
- S7. never moves: shape / text block · x 60%–65%, y 65%–71% · #fcfad7 · [crop](shots/shot_009_st_07.jpg)
- S8. never moves: shape / text block · x 0%–16%, y 83%–88% · #0d2644 · [crop](shots/shot_009_st_08.jpg)
- [crop L1](shots/shot_009_ly_01.jpg) [crop L2](shots/shot_009_ly_02.jpg) · Continuous layer: 6% of the frame moves through the whole shot (x 2%–100%, y 16%–96%), e.g. drifting gradients, particle flow, breathing glow
1. 10.29–10.35s · top (x 0%–100%, y 0%–10%) · disappears, instant · #6e747c · text “@rewind02” · [crop](shots/shot_009_el_01.jpg)
2. 10.29–10.69s · top (x 0%–100%, y 12%–50%) · changes, moves leftward, ease-out · #262626 · text “01:00:11:00 / HTLEOT” · [crop](shots/shot_009_el_02.jpg)
3. 10.29–10.75s · bottom (x 29%–62%, y 59%–80%) · changes, moves rightward, linear · #6d4c33 · [crop](shots/shot_009_el_03.jpg)
4. 10.29–10.75s · bottom right (x 67%–100%, y 61%–84%) · changes, moves downward, ease-in-out · #3e332e · [crop](shots/shot_009_el_04.jpg)
5. 10.29–10.75s · bottom left (x 16%–47%, y 81%–97%) · changes, ease-in-out · #6f4a2e · [crop](shots/shot_009_el_05.jpg)
6. 10.29–10.55s · bottom right (x 84%–100%, y 94%–100%) · disappears, unfolds downward (draw-on / grow / wipe), linear · #282838 · [crop](shots/shot_009_el_06.jpg)
7. 10.35–10.69s · bottom right (x 67%–73%, y 64%–71%) · disappears, moves downward, ease-out · #814d35 · [crop](shots/shot_009_el_07.jpg)

**Motion #10 10.8–11.8s · 5 events**

- Ground #0d0c10; other main colours #212224 #3d3c3b #655246 #817772; drawn layer #a6724a #52453f #5a7791 #bec0bc
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 4%–23%, y 2%–5% · #8d8d90 · text “@rewind02” · [crop](shots/shot_010_st_01.jpg)
- S2. never moves: shape / text block · x 34%–66%, y 53%–56% · #f9f6f9 · text “is GPT-6 Astra” · [crop](shots/shot_010_st_02.jpg)
- S3. never moves: vertical line · x 0%–2%, y 56%–79% · #756e68 · [crop](shots/shot_010_st_03.jpg)
- S4. never moves: shape / text block · x 6%–34%, y 56%–79% · #8b7a6d · [crop](shots/shot_010_st_04.jpg)
- S5. never moves: shape / text block · x 73%–85%, y 58%–65% · #222d46 · [crop](shots/shot_010_st_05.jpg)
- S6. never moves: shape / text block · x 88%–100%, y 59%–66% · #514f59 · [crop](shots/shot_010_st_06.jpg)
- S7. never moves: shape / text block · x 60%–64%, y 66%–73% · #503e10 · [crop](shots/shot_010_st_07.jpg)
- S8. never moves: shape / text block · x 0%–16%, y 83%–88% · #0d2744 · [crop](shots/shot_010_st_08.jpg)
- [crop L1](shots/shot_010_ly_01.jpg) [crop L2](shots/shot_010_ly_02.jpg) · Continuous layer: 3% of the frame moves through the whole shot (x 4%–98%, y 6%–92%), e.g. drifting gradients, particle flow, breathing glow
1. 10.91–11.71s · top (x 16%–100%, y 0%–11%) · disappears, moves rightward, ease-in-out · #69757f · text “@rewind02 / God's green earth. / ts a gift that we so often overlo” · [crop](shots/shot_010_el_01.jpg)
2. 10.91–11.58s · top (x 53%–71%, y 12%–29%) · changes, moves downward, ease-in-out · #292929 · [crop](shots/shot_010_el_02.jpg)
3. 11.04–11.58s · top right (x 82%–100%, y 21%–29%) · changes, ease-in-out · #262626 · [crop](shots/shot_010_el_03.jpg)
4. 11.38–11.71s · bottom (x 31%–60%, y 59%–76%) · changes, moves leftward, linear · #5e442f · [crop](shots/shot_010_el_04.jpg)
5. 11.64–11.71s · bottom right (x 82%–100%, y 68%–86%) · changes, instant · #544130 · [crop](shots/shot_010_el_05.jpg)

**Motion #11 11.8–13.1s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #12 13.1–13.6s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #13 13.6–13.8s · 1 events**

- Ground #0e0d12; other main colours #000002 #222022 #393232 #80746c; drawn layer #81766f #4c413e #a97045 #d0dbdb
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: horizontal line · x 0%–100%, y 37%–38% · #2e2e2e · [crop](shots/shot_013_st_01.jpg)
- S2. never moves: shape / text block · x 32%–68%, y 53%–56% · #f3f0f4 · text “DaVinci Resolve” · [crop](shots/shot_013_st_02.jpg)
- S3. never moves: shape / text block · x 6%–34%, y 56%–80% · #8b7a6d · [crop](shots/shot_013_st_03.jpg)
- S4. never moves: shape / text block · x 71%–85%, y 58%–66% · #22304b · [crop](shots/shot_013_st_04.jpg)
- S5. never moves: shape / text block · x 88%–100%, y 59%–66% · #504d58 · [crop](shots/shot_013_st_05.jpg)
- S6. never moves: shape / text block · x 82%–100%, y 67%–83% · #66605b · [crop](shots/shot_013_st_06.jpg)
- S7. never moves: shape / text block · x 86%–100%, y 78%–88% · #565d74 · [crop](shots/shot_013_st_07.jpg)
- S8. never moves: shape / text block · x 0%–18%, y 83%–88% · #0d2343 · [crop](shots/shot_013_st_08.jpg)
- [crop L1](shots/shot_013_ly_01.jpg) [crop L2](shots/shot_013_ly_02.jpg) · Continuous layer: 5% of the frame moves through the whole shot (x 0%–100%, y 0%–99%), e.g. drifting gradients, particle flow, breathing glow
1. 13.62–13.76s · middle (x 38%–67%, y 56%–67%) · changes, moves downward, instant · #201c1a · [crop](shots/shot_013_el_01.jpg)

**Motion #14 13.8–14.1s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #15 14.1–14.6s · 4 events**

- Ground #0e0d12; other main colours #000002 #222022 #3c3232 #5f4d45; drawn layer #8f796a #434043 #83583a
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 4%–23%, y 2%–5% · #868786 · text “@rewind02” · [crop](shots/shot_015_st_01.jpg)
- S2. never moves: horizontal line · x 40%–100%, y 45%–48% · #2d2d2d · [crop](shots/shot_015_st_02.jpg)
- S3. never moves: vertical line · x 0%–3%, y 56%–79% · #716c66 · [crop](shots/shot_015_st_03.jpg)
- S4. never moves: shape / text block · x 6%–34%, y 56%–80% · #8b7a6d · [crop](shots/shot_015_st_04.jpg)
- S5. never moves: shape / text block · x 71%–85%, y 58%–66% · #22304a · [crop](shots/shot_015_st_05.jpg)
- S6. never moves: shape / text block · x 88%–100%, y 59%–66% · #504d57 · [crop](shots/shot_015_st_06.jpg)
- S7. never moves: shape / text block · x 82%–100%, y 67%–79% · #917c59 · [crop](shots/shot_015_st_07.jpg)
- S8. never moves: shape / text block · x 0%–17%, y 83%–88% · #0d2342 · [crop](shots/shot_015_st_08.jpg)
- [crop L1](shots/shot_015_ly_01.jpg) [crop L2](shots/shot_015_ly_02.jpg) · Continuous layer: 4% of the frame moves through the whole shot (x 2%–100%, y 0%–95%), e.g. drifting gradients, particle flow, breathing glow
1. 14.16–14.50s · middle (x 31%–69%, y 52%–76%) · changes, moves downward, ease-in-out · #49382d · text “using an MCP.” · [crop](shots/shot_015_el_01.jpg)
2. 14.16–14.50s · bottom right (x 80%–100%, y 78%–100%) · changes, moves leftward, ease-out · #261a1b · [crop](shots/shot_015_el_02.jpg)
3. 14.16–14.50s · bottom (x 24%–51%, y 81%–100%) · changes, moves upward, linear · #6c492e · [crop](shots/shot_015_el_03.jpg)
4. 14.30–14.36s · bottom right (x 56%–84%, y 91%–100%) · changes, instant · #0b090d · [crop](shots/shot_015_el_04.jpg)

**Motion #16 14.6–14.8s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #17 14.8–15.3s · 1 events**

- Ground #0b0b0f; other main colours #000002 #1d1c1e #2c292a #524743; drawn layer #81756e #4a403e #ac7348 #d2dbd8
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: horizontal line · x 0%–100%, y 37%–38% · #2d2d2d · [crop](shots/shot_017_st_01.jpg)
- S2. never moves: horizontal line · x 40%–89%, y 46%–49% · #2d2d2d · text “01:00:16:00 / 01:00:24:00” · [crop](shots/shot_017_st_02.jpg)
- S3. never moves: shape / text block · x 34%–66%, y 53%–56% · #f1eef2 · text “using an MCP.” · [crop](shots/shot_017_st_03.jpg)
- S4. never moves: shape / text block · x 6%–34%, y 56%–80% · #8b7a6d · [crop](shots/shot_017_st_04.jpg)
- S5. never moves: shape / text block · x 71%–85%, y 58%–67% · #22304a · [crop](shots/shot_017_st_05.jpg)
- S6. never moves: shape / text block · x 88%–100%, y 59%–66% · #504d58 · [crop](shots/shot_017_st_06.jpg)
- S7. never moves: shape / text block · x 82%–100%, y 67%–83% · #665d5a · [crop](shots/shot_017_st_07.jpg)
- S8. never moves: shape / text block · x 84%–100%, y 78%–91% · #565970 · [crop](shots/shot_017_st_08.jpg)
- Continuous layer: 2% of the frame moves through the whole shot (x 20%–100%, y 1%–96%), e.g. drifting gradients, particle flow, breathing glow
1. 14.91–15.18s · bottom (x 36%–62%, y 62%–84%) · changes, ease-in-out · #624535 · [crop](shots/shot_017_el_01.jpg)

**Motion #19 16.0–18.9s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #21 19.4–21.2s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #23 21.6–21.7s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #25 22.5–24.2s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #26 24.2–26.3s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #27 26.3–27.7s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #30 32.1–35.9s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #32 37.8–38.5s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #33 38.5–39.2s · 0 events**

- Ground #000002; other main colours #0d0c10 #251f22 #806c5f #4e4038; drawn layer #f8f8f8 #877c74 #61483e #af7549
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 0%–100%, y 51%–100% · #0b090b · text “self editing” · [crop](shots/shot_033_st_01.jpg)
- S2. never moves: shape / text block · x 33%–36%, y 89%–91% · #c38f5b · [crop](shots/shot_033_st_02.jpg)
- S3. never moves: shape / text block · x 31%–33%, y 94%–96% · #7c5431 · [crop](shots/shot_033_st_03.jpg)
- [crop L1](shots/shot_033_ly_01.jpg) [crop L2](shots/shot_033_ly_02.jpg) · Continuous layer: 5% of the frame moves through the whole shot (x 4%–100%, y 18%–99%), e.g. drifting gradients, particle flow, breathing glow

**Motion #34 39.2–39.3s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #35 39.3–40.0s (flash cut: the picture opens bright and settles in 0.1s) · 4 events**

- Ground #000204; other main colours #110f12 #2c2225 #7f6c61 #54443e; drawn layer #f7f6f6 #867e76 #5b4841 #ac7248
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 69%–100%, y 51%–57% · #1e1b29 · [crop](shots/shot_035_st_01.jpg)
- S2. never moves: shape / text block · x 0%–34%, y 56%–88% · #89776b · [crop](shots/shot_035_st_02.jpg)
- S3. never moves: shape / text block · x 42%–49%, y 57%–62% · #192326 · [crop](shots/shot_035_st_03.jpg)
- S4. never moves: shape / text block · x 68%–86%, y 58%–71% · #222e46 · [crop](shots/shot_035_st_04.jpg)
- S5. never moves: shape / text block · x 87%–100%, y 58%–66% · #504f58 · [crop](shots/shot_035_st_05.jpg)
- S6. never moves: shape / text block · x 98%–100%, y 68%–73% · #f2e9e0 · [crop](shots/shot_035_st_06.jpg)
- S7. never moves: shape / text block · x 98%–100%, y 75%–78% · #493b30 · [crop](shots/shot_035_st_07.jpg)
- [crop L1](shots/shot_035_ly_01.jpg) [crop L2](shots/shot_035_ly_02.jpg) · Continuous layer: 3% of the frame moves through the whole shot (x 7%–100%, y 21%–96%), e.g. drifting gradients, particle flow, breathing glow
1. 39.40–39.93s · bottom right (x 67%–100%, y 62%–85%) · changes, unfolds rightward (draw-on / grow / wipe), ease-in-out · #121011 · [crop](shots/shot_035_el_01.jpg)
2. 39.60–39.66s · middle (x 31%–69%, y 52%–56%) · changes, instant · #878488 · text “alien technology” · [crop](shots/shot_035_el_02.jpg)
3. 39.66–40.00s · bottom right (x 62%–98%, y 79%–100%) · changes, unfolds downward (draw-on / grow / wipe), ease-in · #412d25 · [crop](shots/shot_035_el_03.jpg)
4. 39.80–40.00s · top (x 0%–100%, y 14%–51%) · changes, moves rightward, linear · #312929 · text “x:737 y:418 / x1155y419 / 207” · [crop](shots/shot_035_el_04.jpg)

**Motion #36 40.0–40.8s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #38 42.9–44.4s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #39 44.4–45.4s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #53 63.3–65.0s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #60 75.8–78.2s · 3 events**

- Ground #000002; other main colours #0e0c0f #211e20 #3a3333 #5e4f47; drawn layer #847972 #4f433e #a97046 #e1e4e1
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 4%–18%, y 2%–5% · #888888 · text “@flaceju / abibepta” · [crop](shots/shot_060_st_01.jpg)
- S2. never moves: shape / text block · x 76%–100%, y 51%–57% · #1a1a29 · [crop](shots/shot_060_st_02.jpg)
- S3. never moves: shape / text block · x 0%–34%, y 55%–88% · #867569 · [crop](shots/shot_060_st_03.jpg)
- S4. never moves: shape / text block · x 69%–100%, y 57%–67% · #3f3b49 · [crop](shots/shot_060_st_04.jpg)
- S5. never moves: shape / text block · x 47%–57%, y 59%–64% · #1c1818 · [crop](shots/shot_060_st_05.jpg)
- S6. never moves: shape / text block · x 92%–100%, y 67%–78% · #8d7954 · [crop](shots/shot_060_st_06.jpg)
- S7. never moves: shape / text block · x 87%–91%, y 69%–72% · #38372d · [crop](shots/shot_060_st_07.jpg)
- S8. never moves: shape / text block · x 96%–100%, y 80%–85% · #22415b · [crop](shots/shot_060_st_08.jpg)
- [crop L1](shots/shot_060_ly_01.jpg) [crop L2](shots/shot_060_ly_02.jpg) · Continuous layer: 18% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 77.36–78.09s · top (x 13%–91%, y 0%–26%) · disappears, moves leftward, ease-in · #414141 · text “@flaceju / // starship.starbase / 01 // Built and launc” · [crop](shots/shot_060_el_01.jpg)
2. 77.36–77.83s · bottom right (x 56%–91%, y 65%–100%) · changes, moves downward, linear · #161112 · [crop](shots/shot_060_el_02.jpg)
3. 78.03–78.09s · middle left (x 4%–31%, y 42%–48%) · disappears, instant · #9d9d9d · text “RSHIP / SHIP / KSHIP” · [crop](shots/shot_060_el_03.jpg)

**Motion #61 78.2–79.1s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #62 79.1–79.5s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #63 79.5–80.5s · 0 events**

- No element motion measured (still picture or only slight changes)

### Film / TV source

- These shots are cut from existing films or series: find the same clips in the source and cut them; rights belong to the studio and commercial use needs a licence. Without the source, shoot them yourself with the same shot size, camera setup and lighting, or approximate them with AI

- 3.2–4.2s 1 shot
- 68.7–70.5s 1 shot

### Real material in the picture (the original files are needed)

37 shots, 45.63s (57%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **live footage** (whole frame): shots #2, #5, #7, #18, #20, #28, #31, #37, #42, #43, #49, #52, #56, #58, 18.4s in all
- **clip from a film / series** (whole frame): shots #4, #57, 2.8s in all
- **UI screenshot** (whole frame): shots #6, #8–#17, #19, #21, #23, #25, #27, #30, #38, #39, #53, #61, 24.4s in all
- **screen recording** (part of the frame x72% y6% w28% h45%): shots #25, 1.7s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

**all 13 shots**

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #5 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #7 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #18 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #20 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #28 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #31 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #37 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #42 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #43 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #49 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #52 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #56 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #58 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
