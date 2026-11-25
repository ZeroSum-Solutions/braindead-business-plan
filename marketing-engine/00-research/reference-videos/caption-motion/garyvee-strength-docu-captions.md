# GaryVee: "before u go to bed tonight, remember, you're much stronger than you think" (quiet serif captions on a documentary two-person scene)

Study only. Local and private. Media is in `media/` (git-ignored). Techniques are copied, content is not.

## Source and real metadata (yt-dlp `.info.json`, pulled 2026-11-20)
| Field | Value |
|---|---|
| URL | https://www.tiktok.com/@garyvee/video/7706960487321177357 |
| Creator | GaryVee (@garyvee), TikTok short |
| Views / likes / comments / reposts | 667,400 / 90,900 / 1,956 / 4,975 |
| Upload date | 2026-11-13 |
| Duration | 95.6 s (95 in metadata), 576x1024, 29.97 fps, HEVC + AAC. TikTok offered only this one 540p-class rendition |
| Creator median views | 11,400 (from the pick brief, not re-checked) |
| outlier_x | 58.5 (667,400 / 11,400 = 58.5) |
| Like rate | 13.6 percent (90,900 / 667,400) |
| Bucket | caption-motion |
| Local files | `media/7706960487321177357.mp4`, `media/7706960487321177357.info.json`, `measure/7706960487321177357.cuts.json` |

Correction to the pick brief: the captions are not strictly one word at a time. They are chunks of 1 to 4 words (mostly 1 to 3), swapped about once a second. The effect still reads as "word by word" because every chunk is tiny and the screen never shows a full line.

## Hook (0-3.7 s)
- Words: none spoken that carry meaning. Audio is a very quiet bed (mean -32 dB, against -15 dB in the main scene). The hook is a **written promise**: "This man **was shocked** by my response".
- Visual: a **boxed hook card**. Black canvas, a rounded-corner video card filling about 96 percent of the width from roughly 27 to 78 percent of the frame height, the headline above it in white serif at about 22 percent of the height, with "was shocked" in pure red. Inside the card: a dark-room, podcast-style seated shot of the creator, hands clasped, eyes cast down, a mic arm in frame, warm table edge. He does not move or speak for 3.7 s.
- Why it works: the headline names a second person ("this man") and a result ("shocked") but not the cause. The viewer needs the next shot to learn who and why. The still, silent face holds the promise open for 3.7 s with no motion to look at, so the eye reads the one red phrase.
- The first cut (3.67 s) lands on mid-sentence speech at full volume: from -32 dB to about -14 dB. The jump in loudness is part of the hook.

## Structure, beat by beat
Times of cuts come from `measure cuts`. Caption text is read from the burned-in captions (no platform captions and no Whisper were used). Caption times between cuts are read from 1 fps and 2 fps contact sheets, so they are good to about 1 s.

| Time | Beat | On screen |
|---|---|---|
| 0.0-3.67 | Hook card | Boxed seated shot of the creator, white serif headline with red "was shocked". Silent, still |
| 3.67-6.74 | Cold start in the argument | Two men at a granite counter, dark brick wall, teal neon sign, black vignette. First caption lands on a line already in progress ("Everybody calls me a ... loser. What do you call yourself?"). Two jump cuts at 5.64 and 6.74 cut dead air between lines |
| 6.74-22.66 | The other man's self-description | He lists his failures in short blunt chunks ("I pissed away every opportunity. No talents. ... grateful. alive.") |
| 22.66-36.10 | The creator turns it around | Jump cut at 22.66 on a sentence end. He asks what the man would give to be alive and able to do the thing with every advantage |
| 36.10-38.21 | **Reaction cutaway** | 2.1 s tight shot of the listener alone. Captions off, audio drops to room tone (-30.5 dB vs about -16 dB around it). The payoff of "was shocked" |
| 38.21-81.88 | Long two-shot (43.7 s, one continuous shot) | Back to the two-shot (the tool marks it as a return to the earlier camera setup). The creator argues with one idea in two moves: the 1 percent who were born with every advantage and wasted it, then the person with nothing who gets to start. Only handheld drift and digital reframing change the picture |
| 81.88-95.64 | Close | Jump cut on a sentence end. Closing three lines ("You are ... best ... ever." "You know exactly what the dark side tastes like." "You've got nothing but ... opportunity now."), repeated "now." as the last word. Fade to black over the last ~1 s |

