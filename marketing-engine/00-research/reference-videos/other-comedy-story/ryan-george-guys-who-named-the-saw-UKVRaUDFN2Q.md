# Ryan George - "The Guys Who Named The Saw" (YouTube Short)

Study only. Local and private. Techniques are reusable; the content, script, footage and characters are not.
Rights line: input = third-party YouTube Short, source = youtube.com via yt-dlp, licence = none (study copy, never republished). Key frames below are small stills kept on the local machine only (git-ignored, never committed). The full video is in `../media/` (git-ignored).

## Source and real metadata (yt-dlp `info.json`, fetched 2026-11-19)
| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=UKVRaUDFN2Q |
| Creator | Ryan George (channel followers 1,850,000) |
| Uploaded | 2024-01-12 |
| Duration | 37 s (36.87 s measured) |
| Views / likes / comments | 3,820,310 / 228,099 / 1,400 |
| Like rate | 5.97 % of views (228,099 / 3,820,310) |
| Category | Comedy. Tags: sketch comedy, "how tools got their names", "the guys who decided things" (a recurring series format) |
| Description | One line of subscribe banter, no CTA link, no product. |
| File | 606x1080 (9:16), AV1, 29.97 fps, about 667 kbps video; Opus 48 kHz stereo. Best YouTube offered at or under 1080p. |
| Creator median views | 1,000,000, taken from the brief, not re-checked here (about 3.8x) |

Transcript: YouTube auto-captions exist (`en`, `en-orig`) but yt-dlp got HTTP 429 on every retry (5 tries, with sleeps). No Whisper (rule). So the dialogue below is reconstructed from the burned-in captions in sampled frames and is partial. Timestamps and cut times are measured, not guessed.

Tools: yt-dlp, ffmpeg scene detection (`select='gt(scene,T)',showinfo` at 0.3 / 0.2 / 0.15 / 0.08 / 0.05), `silencedetect` (-35 and -45 dB), `ebur128`, per-250 ms `astats`, contact sheets and first/last frame of every shot read by eye.

Key frames (private stills, 360 px wide, under 40 KB each) in `ryan-george-guys-who-named-the-saw-UKVRaUDFN2Q-frames/`: 0.3 s, 1.1 s, 2.0 s, 5.0 s, 22.0 s, 26.0 s, 32.0 s, 36.5 s.

## The core idea
One performer plays every role. Four characters (clipboard man in pink shirt and tie, "A"; messy-hair man in dark cardigan, "B"; flat-cap man in tweed, "C"; round-glasses man in blue shirt eating a donut, "D") sit in the same locked 9:16 medium close-up. Each line is its own shot. The edit is a pure speaker-turn ping-pong: every cut is a change of speaker, and almost every speaker change is a cut. Wardrobe, hair and one prop tell you who is talking; caption colour confirms it.

## Hook, 0-3 s
- Words: "Now who had this thing?" / "That was me." / "Did you come up with a name?" / "I did." / "I thought, we could ..." (reconstructed from captions).
- Visual: starts mid-action. At 0.05 s the clipboard is still being swung up (motion blur on the card); by 0.8 s it is flat to camera showing a hand-drawn saw. That one prop explains the topic without a title card. Speech starts at frame 0.
- Cuts in the hook: 0.90, 1.70, 2.57 (3 cuts in 2.6 s, shots of 0.90 / 0.80 / 0.87 s), then a 1.63 s shot. This is the fastest stretch of the whole video.
- Curiosity gap: "who had this thing" plus "did you come up with a name" makes the viewer ask what the name is. Nothing says "saw" in a caption until about 5-7 s ("common verb").
- No logo, no sting, no intro, no on-screen title (the title lives only in the YouTube title and thumbnail).

