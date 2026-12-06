---
videomd: 1
part: remake
tokens: 12966
---

## Remake plan

### Step by step

This is a 3D / animation. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 10 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (clip from a film / series, live footage) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway, Elon Musk
3. **Generate**: 15 calls (40 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Live shots**: 13 shots to film yourself; camera and light under “Shoot” below
6. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
7. **Stills with moves**: swap in your images; the agent moves them the way the original does
8. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 14 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
9. **Edit**: follow the order and lengths in the shot list; the original has 65 shots at 1.3s each; 10 transitions under “Edit”
10. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
11. **Sound effects**: 7; place similar ones from a library at the times under “Sound”
12. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**33 3D render shots → 15 generation units, 15 MiniMax H3 / H3 Max calls; live action 13 shots → 1 scene, 2 camera setups; code render / screen capture 2 shots → 1 code project (2 parts); still-image move / static frame 2 shots → rebuilt locally; film / TV footage 15 shots → cut from the source**

### Generation units

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #2–#4 | 0.5–2.5s | generate 4s, trim to 2.0s | reference images |
| G2 | #6 | 3.5–4.3s | generate 4s, trim to 0.8s | reference images |
| G3 | #8, #10–#12 | 5.3–5.6s, 6.0–7.4s | generate 4s, trim to 1.7s | reference images |
| G4 | #13, #15 | 7.4–8.3s, 13.3–17.7s | generate 6s, trim to 5.3s | reference images |
| G5 | #17, #18 | 18.4–21.7s | generate 4s, trim to 3.3s | reference images |
| G6 | #19–#21 | 21.7–25.8s | generate 5s, trim to 4.1s | reference images |
| G7 | #30, #32 | 37.7–38.4s, 38.8–39.6s | generate 4s, trim to 1.5s | reference images |
| G8 | #37 | 45.9–48.0s | generate 4s, trim to 2.1s | reference images |
| G9 | #39 | 49.6–52.1s | generate 4s, trim to 2.5s | reference images |
| G10 | #43 | 55.0–55.7s | generate 4s, trim to 0.7s | reference images |
| G11 | #45, #46 | 57.5–59.1s | generate 4s, trim to 1.7s | reference images |
| G12 | #48 | 60.0–61.9s | generate 4s, trim to 1.9s | reference images |
| G13 | #53–#55 | 65.5–68.3s | generate 4s, trim to 2.8s | reference images |
| G14 | #58–#61 | 73.1–79.4s | generate 7s, trim to 6.3s | reference images |
| G15 | #62–#64 | 79.4–82.7s | generate 4s, trim to 3.3s | reference images |

**Why it is split this way**

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the text label, styled text on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

**Frames to make first (33)**

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #2 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_002_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot002.png` |
| #3 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_003_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot003.png` |
| #4 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_004_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot004.png` |
| #6 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_006_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot006.png` |
| #8 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_008_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot008.png` |
| #10 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_010_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot010.png` |
| #11 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_011_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot011.png` |
| #12 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_012_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot012.png` |
| #13 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_013_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot013.png` |
| #15 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_015_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot015.png` |
| #17 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_017_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot017.png` |
| #18 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_018_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot018.png` |
| #19 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_019_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot019.png` |
| #20 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_020_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot020.png` |
| #21 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_021_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot021.png` |
| #30 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_030_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot030.png` |
| #32 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_032_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot032.png` |
| #37 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_037_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot037.png` |
| #39 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_039_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot039.png` |
| #43 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_043_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot043.png` |
| #45 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_045_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot045.png` |
| #46 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_046_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot046.png` |
| #48 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_048_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot048.png` |
| #53 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_053_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot053.png` |
| #54 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_054_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot054.png` |
| #55 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_055_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot055.png` |
| #58 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_058_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot058.png` |
| #59 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_059_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot059.png` |
| #60 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_060_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot060.png` |
| #61 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_061_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot061.png` |
| #62 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_062_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot062.png` |
| #63 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_063_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot063.png` |
| #64 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_064_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot064.png` |

- **#2 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. medium shot, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: White 3D slabs (Terafab building modules) on a black grid floor, slow push. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#3 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen. Top half: Aerial render of the Terafab campus: long blue roofed halls beside a lake at dusk. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#4 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen. Top half: Dark cloudy render of a long space-station-like Terafab structure seen from above. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#6 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera push-in. Full-frame b-roll: Low driving shot along a road to a glowing TERAFAB sign under an arch (concept render); small circular Kallaway cam in the top-left corner; small white caption
- **#8 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame. Full-frame b-roll: Planet limb and a gantry in black space (render); small circular Kallaway cam in the top-left corner; small white caption
- **#10 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame. Full-frame b-roll: Angular white structure on the moon horizon, pan; small circular Kallaway cam in the top-left corner; small white caption
- **#11 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera push-in. Full-frame b-roll: Red and black abstract machine detail, motion blur; small circular Kallaway cam in the top-left corner; small white caption
- **#12 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera pan / track. Full-frame b-roll: Close render of a chip package on black, title "this project"; small circular Kallaway cam in the top-left corner; small white caption
- **#13 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera pull-out. Full-frame b-roll: Moon over star-field particles, caption "actually is"; small circular Kallaway cam in the top-left corner; small white caption
- **#15 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera pull-out. Full-frame b-roll: Long glossy fab corridor in perspective with big text "700 / 1700 football fields long" in a sans plus italic serif; small circular Kallaway cam in the top-left corner; small white caption
- **#17 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: Terafab render from road level at dusk. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#18 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Split screen. Top half: Aerial Terafab campus render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#19 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen. Top half: Chrome 3D letters "MASTER" (title card). Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#20 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Split screen. Top half: Black glossy plate, abstract chip. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#21 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: Wireframe-lit aerial of the Terafab complex. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#30 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the right of the frame, camera push-in. Full-frame b-roll with no host on screen: Astronaut in a SpaceX suit (promo footage), caption "SpaceX"
- **#32 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Full-frame b-roll with no host on screen: Tesla Optimus humanoid robot against a dark workshop
- **#37 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen. Top half: Dark scene with a faint Tesla wordmark. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#39 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: Aerial Terafab campus render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#43 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: Black humanoid robot hand render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#45 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen. Top half: Road to the TERAFAB sign, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#46 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: Terafab at night with city lights, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#48 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen. Top half: Wide schematic aerial of the Terafab, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#53 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: Glossy black server tray opening, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#54 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen. Top half: Stacked white server modules, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#55 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: Dark abstract orbital-data logo mark. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#58 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Full-frame b-roll with no host on screen: Gold-cream chip floorplan in a rounded panel, slow move
- **#59 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject centred in frame, camera pan / track. Full-frame b-roll with no host on screen: Dense rows of server racks in a rounded panel
- **#60 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject centred in frame, camera pan / track. Full-frame b-roll with no host on screen: Dark stacked server tray, rounded panel
- **#61 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the upper right of the frame, camera push-in. Full-frame b-roll with no host on screen: Rack equipment close-up, rounded panel
- **#62 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject centred in frame, camera push-in. Full-frame b-roll with no host on screen: White floating slabs (data-centre modules) on black
- **#63 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium shot, subject in the upper middle of the frame, camera pull-out. Full-frame b-roll with no host on screen: Server modules in a dark frame, push
- **#64 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject centred in frame, camera pan / track. Full-frame b-roll with no host on screen: A single satellite-like pole/panel in black space

**G1 · shots #2–#4 · 2.0s**

- reference images: source frames of shots #2, #3, #4 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: White 3D slabs (Terafab building modules) on a black grid floor, slow push. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
[Shot 2] At 00:00.626, the camera cuts to: Split screen. Top half: Aerial render of the Terafab campus: long blue roofed halls beside a lake at dusk. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 2>)
[Shot 3] At 00:01.293, the camera cuts to: Split screen. Top half: Dark cloudy render of a long space-station-like Terafab structure seen from above. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · shots #6 · 0.8s**

