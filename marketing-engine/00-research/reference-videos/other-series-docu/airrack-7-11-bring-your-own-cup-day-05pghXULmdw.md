# Airrack, "7/11 Bring Your Own Cup Day" (breakdown)

Local, private, study only. Techniques are reusable, the content is not. Media is git-ignored at `../media/05pghXULmdw.mp4` (+ `.info.json`). Key frames: `../frames/other-series-docu-05pghXULmdw/` (8 JPEGs, 420 px wide, each under 80 KB).

## Source and real metadata (yt-dlp, pulled 2026-11-19)
| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=05pghXULmdw |
| Creator | Airrack, 19.7M subscribers |
| Platform | YouTube Short |
| Uploaded | 2024-04-15 |
| Views / likes / comments | 202,714,772 / 5,012,972 / 6,600 (at pull time; the brief listed 202,714,650 / 5,012,977, same data a little earlier) |
| Like rate | 2.47% of views |
| Channel median views (from the brief) | 17,500,000, so about 11.6x |
| File | 608x1080 vertical, 29.97 fps, 29.76 s, AV1 video + Opus audio |

Captions: YouTube has no English caption track for this video, and the subtitle fetch returned HTTP 429 on the first try. No Whisper used. The words below are read from the burned-in captions in one frame per shot, so the word list is partial. Audio was not heard by ear: sound notes come from the loudness envelope (ffmpeg) and say so where it matters.

## Premise (one idea)
A man in a purple tee carries a person-sized 7-Eleven cup into a 7-Eleven on "Bring Your Own Cup Day" (any cup, $1.99) and asks to fill it. The clerk is confused. He pays $1.99, walks out, hands the giant cup to a stranger, who drinks it and gets a brain freeze. Setup, rule, escalation, payoff, all in 30 s. No cast, no cuts away from the one gag.

## Hook, first 3 seconds
- 0.0 to 0.80 s: locked WIDE, creator centre-left holding the giant cup against the 7-Eleven storefront. Sign and brand are readable in frame, so the setting needs no explaining. Caption: "Today's" (one word, white, mid-frame).
- 0.80 to 2.30 s: hard cut to a tight macro insert of the slushie machine pouring into a tub, with a big stacked overlay: `Any "cup"` over `$1.99` and a red arrow pointing at the pour. This one insert states the whole rule of the day. The scare quotes around "cup" carry the joke.
- 2.30 to 3.77 s: cut back to the same wide, now with "let me" then "Let's". The creator starts moving.
- Why it works: by 2.3 s the viewer knows the place, the prop is absurd, and the deal ($1.99, any cup) is a number. Nothing is an intro. The only text is part of the story.

## Structure, beat by beat (ffmpeg scene detection, threshold 0.3)
27 shots, 26 cuts at 0.80, 2.30, 3.77, 4.14, 4.60, 5.37, 6.47, 7.67, 8.98, 10.38, 11.28, 13.68, 14.41, 15.22, 15.92, 16.72, 17.72, 18.95, 20.45, 23.16, 23.56, 24.26, 24.69, 25.59, 27.03, 28.36 s.

| Beat | Time (s) | What happens | Text on screen |
|---|---|---|---|
| 1 Hook | 0.00 to 3.77 | Wide with cup, insert of the $1.99 rule, back to wide, he starts walking | "Today's", `Any "cup" $1.99` + red arrow, "let me", "Let's" |
| 2 Enter | 3.77 to 5.37 | Three fast shots (0.37, 0.46, 0.77 s): door, interior, tracking to the machines | "We", "blue" |
| 3 Meet the clerk | 5.37 to 10.38 | Whip-pan close-up, clerk walks over, they stand at the BYO Cup Day display, cup at the counter | "Bring", "we", "it has", "the cup", "be" |
| 4 Self-intro bit | 10.38 to 13.68 | The longest "talking" shot (2.40 s): creator close to lens, cup against his shoulder, mugging | "I'm", "Jonathan!" (a fake name, a gag) |
| 5 Confusion | 13.68 to 20.45 | He pushes the cup back through the door, wide-lens cup fills the frame edge, cuts to the clerk's blank face and the cup standing up in the aisle | "I'm", "Oh", "This is", yellow `*pure confusion*`, "some", "It is", "I wanna" |
| 6 Pay | 20.45 to 24.26 | A 2.71 s held shot (the cup at the machine), then a 0.40 s register shot with a green `-$1.99`, then thanks | `*checking out*` + green `-$1.99`, "Thank" |
| 7 Exit | 24.26 to 25.59 | Cup swings out of the door (0.43 s), street, stranger in a green jacket | "okay" |
| 8 Payoff | 25.59 to 29.76 | Stranger drinks from the giant cup, drips and spill on the pavement, laughs | `SUB 2 AIRRACK` (3 lines, mid-frame, at about 27.1 s), "you", "okay?", `BRAIN FREEZE` (last frame) |

