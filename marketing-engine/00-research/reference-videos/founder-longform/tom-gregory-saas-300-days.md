# Tom Gregory, "I tried building SaaS for 300 days"

Study only. Local and private. Media is git-ignored; nothing here is republished. Technique reuse, not content reuse.

## Source and real metadata (yt-dlp info.json)
- URL: https://www.youtube.com/watch?v=DJ4wg4eM1-o
- Platform / form: YouTube, long form
- Creator: Tom Gregory (41.9K subscribers per yt-dlp `channel_follower_count`)
- Uploaded: 2025-02-24 (yt-dlp `upload_date` 20250224)
- Duration: 523 s (8:43). Downloaded 1280x720, 24 fps (23.976 measured)
- Views 448,056, likes 9,366, comments 562 (yt-dlp, pulled 2026-11-20)
- Creator median views 64,000 (7 long uploads, thin sample) so outlier_x = 7
- Creator chapters (real, from yt-dlp): 0:00 My journey into SaaS; 1:04 First product attempt; 2:17 Second product attempt; 3:14 Third product attempt; 4:25 Fourth product attempt; 5:39 Lessons learned in 300 days
- Description: "unfiltered story of the challenges I faced building four SaaS products, how much I made, and what I would do differently"
- Local files: media/DJ4wg4eM1-o.mp4, measure/DJ4wg4eM1-o.cuts.json, gallery/DJ4wg4eM1-o.jpg, gallery/DJ4wg4eM1-o.preview.mp4 (first 60 s)
- Transcript: none. YouTube captions returned HTTP 429 on every attempt and the watch script has no whisper (--no-whisper). This breakdown is built from frames, cut data and chapters only. Words below are quoted only where they are burned into the picture.

## Hook (0 to 5.9 s)
- Words (burned-in captions, read from frames): "I tried building / SaaS for 300 days, / and I think it's / about time / somebody tells you / the truth."
- Visual: locked-off talking head, creator holds a lav mic in one hand and speaks straight to lens. Warm practical lamp left, wood slat wall, one poster. Same room all video.
- Edit: one jump cut at 3.42 s with a low change score (13). It is a same-shot punch-in (the face and mic grow between the first and second pair of frames), not a new angle.
- 5.92 s: hard cut to a flat graph-paper animation: "DAY 1" left, "DAY 300" right, a cut-out figure of the creator sliding along a line between them. This is the promise of time compression, shown in the first 6 seconds.
- 7.26 s: cut to a tight macro of hands on a keyboard (first of the live B-roll).
- Claim plus stakes ("the truth") is in the first sentence. No logo sting, no intro card.

## Structure beat by beat (timestamps from chapters and cuts)
| Time | Beat | What the picture does |
|---|---|---|
| 0:00-0:06 | Cold open: promise + "truth" | Talking head, yellow word-group captions, punch-in jump cut |
| 0:06-0:09 | Time-frame graphic | DAY 1 to DAY 300 line, then keyboard macro |
| 0:09-1:04 | Journey into SaaS (24 cuts in minute 0) | Talking head cut with B-roll and centered white title cards: FREELANCING, BOOKS FOR DEVELOPERS, MAKE MONEY (money-pile stock), screen recording of a YouTuber channel page, "PROJECT #1 YOUTUBE THUMBNAIL COMPARISON TOOL" |
| 1:04-2:17 | First product attempt | "FIRST IDEA" title over blurred, dimmed footage of him at a desk; code close-ups; Stripe "Congratulations" email with "$29" overlaid and blurred behind (first payment moment); analytics spike graph; pricing page screenshots; "FREE PRODUCT" card |
| 2:17-3:14 | Second product attempt | Talking head + screen recordings (a ranking site on a yellow page, thumbnail grids) |
| 3:14-4:25 | Third product attempt | Dark UI screen captures, Venn diagram "USEFUL TO ME / USEFUL TO OTHERS", title card "WHAT AM I GOING TO DO NEXT?" over dimmed talking head |
| 4:25-5:39 | Fourth product attempt + travel | Tokyo aerial and street B-roll with bold navy "JAPAN" text burned in (about 4:56-5:00); a flurry of 0.13 to 0.4 s shots at 5:06 to 5:09; five-shot 0.63 s POV laptop montage at 5:55 to 5:59; talking head holding a MacBook up to lens as a prop |
| 5:39-8:43 | Lessons (TIP cards) | White uppercase cards "TIP #4 LAUNCH AND MOVE ON", "TIP #5 DON'T GO IN WITH WRONG EXPECTATIONS"; "THE FASTER YOU ITERATE THE MORE CHANCE OF SUCCESS" as small bottom-right text; a close-up of his face in glasses with hands on head (reaction shot); article-headline screenshot "I'm Launching 12 Startups in 12 Months" |
| 8:33-8:43 | Ending | Talking head, long holds, fade to black over the last frames. No end card or CTA visible in the frames sampled. |

The arc is attempt, outcome, lesson, repeated four times, then a numbered lessons run. The chapters are the story spine; each attempt gets one title card, one revenue or result proof screen, then back to the face.

