# Reference breakdown: "I Gave Him Fake Steroids For 100 Days"

Local, private, study only. Do not republish, re-upload or send the video. Copy the techniques, never the content.

## Source and real metadata (yt-dlp `info.json`, pulled 2026-11-19)
- URL: https://www.youtube.com/watch?v=1OotnhyXNKk
- Creator: Jeremy Ethier. Bucket: other-series-docu.
- Views 5,940,949 | likes 429,063 | comments 1,700 | uploaded 2026-11-01 | length 160 s (159.7 s). The brief said 5,940,174 views; the number above is the live pull.
- Format: 608x1080 (9:16), 30 fps, AV1 + AAC. It plays as a Short-style vertical video but sits at a watch URL and runs 2:40.
- Local file: `media/1OotnhyXNKk.mp4` (git-ignored).
- Transcript: YouTube returned HTTP 429 on caption download (5 tries, yt-dlp and the watch script). The watch script's Whisper is off, so I used local whisper.cpp `base.en` (free, offline) on the audio. Wording is close but not exact (names and numbers were cross-checked against the on-screen captions and cards). The video also has burned-in captions, which were read from frames.

## Method
- ffmpeg scene detect `select='gt(scene,0.3)'`: 76 cuts = 77 shots. A 1-frame-per-4-s contact sheet, 28 sampled frames (6-158 s) and extra frames at 0, 1, 2, 3, 97-101 and 147-148 s were Read.
- 0.3 misses soft cuts. Example: the shot at 0 s (wide syringe hand-off) and the shot at 1 s (close syringe) are different, but only 1.9 s was flagged. Treat 77 as a floor.
- Key frames (8, 480 px, under 35 KB each) are in `../frames/other-series-docu-1OotnhyXNKk/`.

## Hook, first 3 s (0-3 s, VO runs to 4.6 s)
- Words: "For the next hundred days, I will be feeding Ray steroids, at least that's what he thinks." (0-4.6 s)
- Visual: no intro, no logo. 0 s wide two-shot, the host hands Ray a syringe prop in a blue-wall gym. About 0.7-1 s cut to a macro of the syringe (caption "DAYS,"). 1.9 s Ray holds it to camera and smiles (caption "I WILL BE FEEDING"). 2.8 s glowing white syringe held up, with the word "STEROIDS" in glowing italics with quote marks.
- Read: a prop in frame one, the whole premise in one sentence, and the sentence ends on an open loop ("at least that's what he thinks"). 3-4 cuts inside 3 s. Frames: `f1-0s.jpg`, `f2-2s.jpg`, `f3-3s.jpg`.
- Next 8 s finishes the setup: it shows gloved hands emptying a red capsule into a bowl of flour (6 s), says "you won't find out what's really inside until I show him his final results", and gives the motive (Ray trained 10+ years and still felt small).

