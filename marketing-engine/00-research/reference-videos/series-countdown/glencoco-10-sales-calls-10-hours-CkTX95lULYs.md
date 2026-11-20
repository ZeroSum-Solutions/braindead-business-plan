# Glencoco: "watch me book 10 sales calls in 10 hours"

Study only. Local and private. The media file is git-ignored and never republished. This note copies techniques, not content.

## Source and real metadata

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=CkTX95lULYs |
| Creator | Glencoco (host on camera is the channel founder) |
| Platform / form | YouTube, long-form (30:36) |
| Views | 350,374 (yt-dlp `.info.json`, pulled 2026-11-20) |
| Likes | 9,314 (2.66 % like rate) |
| Comments | 474 |
| Uploaded | 2025-08-24 |
| Duration | 1,836 s |
| Creator median views | about 17,000 (from the pick brief, not re-checked) |
| outlier_x | 20.6 (views / creator median, per the brief) |
| Bucket | series-countdown |
| Local files | `media/CkTX95lULYs.mp4` (720p, AV1 + Opus), `media/CkTX95lULYs.info.json` |
| Cut data | `measure/CkTX95lULYs.cuts.json` (HyperFrames `measure cuts`, v0.9.72) |
| Poster / preview | `gallery/CkTX95lULYs.jpg`, `gallery/CkTX95lULYs.preview.mp4` (first 60 s) |

Transcript: none. The video has no captions in the local file, and a fresh yt-dlp caption pull returned HTTP 429 three times. Whisper was off by rule. So the hook "words" below come from the title and chapter list, and everything else is from frames. Nothing here quotes the speaker.

YouTube chapters (from the info.json): 0:00 The betting challenge / 0:20 Campaign selection / 1:25 List building and prep / 4:15 Cold calling starts / 6:55 First meetings booked / 10:38 Aggressive dialing / 14:24 Reaching halfway point / 17:39 Achieving the goal / 22:16 Overachieving the target / 25:44 Results analysis / 28:19 Two week update.

## The idea in one line

A founder bets he can book 10 sales calls in 10 hours with a real clock and a real scoreboard on screen. Then he does it, live, in a screen recording. The bet is the hook. The clock and the tick-list are the engine.

## Hook (0 to 20 s)

Words: not available (no transcript). The framing that the chapter list gives is "The betting challenge".

