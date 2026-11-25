# Reference breakdown: "Day In The Life Of A Software Startup Founder (Realistic)"

Local, private, study only. Do not republish, re-upload or send the video. Copy the techniques, never the content.

## Source and real metadata (yt-dlp `info.json`, pulled 2026-11-19)
- URL: https://www.youtube.com/watch?v=lPXRrxSWwbI
- Creator: Timo Nikolai (12.3K followers at pull time; channel page in the video shows 3.62K subs / 97 videos, shot in 2023)
- Views 160,085 | likes 3,787 | comments 78 | uploaded 2023-11-26 | length 351 s (5:51)
- Format: 1920x1080, 30 fps, landscape (not vertical). Bucket: field-founder.
- Local file: `media/founder-lPXRrxSWwbI.mp4` (git-ignored).
- Transcript: none. YouTube returned HTTP 429 on caption download (3 tries) and Whisper is off, so this breakdown is **frames + audio levels only**. Spoken words are inferred from on-screen text where marked. Re-try captions later if exact VO wording matters.

## Method
- ffmpeg scene detect `select='gt(scene,0.3)'`: 86 cuts = 87 shots. A contact sheet of every shot plus a 1-frame-per-5-s sweep (20-350 s) were Read. The key frames in `../frames/founder-lPXRrxSWwbI/` are 640 px JPEGs.
- 0.3 misses soft cuts and same-framing jump cuts, so true shot count is higher. Treat 87 as a floor.

## Hook, first 3 s (0-3 s)
- Visual: stock-quality cinematic B-roll, a black Lamborghini on a sunlit road. 0-2.6 s empty road, the car enters frame (side-on). 2.6 s cut to front-on chase shot. 5.2 s cut to a drone shot over suburban mansions, then back to the car at 8.1 s.
- Words: one-word-at-a-time captions: "MY" (about 2 s), "TIMO" (about 3 s), "AND WELCOME" (5.2 s), "I'M GOING TO" (8.1 s). Reads as "My name is Timo and welcome ... I'm going to ...". Inference from captions only.
- Read: the title says "Realistic", the first 10 s show fake-luxury stock. The cut to a desk, a laptop and an unmade bed at 10.9 s is the joke and the proof of "realistic". The hook is a promise plus a subversion, not a stat or a question.
- Frames: `f1-0s.jpg`, `f2-3s.jpg`, `f3-6s.jpg`.

## Structure, beat by beat (shot-start timestamps from scene detect)
| Time | Beat | What is on screen |
|---|---|---|
| 0:00-0:10 | Hook / mock luxury | Lambo and drone mansion stock, word captions |
| 0:11-0:23 | Talking-head intro | Him at a desk, mic on boom arm, laptop, window light. One framing, 4 jump cuts (13.3, 14.8, 17.1, 21.0 s). Real office background, not a set. |
| 0:23-0:40 | Wake up | Pillow, curtains opened (back to camera), kitchen, closed MacBook, dock, terminal. Handheld, soft window light. |
| 0:38-0:55 | Product context | Stock flat-lay "SaaS" graphic, his product site ("I'm Jinni, ChatGPT in WhatsApp"), phone screen-record in WhatsApp (pillarboxed, black bars) |
| 0:55-1:15 | Morning routine | Top-down garden shot, cold-water tap, shower, supplements (macro, hand grabs bottles), selfie walk outside with headphones, ice in a glass |
| 1:15-1:50 | Deep work | Co-working desk (wide, locked-off), keyboard close-ups over the shoulder. Long holds (11 s at 77.6 s) |
| 1:50-2:07 | Philosophy card | Black screen, small left-aligned white sentence "The magic you are looking for is in the work you are avoiding." (17.2 s shot, longest in the video) then an iPhone Focus-mode UI |
| 2:07-2:41 | "No phone until 1PM" | Red hand-drawn X over a man asleep on his phone, text "NO PHONE UNTIL 1PM". Then stock montage of phone addiction (blue-lit bed, scrolling, video wall, brain graphic). Then his phone face-down on the desk. |
| 2:41-3:30 | Work block 2 + fuel | Standing desk, cold brew poured (cinematic macro), laptop, bike POV through town |
| 3:30-4:25 | Gym | Wide static gym shots, Apple Watch POV (Ready, Traditional Strength Training), jump cuts between exercises, mirror shot |
| 4:25-4:50 | Lunch / afternoon | Takeaway plates, watch showing 2:09 and "No events today", walk to co-working, whip-pan |
| 4:50-5:25 | Evening | Skyline desk with charts, laptop chat window, mall lounge, restaurant, steak, pool table, metro car |
| 5:25-5:42 | Night close | Supplement bottle, bedside alarm smack, laptop on his newsletter page ("Digital nomad. Building digital products. Join my hustle to 7 figures.") |
| 5:42-5:47 | Channel card | Static screen of the channel page with Subscribe button |
| 5:47-5:51 | End screen | Black, him on a shaped-lit set pointing, "Watch this one next", two red placeholder boxes (video + subscribe). 4.3 s of true silence. |

Frames: `f4-12s.jpg` (talking head), `f5-42s.jpg` (stock SaaS graphic), `f6-112s.jpg` (quote card), `f7-128s.jpg` (no-phone card), `f8-346s.jpg` (end screen).