## Structure, beat by beat (cut times from ffmpeg, words from burned captions)
| Time | Shot (speaker) | Beat |
|---|---|---|
| 0.00-0.90 | 1 (A, 0.90 s) | Prop slams up, "Now who had this thing?" |
| 0.90-1.70 | 2 (B, 0.80 s) | "That was me." Owns it, instant. |
| 1.70-2.57 | 3 (A, 0.87 s) | "Did you come up with a name?" |
| 2.57-4.20 | 4 (B, 1.63 s) | "I did. I thought, we could ..." Hands wide, pitching. |
| 4.20-8.81 | 5 (A, 4.60 s) | First objection: "that might be confusing ... common verb". Longest shot: the explain beat. Clipboard drops, then lifts. |
| 8.81-12.38 | 6 (B, 3.57 s) | "I think it'll be fine." Hands pressed together, then "this will also be / it'll mean ...". |
| 12.38-16.82 | 7 (A, 4.44 s) | "Well, okay ... and then ... to tell". Pen in hand now. |
| 16.82-18.99 | 8 (B, 2.17 s) | "Then they'll ... have seen a saw." The word "saw" is spelled out here. |
| 18.99-20.99 | 9 (A, 2.00 s) | "Yes, but also they ... saw a saw." |
| 20.99-23.36 | 10 (C, 2.37 s) | New voice: "They saw a saw saw." (mint caption) The pun starts to chain. |
| 23.36-25.06 | 11 (B, 1.70 s) | "Saw a saw sawing?" Confusion, eyes up. |
| 25.06-27.23 | 12 (D, 2.17 s) | Fourth character, mid-bite of a donut: "Saws through ... you also have to consider ... a jar of salsa." Non-sequitur lands here. |
| 27.23-28.63 | 13 (A, 1.40 s) | "Someone saw salsa?" "Why would ..." Shortest shot after the hook. |
| 28.63-30.83 | 14 (D, 2.20 s) | "I don't know, but that would ... they saw a saw." |
| 30.83-33.40 | 15 (B, 2.57 s) | "Someone saw a saw saw salsa." "It's a great name." |
| 33.40-36.87 | 16 (D, 3.47 s) | "You know what? Some salsa and saw salsa ... Saw salsa." Final hold, glasses man looks off-camera mid-bite. Hard stop. |

Shape: prop reveal, ownership, pitch, objection, rebuttal, pun escalation (new character joins every ~4 s), absurd pivot (salsa), flat-affect acceptance of the nonsense as a title, then a held reaction. The joke is in the words; the edit only protects the timing.