## Shot count and rhythm
- 27 shots in 29.76 s: average 1.10 s, median 1.0 s, shortest 0.37 s, longest 2.71 s.
- 13 of 27 shots are under 1 s; 25 of 27 are 1.5 s or shorter. Only two shots run past 2 s (2.40 intro bit, 2.71 checkout hold).
- Pattern: fast (0.4 to 0.8 s) runs through transitions (door, exit), a held 1.3 to 1.5 s for each gag beat, and two deliberate longer holds on the character beats. Cuts are mostly hard cuts, with a few motion-blur whip pans (5.4 s, 19 s) that read as cuts hidden in camera moves.

## Caption style
- Narration captions: 1 to 2 words at a time, word by word, sentence case, white regular-weight sans with a thin dark outline or shadow, centred horizontally at roughly 55% down the frame (over the subject's chest, clear of the platform UI zone). Small relative to the frame (about 5% of frame height). These follow the voice word by word, so they act as pacing.
- Emphasis layer, a second style: large heavy white sans with a black outline, stacked, mid-frame (`$1.99`, `SUB 2 AIRRACK`, `BRAIN FREEZE`). It appears only on the money line, the CTA and the punchline.
- Colour is used as a code: white = speech, yellow = stage direction in asterisks (`*pure confusion*`, `*checking out*`), green = money (`-$1.99`), red = arrow.
- Words are placed for timing, not grammar: "Today's" lands on the first frame, "Jonathan!" gets its own beat.

## Motion graphics
- One graphic only: a red arrow plus `Any "cup" $1.99` over the machine insert (0.80 to 2.30 s, it holds across the whole cutaway). Static, no animation seen across sampled frames, no pop-in tested.
- A green `-$1.99` over the register shot.
- No logos, lower thirds, progress bars or stickers. The CTA (`SUB 2 AIRRACK`) is a caption over live action, not an end card.

## Sound, music, silence
- Not heard by ear. From the loudness envelope: integrated about -11.6 LUFS (loud, compressed), RMS mostly -10 to -20 dBFS. A real dip to about -31 dBFS at 2.4 to 2.9 s, right after the rule insert and before "let me": a short beat of air. Louder runs at 11.5 to 15 s (the "Jonathan" bit) and 27 to 29.8 s (the payoff, peaks near -7 dBFS). The last frame is loud, not faded.
- No evidence of continuous music from the envelope alone. I did not confirm this by listening. Treat it as "voice and room tone, possibly light sound effects".
- No silence before the end: it stops on the loud punchline.

## Framing and camera
- Vertical 9:16, handheld phone, very wide lens that stretches the prop at the frame edge (the cup becomes a white tube filling the frame at 14 to 20 s). Subject usually centre or left third, shot at chest to full-body.
- Mix: locked wide opener, macro insert (machine), medium follow shots, one tight face shot for the intro bit, wide street shot for the payoff. Eye-level, a few low angles.
- Real location, real fluorescent lighting, no grade look beyond the camera's own.

## Ending and CTA
- The CTA arrives at 27.1 s over the spill (`SUB 2 AIRRACK`), about 2.7 s before the end, so it is read while the viewer is still laughing. The final shot is the reaction and the one-line label `BRAIN FREEZE`.
- No outro, no end card. The video ends on the joke, which also makes it loop cleanly.

## Steal for ZAB (techniques, not content)
Fits: our daily founder countdown, real phone footage, comedy of nerves. This is a stunt, not an owner series, so use it for hook and pacing only.
1. **State the rule of the day in a cutaway by second 1 to 2.** Open on the founder in place (0.8 s), then cut to one insert with a big number and a red arrow (screen of the bank balance, ad spend, or a countdown clock): `Day 6 / $212 left` with the arrow on the real thing. One graphic, one number, held for about 1.5 s, then back to the founder.
2. **Two caption layers.** Word-by-word 1 to 2 word narration in plain white with a dark outline at about 55% height, and a separate heavy stacked style only for the number, the CTA and the punchline. Colour as code: white speech, yellow `*stage direction*` for the nervous inner thought (`*pretending the deploy is fine*`), green for money in, red for money out.
3. **Cut at about 1.1 s average, but hold twice.** Fast through transitions (0.4 to 0.8 s), 1.3 to 1.5 s on each gag, and two 2.4 to 2.7 s holds on the human beat (the nervous face before the click, the checkout moment). The hold is what makes the fast cuts feel fast.
4. **Cut on the money moment.** A 0.4 s shot of the transaction with a green `-$` overlay (receipt, Stripe screen, card tap) is the cheapest sharp beat in this video. For us: the day's spend or the first sale number, 0.4 to 0.5 s.
5. **Put the CTA over action, 2 to 3 s before the end.** `Follow for day N+1` as a bold stacked caption on the busiest frame, then end on the punchline with a one or two word label, no end card. Ends on a loud, clean hit so it loops.
6. **Use a bystander's blank face as the comedy.** The clerk's reaction does the joke (`*pure confusion*`). Cutting to a real person's or a screen's silent reaction (an empty analytics page, a "0 sales" tile) works the same way for nerves comedy.
7. **Wide handheld lens plus a prop in the frame edge.** A phone ultrawide with one object close to the lens (the laptop, the countdown card) gives the same cheap sense of scale and chaos.