## Shot count and rhythm
- 87 shots detected, **average 4.03 s, median 3.17 s**, longest 17.2 s (quote card), shortest 0.23 s.
- By section: intro 0-22.6 s, 9 shots, avg 2.5 s (fastest). Middle 22.6-130 s, 28 shots, avg 4.0 s. 130-345 s, 49 shots, avg 4.35 s. 15 shots are under 2 s.
- Pattern: fast cut-and-hold, with 2-3 s inserts around a few 9-17 s holds (77.6, 109.7, 161, 208, 240, 270 s). The holds are when he does real work or a statement lands; B-roll inserts carry the "what I'm doing" narration.
- Locked-off wide shots alternate with handheld close-ups; the same action is often shown twice in a row (wide, then macro).

## Caption style
- **Burned-in word-by-word captions only in the intro** (about 0-13 s). Not used afterwards (verified on 1-frame-per-5-s sweep and on every shot).
- Look: white, ALL CAPS, bold geometric sans, medium size, bottom-centre (about 80 % down), no box, no outline, one word or short phrase per beat, no colour emphasis, hard cut in/out (no pop animation seen at this sampling).
- Later text is not captions but standalone cards: sentence-case white sans on black (quote card), and "NO PHONE UNTIL 1PM" in light caps over footage with a hand-drawn red X.

## Motion graphics
- Almost none, which is the point. Count: a red hand-drawn X, a red subscribe/video box placeholder, the quote card, the Focus-mode UI screen, an end card. Pillarboxed phone screen recording. Apple Watch POV doubles as an on-screen UI element.
- Stock inserts (SaaS flat-lay, glowing brain, video wall, blue-lit bed) are used as visual metaphors for a spoken idea, not as decoration. They look "stock" and the contrast with the real shots is intentional or at least tolerated.
- No transitions beyond hard cuts and one whip-pan (about 4:30).

## Sound
- Measured: mean volume -16.5 dB, peak 0 dB. Audio runs without gaps from 0 to 346.9 s (silencedetect at -40 dB, 0.6 s: only silence is 346.9-351.2 s on the end screen). So a continuous bed or VO sits under every cut; the video never goes quiet by design until the end screen.
- Not verifiable without a listen: whether there is music, which genre, ducking under VO. Treat as unknown.
- The 4.3 s silence on the end screen is a clean outro.

## Framing and camera
- Intro: medium close-up, subject right-of-centre, shallow-ish depth, mic and laptop in frame, eye-level, locked tripod.
- B-roll: iPhone-style handheld. Over-the-shoulder keyboard close-ups, top-down macro (glass, supplements), POV (bike, watch, selfie-walk), locked wide for coworking and gym. Drone and stock for scale.
- Colour: warm natural window light, consistent grade across phone shots; stock inserts are visibly more graded (teal/orange).
- 16:9 only. Vertical re-cut is our job.

## Ending / CTA
- Soft CTA: the newsletter page on his laptop (a passing shot at 5:30-5:40), then a channel card, then "Watch this one next" end screen with Subscribe and video slots. No spoken hard sell is visible in the frames.
- No loop back to the hook. The Lamborghini opening is not paid off visually at the end, only by the day it contrasts with.

## Steal for ZAB (techniques only, mapped to our footage)
1. **Subvert the title promise in shot one.** Open on a glossy, over-promised shot (stock "founder lifestyle"), caption it, then hard-cut at 8-10 s to our real thing (a nervous founder with phone footage and a laptop). For the daily countdown series: "T-minus N days" caption over a glossy shot, cut to the actual messy desk.
2. **Word-by-word intro captions, then stop.** White ALL CAPS bold sans, bottom-centre, one word per beat, ZAB brand font, used only for the first 10-13 s to carry the hook. After that, rely on picture and VO. Saves edit time and keeps the real footage clean. Our vertical cut can move it to the safe zone (about 65-70 % down, above the UI).
3. **Time-of-day / task cards as the structure.** The video is a day clock: wake, routine, deep work, "no phone until 1PM", gym, evening. For the countdown series, make each episode one clock beat per card ("T-minus 11. 07:40. First check of the dashboard"). Use sentence-case white on black or a single red hand-drawn mark.
4. **Hand-drawn red X / circle as the only graphic.** One red hand-drawn mark over real footage (the "NO PHONE UNTIL 1PM" shot) sells a rule in under 2 s. A Motion Designer bot can draw this as an animated SVG stroke in ZAB red. Comedy of nerves: red X over the phone, red circle over the unread-notification badge.
5. **Cut-and-hold rhythm: 2-3 s inserts, with 9-17 s holds on the true moments.** Match this to the phone footage: hold a long take on the real nervous moment (the waiting, the refresh), cut fast around it with over-the-shoulder, POV and macro inserts of the same action, shown wide then close.
6. **Show the same action twice, wide then macro.** Establishing shot, then an extreme close-up (hand on trackpad, thumb over a phone, coffee pour). Gives the editor free cut points and makes phone footage feel produced.
7. **Silence as punctuation.** Keep audio continuous, then drop to 3-4 s of true silence only on the end card. Use this for a "result is pending" beat in a countdown (silence plus a static card).

Gaps to close next: pull the real transcript when captions work (429 now), and listen to the audio once to log the music choice.
