# How this video was made: ai-video.mp4

**How it was made**: Mixed production: code / template render 67% + live action 26% + AI-generated video 5% + screen recording / screenshot 1% + 3D render 1%

- 37:19 · horizontal 16:9 · 198 shots, 11.3s each on average
- Confidence 100%, based on: tool measurements + AI assistant reviewed 198 shots + user corrections
- ⚠️ 22 points are uncertain, see “Open questions”

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## Production pipeline at a glance

| Stage | What this video uses | Remake approach |
|---|---|---|
| **Base picture** | code / template render 58 shots (67%), live action 113 shots (26%), AI-generated video 20 shots (5%), screen recording / screenshot 4 shots (1%), 3D render 3 shots (<1%); includes real material in 117 shots (27%) | filmed in 4 scenes; AI in 16 generations; screen recording / motion graphics in code |
| **Packaging** | 270 subtitle lines (bottom/middle/top, up to 18 rows): white text, line height 3.2%; entrance: hard in×185, scale pop×21, type-on×6, slide in×5, fade in×4; keywords change colour as they are spoken; styled text ×1 (large size, thick outline): ""A ph"; text label ×910 (8 of them follow an object): "VEO3 Prompt: A", "Prompt An astr", "Wan2.1", "Wan2.1-T2V-14B", "Prompt An astr", "IMAGE" …; Stickers / GIFs: static sticker / image ×3; SFX hits on: text label in ×1, subtitle in ×1; Placed by spoken line ×1 (with new wording they follow the line, not the old second): text label "IMAGE" → 0.0s into "IMAGE", on "image"; 20 persistent layers (unchanged across cuts: lay each on once for its span, not per shot): text label "Prompt An astr" 48.0–64.0s (2 spans), text label "Wan2.1-T2V-14B" 49.0–2066.5s (2 spans), text label ""A photo of a " 154.0–346.5s (2 spans), text label "Training" 176.0–541.0s (2 spans) … | export `packaging/subtitles.srt` for timeline alignment |
| **Sound** | voice（human recording）, 5 distinct effects (6 hits) | voice: record it yourself; effects: add from a library at the listed times |

## Content and structure

- The whole video's content was not analysed this time (needs AI image reading); subtitle text is under “Packaging layer”

- No narrative line this time (what each shot is doing in the story needs AI image reading); the “Picture” column of the shot list is a start

## Shot list

