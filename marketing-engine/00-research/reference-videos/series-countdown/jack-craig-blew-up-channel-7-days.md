# I BLEW UP a YouTube Channel in 7 Days with AI (Jack Craig)

Study only. Local and private. Media: `media/1r0eyM7suUg.mp4` (git-ignored). Techniques, not content.

## Source and real metadata (yt-dlp, pulled 2026-11-20)
- URL: https://www.youtube.com/watch?v=1r0eyM7suUg
- Creator: Jack Craig, about 261K subscribers at pull time
- Uploaded 2025-11-21, 31:06 (1,866 s), 1280x720 (720p pull), 30 fps
- Views 2,560,886, likes 79,967 (3.12%), comments 3,400
- Creator median views 556,000 (from the pick brief, 15 uploads, not re-checked), so outlier_x = 4.6
- Chapters: none in the metadata
- Transcript: not available. YouTube auto-captions returned HTTP 429 on every try (yt-dlp, curl, a second player client) and Whisper was off. This breakdown is frames and cut data only. Spoken words are not quoted. On-screen text is quoted where it was readable.

## Hook (0 to 8 s)
- 0.0 to 0.4 s: a glitchy, striped "digital static" frame that resolves into the next shot (a transition in, not a title).
- 0.4 to 6.3 s (5.9 s, one hold): full-screen YouTube Studio analytics on a dark UI. Big on-screen line: "In the selected period, your channel got 28,162,248 views". The 28.2M, 350.0K and +36.2K tiles are readable. A cursor hovers on the graph spike (Dec 24: 1,460,155). A hand-written white arrow and caption are drawn in near 4 to 5 s: "Start doing the same!" (handwriting font, white, right of the arrow).
- 6.3 s hard cut to Jack, centred, dark room, lav mic visible, a lens-blur dark background. He talks to camera. No caption track.
- About 7 to 12 s: a card slides in from the left ("DAY 1 / New Channel / 0 subscribers", empty-channel placeholder). Then a second card slides in from the right ("DAY 7 / AI Channel / 216k subscribers", green DAY 7 tab, three Roblox-style thumbnails). Jack stays centred between them. The face never leaves the frame.
- Why it works: the proof (a 28M-view analytics screen) comes before any face, and the Day 1 vs Day 7 pair puts the whole promise in one frame. The title carries the challenge, the first 12 seconds show the "before" and "after" cards.
- Poster frame: 12.5 s (the DAY 1 / DAY 7 split).

## Structure beat by beat (timestamps from cuts and frames)
| Time | Beat | What the picture does |
|---|---|---|
| 0:00 to 0:06 | Proof cold open | Analytics screen, handwriting annotation "Start doing the same!" |
| 0:06 to 0:18 | Face + DAY 1 / DAY 7 cards | Cards slide in left and right of the centred face. |
| 0:18 to 0:22 | Hand-drawn chapter card (white) | Doodle sheet (roblox noob crossed out, hand-drawn icons, "JACK CRAIG" vertical stamp), then "Selecting The Niche" in big marker type. Card change is 74 on the change score. |
| 0:22 to 1:05 | Niche research | Face in a phone-shaped rounded rectangle, right, over screen recordings (channel page, Google, Google Trends "grow a garden"). The face turns his head toward the screen, so the PiP acts as a reaction shot. |
| 1:05 to 2:00 | Story framework | White diagram "LINEAR STORY STRUCTURE" (hook, rising action, payoff on an intensity vs progression axis) with thumbnails pinned on the line. Then back to face. |
| 2:25 to 3:00 | The plan | White card "WHAT I THINK WE CAN DO": Roblox niche thumbnail + conflict arc diagram. Mostly face. |
| 3:00 to 8:30 | Tools, research, day-by-day | Screen recordings with a round webcam PiP (circle, lower right). He is at a desk with headphones. Footage of him at a monitor, writing in a notebook, typing a prompt into ChatGPT. |
| 8:20 to 10:30 | Per-video reveals | Studio analytics cards: 30,036 views, 11,077 views, 17,817 views (each "This Short has gotten N views since it was published"). Green boxes drawn around the views and subs tiles. |
| 18:15 to 19:20 | Chapter cards: IDEATION, EXECUTION | White rounded cards with a title pill on top and a small b-roll clip of Jack inside; "JACK CRAIG COACHING" circle logo bottom. Fastest edit in the video (22 cuts in 60 s from 18:15). |
| 20:00 to 30:00 | Results, lessons | Day-by-day analytics (695,631 views, +7.4K subs), phone stopwatch (1:09:46) as a time proof, shirt changes between sections (grey, beige, black, white check), different rooms and light. |
| 30:00 to 31:06 | Wrap-up | Plain talking head. Last explainers appear as inserts: a definition card "novelty-based content" (noun, with two phone clips left and right) and the "CONFLICT ARC" diagram. Ends on a black frame at 31:05. No end card in the frames. |

Pattern: "claim on camera, show the analytics screen as proof, show the diagram as rule". The 7-day clock is carried by wardrobe, light and room changes, not a number overlay.