- reference images: source frames of shots #6 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-frame b-roll: Low driving shot along a road to a glowing TERAFAB sign under an arch (concept render); small circular Kallaway cam in the top-left corner; small white caption. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · shots #8, #10–#12 · 1.7s**

- reference images: source frames of shots #8, #10, #11, #12 (subtitles erased)

- these shots are separated by inserts in the cut: generate them together and put the inserts back in the edit

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-frame b-roll: Planet limb and a gantry in black space (render); small circular Kallaway cam in the top-left corner; small white caption. (composition: <Picture 1>)
[Shot 2] At 00:00.292, the camera cuts to: Full-frame b-roll: Angular white structure on the moon horizon, pan; small circular Kallaway cam in the top-left corner; small white caption. (composition: <Picture 2>)
[Shot 3] At 00:00.626, the camera cuts to: Full-frame b-roll: Red and black abstract machine detail, motion blur; small circular Kallaway cam in the top-left corner; small white caption. (composition: <Picture 3>)
[Shot 4] At 00:01.001, the camera cuts to: Full-frame b-roll: Close render of a chip package on black, title "this project"; small circular Kallaway cam in the top-left corner; small white caption. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · shots #13, #15 · 5.3s**

- reference images: source frames of shots #13, #15 (subtitles erased)

