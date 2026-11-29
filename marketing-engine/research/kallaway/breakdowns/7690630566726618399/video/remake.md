---
videomd: 1
part: remake
tokens: 13459
---

## Remake plan

### Step by step

This is a talking head. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 5 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (screen recording, UI screenshot) needs the original files, listed under “What to prepare”
3. **Shoot**: 5 scenes, shoot each scene in one go; phone held vertical, mostly close-up; light: night / low-light ambient, no dedicated fill — the key is whatever is there (street lamps, signs, ceiling lights, screens), phone night / portrait mode; use a street lamp or sign as the key, subject just off-axis below it; grade: natural (close to the original colours) (setups under “Shoot”)
4. **Generate**: 10 calls (34 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
5. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
6. **Voice**: the original is human recording; record it yourself or use TTS; 13 lines with their pace in the script table under “Sound”
7. **Edit**: follow the order and lengths in the shot list; the original has 54 shots at 2.2s each; 5 transitions under “Edit”
8. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
9. **Music**: find a track at the same tempo and mood (source: to confirm, about 191 BPM, F major)
10. **Sound effects**: 8; place similar ones from a library at the times under “Sound”
11. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**13 3D render shots + 4 AI video shots → 10 generation units, 10 MiniMax H3 / H3 Max calls; live action 27 shots → 5 scenes, 10 camera setups; code render / screen capture 10 shots → 1 code project (8 parts)**

### Generation units

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #1, #2 | 0.0–4.5s | 4.5s | reference images |
| G2 | #6 | 9.9–12.5s | generate 4s, trim to 2.6s | reference images |
| G3 | #10 | 16.8–17.3s | generate 4s, trim to 0.5s | reference images |
| G4 | #14 | 23.9–25.8s | generate 4s, trim to 1.9s | reference images |
| G5 | #18, #20 | 30.9–32.7s, 36.0–42.4s | generate 9s, trim to 8.2s | reference images |
| G6 | #28 | 62.6–64.0s | generate 4s, trim to 1.5s | reference images |
| G7 | #30 | 65.6–67.1s | generate 4s, trim to 1.5s | reference images |
| G8 | #43–#46 | 96.0–103.6s | 7.6s | reference images |
| G9 | #47–#49 | 103.6–108.9s | generate 6s, trim to 5.3s | reference images |
| G10 | #52 | 113.4–114.1s | generate 4s, trim to 0.7s | reference images |

**Why it is split this way**

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; the voice was recorded by a person: record it separately and mix it in rather than having the video model speak, so copy and timing stay editable
- Packaging: the text label, subtitle, styled text on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

**Frames to make first (17)**

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #1 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_001_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot001.png` |
| #2 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_002_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot002.png` |
| #6 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_006_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot006.png` |
| #10 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_010_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot010.png` |
| #14 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_014_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot014.png` |
| #18 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_018_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot018.png` |
| #20 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_020_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot020.png` |
| #28 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_028_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot028.png` |
| #30 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_030_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot030.png` |
| #43 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_043_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot043.png` |
| #44 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_044_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot044.png` |
| #45 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_045_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot045.png` |
| #46 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_046_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot046.png` |
| #47 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_047_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot047.png` |
| #48 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_048_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot048.png` |
| #49 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_049_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot049.png` |
| #52 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway (shown as "Kyle" in Gemini look and outfit); `shots/shot_052_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot052.png` |

- **#1 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half Gemini Live "Ask away, Kyle!" screen with red label "GEMINI LIVE FOR CREATORS" popping in at 1.0s
- **#2 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Static white card with the Gemini then Gemini Live wordmark swapping in, over the on-camera bottom half; caption "in Gemini Live."
- **#6 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Phone screen recording of Gemini Live on a red-blue gradient with a rounded device frame; bottom half Kallaway
- **#10 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: "Gym Feedback" XLSX attachment and a typed prompt "Analyze this feedback from my 200 gym members. What is the #1 thing they a..."
- **#14 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium shot, subject in the lower middle of the frame. Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gemini Live "Ask away, Kyle!" idle screen
- **#18 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gemini Live "Ask away, Kyle!" with Gemini sparkle
- **#20 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gemini output scrolling text (campaign deliverables, YouTube channel analysis)
- **#28 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Dark title card "Data-Enabled Creativity" in serif italic over the bottom talking head; label "Data-Enabled"
- **#30 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: YouTube Studio style analytics screen with revenue figures and a Kallaway billboard-like graphic
- **#43 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gemini workflow summary: scan Gmail for brand partnership communications, daily at 9:00 AM EDT
- **#44 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gemini "Automated Script Repurposing Workflow" setup card with Open button
- **#45 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. close-up, subject in the upper middle of the frame, camera push-in. Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Email about a damaged Terrazzo planter refund (Gmail)
- **#46 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gym Feedback XLSX with typed prompt (repeat of shot 10)
- **#47 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gemini screen with Gym Feedback attachment, typed prompt
- **#48 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Gradient background with floating doc card, caption "it has all"
- **#49 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Campaign Content Playbook doc with cursor (repeat of shot 26)
- **#52 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Dark UI widget: weather 68 degrees and "Ask Gemini" Video / Live buttons

**G1 · shots #1, #2 · 4.5s**

- reference images: source frames of shots #1, #2 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half Gemini Live "Ask away, Kyle!" screen with red label "GEMINI LIVE FOR CREATORS" popping in at 1.0s. (composition: <Picture 1>)
[Shot 2] At 00:03.337, the camera cuts to: Static white card with the Gemini then Gemini Live wordmark swapping in, over the on-camera bottom half; caption "in Gemini Live." (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · shots #6 · 2.6s**

- reference images: source frames of shots #6 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Phone screen recording of Gemini Live on a red-blue gradient with a rounded device frame; bottom half Kallaway. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · shots #10 · 0.5s**

- reference images: source frames of shots #10 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: "Gym Feedback" XLSX attachment and a typed prompt "Analyze this feedback from my 200 gym members. What is the #1 thing they a..." (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · shots #14 · 1.9s**

- reference images: source frames of shots #14 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gemini Live "Ask away, Kyle!" idle screen (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G5 · shots #18, #20 · 8.2s**

- reference images: source frames of shots #18, #20 (subtitles erased)

- these shots are separated by inserts in the cut: generate them together and put the inserts back in the edit

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gemini Live "Ask away, Kyle!" with Gemini sparkle (composition: <Picture 1>)
[Shot 2] At 00:01.793, the camera cuts to: Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gemini output scrolling text (campaign deliverables, YouTube channel analysis) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G6 · shots #28 · 1.5s**

- reference images: source frames of shots #28 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Dark title card "Data-Enabled Creativity" in serif italic over the bottom talking head; label "Data-Enabled". (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G7 · shots #30 · 1.5s**

- reference images: source frames of shots #30 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: YouTube Studio style analytics screen with revenue figures and a Kallaway billboard-like graphic (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G8 · shots #43–#46 · 7.6s**

- reference images: source frames of shots #43, #44, #45, #46 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gemini workflow summary: scan Gmail for brand partnership communications, daily at 9:00 AM EDT (composition: <Picture 1>)
[Shot 2] At 00:02.044, the camera cuts to: Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gemini "Automated Script Repurposing Workflow" setup card with Open button (composition: <Picture 2>)
[Shot 3] At 00:02.711, the camera cuts to: Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Email about a damaged Terrazzo planter refund (Gmail) (composition: <Picture 3>)
[Shot 4] At 00:04.922, the camera cuts to: Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gym Feedback XLSX with typed prompt (repeat of shot 10) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G9 · shots #47–#49 · 5.3s**

- reference images: source frames of shots #47, #48, #49 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gemini screen with Gym Feedback attachment, typed prompt (composition: <Picture 1>)
[Shot 2] At 00:00.709, the camera cuts to: Gradient background with floating doc card, caption "it has all". (composition: <Picture 2>)
[Shot 3] At 00:02.044, the camera cuts to: Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Campaign Content Playbook doc with cursor (repeat of shot 26) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G10 · shots #52 · 0.7s**

- reference images: source frames of shots #52 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Dark UI widget: weather 68 degrees and "Ask Gemini" Video / Live buttons. (composition: <Picture 1>)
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

**S1**: shots #3, #5, #12, #17, #21, #22, #24, #27, #29, #32–#34, #37, #39–#42, #50, #51, #53, #54 (43.05s on screen); Full-screen close-up of Kallaway talking to camera, handheld selfie-style, one word on screen caption "there's".
- Lighting: coloured ambient light (RGB lights / neon), key light frame left, warm (about 3000–4000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in: shots #21, #33, #40, #42, #51, 12.26s on screen, shoot about 22.3s
- Setup medium close-up · fixed camera (tripod / mount / on the desk) · static: shots #53, 2.21s on screen, shoot about 4.2s
- Setup close-up · handheld · static: shots #3, 1.08s on screen, shoot about 3.1s
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in/static: shots #5, #12, #22, #24, #27, #29, #32, #34, #39, #41, #50, #54, 24.78s on screen, shoot about 48.8s
- Setup close-up · fixed camera (tripod / mount / on the desk) · static: shots #17, #37, 2.71s on screen, shoot about 6.7s

**S2**: shots #4 (1.17s on screen); Full-screen outdoor shot of Kallaway in a city park or street (Hudson-river skyline, brick wall) holding a phone to his mouth and talking to Gemini Live; word caption "not".
- Setup medium shot · moving camera (gimbal / handheld pan) · push-in: shots #4, 1.17s on screen, shoot about 3.2s

**S3**: shots #7, #15, #35 (6.84s on screen); Full-screen outdoor shot of Kallaway in a city park or street (Hudson-river skyline, brick wall) holding a phone to his mouth and talking to Gemini Live; word caption "your personal".
- Setup medium shot · moving camera (gimbal / handheld pan) · pan / track: shots #35, 2.25s on screen, shoot about 4.3s
- Setup medium close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out: shots #7, #15, 4.59s on screen, shoot about 8.6s

**S4**: shots #13 (4.75s on screen); Full-screen outdoor shot of Kallaway in a city park or street (Hudson-river skyline, brick wall) holding a phone to his mouth and talking to Gemini Live; word caption "I used".
- Lighting: night / low-light ambient, no dedicated fill, key light frame left, three-quarter front, cool (daylight / cool-white LED)
- Setup medium close-up · moving camera (gimbal / handheld pan) · push-in: shots #13, 4.75s on screen, shoot about 6.8s

**S5**: shots #23 (5.25s on screen); Full-screen Kallaway indoors in a bright kitchen/loft holding a phone, caption "automatically".
- Lighting: three-quarter key + fill (standard set-up), key light frame left, three-quarter front, neutral (about 5000K)
- Setup medium shot · moving camera (gimbal / handheld pan) · static: shots #23, 5.25s on screen, shoot about 7.3s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #8, #9 (14.4–16.8s); #8, #9 use real screen recordings
- Part 2: shots #11 (17.3–18.6s); #11 use real screen recordings
- Part 3: shots #16 (28.5–30.2s); #16 use real screen recordings
- Part 4: shots #19 (32.7–36.0s); #19 use real screen recordings
- Part 5: shots #25, #26 (56.5–61.6s); #26 use real screen recordings
- Part 6: shots #31 (67.1–69.7s)
- Part 7: shots #36 (77.7–80.3s); #36 use real screen recordings
- Part 8: shots #38 (82.2–87.2s); #38 use real screen recordings

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- UI / document: HTML / CSS cards and layout matched to the frame (radius, shadow, type sizes), elements enter with spring(); a real UI can be screen-recorded
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()
- particles / point cloud: Three.js particle system (points sampled on the target shape, morph between shapes, bloom), rendered frame by frame with @remotion/three
- gradients / colour fields: CSS linear / radial gradients, or a few large circles with filter: blur() drifting slowly; glass cards with backdrop-filter
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame

Particle shots: what shape the particles form in each shot and how it moves decides whether the remake works; chapter cards, labels and counters go in an HTML layer on top. Build shot by shot from the table below, not one shared background.

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #8 | 14.4–15.4s | UI / document | Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Google Doc "CleanClean product launch proposal" over a plant image | pull out 16%/s, picture drifts right | white | Supervise closely, interrupt when needed. / an product launch proposal # / View Insert Format Tools ExtensionsHelp / 100% / Normal text  / Arial |
| #9 | 15.4–16.8s | data chart | Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gemini upload-sources dialog (drag and drop files) with a Drive file card | static frame, elements move inside it | white, orange | Supervise closely, interrupt when needed. / Tanaka Hiroki / Upload sources / Drag / CleanClean I New product la.... / pload |
| #11 | 17.3–18.6s | data chart | Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gmail email draft being composed | pull out 18%/s, picture drifts right, rotates | ground #e7f1f7 · #0e0c0f #f9fcfd #262223 #7c6f69 · drawn #0e0b0c #211d1d #f7fafb #979fab | Supervise closely, interrupt when needed. / As / Return Request: Damaged Terrazzo Planter / cc bcc  / support@glazeco.net / cc bcc |
| #16 | 28.5–30.2s | data chart | Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Gemini workflow prompt "Create a daily workflow to scan Gmail for brand partnership communications..." on dark UI | picture drifts up | ground #e42b24 · #000204 #46484d #a3071c #282425 · drawn #010101 #dc282b #89788d #c6c5c5 | Automated Brand Partnership / Workhbwasimulationy & Content L / architecture: |
| #19 | 32.7–36.0s | particles / point cloud | Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Long Gemini output: workspace setup, Drive folder, master strategy doc, YouTube channel analysis | static frame, elements move inside it | ground #000002 · #181a19 #5a5b5c #2f2f34 #454649 · drawn #78747c #cecece #192026 #d62427 | Automated Brand Partnership / iWarktlowSimlation detected an / partnership inquiry from Acme Co:. / iWarktlowSimlation detected / Contact: Sarah Jenkins, VP of P / (sarah.jenkins@acmeco.io) |
| #25 | 56.5–57.8s | gradients / colour fields | Red-to-purple gradient with a small floating doc card (UI mockup) and caption "When I go". | static frame, elements move inside it | ground #bd2b44 · #5a4c7c #2a3666 #662b5a #f4f8f9 · drawn #fdfcfd #eff3f7 | — |
| #26 | 57.8–61.6s | data chart | Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Large white "Campaign Content Playbook" doc with a mouse cursor on a gradient background | picture drifts up | ground #27335f · #fafafa #cc2e3e #43537f #bcbabc · drawn #fdfdfd | Campaign Content Playbook / Campaign: [Brand Name] Partnership / Platform: Instagram Reels + YouTube Shorts / Primary Goal: Make the product fee like a meaningful shit, not an advertisement. / Primary Goal: Make the product feel like a meaningful shit, not an advertisement. / Winning Narrative Angles |
| #31 | 67.1–69.7s | vector shapes | Purple neon glowing question mark with the title "The 3 Core Hook Co..." on a dark card. | static frame, elements move inside it | purple, orange, white | other than the captions / Now |
| #36 | 77.7–80.3s | data chart | Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Phone Gemini chat: automated brand partnership invoice tracking workflow | push in 2%/s, picture drifts up | ground #000002 · #18191a #07213a #00375d #292929 · drawn #040304 #5a5c6a #dc3d3f #cccccb |  03:40 / 9:30 /  03:41 / Oring within the email system. / workflow for automat / I've analyzed the user's intent and explored tools,. |
| #38 | 82.2–87.2s | data chart | Split screen: Kallaway on camera in the bottom half (dark cap and black tee, dark studio with window and warm practical lights), top half screen recording: Phone Gemini chat: "I found several older script documents and story notes in your Drive..." idea repurposer | static frame, elements move inside it | ground #14171a · #000002 #575859 #31323e #917188 · drawn #010000 #787385 #d6d6d6 #d33744 | 9:35 /  00:51 / dscript documen /  00:52 / any old script documents  / any old script documents O |

**Picture scenes** (a new scene whenever what is drawn moves or changes shape as a whole inside a shot. `frames/` holds first / middle / last full-size frames per scene, `scene_XX_layer.png` the drawn layer of the middle frame (background and text removed, alpha by how strongly it stands out), `frames/points/scene_XX.json` samples of that layer, one `x y r g b a` per row with x, y in 0–1. Place particles, trace lines or redraw shapes from these instead of guessing from a description. `track` in `frames/scenes.json` follows the layer's centre and spread over time)

| Scene | Shot | Time | Ground | Background glow | Drawn colours | Pieces | Area (x0 y0 x1 y1) | Motion |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #16 | 28.5–30.2s | #711227 | #e42723, centre (0.58, 0.57), radius 0.54 | #010001 #dc3344 #6d6395 | 5 | 0.00 0.10 0.91 0.83 | zoom in 9%/s, turns anticlockwise 1.6°/s, pans (+0.9%, -3.7%)/s |
| scene_02 | #19 | 32.7–34.2s | #060017 | #2b2a2a, centre (0.47, 0.49), radius 0.55 | #115880 #836292 #d1394e | 7 | 0.00 0.18 0.05 0.99 | zoom in 29%/s, turns anticlockwise 1.7°/s, pans (-2.1%, -5.5%)/s, points wander |
| scene_03 | #19 | 34.2–36.0s | #000000 | #252525, centre (0.57, 0.48), radius 0.63 | #c4c4c4 #3b3b3b #808080 | 3 | 0.00 0.31 0.08 0.90 | morphs in from the last scene, zoom out 16%/s, turns clockwise 1.4°/s, pans (+3.8%, -8.9%)/s |
| scene_04 | #25 | 56.5–57.8s | #7a2d5d | #f5f4f5, centre (0.48, 0.41), radius 0.27 | #fcfdfd #09050a | 4 | 0.29 0.27 0.75 0.63 | zoom out 1%/s, pans (-1.8%, -2.0%)/s |
| scene_05 | #26 | 57.8–59.6s | #782c5c | #fefefe, centre (0.45, 0.50), radius 0.59 | #ffffff | 9 | 0.09 0.10 0.86 0.88 | pans (+0.6%, +0.0%)/s |
| scene_06 | #26 | 59.6–61.6s | #772e5e | #fefefe, centre (0.53, 0.49), radius 0.58 | #ffffff | 5 | 0.14 0.10 0.90 0.91 | morphs in from the last scene, zoom in 3%/s, turns anticlockwise 0.8°/s |
| scene_07 | #36 | 77.7–80.3s | #5c1937 | #010101, centre (0.55, 0.63), radius 0.65 | #d62e3d #010101 #757d9e | 38 | 0.00 0.00 0.15 0.93 | zoom out 2%/s, pans (-1.8%, -1.1%)/s |
| scene_08 | #38 | 82.2–85.5s | #5d1a3b | #010101, centre (0.64, 0.49), radius 0.56 | #d52d41 #020101 #755d8c | 7 | 0.00 0.01 0.08 0.97 | zoom in 18%/s, turns anticlockwise 3.9°/s, pans (+1.2%, -4.1%)/s, points wander |
| scene_09 | #38 | 85.5–87.2s | #202146 | #020203, centre (0.58, 0.59), radius 0.52 | #bc2c52 #536894 #000000 | 9 | 0.00 0.01 0.99 0.98 | morphs in from the last scene, pans (+1.2%, -2.0%)/s |

When built, score it with `rea-video compare original remake --scenes frames/scenes.json -o dir` (each side's drawn layer is taken against its own ground, so a new ground colour still compares) and fix the lowest-scoring scenes first, from `compare_worst.jpg`.

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #8 14.4–15.4s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #9 15.4–16.8s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #11 17.3–18.6s · 11 events**

- Ground #e7f1f7; other main colours #0e0c0f #f9fcfd #262223 #7c6f69; drawn layer #0e0b0c #211d1d #f7fafb #979fab
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 0%–100%, y 50%–100% · #0b090b · text “Send / Gmail, / Available to Al Pro and Ultra users in select” · [crop](shots/shot_011_st_01.jpg)
- S2. never moves: shape / text block · x 42%–47%, y 78%–79% · #ae7240 · [crop](shots/shot_011_st_02.jpg)
- [crop L1](shots/shot_011_ly_01.jpg) [crop L2](shots/shot_011_ly_02.jpg) · Continuous layer: 37% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 17.33–17.87s · top left (x 0%–47%, y 0%–10%) · changes, moves rightward, ease-in-out · #f0f6f9 · text “Return Request: Damaged Terrazzo Planter / support@glazeco.net” · [crop](shots/shot_011_el_01.jpg)
2. 17.33–17.87s · top right (x 82%–100%, y 10%–19%) · disappears, unfolds downward (draw-on / grow / wipe), ease-in-out · #e4f3fb · [crop](shots/shot_011_el_02.jpg)
3. 17.33–17.87s · top left (x 0%–9%, y 11%–21%) · disappears, moves rightward, ease-in · #eef5f7 · [crop](shots/shot_011_el_03.jpg)
4. 17.33–18.13s · top (x 36%–78%, y 16%–22%) · changes, moves leftward, ease-in-out · #fdfdfd · text “I'd like to request a refund and return this Terrazzo Planter (Order #99420) / According to your return policy, I am 9 days within the 30 day window. Please let me know / how to proceed with the return. I'm a huge fan of Glaze, but this is the second time.” · [crop](shots/shot_011_el_04.jpg)
5. 17.33–18.07s · top left (x 0%–16%, y 22%–29%) · disappears, moves rightward, ease-in-out · #c5cbca · [crop](shots/shot_011_el_05.jpg)
6. 17.33–17.87s · middle (x 0%–100%, y 24%–51%) · changes, moves rightward, ease-in · #fdfdfd · text “According to your return policy, I am 9 days within the 30 day window. Please let me know / how to proceed with the return. I'm a huge fan of Glaze, but this is the second time. / I've received an item that was damaged this year (see Return #367832).” · [crop](shots/shot_011_el_06.jpg)
7. 17.33–18.13s · middle (x 9%–91%, y 26%–45%) · changes, unfolds downward (draw-on / grow / wipe), ease-in-out · #fdfdfd · text “how to proceed with the return. I'm a huge fan of Glaze, but this is the second time. / I've received an item that was damaged this year (see Return #367832). / Thanks, Maya” · [crop](shots/shot_011_el_07.jpg)
8. 17.47–17.80s · top right (x 58%–100%, y 0%–9%) · changes, moves downward, ease-in · #f7fafc · text “cc bcc  / cc bcc” · [crop](shots/shot_011_el_08.jpg)
9. 17.47–18.07s · top (x 33%–84%, y 5%–14%) · changes, moves leftward, ease-in-out · #fdfdfd · text “cc bcc  / cc bcc” · [crop](shots/shot_011_el_09.jpg)
10. 17.60–18.00s · bottom right (x 64%–87%, y 64%–89%) · changes, moves downward, ease-in-out · #171417 · [crop](shots/shot_011_el_10.jpg)
11. 17.80–18.07s · bottom right (x 56%–84%, y 90%–100%) · changes, moves leftward, ease-in · #0f0c0f · [crop](shots/shot_011_el_11.jpg)

**Motion #16 28.5–30.2s · 0 events**

- Ground #e42b24; other main colours #000204 #46484d #a3071c #282425; drawn layer #010101 #dc282b #89788d #c6c5c5
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- [crop L1](shots/shot_016_ly_01.jpg) [crop L2](shots/shot_016_ly_02.jpg) · Continuous layer: 44% of the frame moves through the whole shot (x 4%–93%, y 10%–100%), e.g. drifting gradients, particle flow, breathing glow

**Motion #19 32.7–36.0s · 4 events**

- Ground #000002; other main colours #181a19 #5a5b5c #2f2f34 #454649; drawn layer #78747c #cecece #192026 #d62427
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- [crop L1](shots/shot_019_ly_01.jpg) [crop L2](shots/shot_019_ly_02.jpg) · Continuous layer: 59% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 32.81–34.81s · middle (x 22%–80%, y 21%–49%) · changes, moves leftward, linear · #000000 · text “Brand / Partner: Acme Co / (Acme Automation Inc./ acmeco.io) / Contact: Sarah Jenkins, VP of Partnerships” · [crop](shots/shot_019_el_01.jpg)
2. 32.81–35.27s · middle right (x 62%–84%, y 57%–64%) · appears, slides leftward, linear · #6c6c6c · text “autonomous workflow orchestr. / engine replacing multi-app softv / 1x Dedicated/Integrated Segr” · [crop](shots/shot_019_el_02.jpg)
3. 34.07–35.94s · bottom right (x 53%–100%, y 61%–75%) · changes, moves upward, linear · #2c2b2c · text “cross-posted to Instagram and TikTok. / 30-day paid digital whitelisting and / engine replacing multi-app softv” · [crop](shots/shot_019_el_03.jpg)
4. 35.47–35.94s · middle left (x 18%–31%, y 65%–69%) · appears, scales up, ease-in-out · #6f6f6f · [crop](shots/shot_019_el_04.jpg)

**Motion #25 56.5–57.8s (blur in) · 2 events**

- Ground #bd2b44; other main colours #5a4c7c #2a3666 #662b5a #f4f8f9; drawn layer #fdfcfd #eff3f7
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 80%–100%, y 47%–59% · #5f295d · [crop](shots/shot_025_st_01.jpg)
- S2. never moves: shape / text block · x 84%–100%, y 98%–100% · #002c5a · [crop](shots/shot_025_st_02.jpg)
- [crop L1](shots/shot_025_ly_01.jpg) [crop L2](shots/shot_025_ly_02.jpg) · Continuous layer: 25% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 56.54–56.87s · middle (x 24%–73%, y 25%–57%) · changes, moves leftward, ease-out · #fbfbfc · text “Campaign Content... / Campaign Content Playbook / Winning Narrative Angles” · [crop](shots/shot_025_el_01.jpg)
2. 56.67–57.21s · middle right (x 58%–100%, y 25%–69%) · changes, unfolds downward (draw-on / grow / wipe), ease-out · #a19aa0 · [crop](shots/shot_025_el_02.jpg)

**Motion #26 57.8–61.6s · 4 events**

- Ground #27335f; other main colours #fafafa #cc2e3e #43537f #bcbabc; drawn layer #fdfdfd
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 0%–87%, y 0%–25% · #d72d37 · text “Campaign Content Playbook / Campaign: [Brand Name] Partnership / Platform: Instagram Reels + YouTube Shorts” · [crop](shots/shot_026_st_01.jpg)
- S2. never moves: shape / text block · x 84%–100%, y 0%–22% · #98003c · [crop](shots/shot_026_st_02.jpg)
- S3. never moves: shape / text block · x 62%–80%, y 36%–39% · #fdfdfd · [crop](shots/shot_026_st_03.jpg)
- S4. never moves: vertical line · x 92%–100%, y 42%–90% · #482e60 · [crop](shots/shot_026_st_04.jpg)
- S5. never moves: shape / text block · x 71%–80%, y 49%–53% · #fdfdfd · [crop](shots/shot_026_st_05.jpg)
- S6. never moves: shape / text block · x 60%–80%, y 60%–72% · #fdfdfd · [crop](shots/shot_026_st_06.jpg)
- S7. never moves: shape / text block · x 64%–80%, y 79%–88% · #fdfdfd · [crop](shots/shot_026_st_07.jpg)
- S8. never moves: shape / text block · x 76%–100%, y 96%–100% · #033061 · [crop](shots/shot_026_st_08.jpg)
- [crop L1](shots/shot_026_ly_01.jpg) [crop L2](shots/shot_026_ly_02.jpg) · Continuous layer: 18% of the frame moves through the whole shot (x 9%–91%, y 5%–94%), e.g. drifting gradients, particle flow, breathing glow
1. 57.87–59.54s · top left (x 7%–33%, y 6%–19%) · changes, moves rightward, ease-in · #e4e4e4 · text “Campaign: [Brand Name] Partnership / Platform: Instagram Reels + YouTube Shorts / Winning Narrative Angles” · [crop](shots/shot_026_el_01.jpg)
2. 57.87–57.94s · middle right (x 69%–84%, y 12%–88%) · disappears, instant · #6b2144 · text “higger."” · [crop](shots/shot_026_el_02.jpg)
3. 59.27–60.87s · middle (x 31%–73%, y 60%–69%) · appears, slides rightward, linear · #c1c1c1 · text “ Here's where it gets interesting..... /  Think about what this actually means." /  Here's where it gets interesting...” · [crop](shots/shot_026_el_03.jpg)
4. 59.81–60.54s · bottom left (x 13%–18%, y 71%–87%) · appears, slides upward, ease-in-out · #5a517e · [crop](shots/shot_026_el_04.jpg)

**Motion #31 67.1–69.7s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #36 77.7–80.3s · 3 events**

- Ground #000002; other main colours #18191a #07213a #00375d #292929; drawn layer #040304 #5a5c6a #dc3d3f #cccccb
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- [crop L1](shots/shot_036_ly_01.jpg) [crop L2](shots/shot_036_ly_02.jpg) · Continuous layer: 60% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 79.19–79.93s · top (x 33%–84%, y 15%–19%) · appears, slides leftward, ease-in-out · #000000 · text “Google Workspace Search / Google Drive” · [crop](shots/shot_036_el_01.jpg)
2. 79.33–79.53s · bottom (x 27%–42%, y 91%–95%) · appears, linear · #002f52 · text “accessihle and readv for data retrieval.” · [crop](shots/shot_036_el_02.jpg)
3. 79.59–80.26s · middle (x 51%–78%, y 54%–55%) · appears, linear · #3a393a · text “partnership / I've identified relevant brand deal folders and am no.” · [crop](shots/shot_036_el_03.jpg)

**Motion #38 82.2–87.2s · 0 events**

- Ground #14171a; other main colours #000002 #575859 #31323e #917188; drawn layer #010000 #787385 #d6d6d6 #d33744
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 16%–20%, y 8%–12% · #000000 · text “9:35” · [crop](shots/shot_038_st_01.jpg)
- S2. never moves: shape / text block · x 76%–84%, y 28%–36% · #000000 · [crop](shots/shot_038_st_02.jpg)
- S3. never moves: shape / text block · x 71%–80%, y 71%–76% · #000000 · [crop](shots/shot_038_st_03.jpg)
- S4. never moves: shape / text block · x 82%–84%, y 71%–76% · #000000 · [crop](shots/shot_038_st_04.jpg)
- S5. never moves: shape / text block · x 73%–82%, y 78%–81% · #000000 · [crop](shots/shot_038_st_05.jpg)
- [crop L1](shots/shot_038_ly_01.jpg) [crop L2](shots/shot_038_ly_02.jpg) · Continuous layer: 39% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow

### Real material in the picture (the original files are needed)

46 shots, 105.77s (89%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **screen recording** (part of the frame): shots #1, #8–#11, #14, #16, #18–#20, #26, #36, #38, #43, #44, #46, #49, #52, 43.4s in all
- **live footage** (whole frame): shots #3–#5, #7, #12, #13, #15, #17, #21–#24, #27, #29, #32–#35, #37, #39–#42, #50, #51, #53, #54, 61.1s in all
- **UI screenshot** (whole frame): shots #8, #9, #11, #16, #19, #26, #36, #38, 20.1s in all
- **screen recording** (part of the frame x0% y0% w100% h50%): shots #9, 1.4s in all
- **screen recording** (part of the frame x12% y7% w78% h85%): shots #26, 3.8s in all
- **UI screenshot** (part of the frame x0% y0% w100% h48%): shots #46, #49, 6.0s in all
- **screen recording** (part of the frame x24% y9% w54% h38%): shots #48, 1.3s in all

### Reference material to prepare for the remake

These shots were generated or filmed; the items below appear in them and should be prepared as reference images / props for the remake (they are not embedded real pixels):

- **logo / brand reference**: shots #2, 1.2s in all
- **UI reference recording**: shots #6, #30, #45, #47, 7.0s in all