## Cut data (hyperframes `measure cuts`, frame accurate at 23.976 fps)
- Shots: 148 (147 cuts). Average shot 3.53 s, median 3.02 s, shortest 0.125 s, longest hold 13.10 s (503.3 to 516.4 s, talking head in the final lessons).
- Other long holds: 12.8 s (373.5 s), 11.4 s (394.1 s), 9.6 s (265.2 s), 8.3 s (358.9 s).
- Cuts per minute, minutes 0 to 8: 24, 23, 14, 13, 18, 26, 10, 14, 5. Fastest in the first two minutes and again around 5 to 6 min (the Japan and montage stretch); slows down hard in the last 3 minutes as he talks lessons.
- The tool flagged 3 "not_cuts" flashes (212.25, 212.38, 306.97): white or exposure flashes, not edits. Use of a flash on the title cards or B-roll is possible but not confirmed.
- Low-score cuts (change under 20: 3.42, 35.12, 40.08, 63.15, 103.85, 300.05, 306.43, 309.1, 340.17, 343.18) are the same-shot jump cuts and punch-ins. They are the retake-hiding cuts inside the talking head. ffmpeg scene scores would miss these.
- Average shot length in the first chapter (0 to 64 s, 26 shots) is 2.43 s; B-roll inserts are 0.9 to 2 s and the face holds are 2.5 to 5 s.

## Caption style
- Word captions exist only in the hook (0 to about 5.5 s): bold sans (Open Sans / Poppins class), gold/yellow with no box, sentence case, lower-center just under the chin, 2 to 3 word groups that change in chunks (not word-by-word pop), no emphasis colour change.
- After the hook he drops captions entirely and uses title cards instead: centered, white, uppercase semibold sans (Poppins-like), over a darkened and blurred shot or plain black. Sizes about 5% of frame height.
- Overlay numbers ("$29") sit centered on a blurred background plate of the proof screen.
- Place names get a heavy navy uppercase word ("JAPAN") burned onto the B-roll, right-aligned, hard cut in, no animation visible in the frames read.

## Motion graphics
- Flat graph-paper timeline with a cut-out figure sliding along it (DAY 1 / DAY 300). A single clear time-compression device.
- Screen recordings and screenshots on black: Stripe email, analytics chart spike, pricing page, YouTube channel pages scrolling.
- Simple Venn diagram (white outlines on dark) for the product-fit lesson.
- Stock or real footage: money pile, Tokyo aerial, Osaka-style shopping street, POV typing in cafes.
- Everything is flat and minimal. No 3D, no particle effects, no kinetic type.

## Sound
- No digital silence beats longer than 0.4 s anywhere except the last 0.56 s. The voice is continuous.
- Music: unknown from frames alone, not judged. Audio was not listened to. If an editor needs the music bed, check by ear.

## Framing and camera
- A-roll: locked-off, 16:9, face and lav mic at upper-center, very slight handheld drift. Warm key lamp on the left, wood slats, monitor out of focus. Same set for all 8 minutes, so jump cuts read as one sitting.
- Punch-ins: the same take is cut and scaled slightly to hide edits and re-emphasise a line.
- B-roll: macro keyboard, over-the-shoulder at the desk, POV laptop in cafes with shallow depth of field, reaction close-up with glasses and hands on head.
- Props held to lens (MacBook) break the sameness of the talking head.

## Ending / CTA
- No visible end card in sampled frames; he talks to the camera and fades to black. The description pushes the product link. For us the lesson is that the content, not an end-card, closes this video.

## Steal for ZAB (technique, applied to our iPhone footage)
1. Cold open that promises the time frame. Say the arc in one sentence (what the day count is) and cut at 6 s to a DAY N of 90 timeline graphic. Our "N days left" counter is the same device, so make the counter a graph-paper strip with a cut-out figure moving along it.
2. Retake-hiding punch-ins. Alternate 100% and about 110% crops of the same take on every jump cut. Cut on the breath. Gives the nerves-comedy a rhythm without needing a second camera.
3. Title cards instead of captions after the hook. Centered white uppercase, one to four words ("FIRST SALES CALL", "DAY 14"), over a dimmed and blurred B-roll plate. Quiet and readable on iPhone footage.
4. Proof-screen insert with a number. Stripe or call-booking screenshot on black with a big centered amount ("$29") over a blurred copy. Use for any real first sale, then hold the number for 1.5 s.
5. Fast-cut montage for compressed time. Five shots of 0.63 s each (15 frames at 24 fps) showing a repeated action. Use before a "weeks later" beat: a clock, a laptop, a call, a coffee.
6. Chapters as structure. One title card and one proof per attempt, then back to the face. Our daily videos can borrow this at small scale: hook, one attempt, one result, one lesson, with the "N days left" card at the start.
7. Hook speed. The first caption group lands in under 1 s and the pivot to graphics at 5.9 s. Keep the first on-camera line to about six seconds before the first cutaway.

## What does not transfer
- Eight-minute pacing and sit-down talking head are a different format from a daily iPhone vertical clip. Take the compression devices and the title-card system, not the length.
- No transcript was available, so the script structure is inferred from chapters and burned-in text only.
