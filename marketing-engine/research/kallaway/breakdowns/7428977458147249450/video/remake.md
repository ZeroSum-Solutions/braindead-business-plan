---
videomd: 1
part: remake
tokens: 13386
---

## Remake plan

### Step by step

This is a 3D / animation. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 21 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage, UI screenshot) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway
3. **Generate**: 16 calls (38 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Live shots**: 13 shots to film yourself; camera and light under “Shoot” below
6. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
7. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 8 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
8. **Edit**: follow the order and lengths in the shot list; the original has 58 shots at 1.0s each; 14 transitions under “Edit”
9. **Subtitles and styled text**: timing and style under “Packaging layer”
10. **Music**: find a track at the same tempo and mood (source: to confirm, about 81 BPM, C major)
11. **Sound effects**: 5; place similar ones from a library at the times under “Sound”
12. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**37 3D render shots + 4 AI video shots → 16 generation units, 16 MiniMax H3 / H3 Max calls; live action 13 shots → 1 scene, 2 camera setups; code render / screen capture 4 shots → 1 code project (2 parts)**

### Generation units

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #1–#4 | 0.0–3.6s | 3.6s | reference images |
| G2 | #5 | 3.6–6.2s | generate 4s, trim to 2.5s | reference images |
| G3 | #7–#10 | 6.8–10.3s | 3.5s | reference images |
| G4 | #11–#13 | 10.3–11.2s | generate 4s, trim to 0.9s | reference images |
| G5 | #15 | 12.0–13.1s | generate 4s, trim to 1.1s | reference images |
| G6 | #18–#20 | 15.0–18.1s | generate 4s, trim to 3.0s | reference images |
| G7 | #22–#24 | 18.7–21.9s | generate 4s, trim to 3.2s | reference images |
| G8 | #25–#27 | 21.9–25.1s | generate 4s, trim to 3.2s | reference images |
| G9 | #31–#33 | 30.5–32.3s | generate 4s, trim to 1.8s | reference images |
| G10 | #37 | 37.2–38.3s | generate 4s, trim to 1.1s | reference images |
| G11 | #39 | 40.2–41.2s | generate 4s, trim to 1.0s | reference images |
| G12 | #43, #44 | 44.4–46.8s | generate 4s, trim to 2.4s | reference images |
| G13 | #46–#49 | 49.0–51.6s | generate 4s, trim to 2.7s | reference images |
| G14 | #50, #51 | 51.6–52.9s | generate 4s, trim to 1.3s | reference images |
| G15 | #53–#55 | 53.7–57.3s | 3.6s | reference images |
| G16 | #56–#58 | 57.3–60.4s | generate 4s, trim to 3.1s | reference images |

**Why it is split this way**

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the text label, styled text on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

**Frames to make first (41)**

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #1 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_001_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot001.png` |
| #2 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_002_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot002.png` |
| #3 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_003_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot003.png` |
| #4 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_004_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot004.png` |
| #5 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_005_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot005.png` |
| #7 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_007_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot007.png` |
| #8 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_008_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot008.png` |
| #9 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_009_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot009.png` |
| #10 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_010_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot010.png` |
| #11 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_011_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot011.png` |
| #12 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_012_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot012.png` |
| #13 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_013_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot013.png` |
| #15 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_015_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot015.png` |
| #18 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_018_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot018.png` |
| #19 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_019_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot019.png` |
| #20 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_020_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot020.png` |
| #22 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_022_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot022.png` |
| #23 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_023_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot023.png` |
| #24 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_024_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot024.png` |
| #25 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_025_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot025.png` |
| #26 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_026_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot026.png` |
| #27 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_027_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot027.png` |
| #31 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_031_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot031.png` |
| #32 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_032_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot032.png` |
| #33 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_033_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot033.png` |
| #37 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_037_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot037.png` |
| #39 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_039_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot039.png` |
| #43 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_043_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot043.png` |
| #44 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_044_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot044.png` |
| #46 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_046_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot046.png` |
| #47 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_047_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot047.png` |
| #48 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_048_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot048.png` |
| #49 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_049_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot049.png` |
| #50 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_050_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot050.png` |
| #51 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_051_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot051.png` |
| #53 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_053_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot053.png` |
| #54 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_054_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot054.png` |
| #55 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_055_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot055.png` |
| #56 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_056_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot056.png` |
| #57 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_057_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot057.png` |
| #58 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_058_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot058.png` |

- **#1 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Close-up of layered concrete wall being extruded under a printer gantry, sky behind; red arrow + 'FUTURE OF HOMEBUILDING' box fades in
- **#2 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Printer head over a grey layered wall, trees and sky; push in
- **#3 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Slow push-in on: Aerial render of a neighbourhood of white and tan roofs
- **#4 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the upper left of the frame, camera pull-out. Slow push-in on: Aerial render of a dense suburb; circular face inset of Kallaway top-left; small red label 'All those houses'
- **#5 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera pull-out. Slow push-in on: Concrete boom pump printing a rounded beige house; label '3D PRINTING / AFFORDABLE HOMES' with red arrow; face inset
- **#7 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: Aerial of printed grey walls with tiny workers
- **#8 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: White clay-like dome house models rotating
- **#9 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Grid of many house models on white ground, camera pans
- **#10 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: White dome homes cluster, slow push
- **#11 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Wood-ceiling open-plan interior render
- **#12 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: Warm kitchen interior render, two people at an island
- **#13 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Porch with two people at a table, garden
- **#15 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Wide render of a printer building a grey house on a lawn; ICON logo pops in on 'Icon'
- **#18 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Grid of technical robot concept sketches, slow zoom
- **#19 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: White Vulcan printer on a slab, ICON mark; huge white 'VULCAN' label
- **#20 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Phoenix robot arm over a round concrete base, sky; huge white 'PHOENIX' label
- **#22 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Slow push-in on: Truck carrying the printer along a road past hills; rounded 'o' logo plate
- **#23 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Slow push-in on: Printer on a freshly graded lot, house walls behind
- **#24 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: Multi-storey crane boom against clouds, push in
- **#25 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Close-up of robot arm joint and printed layers, sky
- **#26 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Phoenix arm laying a round foundation
- **#27 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: Site shot of foundation with huge '24 HOURS' title
- **#31 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Slow push-in on: AI-generated mid-century house exterior in forest, ICON / VITRUVIUS.AI watermark
- **#32 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: AI-generated wood-and-glass living room, watermark
- **#33 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: AI-generated interior with wood cabinets and glass door, push
- **#37 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: Library of models on white morphing into a coloured floor plan
- **#39 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Aerial render of a planned community with roads and greenery
- **#43 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Slow push-in on: Printer nozzle against sky; huge '$25' wipes in
- **#44 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: Nozzle extruding a wall; '$25/FT2' label
- **#46 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Brown curved house with wooden roof on a lawn, push
- **#47 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Slow push-in on: Aerial villa with pool and solar roof
- **#48 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: White interior with shelves and wall cavity
- **#49 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Slow push-in on: Modern flat-roof house with louvres and garden; caption '$99,000'
- **#50 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: White ribbed-wall house with child and dog (designer credit visible)
- **#51 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Desert village render with pools and terracotta houses
- **#53 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Green-lit NASA lab with US flag and a gantry over a print bed
- **#54 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Futuristic interior with glass blocks and glowing screens
- **#55 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: Mars habitat living area, blue strip lights; watermark 'Concept renders. Furniture is notional'
- **#56 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Open-plan habitat with white units and light panels
- **#57 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Habitat work area with glowing rings, desks and screens
- **#58 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: NASA logo on a lab wall behind glass panels; holds to the end

**G1 · shots #1–#4 · 3.6s**

- reference images: source frames of shots #1, #2, #3, #4 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Close-up of layered concrete wall being extruded under a printer gantry, sky behind; red arrow + 'FUTURE OF HOMEBUILDING' box fades in. (composition: <Picture 1>)
[Shot 2] At 00:00.501, the camera cuts to: Slow push-in on: Printer head over a grey layered wall, trees and sky; push in. (composition: <Picture 2>)
[Shot 3] At 00:01.585, the camera cuts to: Slow push-in on: Aerial render of a neighbourhood of white and tan roofs. (composition: <Picture 3>)
[Shot 4] At 00:02.795, the camera cuts to: Slow push-in on: Aerial render of a dense suburb; circular face inset of Kallaway top-left; small red label 'All those houses'. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · shots #5 · 2.5s**

- reference images: source frames of shots #5 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Concrete boom pump printing a rounded beige house; label '3D PRINTING / AFFORDABLE HOMES' with red arrow; face inset. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · shots #7–#10 · 3.5s**

- reference images: source frames of shots #7, #8, #9, #10 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Aerial of printed grey walls with tiny workers. (composition: <Picture 1>)
[Shot 2] At 00:00.834, the camera cuts to: Slow push-in on: White clay-like dome house models rotating. (composition: <Picture 2>)
[Shot 3] At 00:01.918, the camera cuts to: Slow push-in on: Grid of many house models on white ground, camera pans. (composition: <Picture 3>)
[Shot 4] At 00:02.794, the camera cuts to: Slow push-in on: White dome homes cluster, slow push. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · shots #11–#13 · 0.9s**

- reference images: source frames of shots #11, #12, #13 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Wood-ceiling open-plan interior render. (composition: <Picture 1>)
[Shot 2] At 00:00.250, the camera cuts to: Slow push-in on: Warm kitchen interior render, two people at an island. (composition: <Picture 2>)
[Shot 3] At 00:00.500, the camera cuts to: Slow push-in on: Porch with two people at a table, garden. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G5 · shots #15 · 1.1s**

- reference images: source frames of shots #15 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Wide render of a printer building a grey house on a lawn; ICON logo pops in on 'Icon'. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G6 · shots #18–#20 · 3.0s**

- reference images: source frames of shots #18, #19, #20 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Grid of technical robot concept sketches, slow zoom. (composition: <Picture 1>)
[Shot 2] At 00:01.376, the camera cuts to: Slow push-in on: White Vulcan printer on a slab, ICON mark; huge white 'VULCAN' label. (composition: <Picture 2>)
[Shot 3] At 00:02.210, the camera cuts to: Slow push-in on: Phoenix robot arm over a round concrete base, sky; huge white 'PHOENIX' label. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G7 · shots #22–#24 · 3.2s**

- reference images: source frames of shots #22, #23, #24 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Truck carrying the printer along a road past hills; rounded 'o' logo plate. (composition: <Picture 1>)
[Shot 2] At 00:01.293, the camera cuts to: Slow push-in on: Printer on a freshly graded lot, house walls behind. (composition: <Picture 2>)
[Shot 3] At 00:02.252, the camera cuts to: Slow push-in on: Multi-storey crane boom against clouds, push in. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G8 · shots #25–#27 · 3.2s**

- reference images: source frames of shots #25, #26, #27 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Close-up of robot arm joint and printed layers, sky. (composition: <Picture 1>)
[Shot 2] At 00:01.168, the camera cuts to: Slow push-in on: Phoenix arm laying a round foundation. (composition: <Picture 2>)
[Shot 3] At 00:02.086, the camera cuts to: Slow push-in on: Site shot of foundation with huge '24 HOURS' title. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G9 · shots #31–#33 · 1.8s**

- reference images: source frames of shots #31, #32, #33 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: AI-generated mid-century house exterior in forest, ICON / VITRUVIUS.AI watermark. (composition: <Picture 1>)
[Shot 2] At 00:00.459, the camera cuts to: Slow push-in on: AI-generated wood-and-glass living room, watermark. (composition: <Picture 2>)
[Shot 3] At 00:01.293, the camera cuts to: Slow push-in on: AI-generated interior with wood cabinets and glass door, push. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G10 · shots #37 · 1.1s**

- reference images: source frames of shots #37 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Library of models on white morphing into a coloured floor plan. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G11 · shots #39 · 1.0s**

- reference images: source frames of shots #39 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Aerial render of a planned community with roads and greenery. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G12 · shots #43, #44 · 2.4s**

- reference images: source frames of shots #43, #44 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Printer nozzle against sky; huge '$25' wipes in. (composition: <Picture 1>)
[Shot 2] At 00:01.001, the camera cuts to: Slow push-in on: Nozzle extruding a wall; '$25/FT2' label. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G13 · shots #46–#49 · 2.7s**

- reference images: source frames of shots #46, #47, #48, #49 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Brown curved house with wooden roof on a lawn, push. (composition: <Picture 1>)
[Shot 2] At 00:00.667, the camera cuts to: Slow push-in on: Aerial villa with pool and solar roof. (composition: <Picture 2>)
[Shot 3] At 00:01.334, the camera cuts to: Slow push-in on: White interior with shelves and wall cavity. (composition: <Picture 3>)
[Shot 4] At 00:02.001, the camera cuts to: Slow push-in on: Modern flat-roof house with louvres and garden; caption '$99,000'. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G14 · shots #50, #51 · 1.3s**

- reference images: source frames of shots #50, #51 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: White ribbed-wall house with child and dog (designer credit visible). (composition: <Picture 1>)
[Shot 2] At 00:00.667, the camera cuts to: Slow push-in on: Desert village render with pools and terracotta houses. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G15 · shots #53–#55 · 3.6s**

- reference images: source frames of shots #53, #54, #55 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Green-lit NASA lab with US flag and a gantry over a print bed. (composition: <Picture 1>)
[Shot 2] At 00:01.668, the camera cuts to: Slow push-in on: Futuristic interior with glass blocks and glowing screens. (composition: <Picture 2>)
[Shot 3] At 00:02.919, the camera cuts to: Slow push-in on: Mars habitat living area, blue strip lights; watermark 'Concept renders. Furniture is notional'. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G16 · shots #56–#58 · 3.1s**

- reference images: source frames of shots #56, #57, #58 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Open-plan habitat with white units and light panels. (composition: <Picture 1>)
[Shot 2] At 00:00.959, the camera cuts to: Slow push-in on: Habitat work area with glowing rings, desks and screens. (composition: <Picture 2>)
[Shot 3] At 00:02.252, the camera cuts to: Slow push-in on: NASA logo on a lab wall behind glass panels; holds to the end. (composition: <Picture 3>)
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

**S1**: shots #6, #14, #16, #17, #21, #28, #34, #38, #40–#42, #45, #52 (13.39s on screen); Home studio, Dark wall with window blinds, shelves with lamps, blue floor glow, vertical white LED tube
- Lighting: single soft key from front plus background practicals
- Setup medium close-up · moving camera (gimbal / handheld pan) · pan / track/static: shots #17, #40, #41, 2.96s on screen, shoot about 9.0s
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/push-in: shots #6, #14, #16, #21, #28, #34, #38, #42, #45, #52, 10.43s on screen, shoot about 30.4s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #29, #30 (26.0–30.5s); #30 use real screen recordings
- Part 2: shots #35, #36 (32.8–37.2s); #35, #36 use real screen recordings

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #29 | 26.0–29.3s | data chart | Black screen, ICON logo, then glowing ring animation resolving into the word 'Vitruvius'. | static frame, elements move inside it | white, orange | — |
| #30 | 29.3–30.5s | vector shapes | Dark UI with a search box typing 'mid century modern home'; result thumbnail loads. | static frame, elements move inside it | ground #000002 · #110f12 #232021 #807975 #6a5345 · drawn #827a76 #5e4b3f #ab7444 | — |
| #35 | 32.8–36.2s | data chart | Curved modern house renders zooming out into a mosaic of hundreds of thumbnails. | pull out 2%/s, picture drifts down | white, orange | fHom / 3D Printed Modern Hobbit Hole in / 3D Printed Mystical Beachfront / Natural Landscape / Theme Park Home / SIZE |
| #36 | 36.2–37.2s | data chart | Vitruvius UI grid of design cards, scrolling. | picture drifts up | white, orange | the customization / ef Home / 3D Printed Modern Hobbit Hole in / 3D Printed Mystical Beachfront / Hyper Modern G / Natural Landscape |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #29 26.0–29.3s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #30 29.3–30.5s · 1 events**

- Ground #000002; other main colours #110f12 #232021 #807975 #6a5345; drawn layer #827a76 #5e4b3f #ab7444
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 47%–53%, y 96%–100% · #0b090c · [crop](shots/shot_030_st_01.jpg)
- S2. never moves: shape / text block · x 40%–44%, y 99%–100% · #0b090c · [crop](shots/shot_030_st_02.jpg)
- [crop L1](shots/shot_030_ly_01.jpg) [crop L2](shots/shot_030_ly_02.jpg) · Continuous layer: 19% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 30.39–30.45s · top (x 0%–100%, y 4%–34%) · appears, instant · #6d624d · text “Mid-century modern home / SEND” · [crop](shots/shot_030_el_01.jpg)

**Motion #35 32.8–36.2s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #36 36.2–37.2s · 0 events**

- No element motion measured (still picture or only slight changes)

### Real material in the picture (the original files are needed)

16 shots, 19.02s (32%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **live footage** (whole frame): shots #6, #14, #16, #17, #21, #28, #34, #38, #40–#42, #45, #52, 13.4s in all
- **UI screenshot** (whole frame): shots #30, #35, #36, 5.6s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #6 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #14 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #16 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #21 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #28 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #34 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #38 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #42 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #45 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #52 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
