# Peter McKinnon - "How I cured my phone addiction with 2 tiny notebooks" (YouTube, long-form)

Study only. Local and private. Techniques are reusable; the content, footage, music and graphics are not.
Rights line: input = third-party YouTube video, source = youtube.com via yt-dlp, licence = none (study copy, never republished). The full file is in `../media/` (git-ignored). Poster and preview in `../gallery/` are private study stills and a 60 s clip.

## Source and real metadata (yt-dlp `info.json`, pulled 2026-11-20)
| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=EXaQ_lU4JIM |
| Creator | Peter McKinnon (6.07M subscribers) |
| Uploaded | 2026-08-27 |
| Duration | 1,509 s (25:09) |
| Views / likes / comments | 2,395,514 / 31,940 / 1,200 (the pick brief said 2,394,895 / 31,935; counts moved) |
| Like rate | 1.33 % (31,940 / 2,395,514) |
| Creator median views | 246,500 from the pick brief, not re-checked |
| outlier_x | 9.7 (from the brief; 2,395,514 / 246,500 = 9.72) |
| Best file we could get | 640x360, h264, 23.976 fps, AAC (YouTube format 18). 720p was blocked: HTTP 403 on every player client without a PO token. Frame work below is therefore at 360p; small type is read from sampled frames and OCR. |
| Description | Squarespace discount line first ("Get a One pager up before EOD - I dare you"), then shop and gear links (presets, camera bag, filters, LUTs, coffee, merch). No chapters. |

Transcript: none. Captions (`en`, `en-orig`) exist but YouTube answered HTTP 429 on the watch script and on four plain yt-dlp tries across three clients. Whisper was not used (rule). So the spoken words are NOT known. Everything below is read from picture, burned-in text (OCR on a top strip every 2 s) and audio meters. Beat names are my reading, not quotes.

Tools: yt-dlp, HyperFrames `measure cuts` (frame-accurate; saved to `../measure/EXaQ_lU4JIM.cuts.json`), ffmpeg contact sheets at fixed timestamps, per-frame reads of the hook and the two light-leak transitions, tesseract OCR for the caption cards, `ebur128` and `silencedetect`.

## Verdict in one line
A 25-minute "how to" that does not feel like one: every idea is cut between a locked, warm-lit desk A-roll and top-down hand POV B-roll, so the picture changes every 2.6 s (median) for 25 minutes, with film light-leaks as the one signature transition and tiny typewriter step cards as the only graphics.

## Hook, 0-15 s
It is a three-part hook, not one shot.
1. **0.0-2.9 s, the problem, said to camera.** Medium-wide, locked, from desk height. He leans on the desk and talks with open hands in a dark-teal and brick room (warm practical lamps, red desk lamp, bookshelves, phone lying on the desk at lower left). Words unknown. No logo, no "hey guys", no title card: frame 0 is already a person talking.
2. **2.9-9.4 s, the problem, shown.** At 2.92 s a red-to-magenta film light-leak washes over him and burns to white (about 0.17 s, 3 frames at 24 fps), and we land on a macro of a hand holding a phone (4.0 s), then the same man slumped on a sofa scrolling (5.5 s), hand over face (7 s), then lying on the floor with the phone (9.3 s, dark, top-down). This is "phone addiction" as three escalating images in 6 s, with no text.
3. **9.4-14.8 s, the proof.** Another leak to a cool-grey card that is a screen recording of his own earlier video ("I tracked my habits for 300 days and it changed my life"), inset in a soft-shadow frame with the title and channel strip visible. Notebook flips by. A final orange leak (14.8 s) returns to the desk, where he holds the small notebook up with both hands.
- Why it works: it states the pain, dramatizes it with real acting, cites a previous result as authority, then hands over the object he is about to teach, all before 15 s.
- Cut count: 14 shots in the first 15 s (the fastest stretch of the video).