## Cut data (HyperFrames `measure cuts`, saved at `measure/1r0eyM7suUg.cuts.json`)
- 295 hard cuts, 296 shots in 1,865.8 s (about 9.5 cuts per minute)
- Average shot 6.30 s, median 3.78 s
- Longest hold 66.8 s (starts 927.3 s: YouTube Studio screen recording with the round webcam PiP, he talks over a mouse tour of analytics)
- Other long holds: 44.6 s (871.2), 43.7 s (1402.0), 37.4 s (526.1), 32.6 s (1451.7, returns to an earlier setup), 30.7 s (73.8, returns to the DAY 1 / DAY 7 face), 30.2 s (1528.7)
- 26 shots under 1 s, 78 shots under 2 s, 13 shots over 20 s
- Cuts per minute by stretch: 0 to 60 s = 9, 300 s = 10, 600 s = 5, 900 s = 4, 1200 s = 13, 1500 s = 10, 1800 s = 10
- Densest 60 s window: 1095 to 1155 s, 22 cuts (the EXECUTION chapter, a video-call insert, screen recordings with PiP, face, and white card pages)
- Not cuts (flashes, fast moves): 358.4 s, 849.7 s, 1705.7 s
- White-card cuts have a change score above 150 (20 of them: 55.4, 62.6, 104.5, 109.2, 124.3, 127.6, 142.0, 161.6, 176.8 and more). These are the chapter, diagram and definition cards.
- The cutting rhythm is slow to medium. This is a long tutorial, not a fast comedy cut. The pace comes from changing the picture type every 4 to 10 s (face, screen+PiP, card, b-roll), not from the cut count.

## Caption style
- No spoken-word captions at all. No word-by-word karaoke. This is a tutorial that relies on the voice and visuals.
- On-screen text is of three kinds:
  1. Analytics UI text, read as it is (dark UI, white and light-blue figures).
  2. Hand-written annotations drawn over the screen ("Start doing the same!" in white handwriting with a drawn arrow; white hand-drawn arrows and green highlight boxes around key figures).
  3. Card titles: "DAY 1" and "DAY 7" in bold sans caps on small tabs (grey for Day 1, green for Day 7), "Selecting The Niche" in marker script on white, "IDEATION" and "EXECUTION" in bold caps on white pills.
- Emphasis comes from drawn arrows, green boxes and a yellow highlight on a definition, not from colour-coded words.

## Motion graphics
- Cards that slide in from the sides with a soft shadow (DAY 1 left, DAY 7 right), staggered by about 1 s.
- Hand-drawn doodle sheets on white: icons, a crossed-out title, a stamp. They act as chapter cards.
- Diagrams that build up: "LINEAR STORY STRUCTURE" and "CONFLICT ARC" with thumbnails on the line, a "38M" view tag on the hook point and a "CTA" tab on the arc.
- Rounded white "device" cards (title pill on top, clip inside, circular logo bottom) for chapter titles.
- Green outline boxes drawn around metrics in screen recordings.
- Hover-cursor highlights on graph points in analytics.

## Sound, music, silence
- Not measured (no audio analysis). The static hook and the long holds are carried by voice. Music beds were not checked in this pass.

## Framing and camera
- Two looks for the face: front-on, centred, shallow depth of field, dark room with a lav mic (main A-roll); and daylight, window light, brighter room (later days).
- Camera does not move. Day changes show as different shirt, room and light, which carries "days passing" without a number.
- Webcam PiP over screen recordings in two shapes: a round bubble lower right and a rounded phone-shaped panel on the right. The panel and bubble show his head turned at the screen, so the face reacts to what is shown.
- B-roll of him at the monitor and writing in a notebook (over-the-shoulder, side view with headphones) gives "work in progress" without staging.
- A phone stopwatch (1:09:46) over a keyboard as a time-spent proof.

## Ending and CTA
- No end card in the sampled frames. The final stretch (30:00 to 31:05) is plain face, with a definition card and the conflict arc as inserts. Cut to black at 31:05. Spoken CTA is unknown (no transcript).

## Steal for ZAB (techniques on our footage)
1. **Proof first, face second.** Open on the real dashboard (Stripe, analytics, outreach count) for 4 to 6 s with one hand-drawn arrow and a three-word note, then cut to the founder. Our version: "0 sales" screen, arrow, "day 61" in handwriting.
2. **Left and right cards beside a centred face.** Slide a DAY 1 card in from the left and a TODAY card from the right so the face stays the anchor. Our version: DAY 60 "0 customers" vs DAY 1 "idea in a notes app" while he talks.
3. **Wardrobe and light as the countdown.** Change shirt, room or window light per day and do not hide it. Pair with a small "N days left" tab on the first frame of each day, so the clock is felt before it is read.
4. **Round webcam bubble over screen recordings.** For agent demos or the dashboard, put the founder's face in a circle lower right with the head turned toward the screen, then hold for 30 to 60 s. Holding is fine when the face reacts.
5. **White chapter cards with a stamp.** A rounded white card, a title pill and a small clip of the founder working. Use one card per day or per call so a long cut reads as a list. Keep it under 2 s.
6. **Draw on the number.** Green box or white arrow around the one figure that matters (views, sales, calls booked) in the screen recording, never a full-frame caption.
7. **Change the picture type every 4 to 10 s** (face, screen+bubble, card, b-roll). The video keeps a 6.3 s mean shot without fast cuts, which suits our real iPhone footage if we cannot cut tighter.
