# Smosh, "I think he needs help..." (breakdown)

Local, private, study only. Techniques are reusable, the content is not. Media is git-ignored at `../media/smosh-bw6R-NPixsw.mp4` (+ `.info.json`). Key frames: `../frames/other-comedy-story-bw6R-NPixsw/` (8 JPEGs, each under 40 KB).

## Source and real metadata (yt-dlp, pulled 2026-11-19)
| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=bw6R-NPixsw |
| Creator | Smosh, 27.2M subscribers |
| Platform | YouTube Short |
| Uploaded | 2026-09-17 |
| Views / likes / comments | 4,084,007 / 150,020 / 976 (at pull time; the brief listed 4,083,989 / 150,019, same data a little earlier) |
| Like rate | 3.67% of views |
| Channel median views (from the brief) | 287,500, so about 14.2x |
| File | 608x1080 vertical, 29.97 fps, 19.49 s, AV1 video + Opus audio |

Captions: YouTube returned HTTP 429 on every subtitle fetch (4 tries, with the watch script too), so there is no caption track. The words below were read from the burned-in captions in the frames. No Whisper used. Audio was not heard by ear: sound notes come from the RMS envelope plus the caption text, and say so where it matters.

## Hook, first 3 seconds
- Visual: 0.0 to 1.07 s is a locked-off WIDE of one man (Shane) seated on a white chair against a cyan and black seamless backdrop, hands in lap, small rubik-style object in his hands. He is listening, not speaking. At 1.07 s hard cut to a tight close-up of the woman (blonde wig, sunglasses on head, black leather jacket) who is talking. A short 1.07 s opener, then the speaker.
- Words (burned-in captions): "YOU WOULD LIKE, / MAKE REALLY / WEIRD NOISES / WHEN YOU WERE / SLEEPING." The sentence starts in the first half second, over the listener's reaction shot, so there is no intro, no logo and no title card.
- Why it works: the premise (a recording of someone's sleep noises) is delivered by 3 s, and the wide shot of a man with nowhere to go sets the "he's trapped and about to be embarrassed" tension.

## Structure, beat by beat (shot list from ffmpeg scene detection, threshold 0.3)
12 shots, 11 cuts at 1.07, 3.10, 5.37, 6.74, 7.61, 9.11, 10.58, 12.25, 13.68, 15.65, 17.42 s.

| # | Time (s) | Len (s) | Shot | Caption / beat |
|---|---|---|---|---|
| 1 | 0.00 to 1.07 | 1.07 | WIDE, Shane seated, listening | "YOU WOULD LIKE, MAKE REALLY" (her line over his reaction) |
| 2 | 1.07 to 3.10 | 2.04 | CU woman, head and shoulders | "WEIRD NOISES / WHEN YOU WERE / SLEEPING." Setup lands |
| 3 | 3.10 to 5.37 | 2.27 | WIDE woman seated, phone in hand | "I ACTUALLY RECORDED IT ONE NIGHT. / HOLD ON." She reaches for the phone |
| 4 | 5.37 to 6.74 | 1.37 | MCU woman, phone held up | "I SENT IT / TO ALL MY FRIENDS." Escalation: it is now public |
| 5 | 6.74 to 7.61 | 0.87 | CU Shane (shortest shot) | "BRYCE HALL HAS" Reaction, an audio spike near 7.0 s |
| 6 | 7.61 to 9.11 | 1.50 | CU woman looking down at phone | "IT AS HIS TEXT TONE. / HOLD ON." Sentence split over the cut 5 to 6 |
| 7 | 9.11 to 10.58 | 1.47 | WIDE Shane, still | Silent beat, no caption. Audio dips to about -33 dB at 9.5 s. The calm before the payoff |
| 8 | 10.58 to 12.25 | 1.67 | CU Shane, tight smile | "(SCREAMS)" appears. The recorded noise starts and loudness jumps |
| 9 | 12.25 to 13.68 | 1.43 | CU woman, phone near chest | "(SCREAMS)" held |
| 10 | 13.68 to 15.65 | 1.97 | CU Shane, hand over mouth, cracking up | "(SCREAMS)" held |
| 11 | 15.65 to 17.42 | 1.77 | CU woman, deadpan, phone playing | "(SCREAMS)" held, audio near-silent at 16.5 s |
| 12 | 17.42 to 19.49 | 2.07 | Shane folds over laughing, then sits back, yellow object in hand | No caption. Hard stop |

Turns: setup (0 to 3.1), the proof "I recorded it" (3.1 to 5.4), escalation "sent it to everyone, Bryce Hall" (5.4 to 9.1), silent held beat (9.1 to 10.6), payoff on the sound (10.6 to 17.4), reaction tail and stop (17.4 to 19.5).

## Cut rhythm
- 12 shots, average 1.62 s, median 1.67 s, range 0.87 to 2.27 s. About 0.6 cuts per second.
- Pure hard cuts. No dissolves, whips, zoom transitions or speed ramps found by scene detection (the 0.15 threshold gave the same 11 cuts as 0.3).
- Pattern is an A/B reaction ping-pong: woman, Shane, woman, Shane. The cut follows the line of dialogue and the reaction, not a beat grid. The one long-ish silent wide (shot 7) is the only place the rhythm breaks, and it comes right before the payoff.
- Shot length gets shorter as the stakes rise (2.27 down to 0.87), then relaxes to about 1.4 to 2.1 s on the payoff so the laugh can breathe.
- Wide shots (1, 3, 7) are used at the start of a beat to show the room and the posture. Close-ups carry the lines and the laughs.

## Caption style (burned in, so the Short works muted)
- Font: bold geometric sans (Montserrat/Proxima-type look), ALL CAPS, white fill with a thin dark outline or shadow. No colour change, no highlighted word, no emoji.
- Position: lower third, about 64 to 66% down the frame, centred, clear of the face. Same position every shot, so the eye does not hunt.
- Chunking: phrase by phrase, 2 to 3 words per card ("WEIRD NOISES", "WHEN YOU WERE", "SLEEPING."). Not word by word. Cards change on speech phrasing, and about half the changes line up with a cut.
- A sound tag "(SCREAMS)" is used as a caption for the gag and is held about 5.5 s over four different shots. The tag, not a transcript, tells muted viewers what is happening.
- Silence has no caption (shot 7, shot 12).

## Motion graphics
None. No lower thirds, stickers, zooms, shake, SFX icons or arrows. All comedy comes from performance, framing and cut timing. Colour is the only design layer: cyan set for Shane, warm beige set for the woman, so the two sides read as separate at a glance.

## Sound, music, silence (RMS envelope, not heard by ear)
- Integrated loudness -13.6 LUFS (loud, normal for Shorts), loudness range 7.8 LU.
- Speech is steady around -20 to -25 dB RMS, with a spike to about -10.6 dB near 7.0 s (the cut to Shane's reaction).
- Real quiet point at 9.5 to 10.0 s (-33 dB) while the wide of Shane sits still: a planned silence before the payoff.
- From 10.5 s the level rises to about -14 to -17 dB for the recorded noise, with a hole at 15.0 s and 16.5 s (down to -38 dB) as a second beat of silence.
- No sustained music bed seen in the envelope. Not confirmed by ear. Ends on an abrupt stop (-90 dB at 19.5 s), no outro sting.

## Framing and camera
- Vertical 9:16 crop of a multi-camera set. Locked-off tripods, no handheld, no push-ins within a shot.
- Two coverage sizes per person: wide (full body on chair) and close-up (head and shoulders, face fills about 45% of frame height). Eyelines are held so the pair looks like they face each other.
- Headroom is tight and consistent, and the caption zone below the chin stays clear.
- The punchline shot (12) is the only one with movement: Shane's body folds in and out of frame, which the locked camera turns into the joke.

## Ending and CTA
No CTA, no end card, no subscribe line in the video. It stops on the laughing reaction 0.3 s before the file ends. The CTA lives in the description (subscribe link list) only.

## Steal for ZAB (daily founder countdown, real phone footage, comedy of nerves)
1. Start mid-sentence on the listener. Open on a reaction shot (our founder's face or a wide of him alone) while the "problem" line is already running, so the hook lands in 0.5 s. No title card. The setup line is in the first 3 s.
2. Cut on the line, not the beat. Alternate two coverage sizes of the founder (wide at the start of a beat, tight on the face for the line). On a phone, shoot each take once wide and once tight at the same eyeline and cut between them, so a single founder can still "ping-pong".
3. Hold one silent wide before the payoff. Drop to near silence and a still wide for about 1.5 s before the number, the pitch or the bad news reveals itself. This is the cheapest nerves-comedy tool we have.
4. Shorten shots as stakes rise, then let the payoff breathe. Run countdown beats at 2 s, then 1.4 s, then 0.9 s, then hold the reaction for 1.5 to 2 s. Our day-N footage can follow the same curve.
5. Caption in 2 to 3 word cards, white caps, lower third, same spot every shot, no colour games. Put the sound or silence in a bracketed tag when the joke is audio-only, for example "(PHONE BUZZES)" or "(SILENCE)", and hold it across several cuts.
6. End on the reaction, stop hard, no outro. Cut 0.3 s after the laugh or the wince, and put the subscribe or CTA in the description and pinned comment. For a daily series this keeps the loop tight and the replay rate up.

## Caveats
- Views and likes above are real yt-dlp numbers at pull time. The like rate is computed from them. "About 14x median" uses the brief's median (287,500), which I did not re-derive.
- Captions were read from frames at 2 fps and 4 fps contact sheets, so exact word timings are within about 0.25 s.
- Not claimed: the identity of any people shown, the exact font name, or what the audio sounds like.