## Structure, beat by beat
Times from the cuts file and sampled frames (30 s grid plus finer reads). Spoken content is inferred.
| Time | Picture | Beat (inferred) |
|---|---|---|
| 0.0-2.9 | Desk A-roll, talking | Problem stated |
| 2.9-9.4 | Leak, phone macro, sofa, face in hands, floor | Problem acted out |
| 9.4-14.8 | Screen-inset of his old habit-tracking video | Credibility |
| 14.8-~30 | Desk A-roll holding the notebook; top-down hands open a leather cover, flip pages | Introduces the two notebooks |
| ~30-~510 | Long run of overhead hands on a red patterned rug: gear one by one, each with a small typewriter label (e.g. brand names near 90 s, 180 s); A-roll between | Gear and setup tour |
| ~510 | Card "STEP 1 / ADD HABIT TRACKERS" over overhead notebook | Method part 1 |
| ~796 | Card "STEP 2 / MAKE AN INDEX" | Method part 2; "COMPLETED INDEX:" label near 840 s |
| ~900-1000 | Steps 3 (back pocket) is in here; sampling did not catch the card | Method part 3 |
| ~1014 | Card "STEP 4 / ADD A STICKY NOTE" (rug now has a red triangle corner) | Method part 4 |
| 1190-1206 | Fast recap: STEP 1 to STEP 5 ("add a bookmark") labels change about once per second over the same overhead notebook | Recap beat, the one dense stretch inside the tutorial |
| 1206-~1375 | A-roll plus overhead, more examples and a notebook page flip | Use cases, wrap of the idea |
| ~1375-~1480 | Shirt changes (grey tee instead of black "ATTICUS" hoodie), website UI inserts at ~1415 and ~1445 (template grid, a portfolio page) | Sponsor read (Squarespace, from the description). Inferred, no audio transcript |
| 1480-1496 | Back in the hoodie, hands folded, one flick of the notebook | Sign-off |
| 1496.4-1508.8 | Plain light-grey textured card, 12.4 s, no content | End-screen slot (YouTube end cards land here) |

## Cut data (HyperFrames `measure cuts`, 1,508.8 s, 23.976 fps)
- 430 cuts, **431 shots**. Cuts per minute: 17.1.
- **Average shot 3.50 s. Median 2.63 s.** 10th percentile 0.92 s, 90th percentile 7.26 s.
- **Longest hold 22.81 s** (starts 569.2 s, a talking-head stretch). Next: 20.73 s at 223.3, 18.31 s at 272.6, 17.98 s at 330.6, 17.81 s at 52.3. 18 shots are over 10 s, 85 over 5 s, 22 at 0.5 s or less.
- Pacing by section (shots, average shot): 0-30 s 21 shots, 1.50 s (median 1.04); 30-120 s 29, 3.23 s; 120-300 s 39, 4.56 s (the slowest stretch, talky); 300-600 s 86, 3.45 s; 600-900 s 81, 3.71 s; 900-1200 s 84, 3.66 s; 1200-1400 s 57, 3.39 s; 1400-1509 s 34, 3.16 s.
- The tool also flagged 14 "not cuts" (type `flash`, one `fast`): the light-leak bursts at 510.6, 756.3, 763.3, 836.5, 840.9, 1014.4, 1018.0, 1022.2, 1102.4, 1375.7, 1425.7 and 1455.6 s. They are transitions, not cuts, so they are kept out of the 430. Our editors can use the list as a map of every leak.
- Reading: the opening 15 s runs at about 1 s a shot to hook, then the edit settles to a steady 2-4 s with a long hold every few minutes. Rhythm comes from alternating angle (A-roll vs top-down vs macro), not from speed.
- Roughly 40 % of 50 sampled frames (one per 30 s) were the desk A-roll; the rest were overhead or macro hands.

## Captions and on-screen text
- **No speech captions at all.** The only burned-in text is small labels. This is a deliberate "cinema" choice and a risk for muted viewing; the visuals carry the lesson.
- **Step cards:** "STEP 1" in wide-tracked monospace caps with a smaller line under it ("ADD HABIT TRACKERS"), white on the dark picture, typewriter or label-maker look, near the top of the frame (upper centre or upper left, over negative space). They sit about 3-5 s then drop. The recap at ~1192 s changes them roughly once per second.
- **Product labels:** the same monospace, small, white, top of frame ("TRAVELLER'S COMPANY", "PAPER REPUBLIC", "TIMELESS WEEKLY PLANNER", "MIDORI ZIPPER CASE", "TOMBOW PEN", "COMPLETED INDEXES:"). Phrase level, not word by word, no emphasis colour.
- Text is always placed on the quiet part of the overhead shot (dark rug area or desk edge), never over hands.

## Motion graphics and transitions
- **Film light-leak flash** (red, magenta, orange or teal, burning to white) over 3-7 frames. Used at hook turns (2.9, 9.4, 14.8 s) and at section changes later. It is the signature; plain hard cuts are everything else.
- **Screen inset:** a real screen recording of YouTube or a website placed on a pale grey card with a soft shadow, scaled so the page UI is readable. Used for his old video (9.6-14.6 s) and for site templates in the sponsor read.
- **Overlay stills:** small photo inserts sit in the left third while he talks (seen near 810 s and 1405 s), partly cropped by the frame edge.
- No kinetic type, no stickers, no zooms on text, no progress bar.