- these shots are separated by inserts in the cut: generate them together and put the inserts back in the edit

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-frame b-roll: Moon over star-field particles, caption "actually is"; small circular Kallaway cam in the top-left corner; small white caption. (composition: <Picture 1>)
[Shot 2] At 00:00.876, the camera cuts to: Full-frame b-roll: Long glossy fab corridor in perspective with big text "700 / 1700 football fields long" in a sans plus italic serif; small circular Kallaway cam in the top-left corner; small white caption. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G5 · shots #17, #18 · 3.3s**

- reference images: source frames of shots #17, #18 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Terafab render from road level at dusk. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
[Shot 2] At 00:01.543, the camera cuts to: Split screen. Top half: Aerial Terafab campus render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G6 · shots #19–#21 · 4.1s**

- reference images: source frames of shots #19, #20, #21 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Chrome 3D letters "MASTER" (title card). Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
[Shot 2] At 00:01.210, the camera cuts to: Split screen. Top half: Black glossy plate, abstract chip. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 2>)
[Shot 3] At 00:01.919, the camera cuts to: Split screen. Top half: Wireframe-lit aerial of the Terafab complex. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G7 · shots #30, #32 · 1.5s**

- reference images: source frames of shots #30, #32 (subtitles erased)

- these shots are separated by inserts in the cut: generate them together and put the inserts back in the edit

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-frame b-roll with no host on screen: Astronaut in a SpaceX suit (promo footage), caption "SpaceX". (composition: <Picture 1>)
[Shot 2] At 00:00.751, the camera cuts to: Full-frame b-roll with no host on screen: Tesla Optimus humanoid robot against a dark workshop. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G8 · shots #37 · 2.1s**

- reference images: source frames of shots #37 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Dark scene with a faint Tesla wordmark. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G9 · shots #39 · 2.5s**

- reference images: source frames of shots #39 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Aerial Terafab campus render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G10 · shots #43 · 0.7s**

- reference images: source frames of shots #43 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Black humanoid robot hand render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G11 · shots #45, #46 · 1.7s**

- reference images: source frames of shots #45, #46 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Road to the TERAFAB sign, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
[Shot 2] At 00:00.584, the camera cuts to: Split screen. Top half: Terafab at night with city lights, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G12 · shots #48 · 1.9s**

- reference images: source frames of shots #48 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Wide schematic aerial of the Terafab, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G13 · shots #53–#55 · 2.8s**

- reference images: source frames of shots #53, #54, #55 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Glossy black server tray opening, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
[Shot 2] At 00:01.251, the camera cuts to: Split screen. Top half: Stacked white server modules, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 2>)
[Shot 3] At 00:01.752, the camera cuts to: Split screen. Top half: Dark abstract orbital-data logo mark. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G14 · shots #58–#61 · 6.3s**

- reference images: source frames of shots #58, #59, #60, #61 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-frame b-roll with no host on screen: Gold-cream chip floorplan in a rounded panel, slow move. (composition: <Picture 1>)
[Shot 2] At 00:03.337, the camera cuts to: Full-frame b-roll with no host on screen: Dense rows of server racks in a rounded panel. (composition: <Picture 2>)
[Shot 3] At 00:03.879, the camera cuts to: Full-frame b-roll with no host on screen: Dark stacked server tray, rounded panel. (composition: <Picture 3>)
[Shot 4] At 00:04.713, the camera cuts to: Full-frame b-roll with no host on screen: Rack equipment close-up, rounded panel. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G15 · shots #62–#64 · 3.3s**

- reference images: source frames of shots #62, #63, #64 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-frame b-roll with no host on screen: White floating slabs (data-centre modules) on black. (composition: <Picture 1>)
[Shot 2] At 00:01.627, the camera cuts to: Full-frame b-roll with no host on screen: Server modules in a dark frame, push. (composition: <Picture 2>)
[Shot 3] At 00:02.294, the camera cuts to: Full-frame b-roll with no host on screen: A single satellite-like pole/panel in black space. (composition: <Picture 3>)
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