Visual, from consecutive frames (`measure frames --range 0,3`, 12 frames at every 9th frame):
- 0.00 s: medium talking head, host centred-right, headphones, blazer, bookshelf and a blue poster behind. Eyes closed mid-word, so the video opens mid-sentence, with no logo and no title card.
- 0.27 s (cut #1, change 10): a die-cut sticker of "Ethan" (a man in a maroon suit on a phone, white outline) pops in at top-left, with a hand-drawn white arrow and a handwritten "Ethan" label. It stays until about 1.9 s. This is the only motion graphic in the hook, and it introduces the bet partner without the host saying "this is my friend".
- About 2.4 s: a slight punch-in on the host (digital zoom, no detected cut). It is smooth, so the cut detector skips it.
- 4.23 s (hard cut, change 85): jump from the talking head to a real Zoom recording of the bet call. Split screen: Ethan left (bright window, patterned shirt), host right in a small tile. Held about 4 s. The cut is on a beat of the speech, with no transition.
- 8.2 s to 8.8 s: tight punch-in on Ethan alone (cut at 8.2), then a 0.6 s flash of the work screen.
- 8.8 s to 10.57 s: 1.8 s flash-forward cutaway to a screen recording with the countdown clock already running (about 06:47). It teases the work before any setup.
- 10.6 s to 16.6 s: talking head again (6 s).
- 16.6 s: cut to a flight-booking page with business-class prices (about $15k to $21k, read at low resolution). I read this as the stakes of the bet. Treat the stakes as inferred, not confirmed.

Why it works: person, stakes and a clock inside 20 s, and every visual changes about every 4 s. The cold open starts mid-sentence.

## Structure, beat by beat

Timestamps from the cuts JSON and the chapter list. Clock values are read from frames at low resolution, so treat them as approximate.

| Time | Beat | What you see |
|---|---|---|
| 0:00-0:20 | Bet set-up | Talking head, Ethan sticker, Zoom bet call, flash-forward clock, stakes page |
| 0:20-1:25 | Rules | Notion page with 5 steps (select business, review screenplay, build list, start cold calling, two-week update). Clock reads about 09:59 at 0:30. Webcam sits in a round bubble at bottom-left |
| 1:25-4:15 | Prep, compressed | Screen recordings of the call script and lead-list tools. The clock jumps from about 09:58 (1:00) to about 09:01 (3:20): about 57 min of real time shown in about 2 min. A step bar appears at the bottom: "select business - review screenplay - build list - cold call - update", with the current step in bold |
| 4:15-6:55 | Cold calling starts | Longest single shot in the video: 288.9 s to 410.7 s (121.9 s) of screen with webcam bubble. A black "Calls booked" tick-list (Call 1 to Call 10) appears at lower-right |
| 6:55-10:38 | First meetings booked | Calendar-booking and CRM popups. Each booked call ticks the list |
| 10:38-17:39 | Aggressive dialing, halfway | Talking-head reaction beats between screen stretches (one with a pen in hand, laughing, at about 04:30 on the clock) |
| 17:39-22:16 | Goal reached | List fills, clock still has hours left |
| 22:16-25:44 | Overachieving | More calls past 10. Big white caption on a talking head ("Also switched to a different company") |
| 25:44-28:19 | Results | Notion results page: dials to pickup, conversations, booked meetings, expected revenue. A payout dashboard for the channel's platform |
| 28:19-30:36 | Two-week update, sign-off | Different room (purple wall, plants, mic on arm), wider and tidier, host talks to camera. Filmed later |

## Cut data (HyperFrames `measure cuts`)

Source: `measure/CkTX95lULYs.cuts.json`. 316 cuts, 317 shots over 1,835.9 s.

- Average shot: 5.79 s. Median: 3.30 s. Longest hold: 121.87 s (288.9 s to 410.7 s). Next longest: 58.3 s at 1540 s, 52.6 s at 1720 s, 41.1 s at 571 s.
- Cuts per minute: about 10 overall (from 0 to 21 per minute; the densest minute is 21:00-22:00 with 21 cuts).
- Shots at 2 s or less: 126 of 317 (40 %). Under 1 s: 72. Many of the short ones are UI flashes inside screen recordings, not talking-head edits.
- By stretch (shots starting in range): 0-60 s: 13 shots, avg 4.84 s. 60-255 s: 31, avg 6.22 s. 255-1059 s: 140, avg 5.74 s. 1059-1544 s: 106, avg 5.08 s. 1544-1836 s: 27, avg 8.79 s.
- Cut style: all hard cuts. High `change` values (150 and up) are talking head to screen-recording swaps. The jump cuts inside the talking head are lower (10 to 25).
- Rhythm in the hook: 0.27, 4.23, 8.20, 8.80, 10.57, 16.57, 20.27, 24.60. That is a new picture every 3 to 6 s in the first 25 s, then it relaxes.

## Caption style

- There is no always-on caption track. In the frames I sampled (about 50) there was one burned-in caption: "Also switched to a different company", at about 1,600 s.
- That caption is large white bold sans, sentence case, two centred lines, mid-lower frame, one phrase at once (not word by word), no coloured emphasis. It is used for a short aside on a punch-in talking head.
- The 5-step bar is a second kind of text: lower-third strip, white lowercase on a dark band, em-dash separators, current step bold, others lighter. It reads as chapter navigation.
- The "Ethan" label is hand-lettered white script with a drawn arrow. It is the friendliest text in the video.

## Motion graphics

- Die-cut sticker with white stroke, popped in at 0.27 s and out at 1.9 s.
- Hand-drawn arrow plus handwritten name label.
- Real-time countdown clock, top-right, large white digits on the screen recording (about 10:00:00 down to about 03:47:00 by 1,600 s).
- "Calls booked" tick-list: black rounded panel, Call 1 to Call 10, ticks in a warm yellow-orange. It sits bottom-right and updates as calls land.
- Webcam as a round bubble bottom-left over screen recordings.
- Step bar (see captions).
- Nothing fancy: no kinetic type, no transitions, no 3D. The graphics are all "state of the game" tools.

## Sound

- No transcript, so no word-level notes. Loudness and music were not measured.
- `silencedetect` (-40 dB, 1.5 s or longer) over the first 975 s found 8 silences: 116 s (1.7 s), 538 s (1.5 s), 541.7 s (1.8 s), 603 s (2.3 s), 887 s (2.1 s), 901 s (1.6 s), 967 s (2.9 s), 972 s (3.0 s). Most of these sit inside the call stretches, so I read them as dead air while dialling or ringing. The run was stopped at about 15:00 for time, so the rest is unchecked.
- No music bed was audible in the sampled stretches that I could judge from frames alone. I did not confirm this by ear. Do not copy it.

## Framing and camera

- Talking head: webcam-style, eye-level, medium shot, host just right of centre, third-frame bookshelf and poster behind, warm side light.
- Zoom-call recording used as a found-footage insert for the bet.
- Screen recording is the main picture for about 70 % of runtime, with the webcam in a bubble so the face never leaves the frame.
- Punch-ins on the talking head for reaction beats (digital zoom, no cut).
- Final outro is shot in a different room, on a camera (not the webcam) with a wider lens. It signals "later" without a caption.

## Ending / CTA

- Results screen (Notion list of dial-to-pickup, conversations, booked meetings, expected revenue), then a payout dashboard, then a calm talking head in a new room for the "two week update". The video ends on the talking head. I could not read a verbal CTA (no transcript). The last 4 sampled frames show him talking to camera with no end card.

## Raw production note

The look is basic webcam and screen capture. Take the tension and the scoreboard, not the look.

## Steal for ZAB

1. Clock as a cut ledger. Keep a persistent top-right "N days left" or "h:mm to launch" clock on the frame. When you jump cut, let the clock jump with it, so every skip shows real time skipped (Glencoco: about 57 min of prep shown in 2 min, readable at a glance). For ZAB, tick the "days left" digit on each day card and use the same corner for the first-sales-call countdown.
2. Calls tick-list. A small dark panel with a row per call that gets a tick each time a real thing happens (call booked, reply, sale). Put it bottom-right over iPhone footage or the screen. Hold the list on screen during dead stretches so the viewer always knows the score.
3. Cold open by stakes in 20 s. Mid-sentence start, one sticker-and-arrow label for the person, one real found-footage insert (call, text, receipt) at about 4 s, a 2 s flash-forward of the future state with the clock running, then back to the face. For ZAB: open the day video on the nervous line, sticker the buyer, insert the real call screen.
4. Hand-drawn sticker and arrow instead of a lower-third. A white-stroke cut-out plus a handwritten arrow label is cheap, human and reads in under a second. Use it for every new person or thing ("first customer", "the agent") in the first 10 s.
5. One long unbroken hold for the real call. Their longest shot is 122 s on the dialler. For ZAB the first sales call should run unedited for its core stretch, with face bubble and the tick-list in frame, then cut hard to a reaction beat. The long hold sells that it is real.
6. Step bar for a day with a plan. A bottom strip with the day's 4 or 5 steps, current one bold, lights up as you go. It gives each 60 to 90 s video a visible spine with almost no editing.
7. Reaction cutaways and rare big captions. Talking head punch-ins (no cut) after a win or a flop, and a single big white caption line for the aside. Do not caption the whole video; save it for the beat.

## How reusable is it

High for the clock, the tick-list, the step bar and the sticker. Low for pacing: 5.8 s average shots and 2 minutes of unbroken dialler are right for a 30-minute YouTube video. For a vertical 30 to 60 s ZAB cut, take the hook pattern (first 20 s) and the scoreboard, and cut the middle to 1 to 3 s shots.