## Sound
- Integrated loudness -19.6 LUFS, loudness range 8.4 LU (quieter and more dynamic than a typical -14 LUFS social mix: a "cinematic" mix).
- `silencedetect` at -40 dB for 0.8 s found no silence at all: there is a continuous bed (room tone or music) under every cut. I could not separate music from voice without a transcript, so the music is not characterised here. Left open.
- Leaks are probably paired with a whoosh or swell (not verified).

## Framing and camera
- **A-roll:** locked, one frame, low and close, wide lens (slight distortion at the desk edge), dead centre, eye contact with the lens. Practical lights in the background (warm bulbs, red lamp) give depth and colour. Keeps the same frame all 25 minutes, so the cuts into B-roll read as a reward.
- **B-roll:** (1) top-down on a red-and-teal patterned rug, hands only, tattooed hands as a recurring visual signature; (2) macro of the object (leather cover, label, page); (3) a shallow-depth over-the-shoulder lifestyle shot for the hook acting (sofa, floor).
- Grade: teal shadows, orange skin and wood, deep vignette, crushed blacks. High contrast and very consistent from shot to shot.
- Production level is a full crew shoot. We cannot copy the gear, but the structure (one fixed A-roll plus one repeatable overhead) is cheap.

## Ending and CTA
- The close is a 5.9 s two-hand-folded sign-off (at ~1485 s), a last notebook flick, then 12.4 s of plain grey. No spoken or on-screen "subscribe" card was seen; the grey is the YouTube end-screen slot. The sponsor is put at ~93 % of the runtime, not at the start, and the shirt change shows it was shot separately and dropped in.

## Steal for ZAB
Our footage is real iPhone clips of the founder, the "N days left" count, nerves and first sales calls. Techniques only.
1. **Three-part hook in 15 s: say it, show it, prove it.** Open on the founder talking (2-3 s), cut to 4-6 s of acted or real "the problem" B-roll (the phone, the empty inbox, the sales-call dial screen), then a 4 s screen insert of proof (last week's day-counter post or a Stripe screenshot), then back to the face. Same order as 0-15 s here, no title card.
2. **One locked A-roll plus one repeatable B-roll angle.** Film every episode with a fixed, centred iPhone on a desk (A-roll) and a top-down iPhone over the keyboard or call notes (B-roll). Cut between them every 2-4 s. Median shot target 2.6 s for talky stretches; 1 s only for the first 15 s.
3. **Light-leak as the single signature transition.** Use one custom flash overlay (3-7 frames, warm) only at beat changes (hook to story, story to proof, day to day), and hard cuts everywhere else. For a "days left" series, a leak that swaps the day number is a natural fit.
4. **Typewriter step cards, not speech captions, for process beats.** For "how the agent did X" segments use small wide-tracked mono caps, a one-line label under it, in the dead space at the top of frame, 3-5 s each. If we also caption speech (we should, for muted phones), keep these cards a different style so they read as chapter markers.
5. **Dense recap beat inside a long piece.** At ~1192 s he replays every step with a changing label about once per second over the same shot. We can do the same for a "week so far" recap: one repeated shot, labels changing at about 1 Hz.
6. **Screen insert on a grey card with a soft shadow** for proof clips (a tweet, a Stripe event, a site). Scale it so the page chrome is legible; hold 4-5 s.
7. **Put the sponsor or ask late and make it a separate shoot.** For us, the "first sales call" or "buy" ask belongs at about 90 % of the video, in a visibly different setup (change of top, different light) so it reads as an interlude, not the story. Note: this video has no speech captions and a very low-key mix (-19.6 LUFS); ZAB should caption speech and mix hotter for phones.

## Caveats
- 360p source and no transcript, so word-level caption timing, music identity and exact step 3 time are unknown. Step card times are +/- 2 s (OCR sampled every 2 s).
- Sponsor segment span and the end-screen reading are inferred from the shirt change, website inserts and the description.
- Like rate 1.33 % is a normal rate for a long, high-view video; not a sign of paid reach.

## Files
- Media: `../media/EXaQ_lU4JIM.mp4` (+ `.info.json`)
- Cuts: `../measure/EXaQ_lU4JIM.cuts.json`
- Poster (960x540 JPEG, from 3.0 s, desk shot under the red-magenta leak): `../gallery/EXaQ_lU4JIM.jpg`
- Preview (0-60 s, 960x540 upscaled from 360p, h264+aac): `../gallery/EXaQ_lU4JIM.preview.mp4`. Picked as "best-edited stretch": hook, leaks and first B-roll reveals.