**S1**: shots #5, #7, #16, #22, #25, #33, #35, #38, #44, #47, #52, #56, #65 (18.06s on screen); home studio, dark, lamps, cyan strip
- Lighting: soft key plus coloured practicals in a dark room
- Setup close-up · handheld · pan / track/push-in/static: shots #5, #16, #25, #44, 5.55s on screen, shoot about 13.5s
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in: shots #7, #22, #33, #35, #38, #47, #52, #56, #65, 12.51s on screen, shoot about 30.5s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #14 (8.3–13.3s)
- Part 2: shots #31 (38.4–38.8s)

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- UI / document: HTML / CSS cards and layout matched to the frame (radius, shadow, type sizes), elements enter with spring(); a real UI can be screen-recorded

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #14 | 8.3–13.3s | UI / document | Split screen. Top half: Dark Manhattan map with a red Terafab footprint box dragged over Midtown by a cursor, labelled boroughs (Upper West Side, Harlem, Midtown, Central Park). Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. | push in 1%/s | blue, white, green | KITH / HARLEM / MORNINGSIDE/HEIGHTS / INWOOD / THE / WASHINGTON HEIGHTS |
| #31 | 38.4–38.8s | UI / document | Full-frame b-roll with no host on screen: White card with a typing cursor spelling "Grok" and a grey pill label. | picture drifts left | ground #fcfcfc · #000204 #b7b7b7 · drawn #010101 #605f5f #383838 #a09f9f | Grok/ / Grok |

**Picture scenes** (a new scene whenever what is drawn moves or changes shape as a whole inside a shot. `frames/` holds first / middle / last full-size frames per scene, `scene_XX_layer.png` the drawn layer of the middle frame (background and text removed, alpha by how strongly it stands out), `frames/points/scene_XX.json` samples of that layer, one `x y r g b a` per row with x, y in 0–1. Place particles, trace lines or redraw shapes from these instead of guessing from a description. `track` in `frames/scenes.json` follows the layer's centre and spread over time)

| Scene | Shot | Time | Ground | Background glow | Drawn colours | Pieces | Area (x0 y0 x1 y1) | Motion |
|---|---|---|---|---|---|---|---|---|
| scene_03 | #31 | 38.4–38.8s | #fefefe | #b8b8b8, centre (0.45, 0.50), radius 0.22 | #a4a4a3 #090909 | 2 | 0.02 1.00 0.90 1.00 | — |

When built, score it with `rea-video compare original remake --scenes frames/scenes.json -o dir` (each side's drawn layer is taken against its own ground, so a new ground colour still compares) and fix the lowest-scoring scenes first, from `compare_worst.jpg`.

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #14 8.3–13.3s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #31 38.4–38.8s · 3 events**

- Ground #fcfcfc; other main colours #000204 #b7b7b7; drawn layer #010101 #605f5f #383838 #a09f9f
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 43%–57%, y 60%–64% · #5d5d5d · text “Grok” · [crop](shots/shot_031_st_01.jpg)
- S2. never moves: horizontal line · x 0%–91%, y 99%–100% · #7d7d7d · [crop](shots/shot_031_st_02.jpg)
- [crop L1](shots/shot_031_ly_01.jpg) [crop L2](shots/shot_031_ly_02.jpg) · Continuous layer: 3% of the frame moves through the whole shot (x 20%–62%, y 41%–56%), e.g. drifting gradients, particle flow, breathing glow
1. 38.48–38.75s · middle (x 42%–87%, y 40%–57%) · changes, moves rightward, ease-in · #262626 · text “Grok|” · [crop](shots/shot_031_el_01.jpg)
2. 38.48–38.61s · middle (x 36%–60%, y 40%–45%) · disappears, moves rightward, instant · #000000 · [crop](shots/shot_031_el_02.jpg)
3. 38.61–38.75s · middle left (x 11%–27%, y 41%–56%) · changes, moves leftward, instant · #434343 · [crop](shots/shot_031_el_03.jpg)

### Local rebuild

- #9 still image + pan/zoom 0.4s; #57 still image + pan/zoom 2.5s: one image + the measured zoom / pan parameters, rendered straight from ffmpeg

### Film / TV source

- These shots are cut from existing films or series: find the same clips in the source and cut them; rights belong to the studio and commercial use needs a licence. Without the source, shoot them yourself with the same shot size, camera setup and lighting, or approximate them with AI

- 0.0–0.5s 1 shot
- 28.0–30.0s 2 shots
- 32.2–37.7s 4 shots
- 41.0–43.0s 1 shot
- 43.8–45.9s 1 shot
- 52.1–55.0s 3 shots
- 61.9–64.4s 3 shots

### Real material in the picture (the original files are needed)

28 shots, 35.66s (42%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **clip from a film / series** (whole frame): shots #1, #23, #24, #26–#29, #34, #36, #40–#42, #49–#51, 17.6s in all
- **live footage** (whole frame): shots #5, #7, #16, #22, #25, #33, #35, #38, #44, #47, #52, #56, #65, 18.1s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

**all 13 shots**

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #5 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #7 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #16 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #22 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #25 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #33 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #35 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #38 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #44 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #47 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #52 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #56 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #65 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