## Shot count and rhythm
- 16 shots, 15 cuts. Average 2.30 s, median 2.19 s. Min 0.80 s, max 4.60 s.
- Shot lengths in order: 0.90, 0.80, 0.87, 1.63, 4.60, 3.57, 4.44, 2.17, 2.00, 2.37, 1.70, 2.17, 1.40, 2.20, 2.57, 3.47.
- Curve: three sub-1 s cuts (hook) -> three long 3.6-4.6 s shots (explain the premise) -> nine shots of 1.4-2.6 s (escalation) -> one 3.5 s hold on the payoff. Fast, slow, fast, hold.
- All 15 cuts are hard cuts. No dissolves, wipes, whip pans, speed ramps or flash frames.
- No intra-shot jump cuts or punch-ins found: at scene threshold 0.05 the extra events inside shots line up with hand and head movement, and head size is the same before and after every cut. Subject size never changes anywhere in the video.
- J-cut lead: in every shot's last frame (cut minus 0.08 s) the next speaker's caption is already on screen (for example 1.62 s shows A's yellow "Did you come up with a name?" over B's face; 8.73 s shows B's white "I think it'll be fine." over A). So the next line starts at least 0.08 s (about 2-3 frames) before the picture cuts. That overlap is what makes the ping-pong feel like one conversation, not a slideshow.
- Pauses are trimmed: no gap longer than 0.1 s below -45 dB, none longer than 0.15 s below -35 dB anywhere in 36.9 s. Lines butt up against each other.

## Captions
- Burned in, always on, English, matches the speech.
- Font: heavy condensed sans, all caps, about 4-5 % of frame height cap height. Black outline (about 3-4 px at 606 px wide) plus slight shadow; no background box.
- Position: centred horizontally, vertical centre at about 78 % of frame height (over the chest, clear of the face, above the bottom 15 % where Shorts UI sits). One or two lines.
- Chunking: phrases of 1-4 words, swapped about every 0.3-0.6 s (for example "I THOUGHT" at 2.80 s then "WE COULD" at 2.90 s). Phrase by phrase, not word by word. No bounce, pop or karaoke fill. I did not count total caption chunks (scene detection on the caption band is polluted by hand movement).
- Colour = speaker. Approximate sampled colours: A (clipboard) yellow about #F2D331; B (cardigan) white; C (flat cap) pale mint about #B2FBAD; D (glasses) pale sky blue about #9ED8F2. The only emphasis in the whole video is this speaker colour.
- Captions lead the cut by the same 0.08 s or more (see J-cut above).

## Motion graphics
None. No lower thirds, stickers, zooms, transitions, shake or animated text. The only "graphic" is a physical prop: the hand-drawn saw on a clipboard held to the lens at 0.8-4 s, and the pen at 12-19 s. The wit and the pace do all the work.

## Sound
- Dialogue only as far as the metering shows: loudness follows the speech (integrated -15.6 LUFS, LRA 3.4 LU, max peak -0.2 dB, mean -18.6 dB). No sustained bed or beat shows in the 250 ms RMS curve. I did not listen to it, so a quiet room-tone or sting is possible but not measured.
- No silence. Audio is edited wall to wall; the loudest windows (about -13 dB) sit at 19-24 s and 28-29 s where the pun is chained fastest.
- The clip stops hard at 36.87 s (last 250 ms window at -28 dB) with no outro, which also lets the Short loop into "Now who had this thing?".

## Framing and camera
- 9:16, locked tripod, chest-up medium close-up, eyes about one third down, head centred. Every character uses the same frame so the cut reads as a reaction shot.
- Eyelines: B and A look near the lens; C and D (and B at the ends of lines) glance off-axis toward the other "people" in the room, which sells the room.
- Backgrounds: A and B share a soft blurred window; C has a white wall with a diagonal line; D has a window frame and a glass desk edge at the bottom. Small background changes help the viewer tell characters apart before the caption does.
- Face fills about 40 % of frame height. The caption never covers the mouth.

## Ending / CTA
No CTA, no end card, no "part 2", no subscribe line in the video. The final 3.47 s holds on D's face after the punchline ("Saw salsa.") and then stops. The ask lives in the description and in the series title ("Guys Who ..."), not in the edit.

## Steal for ZAB (techniques only; our footage = daily founder countdown, real phone video, comedy of nerves)
1. **Speaker-turn cuts with a 0.1 s audio lead.** For a "calm founder vs nervous founder" bit, shoot two personas on the same phone setup, cut on every line, and start each next line (and its caption) 2-3 frames before the picture changes. This is the one invisible move that makes one-person dialogue feel real. Video Editor bot: set the audio edit point 0.1 s ahead of the video edit point.
2. **Prop to the lens in the first second instead of a title.** Hold the countdown card, phone screen or notebook ("DAY 14") to camera in frame 1-25. It explains the series without a graphic, and works on real phone footage.
3. **Pace map for a 30-40 s episode.** Three cuts of 0.8-0.9 s in the hook, then three shots of 3.5-4.5 s to set up the premise, then 8-9 shots of 1.4-2.6 s to escalate, then one 3.5 s held reaction. Average about 2.3 s. Do not cut inside a shot and do not zoom; the rhythm comes from line length alone.
4. **Colour-coded speaker captions.** 1-4 words, uppercase heavy condensed, black outline, no box, centred at about 78 % height, a new phrase every 0.3-0.6 s, colour = who is speaking (for example one ZAB brand colour for the founder, white for the nervous inner voice). Motion Designer bot: build it as a simple template with a speaker-colour field; no word-pop animation needed.
5. **Chain one pun or one lie with rising absurdity.** The pun mutates each turn ("saw a saw" to "saw salsa"). Apply it to nerves: the same nervous line repeated each shot with one more absurd detail (day count, number of customers, what could go wrong). A new character or new prop every 4-5 s keeps it fresh.
6. **End on a held reaction look, no CTA, hard stop.** Last shot 3-3.5 s on a deadpan look off-camera after the worst line. Make the last line flow into the first line so the Short loops. Put the follow ask in the description, not the video.