## Structure, beat by beat (VO time from whisper, shot time from scene detect; +-1 s)
| Time | Beat | What is on screen |
|---|---|---|
| 0:00-0:05 | Hook | Syringe hand-off, "STEROIDS" glow title, word captions |
| 0:05-0:13 | Secret and motive | Capsules emptied into flour (macro, gloves), host to camera, Ray to camera: "I don't look big enough" |
| 0:13-0:33 | Contract, hidden clause | Overhead CCTV-style gym wide (Ray with clipboard), contract page with "2. PROTOCOL CONSENT" and one line highlighted yellow (~20 s), badge card "RAY / Certified NATTY" hanging on a lanyard (~28 s). VO: "there was one clause he didn't notice. If he spots it, the experiment is over" |
| 0:33-0:46 | Fake-results rig | Meal prep plate (34 s), tech soldering a custom scale (40 s), shoes on a black scale reading 161.4 then 211.7 lbs (gag: scale lies) |
| 0:44-1:01 | Day 30, convinced | Gym B-roll in fast cuts, Ray in a belt and cut-off vest, Ray to camera: "I feel like I can do anything, I feel like I can fly" |
| 1:01-1:03 | Day counter | Face emoji over scrolling cards DAY 40, 50, 60 (1.8 s shot at 61.3 s) |
| 1:03-1:20 | Day 50 data and the probe | 2x2 grid: Day 1 vs Day 50, back and front, "120.5 LBS lean mass" to "129.2 LBS", "19.4%" to "14.7%". Host asks "are you taking anything else?" Ray: "No, I promise." (host cuts to Ray's face, laughing) |
| 1:20-1:36 | Doubt | Surgery caveat, Ray in the mirror and bench footage: "I feel like I haven't really lost much weight". Black screen, muscle figure with a yellow slider "12 MONTHS" (goal framing) |
| 1:36-1:48 | Day 100 strength retest | Cards: BENCH PRESS Day 1 3x185 to Day 100 8x185, BARBELL SQUATS 6 to 10, PULL-UPS 16 to 20. Day 1 value shows first, Day 100 value fills in green |
| 1:48-2:00 | Body fat payoff | Side-by-side Day 1 / Day 100 stack. The Day 100 body fat figure is blurred and then revealed: "your body fat is 11.9%. Alright, we got there." |
| 2:00-2:12 | The twist | Host hands Ray the contract, he reads the highlighted line aloud: "may receive an inactive placebo". Host: "This is flour." Ray's reaction, in a tight close-up |
| 2:12-2:26 | Final choice | Split screen on black plates: "TAKE STEROIDS" (vial and syringe) / "STAY NATURAL" (pill bottle). Greyscale close-up of the host. Ray: "I'm scared of the side effects ... I think I'll pass" |
| 2:26-2:40 | Close | Ray chooses natural, hug in a black studio, "Bro, I'm so proud of you." No outro card |

## Shot count and rhythm
- 77 shots detected (floor), **average 2.08 s, median 1.77 s**, shortest 0.4 s, longest 7.8 s (the closing hug, 151.9 s).
- Buckets: 11 shots under 1 s, 36 at 1-2 s, 17 at 2-3 s, 9 at 3-5 s, 4 over 5 s. So 61% of shots are under 2 s.
- By section (shots, avg length): 0-12 s 9 shots at 1.33 s (fastest, the hook), 12-33 s 13 at 1.62 s, 33-61 s 14 at 2.0 s, 61-96 s 20 at 1.75 s, 96-120 s 10 at 2.4 s, 120-160 s 16 at 2.5 s.
- Pattern: cuts get slower toward the payoff. The three longest holds are emotional: the close-up at 114 s (6.0 s), the reaction at 145 s (6.5 s) and the hug at 151.9 s (7.8 s). Setup is a stream of 1-1.5 s inserts; payoffs get a held face.
- Cut on speech phrase or on each stat; B-roll (props, scale, plate) covers VO for 1-2 s, then returns to a face.

## Caption style (burned in, all VO)
- Font: bold geometric sans (Poppins-like), UPPERCASE, white, no stroke, soft shadow.
- Position: horizontally centred, about 66% down the frame (above the bottom UI zone, below the face line). Never over the top third.
- Chunking: 2-4 words per card, one line, changes with the speech. Lines break at phrase edges ("I WILL BE FEEDING", "HIM HIS FINAL").
- Word-by-word: the word being spoken sits in a **blue rounded-rectangle highlight** (about #2563EB, white text on it). One or two words lit at a time. Not a colour change on the text, a pill behind it.
- Emphasis: the one hero word gets a different treatment. "STEROIDS" is white italic with quote marks and a soft glow, with an underline, at 3 s and again at the end. Used once or twice, so it reads as a title, not a caption.
- Labels are a separate system: small pills with a blue fill and white text ("DAY 1", "DAY 100", "BENCH PRESS") or white-fill labels with black text ("TAKE STEROIDS", "STAY NATURAL").

## Motion graphics
- Day counter: three white rounded cards (DAY 40 / 50 / 60) scrolling sideways under a cut-out face emoji, on a dark grey vignette. 1.8 s.
- Metric tiles: "DAY 1" and "DAY 50" pill tags plus coloured numbers (pink lean mass, orange body fat), with small grey sub-labels, on a 2x2 grid over the studio shots. Same colours every time.
- Exercise cards: white rounded card, blue title pill, two columns "DAY 1 | DAY 100". The Day 100 value fills in after the Day 1 value, in green. About 1.3 s per exercise.
- Redaction: the Day 100 body fat value is blurred until the payoff beat.
- Props as graphics: lanyard badge card ("RAY / Certified NATTY"), contract page with a yellow highlight on one line, a body-figure slider with a yellow dot and "12 MONTHS", plates as a split-screen choice.
- Transitions: hard cuts only. No whooshes or zooms were seen. Motion lives inside the graphics.

## Sound, music, silence
- Audio is continuous, no silence gaps over 0.25 s at -40 dB. Mean level about -21 dB, max -0.2 dB.
- Level is flat and speech-driven (around -19 to -25 dB per second) with no audible dips for a "beat". I could not separate a music bed from the voice with ffmpeg alone, so I cannot say if one exists. Treat music as unconfirmed.
- The only loud spike is the closing hug and "Let's go, man!" (about 155 s, up to -7 dB). The video ends on that laugh with no sting.
- No sound effects were confirmed. The comedy beat (the scale showing 211.7) is carried by the picture.

## Framing and camera
- Native vertical, subject centred, head at the top third, captions at the lower third.
- Three looks: the blue-wall gym (real location, handheld or locked), a black studio with the same wardrobe for the before and after stacks, and a black studio with a white table for the final choice. Each look maps to a story state, so the viewer knows where they are with no title.
- Camera work: handheld close-ups for talk, macro on props, a high wide "security camera" angle for the contract signing, locked front and back poses for body checks (identical framing Day 1 and Day 100).
- A desaturated greyscale close-up marks the sincere moment before the final choice.

## Ending and CTA
- No CTA, no outro card, no subscribe prompt. Ends on a hug and "I'm so proud of you, man".
- The ending is the payoff of the same hook (Ray vs the pills), so it does the job a CTA would do.

## Steal for ZAB (daily founder countdown, real phone footage, comedy of nerves)
1. **Hook = prop in frame 1 + premise + open loop in under 5 s.** Open on the real object (the phone, the "Launch" button, the bank balance) and one sentence that ends on a loop: "Day 1 of 100 ... the bots think X, I haven't told them Y." 3-4 cuts in 3 s. Add one glowing italic quoted word as the title treatment.
2. **Plant a rule and pay it off.** Show a document with one highlighted line early (a "clause nobody notices"), then read it aloud at the finale. For ZAB: a note on screen on Day 1, a rule the bots missed; pay it off on the last day. Cheap, uses real screen footage, and rewards the viewer who stays.
3. **One reusable countdown kit for the Motion Designer bot.** A DAY n card strip (scrolling cards over a face emoji, 1.8 s), "DAY 1 / DAY n" pill tags, and a stat tile with fixed colours for each metric. Same shapes in every episode, so each day is a quick template fill and a series feel builds.
4. **Redact, then reveal.** Blur the key number on a real phone screen recording (revenue, signup count, balance) until the payoff beat, then unblur. Pair with the card where the Day 1 value shows first and the latest value fills in green.
5. **Word-by-word caption component.** White bold caps, 2-4 words, centred about 66% down, blue rounded pill behind the spoken word, one hero word in italic with glow. Set once as a caption preset in the Video Editor bot. Fits real phone video (vertical, handheld) with no layout change.
6. **Fast setup, held payoff.** Keep setup shots at 1-1.5 s and let the nervous face or the payoff hold 5-8 s (this video's holds at 114 s, 145 s, 152 s). Add a greyscale close-up for the sincere beat. For comedy of nerves: cut quickly through the prep, then stay on the founder's face while the number loads.
7. **Same framing, two dates.** Lock the angle for the Day 1 and Day n shots (same wall, same pose) and stack them. For ZAB: same phone-held shot of the dashboard, day 1 vs day n.