| # | Frame | Time | Picture | Camera | Made with |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 3.9s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:03.9 · 6.3s | Full-frame AI-generated clip (Wan 2.1 output): astronaut rid… | static | AI-generated video |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:10.2 · 18.3s | Manim-style code animation on black: 2D axes, spiral point c… | static (subject moves) | code / template render |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:28.5 · 5.4s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:33.8 · 8.7s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:42.5 · 4.6s | Presenter talking head: man in a dark T-shirt in front of bo… | static | live action |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:47.1 · 1.7s | Full-frame AI-generated clip (Wan 2.1 output): astronaut rid… | static | AI-generated video |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:48.9 · 11.9s | Code-rendered UI card on black: a "Prompt" text box and a "W… | static | AI-generated video |
| 9 | ![#9](shots/shot_009_first.jpg) | 1:00.8 · 2.0s | Code-rendered UI card on black: a "Prompt" text box and a "W… | static | AI-generated video |
| 10 | ![#10](shots/shot_010_first.jpg) | 1:02.8 · 2.0s | Code-rendered UI card on black: a "Prompt" text box and a "W… | static | AI-generated video |
| 11 | ![#11](shots/shot_011_first.jpg) | 1:04.8 · 4.4s | Code-rendered UI card on black: a "Prompt" text box and a "W… | static | AI-generated video |
| 12 | ![#12](shots/shot_012_first.jpg) | 1:09.2 · 4.9s | Code-rendered UI card on black: a "Prompt" text box and a "W… | static | AI-generated video |
| 13 | ![#13](shots/shot_013_first.jpg) | 1:14.1 · 10.7s | Screen capture: source code in a dark editor / YouTube chann… | static | screen recording / screenshot |
| 14 | ![#14](shots/shot_014_first.jpg) | 1:24.8 · 1.1s | Random noise video frames and partly denoised frames (diffus… | static | code / template render |
| 15 | ![#15](shots/shot_015_first.jpg) | 1:25.9 · 0.8s | Random noise video frames and partly denoised frames (diffus… | static | code / template render |
| 16 | ![#16](shots/shot_016_first.jpg) | 1:26.7 · 0.5s | Random noise video frames and partly denoised frames (diffus… | static | code / template render |
| 17 | ![#17](shots/shot_017_first.jpg) | 1:27.2 · 31.0s | Random noise video frames and partly denoised frames (diffus… | static | code / template render |
| 18 | ![#18](shots/shot_018_first.jpg) | 1:58.1 · 0.7s | Random noise video frames and partly denoised frames (diffus… | static | code / template render |
| 19 | ![#19](shots/shot_019_first.jpg) | 1:58.9 · 0.7s | Random noise video frames and partly denoised frames (diffus… | static | code / template render |
| 20 | ![#20](shots/shot_020_first.jpg) | 1:59.5 · 0.4s | Random noise video frames and partly denoised frames (diffus… | static | code / template render |
| 21 | ![#21](shots/shot_021_first.jpg) | 1:59.9 · 1.0s | Random noise video frames and partly denoised frames (diffus… | static | code / template render |
| 22 | ![#22](shots/shot_022_first.jpg) | 2:00.9 · 1.3s | Random noise video frames and partly denoised frames (diffus… | static | code / template render |
| 23 | ![#23](shots/shot_023_first.jpg) | 2:02.3 · 1.3s | Full-frame AI-generated clip (Wan 2.1 output): astronaut rid… | static | AI-generated video |
| 24 | ![#24](shots/shot_024_first.jpg) | 2:03.6 · 8.5s | Full-frame AI-generated clip (Wan 2.1 output): astronaut rid… | static | AI-generated video |
| 25 | ![#25](shots/shot_025_first.jpg) | 2:12.1 · 10.2s | Presenter talking head: man in a dark T-shirt in front of bo… | static | live action |
| 26 | ![#26](shots/shot_026_first.jpg) | 2:22.3 · 0.7s | Manim-style code animation on black: 2D axes, spiral point c… | smooth move | code / template render |
| 27 | ![#27](shots/shot_027_first.jpg) | 2:23.0 · 5.7s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 28 | ![#28](shots/shot_028_first.jpg) | 2:28.7 · 2.0s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 29 | ![#29](shots/shot_029_first.jpg) | 2:30.6 · 4.2s | Overhead camera on a wooden desk: printed research papers, p… | smooth move | live action |
| 30 | ![#30](shots/shot_030_first.jpg) | 2:34.9 · 8.1s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 31 | ![#31](shots/shot_031_first.jpg) | 2:42.9 · 7.2s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 32 | ![#32](shots/shot_032_first.jpg) | 2:50.1 · 6.7s | Overhead camera on a wooden desk: printed research papers, p… | smooth move | live action |
| 33 | ![#33](shots/shot_033_first.jpg) | 2:56.8 · 5.0s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 34 | ![#34](shots/shot_034_first.jpg) | 3:01.8 · 1.2s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 35 | ![#35](shots/shot_035_first.jpg) | 3:03.0 · 2.9s | Overhead camera on a wooden desk: printed research papers, p… | smooth move | live action |
| 36 | ![#36](shots/shot_036_first.jpg) | 3:06.0 · 3.8s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 37 | ![#37](shots/shot_037_first.jpg) | 3:09.7 · 9.5s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 38 | ![#38](shots/shot_038_first.jpg) | 3:19.2 · 12.0s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 39 | ![#39](shots/shot_039_first.jpg) | 3:31.2 · 6.1s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 40 | ![#40](shots/shot_040_first.jpg) | 3:37.2 · 0.8s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 41 | ![#41](shots/shot_041_first.jpg) | 3:38.0 · 4.6s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 42 | ![#42](shots/shot_042_first.jpg) | 3:42.6 · 0.6s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 43 | ![#43](shots/shot_043_first.jpg) | 3:43.2 · 12.8s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 44 | ![#44](shots/shot_044_first.jpg) | 3:56.1 · 0.6s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 45 | ![#45](shots/shot_045_first.jpg) | 3:56.7 · 0.3s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 46 | ![#46](shots/shot_046_first.jpg) | 3:57.0 · 0.6s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 47 | ![#47](shots/shot_047_first.jpg) | 3:57.6 · 11.0s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 48 | ![#48](shots/shot_048_first.jpg) | 4:08.5 · 0.3s | Overhead camera on a wooden desk: printed research papers, p… | static (subject moves) | live action |
| 49 | ![#49](shots/shot_049_first.jpg) | 4:08.9 · 0.1s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 50 | ![#50](shots/shot_050_first.jpg) | 4:09.0 · 1.0s | Overhead camera on a wooden desk: printed research papers, p… | static (subject moves) | live action |
| 51 | ![#51](shots/shot_051_first.jpg) | 4:10.0 · 0.4s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 52 | ![#52](shots/shot_052_first.jpg) | 4:10.4 · 0.9s | Overhead camera on a wooden desk: printed research papers, p… | smooth move | live action |
| 53 | ![#53](shots/shot_053_first.jpg) | 4:11.3 · 0.8s | Overhead camera on a wooden desk: printed research papers, p… | smooth move | live action |
| 54 | ![#54](shots/shot_054_first.jpg) | 4:12.0 · 13.4s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 55 | ![#55](shots/shot_055_first.jpg) | 4:25.4 · 27.0s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 56 | ![#56](shots/shot_056_first.jpg) | 4:52.4 · 0.3s | Overhead camera on a wooden desk: printed research papers, p… | smooth move | live action |
| 57 | ![#57](shots/shot_057_first.jpg) | 4:52.7 · 0.4s | Overhead camera on a wooden desk: printed research papers, p… | smooth move | live action |
| 58 | ![#58](shots/shot_058_first.jpg) | 4:53.1 · 0.6s | Overhead camera on a wooden desk: printed research papers, p… | whole-frame zoom / pan | live action |
| 59 | ![#59](shots/shot_059_first.jpg) | 4:53.7 · 5.1s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 60 | ![#60](shots/shot_060_first.jpg) | 4:58.8 · 1.7s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 61 | ![#61](shots/shot_061_first.jpg) | 5:00.5 · 27.2s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 62 | ![#62](shots/shot_062_first.jpg) | 5:27.6 · 56.2s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 63 | ![#63](shots/shot_063_first.jpg) | 6:23.8 · 70.4s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 64 | ![#64](shots/shot_064_first.jpg) | 7:34.3 · 20.3s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 65 | ![#65](shots/shot_065_first.jpg) | 7:54.5 · 0.2s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 66 | ![#66](shots/shot_066_first.jpg) | 7:54.7 · 0.1s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 67 | ![#67](shots/shot_067_first.jpg) | 7:54.8 · 0.3s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 68 | ![#68](shots/shot_068_first.jpg) | 7:55.1 · 0.1s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 69 | ![#69](shots/shot_069_first.jpg) | 7:55.2 · 0.4s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 70 | ![#70](shots/shot_070_first.jpg) | 7:55.6 · 0.7s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 71 | ![#71](shots/shot_071_first.jpg) | 7:56.3 · 19.3s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 72 | ![#72](shots/shot_072_first.jpg) | 8:15.6 · 0.3s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 73 | ![#73](shots/shot_073_first.jpg) | 8:15.9 · 28.3s | Overhead camera on a wooden desk: printed research papers, p… | handheld shake | live action |
| 74 | ![#74](shots/shot_074_first.jpg) | 8:44.1 · 0.7s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 75 | ![#75](shots/shot_075_first.jpg) | 8:44.9 · 1.1s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 76 | ![#76](shots/shot_076_first.jpg) | 8:45.9 · 12.3s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 77 | ![#77](shots/shot_077_first.jpg) | 8:58.2 · 1.2s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 78 | ![#78](shots/shot_078_first.jpg) | 8:59.4 · 32.1s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 79 | ![#79](shots/shot_079_first.jpg) | 9:31.5 · 8.7s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 80 | ![#80](shots/shot_080_first.jpg) | 9:40.2 · 32.1s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 81 | ![#81](shots/shot_081_first.jpg) | 10:12.3 · 31.5s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 82 | ![#82](shots/shot_082_first.jpg) | 10:43.8 · 4.0s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 83 | ![#83](shots/shot_083_first.jpg) | 10:47.8 · 34.9s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 84 | ![#84](shots/shot_084_first.jpg) | 11:22.7 · 11.1s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 85 | ![#85](shots/shot_085_first.jpg) | 11:33.8 · 2.2s | Overhead camera on a wooden desk: printed research papers, p… | smooth move | live action |
| 86 | ![#86](shots/shot_086_first.jpg) | 11:36.0 · 2.0s | Overhead camera on a wooden desk: printed research papers, p… | smooth move | live action |
| 87 | ![#87](shots/shot_087_first.jpg) | 11:38.1 · 0.2s | Overhead camera on a wooden desk: printed research papers, p… | whole-frame zoom / pan | live action |
| 88 | ![#88](shots/shot_088_first.jpg) | 11:38.3 · 4.9s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 89 | ![#89](shots/shot_089_first.jpg) | 11:43.2 · 9.1s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 90 | ![#90](shots/shot_090_first.jpg) | 11:52.2 · 15.4s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 91 | ![#91](shots/shot_091_first.jpg) | 12:07.6 · 6.6s | Presenter talking head: man in a dark T-shirt in front of bo… | static | live action |
| 92 | ![#92](shots/shot_092_first.jpg) | 12:14.2 · 51.7s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 93 | ![#93](shots/shot_093_first.jpg) | 13:05.9 · 10.6s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 94 | ![#94](shots/shot_094_first.jpg) | 13:16.5 · 81.8s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 95 | ![#95](shots/shot_095_first.jpg) | 14:38.3 · 21.9s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 96 | ![#96](shots/shot_096_first.jpg) | 15:00.2 · 93.9s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 97 | ![#97](shots/shot_097_first.jpg) | 16:34.1 · 65.0s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 98 | ![#98](shots/shot_098_first.jpg) | 17:39.1 · 6.7s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 99 | ![#99](shots/shot_099_first.jpg) | 17:45.8 · 107.9s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 100 | ![#100](shots/shot_100_first.jpg) | 19:33.7 · 52.0s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 101 | ![#101](shots/shot_101_first.jpg) | 20:25.7 · 70.0s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 102 | ![#102](shots/shot_102_first.jpg) | 21:35.7 · 5.9s | Overhead camera on a wooden desk: printed research papers, p… | smooth move | live action |
| 103 | ![#103](shots/shot_103_first.jpg) | 21:41.6 · 0.7s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 104 | ![#104](shots/shot_104_first.jpg) | 21:42.3 · 0.2s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 105 | ![#105](shots/shot_105_first.jpg) | 21:42.4 · 2.9s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 106 | ![#106](shots/shot_106_first.jpg) | 21:45.4 · 12.7s | Presenter talking head: man in a dark T-shirt in front of bo… | static (subject moves) | live action |
| 107 | ![#107](shots/shot_107_first.jpg) | 21:58.1 · 0.5s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 108 | ![#108](shots/shot_108_first.jpg) | 21:58.6 · 0.4s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 109 | ![#109](shots/shot_109_first.jpg) | 21:59.0 · 13.6s | Overhead camera on a wooden desk: printed research papers, p… | smooth move | live action |
| 110 | ![#110](shots/shot_110_first.jpg) | 22:12.6 · 0.3s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 111 | ![#111](shots/shot_111_first.jpg) | 22:12.9 · 0.7s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 112 | ![#112](shots/shot_112_first.jpg) | 22:13.6 · 0.8s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 113 | ![#113](shots/shot_113_first.jpg) | 22:14.4 · 0.2s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 114 | ![#114](shots/shot_114_first.jpg) | 22:14.6 · 3.6s | Overhead camera on a wooden desk: printed research papers, p… | smooth move | live action |
| 115 | ![#115](shots/shot_115_first.jpg) | 22:18.2 · 18.1s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 116 | ![#116](shots/shot_116_first.jpg) | 22:36.3 · 11.7s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 117 | ![#117](shots/shot_117_first.jpg) | 22:47.9 · 0.6s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 118 | ![#118](shots/shot_118_first.jpg) | 22:48.5 · 12.1s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 119 | ![#119](shots/shot_119_first.jpg) | 23:00.6 · 51.5s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 120 | ![#120](shots/shot_120_first.jpg) | 23:52.1 · 12.3s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 121 | ![#121](shots/shot_121_first.jpg) | 24:04.3 · 1.9s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 122 | ![#122](shots/shot_122_first.jpg) | 24:06.2 · 50.8s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 123 | ![#123](shots/shot_123_first.jpg) | 24:57.0 · 6.1s | Code-rendered UI card on black: a "Prompt" text box and a "W… | static | AI-generated video |
| 124 | ![#124](shots/shot_124_first.jpg) | 25:03.0 · 6.4s | Overhead camera on a wooden desk: printed research papers, p… | smooth move | live action |
| 125 | ![#125](shots/shot_125_first.jpg) | 25:09.4 · 13.4s | Presenter talking head: man in a dark T-shirt in front of bo… | static | live action |
| 126 | ![#126](shots/shot_126_first.jpg) | 25:22.8 · 0.4s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 127 | ![#127](shots/shot_127_first.jpg) | 25:23.3 · 0.3s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 128 | ![#128](shots/shot_128_first.jpg) | 25:23.6 · 0.3s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 129 | ![#129](shots/shot_129_first.jpg) | 25:23.9 · 0.2s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 130 | ![#130](shots/shot_130_first.jpg) | 25:24.1 · 1.2s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 131 | ![#131](shots/shot_131_first.jpg) | 25:25.3 · 0.5s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 132 | ![#132](shots/shot_132_first.jpg) | 25:25.8 · 0.8s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 133 | ![#133](shots/shot_133_first.jpg) | 25:26.6 · 2.0s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 134 | ![#134](shots/shot_134_first.jpg) | 25:28.6 · 11.0s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 135 | ![#135](shots/shot_135_first.jpg) | 25:39.6 · 1.8s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 136 | ![#136](shots/shot_136_first.jpg) | 25:41.4 · 0.3s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 137 | ![#137](shots/shot_137_first.jpg) | 25:41.8 · 0.3s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 138 | ![#138](shots/shot_138_first.jpg) | 25:42.1 · 0.4s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 139 | ![#139](shots/shot_139_first.jpg) | 25:42.5 · 0.2s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 140 | ![#140](shots/shot_140_first.jpg) | 25:42.7 · 0.2s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 141 | ![#141](shots/shot_141_first.jpg) | 25:42.8 · 7.5s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 142 | ![#142](shots/shot_142_first.jpg) | 25:50.3 · 0.3s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 143 | ![#143](shots/shot_143_first.jpg) | 25:50.7 · 20.6s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 144 | ![#144](shots/shot_144_first.jpg) | 26:11.3 · 0.2s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 145 | ![#145](shots/shot_145_first.jpg) | 26:11.5 · 11.2s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 146 | ![#146](shots/shot_146_first.jpg) | 26:22.6 · 6.3s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 147 | ![#147](shots/shot_147_first.jpg) | 26:29.0 · 6.6s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 148 | ![#148](shots/shot_148_first.jpg) | 26:35.5 · 19.3s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 149 | ![#149](shots/shot_149_first.jpg) | 26:54.9 · 0.8s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 150 | ![#150](shots/shot_150_first.jpg) | 26:55.7 · 4.9s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 151 | ![#151](shots/shot_151_first.jpg) | 27:00.5 · 0.7s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 152 | ![#152](shots/shot_152_first.jpg) | 27:01.2 · 0.4s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 153 | ![#153](shots/shot_153_first.jpg) | 27:01.6 · 6.3s | Overhead camera on a wooden desk: printed research papers, p… | static | live action |
| 154 | ![#154](shots/shot_154_first.jpg) | 27:07.9 · 6.8s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 155 | ![#155](shots/shot_155_first.jpg) | 27:14.7 · 8.9s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 156 | ![#156](shots/shot_156_first.jpg) | 27:23.6 · 0.9s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 157 | ![#157](shots/shot_157_first.jpg) | 27:24.5 · 0.4s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 158 | ![#158](shots/shot_158_first.jpg) | 27:24.9 · 0.5s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 159 | ![#159](shots/shot_159_first.jpg) | 27:25.4 · 5.6s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 160 | ![#160](shots/shot_160_first.jpg) | 27:31.1 · 0.6s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 161 | ![#161](shots/shot_161_first.jpg) | 27:31.7 · 0.8s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 162 | ![#162](shots/shot_162_first.jpg) | 27:32.5 · 0.9s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 163 | ![#163](shots/shot_163_first.jpg) | 27:33.4 · 3.2s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 164 | ![#164](shots/shot_164_first.jpg) | 27:36.7 · 0.1s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 165 | ![#165](shots/shot_165_first.jpg) | 27:36.8 · 17.0s | Overhead desk, printed cards (cat photo, encoder trapezoids,… | static | live action |
| 166 | ![#166](shots/shot_166_first.jpg) | 27:53.8 · 22.4s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 167 | ![#167](shots/shot_167_first.jpg) | 28:16.2 · 145.0s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 168 | ![#168](shots/shot_168_first.jpg) | 30:41.3 · 95.7s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 169 | ![#169](shots/shot_169_first.jpg) | 32:16.9 · 21.3s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 170 | ![#170](shots/shot_170_first.jpg) | 32:38.3 · 21.4s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 171 | ![#171](shots/shot_171_first.jpg) | 32:59.7 · 8.2s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 172 | ![#172](shots/shot_172_first.jpg) | 33:07.9 · 17.9s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 173 | ![#173](shots/shot_173_first.jpg) | 33:25.8 · 11.2s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 174 | ![#174](shots/shot_174_first.jpg) | 33:37.0 · 36.1s | Code-rendered UI card on black: a "Prompt" text box and a "W… | static | AI-generated video |
| 175 | ![#175](shots/shot_175_first.jpg) | 34:13.1 · 13.4s | Code-rendered UI card on black: a "Prompt" text box and a "W… | smooth move | AI-generated video |
| 176 | ![#176](shots/shot_176_first.jpg) | 34:26.4 · 7.2s | Overhead camera on a wooden desk: printed research papers, p… | smooth move | live action |
| 177 | ![#177](shots/shot_177_first.jpg) | 34:33.7 · 4.6s | Code-rendered UI card on black: a "Prompt" text box and a "W… | static | AI-generated video |
| 178 | ![#178](shots/shot_178_first.jpg) | 34:38.3 · 20.6s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 179 | ![#179](shots/shot_179_first.jpg) | 34:58.9 · 6.2s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 180 | ![#180](shots/shot_180_first.jpg) | 35:05.1 · 5.3s | Manim-style code animation on black: 2D axes, spiral point c… | static | code / template render |
| 181 | ![#181](shots/shot_181_first.jpg) | 35:10.4 · 3.8s | Code-rendered UI card on black: a "Prompt" text box and a "W… | smooth move | AI-generated video |
| 182 | ![#182](shots/shot_182_first.jpg) | 35:14.2 · 1.5s | Code-rendered UI card on black: a "Prompt" text box and a "W… | static | AI-generated video |
| 183 | ![#183](shots/shot_183_first.jpg) | 35:15.6 · 2.0s | Code-rendered UI card on black: a "Prompt" text box and a "W… | smooth move | AI-generated video |
| 184 | ![#184](shots/shot_184_first.jpg) | 35:17.6 · 2.0s | Code-rendered UI card on black: a "Prompt" text box and a "W… | smooth move | AI-generated video |
| 185 | ![#185](shots/shot_185_first.jpg) | 35:19.6 · 3.3s | Code-rendered UI card on black: a "Prompt" text box and a "W… | static | AI-generated video |
| 186 | ![#186](shots/shot_186_first.jpg) | 35:22.8 · 2.6s | Code-rendered UI card on black: a "Prompt" text box and a "W… | smooth move | AI-generated video |
| 187 | ![#187](shots/shot_187_first.jpg) | 35:25.5 · 3.8s | Code-rendered UI card on black: a "Prompt" text box and a "W… | smooth move | AI-generated video |
| 188 | ![#188](shots/shot_188_first.jpg) | 35:29.3 · 8.1s | Host outro: man in a blue T-shirt, close-up to webcam agains… | static | live action |
| 189 | ![#189](shots/shot_189_first.jpg) | 35:37.4 · 2.5s | Screen capture: source code in a dark editor / YouTube chann… | static | screen recording / screenshot |
| 190 | ![#190](shots/shot_190_first.jpg) | 35:39.8 · 6.2s | Screen capture: source code in a dark editor / YouTube chann… | handheld shake | screen recording / screenshot |
| 191 | ![#191](shots/shot_191_first.jpg) | 35:46.0 · 8.5s | Host outro: man in a blue T-shirt, close-up to webcam agains… | smooth move | live action |
| 192 | ![#192](shots/shot_192_first.jpg) | 35:54.5 · 4.4s | Screen capture: source code in a dark editor / YouTube chann… | handheld shake | screen recording / screenshot |
| 193 | ![#193](shots/shot_193_first.jpg) | 35:58.9 · 40.2s | Host outro: man in a blue T-shirt, close-up to webcam agains… | smooth move | live action |
| 194 | ![#194](shots/shot_194_first.jpg) | 36:39.1 · 3.9s | "Up next" teaser: white lattice/chair-like sculptures on a g… | smooth move | 3D render |
| 195 | ![#195](shots/shot_195_first.jpg) | 36:43.0 · 5.1s | "Up next" teaser: white lattice/chair-like sculptures on a g… | smooth move | 3D render |
| 196 | ![#196](shots/shot_196_first.jpg) | 36:48.1 · 3.8s | "Up next" teaser: white lattice/chair-like sculptures on a g… | static | 3D render |
| 197 | ![#197](shots/shot_197_first.jpg) | 36:51.9 · 8.0s | Host outro: man in a blue T-shirt, close-up to webcam agains… | smooth move | live action |
| 198 | ![#198](shots/shot_198_first.jpg) | 36:59.9 · 20.0s | End credits: patron names in columns on black, scrolling. | static | code / template render |

## Cast, scenes and props

- No cast extracted this time (needs AI image reading); shots where the face detector saw a face (person or character): #6, #12, #25, #48, #51, #91, #106, #125, #140, #184, #188, #191, #193, #197

## Camera and lighting

- Framing: shot size medium close-up 46%, medium shot 34%, extreme close-up 11%; subject is the in-focus region (no face; shot size is an estimate)
- Camera: fixed camera (tripod / mount / on the desk) 76%, moving camera (gimbal / handheld pan) 20%, handheld 5%; typical move pull-out
- Lighting: soft frontal light (flat light). Key light frontal (from the camera side; both sides of the subject about equally bright), at subject height; lighting ratio about 1.3:1 (0.3 stops); medium-soft; colour temperature neutral (about 5000K); background clearly blurred (shallow depth of field / portrait mode)
- Grade: natural (close to the original colours); normal saturation, normal contrast, normal blacks, overall neutral
- Format: tabletop / object shoot (face as subject 39%, objects / hands as subject 61%, handheld 24%)

<details class="ref"><summary>Per-item measurements and image readings (6)</summary>

| Aspect | Item | Verdict | Sources |
|---|---|---|---|
| Framing | shot size | medium close-up | measured |
| Camera | camera support | fixed camera (tripod / mount / on the desk) | measured |
| Lighting | soft / hard | medium-soft | measured |
| Lighting | colour temperature | neutral (about 5000K) | measured |
| Grade | colour grade | natural (close to the original colours) | measured |
| Format | video format | tabletop / object shoot | measured |

- Note: lighting ratio, soft / hard, colour temperature and shot size are measured on the subject's pixels (the face when there is one, otherwise the in-focus region, which is an estimate); platform transcodes crush the shadows, so hardness and fill read conservative; camera angle, light source, catchlight and rim light follow the image readers. Where measurement and readers disagree, both are listed.

</details>

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- 270 subtitle lines (bottom/middle/top, up to 18 rows): white text, line height 3.2%; entrance: hard in×185, scale pop×21, type-on×6, slide in×5, fade in×4; keywords change colour as they are spoken
- styled text ×1 (large size, thick outline): ""A ph"
- text label ×910 (8 of them follow an object): "VEO3 Prompt: A", "Prompt An astr", "Wan2.1", "Wan2.1-T2V-14B", "Prompt An astr", "IMAGE" …
- Stickers / GIFs: static sticker / image ×3
- SFX hits on: text label in ×1, subtitle in ×1
- Placed by spoken line ×1 (with new wording they follow the line, not the old second): text label "IMAGE" → 0.0s into "IMAGE", on "image"
- 20 persistent layers (unchanged across cuts: lay each on once for its span, not per shot): text label "Prompt An astr" 48.0–64.0s (2 spans), text label "Wan2.1-T2V-14B" 49.0–2066.5s (2 spans), text label ""A photo of a " 154.0–346.5s (2 spans), text label "Training" 176.0–541.0s (2 spans) …

<details class="ref"><summary>text timeline (120 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 4.00–10.00s | text label | VEO3 Prompt: An astronaut on the moon ri | black text, line height 3.5% (about 37px) | hard in / hard out | — |
| 48.00–59.50s | text label · follows an object | Prompt ⏎ An astronaut riding a ⏎ horse o | black text, white outline, line height 4.2% (about 46px) | type-on / hard out | — |
| 49.00–74.00s | text label | Wan2.1 | white text, line height 5.4% (about 59px) | hard out | — |
| 49.00–74.00s | text label | Wan2.1-T2V-14B | grey text, keywords highlighted in grey, line height 3.2% (about 34px) | hard out | — |
| 60.00–64.00s | text label | Prompt ⏎ An astronaut riding a ⏎ horse o | black text, white outline, line height 4.4% (about 48px) | pop / hard out | — |
| 74.00–76.00s | subtitle | mpc | pink text, keywords highlighted in brown, line height 1.1% (about 12px) | hard in / hard out | — |
| 80.00–81.00s | subtitle | device-self.device, | white text, keywords highlighted in orange, line height 2.9% (about 32px) | hard in | — |
| 90.00–117.00s | subtitle | TRANSFORMER | white text, line height 2.8% (about 30px) | hard in / hard out | — |
| 142.00–144.50s | subtitle | TEXT | purple text, white outline, line height 1.9% (about 21px) | pop / hard out | — |
| 144.00–147.00s | subtitle | f(x,t,cat) | white text, keywords highlighted in yellow, line height 3.6% (about 39px) | pop / hard out | — |
| 148.00–148.50s | subtitle | Text | grey text, keywords highlighted in grey, line height 1.7% (about 18px) | hard in / hard out | — |
| 149.00–150.50s | subtitle | 0.23 -0.14 ... 0.75 | white text, line height 4.4% (about 48px) | hard out | — |
| 149.00–150.50s | subtitle | 0.21 -0.12 ...0.71 | white text, line height 7.6% (about 83px) | hard out | — |
| 150.00–152.50s | subtitle | "A photo of a cat" | white text, orange box, line height 4.9% (about 52px) | pop / hard out | — |
| 152.00–152.50s | text label | IMAGE | grey text, line height 2.4% (about 25px) | hard in / hard out | — |
| 152.00–152.50s | text label | 0.21 -0.12 ..0.71 | white text, line height 3.1% (about 33px) | hard in / hard out | — |
| 152.00–152.50s | text label | ENCODER | white text, grey box, bold, line height 2.6% (about 29px) | hard in / hard out | — |
| 152.00–152.50s | text label | TEXT | grey text, line height 2.4% (about 25px) | hard in / hard out | — |
| 152.00–152.50s | text label | 0.23 -0.14 . | white text, line height 2.8% (about 30px) | hard in / hard out | — |
| 152.00–152.50s | text label | 0.75 | white text, keywords highlighted in grey, line height 2.5% (about 27px) | hard in / hard out | — |
| 152.00–152.50s | subtitle | IMAGE | white text, line height 2.4% (about 25px) | hard in / hard out | — |
| 152.00–152.50s | subtitle | ENCODER | white text, line height 2.8% (about 30px) | hard in / hard out | — |
| 152.00–152.50s | text label | TEXT | purple text, line height 2.2% (about 24px) | hard in / hard out | — |
| 152.00–152.50s | text label | ENCODER | grey text, purple outline, purple box, line height 2.4% (about 25px) | hard in / hard out | — |
| 152.00–152.50s | text label | IMAGE | grey text, line height 2.4% (about 25px) | hard in / hard out | — |
| 152.00–152.50s | text label | ENCODER | grey text, grey box, bold, line height 2.6% (about 29px) | hard in / hard out | — |
| 153.50–155.00s | text label | 0.23-0.14..0.75 | white text, line height 3.1% (about 33px) | hard in / hard out | — |
| 153.50–155.00s | subtitle | 0.21-0.12 ..0.71 ⏎ 0.82 0.74 . 0.39 | white text, line height 3.9% (about 42px) | hard in / hard out | — |
| 153.50–155.00s | text label | 0.21-0.12 .0.71 | white text, line height 3.5% (about 37px) | hard in / hard out | — |
| 153.50–155.00s | text label | 0.810.76 .0.43 | white text, line height 3.2% (about 34px) | hard in / hard out | — |
| 153.50–155.00s | text label | -0.14-0.11.0.54 | white text, line height 3.5% (about 37px) | hard in / hard out | — |
| 154.00–154.50s | text label | -0.13-0.10.-0.56 | white text, line height 3.3% (about 36px) | hard in / hard out | — |
| 154.00–163.00s | text label | "A photo of a cat" | grey text, keywords highlighted in black, line height 3.6% (about 39px) | pop / hard out | — |
| 154.00–154.50s | text label | 0.23 0.14 .. 0.75 | white text, keywords highlighted in grey, line height 3.3% (about 36px) | hard in / hard out | — |
| 154.00–163.00s | subtitle | "A photo of a man" | grey text, keywords highlighted in black, line height 3.2% (about 34px) | pop / hard out | — |
| 161.00–163.00s | subtitle | IMAGE ⏎ ENCODER | green text, line height 3.7% (about 40px) | hard out | — |
| 161.00–163.00s | subtitle | Iman = [-0.13 - 0.10 ..  0.50] | black text, grey outline, line height 7.6% (about 83px) | hard out | — |
| 170.00–172.50s | text label · follows an object | "A photo of a cat" | white text, orange outline, keywords highlighted in black, line height 3.2% (about 35px) | hard in / fade out | — |
| 170.00–172.50s | subtitle · follows an object | "A photo of a dog | white text, line height 2.6% (about 28px) | hard in / hard out | — |
| 170.00–170.50s | text label | "A photo of a man" | grey text, keywords highlighted in black, line height 2.8% (about 30px) | hard in / hard out | — |
| 170.00–170.50s | text label | 74 | black text, grey outline, line height 3.8% (about 40px) | hard in / hard out | — |
| 170.00–170.50s | text label | STEP | black text, keywords highlighted in grey, line height 2.9% (about 32px) | hard in / hard out | — |
| 172.00–172.50s | text label | "A photo of a man | grey text, line height 2.4% (about 25px) | hard in / hard out | — |
| 172.00–172.50s | text label | 74 | black text, keywords highlighted in grey, line height 2.1% (about 22px) | hard in / hard out | — |
| 172.00–172.50s | text label | STEP | grey text, line height 1.7% (about 18px) | hard in / hard out | — |
| 172.00–172.50s | subtitle | CLIP | white text, line height 6.4% (about 69px) | hard in / hard out | — |
| 172.00–172.50s | subtitle | DIFFUSION MODELS | white text, line height 5.3% (about 57px) | hard in / hard out | — |
| 174.00–174.50s | subtitle | 74 | black text, keywords highlighted in grey, line height 3.5% (about 37px) | hard in / hard out | — |
| 174.00–174.50s | text label | STEP | black text, keywords highlighted in grey, line height 2.5% (about 27px) | hard in / hard out | — |
| 174.00–174.50s | subtitle | DIFFUSION MODELS | white text, line height 6.2% (about 68px) | hard in / hard out | — |
| 176.00–182.00s | text label | Training | grey text, white box, line height 6.0% (about 64px) | fade in / hard out | — |
| 182.00–183.00s | text label | Denoising Diffusion Probabilistic Models | grey text, white outline, line height 4.0% (about 44px) | hard in / hard out | — |
| 184.00–184.50s | text label | Algorithm 1 Training | black text, line height 4.6% (about 49px) | hard in / hard out | — |
| 184.00–184.50s | text label | Algorithm 2 Sampling ⏎ 1: xT ~ N(0,I) ⏎  | black text, line height 3.8% (about 40px) | hard in / hard out | — |
| 184.00–184.50s | text label | 1: repeat | grey text, gradient, line height 4.2% (about 45px) | hard in / hard out | — |
| 184.00–184.50s | text label | 2: xo~q(xo) ⏎ 3: t ~ Uniform({1,...,T})  | white text, line height 4.2% (about 45px) | hard in / hard out | — |
| 184.00–184.50s | text label | 2: for t = T,..., 1 do | grey text, keywords highlighted in black, line height 3.5% (about 37px) | hard in / hard out | — |
| 184.00–184.50s | text label | 4: e~N(0,I) | grey text, keywords highlighted in black, line height 3.9% (about 42px) | hard in / hard out | — |
| 184.00–184.50s | subtitle | VFa,Eo(x,t) + 0;z | white text, line height 8.5% (about 91px) | hard in / hard out | — |
| 184.00–184.50s | text label | 1x=I-1x t | white text, keywords highlighted in grey, line height 5.1% (about 56px) | hard in / hard out | — |
| 184.00–184.50s | text label | Xt | grey text, line height 2.1% (about 22px) | hard in / hard out | — |
| 184.00–184.50s | text label | 5: | grey text, keywords highlighted in black, line height 2.4% (about 25px) | hard in / hard out | — |
| 184.00–184.50s | text label | 5: end for | grey text, line height 4.0% (about 44px) | hard in / hard out | — |
| 184.00–184.50s | text label | Vo／e- e(tx0 + 1- QtE,t)／l2 | grey text, keywords highlighted in black, line height 4.4% (about 48px) | hard in / hard out | — |
| 184.00–184.50s | text label | 6: until converged | white text, line height 3.6% (about 39px) | hard in / hard out | — |
| 184.00–184.50s | text label | Bt ⏎ 1-at ⏎ where e is a function approx | white text, line height 4.0% (about 44px) | hard in / hard out | — |
| 184.00–184.50s | text label | (11) | black text, line height 4.2% (about 45px) | hard in / hard out | — |
| 184.00–184.50s | text label | Ho(Xt,t) = | grey text, keywords highlighted in black, line height 4.2% (about 45px) | hard in / hard out | — |
| 184.00–184.50s | text label | EgXt | grey text, line height 3.3% (about 36px) | hard in / hard out | — |
| 184.00–184.50s | subtitle | X | grey text, line height 1.5% (about 17px) | hard in / hard out | — |
| 184.00–184.50s | text label | /at | white text, line height 2.9% (about 32px) | hard in / hard out | — |
| 184.00–184.50s | text label | Xt | black text, line height 2.9% (about 32px) | hard in / hard out | — |
| 184.00–184.50s | text label | 1- | grey text, line height 2.2% (about 24px) | hard in / hard out | — |
| 184.00–184.50s | text label | procedure, Algorithm 2, resembles Langev | white text, black outline, line height 4.6% (about 49px) | hard in / hard out | — |
| 186.00–186.50s | subtitle | Ve／／e E(@txo+ 1E,t) | white text, line height 4.4% (about 48px) | hard in | — |
| 187.00–189.50s | subtitle | Ve／／e e(xo + 1 aE,t) | pink text, keywords highlighted in white, line height 4.4% (about 48px) | hard out | — |
| 198.00–199.00s | subtitle | p(x99／x100) = W(, 02) | white text, keywords highlighted in yellow, line height 6.5% (about 71px) | hard in / hard out | — |
| 205.50–206.50s | subtitle | f(x,t,cat) | black text, line height 6.1% (about 66px) | hard in / hard out | — |
| 205.50–206.50s | subtitle | CONDITIONAL MODELE | black text, bold, line height 2.6% (about 29px) | hard in / hard out | — |
| 217.50–218.50s | subtitle |  of tra | grey text, line height 1.0% (about 10px) | hard in / hard out | — |
| 218.00–218.50s | text label | B.Be | grey text, keywords highlighted in black, line height 0.8% (about 9px) | hard in / hard out | — |
| 218.00–218.50s | text label | Prafulla Dhariwal | grey text, keywords highlighted in grey, line height 1.8% (about 20px) | hard in / hard out | — |
| 218.00–218.50s | text label | Jared Kaplan | grey text, keywords highlighted in grey, line height 1.4% (about 15px) | hard in / hard out | — |
| 218.00–218.50s | text label | arXiv:2005.14165v4 [cs.CL] | white text, keywords highlighted in grey, line height 23.6% (about 255px) | hard in / hard out | — |
| 218.00–218.50s | text label | Abstract | grey text, line height 1.8% (about 20px) | hard in / hard out | — |
| 218.00–218.50s | subtitle | y. OpenAl | grey text, keywords highlighted in grey, line height 1.2% (about 14px) | hard in / hard out | — |
| 220.00–222.50s | text label | Language Models are Few-Shot Learners | grey text, black outline, keywords highlighted in black, line height 3.6% (about 39px) | hard in / hard out | — |
| 220.00–222.50s | text label | Scaling Laws for Neural Language Models | white text, line height 3.3% (about 36px) | hard in / hard out | — |
| 220.00–220.50s | text label | Benjamin Mann* ⏎ Prafulla Dhariwal ⏎ Ama | grey text, keywords highlighted in black, line height 2.2% (about 24px) | hard in / hard out | — |
| 220.00–220.50s | subtitle | 12020 | white text, line height 6.9% (about 75px) | hard in | — |
| 220.00–220.50s | text label | Scott Gray | grey text, keywords highlighted in black, line height 2.6% (about 29px) | hard in / hard out | — |
| 220.00–220.50s | text label | distinguishing from articles written by  | grey text, keywords highlighted in grey, line height 2.4% (about 25px) | hard in / hard out | — |
| 220.00–222.50s | text label | Contributions: Jared Kaplan and Sam McCa | grey text, line height 2.3% (about 25px) | hard in / hard out | — |
| 220.00–220.50s | text label | rimnt BCh Scn ydAl Radfod h tTao | grey text, line height 3.2% (about 34px) | hard in | — |
| 220.00–222.50s | text label | "Equal contribution ⏎ Author contributio | grey text, keywords highlighted in grey, line height 2.7% (about 29px) | hard in / hard out | — |
| 221.00–222.50s | text label | Benjamin Mann* ⏎ Prafulla Dhariwal ⏎ Ari | grey text, keywords highlighted in black, line height 2.6% (about 29px) | hard out | — |
| 221.00–222.50s | text label | jaredkejhu.edu | white text, keywords highlighted in grey, line height 2.2% (about 24px) | hard out | — |
| 221.00–222.50s | text label | samGopenai.com | grey text, keywords highlighted in grey, line height 1.8% (about 20px) | hard out | — |
| 221.00–222.50s | text label | Clemens Winter ⏎ Scott Gray | grey text, keywords highlighted in black, line height 3.0% (about 32px) | hard out | — |
| 221.00–222.50s | text label | and of GPT-3 in general. | grey text, line height 2.5% (about 27px) | hard out | — |
| 221.00–222.50s | text label | *Equal contribution. | grey text, line height 1.8% (about 20px) | hard out | — |
| 222.00–222.50s | subtitle | 2020 | white text, line height 6.8% (about 74px) | hard in / hard out | — |
| 222.00–222.50s | text label | Tom Henighan ⏎ OpenAI ⏎ bchess@openai.co | grey text, keywords highlighted in grey, line height 2.2% (about 24px) | hard in / hard out | — |
| 222.00–222.50s | text label | henighandopenai.com ⏎ Alec Radford ⏎ Ivu | grey text, keywords highlighted in black, line height 2.2% (about 24px) | hard in / hard out | — |
| 222.00–222.50s | text label | Scott Gray | grey text, line height 2.9% (about 32px) | hard in / hard out | — |
| 222.00–222.50s | text label | Ivudo | black text, line height 2.4% (about 25px) | hard in / hard out | — |
| 222.00–222.50s | text label | scott@openai.com | grey text, keywords highlighted in grey, line height 1.9% (about 21px) | hard in / hard out | — |
| 222.00–222.50s | text label | rmnm BC ScdA Raoeed iTo | grey text, keywords highlighted in grey, line height 2.9% (about 32px) | hard in / hard out | — |
| 222.00–222.50s | text label | dance throughout the project. | grey text, keywords highlighted in grey, line height 2.2% (about 24px) | hard in / hard out | — |
| 223.00–224.50s | text label | 20 | grey text, line height 2.2% (about 24px) | hard out | — |
| 223.00–224.50s | text label | i.com | white text, line height 3.1% (about 33px) | hard out | — |
| 223.50–224.50s | subtitle | 40 | white text, keywords highlighted in grey, line height 1.2% (about 14px) | hard in / hard out | — |
| 223.50–224.50s | text label | 10 | white text, keywords highlighted in grey, line height 2.2% (about 24px) | type-on / hard out | — |
| 223.50–224.50s | text label | Figure 1.2: Larger models make increasin | grey text, keywords highlighted in black, line height 3.9% (about 42px) | hard in / hard out | — |
| 224.00–234.50s | text label | 175B Params | blue text, line height 3.2% (about 34px) | pop / shrink out | — |
| 224.00–224.50s | text label | Natural Language | grey text, line height 3.1% (about 33px) | hard out | — |
| 224.00–224.50s | text label | 10' | white text, keywords highlighted in grey, line height 2.8% (about 30px) | hard in / hard out | — |
| 224.00–224.50s | text label | Number of Examples in Context (K) | grey text, keywords highlighted in grey, line height 2.8% (about 30px) | hard in / hard out | — |
| 224.00–224.50s | text label | of tasks. | white text, line height 2.2% (about 24px) | hard in / hard out | — |
| 225.50–234.00s | text label | 30 | white text, grey outline, line height 2.9% (about 32px) | hard in / hard out | — |

</details>

**Stickers / GIFs / picture-in-picture**

| Time | Kind | Position | Motion | Confidence | Crop |
|---|---|---|---|---|---|
| 1303.00–1317.50s | static sticker / image | x0% y46% w15% h18% | static | medium (unchanged across a cut) | ![sticker_04](packaging/sticker_04.jpg) |
| 1325.00–1329.00s | static sticker / image | x40% y18% w10% h36% | static | medium | ![sticker_05](packaging/sticker_05.jpg) |
| 1503.50–1522.50s | static sticker / image | x70% y0% w25% h18% | static | medium (unchanged across a cut) | ![sticker_06](packaging/sticker_06.jpg) |
- 5 more things that pop up in the picture were not counted as stickers (elements appear on their own in 3D / animation / layout shots)

| Time | Layer | Spoken line |
|---|---|---|
| 266.00s | text label "IMAGE" | 0.0s into "IMAGE", on "image" |

- Remake: import `packaging/subtitles.srt` into your editor and replace the words; styled version in `packaging/overlays.ass`; find matching stickers and GIFs in an asset library

## Sound

**Voice**

- male-leaning
- Source: human recording
- Remake: record it yourself: phone or lavalier mic close to the mouth, in a quiet room; rewrite the lines from the script table

**Sound effects** (6 hits, 5 distinct sounds)

| Sound | Listen | Type | Times used | At | On screen |
|---|---|---|---|---|---|
| F1 | [listen](sfx/sfx_01.wav) | whoosh | 1 | 548.0s | text label "STEP3" appears |
| F2 | [listen](sfx/sfx_02.wav) | pop | 2 | 549.0s, 1759.0s | — |
| F3 | [listen](sfx/sfx_03.wav) | pop | 1 | 1758.0s | — |
| F4 | [listen](sfx/sfx_04.wav) | pop | 1 | 1759.5s | — |
| F5 | [listen](sfx/sfx_05.wav) | click | 1 | 2153.8s | subtitle "SCALING" appears |

- Remake: play each sound, find a similar one in your editor's library and place it at the times under “At”

**Listen to the tracks**

- voice: [stems/vocals.wav](stems/vocals.wav)

<details class="ref"><summary>Sound measurements and evidence</summary>

![audio](audio.png)

- Loudness -25.4 dBFS, peak -1.0 dBFS
- sound runs across cuts, laid in post as one bed (background changes 8.8dB at cuts vs 7.4dB within shots)
- Voice on 58% of the duration, pitch about 130.9Hz
- Voice source: human recording (human recording 74%, TTS voice-over 22%, native dialogue from the AI video model 4%)
  - The reviewer says the narrator is a real person: Stephen Welch narrates and appears on camera at his desk; natural human delivery
  - Voice and background sound run across cuts: the voice-over was laid on separately in post (TTS or a human voice-over)

</details>

## Open questions

- Shot #14 (84.8–85.9s): embedded video clip: real material or generated, to confirm
- Shot #15 (85.9–86.7s): embedded video clip: real material or generated, to confirm
- Shot #16 (86.7–87.2s): embedded video clip: real material or generated, to confirm
- Shot #17 (87.2–118.1s): embedded video clip: real material or generated, to confirm
- Shot #18 (118.1–118.9s): embedded video clip: real material or generated, to confirm
- Shot #19 (118.9–119.5s): embedded video clip: real material or generated, to confirm
- Shot #20 (119.5–119.9s): embedded video clip: real material or generated, to confirm
- Shot #21 (119.9–120.9s): embedded video clip: real material or generated, to confirm
- Shot #22 (120.9–122.3s): embedded video clip: real material or generated, to confirm
- Shot #36 (186.0–189.7s): photo / image: real material or generated, to confirm
- Shot #39 (211.2–217.2s): embedded video clip: real material or generated, to confirm
- Shot #64 (454.3–474.5s): photo / image: real material or generated, to confirm
- Shot #81 (612.3–643.8s): photo / image: real material or generated, to confirm
- Shot #83 (647.8–682.7s): photo / image: real material or generated, to confirm
- Shot #94 (796.5–878.3s): photo / image: real material or generated, to confirm
- Shot #98 (1059.1–1065.8s): embedded video clip: real material or generated, to confirm
- Shot #122 (1446.2–1497.0s): embedded video clip: real material or generated, to confirm
- Shot #166 (1673.8–1696.2s): photo / image: real material or generated, to confirm
- Shot #171 (1979.7–1987.9s): embedded video clip: real material or generated, to confirm
- Shot #189 (2137.4–2139.8s): photo / image: real material or generated, to confirm
- Shot #192 (2154.5–2158.9s): photo / image: real material or generated, to confirm
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are estimated from the sound. Play the stems and each effect under “Sound” to check

# Part two · Remake plan

Planned for **MiniMax H3 / H3 Max**: ≤15 s per call, several shots per call, takes reference video (3 clips, ≤15 s in all), ≤9 reference images, first / last frame, native sound. Name another model and the split, lengths and prompts are redone for it.

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a motion-graphics explainer. Do the steps in this order; the detail for each is in the matching subsection below. 26% of the time is a tabletop / unboxing / product; its steps are included.

1. **Write the content**: one picture of your own for each of the 198 shots in the shot list
2. **Collect material**: the real material in the picture (live footage, UI screenshot) needs the original files, listed under “What to prepare”
3. **Generate**: 16 calls (135 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Shoot**: 4 scenes, shoot each scene in one go; mostly medium close-up; light: soft frontal light (flat light) — a large source from the camera side, almost no shadow on the subject: facing a window, a ring light, or a big softbox behind the camera, one large soft light straight above the desk / behind the camera (or two, symmetrical at 45°); grade: natural (close to the original colours) (setups under “Shoot”)
6. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
7. **Voice**: the original is human recording; record it yourself or use TTS
8. **Edit**: follow the order and lengths in the shot list; the original has 198 shots at 11.3s each; 99 transitions under “Edit”
9. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
10. **Sound effects**: 6; place similar ones from a library at the times under “Sound”
11. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### What to prepare

- Real files shown in the picture (screenshots, photos, recordings; get the originals):
  - **UI screenshot** (whole frame): shots #13, #189, #190, #192, 23.8s in all

### Shoot

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #6, #25, #91, #106, #125 (47.53s on screen); Presenter talking head: man in a dark T-shirt in front of bookshelves, warm practical lights, fixed medium shot.
- Lighting: night / low-light ambient, no dedicated fill, key light frame right, neutral (about 5000K)
- Setup close-up · fixed camera (tripod / mount / on the desk) · static: shots #6, #25, #91, #106, #125, 47.53s on screen, shoot about 57.5s

**S2**: shots #28–#30, #32–#35, #40–#61, #65–#79, #84–#88, #102–#105, #107–#114, #116–#118, #124, #126–#143, #145–#153, #156–#165, #176 (469.53s on screen); Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Lighting: soft frontal light (flat light), key light frontal, cool (daylight / cool-white LED)
- Setup full shot · fixed camera (tripod / mount / on the desk) · push-in: shots #58, 0.57s on screen, shoot about 2.6s
- Setup medium shot · fixed camera (tripod / mount / on the desk) · pull-out/push-in/static: shots #30, #41, #42, #44, #50, #55, #59–#61, #74, #75, #78, #87, #88, #104, #105, #116–#118, #126–#128, #131–#133, #138, #141, #142, #145, #146, 172.3s on screen, shoot about 232.3s
- Setup medium shot · moving camera (gimbal / handheld pan) · pull-out/push-in: shots #32, #109, #124, 26.67s on screen, shoot about 32.7s
- Setup medium close-up · fixed camera (tripod / mount / on the desk) · pull-out/static: shots #28, #33, #40, #43, #45–#47, #49, #51, #54, #65, #67–#72, #76, #77, #79, #84, #103, #107, #108, #110–#113, #129, #130, #134–#137, #143, #147–#153, #156–#165, 209.16s on screen, shoot about 313.2s
- Setup medium close-up · moving camera (gimbal / handheld pan) · pull-out/push-in: shots #29, #35, #52, #53, #56, #85, #86, #102, #114, #176, 30.16s on screen, shoot about 50.2s
- Setup medium close-up · handheld · pull-out: shots #73, 28.27s on screen, shoot about 30.3s
- Setup close-up · fixed camera (tripod / mount / on the desk) · static: shots #34, #66, #139, 1.5s on screen, shoot about 7.5s
- Setup close-up · moving camera (gimbal / handheld pan) · push-in: shots #57, 0.4s on screen, shoot about 2.4s
- Setup extreme close-up · fixed camera (tripod / mount / on the desk) · static: shots #48, #140, 0.5s on screen, shoot about 4.5s

**S3**: shots #144 (0.17s on screen); Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Lighting: soft frontal light (flat light), key light frontal, neutral (about 5000K)
- Setup medium shot · fixed camera (tripod / mount / on the desk) · static: shots #144, 0.17s on screen, shoot about 2.2s

**S4**: shots #188, #191, #193, #197 (64.7s on screen); Host outro: man in a blue T-shirt, close-up to webcam against a dark curtain, holds up a book.
- Lighting: soft frontal light (flat light), key light frontal, warm (about 3000–4000K)
- Setup extreme close-up · fixed camera (tripod / mount / on the desk) · static: shots #188, 8.07s on screen, shoot about 10.1s
- Setup extreme close-up · moving camera (gimbal / handheld pan) · pull-out/push-in: shots #191, #193, #197, 56.63s on screen, shoot about 62.6s

Gear (inferred from the measured light):
- one large soft light straight above the desk / behind the camera (or two, symmetrical at 45°)
- white desk or white cards to bounce; shadows go lighter

### AI generation

**16 generations, 135 s in total**

> ⚠️ G1, G2, G3, G4, G5, G6, G7, G8, G9, G10, G11, G12, G13, G14: the prompts are the tool's drafts, already in MiniMax H3 / H3 Max's layout. Check them against the model's conventions and good prompts for similar shots, then put the finals into `remake/prompts.json`; `rea-video plan` then checks the format.

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #2 | 3.9–10.2s | generate 7s, trim to 6.3s | reference images |
| G2 | #7 | 47.1–48.9s | generate 4s, trim to 1.7s | reference images |
| G3 | #8 | 48.9–60.8s | 11.9s | reference images |
| G4 | #9–#11 | 60.8–69.2s | generate 9s, trim to 8.5s | reference images |
| G5 | #12, #23 | 69.2–74.1s, 122.3–123.6s | generate 7s, trim to 6.2s | reference images |
| G6 | #24 | 123.6–132.1s | generate 9s, trim to 8.5s | reference images |
| G7 | #123 | 1497.0–1503.0s | generate 7s, trim to 6.1s | reference images |
| G8 | #174 | 2017.0–2053.1s | generate 13s, trim to 12.0s (3 calls) | reference images |
| G9 | #175 | 2053.1–2066.4s | generate 14s, trim to 13.4s | reference images |
| G10 | #177, #181 | 2073.7–2078.3s, 2110.4–2114.2s | generate 9s, trim to 8.4s | reference images |
| G11 | #182–#184 | 2114.2–2119.6s | generate 6s, trim to 5.4s | reference images |
| G12 | #185–#187 | 2119.6–2129.3s | 9.7s | reference images |
| G13 | #194 | 2199.1–2203.0s | 3.9s | reference images |
| G14 | #195, #196 | 2203.0–2211.9s | 8.9s | reference images |

<details class="ref"><summary>Why it is split this way</summary>

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; the voice was recorded by a person: record it separately and mix it in rather than having the video model speak, so copy and timing stay editable
- Packaging: the text label, subtitle on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

</details>

<details><summary>Frames to make first (23)</summary>

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #2 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_002_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot002.png` |
| #7 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_007_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot007.png` |
| #8 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_008_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot008.png` |
| #9 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_009_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot009.png` |
| #10 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_010_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot010.png` |
| #11 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_011_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot011.png` |
| #12 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_012_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot012.png` |
| #23 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_023_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot023.png` |
| #24 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_024_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot024.png` |
| #123 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_123_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot123.png` |
| #174 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_174_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot174.png` |
| #175 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_175_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot175.png` |
| #177 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_177_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot177.png` |
| #181 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_181_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot181.png` |
| #182 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_182_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot182.png` |
| #183 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_183_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot183.png` |
| #184 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_184_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot184.png` |
| #185 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_185_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot185.png` |
| #186 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_186_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot186.png` |
| #187 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_187_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot187.png` |
| #194 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_194_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot194.png` |
| #195 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_195_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot195.png` |
| #196 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_196_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot196.png` |

- **#2 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium close-up, subject in the lower right of the frame. Full-frame AI-generated clip (Wan 2.1 output): astronaut riding a horse on the moon with Earth in the sky
- **#7 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium close-up, subject in the lower left of the frame. Full-frame AI-generated clip (Wan 2.1 output): astronaut riding a horse on the moon with Earth in the sky
- **#8 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium shot, subject centred in frame. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#9 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium shot, subject in the left of the frame. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#10 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium shot, subject in the left of the frame. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#11 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium close-up, subject in the right of the frame. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#12 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. extreme close-up, subject in the right of the frame. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#23 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium close-up, subject centred in frame. Full-frame AI-generated clip (Wan 2.1 output): astronaut riding a horse on the moon with Earth in the sky
- **#24 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium close-up, subject centred in frame. Full-frame AI-generated clip (Wan 2.1 output): astronaut riding a horse on the moon with Earth in the sky
- **#123 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium shot, subject centred in frame. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#174 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium shot, subject in the right of the frame. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#175 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium close-up, subject in the lower right of the frame, camera pull-out. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#177 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium shot, subject centred in frame. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#181 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium shot, subject in the upper left of the frame, camera push-in. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#182 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium shot, subject in the upper left of the frame. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#183 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium close-up, subject in the left of the frame, camera pull-out. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#184 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. close-up, subject in the upper right of the frame, camera pan / track. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#185 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium close-up, subject in the right of the frame. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#186 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium shot, subject in the upper left of the frame, camera pull-out. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#187 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium shot, subject in the upper left of the frame, camera push-in. Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right
- **#194 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium close-up, subject centred in frame, camera pull-out. "Up next" teaser: white lattice/chair-like sculptures on a grey floor, slow camera move
- **#195 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium shot, subject centred in frame, camera push-in. "Up next" teaser: white lattice/chair-like sculptures on a grey floor, slow camera move
- **#196 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Horizontal 16:9. medium close-up, subject centred in frame. "Up next" teaser: white lattice/chair-like sculptures on a grey floor, slow camera move

</details>

<details><summary>G1 · shots #2 · 6.3s</summary>

- reference images: source frames of shots #2 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] Full-frame AI-generated clip (Wan 2.1 output): astronaut riding a horse on the moon with Earth in the sky. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · shots #7 · 1.7s</summary>

- reference images: source frames of shots #7 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] Full-frame AI-generated clip (Wan 2.1 output): astronaut riding a horse on the moon with Earth in the sky. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · shots #8 · 11.9s</summary>

- reference images: source frames of shots #8 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · shots #9–#11 · 8.5s</summary>

- reference images: source frames of shots #9, #10, #11 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 1>)
[Shot 2] At 00:02.033, the camera cuts to: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 2>)
[Shot 3] At 00:04.033, the camera cuts to: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · shots #12, #23 · 6.2s</summary>

- reference images: source frames of shots #12, #23 (subtitles erased)

- these shots are separated by inserts in the cut: generate them together and put the inserts back in the edit

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 1>)
[Shot 2] At 00:04.900, the camera cuts to: Full-frame AI-generated clip (Wan 2.1 output): astronaut riding a horse on the moon with Earth in the sky. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · shots #24 · 8.5s</summary>

- reference images: source frames of shots #24 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] Full-frame AI-generated clip (Wan 2.1 output): astronaut riding a horse on the moon with Earth in the sky. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · shots #123 · 6.1s</summary>

- reference images: source frames of shots #123 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · shots #174 · 36.1s</summary>

- reference images: source frames of shots #174 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G9 · shots #175 · 13.4s</summary>

- reference images: source frames of shots #175 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G10 · shots #177, #181 · 8.4s</summary>

- reference images: source frames of shots #177, #181 (subtitles erased)

- these shots are separated by inserts in the cut: generate them together and put the inserts back in the edit

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 1>)
[Shot 2] At 00:04.600, the camera cuts to: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G11 · shots #182–#184 · 5.4s</summary>

- reference images: source frames of shots #182, #183, #184 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 1>)
[Shot 2] At 00:01.467, the camera cuts to: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 2>)
[Shot 3] At 00:03.434, the camera cuts to: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G12 · shots #185–#187 · 9.7s</summary>

- reference images: source frames of shots #185, #186, #187 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 1>)
[Shot 2] At 00:03.267, the camera cuts to: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 2>)
[Shot 3] At 00:05.900, the camera cuts to: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G13 · shots #194 · 3.9s</summary>

- reference images: source frames of shots #194 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] "Up next" teaser: white lattice/chair-like sculptures on a grey floor, slow camera move. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G14 · shots #195, #196 · 8.9s</summary>

- reference images: source frames of shots #195, #196 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] "Up next" teaser: white lattice/chair-like sculptures on a grey floor, slow camera move. (composition: <Picture 1>)
[Shot 2] At 00:05.067, the camera cuts to: "Up next" teaser: white lattice/chair-like sculptures on a grey floor, slow camera move. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>Prompt guides for MiniMax H3 / H3 Max</summary>

- https://huggingface.co/MiniMaxAI/MiniMax-H3/raw/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- https://huggingface.co/MiniMaxAI/MiniMax-H3/raw/main/docs/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md
- https://platform.minimax.io/docs/api-reference/video-generation-v2-create
- https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide.md

</details>

### Code build

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #1 (0.0–3.9s)
- Part 2: shots #3–#5 (10.2–42.5s)
- Part 3: shots #13–#22 (74.1–122.3s); #13 use real screen recordings
- Part 4: shots #26, #27 (142.3–148.7s)
- Part 5: shots #31 (162.9–170.1s)
- Part 6: shots #36–#39 (186.0–217.2s)
- Part 7: shots #62–#64 (327.6–474.5s)
- Part 8: shots #80–#83 (580.2–682.7s)
- Part 9: shots #89, #90 (703.2–727.6s)
- Part 10: shots #92–#101 (734.2–1295.7s)
- Part 11: shots #115 (1338.2–1356.3s)
- Part 12: shots #119–#122 (1380.6–1497.0s)
- Part 13: shots #154, #155 (1627.9–1643.6s)
- Part 14: shots #166–#173 (1673.8–2017.0s)
- Part 15: shots #178–#180 (2078.3–2110.4s)
- Part 16: shots #189, #190 (2137.4–2146.0s); #189, #190 use real screen recordings
- Part 17: shots #192 (2154.5–2158.9s); #192 use real screen recordings
- Part 18: shots #198 (2219.9–2239.9s)

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- kinetic type: Word-by-word spring() entrances (offset + scale + opacity), highlight boxes on key words; match font, size and leading from the frame
- particles / point cloud: Three.js particle system (points sampled on the target shape, morph between shapes, bloom), rendered frame by frame with @remotion/three
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame
- UI / document: HTML / CSS cards and layout matched to the frame (radius, shadow, type sizes), elements enter with spring(); a real UI can be screen-recorded
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()

Particle shots: what shape the particles form in each shot and how it moves decides whether the remake works; chapter cards, labels and counters go in an HTML layer on top. Build shot by shot from the table below, not one shared background.

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #1 | 0.0–3.9s | kinetic type | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000000 · #000204 · drawn #403f57 #995420 #c28d78 #e3e4e3 | This is part of a series of guest videos, see the end for more details / This is a guest video from |
| #3 | 10.2–28.5s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static frame, elements move inside it | ground #000000 · #0e0e0a · drawn #443b1c #322809 #7c6623 #cbac4a | — |
| #4 | 28.5–33.8s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #080a03 #131109 #1d1a0e #282414 · drawn #2c2714 #443d23 #695d35 | — |
| #5 | 33.8–42.5s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000000 · #000400 #030e06 #06170d #092210 · drawn #0f2a14 #114d27 #494b35 | — |
| #13 | 74.1–84.8s | particles / point cloud | Screen capture: source code in a dark editor / YouTube channel page with video thumbnails. | static | ground #000100 · #202820 #040807 #20231e · drawn #4f483c #35382f #5a605a #7c7e77 | 135 |
| #14 | 84.8–85.9s | vector shapes | Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black. | static | white | — |
| #15 | 85.9–86.7s | vector shapes | Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black. | static | white, yellow, green | — |
| #16 | 86.7–87.2s | vector shapes | Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black. | static | white, yellow, green | — |
| #17 | 87.2–118.1s | particles / point cloud | Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black. | static | ground #000000 · #6a6956 #f3e8c6 #55574c #353834 · drawn #737166 #555347 #f6eec6 #959288 | TRANSFORMER |
| #18 | 118.1–118.9s | vector shapes | Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black. | static | white, yellow, green | — |
| #19 | 118.9–119.5s | vector shapes | Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black. | static | white, yellow, green | — |
| #20 | 119.5–119.9s | vector shapes | Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black. | static | white, yellow, green | — |
| #21 | 119.9–120.9s | vector shapes | Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black. | static | white | — |
| #22 | 120.9–122.3s | vector shapes | Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black. | static | white, green | — |
| #26 | 142.3–143.0s | vector shapes | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | push in 11%/s, picture drifts up | ground #000000 · #060203 #0d0605 #060603 #0d0b06 | — |
| #27 | 143.0–148.7s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #e2dedb #cdc9c6 #553222 #2d2822 · drawn #ded6d1 #7e563d #a99180 #3b3121 | CLIP |
| #31 | 162.9–170.1s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #0e0f0d #30312a #413f36 #1b1f19 · drawn #7c7460 #4c4b3e #2c3127 #bdab89 | ENCODER / man |
| #36 | 186.0–189.7s | UI / document | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #020202 · #181818 #292926 #41413e #848484 · drawn #827f7b #656761 #4e354b #a6a4a3 | — |
| #37 | 189.7–199.2s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #0b0d0a #2f2e28 #3d3d38 #191b15 · drawn #322f23 #87816f #595951 #5b4910 | 100 / 99 |
| #38 | 199.2–211.2s | vector shapes | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000102 · #050a0b #0b1112 #3d3a2e #1f1f1b · drawn #393035 #75635c #9e886b #cbaac4 | DDPM / DDIM |
| #39 | 211.2–217.2s | data chart | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000000 · #060a06 #0d0605 #000202 #000302 · drawn #927859 #775a3d #bb8c54 #36372d | Jong shadow on the sand* / A lone tree standing in the / middle of a desert, under the / harsh light of midday, casting a |
| #62 | 327.6–383.8s | kinetic type | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #3a1b10 · #4e2514 #e2d4c3 #63321b #d0c2b5 · drawn #e0d0c1 #b6a494 #874826 #736e68 | Pre-training / A photo ef a man |
| #63 | 383.8–454.3s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #0d0f0c #1d1e18 #2d2d22 #413d31 · drawn #333626 #91835e #605d44 #c1b090 | man / WORD / COSINE SIMILARITY / TOP MATCHES |
| #64 | 454.3–474.5s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #151a15 #2d2f25 #1e1f26 #43433e · drawn #2f322c #58574d #7a7974 #a9aaa6 | COSINE SIMILARITY / IMAGE / ENCODER / [0.21-0.12,...0.71] |
| #80 | 580.2–612.3s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #131415 · #181a19 #222625 #363628 · drawn #4e4d45 #918f83 #168483 | — |
| #81 | 612.3–643.8s | UI / document | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #141414 · #906c4b #9d7d68 #ad8455 #745e45 · drawn #ac855d #906e4d #584f47 #bcaf9c | Stable / A lone tree standing in the middle ofa / Diffusion / desert, under the harsh light of midday, / casting a long shadow on the sand / casting a long shadow on the sand* |
| #82 | 643.8–647.8s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #131415 · #161616 #1b1b1b #212223 #262929 · drawn #585858 #3b3b3b #878787 #bfbfbf | — |
| #83 | 647.8–682.7s | data chart | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #191a1b · #767877 #2e2e2b #5e5d5c #45453e · drawn #7f7e7e #636563 #a8a6a5 #493142 | — |
| #89 | 703.2–712.2s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #040c05 #09170d #11200f #223014 · drawn #1b3116 #414e25 #efc430 #907826 | — |
| #90 | 712.2–727.6s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000202 · #021610 #182a1b #565325 · drawn #24363e #cb15ce #d5b22d #0dbed5 | — |
| #92 | 734.2–785.9s | vector shapes | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000000 · #12130d · drawn #757567 #39332a #a0a093 #e7d3dc | y |
| #93 | 785.9–796.5s | UI / document | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000000 · #7b7b7b #646361 #292929 #131312 · drawn #7c7a79 #595654 #979594 #c4beb7 | +Noise |
| #94 | 796.5–878.3s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000000 · #0c0d08 #7c7c7c #1b1b18 #464441 · drawn #7f7d7a #39331e #5f5b4f #b6ad9b | +Noise |
| #95 | 878.3–900.2s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000302 · #070d09 #141710 #24291d #3e4031 · drawn #383520 #4f544a #86947f | Points move away / from / spiral on average |
| #96 | 900.2–994.1s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #030502 #0a0d02 #161304 #2c240a · drawn #302e18 #625733 #08717c #ab9a65 | — |
| #97 | 994.1–1059.1s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #040807 #070e0d #111512 #191c19 · drawn #2c2d1f #484c46 #139aae #9b628d | X100 / f(x100,t / Stable / A lone tree standing in the middle of a / Diffusion / desert, under the harsh light of midday. |
| #98 | 1059.1–1065.8s | UI / document | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000000 · #906c4b #9e7d68 #ad8455 #715c42 · drawn #a57f5f #8e6b4b #5b4d3e #bb9c78 | Stable / A lone tree standing in the middle of a / Diffusion / desert, under the harsh light of midday, / casting a long shadow on the sand / RANDOM STEPS |
| #99 | 1065.8–1173.7s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000000 · #926c4d #100f06 #9e7d68 · drawn #2d2c1c #977359 #465d5b | — |
| #100 | 1173.7–1225.7s | vector shapes | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000000 · #99785e #82644c #63513f #483b2d · drawn #a88368 #926c4b #5b4933 #b5bcc6 | — |
| #101 | 1225.7–1295.7s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #090c0b #26261b · drawn #313224 #676052 #9f9394 #236f8a | t=0.02 / X100 |
| #115 | 1338.2–1356.3s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #030303 · #060a08 #111310 #1a1b19 #0e2525 · drawn #2c2f28 #125b59 #577d7c | diffusion process, running backwards in time and given by the reverse-time SDE: / (6) / dx=[fx,t-gtVxlogpx)/dt+gtdw / dx=f(x.t)-g(tVxlogpxdt+g(tdw / where w is a standard Wiener process when time flows backwards from T to 0, and dt is an / where w is a standard Wjener process whe time flows backwards from T to 0, and dt is an |
| #119 | 1380.6–1432.1s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #090f0e #191916 #282b27 #3b3933 · drawn #23302c #4c4942 #847a66 #1e6564 | DIFFERENTSTEPSIZES / STOCHASTIC DIFFERENTIAL EQUATION (SDE) / ORDINARY DIFFERENTIAL EQUATION (ODE) |
| #120 | 1432.1–1444.3s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #936b4d #060a06 #9c7d6a #10100c · drawn #977459 #2f2e21 | — |
| #121 | 1444.3–1446.2s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000002 · #080b07 #1c1d14 #210f3d #213f1a · drawn #2c2925 #b41c6d #175eb2 #63a721 | — |
| #122 | 1446.2–1497.0s | vector shapes | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000202 · #9e7f59 #1b161c #7c6445 #353327 · drawn #957555 #33382c #58698a #b2abb8 | DDPM |
| #154 | 1627.9–1634.7s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #0a0e06 #241e0a #004b55 #013840 · drawn #312c0f #0a5c69 #12abc1 #8e7426 | X100 |
| #155 | 1634.7–1643.6s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #060a08 #090f0e #111512 #191c19 · drawn #3b3b34 #272822 #565854 #8b8b86 | — |
| #166 | 1673.8–1696.2s | kinetic type | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000000 · #8c7c63 #826b4f #6b5944 #9e794c · drawn #ad8353 #9a886f #7c684f #474139 | Stable / A Jone tree standing in the middle of a desert, / Diffusion / under the harsh light of midday, casting a long. / shadow on the sand / under the harsh light of midday, casting a long  |
| #167 | 1696.2–1841.3s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #060a08 #0a100f #121613 #181b17 · drawn #332f22 #536d6b #c1a44b | t=0.60 / f(xt,cat) |
| #168 | 1841.3–1936.9s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #030e06 #081a0c #262721 #0f2b14 · drawn #1a2f17 #4c5133 #c29314 | t=0.61 / f(x,t,cat) / CONDITIONAL MOCEL / f(x,t) |
| #169 | 1936.9–1958.3s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000302 · #0a1b14 #301030 #463b19 #705930 · drawn #1a381e #4a1d3c #8c705d #e8c148 | — |
| #170 | 1958.3–1979.7s | particles / point cloud | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000102 · #060b0c #171916 · drawn #233031 #52517f #dab42f #db12dc | — |
| #171 | 1979.7–1987.9s | kinetic type | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000000 · #867760 #736047 #99754a #a68964 · drawn #9b7e5c #7c6850 #b09470 #4c463e | A lone tree standing in the / Stable / middle of a desert, under the / Diffusion / harsh light of midday, casting a / CONDITIONING |
| #172 | 1987.9–2005.8s | data chart | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #b26d2a #8b653c #aa814f #cb8f46 · drawn #9b896f #846646 #c18543 #353f32 | Diffusion / A lone tree standing in the / Stable / middle of a desert, under the / *A lone tree standing in the / harsh light of midday, casting a |
| #173 | 2005.8–2017.0s | data chart | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #9e774d #8a6a42 #ac8353 #745734 · drawn #947756 #755d43 #af926c #2c3d2e | *A lone tree standing in the / middle of a desert, under the / harsh light of midday, casting a / Jong shadow on the sand* |
| #178 | 2078.3–2098.9s | UI / document | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #161312 #915b3a #a4795f #665144 · drawn #8a593c #d5c8c3 #362f25 #a98b77 | — |
| #179 | 2098.9–2105.1s | vector shapes | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #0f140d · drawn #262d14 #c69615 #47532c #897b4e | f(x,t,cat) / f(x,t) |
| #180 | 2105.1–2110.4s | data chart | Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly. | static | ground #000100 · #967752 #846746 #a8875f #6f593a · drawn #907657 #aa906d #735e47 #283a2c | *A lone tree standing in the / middle of a desert, under the / harsh light of midday, casting a / Jong shadow on the sand* |
| #189 | 2137.4–2139.8s | particles / point cloud | Screen capture: source code in a dark editor / YouTube channel page with video thumbnails. | static | ground #0a0a0a · #232326 #3f3f3c #391814 #52796f · drawn #4d413f #836d5b #31a280 #bca88b | W / M=E-csin / Welch Labs |
| #190 | 2139.8–2146.0s | particles / point cloud | Screen capture: source code in a dark editor / YouTube channel page with video thumbnails. | picture drifts up | ground #0b0b0b · #2c2020 #403e3e #6f6a64 #9b8e7c · drawn #5a443e #9b8976 #e3dfde #319a7e | W / Welch Labs / SCALING / LAWS |
| #192 | 2154.5–2158.9s | particles / point cloud | Screen capture: source code in a dark editor / YouTube channel page with video thumbnails. | picture drifts down | ground #0a0a0a · #232425 #3d3e3a #311314 #606052 · drawn #53403e #877866 #29a17a #bfb9aa | LAW'S / MINMUM / LOCAL / Welch Labs |
| #198 | 2219.9–2239.9s | particles / point cloud | End credits: patron names in columns on black, scrolling. | static | ground #000100 · #0a100f #272929 #313534 #191c19 · drawn #555853 #373a35 #81827c | These videos are unsponsored, instead funded by viewers. / ft Clicky Stuffs / t Clicky Stuffs |

**Picture scenes** (a new scene whenever what is drawn moves or changes shape as a whole inside a shot. `frames/` holds first / middle / last full-size frames per scene, `scene_XX_layer.png` the drawn layer of the middle frame (background and text removed, alpha by how strongly it stands out), `frames/points/scene_XX.json` samples of that layer, one `x y r g b a` per row with x, y in 0–1. Place particles, trace lines or redraw shapes from these instead of guessing from a description. `track` in `frames/scenes.json` follows the layer's centre and spread over time)

| Scene | Shot | Time | Ground | Background glow | Drawn colours | Pieces | Area (x0 y0 x1 y1) | Motion |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #1 | 0.0–1.5s | #000000 | #21252f, centre (0.49, 0.45), radius 0.15 | #3f312b #cbcccb #536491 | 156 | 0.20 0.07 0.70 0.92 | near still |
| scene_02 | #1 | 1.5–3.9s | #000000 | #9f6050, centre (0.58, 0.70), radius 0.12 | #3e3d5f #a56032 #dcb5aa | 231 | 0.07 0.11 0.76 0.92 | morphs in from the last scene, pans (+0.0%, +2.2%)/s |
| scene_03 | #3 | 10.2–28.5s | #010101 | #211d07, centre (0.50, 0.53), radius 0.14 | #3a3412 #6f622d #e1c339 | 382 | 0.30 0.16 0.70 0.85 | near still |
| scene_04 | #4 | 28.5–33.8s | #000200 | #0d0f09, centre (0.54, 0.47), radius 0.26 | #2e2e1d #534d29 #927e30 | 807 | 0.17 0.03 0.82 0.97 | near still |
| scene_05 | #5 | 33.8–42.5s | #000200 | #0a160b, centre (0.49, 0.65), radius 0.15 | #153118 #0f6029 #62613d | 458 | 0.03 0.05 0.94 0.96 | near still |
| scene_06 | #14 | 84.8–85.9s | #000000 | #6d715b, centre (0.50, 0.50), radius 0.29 | #8b8e76 #6a704f #aaae9b | 539 | 0.15 0.16 0.84 0.84 | — |
| scene_07 | #15 | 85.9–86.7s | #000000 | #6e6866, centre (0.49, 0.50), radius 0.29 | #85837d #a2a19f #65655b | 608 | 0.15 0.16 0.84 0.84 | — |
| scene_08 | #16 | 86.7–87.2s | #000000 | #686c68, centre (0.50, 0.50), radius 0.29 | #828887 #636a63 #a0a7ab | 557 | 0.15 0.16 0.84 0.84 | — |
| scene_09 | #17 | 87.2–88.7s | #000000 | #656b68, centre (0.43, 0.50), radius 0.25 | #7d8482 #5f6660 #99a0a3 | 494 | 0.13 0.20 0.73 0.80 | — |
| scene_10 | #17 | 88.7–99.2s | #000000 | #61624d, centre (0.17, 0.51), radius 0.13 | #7d7c67 #5c5b49 #9f9e8a | 64 | 0.04 0.36 0.61 0.65 | morphs in from the last scene |
| scene_11 | #17 | 99.2–112.9s | #000000 | #a09b7a, centre (0.39, 0.41), radius 0.15 | #f7f6cd #8c8680 #635e55 | 153 | 0.04 0.27 0.76 0.65 | morphs in from the last scene |
| scene_12 | #17 | 112.9–118.1s | #000000 | #8b836f, centre (0.17, 0.45), radius 0.12 | #f5eac3 #53534c #948c81 | 83 | 0.04 0.26 0.83 0.66 | morphs in from the last scene |
| scene_13 | #18 | 118.1–118.9s | #000000 | #6d6a69, centre (0.49, 0.50), radius 0.29 | #86857f #67665d #a4a4a2 | 577 | 0.15 0.16 0.84 0.84 | — |
| scene_14 | #19 | 118.9–119.5s | #000000 | #6b6a56, centre (0.49, 0.51), radius 0.29 | #7f806b #61634c #999b8b | 529 | 0.15 0.16 0.84 0.84 | — |
| scene_15 | #20 | 119.5–119.9s | #000000 | #716e59, centre (0.49, 0.51), radius 0.29 | #878770 #676851 #a7a58f | 564 | 0.15 0.16 0.84 0.84 | — |
| scene_16 | #21 | 119.9–120.9s | #000000 | #72715a, centre (0.49, 0.53), radius 0.28 | #82836a #5e624b #a1a18b | 525 | 0.15 0.16 0.84 0.84 | — |
| scene_17 | #22 | 120.9–122.3s | #000000 | #76785c, centre (0.49, 0.57), radius 0.26 | #7b7f60 #9c9d87 #4c5441 | 414 | 0.15 0.16 0.84 0.84 | — |
| scene_18 | #26 | 142.3–143.0s | #000000 | #1c1614, centre (0.17, 0.49), radius 0.11 | #2d2826 #292523 #292824 | 14 | 0.05 0.43 0.31 0.57 | — |
| scene_19 | #27 | 143.0–148.7s | #000000 | #947464, centre (0.17, 0.49), radius 0.11 | #554330 #9b7d67 #d4c8bd | 487 | 0.03 0.34 0.93 0.69 | zoom in 18%/s, pans (+9.4%, +2.1%)/s |
| scene_20 | #31 | 162.9–170.1s | #000000 | #3a3527, centre (0.17, 0.59), radius 0.10 | #8f8a7a #404033 #6d6a53 | 17 | 0.03 0.03 0.97 0.97 | zoom out 2%/s, turns anticlockwise 0.5°/s, pans (-0.1%, +0.6%)/s |
| scene_21 | #36 | 186.0–189.7s | #000000 | #585858, centre (0.53, 0.24), radius 0.19 | #84827e #64575d #a8a9a6 | 38 | 0.04 0.04 0.96 0.97 | near still |
| scene_22 | #37 | 189.7–199.2s | #000000 | #0f0f0c, centre (0.50, 0.50), radius 0.26 | #8e897c #5f5b51 #34321c | 101 | 0.04 0.04 0.96 0.97 | zoom in 1%/s, pans (-0.6%, +0.6%)/s |
| scene_23 | #38 | 199.2–204.9s | #000000 | #78706b, centre (0.48, 0.80), radius 0.14 | #937f6b #565349 #b3b9c2 | 192 | 0.04 0.04 0.96 0.97 | zoom out 9%/s |
| scene_24 | #38 | 204.9–211.2s | #000000 | #201319, centre (0.48, 0.46), radius 0.27 | #46284a #a19463 #b407b8 | 485 | 0.04 0.04 0.96 0.96 | morphs in from the last scene, zoom in 5%/s, pans (-6.3%, +0.2%)/s |
| scene_25 | #39 | 211.2–217.2s | #000000 | #ad8554, centre (0.70, 0.46), radius 0.23 | #af804a #6e573a #8f8a7c | 144 | 0.04 0.04 0.96 0.96 | near still |
| scene_26 | #62 | 327.6–329.1s | #100904 | #62615c, centre (0.52, 0.57), radius 0.19 | #579198 #595a55 #51787a | 7 | 0.33 0.36 0.69 0.73 | near still |
| scene_27 | #62 | 329.1–335.4s | #100904 | #62605b, centre (0.52, 0.60), radius 0.19 | #f5f5f3 #687471 #ce5829 | 51 | 0.12 0.33 0.69 0.82 | morphs in from the last scene |
| scene_28 | #62 | 335.4–347.6s | #562918 | #e6dacb, centre (0.51, 0.58), radius 0.30 | #e0d1c3 #baa590 | 91 | 0.22 0.05 0.80 0.96 | morphs in from the last scene, zoom in 1%/s |
| scene_29 | #62 | 347.6–364.1s | #e2d2c1 | #d6c2b1, centre (0.30, 0.54), radius 0.12 | #afa198 #706b65 #78472c | 75 | 0.00 0.00 0.95 0.97 | morphs in from the last scene, zoom out 2%/s |
| scene_30 | #62 | 364.1–383.8s | #552917 | #e7dbca, centre (0.51, 0.58), radius 0.30 | #e0d1c2 #b9a48d | 83 | 0.22 0.05 0.80 0.96 | morphs in from the last scene, zoom out 1%/s |
| scene_31 | #63 | 383.8–388.3s | #000200 | #74654c, centre (0.10, 0.29), radius 0.09 | #817653 #afa176 #dac6aa | 7 | 0.04 0.17 0.18 0.42 | near still |
| scene_32 | #63 | 388.3–399.1s | #000200 | #74664c, centre (0.10, 0.48), radius 0.13 | #8e8662 #c8b999 #3c523e | 55 | 0.04 0.17 0.76 0.82 | morphs in from the last scene, pans (-0.1%, +1.4%)/s |
| scene_33 | #63 | 399.1–454.3s | #000200 | #343124, centre (0.21, 0.45), radius 0.11 | #817d5e #434435 #c6b791 | 69 | 0.10 0.15 0.87 0.93 | morphs in from the last scene |
| scene_34 | #64 | 454.3–474.5s | #000200 | #4e4f49, centre (0.15, 0.15), radius 0.08 | #74756b #3f423d #a7a9a5 | 34 | 0.10 0.07 0.81 0.74 | near still |
| scene_35 | #80 | 580.2–582.7s | #161616 | #413f33, centre (0.41, 0.39), radius 0.20 | #686c68 #3e4644 #8e9089 | 9 | 0.29 0.23 0.92 0.58 | turns clockwise 7.3°/s, pans (-0.1%, +3.5%)/s |
| scene_36 | #80 | 582.7–590.2s | #161616 | #39362d, centre (0.37, 0.47), radius 0.20 | #525551 #ced1cd #8b8e89 | 132 | 0.04 0.30 0.93 0.69 | morphs in from the last scene |
| scene_37 | #80 | 590.2–592.0s | #161616 | #1e1e1e, centre (0.59, 0.52), radius 0.12 | #2d2d2d #2c2c2c #2e2e2e | 38 | 0.04 0.31 0.60 0.65 | morphs in from the last scene |
| scene_38 | #80 | 592.0–596.0s | #161616 | #252320, centre (0.68, 0.51), radius 0.09 | #7c7b77 #41403e #cdc39e | 79 | 0.08 0.32 0.93 0.57 | morphs in from the last scene |
| scene_39 | #80 | 596.0–600.7s | #161616 | #29271d, centre (0.79, 0.61), radius 0.12 | #343c34 #35b1a2 #908653 | 44 | 0.07 0.32 0.95 0.64 | morphs in from the last scene |
| scene_40 | #80 | 600.7–602.5s | #161616 | #29271d, centre (0.79, 0.61), radius 0.12 | #343c34 #35b1a2 #908653 | 44 | 0.07 0.32 0.95 0.64 | morphs in from the last scene |
| scene_41 | #80 | 602.5–612.3s | #161616 | #29271d, centre (0.76, 0.60), radius 0.13 | #353c35 #63997c #f7f7f7 | 44 | 0.08 0.32 0.95 0.64 | morphs in from the last scene |
| scene_42 | #81 | 612.3–629.3s | #161616 | #9f7d53, centre (0.24, 0.56), radius 0.18 | #a07b50 #b89163 #7b6246 | 184 | 0.08 0.19 0.42 0.90 | near still |
| scene_43 | #81 | 629.3–643.8s | #161616 | #a07e55, centre (0.49, 0.57), radius 0.27 | #8a6a4c #a8835e #cbc0ad | 104 | 0.08 0.12 0.90 0.91 | morphs in from the last scene |
| scene_44 | #82 | 643.8–647.8s | #161616 | #2f2f2f, centre (0.35, 0.45), radius 0.18 | #404040 #575757 #d2d2d2 | 6 | 0.10 0.29 0.96 0.69 | — |
| scene_45 | #83 | 647.8–682.7s | #161616 | #5a5b5a, centre (0.54, 0.21), radius 0.16 | #80807f #665c60 #aaaaa8 | 18 | 0.22 0.10 0.82 0.47 | near still |
| scene_46 | #89 | 703.2–712.2s | #000200 | #171c09, centre (0.47, 0.48), radius 0.26 | #22361b #44642c #ebcb2a | 732 | 0.08 0.03 0.91 0.97 | near still |
| scene_47 | #90 | 712.2–720.2s | #000200 | #320c35, centre (0.46, 0.44), radius 0.24 | #3a2d43 #d803dc #e5c72d | 709 | 0.17 0.04 0.82 0.94 | near still |
| scene_48 | #90 | 720.2–727.6s | #000200 | #0b5c5a, centre (0.49, 0.50), radius 0.10 | #144f37 #dd747c #12e3e3 | 732 | 0.10 0.04 0.91 0.97 | morphs in from the last scene |
| scene_49 | #92 | 734.2–735.7s | #000200 | #7f684b, centre (0.50, 0.48), radius 0.11 | #948e73 #7c6237 #d4c4a9 | 10 | 0.39 0.32 0.61 0.69 | pans (+14.4%, +0.0%)/s |
| scene_50 | #92 | 735.7–739.0s | #000200 | #93793c, centre (0.66, 0.46), radius 0.13 | #a88f4f #6d5c37 #d5c08e | 28 | 0.17 0.32 0.81 0.69 | morphs in from the last scene, zoom in 2%/s, pans (+0.6%, +0.4%)/s |
| scene_51 | #92 | 739.0–746.0s | #000200 | #b0aca2, centre (0.81, 0.69), radius 0.21 | #a4ad9a #707668 | 24 | 0.17 0.32 0.99 0.98 | morphs in from the last scene, zoom in 8%/s, pans (-2.2%, +3.0%)/s |
| scene_52 | #92 | 746.0–749.2s | #000200 | #2c2b2f, centre (0.71, 0.46), radius 0.07 | #b0b996 #c322c6 #33bec8 | 1 | 0.66 0.42 0.76 0.51 | morphs in from the last scene, zoom in 40%/s, turns clockwise 3.8°/s, pans (-9.9%, +10.1%)/s, points wander |
| scene_53 | #92 | 749.2–766.0s | #000200 | #140d12, centre (0.24, 0.42), radius 0.08 | #3b3933 #84b29a #d31dd6 | 9 | 0.02 0.05 0.96 0.97 | morphs in from the last scene |
| scene_54 | #92 | 766.0–770.0s | #000200 | #3b3c40, centre (0.44, 0.27), radius 0.08 | #3c3c3b #8b8eb8 #f7f8fc | 10 | 0.02 0.06 0.57 0.90 | morphs in from the last scene |
| scene_55 | #92 | 770.0–772.2s | #000200 | #0c080b, centre (0.42, 0.32), radius 0.08 | #4e504b #64907f #c617c1 | 7 | 0.04 0.05 0.64 0.93 | morphs in from the last scene, zoom out 21%/s, pans (+14.4%, -8.5%)/s |
| scene_56 | #92 | 772.2–785.9s | #000200 | #0d0d05, centre (0.49, 0.50), radius 0.10 | #625e46 #dabc37 #3d3312 | 33 | 0.29 0.08 0.73 0.86 | morphs in from the last scene |
| scene_57 | #93 | 785.9–796.5s | #010101 | #4e4e4d, centre (0.52, 0.39), radius 0.16 | #80807e #5b5a57 #b3b0aa | 24 | 0.15 0.29 0.84 0.64 | near still |
| scene_58 | #94 | 796.5–798.7s | #000200 | #090903, centre (0.43, 0.57), radius 0.12 | #363120 #c2a02e #655c37 | 82 | 0.21 0.10 0.69 0.96 | zoom in 11%/s, pans (-4.9%, +4.9%)/s |
| scene_59 | #94 | 798.7–805.5s | #000200 | — | #414135 #212119 #a5965c | 5 | 0.03 0.08 0.56 0.95 | morphs in from the last scene |
| scene_60 | #94 | 805.5–810.0s | #000200 | #150b14, centre (0.33, 0.45), radius 0.07 | #3b3931 #8db895 #d71dd9 | 7 | 0.04 0.04 0.58 0.94 | morphs in from the last scene |
| scene_61 | #94 | 810.0–827.0s | #000200 | — | #454234 #232215 #a6975c | 39 | 0.04 0.08 0.72 0.95 | morphs in from the last scene |
| scene_62 | #94 | 827.0–854.5s | #000200 | #2c250a, centre (0.48, 0.51), radius 0.11 | #3d3611 #685b24 #c3ad43 | 262 | 0.33 0.24 0.61 0.75 | morphs in from the last scene, zoom out 2%/s, pans (+0.9%, -0.8%)/s |
| scene_63 | #94 | 854.5–856.7s | #000200 | #0c0c04, centre (0.55, 0.49), radius 0.14 | #3a351d #d4ad2b #836f2b | 78 | 0.17 0.10 0.91 0.92 | morphs in from the last scene, zoom in 46%/s, pans (-15.0%, +19.4%)/s |
| scene_64 | #94 | 856.7–859.5s | #000200 | #0c0c03, centre (0.76, 0.50), radius 0.12 | #312d0e #615318 #c2a42e | 3 | 0.06 0.28 0.91 0.90 | morphs in from the last scene, zoom in 5%/s, pans (-1.6%, +2.9%)/s |
| scene_65 | #94 | 859.5–878.3s | #000200 | #4c4c4b, centre (0.52, 0.67), radius 0.17 | #7d7c78 #4f4d41 #b5b1a3 | 63 | 0.16 0.14 0.87 0.91 | morphs in from the last scene |
| scene_66 | #95 | 878.3–885.8s | #000200 | #0f0f06, centre (0.55, 0.51), radius 0.11 | #3d360e #6a6654 #9b8328 | 30 | 0.02 0.09 0.89 0.97 | zoom out 3%/s, pans (+0.9%, -2.1%)/s |
| scene_67 | #95 | 885.8–900.2s | #000500 | #3b3034, centre (0.81, 0.14), radius 0.15 | #4a4931 #748471 | 176 | 0.03 0.01 0.98 0.95 | morphs in from the last scene |
| scene_68 | #96 | 900.2–901.7s | #000200 | #0d0c03, centre (0.67, 0.42), radius 0.11 | #302d12 #50471b #a79246 | 28 | 0.01 0.10 0.89 0.98 | zoom in 15%/s, pans (-5.7%, +8.9%)/s |
| scene_69 | #96 | 901.7–930.7s | #000200 | #0d110b, centre (0.66, 0.45), radius 0.15 | #363615 #108f8b #bdad67 | 11 | 0.10 0.26 0.93 0.89 | morphs in from the last scene |
| scene_70 | #96 | 930.7–932.4s | #000200 | #11100c, centre (0.69, 0.59), radius 0.17 | #343516 #10908c #a5944d | 20 | 0.10 0.26 0.93 0.89 | morphs in from the last scene |
| scene_71 | #96 | 932.4–935.2s | #000200 | #11100c, centre (0.69, 0.59), radius 0.17 | #393b22 #a49c74 #159995 | 70 | 0.05 0.24 0.93 0.98 | morphs in from the last scene |
| scene_72 | #96 | 935.2–944.9s | #000400 | #191e18, centre (0.54, 0.39), radius 0.25 | #2f322a #605e4b | 737 | 0.07 0.03 0.96 0.96 | morphs in from the last scene |
| scene_73 | #96 | 944.9–957.4s | #000200 | #0a0a03, centre (0.53, 0.49), radius 0.11 | #1f4333 #13a09d #b19e4d | 9 | 0.04 0.26 0.94 0.98 | morphs in from the last scene |
| scene_74 | #96 | 957.4–974.9s | #000200 | #0c0c05, centre (0.49, 0.55), radius 0.16 | #2d2e25 #5c5947 #b69931 | 484 | 0.13 0.04 0.86 0.96 | morphs in from the last scene, zoom out 5%/s, pans (+3.2%, -3.5%)/s |
| scene_75 | #96 | 974.9–985.4s | #000200 | #211d07, centre (0.50, 0.53), radius 0.14 | #3a3411 #70632e #dfc237 | 366 | 0.29 0.15 0.71 0.88 | morphs in from the last scene |
| scene_76 | #96 | 985.4–994.1s | #000200 | #2c2608, centre (0.51, 0.53), radius 0.15 | #3c3611 #6d6129 #e1c338 | 593 | 0.23 0.08 0.75 0.89 | morphs in from the last scene |
| scene_77 | #97 | 994.1–1002.4s | #000200 | #11120c, centre (0.51, 0.50), radius 0.19 | #2f3125 #52554a #898d83 | 577 | 0.12 0.04 0.88 0.97 | zoom in 3%/s, pans (-1.3%, +1.6%)/s |
| scene_78 | #97 | 1002.4–1036.6s | #000200 | #0c150d, centre (0.54, 0.52), radius 0.21 | #463c23 #b402b9 #20c9cc | 28 | 0.10 0.27 0.92 0.87 | morphs in from the last scene, zoom out 2%/s, pans (+0.8%, -0.9%)/s |
| scene_79 | #97 | 1036.6–1059.1s | #000200 | #10120d, centre (0.51, 0.50), radius 0.22 | #313429 #5c5f57 #949891 | 461 | 0.08 0.03 0.94 0.97 | morphs in from the last scene |
| scene_80 | #98 | 1059.1–1065.8s | #010101 | #9f7c53, centre (0.49, 0.57), radius 0.26 | #a17e5e #87674b #bb9466 | 181 | 0.08 0.22 0.89 0.90 | near still |
| scene_81 | #99 | 1065.8–1068.8s | #000200 | — | #3c3c33 #484216 #2b290f | 86 | 0.30 0.23 0.76 0.95 | zoom in 9%/s, pans (+4.4%, +13.5%)/s |
| scene_82 | #99 | 1068.8–1075.3s | #000200 | #040501, centre (0.65, 0.93), radius 0.10 | #3e380f #505143 | 46 | 0.22 0.09 0.95 0.98 | morphs in from the last scene |
| scene_83 | #99 | 1075.3–1077.8s | #000200 | #0a0b02, centre (0.38, 0.46), radius 0.13 | #3f370f #57543e #ebc936 | 47 | 0.23 0.12 0.94 0.97 | morphs in from the last scene |
| scene_84 | #99 | 1077.8–1084.8s | #000200 | #080a07, centre (0.40, 0.48), radius 0.10 | #3d3711 #525346 #bec2bd | 56 | 0.16 0.10 0.95 0.98 | morphs in from the last scene |
| scene_85 | #99 | 1084.8–1126.5s | #000200 | #090a05, centre (0.53, 0.72), radius 0.14 | #2f3022 #535d51 | 366 | 0.22 0.17 0.95 0.99 | morphs in from the last scene, zoom out 1%/s, pans (-0.3%, -0.9%)/s |
| scene_86 | #99 | 1126.5–1145.5s | #000200 | #1c1e1e, centre (0.48, 0.49), radius 0.13 | #35352f #7cc668 #a455bb | 486 | 0.32 0.16 0.69 0.83 | morphs in from the last scene, zoom in 2%/s |
| scene_87 | #99 | 1145.5–1147.5s | #000200 | #1b2222, centre (0.50, 0.55), radius 0.24 | #322c30 #2fa762 #ad276a | 501 | 0.12 0.04 0.91 0.97 | morphs in from the last scene |
| scene_88 | #99 | 1147.5–1153.8s | #000200 | #0d0c08, centre (0.48, 0.51), radius 0.12 | #262920 #434330 | 517 | 0.21 0.04 0.80 0.95 | morphs in from the last scene |
| scene_89 | #99 | 1153.8–1156.8s | #000200 | — | #3d3710 #e7261f | 89 | 0.25 0.06 0.70 0.93 | morphs in from the last scene, zoom in 2%/s, pans (+0.1%, -0.8%)/s |
| scene_90 | #99 | 1156.8–1162.3s | #000200 | #937158, centre (0.21, 0.46), radius 0.14 | #8f6a4e #9c7e6d #3f3914 | 83 | 0.08 0.24 0.59 0.70 | morphs in from the last scene |
| scene_91 | #99 | 1162.3–1173.7s | #000200 | #81634d, centre (0.10, 0.46), radius 0.11 | #916a4e #9f806b #3e3812 | 91 | 0.03 0.24 0.60 0.71 | morphs in from the last scene |
| scene_92 | #100 | 1173.7–1225.7s | #000200 | #857d74, centre (0.42, 0.43), radius 0.22 | #9e7b5f #6c533a #b5b5ba | 69 | 0.03 0.09 0.94 0.93 | near still |
| scene_93 | #101 | 1225.7–1229.5s | #000200 | — | #393513 #3c3d36 | 80 | 0.30 0.09 0.73 0.88 | zoom out 4%/s, pans (-1.7%, +2.6%)/s |
| scene_94 | #101 | 1229.5–1232.0s | #000200 | — | #282818 #49441e | 121 | 0.05 0.13 0.77 0.97 | morphs in from the last scene, zoom in 23%/s, pans (-12.3%, +10.4%)/s |
| scene_95 | #101 | 1232.0–1248.2s | #000200 | #0a0b06, centre (0.43, 0.50), radius 0.13 | #282816 #4c4720 #887e4f | 173 | 0.01 0.15 0.77 0.98 | morphs in from the last scene |
| scene_96 | #101 | 1248.2–1250.0s | #000200 | #10140f, centre (0.72, 0.14), radius 0.12 | #2b2d1e #57522c #19e1e2 | 50 | 0.01 0.14 0.73 0.98 | morphs in from the last scene |
| scene_97 | #101 | 1250.0–1270.0s | #000200 | #071612, centre (0.74, 0.31), radius 0.15 | #38402d #98957a #2cbfb4 | 78 | 0.02 0.07 0.90 0.97 | morphs in from the last scene |
| scene_98 | #101 | 1270.0–1286.2s | #000200 | #0f110c, centre (0.48, 0.51), radius 0.18 | #2d3026 #51544d #949584 | 515 | 0.11 0.03 0.85 0.96 | morphs in from the last scene |
| scene_99 | #101 | 1286.2–1295.7s | #000200 | #4b4d4b, centre (0.48, 0.50), radius 0.12 | #77635e #30362a #88b995 | 111 | 0.39 0.09 0.68 0.53 | morphs in from the last scene |
| scene_100 | #115 | 1338.2–1339.7s | #060606 | — | — | — | — | near still |
| scene_101 | #115 | 1339.7–1341.5s | #060606 | — | #1b3a33 #3b6a62 #48b2a3 | 33 | 0.27 0.11 0.72 0.15 | morphs in from the last scene |
| scene_102 | #115 | 1341.5–1345.2s | #060606 | #081110, centre (0.49, 0.16), radius 0.13 | #303329 #3e8a7c | 262 | 0.34 0.18 0.97 0.99 | morphs in from the last scene |
| scene_103 | #115 | 1345.2–1354.7s | #060606 | #081210, centre (0.48, 0.18), radius 0.15 | #2b3025 #4e524c #469f94 | 264 | 0.33 0.18 0.97 0.99 | morphs in from the last scene |
| scene_104 | #115 | 1354.7–1356.3s | #060606 | #0f1313, centre (0.42, 0.24), radius 0.14 | #252623 #5a5a5a #434343 | 32 | 0.47 0.40 0.98 0.98 | morphs in from the last scene |
| scene_105 | #119 | 1380.6–1388.3s | #010101 | #121211, centre (0.52, 0.34), radius 0.15 | #263530 #5d6760 #57aa9c | 79 | 0.04 0.18 0.92 0.64 | near still |
| scene_106 | #119 | 1388.3–1397.1s | #010101 | #0e0f0d, centre (0.59, 0.52), radius 0.21 | #716a57 #39362e #a8986d | 61 | 0.12 0.18 0.94 0.79 | morphs in from the last scene |
| scene_107 | #119 | 1397.1–1398.8s | #010101 | #121211, centre (0.51, 0.45), radius 0.19 | #2f2e2a #585750 #7d7a71 | 59 | 0.12 0.18 0.89 0.77 | morphs in from the last scene |
| scene_108 | #119 | 1398.8–1414.1s | #010101 | #121211, centre (0.51, 0.45), radius 0.19 | #5a5852 #2f2e2a #807d73 | 55 | 0.12 0.18 0.90 0.81 | morphs in from the last scene |
| scene_109 | #119 | 1414.1–1415.8s | #010101 | #121211, centre (0.50, 0.47), radius 0.20 | #6f6d63 #35342f #dfc771 | 56 | 0.12 0.18 0.90 0.81 | morphs in from the last scene |
| scene_110 | #119 | 1415.8–1432.1s | #010101 | #131211, centre (0.51, 0.48), radius 0.20 | #5b594f #312f2a #7f7c72 | 56 | 0.12 0.18 0.89 0.84 | morphs in from the last scene |
| scene_111 | #120 | 1432.1–1440.3s | #000200 | #100e0c, centre (0.48, 0.52), radius 0.09 | #26291f #434430 #966f78 | 430 | 0.21 0.04 0.80 0.95 | near still |
| scene_112 | #120 | 1440.3–1444.3s | #000200 | #95735c, centre (0.74, 0.47), radius 0.16 | #8f6a4e #9c7f6e #343527 | 377 | 0.27 0.13 0.88 0.88 | morphs in from the last scene |
| scene_113 | #121 | 1444.3–1446.2s | #000200 | #10110a, centre (0.50, 0.51), radius 0.21 | #403228 #4fd358 #7815ca | 724 | 0.12 0.06 0.87 0.94 | zoom out 13%/s, pans (-0.5%, +0.2%)/s |
| scene_114 | #122 | 1446.2–1458.2s | #000200 | #212421, centre (0.51, 0.50), radius 0.17 | #263b21 #584dcd #bd7128 | 966 | 0.17 0.05 0.84 0.94 | zoom out 4%/s |
| scene_115 | #122 | 1458.2–1466.0s | #000200 | #927754, centre (0.84, 0.48), radius 0.15 | #a87a5f #6d6c57 #273022 | 725 | 0.21 0.09 0.96 0.90 | morphs in from the last scene |
| scene_116 | #122 | 1466.0–1480.7s | #010101 | #7c756f, centre (0.47, 0.81), radius 0.14 | #907861 #363838 #afb4bf | 326 | 0.17 0.18 0.83 0.95 | morphs in from the last scene |
| scene_117 | #122 | 1480.7–1497.0s | #010101 | #7c756f, centre (0.47, 0.81), radius 0.14 | #92795f #aeb6bd #343937 | 264 | 0.17 0.17 0.83 0.95 | morphs in from the last scene |
| scene_118 | #154 | 1627.9–1634.7s | #000200 | #02100e, centre (0.57, 0.53), radius 0.20 | #343717 #1ec9cc #b2972f | 16 | 0.10 0.27 0.93 0.89 | near still |
| scene_119 | #155 | 1634.7–1643.6s | #000200 | #0f110d, centre (0.51, 0.50), radius 0.23 | #303329 #5c5f57 #979b94 | 443 | 0.06 0.03 0.92 0.96 | near still |
| scene_120 | #166 | 1673.8–1678.5s | #010101 | #9f7c53, centre (0.24, 0.56), radius 0.18 | #9f7b50 #b99162 #765e44 | 178 | 0.08 0.22 0.42 0.90 | near still |
| scene_121 | #166 | 1678.5–1696.2s | #010101 | #9f7c53, centre (0.50, 0.58), radius 0.26 | #987d5b #ad9371 #725f48 | 420 | 0.08 0.22 0.91 0.90 | morphs in from the last scene |
| scene_122 | #167 | 1696.2–1715.5s | #000200 | #0e0e05, centre (0.49, 0.51), radius 0.12 | #686041 #dcbf3a #3e3311 | 75 | 0.29 0.21 0.73 0.89 | near still |
| scene_123 | #167 | 1715.5–1719.0s | #000200 | #645d4e, centre (0.70, 0.82), radius 0.09 | #b1a48b #575c42 #35d2c5 | 79 | 0.33 0.21 0.78 0.94 | morphs in from the last scene |
| scene_124 | #167 | 1719.0–1722.5s | #000200 | #645d4e, centre (0.72, 0.59), radius 0.11 | #686351 #a5b09a #a912aa | 79 | 0.37 0.12 0.82 0.92 | morphs in from the last scene |
| scene_125 | #167 | 1722.5–1725.0s | #000200 | #020b0a, centre (0.35, 0.67), radius 0.11 | #52482f #c801cd #16cdd6 | 113 | 0.11 0.12 0.76 0.95 | morphs in from the last scene, zoom in 27%/s, pans (-14.8%, +12.8%)/s |
| scene_126 | #167 | 1725.0–1735.7s | #000200 | #0e110d, centre (0.57, 0.41), radius 0.09 | #3d4846 #e2c14d #dc00e1 | 36 | 0.01 0.14 0.65 0.98 | morphs in from the last scene |
| scene_127 | #167 | 1735.7–1741.2s | #000200 | #040c0b, centre (0.61, 0.41), radius 0.13 | #383434 #c15e77 #1dced8 | 80 | 0.28 0.11 0.73 0.88 | morphs in from the last scene, zoom out 9%/s, pans (+5.9%, -5.3%)/s |
| scene_128 | #167 | 1741.2–1753.2s | #000200 | #0e3138, centre (0.49, 0.52), radius 0.11 | #8b7635 #d602db #16e5e7 | 106 | 0.30 0.18 0.66 0.87 | morphs in from the last scene, zoom out 4%/s |
| scene_129 | #167 | 1753.2–1757.5s | #000200 | #676353, centre (0.75, 0.54), radius 0.11 | #a5bb90 #6b5e51 #d105d5 | 54 | 0.32 0.16 0.82 0.87 | morphs in from the last scene |
| scene_130 | #167 | 1757.5–1767.7s | #000200 | #070907, centre (0.49, 0.51), radius 0.11 | #46493f #6e726b #282c27 | 82 | 0.29 0.09 0.73 0.89 | morphs in from the last scene, zoom in 2%/s, pans (-0.1%, +1.7%)/s |
| scene_131 | #167 | 1767.7–1770.2s | #000200 | — | #2d2e27 #2e2a09 | 26 | 0.11 0.06 0.88 0.97 | morphs in from the last scene |
| scene_132 | #167 | 1770.2–1783.5s | #000200 | #0f1009, centre (0.49, 0.70), radius 0.13 | #302d16 #615932 | 365 | 0.05 0.07 0.92 0.95 | morphs in from the last scene |
| scene_133 | #167 | 1783.5–1785.2s | #000200 | #080904, centre (0.51, 0.59), radius 0.11 | #292a21 #5a5c4f #ba9a23 | 23 | 0.13 0.10 0.86 0.94 | morphs in from the last scene, zoom out 10%/s, pans (+0.5%, -9.1%)/s |
| scene_134 | #167 | 1785.2–1831.2s | #000200 | #0a0c07, centre (0.54, 0.25), radius 0.10 | #323223 #9c883a #ccd0c9 | 49 | 0.28 0.07 0.88 0.92 | morphs in from the last scene |
| scene_135 | #167 | 1831.2–1841.3s | #000200 | #0f120f, centre (0.17, 0.24), radius 0.11 | #2b2f28 #484c45 #717260 | 646 | 0.07 0.01 0.93 0.97 | morphs in from the last scene |
| scene_136 | #168 | 1841.3–1868.5s | #000200 | #0d0f09, centre (0.53, 0.46), radius 0.26 | #2f2e1b #58522d #918038 | 684 | 0.15 0.03 0.84 0.97 | zoom in 4%/s, pans (-0.2%, +0.5%)/s |
| scene_137 | #168 | 1868.5–1892.0s | #000200 | #0f190a, centre (0.61, 0.40), radius 0.11 | #c49b18 #1d4620 #2f8f4e | 26 | 0.13 0.06 0.87 0.73 | morphs in from the last scene |
| scene_138 | #168 | 1892.0–1902.5s | #000200 | #181403, centre (0.65, 0.37), radius 0.11 | #17662d #be9416 #80857f | 32 | 0.14 0.06 0.87 0.74 | morphs in from the last scene |
| scene_139 | #168 | 1902.5–1936.9s | #000200 | #0b140a, centre (0.47, 0.73), radius 0.19 | #173319 #11622a #5f603d | 404 | 0.02 0.09 0.96 0.98 | morphs in from the last scene, zoom out 4%/s, pans (+0.5%, +0.6%)/s |
| scene_140 | #169 | 1936.9–1942.9s | #000200 | #131808, centre (0.47, 0.50), radius 0.27 | #20351b #3a622d #e9c92b | 768 | 0.14 0.03 0.86 0.96 | near still |
| scene_141 | #169 | 1942.9–1947.9s | #000200 | #0c0d04, centre (0.47, 0.49), radius 0.22 | #2e2f23 #f4d42a #917b27 | 443 | 0.27 0.13 0.72 0.91 | morphs in from the last scene |
| scene_142 | #169 | 1947.9–1954.4s | #000200 | #624d4a, centre (0.74, 0.23), radius 0.09 | #45163f #8f5777 #dfc463 | 610 | 0.21 0.08 0.82 0.92 | morphs in from the last scene |
| scene_143 | #169 | 1954.4–1958.3s | #000200 | #624f4a, centre (0.74, 0.22), radius 0.09 | #1a5430 #7a3a69 #c7b56e | 699 | 0.07 0.03 0.90 0.96 | morphs in from the last scene |
| scene_144 | #170 | 1958.3–1964.8s | #000200 | #290b2a, centre (0.47, 0.50), radius 0.22 | #362f3e #d902de #e3c52e | 779 | 0.21 0.06 0.79 0.93 | near still |
| scene_145 | #170 | 1964.8–1972.0s | #000200 | #0a2e2c, centre (0.48, 0.50), radius 0.17 | #134630 #96d673 #d906e4 | 824 | 0.12 0.03 0.86 0.96 | morphs in from the last scene |
| scene_146 | #170 | 1972.0–1979.7s | #000200 | #200c22, centre (0.47, 0.51), radius 0.24 | #31323b #df02e4 #e2c52e | 764 | 0.20 0.04 0.79 0.93 | morphs in from the last scene |
| scene_147 | #171 | 1979.7–1987.9s | #010101 | #9f7c53, centre (0.51, 0.58), radius 0.26 | #997f5e #ac9575 #75644d | 365 | 0.08 0.22 0.93 0.90 | near still |
| scene_148 | #172 | 1987.9–2005.8s | #010101 | #968163, centre (0.71, 0.47), radius 0.27 | #8a765b #ab9778 #6c6048 | 105 | 0.25 0.09 0.95 0.92 | zoom in 1%/s |
| scene_149 | #173 | 2005.8–2017.0s | #010101 | #9e805e, centre (0.71, 0.47), radius 0.26 | #937857 #756044 #ae926c | 108 | 0.40 0.09 0.95 0.92 | near still |
| scene_150 | #178 | 2078.3–2098.9s | #000000 | #9b7e7c, centre (0.16, 0.49), radius 0.12 | #88624a #d7c9c2 #3c3826 | 503 | 0.02 0.34 0.93 0.70 | near still |
| scene_151 | #179 | 2098.9–2100.9s | #000200 | #090a05, centre (0.56, 0.42), radius 0.20 | #2b2b19 #514b24 #b19123 | 423 | 0.03 0.01 0.90 0.97 | zoom in 35%/s, pans (-4.1%, +5.8%)/s |
| scene_152 | #179 | 2100.9–2105.1s | #000200 | #10190a, centre (0.61, 0.40), radius 0.11 | #c69d18 #565844 #09ac3b | 10 | 0.45 0.06 0.87 0.74 | morphs in from the last scene |
| scene_153 | #180 | 2105.1–2110.4s | #010101 | #9d815e, centre (0.71, 0.47), radius 0.26 | #917857 #726044 #ae936d | 98 | 0.26 0.09 0.95 0.92 | near still |
| scene_154 | #198 | 2219.9–2221.4s | #000200 | #131613, centre (0.49, 0.45), radius 0.18 | #6c6f68 #a5a9a4 #3b3e38 | 165 | 0.04 0.04 0.95 1.00 | near still |
| scene_155 | #198 | 2221.4–2225.9s | #000200 | #222522, centre (0.47, 0.68), radius 0.25 | #6d706a #a1a5a0 #3e413b | 181 | 0.04 0.04 0.95 0.98 | morphs in from the last scene |
| scene_156 | #198 | 2225.9–2227.7s | #000200 | #212421, centre (0.48, 0.68), radius 0.26 | #6e706a #3e403b #a2a6a1 | 182 | 0.04 0.04 0.96 0.99 | morphs in from the last scene |
| scene_157 | #198 | 2227.7–2232.4s | #000200 | #1e211e, centre (0.45, 0.68), radius 0.26 | #6f726d #a5a9a5 #41433e | 178 | 0.04 0.04 0.95 0.99 | morphs in from the last scene |
| scene_158 | #198 | 2232.4–2234.2s | #000200 | #1e211e, centre (0.44, 0.68), radius 0.26 | #6f726c #a4a9a3 #3e413b | 163 | 0.04 0.04 0.95 0.99 | morphs in from the last scene |
| scene_159 | #198 | 2234.2–2239.9s | #000200 | #24261f, centre (0.46, 0.64), radius 0.24 | #6b6f69 #a4a8a3 #3e413c | 198 | 0.04 0.05 0.93 0.97 | morphs in from the last scene |

When built, score it with `rea-video compare original remake --scenes frames/scenes.json -o dir` (each side's drawn layer is taken against its own ground, so a new ground colour still compares) and fix the lowest-scoring scenes first, from `compare_worst.jpg`.

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

<details class="ref"><summary>Motion #1 0.0–3.9s · 8 events</summary>

![#1 0.0–3.9s](shots/shot_001_strip.jpg)

- Ground #000000; other main colours #000204; drawn layer #403f57 #995420 #c28d78 #e3e4e3
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#1 0.0–3.9s](shots/shot_001_elements.jpg)

- [crop L1](shots/shot_001_ly_01.jpg) [crop L2](shots/shot_001_ly_02.jpg) · Continuous layer: 32% of the frame moves through the whole shot (x 2%–84%, y 20%–92%), e.g. drifting gradients, particle flow, breathing glow
1. 0.47–3.33s · middle (x 20%–71%, y 32%–52%) · changes, unfolds downward (draw-on / grow / wipe), ease-in-out · #0b0a12 · [crop](shots/shot_001_el_01.jpg)
2. 0.67–3.67s · bottom (x 11%–91%, y 64%–96%) · changes, moves rightward, ease-in-out · #000000 · text “This is part of a series of guest videos, see the end for more details” · [crop](shots/shot_001_el_02.jpg)
3. 0.73–3.20s · bottom left (x 11%–27%, y 68%–84%) · appears, slides rightward, ease-out · #170a03 · [crop](shots/shot_001_el_03.jpg)
4. 2.47–2.87s · top (x 24%–76%, y 4%–16%) · disappears, moves leftward, ease-out · #4f4f4f · text “This is a guest video from” · [crop](shots/shot_001_el_04.jpg)
5. 2.87–3.33s · middle (x 13%–71%, y 32%–48%) · disappears, moves leftward, linear · #1c1227 · [crop](shots/shot_001_el_05.jpg)
6. 2.93–3.07s · top (x 51%–76%, y 20%–24%) · changes, moves rightward, instant · #000000 · [crop](shots/shot_001_el_06.jpg)
7. 3.13–3.40s · middle right (x 78%–100%, y 40%–56%) · disappears, moves downward, ease-in-out · #180b02 · [crop](shots/shot_001_el_07.jpg)
8. 3.20–3.80s · bottom (x 2%–91%, y 64%–100%) · disappears, unfolds downward (draw-on / grow / wipe), ease-in · #33180a · text “This is part of a series of guest videos, see the end for more details” · [crop](shots/shot_001_el_08.jpg)

</details>

<details class="ref"><summary>Motion #3 10.2–28.5s · 2 events</summary>

![#3 10.2–28.5s](shots/shot_003_strip.jpg)

- Ground #000000; other main colours #0e0e0a; drawn layer #443b1c #322809 #7c6623 #cbac4a
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#3 10.2–28.5s](shots/shot_003_elements.jpg)

- [crop L1](shots/shot_003_ly_01.jpg) [crop L2](shots/shot_003_ly_02.jpg) · Continuous layer: 4% of the frame moves through the whole shot (x 33%–76%, y 24%–76%), e.g. drifting gradients, particle flow, breathing glow
1. 14.80–26.13s · top (x 27%–73%, y 4%–56%) · changes, moves downward, ease-in-out · #221c02 · [crop](shots/shot_003_el_01.jpg)
2. 17.53–25.40s · top (x 16%–78%, y 4%–60%) · changes, moves upward, ease-in-out · #211a04 · [crop](shots/shot_003_el_02.jpg)

</details>

<details class="ref"><summary>Motion #4 28.5–33.8s · 1 events</summary>

![#4 28.5–33.8s](shots/shot_004_strip.jpg)

- Ground #000100; other main colours #080a03 #131109 #1d1a0e #282414; drawn layer #2c2714 #443d23 #695d35
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#4 28.5–33.8s](shots/shot_004_elements.jpg)

- S1. never moves: shape / text block · x 71%–89%, y 19%–32% · #5b5743 · text “f(x,t,cat) / CONDTIONAL MOCEL / f(x,t, cat)” · [crop](shots/shot_004_st_01.jpg)
- S2. never moves: shape / text block · x 73%–78%, y 48%–56% · #3d3c31 · [crop](shots/shot_004_st_02.jpg)
- [crop L1](shots/shot_004_ly_01.jpg) [crop L2](shots/shot_004_ly_02.jpg) · Continuous layer: 15% of the frame moves through the whole shot (x 9%–69%, y 16%–96%), e.g. drifting gradients, particle flow, breathing glow
1. 31.07–33.27s · middle (x 24%–69%, y 12%–100%) · changes, moves leftward, ease-in-out · #0c0a00 · [crop](shots/shot_004_el_01.jpg)

</details>

<details class="ref"><summary>Motion #5 33.8–42.5s (blur in) · 0 events</summary>

![#5 33.8–42.5s (blur in)](shots/shot_005_strip.jpg)

- Ground #000000; other main colours #000400 #030e06 #06170d #092210; drawn layer #0f2a14 #114d27 #494b35
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#5 33.8–42.5s (blur in)](shots/shot_005_elements.jpg)

- S1. never moves: shape / text block · x 84%–90%, y 92%–98% · #3e392d · [crop](shots/shot_005_st_01.jpg)
- [crop L1](shots/shot_005_ly_01.jpg) [crop L2](shots/shot_005_ly_02.jpg) · Continuous layer: 5% of the frame moves through the whole shot (x 9%–76%, y 40%–100%), e.g. drifting gradients, particle flow, breathing glow

</details>

<details class="ref"><summary>Motion #13 74.1–84.8s · 2 events</summary>

![#13 74.1–84.8s](shots/shot_013_strip.jpg)

- Ground #000100; other main colours #202820 #040807 #20231e; drawn layer #4f483c #35382f #5a605a #7c7e77
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#13 74.1–84.8s](shots/shot_013_elements.jpg)

- S1. never moves: shape / text block · x 71%–78%, y 48%–52% · #23271f · [crop](shots/shot_013_st_01.jpg)
- S2. never moves: shape / text block · x 71%–78%, y 56%–60% · #23271f · [crop](shots/shot_013_st_02.jpg)
1. 76.07–78.40s · middle (x 22%–56%, y 8%–96%) · changes, moves rightward, linear · #34382e · text “torch / torch.cude.wrg / torch.distrabutee” · [crop](shots/shot_013_el_01.jpg)
2. 80.13–81.07s · middle left (x 18%–42%, y 44%–64%) · changes, moves rightward, ease-in-out · #3f3a31 · text “TSEncoderfodel / 154 / 355” · [crop](shots/shot_013_el_02.jpg)

</details>

<details class="ref"><summary>Motion #14 84.8–85.9s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #15 85.9–86.7s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #16 86.7–87.2s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #17 87.2–118.1s · 2 events</summary>

![#17 87.2–118.1s](shots/shot_017_strip.jpg)

- Ground #000000; other main colours #6a6956 #f3e8c6 #55574c #353834; drawn layer #737166 #555347 #f6eec6 #959288
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#17 87.2–118.1s](shots/shot_017_elements.jpg)

- [crop L1](shots/shot_017_ly_01.jpg) [crop L2](shots/shot_017_ly_02.jpg) · Continuous layer: 10% of the frame moves through the whole shot (x 2%–33%, y 36%–68%), e.g. drifting gradients, particle flow, breathing glow
1. 99.17–117.23s · middle right (x 91%–98%, y 36%–68%) · changes, moves downward, ease-in-out · #191919 · [crop](shots/shot_017_el_01.jpg)
2. 116.57–117.23s · middle right (x 91%–98%, y 24%–80%) · disappears, moves downward, ease-in-out · #848374 · [crop](shots/shot_017_el_02.jpg)

</details>

<details class="ref"><summary>Motion #18 118.1–118.9s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #19 118.9–119.5s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #20 119.5–119.9s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #21 119.9–120.9s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #22 120.9–122.3s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #26 142.3–143.0s (blur in) · 1 events</summary>

![#26 142.3–143.0s (blur in)](shots/shot_026_strip.jpg)

- Ground #000000; other main colours #060203 #0d0605 #060603 #0d0b06
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#26 142.3–143.0s (blur in)](shots/shot_026_elements.jpg)

1. 142.60–142.93s · middle left (x 2%–33%, y 32%–68%) · appears, slides leftward, ease-in · #3e261a · [crop](shots/shot_026_el_01.jpg)

</details>

<details class="ref"><summary>Motion #27 143.0–148.7s (fade in) · 1 events</summary>

![#27 143.0–148.7s (fade in)](shots/shot_027_strip.jpg)

- Ground #000100; other main colours #e2dedb #cdc9c6 #553222 #2d2822; drawn layer #ded6d1 #7e563d #a99180 #3b3121
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#27 143.0–148.7s (fade in)](shots/shot_027_elements.jpg)

- Continuous layer: 2% of the frame moves through the whole shot (x 42%–98%, y 36%–72%), e.g. drifting gradients, particle flow, breathing glow
1. 147.13–148.53s · middle right (x 89%–100%, y 28%–76%) · disappears, moves rightward, linear · #26261e · [crop](shots/shot_027_el_01.jpg)

</details>

<details class="ref"><summary>Motion #31 162.9–170.1s · 7 events</summary>

![#31 162.9–170.1s](shots/shot_031_strip.jpg)

- Ground #000100; other main colours #0e0f0d #30312a #413f36 #1b1f19; drawn layer #7c7460 #4c4b3e #2c3127 #bdab89
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#31 162.9–170.1s](shots/shot_031_elements.jpg)

- Continuous layer: 1% of the frame moves through the whole shot (x 11%–20%, y 64%–80%), e.g. drifting gradients, particle flow, breathing glow
1. 163.07–163.47s · middle (x 22%–47%, y 28%–72%) · disappears, moves downward, linear · #0a190d · text “IMAGE / ENCODER / man” · [crop](shots/shot_031_el_01.jpg)
2. 163.60–165.20s · middle (x 4%–91%, y 16%–72%) · changes, moves leftward, ease-out · #000000 · text “IMAGE / Iman =[-0.13 0.10  0.56] / ENCODER” · [crop](shots/shot_031_el_02.jpg)
3. 164.20–164.53s · middle (x 47%–73%, y 44%–56%) · changes, moves leftward, linear · #000000 · [crop](shots/shot_031_el_03.jpg)
4. 164.40–165.33s · middle left (x 11%–42%, y 12%–60%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #0c150b · text “IMAGE / ENCODER / man” · [crop](shots/shot_031_el_04.jpg)
5. 165.87–167.60s · middle (x 7%–91%, y 28%–84%) · changes, moves leftward, linear · #000000 · text “IMAGE / Iman =[-0.13 0.10  0.56] / ENCODER” · [crop](shots/shot_031_el_05.jpg)
6. 167.87–168.27s · top left (x 29%–36%, y 24%–40%) · appears, linear · #51471d · text “IMAGE / ENCODER” · [crop](shots/shot_031_el_06.jpg)
7. 168.27–169.00s · top (x 27%–51%, y 20%–36%) · changes, unfolds rightward (draw-on / grow / wipe), linear · #544412 · text “IMAGE / ENCODER / man” · [crop](shots/shot_031_el_07.jpg)

</details>

<details class="ref"><summary>Motion #36 186.0–189.7s (dissolve in) · 0 events</summary>

![#36 186.0–189.7s (dissolve in)](shots/shot_036_strip.jpg)

- Ground #020202; other main colours #181818 #292926 #41413e #848484; drawn layer #827f7b #656761 #4e354b #a6a4a3
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#36 186.0–189.7s (dissolve in)](shots/shot_036_elements.jpg)

- S1. never moves: shape / text block · x 22%–28%, y 16%–32% · #5d5553 · [crop](shots/shot_036_st_01.jpg)
- S2. never moves: shape / text block · x 38%–49%, y 16%–32% · #757371 · [crop](shots/shot_036_st_02.jpg)
- S3. never moves: shape / text block · x 53%–64%, y 16%–32% · #7a7777 · [crop](shots/shot_036_st_03.jpg)
- S4. never moves: shape / text block · x 69%–80%, y 16%–32% · #7f7f7f · [crop](shots/shot_036_st_04.jpg)
- S5. never moves: shape / text block · x 29%–33%, y 20%–32% · #686669 · [crop](shots/shot_036_st_05.jpg)

</details>

<details class="ref"><summary>Motion #37 189.7–199.2s · 2 events</summary>

![#37 189.7–199.2s](shots/shot_037_strip.jpg)

- Ground #000100; other main colours #0b0d0a #2f2e28 #3d3d38 #191b15; drawn layer #322f23 #87816f #595951 #5b4910
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#37 189.7–199.2s](shots/shot_037_elements.jpg)

- S1. never moves: shape / text block · x 3%–33%, y 2%–95% · #423e37 · text “100 / STEP” · [crop](shots/shot_037_st_01.jpg)
- S2. never moves: shape / text block · x 49%–58%, y 2%–6% · #49453c · [crop](shots/shot_037_st_02.jpg)
- S3. never moves: shape / text block · x 56%–97%, y 2%–98% · #656158 · text “px100|x99=N02 / x99 / 100” · [crop](shots/shot_037_st_03.jpg)
- S4. never moves: shape / text block · x 60%–64%, y 2%–6% · #49453c · [crop](shots/shot_037_st_04.jpg)
1. 194.60–195.27s · top left (x 13%–31%, y 12%–36%) · changes, unfolds leftward (draw-on / grow / wipe), ease-in-out · #000000 · [crop](shots/shot_037_el_01.jpg)
2. 197.40–198.33s · top right (x 60%–89%, y 8%–44%) · changes, unfolds downward (draw-on / grow / wipe), linear · #333629 · text “px100|x99=N02 / x99 / 100” · [crop](shots/shot_037_el_02.jpg)

</details>

<details class="ref"><summary>Motion #38 199.2–211.2s · 4 events</summary>

![#38 199.2–211.2s](shots/shot_038_strip.jpg)

- Ground #000102; other main colours #050a0b #0b1112 #3d3a2e #1f1f1b; drawn layer #393035 #75635c #9e886b #cbaac4
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#38 199.2–211.2s](shots/shot_038_elements.jpg)

- [crop L1](shots/shot_038_ly_01.jpg) [crop L2](shots/shot_038_ly_02.jpg) · Continuous layer: 9% of the frame moves through the whole shot (x 16%–82%, y 24%–56%), e.g. drifting gradients, particle flow, breathing glow
1. 204.07–207.87s · top right (x 91%–100%, y 16%–36%) · changes, ease-in-out · #0d0d0d · text “f(x,t,cat / CONDITIONEMOCEL” · [crop](shots/shot_038_el_01.jpg)
2. 204.07–207.93s · bottom right (x 89%–100%, y 56%–84%) · changes, ease-out · #0c0f10 · [crop](shots/shot_038_el_02.jpg)
3. 204.40–207.93s · bottom left (x 11%–13%, y 72%–84%) · appears, slides downward, ease-in-out · #1d021c · [crop](shots/shot_038_el_03.jpg)
4. 208.20–210.27s · middle (x 27%–69%, y 4%–96%) · changes, ease-out · #010304 · text “DDPM / PROMPT GUIDANCE” · [crop](shots/shot_038_el_04.jpg)

</details>

<details class="ref"><summary>Motion #39 211.2–217.2s · 1 events</summary>

![#39 211.2–217.2s](shots/shot_039_strip.jpg)

- Ground #000000; other main colours #060a06 #0d0605 #000202 #000302; drawn layer #927859 #775a3d #bb8c54 #36372d
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#39 211.2–217.2s](shots/shot_039_elements.jpg)

- [crop L1](shots/shot_039_ly_01.jpg) [crop L2](shots/shot_039_ly_02.jpg) · Continuous layer: 26% of the frame moves through the whole shot (x 29%–93%, y 8%–88%), e.g. drifting gradients, particle flow, breathing glow
1. 215.90–216.23s · middle right (x 49%–91%, y 28%–80%) · changes, moves rightward, ease-out · #533d26 · [crop](shots/shot_039_el_01.jpg)

</details>

<details class="ref"><summary>Motion #62 327.6–383.8s (dissolve in) · 1 events</summary>

![#62 327.6–383.8s (dissolve in)](shots/shot_062_strip.jpg)

- Ground #3a1b10; other main colours #4e2514 #e2d4c3 #63321b #d0c2b5; drawn layer #e0d0c1 #b6a494 #874826 #736e68
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#62 327.6–383.8s (dissolve in)](shots/shot_062_elements.jpg)

1. 362.57–364.30s · middle (x 0%–100%, y 0%–100%) · appears, slides rightward, linear · #69361e · text “C ontrastive / photo / anguage” · [crop](shots/shot_062_el_01.jpg)

</details>

<details class="ref"><summary>Motion #63 383.8–454.3s (fade in) · 20 events</summary>

![#63 383.8–454.3s (fade in)](shots/shot_063_strip.jpg)

- Ground #000100; other main colours #0d0f0c #1d1e18 #2d2d22 #413d31; drawn layer #333626 #91835e #605d44 #c1b090
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#63 383.8–454.3s (fade in)](shots/shot_063_elements.jpg)

1. 388.30–398.90s · bottom left (x 2%–13%, y 60%–84%) · changes, moves downward, ease-in · #000000 · [crop](shots/shot_063_el_01.jpg)
2. 389.90–389.97s · bottom (x 27%–40%, y 60%–88%) · appears, instant · #0d1e10 · [crop](shots/shot_063_el_02.jpg)
3. 395.70–397.30s · middle left (x 2%–20%, y 16%–52%) · changes, moves downward, linear · #000000 · [crop](shots/shot_063_el_03.jpg)
4. 395.70–396.70s · middle (x 40%–56%, y 40%–72%) · changes, unfolds upward (draw-on / grow / wipe), ease-in · #000000 · text “man” · [crop](shots/shot_063_el_04.jpg)
5. 396.70–397.43s · top left (x 11%–36%, y 12%–52%) · changes, moves upward, linear · #272f26 · text “man” · [crop](shots/shot_063_el_05.jpg)
6. 396.83–398.57s · bottom left (x 0%–18%, y 60%–96%) · changes, moves downward, ease-in-out · #333120 · [crop](shots/shot_063_el_06.jpg)
7. 398.77–399.70s · middle left (x 18%–44%, y 36%–64%) · appears, slides rightward, ease-in-out · #625f41 · text “man” · [crop](shots/shot_063_el_07.jpg)
8. 400.50–400.83s · top left (x 27%–36%, y 24%–40%) · appears, scales up, linear · #544215 · text “man” · [crop](shots/shot_063_el_08.jpg)
9. 401.17–401.83s · top (x 33%–51%, y 24%–32%) · appears, slides rightward, linear · #503e0d · text “- Iman / man / Iman” · [crop](shots/shot_063_el_09.jpg)
10. 412.30–412.37s · middle left (x 9%–33%, y 24%–68%) · changes, instant · #0d1616 · [crop](shots/shot_063_el_10.jpg)
11. 425.77–434.77s · bottom (x 56%–69%, y 84%–96%) · changes, ease-out · #000000 · text “angry / exercising” · [crop](shots/shot_063_el_11.jpg)
12. 425.77–434.70s · bottom right (x 78%–87%, y 84%–96%) · changes, ease-out · #000000 · text “0.061 / 0.06” · [crop](shots/shot_063_el_12.jpg)
13. 428.30–434.57s · bottom (x 56%–71%, y 88%–100%) · disappears, moves rightward, ease-in-out · #585443 · text “exercising” · [crop](shots/shot_063_el_13.jpg)
14. 434.23–435.17s · bottom (x 60%–73%, y 60%–80%) · changes, moves rightward, linear · #3d372a · text “cap / helmet / angry” · [crop](shots/shot_063_el_14.jpg)
15. 434.43–435.17s · middle right (x 82%–89%, y 40%–48%) · appears, slides upward, linear · #413f37 · text “0.113” · [crop](shots/shot_063_el_15.jpg)
16. 434.43–435.17s · middle (x 64%–69%, y 40%–48%) · appears, slides upward, ease-in-out · #645d4d · text “cap” · [crop](shots/shot_063_el_16.jpg)
17. 434.97–435.17s · top right (x 58%–96%, y 16%–24%) · appears, scales up, ease-in · #22211a · text “WORD / COSINE SIMILARITY / TOP MATCHES”
18. 435.03–435.17s · middle right (x 82%–91%, y 32%–36%) · appears, instant · #434037 · text “0.165”
19. 435.03–435.17s · middle (x 60%–71%, y 52%–56%) · appears, instant · #50483d · text “hat / helmet”
20. 450.77–450.83s · top left (x 29%–36%, y 16%–28%) · appears, instant · #605b4f · text “man”

</details>

<details class="ref"><summary>Motion #64 454.3–474.5s · 7 events</summary>

![#64 454.3–474.5s](shots/shot_064_strip.jpg)

- Ground #000100; other main colours #151a15 #2d2f25 #1e1f26 #43433e; drawn layer #2f322c #58574d #7a7974 #a9aaa6
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#64 454.3–474.5s](shots/shot_064_elements.jpg)

- S1. never moves: shape / text block · x 7%–22%, y 4%–33% · #8b8a84 · [crop](shots/shot_064_st_01.jpg)
- S2. never moves: shape / text block · x 26%–46%, y 6%–31% · #2c382d · text “IMAGE / ENCODER” · [crop](shots/shot_064_st_02.jpg)
- S3. never moves: shape / text block · x 47%–53%, y 15%–22% · #233526 · [crop](shots/shot_064_st_03.jpg)
- S4. never moves: shape / text block · x 54%–61%, y 15%–21% · #253325 · text “[0.21-0.12,...0.71]” · [crop](shots/shot_064_st_04.jpg)
- S5. never moves: shape / text block · x 66%–72%, y 15%–21% · #283529 · [crop](shots/shot_064_st_05.jpg)
- S6. never moves: shape / text block · x 72%–80%, y 16%–31% · #1b1c18 · [crop](shots/shot_064_st_06.jpg)
- S7. never moves: shape / text block · x 29%–44%, y 40%–64% · #353242 · text “TEXT / ENCODER” · [crop](shots/shot_064_st_07.jpg)
- S8. never moves: shape / text block · x 47%–59%, y 68%–73% · #3e3b30 · text “TOPMATCHES / TOP MATCHES” · [crop](shots/shot_064_st_08.jpg)
1. 462.67–469.33s · middle left (x 20%–40%, y 48%–76%) · changes, unfolds downward (draw-on / grow / wipe), ease-in-out · #13140c · text “TEXT / ENCODER” · [crop](shots/shot_064_el_01.jpg)
2. 462.93–467.40s · middle right (x 64%–87%, y 40%–68%) · changes, unfolds downward (draw-on / grow / wipe), ease-in-out · #2e2f2d · [crop](shots/shot_064_el_02.jpg)
3. 463.67–469.33s · middle left (x 2%–27%, y 48%–56%) · changes, ease-in · #14140d · text “"A photo of a dog / A photo of an A photo of a apple* / "A photo of a ring” · [crop](shots/shot_064_el_03.jpg)
4. 464.07–466.87s · bottom left (x 18%–38%, y 56%–80%) · changes, unfolds downward (draw-on / grow / wipe), ease-in-out · #000000 · text “ENCODER” · [crop](shots/shot_064_el_04.jpg)
5. 466.07–469.33s · middle (x 47%–71%, y 48%–56%) · changes, linear · #212327 · text “[0.940.28,..0.78] / [0.680.06..0.77] / [0.590.25.0.79]” · [crop](shots/shot_064_el_05.jpg)
6. 467.33–467.47s · bottom (x 42%–64%, y 80%–96%) · changes, instant · #242117 · text “cat / 0.278 / tiger” · [crop](shots/shot_064_el_06.jpg)
7. 469.73–469.80s · bottom right (x 64%–71%, y 76%–84%) · appears, instant · #836c2f · [crop](shots/shot_064_el_07.jpg)

</details>

<details class="ref"><summary>Motion #80 580.2–612.3s (dissolve in) · 8 events</summary>

![#80 580.2–612.3s (dissolve in)](shots/shot_080_strip.jpg)

- Ground #131415; other main colours #181a19 #222625 #363628; drawn layer #4e4d45 #918f83 #168483
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#80 580.2–612.3s (dissolve in)](shots/shot_080_elements.jpg)

1. 582.17–583.30s · middle (x 2%–98%, y 20%–72%) · changes, moves downward, linear · #232019 · text “Algorithm 1 Training / Algorithm 2 Sampling / 1:repeat” · [crop](shots/shot_080_el_01.jpg)
2. 587.97–588.23s · middle (x 4%–82%, y 28%–68%) · changes, unfolds upward (draw-on / grow / wipe), linear · #373735 · text “1:repeat / 2:fort=T1do / 3:” · [crop](shots/shot_080_el_02.jpg)
3. 593.50–593.57s · middle left (x 20%–27%, y 48%–56%) · disappears, instant · #b29242 · text “Take gradient descent step on” · [crop](shots/shot_080_el_03.jpg)
4. 595.03–595.10s · middle right (x 67%–73%, y 44%–52%) · disappears, instant · #8e7e43 · [crop](shots/shot_080_el_04.jpg)
5. 595.83–596.17s · middle right (x 53%–98%, y 52%–72%) · changes, moves leftward, ease-in-out · #444435 · text “5:end for / 6:returnxo / Output” · [crop](shots/shot_080_el_05.jpg)
6. 603.63–603.70s · middle right (x 73%–78%, y 36%–52%) · disappears, instant · #51412e · [crop](shots/shot_080_el_06.jpg)
7. 606.37–606.43s · middle right (x 89%–93%, y 40%–52%) · disappears, instant · #bababa · [crop](shots/shot_080_el_07.jpg)
8. 608.97–609.03s · middle (x 47%–56%, y 52%–60%) · disappears, instant · #8d8d8d · text “5:end for / 6:returnxo” · [crop](shots/shot_080_el_08.jpg)

</details>

<details class="ref"><summary>Motion #81 612.3–643.8s · 1 events</summary>

![#81 612.3–643.8s](shots/shot_081_strip.jpg)

- Ground #141414; other main colours #906c4b #9d7d68 #ad8455 #745e45; drawn layer #ac855d #906e4d #584f47 #bcaf9c
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#81 612.3–643.8s](shots/shot_081_elements.jpg)

- S1. never moves: shape / text block · x 18%–63%, y 4%–28% · #706d67 · text “Stable / A lone tree standing in the middle ofa / Diffusion” · [crop](shots/shot_081_st_01.jpg)
- S2. never moves: shape / text block · x 9%–42%, y 32%–88% · #ac8252 · [crop](shots/shot_081_st_02.jpg)
1. 623.37–623.43s · middle left (x 7%–44%, y 28%–92%) · changes, instant · #8f867d · [crop](shots/shot_081_el_01.jpg)

</details>

<details class="ref"><summary>Motion #82 643.8–647.8s · 3 events</summary>

![#82 643.8–647.8s](shots/shot_082_strip.jpg)

- Ground #131415; other main colours #161616 #1b1b1b #212223 #262929; drawn layer #585858 #3b3b3b #878787 #bfbfbf
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#82 643.8–647.8s](shots/shot_082_elements.jpg)

- S1. never moves: shape / text block · x 32%–39%, y 57%–62% · #3c3c3c · [crop](shots/shot_082_st_01.jpg)
- S2. never moves: shape / text block · x 11%–16%, y 58%–64% · #595959 · text “6:until converged / until converged” · [crop](shots/shot_082_st_02.jpg)
1. 647.20–647.47s · top (x 51%–60%, y 28%–36%) · disappears, ease-out · #626262 · text “Algorithm 2 Sampling / Algorithm 2-Sampling” · [crop](shots/shot_082_el_01.jpg)
2. 647.20–647.47s · middle left (x 4%–16%, y 32%–40%) · disappears, moves rightward, ease-out · #666666 · text “Algorithm 1 Training / 1:repeat” · [crop](shots/shot_082_el_02.jpg)
3. 647.60–647.73s · top (x 20%–84%, y 8%–36%) · appears, instant · #444344 · text “Algorithm 2 Sampling / Algorithm 2-Sampling” · [crop](shots/shot_082_el_03.jpg)

</details>

<details class="ref"><summary>Motion #83 647.8–682.7s (dissolve in) · 6 events</summary>

![#83 647.8–682.7s (dissolve in)](shots/shot_083_strip.jpg)

- Ground #191a1b; other main colours #767877 #2e2e2b #5e5d5c #45453e; drawn layer #7f7e7e #636563 #a8a6a5 #493142
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#83 647.8–682.7s (dissolve in)](shots/shot_083_elements.jpg)

1. 647.87–647.93s · top (x 20%–84%, y 8%–36%) · changes, instant · #7b7a7b · text “Algorithm 2 Sampling” · [crop](shots/shot_083_el_01.jpg)
2. 652.93–653.00s · middle (x 31%–71%, y 36%–40%) · disappears, instant · #777777 · [crop](shots/shot_083_el_02.jpg)
3. 654.40–654.47s · middle left (x 20%–33%, y 32%–64%) · changes, instant · #105757 · text “Clean Image / t~Uniform{1.T} / Take gradient descent step on” · [crop](shots/shot_083_el_03.jpg)
4. 657.40–657.47s · middle (x 29%–67%, y 36%–52%) · changes, instant · #4e4529 · text “Clean Image / 2:for=T.1 do / 3:z~N0.Iift>1.elsez=0” · [crop](shots/shot_083_el_04.jpg)
5. 657.40–657.47s · bottom right (x 56%–100%, y 96%–100%) · appears, instant · #2a2928 · [crop](shots/shot_083_el_05.jpg)
6. 661.67–661.73s · middle left (x 0%–44%, y 48%–76%) · changes, instant · #4b1e3e · text “~N(0,I) / Clean Image / Total Added Noise” · [crop](shots/shot_083_el_06.jpg)

</details>

<details class="ref"><summary>Motion #89 703.2–712.2s · 1 events</summary>

![#89 703.2–712.2s](shots/shot_089_strip.jpg)

- Ground #000100; other main colours #040c05 #09170d #11200f #223014; drawn layer #1b3116 #414e25 #efc430 #907826
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#89 703.2–712.2s](shots/shot_089_elements.jpg)

- S1. never moves: shape / text block · x 63%–68%, y 2%–11% · #102311 · [crop](shots/shot_089_st_01.jpg)
- S2. never moves: shape / text block · x 64%–71%, y 74%–84% · #1b2d19 · [crop](shots/shot_089_st_02.jpg)
- [crop L1](shots/shot_089_ly_01.jpg) [crop L2](shots/shot_089_ly_02.jpg) · Continuous layer: 13% of the frame moves through the whole shot (x 20%–71%, y 0%–96%), e.g. drifting gradients, particle flow, breathing glow
1. 710.37–711.50s · middle (x 31%–55%, y 12%–60%) · changes, scales up, ease-in-out · #0b1609 · [crop](shots/shot_089_el_01.jpg)

</details>

<details class="ref"><summary>Motion #90 712.2–727.6s · 5 events</summary>

![#90 712.2–727.6s](shots/shot_090_strip.jpg)

- Ground #000202; other main colours #021610 #182a1b #565325; drawn layer #24363e #cb15ce #d5b22d #0dbed5
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#90 712.2–727.6s](shots/shot_090_elements.jpg)

- [crop L1](shots/shot_090_ly_01.jpg) [crop L2](shots/shot_090_ly_02.jpg) · Continuous layer: 13% of the frame moves through the whole shot (x 31%–67%, y 8%–84%), e.g. drifting gradients, particle flow, breathing glow
1. 712.70–712.90s · bottom left (x 2%–9%, y 96%–100%) · appears, slides rightward, linear · #370637 · [crop](shots/shot_090_el_01.jpg)
2. 719.97–720.10s · top right (x 91%–100%, y 0%–8%) · appears, slides leftward, instant · #0a3237 · [crop](shots/shot_090_el_02.jpg)
3. 719.97–720.10s · bottom right (x 96%–100%, y 68%–76%) · appears, instant · #00454c · [crop](shots/shot_090_el_03.jpg)
4. 720.17–720.30s · middle right (x 96%–100%, y 44%–52%) · appears, scales up, instant · #004a58 · [crop](shots/shot_090_el_04.jpg)
5. 723.10–724.70s · middle (x 27%–69%, y 4%–92%) · changes, moves upward, ease-in-out · #00100c · [crop](shots/shot_090_el_05.jpg)

</details>

<details class="ref"><summary>Motion #92 734.2–785.9s (fade in) · 8 events</summary>

![#92 734.2–785.9s (fade in)](shots/shot_092_strip.jpg)

- Ground #000000; other main colours #12130d; drawn layer #757567 #39332a #a0a093 #e7d3dc
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#92 734.2–785.9s (fade in)](shots/shot_092_elements.jpg)

1. 735.40–746.20s · middle right (x 69%–82%, y 60%–72%) · appears, slides rightward, ease-out · #1b1e19 · [crop](shots/shot_092_el_01.jpg)
2. 738.80–746.47s · middle right (x 60%–100%, y 28%–100%) · disappears, moves rightward, ease-in-out · #000000 · [crop](shots/shot_092_el_02.jpg)
3. 744.27–771.47s · middle left (x 0%–40%, y 24%–100%) · disappears, moves downward, ease-in-out · #261821 · [crop](shots/shot_092_el_03.jpg)
4. 754.80–771.20s · top left (x 4%–31%, y 4%–20%) · changes, unfolds leftward (draw-on / grow / wipe), ease-in-out · #14140f · [crop](shots/shot_092_el_04.jpg)
5. 769.60–770.07s · top left (x 0%–7%, y 4%–16%) · disappears, moves rightward, linear · #302828 · [crop](shots/shot_092_el_05.jpg)
6. 769.60–769.67s · top (x 51%–58%, y 20%–32%) · disappears, instant · #faebfc · [crop](shots/shot_092_el_06.jpg)
7. 770.07–771.87s · middle left (x 7%–44%, y 4%–100%) · changes, unfolds rightward (draw-on / grow / wipe), linear · #212118 · [crop](shots/shot_092_el_07.jpg)
8. 771.53–772.87s · middle (x 24%–73%, y 8%–92%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #000000 · [crop](shots/shot_092_el_08.jpg)

</details>

<details class="ref"><summary>Motion #93 785.9–796.5s (dissolve in) · 4 events</summary>

![#93 785.9–796.5s (dissolve in)](shots/shot_093_strip.jpg)

- Ground #000000; other main colours #7b7b7b #646361 #292929 #131312; drawn layer #7c7a79 #595654 #979594 #c4beb7
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#93 785.9–796.5s (dissolve in)](shots/shot_093_elements.jpg)

1. 785.97–786.03s · top (x 40%–53%, y 16%–24%) · disappears, instant · #271f0d · [crop](shots/shot_093_el_01.jpg)
2. 785.97–794.30s · bottom (x 42%–51%, y 84%–92%) · disappears, moves leftward, ease-out · #19160a · [crop](shots/shot_093_el_02.jpg)
3. 790.43–790.63s · middle (x 27%–80%, y 52%–72%) · appears, linear · #3e3d3a · [crop](shots/shot_093_el_03.jpg)
4. 796.23–796.43s · middle (x 18%–78%, y 52%–72%) · changes, moves downward, linear · #191914 · [crop](shots/shot_093_el_04.jpg)

</details>

<details class="ref"><summary>Motion #94 796.5–878.3s (dissolve in) · 7 events</summary>

![#94 796.5–878.3s (dissolve in)](shots/shot_094_strip.jpg)

- Ground #000000; other main colours #0c0d08 #7c7c7c #1b1b18 #464441; drawn layer #7f7d7a #39331e #5f5b4f #b6ad9b
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#94 796.5–878.3s (dissolve in)](shots/shot_094_elements.jpg)

1. 797.60–856.67s · middle left (x 0%–44%, y 4%–68%) · disappears, moves leftward, ease-in-out · #201a00 · text “+Nois” · [crop](shots/shot_094_el_01.jpg)
2. 797.93–857.40s · bottom left (x 0%–20%, y 88%–100%) · changes, moves downward, ease-in-out · #2a2004 · [crop](shots/shot_094_el_02.jpg)
3. 856.53–856.67s · top left (x 0%–7%, y 12%–52%) · changes, moves upward, instant · #0c0d00 · [crop](shots/shot_094_el_03.jpg)
4. 856.53–857.33s · bottom right (x 87%–93%, y 60%–92%) · appears, slides downward, linear · #191704 · [crop](shots/shot_094_el_04.jpg)
5. 859.47–859.73s · bottom (x 4%–73%, y 56%–80%) · appears, slides rightward, linear · #6e6b67 · text “+Noise” · [crop](shots/shot_094_el_05.jpg)
6. 861.67–861.93s · bottom (x 13%–87%, y 56%–96%) · changes, moves downward, ease-in-out · #312f2d · text “+Noise” · [crop](shots/shot_094_el_06.jpg)
7. 865.87–866.13s · top right (x 67%–96%, y 8%–32%) · appears, slides rightward, ease-out · #2d2f2a · text “Xg9 / X100” · [crop](shots/shot_094_el_07.jpg)

</details>

<details class="ref"><summary>Motion #95 878.3–900.2s · 5 events</summary>

![#95 878.3–900.2s](shots/shot_095_strip.jpg)

- Ground #000302; other main colours #070d09 #141710 #24291d #3e4031; drawn layer #383520 #4f544a #86947f
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#95 878.3–900.2s](shots/shot_095_elements.jpg)

1. 885.83–893.90s · middle (x 0%–100%, y 0%–100%) · appears, slides rightward, linear · #11130d · text “Points move away / from / spiral on average” · [crop](shots/shot_095_el_01.jpg)
2. 886.03–890.63s · top left (x 18%–38%, y 0%–20%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #111311 · [crop](shots/shot_095_el_02.jpg)
3. 887.03–891.63s · bottom right (x 64%–78%, y 80%–100%) · changes, unfolds rightward (draw-on / grow / wipe), ease-out · #111311 · [crop](shots/shot_095_el_03.jpg)
4. 888.83–890.77s · bottom right (x 96%–100%, y 64%–72%) · appears, slides upward, ease-in · #141614 · [crop](shots/shot_095_el_04.jpg)
5. 889.30–891.83s · middle right (x 96%–100%, y 56%–76%) · disappears, moves upward, ease-in-out · #161815 · [crop](shots/shot_095_el_05.jpg)

</details>

<details class="ref"><summary>Motion #96 900.2–994.1s · 4 events</summary>

![#96 900.2–994.1s](shots/shot_096_strip.jpg)

- Ground #000100; other main colours #030502 #0a0d02 #161304 #2c240a; drawn layer #302e18 #625733 #08717c #ab9a65
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#96 900.2–994.1s](shots/shot_096_elements.jpg)

1. 901.30–963.57s · bottom right (x 87%–93%, y 64%–92%) · changes, moves downward, ease-in · #000000 · [crop](shots/shot_096_el_01.jpg)
2. 938.43–945.10s · middle right (x 76%–100%, y 0%–96%) · changes, moves upward, linear · #0d0d0b · text “66x / X100 / 100” · [crop](shots/shot_096_el_02.jpg)
3. 943.43–944.43s · middle right (x 73%–91%, y 12%–56%) · changes, unfolds upward (draw-on / grow / wipe), ease-out · #040603 · text “66x / X100” · [crop](shots/shot_096_el_03.jpg)
4. 960.30–961.43s · top right (x 80%–89%, y 24%–28%) · disappears, scales up, linear · #2a271e · text “X100” · [crop](shots/shot_096_el_04.jpg)

</details>

<details class="ref"><summary>Motion #97 994.1–1059.1s (dissolve in) · 6 events</summary>

![#97 994.1–1059.1s (dissolve in)](shots/shot_097_strip.jpg)

- Ground #000100; other main colours #040807 #070e0d #111512 #191c19; drawn layer #2c2d1f #484c46 #139aae #9b628d
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#97 994.1–1059.1s (dissolve in)](shots/shot_097_elements.jpg)

1. 1032.83–1035.30s · middle (x 2%–91%, y 0%–100%) · disappears, moves upward, linear · #161612 · text “STEP / X100 / f(x100,t” · [crop](shots/shot_097_el_01.jpg)
2. 1036.10–1036.17s · middle (x 7%–91%, y 0%–96%) · appears, instant · #1e201c · text “X100 / f(x100,t / 0.96” · [crop](shots/shot_097_el_02.jpg)
3. 1037.03–1037.50s · middle left (x 11%–49%, y 16%–88%) · changes, moves downward, ease-in-out · #121412 · text “f(x100,t / casting a long shadow on the sand” · [crop](shots/shot_097_el_03.jpg)
4. 1050.77–1052.43s · middle (x 29%–67%, y 16%–92%) · changes, moves upward, ease-in-out · #16170f · text “f(x100,t / casting a long shadow on the sand” · [crop](shots/shot_097_el_04.jpg)
5. 1052.77–1053.63s · middle (x 29%–60%, y 28%–76%) · changes, moves leftward, linear · #22231e · text “f(x100,t” · [crop](shots/shot_097_el_05.jpg)
6. 1058.57–1058.63s · middle (x 2%–91%, y 0%–100%) · disappears, instant · #1b1c18 · text “STEP / X100 / f(x100,t” · [crop](shots/shot_097_el_06.jpg)

</details>

<details class="ref"><summary>Motion #98 1059.1–1065.8s (dissolve in) · 2 events</summary>

![#98 1059.1–1065.8s (dissolve in)](shots/shot_098_strip.jpg)

- Ground #000000; other main colours #906c4b #9e7d68 #ad8455 #715c42; drawn layer #a57f5f #8e6b4b #5b4d3e #bb9c78
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#98 1059.1–1065.8s (dissolve in)](shots/shot_098_elements.jpg)

1. 1059.20–1059.60s · middle left (x 9%–42%, y 32%–60%) · changes, moves downward, ease-in-out · #9f764b · [crop](shots/shot_098_el_01.jpg)
2. 1062.53–1062.60s · middle left (x 7%–44%, y 28%–92%) · changes, instant · #847f75 · [crop](shots/shot_098_el_02.jpg)

</details>

<details class="ref"><summary>Motion #99 1065.8–1173.7s · 5 events</summary>

![#99 1065.8–1173.7s](shots/shot_099_strip.jpg)

- Ground #000000; other main colours #926c4d #100f06 #9e7d68; drawn layer #2d2c1c #977359 #465d5b
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#99 1065.8–1173.7s](shots/shot_099_elements.jpg)

1. 1067.53–1147.13s · bottom (x 56%–69%, y 80%–100%) · changes, moves rightward, ease-in · #0c0f10 · [crop](shots/shot_099_el_01.jpg)
2. 1126.73–1164.47s · top right (x 67%–71%, y 0%–12%) · appears, slides upward, ease-in-out · #493b22 · [crop](shots/shot_099_el_02.jpg)
3. 1145.47–1146.73s · middle (x 2%–98%, y 8%–96%) · appears, slides leftward, ease-in-out · #171316 · [crop](shots/shot_099_el_03.jpg)
4. 1153.40–1154.33s · middle (x 33%–76%, y 4%–88%) · changes, moves upward, linear · #000000 · [crop](shots/shot_099_el_04.jpg)
5. 1173.60–1173.67s · top left (x 2%–22%, y 4%–40%) · appears, instant · #1f1e1a · [crop](shots/shot_099_el_05.jpg)

</details>

<details class="ref"><summary>Motion #100 1173.7–1225.7s (dissolve in) · 5 events</summary>

![#100 1173.7–1225.7s (dissolve in)](shots/shot_100_strip.jpg)

- Ground #000000; other main colours #99785e #82644c #63513f #483b2d; drawn layer #a88368 #926c4b #5b4933 #b5bcc6
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#100 1173.7–1225.7s (dissolve in)](shots/shot_100_elements.jpg)

- S1. never moves: shape / text block · x 47%–52%, y 22%–26% · #393212 · [crop](shots/shot_100_st_01.jpg)
- S2. never moves: shape / text block · x 39%–46%, y 23%–31% · #393417 · [crop](shots/shot_100_st_02.jpg)
- S3. never moves: shape / text block · x 53%–62%, y 24%–44% · #a07e6b · [crop](shots/shot_100_st_03.jpg)
- S4. never moves: shape / text block · x 34%–38%, y 34%–46% · #282511 · [crop](shots/shot_100_st_04.jpg)
- S5. never moves: shape / text block · x 53%–62%, y 48%–65% · #936b4b · [crop](shots/shot_100_st_05.jpg)
- S6. never moves: shape / text block · x 37%–45%, y 64%–76% · #2f2a14 · [crop](shots/shot_100_st_06.jpg)
1. 1173.80–1174.00s · top left (x 2%–22%, y 4%–40%) · appears, linear · #897d76 · [crop](shots/shot_100_el_01.jpg)
2. 1173.80–1174.00s · middle right (x 42%–98%, y 8%–96%) · changes, moves rightward, linear · #715842 · text “Should still be / realisticimages” · [crop](shots/shot_100_el_02.jpg)
3. 1173.80–1174.00s · bottom left (x 2%–24%, y 56%–96%) · appears, linear · #9e714f · [crop](shots/shot_100_el_03.jpg)
4. 1199.00–1199.07s · middle (x 38%–53%, y 32%–64%) · changes, instant · #51421b · text “Should still be / realisticimages” · [crop](shots/shot_100_el_04.jpg)
5. 1223.93–1224.00s · middle (x 47%–51%, y 52%–64%) · disappears, instant · #7a7c76 · [crop](shots/shot_100_el_05.jpg)

</details>

<details class="ref"><summary>Motion #101 1225.7–1295.7s · 14 events</summary>

![#101 1225.7–1295.7s](shots/shot_101_strip.jpg)

- Ground #000100; other main colours #090c0b #26261b; drawn layer #313224 #676052 #9f9394 #236f8a
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#101 1225.7–1295.7s](shots/shot_101_elements.jpg)

- In sequence: 3 same-size elements, 1.93s apart, about 1.93s each (items 12, 13, 14 below)
1. 1229.47–1288.27s · top right (x 69%–80%, y 8%–32%) · appears, scales up, ease-in-out · #2a2934 · text “X100” · [crop](shots/shot_101_el_01.jpg)
2. 1229.53–1288.20s · middle left (x 0%–33%, y 8%–100%) · appears, slides upward, ease-in-out · #292d2a · text “t=0.02” · [crop](shots/shot_101_el_02.jpg)
3. 1241.33–1288.13s · top right (x 67%–89%, y 4%–12%) · appears, slides leftward, ease-in-out · #231813 · [crop](shots/shot_101_el_03.jpg)
4. 1248.53–1288.20s · top right (x 76%–84%, y 12%–16%) · disappears, ease-in-out · #161816 · [crop](shots/shot_101_el_04.jpg)
5. 1249.27–1287.00s · top right (x 82%–89%, y 20%–28%) · appears, scales up, ease-out · #10220a · [crop](shots/shot_101_el_05.jpg)
6. 1249.87–1267.87s · top right (x 82%–89%, y 28%–32%) · disappears, ease-out · #1b1e1b · [crop](shots/shot_101_el_06.jpg)
7. 1252.20–1287.80s · bottom right (x 78%–98%, y 52%–100%) · changes, moves upward, ease-in · #131f25 · [crop](shots/shot_101_el_07.jpg)
8. 1271.13–1288.33s · middle right (x 51%–91%, y 0%–100%) · appears, unfolds rightward (draw-on / grow / wipe), ease-in-out · #4a4c50 · text “X100” · [crop](shots/shot_101_el_08.jpg)
9. 1271.13–1287.80s · top left (x 0%–36%, y 0%–56%) · appears, slides upward, ease-out · #262a2a · [crop](shots/shot_101_el_09.jpg)
10. 1286.20–1288.27s · middle right (x 64%–93%, y 0%–68%) · appears, unfolds upward (draw-on / grow / wipe), ease-in-out · #172123 · text “X100” · [crop](shots/shot_101_el_10.jpg)
11. 1286.20–1294.13s · middle (x 31%–71%, y 20%–88%) · changes, moves leftward, linear · #0d100b · [crop](shots/shot_101_el_11.jpg)
12. 1288.20–1290.13s · middle (x 24%–71%, y 4%–84%) · changes, moves upward, ease-out · #060906 · [crop](shots/shot_101_el_12.jpg)
13. 1290.47–1292.20s · middle (x 31%–67%, y 12%–80%) · changes, moves upward, ease-out · #080a06 · [crop](shots/shot_101_el_13.jpg)
14. 1292.07–1294.53s · middle (x 31%–64%, y 20%–84%) · changes, unfolds downward (draw-on / grow / wipe), ease-in-out · #161912 · [crop](shots/shot_101_el_14.jpg)

</details>

<details class="ref"><summary>Motion #115 1338.2–1356.3s (dissolve in) · 0 events</summary>

![#115 1338.2–1356.3s (dissolve in)](shots/shot_115_strip.jpg)

- Ground #030303; other main colours #060a08 #111310 #1a1b19 #0e2525; drawn layer #2c2f28 #125b59 #577d7c
- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #119 1380.6–1432.1s (fade in) · 5 events</summary>

![#119 1380.6–1432.1s (fade in)](shots/shot_119_strip.jpg)

- Ground #000100; other main colours #090f0e #191916 #282b27 #3b3933; drawn layer #23302c #4c4942 #847a66 #1e6564
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#119 1380.6–1432.1s (fade in)](shots/shot_119_elements.jpg)

1. 1380.63–1380.90s · top (x 2%–96%, y 16%–40%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #122221 · text “dx =[f(x,t)-9(t)2Vx10gpx(x)]dt / STOCHASTIC DIFFERENTIAL EQUATION (SDE) / ORDINARY DIFFERENTIAL EQUATION (ODE)” · [crop](shots/shot_119_el_01.jpg)
2. 1380.90–1380.97s · top left (x 9%–42%, y 16%–24%) · appears, instant · #262320 · text “STOCHASTIC DIFFERENTIAL EQUATION (SDE)” · [crop](shots/shot_119_el_02.jpg)
3. 1389.43–1397.63s · bottom right (x 60%–96%, y 60%–80%) · changes, ease-in-out · #000000 · text “NEW UPDATE RULE (DDIM) / Xt-1=Xt+bxt) / NEWUPDATE RULE (DDIM)” · [crop](shots/shot_119_el_03.jpg)
4. 1410.17–1414.23s · bottom left (x 4%–20%, y 60%–80%) · changes, ease-in-out · #000000 · [crop](shots/shot_119_el_04.jpg)
5. 1416.77–1416.83s · bottom (x 24%–78%, y 68%–88%) · changes, instant · #2f2812 · text “Xt-1=x+aAxtt+nW / DDPM UPDATE RULE (SIMPLIFIED) / NEW UPDATE RULE (DDIM)” · [crop](shots/shot_119_el_05.jpg)

</details>

<details class="ref"><summary>Motion #120 1432.1–1444.3s (zoom in) · 6 events</summary>

![#120 1432.1–1444.3s (zoom in)](shots/shot_120_strip.jpg)

- Ground #000100; other main colours #936b4d #060a06 #9c7d6a #10100c; drawn layer #977459 #2f2e21
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#120 1432.1–1444.3s (zoom in)](shots/shot_120_elements.jpg)

1. 1432.20–1433.40s · middle (x 18%–96%, y 20%–84%) · appears, slides downward, linear · #181619 · [crop](shots/shot_120_el_01.jpg)
2. 1432.27–1433.60s · middle left (x 0%–31%, y 0%–100%) · changes, moves downward, ease-in-out · #14040d · [crop](shots/shot_120_el_02.jpg)
3. 1432.27–1433.53s · bottom right (x 84%–100%, y 56%–100%) · appears, slides upward, ease-in-out · #011710 · [crop](shots/shot_120_el_03.jpg)
4. 1432.40–1433.47s · top right (x 67%–100%, y 0%–28%) · changes, moves downward, ease-in-out · #0d1010 · [crop](shots/shot_120_el_04.jpg)
5. 1434.33–1436.40s · middle (x 27%–60%, y 12%–96%) · disappears, moves upward, ease-out · #171713 · [crop](shots/shot_120_el_05.jpg)
6. 1440.13–1440.47s · middle right (x 58%–89%, y 20%–76%) · appears, slides downward, linear · #946d4f · [crop](shots/shot_120_el_06.jpg)

</details>

<details class="ref"><summary>Motion #121 1444.3–1446.2s · 4 events</summary>

![#121 1444.3–1446.2s](shots/shot_121_strip.jpg)

- Ground #000002; other main colours #080b07 #1c1d14 #210f3d #213f1a; drawn layer #2c2925 #b41c6d #175eb2 #63a721
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#121 1444.3–1446.2s](shots/shot_121_elements.jpg)

- [crop L1](shots/shot_121_ly_01.jpg) [crop L2](shots/shot_121_ly_02.jpg) · Continuous layer: 20% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 1444.40–1444.67s · middle (x 42%–49%, y 48%–56%) · appears, linear · #2c232d · [crop](shots/shot_121_el_01.jpg)
2. 1445.60–1446.13s · bottom (x 29%–40%, y 88%–96%) · appears, slides leftward, ease-in-out · #232f0e · [crop](shots/shot_121_el_02.jpg)
3. 1445.80–1446.13s · middle right (x 93%–100%, y 44%–48%) · appears, slides leftward, linear · #001b08 · [crop](shots/shot_121_el_03.jpg)
4. 1445.80–1446.13s · bottom right (x 80%–87%, y 96%–100%) · appears, slides leftward, linear · #3b0211 · [crop](shots/shot_121_el_04.jpg)

</details>

<details class="ref"><summary>Motion #122 1446.2–1497.0s (fade in) · 5 events</summary>

![#122 1446.2–1497.0s (fade in)](shots/shot_122_strip.jpg)

- Ground #000202; other main colours #9e7f59 #1b161c #7c6445 #353327; drawn layer #957555 #33382c #58698a #b2abb8
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#122 1446.2–1497.0s (fade in)](shots/shot_122_elements.jpg)

1. 1466.33–1466.40s · bottom left (x 16%–36%, y 64%–100%) · appears, instant · #857874 · [crop](shots/shot_122_el_01.jpg)
2. 1480.60–1486.27s · middle (x 0%–100%, y 8%–64%) · appears, slides leftward, ease-out · #363434 · [crop](shots/shot_122_el_02.jpg)
3. 1492.13–1492.53s · middle (x 16%–84%, y 28%–56%) · changes, moves leftward, ease-in-out · #2e3131 · [crop](shots/shot_122_el_03.jpg)
4. 1493.00–1493.20s · top left (x 13%–36%, y 16%–48%) · changes, ease-in-out · #312f2e · [crop](shots/shot_122_el_04.jpg)
5. 1493.53–1494.07s · middle left (x 13%–33%, y 16%–56%) · changes, moves downward, ease-in-out · #2d2d28 · [crop](shots/shot_122_el_05.jpg)

</details>

<details class="ref"><summary>Motion #154 1627.9–1634.7s · 0 events</summary>

![#154 1627.9–1634.7s](shots/shot_154_strip.jpg)

- Ground #000100; other main colours #0a0e06 #241e0a #004b55 #013840; drawn layer #312c0f #0a5c69 #12abc1 #8e7426
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#154 1627.9–1634.7s](shots/shot_154_elements.jpg)

- S1. never moves: shape / text block · x 41%–59%, y 21%–38% · #2f2805 · [crop](shots/shot_154_st_01.jpg)
- S2. never moves: shape / text block · x 30%–38%, y 38%–52% · #1f1a07 · [crop](shots/shot_154_st_02.jpg)

</details>

<details class="ref"><summary>Motion #155 1634.7–1643.6s · 1 events</summary>

![#155 1634.7–1643.6s](shots/shot_155_strip.jpg)

- Ground #000100; other main colours #060a08 #090f0e #111512 #191c19; drawn layer #3b3b34 #272822 #565854 #8b8b86
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#155 1634.7–1643.6s](shots/shot_155_elements.jpg)

- S1. never moves: shape / text block · x 48%–51%, y 0%–7% · #756d56 · [crop](shots/shot_155_st_01.jpg)
- S2. never moves: shape / text block · x 4%–9%, y 90%–95% · #3e3d34 · text “0.98 / 0.56 / 0.13” · [crop](shots/shot_155_st_02.jpg)
1. 1637.87–1641.53s · middle (x 24%–69%, y 8%–100%) · changes, moves leftward, ease-in-out · #161612 · [crop](shots/shot_155_el_01.jpg)

</details>

<details class="ref"><summary>Motion #166 1673.8–1696.2s · 1 events</summary>

![#166 1673.8–1696.2s](shots/shot_166_strip.jpg)

- Ground #000000; other main colours #8c7c63 #826b4f #6b5944 #9e794c; drawn layer #ad8353 #9a886f #7c684f #474139
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#166 1673.8–1696.2s](shots/shot_166_elements.jpg)

- S1. never moves: shape / text block · x 7%–67%, y 4%–93% · #a97f51 · text “Stable / A Jone tree standing in the middle of a desert, / Diffusion” · [crop](shots/shot_166_st_01.jpg)
- S2. never moves: shape / text block · x 86%–98%, y 95%–99% · #262625 · [crop](shots/shot_166_st_02.jpg)
1. 1678.33–1679.20s · middle right (x 58%–91%, y 28%–52%) · appears, slides leftward, ease-in-out · #978368 · [crop](shots/shot_166_el_01.jpg)

</details>

<details class="ref"><summary>Motion #167 1696.2–1841.3s (blur in) · 4 events</summary>

![#167 1696.2–1841.3s (blur in)](shots/shot_167_strip.jpg)

- Ground #000100; other main colours #060a08 #0a100f #121613 #181b17; drawn layer #332f22 #536d6b #c1a44b
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#167 1696.2–1841.3s (blur in)](shots/shot_167_elements.jpg)

1. 1757.23–1757.50s · middle right (x 67%–84%, y 32%–44%) · disappears, linear · #764f41 · [crop](shots/shot_167_el_01.jpg)
2. 1813.97–1814.57s · top left (x 13%–27%, y 24%–28%) · appears, slides rightward, linear · #3a3d3a · [crop](shots/shot_167_el_02.jpg)
3. 1830.83–1830.90s · top right (x 71%–89%, y 20%–32%) · disappears, instant · #302f22 · text “f(xt,cat)” · [crop](shots/shot_167_el_03.jpg)
4. 1837.57–1838.03s · top (x 4%–89%, y 20%–28%) · changes, moves leftward, ease-in-out · #191608 · text “f(xt,cat)” · [crop](shots/shot_167_el_04.jpg)

</details>

<details class="ref"><summary>Motion #168 1841.3–1936.9s · 5 events</summary>

![#168 1841.3–1936.9s](shots/shot_168_strip.jpg)

- Ground #000100; other main colours #030e06 #081a0c #262721 #0f2b14; drawn layer #1a2f17 #4c5133 #c29314
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#168 1841.3–1936.9s](shots/shot_168_elements.jpg)

1. 1865.60–1935.67s · middle left (x 0%–20%, y 0%–84%) · changes, unfolds leftward (draw-on / grow / wipe), ease-in-out · #000000 · text “f(x,t, cat)” · [crop](shots/shot_168_el_01.jpg)
2. 1865.60–1935.53s · middle right (x 82%–100%, y 0%–100%) · disappears, moves upward, ease-in · #101006 · text “f(x,t,cat) / CONDITIONAL MOCEL” · [crop](shots/shot_168_el_02.jpg)
3. 1903.07–1935.33s · top right (x 91%–100%, y 0%–44%) · changes, moves downward, ease-out · #041209 · [crop](shots/shot_168_el_03.jpg)
4. 1934.87–1935.40s · bottom left (x 2%–13%, y 92%–100%) · disappears, linear · #272a1b · text “t=0.61” · [crop](shots/shot_168_el_04.jpg)
5. 1936.87–1936.93s · middle (x 27%–67%, y 16%–80%) · changes, instant · #1e1f1c · text “f(x, t, cat) / f(x,t)” · [crop](shots/shot_168_el_05.jpg)

</details>

<details class="ref"><summary>Motion #169 1936.9–1958.3s (dissolve in) · 0 events</summary>

![#169 1936.9–1958.3s (dissolve in)](shots/shot_169_strip.jpg)

- Ground #000302; other main colours #0a1b14 #301030 #463b19 #705930; drawn layer #1a381e #4a1d3c #8c705d #e8c148
- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #170 1958.3–1979.7s · 10 events</summary>

![#170 1958.3–1979.7s](shots/shot_170_strip.jpg)

- Ground #000102; other main colours #060b0c #171916; drawn layer #233031 #52517f #dab42f #db12dc
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#170 1958.3–1979.7s](shots/shot_170_elements.jpg)

- [crop L1](shots/shot_170_ly_01.jpg) [crop L2](shots/shot_170_ly_02.jpg) · Continuous layer: 8% of the frame moves through the whole shot (x 33%–62%, y 28%–84%), e.g. drifting gradients, particle flow, breathing glow
1. 1959.80–1973.33s · top (x 47%–84%, y 0%–36%) · changes, moves leftward, ease-in-out · #250625 · [crop](shots/shot_170_el_01.jpg)
2. 1959.80–1973.00s · top left (x 2%–7%, y 28%–36%) · disappears, ease-in-out · #160013 · [crop](shots/shot_170_el_02.jpg)
3. 1959.80–1972.60s · bottom right (x 67%–93%, y 60%–100%) · changes, unfolds leftward (draw-on / grow / wipe), ease-in-out · #2d042d · [crop](shots/shot_170_el_03.jpg)
4. 1959.80–1973.00s · bottom left (x 7%–27%, y 84%–100%) · changes, unfolds rightward (draw-on / grow / wipe), ease-in-out · #260226 · [crop](shots/shot_170_el_04.jpg)
5. 1964.53–1971.67s · bottom right (x 62%–82%, y 72%–100%) · changes, moves upward, ease-out · #170c1a · [crop](shots/shot_170_el_05.jpg)
6. 1966.20–1971.67s · top right (x 53%–93%, y 0%–36%) · changes, moves leftward, ease-out · #0a0a0d · [crop](shots/shot_170_el_06.jpg)
7. 1966.20–1971.67s · top left (x 4%–16%, y 0%–40%) · disappears, ease-out · #002311 · [crop](shots/shot_170_el_07.jpg)
8. 1966.20–1966.47s · bottom right (x 67%–100%, y 40%–100%) · changes, moves leftward, ease-out · #001310 · [crop](shots/shot_170_el_08.jpg)
9. 1966.20–1966.27s · middle left (x 4%–9%, y 44%–68%) · disappears, instant · #001a0b · [crop](shots/shot_170_el_09.jpg)
10. 1966.20–1968.40s · bottom left (x 4%–27%, y 72%–100%) · disappears, ease-out · #042716 · [crop](shots/shot_170_el_10.jpg)

</details>

<details class="ref"><summary>Motion #171 1979.7–1987.9s · 0 events</summary>

![#171 1979.7–1987.9s](shots/shot_171_strip.jpg)

- Ground #000000; other main colours #867760 #736047 #99754a #a68964; drawn layer #9b7e5c #7c6850 #b09470 #4c463e
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#171 1979.7–1987.9s](shots/shot_171_elements.jpg)

- S1. never moves: shape / text block · x 60%–93%, y 32%–52% · #998569 · [crop](shots/shot_171_st_01.jpg)
- S2. never moves: shape / text block · x 60%–73%, y 52%–64% · #716553 · [crop](shots/shot_171_st_02.jpg)
- S3. never moves: shape / text block · x 78%–93%, y 56%–88% · #8b7b64 · [crop](shots/shot_171_st_03.jpg)

</details>

<details class="ref"><summary>Motion #172 1987.9–2005.8s (dissolve in) · 0 events</summary>

![#172 1987.9–2005.8s (dissolve in)](shots/shot_172_strip.jpg)

- Ground #000100; other main colours #b26d2a #8b653c #aa814f #cb8f46; drawn layer #9b896f #846646 #c18543 #353f32
- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #173 2005.8–2017.0s · 6 events</summary>

![#173 2005.8–2017.0s](shots/shot_173_strip.jpg)

- Ground #000100; other main colours #9e774d #8a6a42 #ac8353 #745734; drawn layer #947756 #755d43 #af926c #2c3d2e
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#173 2005.8–2017.0s](shots/shot_173_elements.jpg)

- S1. never moves: shape / text block · x 13%–35%, y 8%–24% · #4c4c4c · text “*A lone tree standing in the / middle of a desert, under the / harsh light of midday, casting a” · [crop](shots/shot_173_st_01.jpg)
- S2. never moves: shape / text block · x 18%–32%, y 25%–51% · #6c6764 · text “Stable / Diffusion” · [crop](shots/shot_173_st_02.jpg)
- S3. never moves: shape / text block · x 18%–31%, y 59%–68% · #044425 · text “Q=1.00 / GUIDANCE SCALE / Q=4.75” · [crop](shots/shot_173_st_03.jpg)
- S4. never moves: shape / text block · x 33%–41%, y 61%–66% · #33302f · [crop](shots/shot_173_st_04.jpg)
- S5. never moves: shape / text block · x 18%–42%, y 71%–92% · #445834 · text “fx,t,prompt / f(x,t)” · [crop](shots/shot_173_st_05.jpg)
- S6. never moves: shape / text block · x 2%–17%, y 75%–80% · #032d18 · text “afx,tprompt-fx,t / afxtprompt-fxt / afx,tprompt-jx,t” · [crop](shots/shot_173_st_06.jpg)
1. 2005.87–2005.93s · middle right (x 47%–96%, y 4%–96%) · appears, instant · #8a7861 · [crop](shots/shot_173_el_01.jpg)
2. 2006.13–2006.33s · top right (x 51%–96%, y 4%–56%) · changes, ease-out · #82705a · [crop](shots/shot_173_el_02.jpg)
3. 2006.87–2006.93s · top right (x 71%–96%, y 12%–52%) · changes, instant · #6e5e4b · [crop](shots/shot_173_el_03.jpg)
4. 2007.60–2007.80s · top right (x 47%–96%, y 12%–44%) · changes, ease-out · #76654f · [crop](shots/shot_173_el_04.jpg)
5. 2008.33–2008.53s · middle right (x 76%–96%, y 48%–68%) · changes, ease-in · #867053 · [crop](shots/shot_173_el_05.jpg)
6. 2009.80–2009.87s · top right (x 47%–96%, y 8%–52%) · changes, instant · #a88d68 · [crop](shots/shot_173_el_06.jpg)

</details>

<details class="ref"><summary>Motion #178 2078.3–2098.9s · 6 events</summary>

![#178 2078.3–2098.9s](shots/shot_178_strip.jpg)

- Ground #000100; other main colours #161312 #915b3a #a4795f #665144; drawn layer #8a593c #d5c8c3 #362f25 #a98b77
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#178 2078.3–2098.9s](shots/shot_178_elements.jpg)

- S1. never moves: shape / text block · x 17%–27%, y 60%–65% · #9a5f3c · [crop](shots/shot_178_st_01.jpg)
- S2. never moves: shape / text block · x 7%–15%, y 61%–65% · #8c5431 · [crop](shots/shot_178_st_02.jpg)
1. 2078.87–2080.13s · middle left (x 2%–49%, y 36%–72%) · changes, moves leftward, ease-in-out · #7c4930 · text “CLIP / DIFFUSION MODELS / cat"” · [crop](shots/shot_178_el_01.jpg)
2. 2079.53–2080.20s · middle left (x 0%–44%, y 32%–72%) · changes, unfolds leftward (draw-on / grow / wipe), ease-out · #7b4b35 · text “CLIP / cat" / TEXT” · [crop](shots/shot_178_el_02.jpg)
3. 2086.80–2088.67s · middle left (x 0%–33%, y 32%–64%) · changes, moves upward, linear · #9d684e · text “cat" / TEXT / ENCODER” · [crop](shots/shot_178_el_03.jpg)
4. 2091.53–2093.20s · middle right (x 64%–98%, y 32%–68%) · changes, moves upward, ease-out · #19091a · text “PROMPT GUIDANCE” · [crop](shots/shot_178_el_04.jpg)
5. 2094.40–2097.20s · middle (x 47%–53%, y 44%–60%) · disappears, linear · #201901 · [crop](shots/shot_178_el_05.jpg)
6. 2096.47–2097.20s · middle (x 44%–56%, y 36%–60%) · changes, moves downward, linear · #000000 · [crop](shots/shot_178_el_06.jpg)

</details>

<details class="ref"><summary>Motion #179 2098.9–2105.1s · 4 events</summary>

![#179 2098.9–2105.1s](shots/shot_179_strip.jpg)

- Ground #000100; other main colours #0f140d; drawn layer #262d14 #c69615 #47532c #897b4e
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#179 2098.9–2105.1s](shots/shot_179_elements.jpg)

1. 2099.10–2100.70s · top left (x 0%–18%, y 0%–36%) · changes, unfolds leftward (draw-on / grow / wipe), ease-in-out · #000000 · [crop](shots/shot_179_el_01.jpg)
2. 2099.17–2100.50s · bottom right (x 84%–100%, y 36%–100%) · changes, moves downward, ease-in · #000000 · [crop](shots/shot_179_el_02.jpg)
3. 2099.17–2100.70s · bottom left (x 0%–16%, y 60%–100%) · changes, moves upward, ease-in-out · #000000 · [crop](shots/shot_179_el_03.jpg)
4. 2101.97–2102.03s · middle (x 11%–56%, y 40%–64%) · changes, instant · #082a16 · text “f(x,t,cat)- f(x,t) / f(x,t) / f(x,t,cat)-f(x,t)” · [crop](shots/shot_179_el_04.jpg)

</details>

<details class="ref"><summary>Motion #180 2105.1–2110.4s · 2 events</summary>

![#180 2105.1–2110.4s](shots/shot_180_strip.jpg)

- Ground #000100; other main colours #967752 #846746 #a8875f #6f593a; drawn layer #907657 #aa906d #735e47 #283a2c
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#180 2105.1–2110.4s](shots/shot_180_elements.jpg)

- S1. never moves: shape / text block · x 13%–35%, y 8%–24% · #4c4c4c · text “*A lone tree standing in the / middle of a desert, under the / harsh light of midday, casting a” · [crop](shots/shot_180_st_01.jpg)
- S2. never moves: vertical line · x 47%–50%, y 16%–70% · #65584b · [crop](shots/shot_180_st_02.jpg)
- S3. never moves: shape / text block · x 18%–32%, y 25%–51% · #6e6964 · text “Stable / Diffusion” · [crop](shots/shot_180_st_03.jpg)
- S4. never moves: shape / text block · x 18%–31%, y 59%–68% · #084425 · text “Q=1.00 / GUIDANCE SCALE / Q=4.50” · [crop](shots/shot_180_st_04.jpg)
- S5. never moves: shape / text block · x 84%–96%, y 70%–87% · #826243 · [crop](shots/shot_180_st_05.jpg)
- S6. never moves: shape / text block · x 18%–42%, y 71%–92% · #455836 · text “fx,t,prompt / f(x,t)” · [crop](shots/shot_180_st_06.jpg)
- S7. never moves: shape / text block · x 2%–17%, y 75%–80% · #092c19 · text “afx,t,prompt-fx,t” · [crop](shots/shot_180_st_07.jpg)
- S8. never moves: shape / text block · x 74%–86%, y 77%–92% · #816443 · [crop](shots/shot_180_st_08.jpg)
- [crop L1](shots/shot_180_ly_01.jpg) [crop L2](shots/shot_180_ly_02.jpg) · Continuous layer: 4% of the frame moves through the whole shot (x 24%–96%, y 8%–64%), e.g. drifting gradients, particle flow, breathing glow
1. 2105.20–2105.33s · middle right (x 51%–96%, y 28%–56%) · changes, instant · #84715b · [crop](shots/shot_180_el_01.jpg)
2. 2105.60–2105.93s · middle right (x 71%–96%, y 20%–52%) · changes, moves rightward, ease-out · #6e5f4b · [crop](shots/shot_180_el_02.jpg)

</details>

<details class="ref"><summary>Motion #189 2137.4–2139.8s · 0 events</summary>

![#189 2137.4–2139.8s](shots/shot_189_strip.jpg)

- Ground #0a0a0a; other main colours #232326 #3f3f3c #391814 #52796f; drawn layer #4d413f #836d5b #31a280 #bca88b
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#189 2137.4–2139.8s](shots/shot_189_elements.jpg)

- S1. never moves: shape / text block · x 37%–64%, y 0%–17% · #8b5b50 · [crop](shots/shot_189_st_01.jpg)
- S2. never moves: shape / text block · x 24%–42%, y 7%–34% · #5b5b5b · text “Welch Labs” · [crop](shots/shot_189_st_02.jpg)
- S3. never moves: shape / text block · x 17%–24%, y 19%–31% · #82828f · [crop](shots/shot_189_st_03.jpg)
- S4. never moves: shape / text block · x 23%–34%, y 35%–38% · #585858 · [crop](shots/shot_189_st_04.jpg)
- S5. never moves: shape / text block · x 16%–44%, y 43%–70% · #ae9154 · text “M=E-csin” · [crop](shots/shot_189_st_05.jpg)
- S6. never moves: shape / text block · x 49%–82%, y 43%–70% · #4d9b7e · [crop](shots/shot_189_st_06.jpg)
- S7. never moves: shape / text block · x 36%–51%, y 48%–59% · #4d4b45 · text “M=E-csin” · [crop](shots/shot_189_st_07.jpg)
- S8. never moves: shape / text block · x 16%–82%, y 76%–97% · #547c6d · [crop](shots/shot_189_st_08.jpg)

</details>

<details class="ref"><summary>Motion #190 2139.8–2146.0s (blur in) · 2 events</summary>

![#190 2139.8–2146.0s (blur in)](shots/shot_190_strip.jpg)

- Ground #0b0b0b; other main colours #2c2020 #403e3e #6f6a64 #9b8e7c; drawn layer #5a443e #9b8976 #e3dfde #319a7e
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#190 2139.8–2146.0s (blur in)](shots/shot_190_elements.jpg)

- [crop L1](shots/shot_190_ly_01.jpg) [crop L2](shots/shot_190_ly_02.jpg) · Continuous layer: 62% of the frame moves through the whole shot (x 16%–80%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 2144.30–2144.57s · middle right (x 80%–82%, y 44%–60%) · disappears, moves upward, ease-out · #29292c · [crop](shots/shot_190_el_01.jpg)
2. 2144.90–2145.10s · bottom right (x 80%–82%, y 64%–76%) · appears, slides upward, ease-in-out · #6f6f6f · [crop](shots/shot_190_el_02.jpg)

</details>

<details class="ref"><summary>Motion #192 2154.5–2158.9s · 5 events</summary>

![#192 2154.5–2158.9s](shots/shot_192_strip.jpg)

- Ground #0a0a0a; other main colours #232425 #3d3e3a #311314 #606052; drawn layer #53403e #877866 #29a17a #bfb9aa
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#192 2154.5–2158.9s](shots/shot_192_elements.jpg)

- [crop L1](shots/shot_192_ly_01.jpg) [crop L2](shots/shot_192_ly_02.jpg) · Continuous layer: 60% of the frame moves through the whole shot (x 16%–80%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 2154.57–2158.83s · top (x 62%–69%, y 0%–4%) · disappears, moves leftward, ease-out · #1b1b1b · [crop](shots/shot_192_el_01.jpg)
2. 2154.57–2157.30s · bottom (x 47%–49%, y 68%–80%) · disappears, moves downward, ease-in-out · #232120 · [crop](shots/shot_192_el_02.jpg)
3. 2156.37–2157.03s · top right (x 56%–80%, y 16%–36%) · disappears, moves rightward, linear · #292b29 · text “- e sin / NEURAL / LAWS” · [crop](shots/shot_192_el_03.jpg)
4. 2156.37–2157.37s · bottom (x 47%–49%, y 88%–100%) · disappears, moves downward, linear · #252525 · [crop](shots/shot_192_el_04.jpg)
5. 2158.83–2158.90s · middle right (x 80%–82%, y 44%–60%) · appears, instant · #202020 · [crop](shots/shot_192_el_05.jpg)

</details>

<details class="ref"><summary>Motion #198 2219.9–2239.9s · 2 events</summary>

![#198 2219.9–2239.9s](shots/shot_198_strip.jpg)

- Ground #000100; other main colours #0a100f #272929 #313534 #191c19; drawn layer #555853 #373a35 #81827c
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#198 2219.9–2239.9s](shots/shot_198_elements.jpg)

- S1. never moves: shape / text block · x 28%–33%, y 2%–13% · #005869 · [crop](shots/shot_198_st_01.jpg)
- S2. never moves: shape / text block · x 35%–50%, y 2%–13% · #7c7f7c · text “ft Clicky Stuffs / t Clicky Stuffs” · [crop](shots/shot_198_st_02.jpg)
- S3. never moves: shape / text block · x 51%–65%, y 2%–11% · #888a88 · [crop](shots/shot_198_st_03.jpg)
- S4. never moves: shape / text block · x 67%–72%, y 2%–13% · #595241 · [crop](shots/shot_198_st_04.jpg)
- S5. never moves: shape / text block · x 5%–85%, y 48%–67% · #51524d · text “These videos are unsponsored, instead funded by viewers. / Special thanks to the ones listed below | 3b1b.co/support / Special thanks to the ones listed below |” · [crop](shots/shot_198_st_05.jpg)
- S6. never moves: shape / text block · x 32%–42%, y 48%–52% · #1e201e · [crop](shots/shot_198_st_06.jpg)
- S7. never moves: shape / text block · x 82%–95%, y 48%–52% · #1e201e · [crop](shots/shot_198_st_07.jpg)
- [crop L1](shots/shot_198_ly_01.jpg) [crop L2](shots/shot_198_ly_02.jpg) · Continuous layer: 17% of the frame moves through the whole shot (x 2%–87%, y 64%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 2221.37–2238.17s · bottom right (x 87%–91%, y 92%–100%) · appears, slides upward, ease-in-out · #4f514f · text “Mara Cating-subramanian” · [crop](shots/shot_198_el_01.jpg)
2. 2239.43–2239.83s · bottom (x 38%–44%, y 68%–76%) · appears, unfolds upward (draw-on / grow / wipe), linear · #4c4f4c · [crop](shots/shot_198_el_02.jpg)

</details>

### Edit

- Cut in the order and lengths of the shot list
- Rhythm: 5.3 cuts per minute, 5.15s average live-action shot; 5 camera set-up(s) / location(s); 22 jump cut(s) and 5 punch-in(s) within the same set-up; inserts (screenshots / screen recordings / cards / stock) take 74%; 84% of cuts land in pauses of the speech (cutting on breaths); transitions blur transition×5, cut×98, dissolve×15, fade×8, jump cut×65, slide×2, wipe×3, zoom transition×1

**Transitions**

<details class="ref"><summary>all 34</summary>

| Time | Into shot | Transition |
|---|---|---|
| 3.1–3.9s | #2 | fade, through black, 0.7s |
| 33.8–34.1s | #5 | blur transition, 0.3s |
| 48.3–49.5s | #8 | slide, rightwards, both pictures move, 1.2s |
| 142.3–142.7s | #26 | blur transition, 0.4s |
| 142.6–143.2s | #27 | fade, through black, 0.6s |
| 148.2–149.1s | #28 | wipe, opening from the centre, 0.9s |
| 182.8–183.0s | #35 | wipe, leftwards, 0.2s |
| 185.6–186.1s | #36 | dissolve, 0.5s |
| 216.3–217.5s | #40 | fade, through black, 1.2s |
| 327.0–327.7s | #62 | dissolve, 0.8s |
| 383.8–384.4s | #63 | fade, through black, 0.5s |
| 580.2–580.7s | #80 | dissolve, 0.5s |
| 647.6–647.9s | #83 | dissolve, 0.3s |
| 682.3–683.2s | #84 | dissolve, 0.9s |
| 734.2–734.6s | #92 | fade, through black, 0.4s |
| 785.8–786.1s | #93 | dissolve, 0.2s |
| 796.2–796.6s | #94 | dissolve, 0.4s |
| 993.9–994.2s | #97 | dissolve, 0.4s |
| 1058.8–1059.3s | #98 | dissolve, 0.5s |
| 1173.6–1174.0s | #100 | dissolve, 0.4s |
| 1338.2–1338.8s | #115 | dissolve, 0.6s |
| 1356.0–1356.4s | #116 | dissolve, 0.5s |
| 1377.5–1380.6s | #119 | fade, through black, 3.1s |
| 1432.1–1432.7s | #120 | zoom transition, 0.6s |
| 1445.3–1447.6s | #122 | fade, through black, 2.3s |
| 1538.9–1540.3s | #135 | slide, upwards, both pictures move, 1.4s |
| 1582.2–1582.6s | #146 | blur transition, 0.4s |
| 1696.2–1696.5s | #167 | blur transition, 0.2s |
| 1936.9–1937.1s | #169 | dissolve, 0.2s |
| 1987.7–1988.1s | #172 | dissolve, 0.4s |
| 2127.9–2129.3s | #188 | fade, through black, 1.4s |
| 2139.8–2140.0s | #190 | blur transition, 0.2s |
| 2207.6–2208.6s | #196 | wipe, 1.0s |
| 2211.6–2212.0s | #197 | dissolve, 0.4s |

</details>

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:03.867 · code / template render</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): This is part of a series of guest videos
- Text track (text in the picture/middle): W / Welch Labs
- Text track (text in the picture/top): This is a guest video from
- Motion beats within the shot: 0.47s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#2 00:03.867–00:10.200 · AI-generated video + code / editor overlays (subtitles)</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame AI-generated clip (Wan 2.1 output): astronaut riding a horse on the moon with Earth in the sky.
- Framing / light: medium close-up; right of centre; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (subtitle/bottom): VEC3 Prorspt: An astroearut os the moon  / VEC3 Prorspt: An astroearut os fhe moon  / VEC3 Prorspt An antroearat on the moon r
- Motion beats within the shot: 4.87s
- [AI assistant review] the narration names Wan 2.1 as the generator; horse/astronaut morph slightly between frames; overly clean lighting

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - Photographic texture: noise σ=1.92, 120 colours, 9% flat blocks
  - Duplicate frames follow a 24→30 pattern (19%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout), the source is 24/25fps (the frame rate of films and TV; AI video often uses it too). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - The picture sits inside black bars (box x6% y0% w88% h100%); picture statistics measured inside the box only

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#3 00:10.200–00:28.467 · code / template render</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - On a dark ground the lit part is almost all fine dots / thin lines (only 9% of lit pixels shade gently, 28 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 76% flat colour blocks, 95% of pixels use only 2 colours, 16% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 96% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Duplicate frames follow a 24→30 pattern (28%, period 4): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#4 00:28.467–00:33.833 · code / template render</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): t=0.98 / t=0.67 / t=0.35 / t=0.04
- Text track (text in the picture/middle): f(x,t,cat) / f(x,t, cat)
- Text track (text in the picture/middle): CONDTIONAL MOCEL / CONDITIONAL MOCEL
- Motion beats within the shot: 30.47s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - On a dark ground the lit part is almost all fine dots / thin lines (only 8% of lit pixels shade gently, 27 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 22% flat colour blocks, 95% of pixels use only 8 colours, 12% axis-aligned edges

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#5 00:33.833–00:42.533 · code / template render</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): =1.00 / f / t=0.68 / t=0.35
- Motion beats within the shot: 36.90s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - On a dark ground the lit part is almost all fine dots / thin lines (only 12% of lit pixels shade gently, 29 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 36% flat colour blocks, 95% of pixels use only 8 colours, 14% axis-aligned edges

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#6 00:42.533–00:47.133 · live action + code / editor overlays (static graphics); brings in real material (live footage)</summary>

![shot_006](shots/shot_006.jpg)

**Visible on screen** (check against the frames)
- Picture: Presenter talking head: man in a dark T-shirt in front of bookshelves, warm practical lights, fixed medium shot.
- Camera / lighting: close-up; fixed camera (tripod / mount / on the desk); night / low-light ambient, no dedicated fill; key light frame right (side light); lighting ratio about 3.3:1 (1.7 stops); medium-soft
- [AI assistant review] real skin, hands gesturing naturally, consistent bookshelf background, practical lamp light

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Low-light shot: 37% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.43, 113 colours, 6% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#7 00:47.133–00:48.867 · AI-generated video + code / editor overlays (text labels)</summary>

![shot_007](shots/shot_007.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame AI-generated clip (Wan 2.1 output): astronaut riding a horse on the moon with Earth in the sky.
- Framing / light: medium close-up; left of centre; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (text/middle): Pn
- [AI assistant review] the narration names Wan 2.1 as the generator; horse/astronaut morph slightly between frames; overly clean lighting

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - Rendered texture: 32% flat colour blocks, 95% of pixels use only 49 colours, 15% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#8 00:48.867–01:00.767 · AI-generated video + code / editor overlays (subtitles)</summary>

![shot_008](shots/shot_008.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: medium shot; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (subtitle/middle): Prompt / Prompte
- Text track (subtitle/middle): An ast / horse / An astronaut riding  / horse on the Moon
- Text track (subtitle/middle): Wan2.1 / Wan2.1-T2V-148 / Wan2.1-T2V-1480
- Text track (subtitle/middle): holding an American / flag
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - 90% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 66% flat colour blocks, 95% of pixels use only 23 colours, 41% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 96% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#9 01:00.767–01:02.800 · AI-generated video + code / editor overlays (text labels, subtitles)</summary>

![shot_009](shots/shot_009.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: medium shot; left of centre; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (text/middle): Prompt
- Text track (subtitle/middle): An astronaut riding / horse on the Moon
- Text track (subtitle/middle): holding an American / flag / holding a laptop
- Text track (subtitle/middle): Wan2.1 / Wan2.1-T2V-148
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - 66% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 59% flat colour blocks, 95% of pixels use only 51 colours, 44% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 96% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#10 01:02.800–01:04.800 · AI-generated video + code / editor overlays (text labels, subtitles)</summary>

![shot_010](shots/shot_010.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: medium shot; left of centre; key light frontal (from the camera side; both sides of the subject about equally bright); hard light (sharp shadow edge); cool tone
- Text track (text/middle): Prompt
- Text track (subtitle/middle): An astronaut riding / horse on the Moon / An astronaut
- Text track (text/middle): holding a meeting
- Text track (subtitle/middle): Wan2.1 / Wan2.1-T2V-148
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - Rendered texture: 59% flat colour blocks, 95% of pixels use only 64 colours, 36% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#11 01:04.800–01:09.233 · AI-generated video + code / editor overlays (text labels, subtitles)</summary>

![shot_011](shots/shot_011.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: medium close-up; right of centre; key light frame right, three-quarter front; unclear; cool tone
- Text track (text/middle): Prompt
- Text track (text/middle): An astronaut
- Text track (subtitle/middle): Wan2.1 / Wan2.1-T2V-148
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - Rendered texture: 68% flat colour blocks, 95% of pixels use only 69 colours, 36% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#12 01:09.233–01:14.133 · AI-generated video + code / editor overlays (text labels, subtitles)</summary>

![shot_012](shots/shot_012.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: extreme close-up; right of centre; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (text/middle): Prompt
- Text track (subtitle/middle): Wan2.1 / Wan2.1-T2V-148
- Motion beats within the shot: 70.57s
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - 54% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - A face covers 8% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#13 01:14.133–01:24.833 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_013](shots/shot_013.jpg)

**Visible on screen** (check against the frames)
- Picture: Screen capture: source code in a dark editor / YouTube channel page with video thumbnails.
- Text track (text in the picture/bottom): RAXA / 170 / 171 / F_yrerg!
- Text track (text in the picture/bottom): corag. / 159
- Text track (text in the picture/bottom): 173 / 176 / corte_L / context
- Text track (text in the picture/middle): cosTeatlie / Pusctesis / Mrilat / torch
- Motion beats within the shot: 76.03s
- [AI assistant review] real UI elements, editor text, channel layout

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 100%, live action 0%, AI-generated video 0% (user)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to screen recording / screenshot: Claude frame-by-frame review: screen_capture
  - 62% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (only 5% of lit pixels shade gently, 16 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 74% flat colour blocks, 95% of pixels use only 3 colours, 36% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 99% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#14 01:24.833–01:25.900 · code / template render</summary>

![shot_014](shots/shot_014.jpg)

**Visible on screen** (check against the frames)
- Picture: Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black.
- [AI assistant review] per-pixel random color noise, structure slowly appears = model intermediate outputs visualised

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - Photographic texture: noise σ=1.53, 286 colours, 0% flat blocks
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - Temporal noise 2.62, 3% of pixels unchanged frame to frame: sensor noise is present, consistent with live action
  - The picture sits inside black bars (box x15% y15% w70% h70%); picture statistics measured inside the box only

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#15 01:25.900–01:26.667 · code / template render</summary>

![shot_015](shots/shot_015.jpg)

**Visible on screen** (check against the frames)
- Picture: Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black.
- [AI assistant review] per-pixel random color noise, structure slowly appears = model intermediate outputs visualised

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - Photographic texture: noise σ=1.43, 220 colours, 0% flat blocks
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - Temporal noise 1.38, 47% of pixels unchanged frame to frame: sensor noise is present, consistent with live action
  - The picture sits inside black bars (box x15% y15% w70% h70%); picture statistics measured inside the box only

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#16 01:26.667–01:27.167 · code / template render</summary>

![shot_016](shots/shot_016.jpg)

**Visible on screen** (check against the frames)
- Picture: Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black.
- [AI assistant review] per-pixel random color noise, structure slowly appears = model intermediate outputs visualised

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - Photographic texture: noise σ=1.39, 212 colours, 0% flat blocks
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - Temporal noise 1.31, 51% of pixels unchanged frame to frame: sensor noise is present, consistent with live action
  - The picture sits inside black bars (box x15% y15% w70% h70%); picture statistics measured inside the box only

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#17 01:27.167–01:58.133 · code / template render</summary>

![shot_017](shots/shot_017.jpg)

**Visible on screen** (check against the frames)
- Picture: Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black.
- Text track (text in the picture/middle): TRANSFORMER
- [AI assistant review] per-pixel random color noise, structure slowly appears = model intermediate outputs visualised

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 7% of lit pixels shade gently, 14 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 80% flat colour blocks, 95% of pixels use only 28 colours, 17% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#18 01:58.133–01:58.867 · code / template render</summary>

![shot_018](shots/shot_018.jpg)

**Visible on screen** (check against the frames)
- Picture: Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black.
- [AI assistant review] per-pixel random color noise, structure slowly appears = model intermediate outputs visualised

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - Photographic texture: noise σ=1.26, 187 colours, 0% flat blocks
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - Temporal noise 2.61, 3% of pixels unchanged frame to frame: sensor noise is present, consistent with live action
  - The picture sits inside black bars (box x15% y15% w70% h70%); picture statistics measured inside the box only

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#19 01:58.867–01:59.533 · code / template render</summary>

![shot_019](shots/shot_019.jpg)

**Visible on screen** (check against the frames)
- Picture: Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black.
- [AI assistant review] per-pixel random color noise, structure slowly appears = model intermediate outputs visualised

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - Photographic texture: noise σ=1.42, 198 colours, 0% flat blocks
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - Temporal noise 2.62, 3% of pixels unchanged frame to frame: sensor noise is present, consistent with live action
  - The picture sits inside black bars (box x15% y15% w70% h70%); picture statistics measured inside the box only

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#20 01:59.533–01:59.933 · code / template render</summary>

![shot_020](shots/shot_020.jpg)

**Visible on screen** (check against the frames)
- Picture: Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black.
- [AI assistant review] per-pixel random color noise, structure slowly appears = model intermediate outputs visualised

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - Photographic texture: noise σ=1.16, 172 colours, 0% flat blocks
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - Temporal noise 2.59, 3% of pixels unchanged frame to frame: sensor noise is present, consistent with live action
  - The picture sits inside black bars (box x15% y15% w70% h70%); picture statistics measured inside the box only

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#21 01:59.933–02:00.933 · code / template render</summary>

![shot_021](shots/shot_021.jpg)

**Visible on screen** (check against the frames)
- Picture: Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black.
- [AI assistant review] per-pixel random color noise, structure slowly appears = model intermediate outputs visualised

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - Photographic texture: noise σ=1.12, 183 colours, 0% flat blocks
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - Temporal noise 2.62, 3% of pixels unchanged frame to frame: sensor noise is present, consistent with live action
  - The picture sits inside black bars (box x15% y15% w70% h70%); picture statistics measured inside the box only

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#22 02:00.933–02:02.267 · code / template render</summary>

![shot_022](shots/shot_022.jpg)

**Visible on screen** (check against the frames)
- Picture: Random noise video frames and partly denoised frames (diffusion step outputs), shown full or framed on black.
- [AI assistant review] per-pixel random color noise, structure slowly appears = model intermediate outputs visualised

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - Photographic texture: noise σ=1.09, 190 colours, 0% flat blocks
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - Temporal noise 2.60, 4% of pixels unchanged frame to frame: sensor noise is present, consistent with live action
  - The picture sits inside black bars (box x15% y15% w70% h70%); picture statistics measured inside the box only

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#23 02:02.267–02:03.600 · AI-generated video + code / editor overlays (static graphics)</summary>

![shot_023](shots/shot_023.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame AI-generated clip (Wan 2.1 output): astronaut riding a horse on the moon with Earth in the sky.
- Framing / light: medium close-up; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- [AI assistant review] the narration names Wan 2.1 as the generator; horse/astronaut morph slightly between frames; overly clean lighting

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 10% of lit pixels shade gently, 7 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 48% flat colour blocks, 95% of pixels use only 122 colours, 12% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#24 02:03.600–02:12.100 · AI-generated video</summary>

![shot_024](shots/shot_024.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame AI-generated clip (Wan 2.1 output): astronaut riding a horse on the moon with Earth in the sky.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- [AI assistant review] the narration names Wan 2.1 as the generator; horse/astronaut morph slightly between frames; overly clean lighting

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - Rendered texture: 65% flat colour blocks, 95% of pixels use only 35 colours, 17% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#25 02:12.100–02:22.333 · live action + code / editor overlays (static graphics); brings in real material (live footage)</summary>

![shot_025](shots/shot_025.jpg)

**Visible on screen** (check against the frames)
- Picture: Presenter talking head: man in a dark T-shirt in front of bookshelves, warm practical lights, fixed medium shot.
- Camera / lighting: close-up; fixed camera (tripod / mount / on the desk); night / low-light ambient, no dedicated fill; key light frame right (side light); lighting ratio about 3.5:1 (1.8 stops); medium-soft
- [AI assistant review] real skin, hands gesturing naturally, consistent bookshelf background, practical lamp light

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Low-light shot: 32% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.44, 120 colours, 7% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#26 02:22.333–02:23.000 · code / template render</summary>

![shot_026](shots/shot_026.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - Rendered texture: 88% flat colour blocks, 95% of pixels use only 2 colours, 61% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#27 02:23.000–02:28.667 · code / template render</summary>

![shot_027](shots/shot_027.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): d D dasses rnpecinty / 74 / ceges Eeegh i peerl / STEP
- Text track (text in the picture/bottom): CLIP
- Text track (text in the picture/middle): =
- Text track (text in the picture/middle): CLIP / DIFFUSION MODELS / PROMPT GUIDANCE
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 67% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 30% of lit pixels shade gently, 20 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 67% flat colour blocks, 95% of pixels use only 28 colours, 45% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 97% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#28 02:28.667–02:30.633 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_028](shots/shot_028.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): tgedeae's dsne / sorme lex CL jyewdy veirs oe irage eecod / esangles A tes tiw te karred ses ecader  / a xeo-dbet lixar clawifer y cnboddisg th
- Text track (subtitle/bottom): claiic dact by wig ge clae bed en / eir dtienry kard vil -aad pdicing  / rte e   cerope / Bwymisp
- Text track (subtitle/bottom): o ptg ae Vs De Aie / 3OTKLM  Syd / STEP / teir supervision to 1000 ad 18291 classe
- Text track (subtitle/bottom): 200 ICMLM Bsk Sariyikdix et el.D020 aod  / gy. Bed appeoacbes also sse satic setmxs / gy. Bed appeoacbes also sse satic setmxs
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 72% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 32% flat colour blocks, 95% of pixels use only 48 colours, 40% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#29 02:30.633–02:34.867 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_029](shots/shot_029.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); medium-soft
- Text track (subtitle/bottom): "A photo ofa dog / ENCODER / TEXT / A phcte ef a ra
- Text track (subtitle/middle): A photo of a cat" / TEXT / ENCODER / 0.23 -0.140.75
- Text track (subtitle/middle): IMAGE / 0.21-0.12 / .. / 0.71
- Text track (text/middle): ENCODER
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Photographic texture: noise σ=1.70, 104 colours, 4% flat blocks
  - Temporal noise 1.52, 21% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#30 02:34.867–02:42.933 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_030](shots/shot_030.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 2.2:1 (1.1 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): 0.210.120.71 / 0.810.760.43 / -0.13-0.10 / -IL56
- Text track (subtitle/bottom): [0.14 -0.11 0.54] / [0.14-0.11-0.54 / -0.14 -0.11 0.51
- Text track (subtitle/middle): 13-0.10-056 / "A photo of a cat" / 0.230.140.75 / "Aghoto of acat"
- Text track (subtitle/middle): 0.23 0.140.75] / 0.23 0.14 0.75
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 79% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#31 02:42.933–02:50.100 · code / template render</summary>

![shot_031](shots/shot_031.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): ENCODER
- Text track (text in the picture/middle): IMAGE / Iman =[-0.13 0.10  0.56] / ENCODER / Iman
- Text track (text in the picture/middle): IMAGE / Iman = [-0.13 0.10  0.50]
- Text track (text in the picture/middle): man
- Motion beats within the shot: 163.67s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 12% of lit pixels shade gently, 25 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 77% flat colour blocks, 95% of pixels use only 8 colours, 67% axis-aligned edges
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - Nearly colourless frame (saturation 0.03) with only 8 colours: a flat UI / document picture, not a shaded 3D render

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#32 02:50.100–02:56.800 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_032](shots/shot_032.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; moving camera (gimbal / handheld pan); night / low-light ambient, no dedicated fill; key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); medium-soft
- Text on objects in the scene (not subtitles): A phote of a ran, 74, L1F
- Text track (subtitle/bottom): A phote of a ran / 74 / L1F
- Text track (subtitle/bottom): CLIP / DIFFUSION / IP / DIFFUSION MODELS
- Text track (text/middle): A photo of a cat"
- Text track (text/middle): A pheto of a dog
- Motion beats within the shot: 173.90s
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Rendered texture: 51% flat colour blocks, 95% of pixels use only 39 colours, 50% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#33 02:56.800–03:01.833 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_033](shots/shot_033.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text on objects in the scene (not subtitles): +Noise, +Nol
- Text track (text/middle): Training
- Text track (subtitle/middle): +Noise / +Nol
- Text track (subtitle/middle): JO / Q0 / Jt
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 86% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=2.17, 130 colours, 1% flat blocks
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - The picture sits inside black bars (box x4% y4% w93% h93%); picture statistics measured inside the box only

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#34 03:01.833–03:03.033 · live action + code / editor overlays (static graphics); brings in real material (live footage)</summary>

![shot_034](shots/shot_034.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: close-up; fixed camera (tripod / mount / on the desk); night / low-light ambient, no dedicated fill; key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); soft light (almost no lit / shadow edge)
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 71% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 14% flat colour blocks, 95% of pixels use only 45 colours, 64% axis-aligned edges
  - 99% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#35 03:03.033–03:05.967 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_035](shots/shot_035.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text on objects in the scene (not subtitles): xxx+xxxxgx, (S, Gs
- Text track (subtitle/bottom): Diffese oc iggpar to be arestrt css of l / forwaed poocess and tho xodal ardhixcure / g wanker f degcx ef frcedom in imcmrtais / xl=
- Text track (subtitle/bottom): processTo gide cr coiceswe cabsh a nw cx / and dcrctsisg scorz mzching (Seciea 3.2) / ojective fer dffasion ookh (Secee 34Uhsa / where es is a function approximator inte
- Text track (subtitle/bottom): and crpirical st (Sccice 4Or dicuon n ca / X1Fereard peocess and  / to compute x1= / XE
- Text track (text/bottom): din Busher
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Rendered texture: 43% flat colour blocks, 95% of pixels use only 24 colours, 41% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#36 03:05.967–03:09.733 · code / template render</summary>

![shot_036](shots/shot_036.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): MOOELEARSSTOPEEDICTTHS / OSELEARNSTOETTH / INOSELLEAMTMEOCTTHES / IMOELEANGTOMEOKTHES
- Text track (text in the picture/middle): Clean Imagee / ~N(0,I) / CleanImage / ~(0,I)
- Text track (text in the picture/middle): x+-e / x+1-et / x+-et
- Text track (text in the picture/middle): Total Added Noise / Model Output
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 98% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 53% flat colour blocks, 95% of pixels use only 23 colours, 52% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 99% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#37 03:09.733–03:19.200 · code / template render</summary>

![shot_037](shots/shot_037.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): 100 / STEP
- Text track (text in the picture/middle): 100
- Text track (text in the picture/middle): px99100=N2)
- Text track (text in the picture/top): px100|x99=N02 / px100|x99=02
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 14% of lit pixels shade gently, 40 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 77% flat colour blocks, 95% of pixels use only 2 colours, 68% axis-aligned edges
  - 99% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - Nearly colourless frame (saturation 0.03) with only 2 colours: a flat UI / document picture, not a shaded 3D render

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#38 03:19.200–03:31.167 · code / template render</summary>

![shot_038](shots/shot_038.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): NMODELS / PROMPT GUIDANCE
- Text track (text in the picture/middle): f(x,t,cat / CONDITIONEMOCEL
- Text track (text in the picture/top): DDPM / wIga / wIaa
- Text track (text in the picture/top): DDIM
- Motion beats within the shot: 204.07s, 206.33s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - Rendered texture: 33% flat colour blocks, 95% of pixels use only 52 colours, 38% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#39 03:31.167–03:37.233 · code / template render</summary>

![shot_039](shots/shot_039.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): axprompt-f2t / f(z,t,prompt) / afxtprompt-fxt
- Text track (text in the picture/bottom): f(x,t) / fx,t
- Text track (text in the picture/middle): Jong shadow on the sand*
- Text track (text in the picture/middle): Stable / Diffusion
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - Rendered texture: 45% flat colour blocks, 95% of pixels use only 33 colours, 48% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#40 03:37.233–03:38.033 · live action; brings in real material (live footage)</summary>

![shot_040](shots/shot_040.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); medium-soft
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 63% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - 96% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#41 03:38.033–03:42.600 · live action + code / editor overlays (subtitles, title); brings in real material (live footage)</summary>

![shot_041](shots/shot_041.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.0 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/middle): Xi20010536v1 [csLG]23 Jan200 / urXiv:2001.0836[v1[csLG]23Jan2020 / urXiv:2001.0836[v1[csLG]23 Jan 2020
- Text track (subtitle/middle): yuu / - / Maw / Cold
- Text track (subtitle/middle): XC205.141654 / Xiv:2005.14165x
- Text track (subtitle/middle): Mad / hipln En / Praldla Etarind / Pralvdla Etarind
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 58% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 22% flat colour blocks, 95% of pixels use only 42 colours, 34% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#42 03:42.600–03:43.233 · live action + code / editor overlays (text labels, subtitles, title, static graphics); brings in real material (live footage)</summary>

![shot_042](shots/shot_042.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): 46
- Text track (subtitle/middle): 0099801 / -
- Text track (title/top): Scaling Laws Sr Neeral Langage Msees
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 57% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#43 03:43.233–03:56.067 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_043](shots/shot_043.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); high key (bright overall, almost no shadows); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): Number of Examples in Conext (K) / Number of Examples in Context (K)
- Text track (subtitle/bottom): Figure 1.2: Larger models make increasin / performance on a simple task requiring t
- Text track (subtitle/bottom): natural language task description (see S / improved ability to learn a task from co / natural language task description (see S / improved ability to learn a task from co
- Text track (text/bottom): of tasks.
- Motion beats within the shot: 224.37s, 234.10s
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 75% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 60% flat colour blocks, 95% of pixels use only 14 colours, 17% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#44 03:56.067–03:56.700 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_044](shots/shot_044.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.0 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): y
- Text track (subtitle/middle): - / AFF
- Text track (text/middle): Abndaet
- Text track (title/top): Scaling Laws fee Neural 1
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 64% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#45 03:56.700–03:57.000 · live action; brings in real material (live footage)</summary>

![shot_045](shots/shot_045.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); soft light (almost no lit / shadow edge)
- Text track (title/top): Leareeg Trexdwabk Vie
- Text track (title/top): OMT' / ared
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 75% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.89, 60 colours, 5% flat blocks
  - 96% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#46 03:57.000–03:57.567 · live action; brings in real material (live footage)</summary>

![shot_046](shots/shot_046.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.0 stops); soft light (almost no lit / shadow edge)
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Photographic texture: noise σ=0.64, 84 colours, 6% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#47 03:57.567–04:08.533 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_047](shots/shot_047.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); high key (bright overall, almost no shadows); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text on objects in the scene (not subtitles): IMAGE, ENCODER, LT, LL
- Text track (subtitle/bottom): sese label CLIP joindy traiss as irrage  / exansples. At ses tine e keamed ot encod / rget daiset's dasses / Figare J. Summary of our approachWhile s
- Text track (subtitle/bottom): classificatios datasets by scoring large / mises. Both works carefally design and i / their dictiorory of leamed sisual n-gram / their sepervsion to 1000 and 18291 ckass
- Text track (subtitle/bottom): ooe with the highest score. Adopting mmo / Nataral larguage is abe lo express, and  / teres and pre-training apoachesVirex Dei / a much wider set of voual concepts rough
- Text track (subtitle/bottom): soe labeClP joiny trains an ige escoder  / some label, CLIP jointly erains an imoge
- Motion beats within the shot: 238.53s
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 66% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 43% flat colour blocks, 95% of pixels use only 40 colours, 35% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#48 04:08.533–04:08.867 · live action + code / editor overlays (subtitles, static graphics); brings in real material (live footage)</summary>

![shot_048](shots/shot_048.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: extreme close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): Figare I. Summary of our apprcech While  / bel.CuP jointly trains an irrage encoder
- Text track (subtitle/bottom): At test time the karned sext encoder syn / et's dasses.
- Text track (subtitle/bottom): classification datasets by scoring targe / mises.Both works carefally desiga. and i / itine the / their so
- Text track (subtitle/middle): TEXT / ENCODER
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Photographic texture: noise σ=0.83, 169 colours, 10% flat blocks
  - 67% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#49 04:08.867–04:09.000 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_049](shots/shot_049.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); high key (bright overall, almost no shadows); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): Nret.S. / extractor and a linear clssifier to peed / gs of a batch of (irrage sext) trainig / ng the nmes or descripors of the
- Text track (text/bottom): AL
- Text track (subtitle/bottom): classification / Hy design. and in tbe process limit. / theitdictioore / pectively
- Text track (text/middle): 1 Creeke daaet ass lgrs letel tg
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 67% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#50 04:09.000–04:09.967 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_050](shots/shot_050.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); high key (bright overall, almost no shadows); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.2 stops); soft light (wide lit-to-shadow ramp)
- Text on objects in the scene (not subtitles): IMAGE, ENCODER, ENCODERH
- Text track (subtitle/bottom): Figue 1. Szrmmary of cur approach. While / e,CLIP jointly trains an image encoder a / Figure I. Surmary of oer apprcech. While / some label,CLP jointly trains an image e
- Text track (subtitle/bottom): At test tinse the keame teut encoder syn / ut's clnses / target datasut's classes.
- Text track (subtitle/bottom): classification datasets by scoring targe / mises. Both woeks carefully design. and  / Jion datasets by scoring target classes  / of learned visual n-prams and predictitg
- Text track (subtitle/middle): TEY / ENC / TIEPKE IM / TEXT
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#51 04:09.967–04:10.367 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_051](shots/shot_051.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): Figare I.Summary / h While saodard irrage models join / some label, CLIP joy trains an irrage en / examples.At test time tbe larned text co
- Text track (text/bottom): target dyaset's classes.
- Text track (subtitle/bottom): cts by scoring target classes based on / mises.Both works carefu / arned vigsal n-zrams and peedicting the / thcir supenisica to 1000 smd
- Text track (text/middle): Ccrazstvegrehann)
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Photographic texture: noise σ=0.39, 154 colours, 11% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#52 04:10.367–04:11.267 · live action + code / editor overlays (text labels, subtitles); brings in real material (live footage)</summary>

![shot_052](shots/shot_052.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (text/bottom): HPEE
- Text track (subtitle/bottom): IMAGE / Figwe I Summary of ours / ENCODER / standard iamage mods,
- Text track (text/middle): ramferabike Viwal M
- Text track (subtitle/middle): IMAC / ENCOD
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Photographic texture: noise σ=3.50, 47 colours, 1% flat blocks
  - Temporal noise 2.35, 8% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#53 04:11.267–04:12.033 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_053](shots/shot_053.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/middle): "A photo of a cat~ / TEXT / ENCODER / "A photo of a cat"
- Text track (subtitle/middle): IMAGE / ENCODER
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Photographic texture: noise σ=3.52, 83 colours, 1% flat blocks
  - Temporal noise 2.23, 9% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#54 04:12.033–04:25.433 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_054](shots/shot_054.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.3 stops); soft light (almost no lit / shadow edge)
- Text on objects in the scene (not subtitles): "A photo of a cat", TEXT, ENCODER, IMAGE, 0.21-0.12
- Text track (text/bottom): 512
- Text track (subtitle/middle): "A photo of a cat" / TEXT / ENCODER / 0.23-0.14 0.75
- Text track (subtitle/middle): IMAGE / ENCODER / 0.21-0.12 / 0.71
- Text track (text/middle): ENCODER
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 78% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=3.05, 100 colours, 4% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#55 04:25.433–04:52.400 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_055](shots/shot_055.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 2.4:1 (1.3 stops); medium-soft
- Text track (subtitle/bottom): 013-010 / 03-010
- Text track (subtitle/bottom): A photo af aman / TEXT / 10.51 / ENCOCER
- Text track (subtitle/middle): IMA / EN / [0.21-0.12 / Aphctoofacar
- Text track (text/middle): 0.71
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 79% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.77, 113 colours, 0% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#56 04:52.400–04:52.733 · live action + code / editor overlays (text labels, subtitles); brings in real material (live footage)</summary>

![shot_056](shots/shot_056.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.8:1 (0.8 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): Aphoto
- Text track (subtitle/middle): "Aphetedfacat" / 0.23-0.140.73
- Text track (text/middle): "Agheteofadog"
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Photographic texture: noise σ=1.29, 122 colours, 0% flat blocks
  - Temporal noise 1.52, 17% of pixels unchanged frame to frame: sensor noise is present, consistent with live action

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#57 04:52.733–04:53.133 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_057](shots/shot_057.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.6:1 (0.7 stops); hard light (sharp shadow edge)
- Text track (text/bottom): -0.54
- Text track (text/middle): "Aphetoofa cet"
- Text track (text/middle): Aphoro efs doy
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Photographic texture: noise σ=0.51, 97 colours, 16% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#58 04:53.133–04:53.700 · live action + code / editor overlays (text labels, subtitles, title); brings in real material (live footage)</summary>

![shot_058](shots/shot_058.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: full shot; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (text/bottom): 0.130.100.56
- Text track (text/middle): 0.510.16
- Text track (subtitle/middle): 0.39 / 0.74
- Text track (title/top): ots of a cot"
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Whole frame moves as one rigid transform (100% inliers, 0.04px residual, no local motion) → pan/zoom on a still image: zoom +6.0%/s, pan 14px/s
  - Rendered texture: 17% flat colour blocks, 95% of pixels use only 43 colours, 40% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#59 04:53.700–04:58.767 · live action + code / editor overlays (subtitles, title); brings in real material (live footage)</summary>

![shot_059](shots/shot_059.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 2.2:1 (1.1 stops); medium-soft
- Text track (subtitle/bottom): A photo of a man / "A photo of aman / 0.210.120.71 / [.810.760.43
- Text track (text/bottom): 4
- Text track (subtitle/middle): [0.52 0.74 0.39] / 0.21-0.1 / 0.21-0.120.71 / 0.810.760.13
- Text track (subtitle/middle): "A photoefacat" / -0.12 / "A photo of a cat" / 0.21-0.120.71
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#60 04:58.767–05:00.467 · live action + code / editor overlays (subtitles, static graphics); brings in real material (live footage)</summary>

![shot_060](shots/shot_060.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 2.3:1 (1.2 stops); medium-soft
- Text track (subtitle/bottom): 0.210.120.71 / [0.810.760.43 / 0.13-0.100.56 / "A photo of a man"
- Text track (subtitle/middle): 0.21-0.120.71 / 10.7613 / [-0.13-0.100.56 / "Aphotocfacat"
- Text track (subtitle/middle): [0.23 -0.14.. 0.75] / [0.23 -0.14  0.75] / [0.23 -0.140.75 / 0.230.140.75
- Text track (subtitle/middle): 0.21-0.120.71 / 0.810.76.0.43 / 0.13-0.10-0.56 / A photo of a dog
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Photographic texture: noise σ=0.72, 111 colours, 7% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#61 05:00.467–05:27.633 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_061](shots/shot_061.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 2.3:1 (1.2 stops); medium-soft
- Text on objects in the scene (not subtitles): [0.23 -0.14... 0.75], [0.23 0.14 0.75], [0.23 -0.140.75], [0.820.740.39, 0.820.740.39, 0.820.74
- Text track (subtitle/bottom): 0.21-0.120.71 / 0.810.76 / 03 / 0.130.10-0.56
- Text track (subtitle/bottom): -0.14-0.11 / .0.54 / 14-0.11-0.54 / 0.14-0.11
- Text track (subtitle/middle): 0.21-0.120.71 / 013 / -0.13-0.100.56 / "A photo efacat"
- Text track (subtitle/middle): [0.23 -0.14... 0.75] / [0.23 0.14 0.75] / [0.23 -0.140.75] / 0.230.14.75
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 88% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.99, 95 colours, 4% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#62 05:27.633–06:23.833 · code / template render</summary>

![shot_062](shots/shot_062.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): Pre-training
- Text track (text in the picture/bottom): A photo ef a man
- Text track (text in the picture/middle): C ontrastive / photo / A photo efa cat / "A photo ef a cat
- Text track (text in the picture/middle): anguage / -
- Motion beats within the shot: 329.53s, 347.53s, 362.57s, 376.80s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 77% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#63 06:23.833–07:34.267 · code / template render</summary>

![shot_063](shots/shot_063.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): helmet / 0.106 / exercising / 0.06
- Text track (text in the picture/bottom): angry / 0.061
- Text track (text in the picture/bottom): exercising / 0.06
- Text track (text in the picture/middle): - Iman / man / peaceful / 0.016
- Motion beats within the shot: 395.77s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 82% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 12% of lit pixels shade gently, 18 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 84% flat colour blocks, 95% of pixels use only 5 colours, 29% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#64 07:34.267–07:54.533 · code / template render</summary>

![shot_064](shots/shot_064.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): TOPMATCHES / TOP MATCHES
- Text track (text in the picture/bottom): cat / 0.278
- Text track (text in the picture/bottom): tiger / 0.240
- Text track (text in the picture/bottom): socks / 0.235
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 70% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (only 13% of lit pixels shade gently, 16 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 81% flat colour blocks, 95% of pixels use only 12 colours, 25% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#65 07:54.533–07:54.700 · live action; brings in real material (live footage)</summary>

![shot_065](shots/shot_065.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Photographic texture: noise σ=2.62, 47 colours, 0% flat blocks

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#66 07:54.700–07:54.833 · live action; brings in real material (live footage)</summary>

![shot_066](shots/shot_066.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.5:1 (0.6 stops); soft light (wide lit-to-shadow ramp)
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Picture is almost entirely still: 100% of adjacent frames are pixel-identical, first-to-last frame difference 0.00
  - Photographic texture: noise σ=1.57, 131 colours, 0% flat blocks

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#67 07:54.833–07:55.100 · live action + code / editor overlays (static graphics); brings in real material (live footage)</summary>

![shot_067](shots/shot_067.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.7:1 (0.8 stops); soft light (wide lit-to-shadow ramp)
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 71% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=2.07, 101 colours, 0% flat blocks
  - 99% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#68 07:55.100–07:55.233 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_068](shots/shot_068.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 2.1:1 (1.1 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): ENC
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 67% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.51, 140 colours, 0% flat blocks
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#69 07:55.233–07:55.633 · live action + code / editor overlays (subtitles, static graphics); brings in real material (live footage)</summary>

![shot_069](shots/shot_069.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.8:1 (0.8 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): IMAGE / ENCODER
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 82% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=2.29, 122 colours, 1% flat blocks
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#70 07:55.633–07:56.300 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_070](shots/shot_070.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.7:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): IMAGE / 0.21-0. / ENCODER
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 67% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=2.30, 88 colours, 1% flat blocks
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#71 07:56.300–08:15.600 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_071](shots/shot_071.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): IMAGE / 0.21-0.12 / ... / 0.71
- Text track (subtitle/middle): a cat" / TEXT / ODNG / "A photo of a cat"
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 77% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=2.14, 105 colours, 2% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#72 08:15.600–08:15.867 · live action; brings in real material (live footage)</summary>

![shot_072](shots/shot_072.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); night / low-light ambient, no dedicated fill; key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); unclear
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Picture is almost entirely still: 100% of adjacent frames are pixel-identical, first-to-last frame difference 0.03
  - Photographic texture: noise σ=0.27, 62 colours, 14% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#73 08:15.867–08:44.133 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_073](shots/shot_073.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; handheld; soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): [cs.LG]19 Jun 2020 / Dernodynemics Our besressls are obained  / bound designed according o a novel coose / models and denoising score maxhing wih L
- Text track (subtitle/bottom): we obain an Inception score of9.46 and a / 256256 LSUNwe obin saple qly similar to  / mertatios is svailable al httpa://gsthub
- Text track (text/bottom): 1 Introduction
- Text track (subtitle/middle): Denoising Diffusion Probabilistic Models / arXiv:2006.11239v1[cs.LG]19 J / 1 Introduction / Deep gonerative models of all kinds huiv
- Motion beats within the shot: 502.70s, 510.97s, 517.53s, 522.10s
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Rendered texture: 28% flat colour blocks, 95% of pixels use only 63 colours, 30% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#74 08:44.133–08:44.867 · live action + code / editor overlays (static graphics); brings in real material (live footage)</summary>

![shot_074](shots/shot_074.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.5:1 (0.6 stops); soft light (wide lit-to-shadow ramp)
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 65% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.64, 116 colours, 2% flat blocks
  - 96% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#75 08:44.867–08:45.933 · live action + code / editor overlays (subtitles, title); brings in real material (live footage)</summary>

![shot_075](shots/shot_075.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.6:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): 1121LG]19m00
- Text track (subtitle/middle): +Ne / +Neise
- Text track (title/top): Dscing EeYalce Pribalebtic Nsdd
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 67% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.71, 114 colours, 1% flat blocks
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#76 08:45.933–08:58.233 · live action + code / editor overlays (text labels, title); brings in real material (live footage)</summary>

![shot_076](shots/shot_076.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.7:1 (0.8 stops); medium-soft
- Text on objects in the scene (not subtitles): +Noise
- Text track (text/middle): Noise
- Text track (text/middle): +Noise
- Text track (title/top): Docing EeTzlce Pnbobbtc NsCeh
- Motion beats within the shot: 528.47s, 534.13s
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 73% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.87, 104 colours, 1% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#77 08:58.233–08:59.433 · live action; brings in real material (live footage)</summary>

![shot_077](shots/shot_077.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text on objects in the scene (not subtitles): +Noise, +Noi
- Text track (subtitle/middle): +Noise / +Noi
- Text track (title/top): Training
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 68% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=2.08, 117 colours, 0% flat blocks
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#78 08:59.433–09:31.533 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_078](shots/shot_078.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text on objects in the scene (not subtitles): +Noise, +Naise
- Text track (text/middle): +Noise
- Text track (subtitle/middle): STEP2 / Image / Generation
- Text track (subtitle/middle): Image / Generation / Training
- Text track (subtitle/middle): +Noise / +Naise
- Motion beats within the shot: 549.57s, 553.67s, 566.07s
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 72% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.84, 132 colours, 1% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#79 09:31.533–09:40.233 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_079](shots/shot_079.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text on objects in the scene (not subtitles): +Noise, 2fe=Tde, ~Unom{3T
- Text track (subtitle/bottom): procodure, Algorithm 2, resembles Langev / dersity.Furthermore, with the parameteri / input to the model, we may choose the pa / Be
- Text track (subtitle/bottom): 21-0 / -6x+1-a. / (12) / which resembies denoising score masching
- Text track (subtitle/bottom): is cqual to (cne term of) he variatiooal / ge Sn  eo  S os r S ago  S  / itference to fit the finite-time margina / x=1n
- Text track (subtitle/bottom): To summarizewe can rain he reverse proes / procedure, Algorithm 2, resembles Langev
- Motion beats within the shot: 573.23s
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 66% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 41% flat colour blocks, 95% of pixels use only 44 colours, 26% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#80 09:40.233–10:12.300 · code / template render</summary>

![shot_080](shots/shot_080.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): input to the model, we may choose the pa / Be
- Text track (text in the picture/bottom): Hoxt= / gxt) / (11) / /a
- Text track (text in the picture/bottom): where  is a function approximator intend / to computex-1=x- / cox / +z, where z ~(0, I). The complete sampli
- Text track (text in the picture/bottom): 1- / procedure, Algorithm 2, resembles Langev / Nata that me ssso x ninst oar ncel outpz / Nata that me asss x ninst oar noe outz ,
- Motion beats within the shot: 582.13s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 90% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (only 4% of lit pixels shade gently, 25 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 67% flat colour blocks, 95% of pixels use only 1 colours, 25% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#81 10:12.300–10:43.800 · code / template render</summary>

![shot_081](shots/shot_081.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/top): Stable / A lone tree standing in the middle ofa / Diffusion / desert, under the harsh light of midday,
- Text track (text in the picture/top): casting a long shadow on the sand / DOrmsthekle / casting a long shadow on the sand* / DOrsthekle
- Motion beats within the shot: 623.37s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 96% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 64% flat colour blocks, 95% of pixels use only 36 colours, 27% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#82 10:43.800–10:47.800 · code / template render</summary>

![shot_082](shots/shot_082.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/middle): Algorithm 1 Training / Algorithm 2 Sampling / Algorithm 2-Sampling
- Text track (text in the picture/middle): 1:repeat / 1:xT~N0,I) / 2x~gx0 / 2:for t=T..1 do
- Text track (text in the picture/middle): 3:t~Uniform{1,...T} / ~N0,I) / 3:z~0,Iift>1,elsez=0 / 4:
- Text track (text in the picture/middle): 4x=x-xt+0z / 5: / Take gradient descent step on / 5:end for
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 84% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (only 3% of lit pixels shade gently, 32 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 71% flat colour blocks, 95% of pixels use only 3 colours, 44% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#83 10:47.800–11:22.700 · code / template render</summary>

![shot_083](shots/shot_083.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): Total Added Noise / Model Output / INCOEL LEARSSTOPREDICTH / given x.Since xis available as
- Text track (text in the picture/bottom): input to the model, we may choose the pa / Bt
- Text track (text in the picture/bottom): gxt= / gxt / (11) / 1-
- Text track (text in the picture/middle): ~N(0,I) / N(0,I) / Clean Image / 3:
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 95% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 57% flat colour blocks, 95% of pixels use only 26 colours, 24% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#84 11:22.700–11:33.800 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_084](shots/shot_084.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); high key (bright overall, almost no shadows); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): input to the model, we may choose the pa / Bt / to compute 1 / x-x
- Text track (subtitle/bottom): 0xt= / Xe / gx / (11)
- Text track (subtitle/bottom): where g is a function approximator inten / is eqeal to (one term of) the variationa / is eqaal to (one term of) the variationa / infaence to it e finite-time marginal of
- Text track (subtitle/bottom): where s is a fenction approximaxe inteod / where <s is a fenction approximaxe inten / =1xandc c / x-
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 83% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 49% flat colour blocks, 95% of pixels use only 31 colours, 31% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#85 11:33.800–11:36.033 · live action + code / editor overlays (subtitles, title); brings in real material (live footage)</summary>

![shot_085](shots/shot_085.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); high key (bright overall, almost no shadows); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text on objects in the scene (not subtitles): nerAxx, A, 1-0
- Text track (subtitle/bottom): 3 Diffusion models and denoising autoenc / Diffuxie modes migh appear o be a resd c / Diffaie modes migyt apper obe a resicxd  / ge r des f fredn is iplie.Oc mt choose t
- Text track (subtitle/bottom): arge sumber ef degrees of fredom in im / tat.Om se vaa / ford process ad emode arhie aGazin  pmz  / process.To guide oer choices we extabh a
- Text track (subtitle/bottom): ojective for diffusion modes (Section 3. / and empirical resul (Scsic 4).Our discex / caeonby te tfE / 31 Ferward proces and y
- Text track (subtitle/middle): See Agpeodis / See Appodix A fer dtasTe ls ce the tems  / gce  icy corexaid forwad pcop  be / stea ccedsceed on xo
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Rendered texture: 34% flat colour blocks, 95% of pixels use only 40 colours, 23% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#86 11:36.033–11:38.067 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_086](shots/shot_086.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom):     p ry   /    Stn p  y   /  SW   c e oda ced / 2Eacgreend
- Text track (subtitle/bottom): pcceee n   y cesd w    g  /  moc pgue cg l  decodg g ab / Dlffeciot eodds  ae ler
- Text track (subtitle/bottom): 2Backgroend / Difa  [ ar m ft / MIL
- Text track (subtitle/bottom): Nyb c  mor po a  efd  Mare cals w kand G / p  /  pwreh  waNatn cen ee / EO
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#87 11:38.067–11:38.267 · live action; brings in real material (live footage)</summary>

![shot_087](shots/shot_087.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.1 stops); soft light (wide lit-to-shadow ramp)
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Whole frame moves as one rigid transform (100% inliers, 0.03px residual, no local motion) → pan/zoom on a still image: zoom -18.9%/s, pan 41px/s
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#88 11:38.267–11:43.167 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_088](shots/shot_088.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): See Step-by-Step Diffusion: An / Elementary Tutorial by Nakiran et.al.
- Text track (text/middle): Psr AMe
- Text track (subtitle/middle): arXiv2006.12391[cs.LG]19 Jun2020 / arXv200611239s.LG]19220 / 61 19
- Text track (title/top): Descising Diffesion Probabdlistic Modes / Derxbing Dffesiss Prebabbtic Moech
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 87% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.49, 68 colours, 10% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#89 11:43.167–11:52.233 · code / template render</summary>

![shot_089](shots/shot_089.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - On a dark ground the lit part is almost all fine dots / thin lines (only 10% of lit pixels shade gently, 24 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 18% flat colour blocks, 95% of pixels use only 21 colours, 12% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#90 11:52.233–12:07.600 · code / template render</summary>

![shot_090](shots/shot_090.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - On a dark ground the lit part is almost all fine dots / thin lines (only 13% of lit pixels shade gently, 23 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 16% flat colour blocks, 95% of pixels use only 29 colours, 11% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#91 12:07.600–12:14.200 · live action + code / editor overlays (static graphics); brings in real material (live footage)</summary>

![shot_091](shots/shot_091.jpg)

**Visible on screen** (check against the frames)
- Picture: Presenter talking head: man in a dark T-shirt in front of bookshelves, warm practical lights, fixed medium shot.
- Camera / lighting: close-up; fixed camera (tripod / mount / on the desk); single side key, very little fill (high contrast); key light frame right (side light); lighting ratio about 3.1:1 (1.6 stops); medium-soft
- [AI assistant review] real skin, hands gesturing naturally, consistent bookshelf background, practical lamp light

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Low-light shot: 18% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.42, 123 colours, 4% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#92 12:14.200–13:05.900 · code / template render</summary>

![shot_092](shots/shot_092.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): x
- Text track (text in the picture/middle): 0 / 1
- Text track (text in the picture/middle): L
- Text track (text in the picture/top): y
- Motion beats within the shot: 738.77s, 744.27s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 75% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 93% flat colour blocks, 95% of pixels use only 1 colours, 72% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#93 13:05.900–13:16.467 · code / template render</summary>

![shot_093](shots/shot_093.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/middle): +Noise
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 96% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 76% flat colour blocks, 95% of pixels use only 14 colours, 28% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#94 13:16.467–14:38.300 · code / template render</summary>

![shot_094](shots/shot_094.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): +Noise
- Text track (text in the picture/middle): +Nois / -No / +Noise
- Text track (text in the picture/middle): Xg9 / X100
- Motion beats within the shot: 831.80s, 838.37s, 859.43s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 73% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 14% of lit pixels shade gently, 31 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 84% flat colour blocks, 95% of pixels use only 1 colours, 28% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#95 14:38.300–15:00.167 · code / template render</summary>

![shot_095](shots/shot_095.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/middle): A / Model learnsto
- Text track (text in the picture/middle): A / move points back / towards the spiral
- Text track (text in the picture/middle): V
- Text track (text in the picture/top): Points move away / from / spiral on average
- Motion beats within the shot: 885.83s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 55% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 17% of lit pixels shade gently, 23 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 18% flat colour blocks, 95% of pixels use only 8 colours, 24% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#96 15:00.167–16:34.100 · code / template render</summary>

![shot_096](shots/shot_096.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): xo / E[x0- X100 / X100
- Text track (text in the picture/bottom): E[x99 - X100|x100 ] / 100
- Text track (text in the picture/bottom): Where  is the sopected xalue, /  psoof Einked in description / STEP
- Text track (text in the picture/middle): 66x / X100
- Motion beats within the shot: 935.13s, 958.60s, 966.40s, 974.60s, 976.03s, 989.37s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 66% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (only 10% of lit pixels shade gently, 24 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 69% flat colour blocks, 95% of pixels use only 1 colours, 12% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#97 16:34.100–17:39.067 · code / template render</summary>

![shot_097](shots/shot_097.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): STEP / 0.96
- Text track (text in the picture/bottom): xO
- Text track (text in the picture/middle): X100
- Text track (text in the picture/middle): f(x100,t
- Motion beats within the shot: 1000.03s, 1032.83s, 1036.10s, 1042.63s, 1049.93s, 1051.23s, 1058.53s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 71% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (only 12% of lit pixels shade gently, 22 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 70% flat colour blocks, 95% of pixels use only 4 colours, 12% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#98 17:39.067–17:45.800 · code / template render</summary>

![shot_098](shots/shot_098.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/top): Stable / A lone tree standing in the middle of a / Diffusion / desert, under the harsh light of midday,
- Text track (text in the picture/top): casting a long shadow on the sand / RANDOM STEPS / SEMOVED / Dormsthekle
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 89% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 56% flat colour blocks, 95% of pixels use only 43 colours, 31% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#99 17:45.800–19:33.733 · code / template render</summary>

![shot_099](shots/shot_099.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Motion beats within the shot: 1123.83s, 1156.73s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 78% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 27% of lit pixels shade gently, 36 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 53% flat colour blocks, 95% of pixels use only 1 colours, 21% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#100 19:33.733–20:25.733 · code / template render</summary>

![shot_100](shots/shot_100.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/middle): Should still be / realisticimages
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 99% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 54% flat colour blocks, 95% of pixels use only 88 colours, 44% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#101 20:25.733–21:35.700 · code / template render</summary>

![shot_101](shots/shot_101.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): t=0.02
- Text track (text in the picture/top): px100|x9g=N0)
- Text track (text in the picture/top): px1099=s2 / X100
- Motion beats within the shot: 1270.37s, 1286.17s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 74% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 16% of lit pixels shade gently, 35 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 85% flat colour blocks, 95% of pixels use only 1 colours, 31% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#102 21:35.700–21:41.600 · live action + code / editor overlays (subtitles, text labels, static graphics); brings in real material (live footage)</summary>

![shot_102](shots/shot_102.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); high key (bright overall, almost no shadows); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text on objects in the scene (not subtitles): 21-0, x+-u, (21), Agorithm I Training, Algorithm 2 Sampling, 1:repeat
- Text track (subtitle/bottom): where  is a function approximator imende / to computex-1- / <sx.t+z.whcrez~N0.I.The coplcte sampling / 2-0
- Text track (subtitle/bottom): procedure, Algorithm 2, resembles Langev / dersity. Furthermore, with the parameter / that optrzaisg  ebjcctve rcscetling denc / isreseso fa the feen magildf axrprg chai
- Text track (subtitle/bottom): 21-0 / x+-u / (21) / which resembles cenoising score matching
- Text track (subtitle/bottom): Is equal to (ooe term oe the variational /  s j archr paratrizaton efX-.so w vey s  / shot Dode des
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Rendered texture: 25% flat colour blocks, 95% of pixels use only 37 colours, 28% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#103 21:41.600–21:42.267 · live action + code / editor overlays (static graphics); brings in real material (live footage)</summary>

![shot_103](shots/shot_103.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 73% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.35, 57 colours, 9% flat blocks
  - 99% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#104 21:42.267–21:42.433 · live action; brings in real material (live footage)</summary>

![shot_104](shots/shot_104.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.0 stops); soft light (almost no lit / shadow edge)
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#105 21:42.433–21:45.367 · live action + code / editor overlays (text labels, title, static sticker); brings in real material (live footage)</summary>

![shot_105](shots/shot_105.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): Xv200611239csLG]19Ju2020
- Text track (text/middle): AM
- Text track (title/top): Deasing Diffnice Probebiistic Madeds / Deeeing Dea Prbablic Mcch
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 98% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#106 21:45.367–21:58.067 · live action + code / editor overlays (static graphics, static sticker); brings in real material (live footage)</summary>

![shot_106](shots/shot_106.jpg)

**Visible on screen** (check against the frames)
- Picture: Presenter talking head: man in a dark T-shirt in front of bookshelves, warm practical lights, fixed medium shot.
- Camera / lighting: close-up; fixed camera (tripod / mount / on the desk); single side key, very little fill (high contrast); key light frame right (side light); lighting ratio about 2.6:1 (1.4 stops); hard light (sharp shadow edge)
- [AI assistant review] real skin, hands gesturing naturally, consistent bookshelf background, practical lamp light

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Low-light shot: 28% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.37, 109 colours, 6% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#107 21:58.067–21:58.600 · live action; brings in real material (live footage)</summary>

![shot_107](shots/shot_107.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); night / low-light ambient, no dedicated fill; key light frame right, three-quarter front; lighting ratio about 1.5:1 (0.6 stops); medium-soft
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Picture is almost entirely still: 100% of adjacent frames are pixel-identical, first-to-last frame difference 0.03
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#108 21:58.600–21:59.033 · live action + code / editor overlays (static graphics); brings in real material (live footage)</summary>

![shot_108](shots/shot_108.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.0 stops); soft light (almost no lit / shadow edge)
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 75% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#109 21:59.033–22:12.600 · live action + code / editor overlays (text labels, subtitles, title, static sticker); brings in real material (live footage)</summary>

![shot_109](shots/shot_109.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; moving camera (gimbal / handheld pan); night / low-light ambient, no dedicated fill; key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): COUULE GOMVEMXALS
- Text track (subtitle/middle): X113LG26N3 / 9 / 122sLG6
- Text track (title/top): DENXSENG DOFRUSKES IMPLIH! / SOE-DEG DOOG / STOOHWSTKC DMSHENTW.EQENTAS / DENOBISG DPYUSION IPUCITNODELS
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#110 22:12.600–22:12.933 · live action + code / editor overlays (text labels, title); brings in real material (live footage)</summary>

![shot_110](shots/shot_110.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.0 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): LPOMHE
- Text track (title/top): SOOREBARD GEATTE MOGELNG THEH / STOCKASEIC DVTERENTLAL EOUATINS
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 89% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.56, 55 colours, 6% flat blocks
  - 97% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#111 22:12.933–22:13.600 · live action + code / editor overlays (static graphics); brings in real material (live footage)</summary>

![shot_111](shots/shot_111.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 73% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.48, 103 colours, 7% flat blocks
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#112 22:13.600–22:14.433 · live action + code / editor overlays (static graphics); brings in real material (live footage)</summary>

![shot_112](shots/shot_112.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 65% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.33, 68 colours, 8% flat blocks
  - 96% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#113 22:14.433–22:14.600 · live action; brings in real material (live footage)</summary>

![shot_113](shots/shot_113.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.2 stops); medium-soft
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Photographic texture: noise σ=0.59, 99 colours, 3% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#114 22:14.600–22:18.200 · live action + code / editor overlays (subtitles, title); brings in real material (live footage)</summary>

![shot_114](shots/shot_114.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): =argminE{xEsxtVgpxx01}. / 0=argminE{XtEx0Extx0[|sxtt-Vxtlogpoxt|x0 / (7)
- Text track (subtitle/bottom): Here  : [0,T]  Ro is a positive weightin / x0~pox and xt~Pxt|x0.With suffcier data  / Here  : [0,T]Ro is a positive weighting  / x0~ pox and x(t~poxt|x0).With sufficient
- Text track (subtitle/bottom): ensures that the optimal solstion to Eq. / x and t. As in SMLD and DDPM, we can typ / ensures that the optimal solution to Eq.
- Text track (subtitle/bottom): Note that Eq. () uses denoising score ma / x and t. As in SMLD and DDPM, we can typ
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#115 22:18.200–22:36.267 · code / template render</summary>

![shot_115](shots/shot_115.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): 0*=argminE{tExExx0|soxtt-Vxtlogpoxtx0]} / -argmin{xtx0Extx0[|soxtt-Vxtogpoxt|x0)|}
- Text track (text in the picture/bottom): Here : [0T] -Ro is a positive weighting  / Here :[0,T] Ro is a positive weighting f / x0~pox and xt~ poxtx0.With sufficient da
- Text track (text in the picture/bottom): ensures that the optimal solution to Eq. / x and t. As in SMLD and DDPM, we can typ / ensures that the optimal solution to Eq.
- Text track (text in the picture/bottom): andAiSMDandDDpMwasantypically choose Ax1
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 96% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (only 17% of lit pixels shade gently, 42 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 29% flat colour blocks, 95% of pixels use only 1 colours, 18% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#116 22:36.267–22:47.933 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_116](shots/shot_116.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); high key (bright overall, almost no shadows); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): 0*=argminE{tExExt)x0|sxtt-Vxtlogpoxt|x0} / Sod~ xd~0 / e xxq ppgs   s
- Text track (subtitle/bottom): Here :[0T]  Ro is a positive weighting f / x and t. As in SMLD and DDPM, we can typ / Note that Eq. (7) uses denoising score m
- Text track (subtitle/bottom): ensures that the optimal solution to Eq. / x and t. As in SMLD and DDPM, we can typ
- Text track (subtitle/middle): infinitesimal negative timestep.Once thc / for all t, we can derive the reverse dif / diffusion grocess running backwards in t / dx=[fxt-gtgpx+gtdw
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 52% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 37% flat colour blocks, 95% of pixels use only 35 colours, 23% axis-aligned edges
  - 99% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#117 22:47.933–22:48.500 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_117](shots/shot_117.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.5:1 (0.6 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): 1888888
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Photographic texture: noise σ=0.42, 87 colours, 5% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#118 22:48.500–23:00.567 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_118](shots/shot_118.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); high key (bright overall, almost no shadows); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): Note that / d / details in Appendix D.3). Using a black- / explicitly trade-off accuracy for effici
- Text track (subtitle/bottom): M / GxtGxtpx
- Text track (subtitle/middle): evolves according to Kolmogorov's forwar / 4.3PROBABILITY FLOW AND EQUIVALENCE TO N / Score-based models enable another numeri
- Text track (subtitle/middle): opx) / 35 / ne / dx
- Motion beats within the shot: 1373.47s, 1376.50s
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Rendered texture: 40% flat colour blocks, 95% of pixels use only 32 colours, 22% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#119 23:00.567–23:52.067 · code / template render</summary>

![shot_119](shots/shot_119.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): DDPM UPDATE RULE (SIMPLIFIED) / NEW UPDATE RULE (DDIM) / NEWUPDATE RULE (DDIM)
- Text track (text in the picture/bottom): ATer /  (1  N(0, )1,  / ATes / (C1,)
- Text track (text in the picture/bottom): DIFFERENTSTEPSIZES
- Text track (text in the picture/middle): dx =[f(x,t)-9(t)2Vx10gpx(x)]dt / dx=[fxt-gtVxlogpx)|dt+gtdw / dx= / [f(x,t) - 29(t)Vx log pe(x)]dt
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 99% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (only 6% of lit pixels shade gently, 30 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 76% flat colour blocks, 95% of pixels use only 3 colours, 23% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#120 23:52.067–24:04.333 · code / template render</summary>

![shot_120](shots/shot_120.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Motion beats within the shot: 1440.13s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 66% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 28% of lit pixels shade gently, 32 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 44% flat colour blocks, 95% of pixels use only 3 colours, 19% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#121 24:04.333–24:06.200 · code / template render</summary>

![shot_121](shots/shot_121.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - On a dark ground the lit part is almost all fine dots / thin lines (only 12% of lit pixels shade gently, 29 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 31% flat colour blocks, 95% of pixels use only 7 colours, 13% axis-aligned edges

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#122 24:06.200–24:56.967 · code / template render</summary>

![shot_122](shots/shot_122.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/top): DDPM / wIaa
- Motion beats within the shot: 1458.13s, 1464.90s, 1480.60s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 58% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#123 24:56.967–25:03.033 · AI-generated video + code / editor overlays (subtitles)</summary>

![shot_123](shots/shot_123.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: medium shot; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (subtitle/middle): Prompte / Prompt
- Text track (subtitle/middle): An astronaut riding / horse on the Moon / An astronaut riding a
- Text track (subtitle/middle): Wan2.1 / Wan2.1-T2V-1480 / Wan2.1-T2V-148
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - 98% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 66% flat colour blocks, 95% of pixels use only 23 colours, 41% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 96% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#124 25:03.033–25:09.433 · live action + code / editor overlays (subtitles, static sticker); brings in real material (live footage)</summary>

![shot_124](shots/shot_124.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.0 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/middle): csdng Eefele Pnbeec Nodd / XOCHETC ELDTKENTAL EQEATIAX / EE / CORELAD CENTLGAE MXELES
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Photographic texture: noise σ=0.46, 69 colours, 5% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#125 25:09.433–25:22.833 · live action + code / editor overlays (static graphics, static sticker); brings in real material (live footage)</summary>

![shot_125](shots/shot_125.jpg)

**Visible on screen** (check against the frames)
- Picture: Presenter talking head: man in a dark T-shirt in front of bookshelves, warm practical lights, fixed medium shot.
- Camera / lighting: close-up; fixed camera (tripod / mount / on the desk); single side key, very little fill (high contrast); key light frame right (side light); lighting ratio about 2.8:1 (1.5 stops); hard light (sharp shadow edge)
- [AI assistant review] real skin, hands gesturing naturally, consistent bookshelf background, practical lamp light

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Low-light shot: 23% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.39, 116 colours, 5% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#126 25:22.833–25:23.267 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_126](shots/shot_126.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/middle): Ecsng Efede Pnbac Nods / TEER
- Text track (text/middle): KIETO
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 75% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.48, 115 colours, 6% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#127 25:23.267–25:23.600 · live action + code / editor overlays (subtitles, text labels, static graphics); brings in real material (live footage)</summary>

![shot_127](shots/shot_127.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/middle): SCOEEUS GNIEATYE MELSODHCE / STOOHHTKC EKPERENTIAL ECEATXNE
- Text track (text/middle): OEMRLKT
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 78% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.71, 101 colours, 3% flat blocks
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#128 25:23.600–25:23.933 · live action + code / editor overlays (text labels, title); brings in real material (live footage)</summary>

![shot_128](shots/shot_128.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): STOCHOOTK EEETENTAL EXEATCA3
- Text track (title/top): Sc Gn 
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 89% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.75, 106 colours, 4% flat blocks
  - 99% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#129 25:23.933–25:24.100 · live action; brings in real material (live footage)</summary>

![shot_129](shots/shot_129.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 2.4:1 (1.3 stops); soft light (wide lit-to-shadow ramp)
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Picture is almost entirely still: 100% of adjacent frames are pixel-identical, first-to-last frame difference 0.02
  - Photographic texture: noise σ=0.48, 104 colours, 3% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#130 25:24.100–25:25.300 · live action + code / editor overlays (title, static graphics); brings in real material (live footage)</summary>

![shot_130](shots/shot_130.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.7:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (title/top): Sc C ME / SHECEGH / COTTUNENTALCORATKNS
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 77% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.67, 87 colours, 1% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#131 25:25.300–25:25.833 · live action + code / editor overlays (text labels, static graphics); brings in real material (live footage)</summary>

![shot_131](shots/shot_131.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.7:1 (0.8 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): OTO
- Text track (text/middle): ENnA
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 64% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.64, 118 colours, 1% flat blocks
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#132 25:25.833–25:26.600 · live action + code / editor overlays (subtitles, title, static graphics); brings in real material (live footage)</summary>

![shot_132](shots/shot_132.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.7:1 (0.8 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): Eee Pntate Vodd / rEste / khdabeie Modth
- Text track (title/top): LO-D CEVEMELNG
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 67% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.67, 127 colours, 1% flat blocks
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#133 25:26.600–25:28.600 · live action + code / editor overlays (subtitles, title, static graphics); brings in real material (live footage)</summary>

![shot_133](shots/shot_133.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.6:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): Aphotaofsor / TECT / ROCE / 4.23 .110.7
- Text track (title/top): HRENT EOEADAX
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 71% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.67, 107 colours, 1% flat blocks
  - 97% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#134 25:28.600–25:39.600 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_134](shots/shot_134.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.0 stops); soft light (almost no lit / shadow edge)
- Text on objects in the scene (not subtitles): "A photo of a cat", TEXT, ENCODER
- Text track (subtitle/middle): Apbaaofaor / TEET / 4.2.110.7 / ENCODER
- Text track (subtitle/middle): IMAGE / 0.21-0.12  0.71 / 0.21-0.12.0.71 / ENCODER
- Text track (subtitle/middle): "A photo of a cat" / TEXT / ENCODER / 0.23-0.140.75
- Text track (text/middle): IMAGE
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 60% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.81, 87 colours, 1% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#135 25:39.600–25:41.433 · live action + code / editor overlays (subtitles, title); brings in real material (live footage)</summary>

![shot_135](shots/shot_135.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text on objects in the scene (not subtitles): IMAGE, ENCODER, 0.21-0.12.0.71, "A photo of a cat", TEXT, 0.23-0.14 .0.75
- Text track (subtitle/middle): IMAGE / ENCODER / 0.21-0.12.0.71 / 0.21-0.12
- Text track (subtitle/middle): "A photo of a cat" / TEXT / 0.23-0.14 .0.75 / ENCODER
- Text track (subtitle/middle): TEXT / 0.23-0.14 0.75 / 0.23-0.140.75
- Text track (title/top): IMAGE
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 54% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.75, 87 colours, 1% flat blocks

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#136 25:41.433–25:41.767 · live action + code / editor overlays (subtitles, title, static graphics); brings in real material (live footage)</summary>

![shot_136](shots/shot_136.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/middle): ENCODER / 0.21-0.12 . / 0.71
- Text track (subtitle/middle): "Ap! / IEHE / 0.75 / ERCODER
- Text track (title/top): IMAGE
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 89% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.27, 137 colours, 1% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#137 25:41.767–25:42.100 · live action + code / editor overlays (subtitles, title); brings in real material (live footage)</summary>

![shot_137](shots/shot_137.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.9:1 (1.0 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): 0.75 / 0.23-0.14
- Text track (subtitle/bottom): "A pho+ / TEVT
- Text track (subtitle/middle): ENCODER / 0.21-0.12 . / 0.71
- Text track (subtitle/middle): DIFFUSION / MODEL
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 89% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.59, 125 colours, 1% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#138 25:42.100–25:42.500 · live action + code / editor overlays (subtitles, title); brings in real material (live footage)</summary>

![shot_138](shots/shot_138.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.8:1 (0.8 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): "A photo of a cat" / TEXT / ENCODER
- Text track (subtitle/middle): ENCODER / 0.21-0.12 . / 0.71
- Text track (subtitle/middle): DIFFUSION / MODEL
- Text track (title/top): IMAGE
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 64% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.56, 106 colours, 1% flat blocks
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#139 25:42.500–25:42.667 · live action + code / editor overlays (subtitles, title); brings in real material (live footage)</summary>

![shot_139](shots/shot_139.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.6:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): photo of a cat" / TEA / 0.75 / EOOOO
- Text track (subtitle/middle): ENCO / 0.21-0.12 . / 0.71
- Text track (title/top): IMAGE
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 75% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.05, 175 colours, 0% flat blocks
  - 97% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#140 25:42.667–25:42.833 · live action + code / editor overlays (subtitles, title); brings in real material (live footage)</summary>

![shot_140](shots/shot_140.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: extreme close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): to of a cat" / TEXT / ENCODER
- Text track (subtitle/middle): ENCODER / 0.21-0.12  / 0.71
- Text track (title/top): IMAGE
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Picture is almost entirely still: 100% of adjacent frames are pixel-identical, first-to-last frame difference 0.01
  - Photographic texture: noise σ=1.17, 171 colours, 1% flat blocks

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#141 25:42.833–25:50.333 · live action + code / editor overlays (subtitles, title); brings in real material (live footage)</summary>

![shot_141](shots/shot_141.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.5:1 (0.6 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): TEKY / ENC / 0.23 -0.14 0.75 / A photo of a cat"
- Text track (subtitle/middle): ENCODER / 0.21-0.12 . / 0.71 / 0.21-0.12 
- Text track (subtitle/middle): DIFFUSION / MODEL
- Text track (title/top): IMAGE
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 96% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.72, 107 colours, 1% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#142 25:50.333–25:50.667 · live action + code / editor overlays (subtitles, title); brings in real material (live footage)</summary>

![shot_142](shots/shot_142.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.8:1 (0.9 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): A photo of a cat / TEXT / 0.23 -0.1 / ENCODER
- Text track (subtitle/middle): ENCODER / 0.21-0.12.0.71
- Text track (subtitle/middle): DIFFUSION / MODEL
- Text track (title/top): IMAGE
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 89% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.39, 159 colours, 1% flat blocks
  - 99% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#143 25:50.667–26:11.300 · live action + code / editor overlays (subtitles, title); brings in real material (live footage)</summary>

![shot_143](shots/shot_143.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): otoof a cat" / TEXT / ENCODER / "A photo of a cat"
- Text track (subtitle/bottom): A photo of acat / ENCOOER / TEXT
- Text track (subtitle/middle): ENCODER / 0.21-0.12 . / 0.71 / 0.21-0.12 .0.71
- Text track (subtitle/middle): DOISSSSIO / MODEL / DIFFUSION / NOISNSSO
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 93% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.78, 107 colours, 1% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#144 26:11.300–26:11.467 · live action; brings in real material (live footage)</summary>

![shot_144](shots/shot_144.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); soft light (almost no lit / shadow edge)
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 75% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.35, 65 colours, 12% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#145 26:11.467–26:22.633 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_145](shots/shot_145.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); high key (bright overall, almost no shadows); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): interpolations of thcir image cmbeddings / CLIP latent space is the ability to sema
- Text track (subtitle/bottom): cocoded text vector (Figure 5), whereas  / "Equal contributice
- Text track (subtitle/middle): emerged as a successful representation l / desirable properties: they are robust to / Image Gencration with CLIP Latents
- Text track (subtitle/middle): and have been fine-tuned to achieve stat / tasks [45]. Concurrently, diffusion mode / tasks [45]. Concurrently. diffusion mode / Arn Ranedy
- Motion beats within the shot: 1580.50s
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 70% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 37% flat colour blocks, 95% of pixels use only 30 colours, 17% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#146 26:22.633–26:28.967 · live action; brings in real material (live footage)</summary>

![shot_146](shots/shot_146.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium shot; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.3 stops); soft light (wide lit-to-shadow ramp)
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 54% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=0.81, 253 colours, 5% flat blocks
  - 99% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#147 26:28.967–26:35.533 · live action + code / editor overlays (subtitles, static graphics); brings in real material (live footage)</summary>

![shot_147](shots/shot_147.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); high key (bright overall, almost no shadows); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): ol kr eig whh krofe g ee roogneregded by / modh gst pouk CUl g ced p  copWe ce  / Te atcain a fall generaive raodel af ica / Figure 2: A high-leel overviw efsCLP.Abo
- Text track (subtitle/bottom):  wDL g  r / cy  G b  gr ey n  geiW ae clg mod fee /   p in t e   cp pe w / so prodace an image embedding. and ten t
- Text track (subtitle/bottom): prion,wte beg w coowe ec we nw  a f s co / CzeP, sece il geeraas ixagss by ieretag  / back and dikge manal examinaton.Forthccn / ool for etering whih featres of te imge 
- Text track (subtitle/bottom): 2Method / ur inig da co ef gain (z.s of agc z / T / To obuin s fell geserative model of imag
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 86% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 38% flat colour blocks, 95% of pixels use only 63 colours, 30% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#148 26:35.533–26:54.867 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_148](shots/shot_148.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); soft light (almost no lit / shadow edge)
- Text on objects in the scene (not subtitles): 0.21-0.120.71, ENCODER, 0.23-0.140.75, DIFFUSION, MODEL
- Text track (subtitle/bottom): "A photo of a cat" / TEXT / ENCODER
- Text track (subtitle/middle): 0.21-0.120.71 / ENCODER / 0.23-0.140.75 / ENCO
- Text track (subtitle/middle): DIFFUSION / MODEL
- Text track (subtitle/middle): 0.230.140.75 / DIFFUSION / MODEL
- Motion beats within the shot: 1600.80s
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 85% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=2.56, 111 colours, 2% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#149 26:54.867–26:55.667 · live action + code / editor overlays (text labels, subtitles, title); brings in real material (live footage)</summary>

![shot_149](shots/shot_149.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): ENCODER
- Text track (subtitle/middle): DIFFUSION / MODEL
- Text track (text/middle): "A photo of a dog"
- Text track (title/top): TEXT
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 68% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=2.65, 79 colours, 2% flat blocks
  - 96% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#150 26:55.667–27:00.533 · live action + code / editor overlays (subtitles, title, static graphics); brings in real material (live footage)</summary>

![shot_150](shots/shot_150.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/middle): ENCODER / -0.14-0.11.-0.54 / -0.14-0.11 .-0.54
- Text track (subtitle/middle): "A photo of a dog" / "A photo of a dog / "A photo of a man~
- Text track (subtitle/middle): DIFFUSION / MODEL
- Text track (title/top): -0.11 ..-0.54 / TEXT
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 90% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=2.74, 109 colours, 3% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#151 27:00.533–27:01.200 · live action + code / editor overlays (subtitles, static graphics); brings in real material (live footage)</summary>

![shot_151](shots/shot_151.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/middle): TEXT / ENCODER
- Text track (subtitle/middle): DIFFUSION / MODEL
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 73% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=2.72, 80 colours, 2% flat blocks
  - 97% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#152 27:01.200–27:01.600 · live action + code / editor overlays (text labels, subtitles, title, static graphics); brings in real material (live footage)</summary>

![shot_152](shots/shot_152.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); medium-soft
- Text track (text/middle): "A photo ot
- Text track (subtitle/middle): DIFFUSION / MODEL
- Text track (title/top): 0.820.74
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 64% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=2.41, 130 colours, 2% flat blocks
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#153 27:01.600–27:07.933 · live action + code / editor overlays (text labels, subtitles, title, static graphics); brings in real material (live footage)</summary>

![shot_153](shots/shot_153.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 2.5:1 (1.3 stops); medium-soft
- Text track (text/middle): ENCODER
- Text track (text/middle): "A photo of a man"
- Text track (subtitle/middle): DIFFUSION / MODEL
- Text track (title/top): 0.82 0.74 .. 0.39 / TEXT / 0.82 0.74 . 0.39 / 0.82 0.74  0.39
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 96% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=2.69, 118 colours, 3% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#154 27:07.933–27:14.733 · code / template render</summary>

![shot_154](shots/shot_154.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): xo / xO
- Text track (text in the picture/middle): X100
- Text track (text in the picture/middle): f(x100) / f(x100,t)
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - Picture is almost entirely still: 100% of adjacent frames are pixel-identical, first-to-last frame difference 0.16
  - On a dark ground the lit part is almost all fine dots / thin lines (only 7% of lit pixels shade gently, 20 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 81% flat colour blocks, 95% of pixels use only 1 colours, 10% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#155 27:14.733–27:23.633 · code / template render</summary>

![shot_155](shots/shot_155.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): 0.98 / 0.56 / 0.13 / 0.00
- Motion beats within the shot: 1638.33s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 15% of lit pixels shade gently, 25 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 39% flat colour blocks, 95% of pixels use only 4 colours, 13% axis-aligned edges
  - Nearly colourless frame (saturation 0.02) with only 4 colours: a flat UI / document picture, not a shaded 3D render

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#156 27:23.633–27:24.500 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_156](shots/shot_156.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 2.4:1 (1.3 stops); medium-soft
- Text track (subtitle/middle): 0.82 0.74 . 0.39 / TEXT / ENCODER / 0.820.74 .0.39
- Text track (subtitle/middle): DIFFUSION / MODEL
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 76% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.90, 137 colours, 1% flat blocks
  - 98% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#157 27:24.500–27:24.900 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_157](shots/shot_157.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 2.4:1 (1.2 stops); medium-soft
- Text track (subtitle/bottom): DIFFUSION MODEL / IERANSFORNER
- Text track (subtitle/middle): 0.82 0.74 0.39 / TEXT / ENCODER / "A photo of a man
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 82% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.88, 140 colours, 5% flat blocks
  - 99% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#158 27:24.900–27:25.433 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_158](shots/shot_158.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); single side key, very little fill (high contrast); key light frame left (side light); lighting ratio about 2.6:1 (1.4 stops); medium-soft
- Text track (subtitle/bottom): DIFFUSION MODEL / TRANCFORMOA
- Text track (subtitle/middle): 0.820.740.39 / TEXT / ENCODER / "A photo of a man"
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 73% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.81, 135 colours, 6% flat blocks
  - 99% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#159 27:25.433–27:31.067 · live action + code / editor overlays (subtitles, styled text); brings in real material (live footage)</summary>

![shot_159](shots/shot_159.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 2.5:1 (1.3 stops); medium-soft
- Text on objects in the scene (not subtitles): 0.82 0.74 .. 0.39, TEXT, ENCODER
- Text track (subtitle/bottom): DIFFUSION MODEL / (TRANSFORMER) / CTRANSFORMERI
- Text track (subtitle/middle): 0.82 0.74 .. 0.39 / TEXT / ENCODER / "A photo of ar
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 87% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.92, 105 colours, 5% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#160 27:31.067–27:31.700 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_160](shots/shot_160.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 2.5:1 (1.3 stops); medium-soft
- Text track (subtitle/bottom): DIFFUSION MODEL / (TRANCFORVER)
- Text track (subtitle/middle): [20 280 / "A ph
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Photographic texture: noise σ=1.30, 168 colours, 1% flat blocks

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#161 27:31.700–27:32.533 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_161](shots/shot_161.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 2.5:1 (1.3 stops); medium-soft
- Text track (subtitle/bottom): OOOWNOIS / NSFORME / DIFFUSION MODEL / (TRANSFORNEK
- Text track (subtitle/middle): TEXT / ENCODER / "A ph / ph
- Text track (text/middle): 0.39
- Text track (title/top): 0.39 / 0.74 / 0.740.39
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 55% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.99, 139 colours, 3% flat blocks

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#162 27:32.533–27:33.433 · live action + code / editor overlays (subtitles, title); brings in real material (live footage)</summary>

![shot_162](shots/shot_162.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 2.5:1 (1.3 stops); medium-soft
- Text track (subtitle/bottom): DIFFUSION MODEL / ETRANSFORNERS
- Text track (subtitle/middle): 0.5274 / ... / 0.39 / 0.82074
- Text track (title/top): TEXT / ENCOr / oto of aman
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Photographic texture: noise σ=1.58, 146 colours, 3% flat blocks

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#163 27:33.433–27:36.667 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_163](shots/shot_163.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 2.5:1 (1.3 stops); medium-soft
- Text on objects in the scene (not subtitles): (.39, N20.740.30, 0.820.
- Text track (subtitle/bottom): DIFFUSION MODEL / (TRANOFORWER) / (TRANSFORMER)
- Text track (subtitle/middle): (.39 / N20.740.30 / 0.820. / 0.520.74
- Text track (text/middle): 0.820.74 0.3
- Text track (title/top): TEXT / ENCODER / A photo of a man / "A photo of a man"
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 84% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.88, 109 colours, 4% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#164 27:36.667–27:36.800 · live action + code / editor overlays (text labels, subtitles, title); brings in real material (live footage)</summary>

![shot_164](shots/shot_164.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); single side key, very little fill (high contrast); key light frame left (side light); lighting ratio about 2.7:1 (1.4 stops); medium-soft
- Text track (text/bottom): DIFF
- Text track (subtitle/middle): 139 / 0.820.74 / 0.39
- Text track (text/middle): 0.820.74 0.39
- Text track (title/top): TEXT / "A photo of a man" / CODER
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Picture is almost entirely still: 100% of adjacent frames are pixel-identical, first-to-last frame difference 0.02
  - Photographic texture: noise σ=1.10, 161 colours, 1% flat blocks

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#165 27:36.800–27:53.800 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_165](shots/shot_165.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead desk, printed cards (cat photo, encoder trapezoids, caption strips, vector strips) placed by hand in quick jump-cut steps, like stop-motion assembly of a diagram.
- Camera / lighting: medium close-up; fixed camera (tripod / mount / on the desk); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 2.5:1 (1.3 stops); medium-soft
- Text on objects in the scene (not subtitles): TEXT, ENCODER, "A photo of a man"
- Text track (subtitle/bottom): DIFFUSION MODEL / (TRANSFORMER) / ETRANSFOFMER / ITRAGFOFMLRO
- Text track (subtitle/middle): 0.820.74 / 0.820.740.39 / 0.520.740.39 / 0.820.74 0.39
- Text track (subtitle/middle): 0.820.740.39 / 0.82074.0.39
- Text track (text/middle): ENCODER
- Motion beats within the shot: 1660.77s
- [AI assistant review] real hands and paper, very short shots that jump between card positions, build a diagram piece by piece

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - 62% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Photographic texture: noise σ=1.91, 108 colours, 4% flat blocks
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#166 27:53.800–28:16.233 · code / template render</summary>

![shot_166](shots/shot_166.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/top): Stable / A Jone tree standing in the middle of a  / Diffusion / under the harsh light of midday, casting
- Text track (text in the picture/top): ONLY
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 95% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 42% flat colour blocks, 95% of pixels use only 47 colours, 21% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#167 28:16.233–30:41.267 · code / template render</summary>

![shot_167](shots/shot_167.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): t=0.60
- Text track (text in the picture/middle): f(xt,cat)
- Text track (text in the picture/middle): BOOWNORNOS
- Motion beats within the shot: 1722.53s, 1741.50s, 1743.03s, 1784.03s, 1830.80s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 81% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (only 13% of lit pixels shade gently, 23 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 86% flat colour blocks, 95% of pixels use only 1 colours, 27% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#168 30:41.267–32:16.933 · code / template render</summary>

![shot_168](shots/shot_168.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): t=0.61
- Text track (text in the picture/middle): f(x,t,cat)
- Text track (text in the picture/middle): CONDITIONAL MOCEL
- Text track (text in the picture/middle): f(x,t, cat) / f(x, t, cat)
- Motion beats within the shot: 1857.57s, 1862.43s, 1865.40s, 1902.07s, 1908.13s, 1920.33s, 1934.83s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 68% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (only 12% of lit pixels shade gently, 27 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 39% flat colour blocks, 95% of pixels use only 7 colours, 14% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#169 32:16.933–32:38.267 · code / template render</summary>

![shot_169](shots/shot_169.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Motion beats within the shot: 1937.77s, 1949.90s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 71% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - On a dark ground the lit part is almost all fine dots / thin lines (only 9% of lit pixels shade gently, 20 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 21% flat colour blocks, 95% of pixels use only 11 colours, 11% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#170 32:38.267–32:59.667 · code / template render</summary>

![shot_170](shots/shot_170.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Motion beats within the shot: 1959.77s, 1964.53s, 1966.20s
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - On a dark ground the lit part is almost all fine dots / thin lines (only 11% of lit pixels shade gently, 26 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 20% flat colour blocks, 95% of pixels use only 14 colours, 10% axis-aligned edges

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#171 32:59.667–33:07.900 · code / template render</summary>

![shot_171](shots/shot_171.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/top): A lone tree standing in the / Stable / middle of a desert, under the / Diffusion
- Text track (text in the picture/top): Diffusion / harsh light of midday, casting a / CONDITIONING / Iong shadow on the sand
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 97% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 42% flat colour blocks, 95% of pixels use only 49 colours, 22% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#172 33:07.900–33:25.800 · code / template render</summary>

![shot_172](shots/shot_172.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): afx,t,prompt-fx,t / fx,t,prompt / afx,tprompt-fx,t
- Text track (text in the picture/bottom): f(x,t)
- Text track (text in the picture/middle): Diffusion
- Text track (text in the picture/middle): Stable / Diffusion
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 76% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 45% flat colour blocks, 95% of pixels use only 21 colours, 21% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#173 33:25.800–33:36.967 · code / template render</summary>

![shot_173](shots/shot_173.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): afx,tprompt-fx,t / fx,t,prompt / afxtprompt-fxt / afx,tprompt-jx,t
- Text track (text in the picture/bottom): f(x,t)
- Text track (text in the picture/middle): Stable / Diffusion
- Text track (text in the picture/middle): Q=1.00 / GUIDANCE SCALE / Q=4.75 / Q=8.50
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 87% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 48% flat colour blocks, 95% of pixels use only 22 colours, 30% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#174 33:36.967–34:13.067 · AI-generated video + code / editor overlays (subtitles, title)</summary>

![shot_174](shots/shot_174.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: medium shot; right of centre; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (subtitle/bottom): af(x,t,promf) / fx.lneg prompe / fr.t,neg prompe / afx,t,promf
- Text track (subtitle/bottom): f(x,tprompt / ugly.incompleteetra nges.poory drywn han / disgured, misshapes limbs,fused fingers, / legs, manry people in the background, wa
- Text track (subtitle/bottom): f(xt,neg prompt) / (xt,neg prompt) / J(x,t,neg prompt) / (x,t,neg prompt)
- Text track (subtitle/middle): Wan2.1 / Wan2.1-T2V-148
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - 100% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 55% flat colour blocks, 95% of pixels use only 34 colours, 27% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#175 34:13.067–34:26.433 · AI-generated video + code / editor overlays (subtitles, title)</summary>

![shot_175](shots/shot_175.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: medium close-up; right of centre; camera pull-out; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (subtitle/bottom): afx,t,prom / Bright tonsoverexposed, static, burred d / fx.t.neg promp / images, static, o'verall gray, worst qua
- Text track (subtitle/bottom): f(x,tprompt / ugly.ncompleteextra nges.poory drywn han / disigured, misshapes limbs,fused fingers / legs, manry people in the background, wa
- Text track (subtitle/bottom): (x,t,neg prompt) / PAS59RE / . / RAS59RE
- Text track (subtitle/middle): Wan2.1 / Wan2.1-T2V-148
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 24% of lit pixels shade gently, 15 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 48% flat colour blocks, 95% of pixels use only 16 colours, 26% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#176 34:26.433–34:33.667 · live action + code / editor overlays (text labels, title); brings in real material (live footage)</summary>

![shot_176](shots/shot_176.jpg)

**Visible on screen** (check against the frames)
- Picture: Overhead camera on a wooden desk: printed research papers, printed image/label cards and diagram tiles slid in and arranged by real hands, highlighter marks on paper.
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); night / low-light ambient, no dedicated fill; key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): 61
- Text track (text/middle): Pesbing eoePnbec Hod
- Text track (text/middle): OR
- Text track (title/top): Derxbirg Defuniss Probebebtic Modes
- [AI assistant review] real hands with skin detail, paper shadows and curl, consistent wood grain and warm light, papers are real printouts of the DDPM/CLIP papers

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#177 34:33.667–34:38.267 · AI-generated video + code / editor overlays (subtitles)</summary>

![shot_177](shots/shot_177.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: medium shot; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (subtitle/middle): Prompt / Prompte
- Text track (subtitle/middle): An astronaut riding / horse on the Moon / An astronaut riding a
- Text track (subtitle/middle): Wan2.1 / Wan2.1-T2V-148 / Wan2.1-T2V-1480
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - 99% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 66% flat colour blocks, 95% of pixels use only 22 colours, 41% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 96% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#178 34:38.267–34:58.900 · code / template render</summary>

![shot_178](shots/shot_178.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/middle): CLIP / DIFFUSION MODELS / PROMPT GUIDANCE
- Text track (text in the picture/middle): 8.3.
- Text track (text in the picture/middle): cat" / TEXT / ENCODER / 0.
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 72% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 68% flat colour blocks, 95% of pixels use only 29 colours, 40% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#179 34:58.900–35:05.067 · code / template render</summary>

![shot_179](shots/shot_179.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text on objects in the scene (not subtitles): f(x,t,cat)-f(x,t)
- Text track (text in the picture/middle): f(x,t,cat)
- Text track (text in the picture/middle): f (x, t, cat) / f(x,t,cat)- f(x,t) / f(x,t, cat) / f(x,t,cat)-f(x,t)
- Text track (text in the picture/middle): f(x,t)
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 63% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 90% flat colour blocks, 95% of pixels use only 1 colours, 15% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#180 35:05.067–35:10.367 · code / template render</summary>

![shot_180](shots/shot_180.jpg)

**Visible on screen** (check against the frames)
- Picture: Manim-style code animation on black: 2D axes, spiral point clouds (yellow/magenta/cyan dots), vector fields of small arrows, random-walk paths, equations f(x,t) and labelled flow diagrams; elements draw on and morph smoothly.
- Text track (text in the picture/bottom): afx,t,prompt-fx,t / fx,t,prompt
- Text track (text in the picture/bottom): f(x,t)
- Text track (text in the picture/middle): Stable / Diffusion
- Text track (text in the picture/middle): Q=1.00 / GUIDANCE SCALE / Q=4.50 / Q=7.75
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - 82% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 48% flat colour blocks, 95% of pixels use only 21 colours, 30% axis-aligned edges
  - 100% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#181 35:10.367–35:14.167 · AI-generated video + code / editor overlays (text labels, subtitles)</summary>

![shot_181](shots/shot_181.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: medium shot; left of centre; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); warm tone
- Text track (text/bottom): Midjourney V7
- Text track (subtitle/middle): Prompt / Twa felted human farsers in a sunlit arc / Twa felted human farsers in a sunlit arc / Prompte
- Text track (subtitle/middle): ssft felt wrocadcs from a basdcrafted wo / stads ce  Lodder, te other holds  woolen / Fare colee aolette. wlth seeltght fsteri / Fars coler aolette. wlth seeltgt fslteri
- Text track (subtitle/middle): eses. Exary detas sin, bair, frust, and  / basdorafted worle. / resdered is soft, tecturec wosl, evzksog / eses. Exary detas sin, bair, frust, and 
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - Photographic texture: noise σ=1.00, 158 colours, 21% flat blocks
  - Duplicate frames follow a 24→30 pattern (20%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout), the source is 24/25fps (the frame rate of films and TV; AI video often uses it too). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - The picture sits inside black bars (box x0% y19% w100% h59%); picture statistics measured inside the box only

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#182 35:14.167–35:15.633 · AI-generated video + code / editor overlays (subtitles)</summary>

![shot_182](shots/shot_182.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: medium shot; left of centre; key light frame right, three-quarter front; unclear; cool tone
- Text track (subtitle/bottom): Midjourney V7 / MidjourneyV7
- Text track (subtitle/middle): Prompt / Casdid-styls full-boty portrait, captare
- Text track (subtitle/middle): E05 R5.A strikirg man in tastored black  / walks ccefssently faregrd, bestde Ids a  / 35, Thesr socwy.bseas forms cannnd the f
- Text track (subtitle/middle): wyer-realsstic, sltra-HD, wsth a tels, h / edstorial wibe.
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - Rendered texture: 56% flat colour blocks, 95% of pixels use only 11 colours, 47% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - Duplicate frames follow a 24→30 pattern (21%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage
  - Nearly colourless frame (saturation 0.01) with only 11 colours: a flat UI / document picture, not a shaded 3D render

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#183 35:15.633–35:17.600 · AI-generated video + code / editor overlays (text labels, subtitles)</summary>

![shot_183](shots/shot_183.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: medium close-up; left of centre; camera pull-out; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (text/bottom): MidjourneyV7
- Text track (subtitle/middle): Prompte / Dranatic low-angle wide-lees tracking sh / Dranatic low-angle wtde-lees tracking sh
- Text track (subtitle/middle): jast above a fiele of tall wsldflorers.  / Faregrourd. a reel chtld with tousled ha / 3sgt hedse. crge sorts. a sffed sekers)  / jast abcve a fiele af tall wsldflorers. 
- Text track (subtitle/middle): stretchee wide as sf flyirg, hoverirg ln / ssaring feraard, back turred to the case / earth,  sharp shadow racirg beneath hsm. / epers inte a golcee-green meason. cged b
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - Photographic texture: noise σ=1.60, 220 colours, 9% flat blocks
  - Duplicate frames follow a 24→30 pattern (19%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout), the source is 24/25fps (the frame rate of films and TV; AI video often uses it too). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - The picture sits inside black bars (box x0% y19% w100% h59%); picture statistics measured inside the box only

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#184 35:17.600–35:19.567 · AI-generated video + code / editor overlays (text labels, subtitles)</summary>

![shot_184](shots/shot_184.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: close-up; right of centre; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): Midjourney V7
- Text track (subtitle/middle): Prompte / Phatograph af a stylish Cascastan wenas, / Phatograph af a stylish Cascastan wonas,
- Text track (subtitle/middle): walktrg town a city street s Sanhdrgton  / shrt is coletely blo designar logo.Cael. / casdid wrtas vibe,saft rataral ligecsog, / shrt is coletely blo designr logo.Cael.
- Text track (subtitle/middle): sf field, ssoxcasisg the shsrt's fit asd / ef field, soxcasisg the shsrt's fit asd 
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - Duplicate frames follow a 24→30 pattern (20%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout), the source is 24/25fps (the frame rate of films and TV; AI video often uses it too). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - The picture sits inside black bars (box x0% y19% w100% h59%); picture statistics measured inside the box only

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#185 35:19.567–35:22.833 · AI-generated video + code / editor overlays (text labels, subtitles)</summary>

![shot_185](shots/shot_185.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: medium close-up; right of centre; key light frame right, three-quarter front; hard light (sharp shadow edge); neutral tone
- Text track (text/bottom): Midjourney V7
- Text track (subtitle/middle): Prompt / Cartoon-style 3D nsght-tine b+droca scwn / Cartoon-style 20 nsght-tine b+droca scwn / Prompte
- Text track (subtitle/middle): Isgt-sksnsed 10-yesr-old bey with mesry  / bair ond bsg expresstve eyes sits ce the / bed in seft pojenes. getly setlirg asd s / 0
- Text track (subtitle/middle): befare tecking his feot ureer a cosy ala / slespirg paapy srsggles bessde him. The  / string lights, s farorite lamg pastel bo / slespirg paapy srsggles bessde him. Tbe 
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - Photographic texture: noise σ=0.69, 139 colours, 17% flat blocks
  - Duplicate frames follow a 24→30 pattern (20%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout), the source is 24/25fps (the frame rate of films and TV; AI video often uses it too). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - The picture sits inside black bars (box x0% y19% w100% h59%); picture statistics measured inside the box only

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#186 35:22.833–35:25.467 · AI-generated video + code / editor overlays (text labels, subtitles)</summary>

![shot_186](shots/shot_186.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: medium shot; left of centre; camera pull-out; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (text/bottom): Midjourney V7
- Text track (subtitle/middle): Prompte / CSssnstic shot at sasrise, a hampback wh / ESssnstic shot at sasrise, a hampback wh / Prompt
- Text track (subtitle/middle): besesth the sand, lsachirg as explssson  / srst. Low asgle ecrass mire-swept csres. / seatterirs. Long shasows stretohirg Crar / besesth the sand, lsachirg as explesson 
- Text track (subtitle/middle): soantain rasge.velanetric casd, olewsog  / ofscale. / Isght. Phetarealistsc, surresl, xith a d
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - The picture sits inside black bars (box x0% y19% w100% h59%); picture statistics measured inside the box only

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#187 35:25.467–35:29.300 · AI-generated video + code / editor overlays (text labels, subtitles)</summary>

![shot_187](shots/shot_187.jpg)

**Visible on screen** (check against the frames)
- Picture: Code-rendered UI card on black: a "Prompt" text box and a "Wan2.1" model button on the left, AI-generated sample video playing in a rounded frame on the right.
- Framing / light: medium shot; left of centre; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (text/bottom): Midjourney V7
- Text track (subtitle/middle): Prompt / Asino in Shsbli sty, a girl staneisg bes / Asino in Ghsbli sty, a cirl staneisg bes / Kstee in Shtsli style, a gir staneisg be
- Text track (subtitle/middle): seastde tratn crcsssg near Fajisses, as  / tratn glides pont, frame splst by metson / 3s Ue eistaxce. sesltgrt flsoxerire aero / seastde tratn crcessng near Fajisses, as
- Text track (subtitle/middle): a gentle wsad lifts Mer hair and ligt Sa / ware xith early evesing glew. Calm csast / wsth lush detatl is tne beceground - tsl / wsth lush detatl is tse beceground - tsl
- [AI assistant review] flat vector prompt panel = code render; clip inside is a generated sample (Wan 2.1 / other models) shown as demo material

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 100%, live action 0%, AI avatar (talking head) 0% (user)
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to AI-generated video: Claude frame-by-frame review: ai_video
  - Photographic texture: noise σ=1.35, 210 colours, 19% flat blocks
  - Film / TV footage hints: the picture sits inside black bars (the usual film-recap layout). They only suggest a clip cut from a film or series; pixels cannot tell it from AI video or self-shot footage, an image reader has to confirm
  - The picture sits inside black bars (box x0% y19% w100% h59%); picture statistics measured inside the box only

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#188 35:29.300–35:37.367 · live action + code / editor overlays (static graphics); brings in real material (live footage)</summary>

![shot_188](shots/shot_188.jpg)

**Visible on screen** (check against the frames)
- Picture: Host outro: man in a blue T-shirt, close-up to webcam against a dark curtain, holds up a book.
- Camera / lighting: extreme close-up; fixed camera (tripod / mount / on the desk); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); soft light (almost no lit / shadow edge)
- Motion beats within the shot: 2131.20s, 2132.63s
- [AI assistant review] webcam-style close-up, natural face and hand motion, real book prop

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Low-light shot: 18% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.36, 84 colours, 2% flat blocks
  - Duplicate frames follow a 25→30? pattern (6%, period 6): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#189 35:37.367–35:39.833 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_189](shots/shot_189.jpg)

**Visible on screen** (check against the frames)
- Picture: Screen capture: source code in a dark editor / YouTube channel page with video thumbnails.
- Text track (text in the picture/middle): W
- Text track (text in the picture/middle): M=E-csin
- Text track (text in the picture/top): Welch Labs
- [AI assistant review] real UI elements, editor text, channel layout

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 100%, live action 0%, AI-generated video 0% (user)
- Material: the user's real material: UI screenshot; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to screen recording / screenshot: Claude frame-by-frame review: screen_capture
  - Picture is almost entirely still: 99% of adjacent frames are pixel-identical, first-to-last frame difference 0.26
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 16% of lit pixels shade gently, 14 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 50% flat colour blocks, 95% of pixels use only 121 colours, 26% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#190 35:39.833–35:46.033 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_190](shots/shot_190.jpg)

**Visible on screen** (check against the frames)
- Picture: Screen capture: source code in a dark editor / YouTube channel page with video thumbnails.
- Text on objects in the scene (not subtitles): 1585, AlexNet
- Text track (text in the picture/bottom): Welch Labs / SAFETY
- Text track (text in the picture/bottom): MATHEMATICS / SCIENCE
- Text track (text in the picture/middle): LOCAL / MINMUM
- Text track (text in the picture/middle): esin / NEURAL / LAWS / SCALING
- [AI assistant review] real UI elements, editor text, channel layout

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 100%, live action 0%, AI-generated video 0% (user)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to screen recording / screenshot: Claude frame-by-frame review: screen_capture
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 15% of lit pixels shade gently, 15 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 41% flat colour blocks, 95% of pixels use only 144 colours, 29% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#191 35:46.033–35:54.500 · live action; brings in real material (live footage)</summary>

![shot_191](shots/shot_191.jpg)

**Visible on screen** (check against the frames)
- Picture: Host outro: man in a blue T-shirt, close-up to webcam against a dark curtain, holds up a book.
- Camera / lighting: extreme close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.3 stops); soft light (wide lit-to-shadow ramp)
- Motion beats within the shot: 2147.53s
- [AI assistant review] webcam-style close-up, natural face and hand motion, real book prop

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Low-light shot: 19% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.35, 90 colours, 2% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#192 35:54.500–35:58.900 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_192](shots/shot_192.jpg)

**Visible on screen** (check against the frames)
- Picture: Screen capture: source code in a dark editor / YouTube channel page with video thumbnails.
- Text track (text in the picture/bottom): M=E-esin / SCALING / NEURAL / LAWS
- Text track (text in the picture/middle): - e sin / NEURAL / LAWS / SCALING
- Text track (text in the picture/middle): MINMUM / LOCAL / MOWNW
- Text track (text in the picture/top): LAW'S / MINMUM / LOCAL
- [AI assistant review] real UI elements, editor text, channel layout

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 100%, live action 0%, AI-generated video 0% (user)
- Material: the user's real material: UI screenshot; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to screen recording / screenshot: Claude frame-by-frame review: screen_capture
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 14% of lit pixels shade gently, 14 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 44% flat colour blocks, 95% of pixels use only 135 colours, 28% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#193 35:58.900–36:39.067 · live action + code / editor overlays (static graphics); brings in real material (live footage)</summary>

![shot_193](shots/shot_193.jpg)

**Visible on screen** (check against the frames)
- Picture: Host outro: man in a blue T-shirt, close-up to webcam against a dark curtain, holds up a book.
- Camera / lighting: extreme close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): 80
- Motion beats within the shot: 2173.47s, 2174.43s, 2177.47s, 2182.37s
- [AI assistant review] webcam-style close-up, natural face and hand motion, real book prop

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Low-light shot: 19% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.37, 84 colours, 2% flat blocks
  - Duplicate frames follow a 25→30? pattern (3%, period 6): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#194 36:39.067–36:43.000 · 3D render + code / editor overlays (title)</summary>

![shot_194](shots/shot_194.jpg)

**Visible on screen** (check against the frames)
- Picture: "Up next" teaser: white lattice/chair-like sculptures on a grey floor, slow camera move.
- Framing / light: medium close-up; centred; camera pull-out; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (title/top): Up next
- [AI assistant review] clean geometry and soft light; could be a 3D render or a photo of real 3D-printed pieces

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to 3D render: Claude frame-by-frame review: cg_3d
  - Rendered texture: 42% flat colour blocks, 95% of pixels use only 24 colours, 29% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#195 36:43.000–36:48.067 · 3D render + code / editor overlays (title)</summary>

![shot_195](shots/shot_195.jpg)

**Visible on screen** (check against the frames)
- Picture: "Up next" teaser: white lattice/chair-like sculptures on a grey floor, slow camera move.
- Framing / light: medium shot; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (title/top): Up next
- [AI assistant review] clean geometry and soft light; could be a 3D render or a photo of real 3D-printed pieces

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to 3D render: Claude frame-by-frame review: cg_3d
  - Rendered texture: 49% flat colour blocks, 95% of pixels use only 12 colours, 68% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#196 36:48.067–36:51.900 · 3D render</summary>

![shot_196](shots/shot_196.jpg)

**Visible on screen** (check against the frames)
- Picture: "Up next" teaser: white lattice/chair-like sculptures on a grey floor, slow camera move.
- Framing / light: medium close-up; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- [AI assistant review] clean geometry and soft light; could be a 3D render or a photo of real 3D-printed pieces

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to 3D render: Claude frame-by-frame review: cg_3d
  - Rendered texture: 31% flat colour blocks, 95% of pixels use only 18 colours, 38% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#197 36:51.900–36:59.900 · live action; brings in real material (live footage)</summary>

![shot_197](shots/shot_197.jpg)

**Visible on screen** (check against the frames)
- Picture: Host outro: man in a blue T-shirt, close-up to webcam against a dark curtain, holds up a book.
- Camera / lighting: extreme close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.4 stops); soft light (wide lit-to-shadow ramp)
- Motion beats within the shot: 2213.30s, 2214.27s
- [AI assistant review] webcam-style close-up, natural face and hand motion, real book prop

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 100%, AI-generated video 0%, AI avatar (talking head) 0% (user)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to live action: Claude frame-by-frame review: live_action
  - Low-light shot: 18% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.34, 87 colours, 3% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#198 36:59.900–37:19.867 · code / template render</summary>

![shot_198](shots/shot_198.jpg)

**Visible on screen** (check against the frames)
- Picture: End credits: patron names in columns on black, scrolling.
- Text track (text in the picture/bottom): Adam Dfinek / Britt Selvitelle / Jonathan Wilson / Filip Rolenec
- Text track (text in the picture/bottom): Alexis Le-quoc / John Camp / Randy C.Will / Jeff Straathof
- Text track (text in the picture/bottom): Lee Redden / Emptymachine / Hitoshi Yamauchi / Dominik Wagner
- Text track (text in the picture/middle): These videos are unsponsored, instead fu
- [AI assistant review] pure black background, flat vector shapes and glowing dots, LaTeX equations, exact geometry, no texture or sensor noise

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Claude frame-by-frame review: code_render
  - On a dark ground the lit part is almost all fine dots / thin lines (with the smooth background taken out, only 1% of lit pixels shade gently, 25 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 66% flat colour blocks, 95% of pixels use only 7 colours, 23% axis-aligned edges
  - Dense fine high-frequency detail on a flat background (small text / UI), looks like a screenshot or document
  - Nearly colourless frame (saturation 0.01) with only 7 colours: a flat UI / document picture, not a shaded 3D render

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

### Metadata clues

- Encoder: `Lavf63.16.100`
- platform: YouTube

### Notes

- Deterministic forensics is reliable on motion, whole-frame pan/zoom, rendered texture and 24→30 fps conversion; telling live action from AI from 3D needs image reading (a VLM or an AI assistant's review), and a look at the frames yourself.
- Platform transcoding usually strips metadata; missing metadata proves nothing.
- The full data is in `breakdown.json`; the package for models starts at `VIDEO.md`.

---

Made with [REA-VIDEO](https://github.com/JuneYaooo/rea-video) · https://github.com/JuneYaooo/rea-video