## Cut data (`measure cuts`, hyperframes 0.9.72, JSON saved)
- Shots: **8** (7 cuts). Cut times: 3.67, 5.64, 6.74, 22.66, 36.10, 38.21, 81.88 s.
- Shot lengths (s): 3.67, 1.97, 1.10, 15.92, 13.45, 2.10, 43.68, 13.76.
- Average shot **11.95 s**. Median **8.56 s**. Longest hold **43.68 s** (38.21-81.88). Shortest 1.10 s.
- Cuts per minute: about 4.4. Very low. The hook card, a 2.1 s cutaway and one 43.7 s hold carry the whole video.
- Strength of cuts: the hook cut (3.67, change 37.1) and the reaction in/out (36.10 / 38.21, change about 31) are hard cuts between different frames. The other four (5.64, 6.74, 22.66, 81.88, change 11.6-12.8) are **jump cuts inside the same scene**. I checked frame pairs at each: the pose and hands move, the caption changes, the framing is nearly the same. Every one lands on the end of a sentence, so the cut removes the pause.
- The listener cutaway looks like a digital punch-in on the same coverage (same wall, the creator's hand still enters at the left edge), not a second camera.

## Caption style
- Typeface: a plain Times-like serif, regular weight (not bold), no outline or box visible. Fine strokes, small size: cap height about 2 percent of the frame height (about 28 px on a 576 px-wide frame). Small and light on purpose.
- Case: sentence case. Punctuation is kept (periods, commas, question marks), so the captions read like a transcript, with line-break pauses carried by the punctuation.
- Colour: white. **One** colour accent in the whole video: red on "was shocked" in the hook card. No highlight colours inside the spoken captions.
- Position: dead centre, horizontally and vertically (about 50 percent of the frame height). The text sits in the gap between the two faces, so it never covers either one. The hook headline is at the top, above the card.
- Rhythm: chunks of 1 to 4 words, a new chunk about every 0.8 to 1.2 s, each held until the next. Roughly 1 chunk per second, so about 95 chunks over the video. The chunk follows the speaker's phrasing, not a fixed word count: a short blunt line gets one word ("loser.", "now."), a long one is split into 2 to 3 words.
- Emphasis: none by colour or size. Emphasis comes from isolating a word ("alive.", "Why?", "now.") alone on screen.
- Profanity: both censored ("f*cking", "f*cked") and uncensored ("fucking") forms appear. Inconsistent. Note for ZAB: pick one rule.
- Captions vanish during the reaction cutaway (36.10-38.21) and in the hook card (headline only).

## Motion graphics
- None. No icons, no arrows, no zooms-with-text, no emoji, no b-roll, no screen inserts. The only graphic is the hook card (boxed inset + headline).
- Caption swaps are hard cuts (no fade, no pop, no slide).
- Colour grade as graphic: a strong black vignette fades the edges of the vertical crop into the black canvas, dark warm grade, teal neon as the only cool accent. This makes the centred small white text legible without a plate behind it.

## Sound / music / silence
- Hook card 0-3.67 s: very quiet bed, no clear speech (-32 dB mean).
- Main scene: live conversation at about -15 dB mean; no obvious music bed (not verified with a stem split). Integrated loudness -12.9 LUFS (hot), loudness range 3.7 LU: flat and loud.
- Silence beat: the 2.1 s reaction cutaway drops to room tone (-30.5 dB). It is the only quiet moment between the hook and the final fade.
- The last 2.6 s drop to about -21 dB as the picture fades to black.
- No silence longer than 0.4 s below -35 dB anywhere, so the speech is dense.

## Framing / camera
- Vertical 9:16, but the scene is a crop with a black vignette that melts into the canvas; the hook card is an inset on black. Two different "containers" for the same short.
- Two-shot at table height, both men in profile facing each other, camera at about eye level, handheld drift and slow digital reframing (the picture re-centres on whoever speaks) with no visible cuts for 43.7 s.
- One tighter single of the listener (the reaction).
- Documentary look: real room, real dialogue, no staged B-roll, no talking to the lens.

## Ending / CTA
- No end card and no spoken CTA. The last caption word is "now." (the viewer's action word), then a fade to black over the last ~1 s.
- The CTA lives in the post text ("tag a strong friend too!"), not in the video. The title promises a bedtime thought ("before u go to bed tonight"), so the share is the CTA.

## Steal for ZAB (technique, not content)
1. **Boxed hook card with one red phrase.** Put the "N days left" day card as an inset: rounded-corner card of our own opening frame on black, a serif headline above it, and exactly one red phrase for the stake ("The first sales call: **he hung up**"). Keep it to 3 to 4 s. Use the same card every day so the card itself becomes the series mark. Red only here, never in the body.
2. **Hold a silent face for the first 3 s.** Open on a still, quiet shot of the founder's face (nervous, looking down, phone in hand) with no talking, then cut to the loud scene in the middle of a sentence. The loudness jump is free and fits "comedy of nerves".
3. **Small centred serif captions, 1 to 4 words per chunk, sentence case, punctuation kept.** For two-person footage (founder on a sales call, or founder + a screen) put the text in the gap between the faces, never over a face. White only, no highlight colours, so the one red hook phrase stays special. Swap chunks as hard cuts.
4. **Cut only on sentence ends.** All four in-scene jump cuts land where a caption ends with a period. On iPhone footage, trim the pauses and "um"s at sentence boundaries, and leave the middle of a sentence alone. Then protect one emotional stretch from any cuts (this video holds 43.7 s) and let slow reframing do the work.
5. **Reaction cutaway with captions off and the sound dropped.** After a hard line (our price, "no", a long silence on the call), cut for about 2 s to the other side: the empty chair, the muted call window, the founder's own face. Captions off, audio down to room tone, then cut back. It pays off a hook that promised a reaction. Do it from the same take with a crop punch-in.
6. **Vignette to black plus dark grade for the serious beats.** A black edge fall-off lets small centred white text stay readable without boxes. Use it on the sales-call scenes and keep the bright iPhone look for the comedy.
7. **End on a fade, no end card.** The last word is the action word, a 1 s fade to black, and the call to action sits in the caption and description. Keep "N days left" in the hook card, not the end.

## Caveats
- Source is 540p-class (576x1024), so caption size and vignette numbers are measured on that frame.
- Chunk rate and beat times between cuts are read from 1 to 2 fps sheets (about 1 s accuracy); cut times are frame-accurate.
- No platform captions existed, so no Whisper and no word-level timings. Caption text was read off the frames; short, partial quotes only.
