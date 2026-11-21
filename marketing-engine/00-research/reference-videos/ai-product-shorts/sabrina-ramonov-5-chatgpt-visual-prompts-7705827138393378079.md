# Sabrina Ramonov, "Which 5 ChatGPT prompts turn a hard topic into a manga, timeline, diagram, mind map or cheat sheet?"

Study only. Local copy lives in `../media/7705827138393378079.mp4` (git-ignored). Do not republish. We copy techniques, never content, footage, words or music.

## Source and real metadata (yt-dlp, pulled 2026-11-20)
- URL: https://www.tiktok.com/@sabrina_ramonov/video/7705827138393378079
- Creator: sabrina_ramonov. Platform: TikTok. Form: short. Bucket: ai-product-shorts.
- Uploaded 2026-11-08. Duration 45 s (45.16 s). Source 576x1024, 30 fps, HEVC; audio AAC.
- Views 142,600. Likes 10,900 (7.64% like rate). Comments 1,155. Reposts 3,634.
- Outlier: 25.2x her median views (median 5,669 on the profile pull, from the pick list).
- Her post copy: a numbered list of five slash-command prompts, each with a topic example, plus a note to paste one and add your own notes. Search-question phrasing in the copy ("How do I use ChatGPT to make a study guide?"). Four hashtags.
- Transcript: none. TikTok has no captions track and the watch script (`--no-whisper`) returned "none available". Spoken words below come from the burned-in word captions read in frames; I did not hear the audio, and words between sampled frames are missing. Paraphrases are marked.
- Method: yt-dlp, `measure cuts` (HyperFrames CLI 0.9.72, saved at `../measure/7705827138393378079.cuts.json`), ffmpeg tile sheets (hook at 2 fps, every cut at 5-10 fps, whole video at 1 fps), ffmpeg volumedetect and silencedetect. `measure frames` was not needed; the tile sheets gave frame-level timing.

## Hook, first 3 s
- Words (word captions, about 0.3 s each): "five / visual [prompts] / that / learn / absolutely / anything." Paraphrase: five visual prompts that help you learn anything. One spoken sentence, 3.0 s.
- Visual: full-frame, handheld selfie, tight on her face, a cream fleece, a bright room with a blue window behind. Her hand moves in and out of the lower frame (she gestures while talking). No b-roll yet.
- On-screen: a white rounded title pill at the top, "5 Power Words to Learn Anything" plus a flushed-face emoji, sentence case, black semi-bold text. It stays up for exactly the 3.0 s hook and is gone at the first cut. (Note the pill says "5 Power Words" while she says "five visual prompts". The pill is a curiosity line, not a transcript.)
- Read: the hook promises a count ("5") and a payoff ("learn anything") in one breath, and the pill repeats it silently for people watching on mute. No hello, no logo.
- Poster frame: 1.0 s (pill, face and the first word caption all visible).

## Cut data (HyperFrames `measure cuts`, fps 30)
- 7 cuts, 8 shots. Cut times: 3.00, 6.80, 13.33, 21.30, 27.93, 34.27, 41.07 s. Five of the seven (6.80 to 34.27) are 4-frame (0.13 s) soft transitions. The cuts at 3.00 and 41.07 s are hard 1-frame cuts. In the 6.67 fps strip at the 6.8 cut, the card is seen fading in over her face for about one frame, so these are quick dissolves, not wipes.
- Shot lengths (s): 3.00, 3.80, 6.53, 7.97, 6.63, 6.33, 6.80, 4.09.
- Average 5.65 s. Median 6.43 s. Longest hold 7.97 s (item 2, 13.33-21.30). Shortest 3.00 s (the hook).
- Cuts per minute: about 9. Slow for a short, because the real motion is inside each shot (typing, submit, result reveal, card appearing), not in the cuts.
- None of the cuts is a camera angle change. It is one continuous take, reframed (small punch-in or shift) at each cut, so every cut is a jump cut that lands on a new numbered item. Every cut also resets the tag pill.

## Structure, beat by beat
Layout key: FACE = her face full frame. CARD = white ChatGPT screen-recording card (about 73% of frame width) laid over her face from about 17% to 70% of frame height, tag pill above it, word caption below it.

| t (s) | Layout | Beat |
|---|---|---|
| 0.0 - 3.0 | FACE + title pill | Hook (above). |
| 3.0 - 6.8 | FACE, reframed | Setup: "first, open up ChatGPT / Claude ...", then "number one". Tag pill "#1 /anime-explainer" appears at about 6 s, before the card, when she says "number". |
| 6.8 - 13.33 | FACE 0.2 s, then CARD | Item 1. At the cut, a hand-up gesture "one". The card dissolves in at 6.9 s. Typing is sped up: the slash command and topic type out in about 1.1 s (7.0-8.0). Submit button turns black at about 8.0. The result (a manga sheet) slides up from the bottom of the card at 8.2-8.6 s, then holds about 4.7 s while she explains. |
| 13.33 - 21.30 | FACE 0.5 s, then CARD | Item 2, "/timelineview". Same grammar. The tag fades in grey at the cut (it is a half-opacity ghost for about 3 frames). Typing 15.0-16.5, submit 16.6, result 17.0-17.6, hold about 3.7 s. |
| 21.30 - 27.93 | FACE, then CARD | Item 3, "/explodedview". "No." (a hand-up "wait, here's the next one" gesture) before the card. Result reveal then hold. |
| 27.93 - 34.27 | FACE, then CARD | Item 4, "/mindmap". Same. A grey ghost tag at the cut again. |
| 34.27 - 41.07 | FACE, then CARD | Item 5, "/visualcheatsheet". Same. Result held to the cut at 41.07 (the last card shows for about 4 s). |
| 41.07 - 45.16 | FACE | Outro: "... you know [which one to try?] ... " then the CTA pill appears and stays to the end. No end card, no logo, no music sting. The last frame is her still talking. |

Pattern: item shot = about 0.3-0.8 s of face (tag pill already there) + about 1 s typing + about 0.5 s result reveal + about 4 s hold on the result. The repeat is so regular that the viewer learns it by item 2 and the video feels like a list that rewards waiting.

## Caption style
- Word captions: one word at a time, bottom third at about 82% of frame height, centred, white, uppercase, extra-bold geometric sans, a soft dark drop shadow (no box, no stroke). About 0.3 s a word. Punctuation kept ("ANYTHING." with its full stop), so the caption doubles as a sentence cue. Emphasis is by pacing only, not colour or size.
- Title pill (hook): white rounded rectangle, black sentence-case semi-bold, with an emoji, at about 15-27% of frame height. Gone at 3.0 s.
- Tag pills: small white rounded rectangles at about 11% of frame height, black bold, "#N /command". One per item. Always above the card, never under the face.
- CTA pills (41-45 s): two white rounded rectangles, black text, top third of the frame: 'Follow me / comment "WIZARD"' then '(recycle emoji) share/repost for priority / IG/FB only'.
- The word captions and the pills never share a line, so text has three clear zones: top pills, middle card or face, bottom words.

## Motion graphics
- None authored. All graphics are a screen recording of ChatGPT cropped into a white rounded card, so the "motion" is the product doing the work: typing, submit, an image generating from the bottom up.
- Card enters with a very short dissolve (about 0.1-0.15 s) and no pop or scale. No transitions between items beyond the 0.13 s dissolve.
- Typing is time-compressed. Real prompts take longer; here the whole prompt lands in about 1 s.
- The card covers her face on purpose: while the result is on screen, her voice carries and her face is not competing.

## Sound, music, silence
- One voice, close mic (selfie phone), continuous speech. ffmpeg: mean level -24.2 dB, peak -2.8 dB. silencedetect (-35 dB, 0.25 s) found no gap, so there is no silence beat anywhere.
- No music bed identifiable from level data; I did not listen to it. Treat as voice-only unless the editor checks by ear.
- No sound effects visible as a pattern (card appearances do not have a clear spike in the level data at this resolution; unverified).

## Framing and camera
- Handheld phone selfie, portrait 9:16, face fills about 40% of frame height, eyes about one third from the top, warm natural light with a bright window behind (some backlight blow-out in the hook). A hand gesture crosses the lower frame often, which gives the jump cuts something to hide behind.
- The reframes at each cut are small (a few percent) and mostly change where the room sits behind her; the eye line stays at the lens.
- Tilt, loose clothing and a home setting read as "not produced". The structure is still very produced.

## Ending / CTA
- The outro is spoken, about 4 s: something like "if you want the list, comment WIZARD and I'll send ..." (captions read "LIST, COMMENT, I'LL ... SEND"). The pills repeat it for muted viewers.
- Comment-keyword CTA: the comment count (1,155 on 142.6k views, 0.8%) is high for a short, so the keyword probably did work. 3,634 reposts (2.5% of views) hint the "share/repost for priority" line also did.
- The post copy ends on the same promise in text.

## Steal for ZAB (technique, our footage)
1. **One-take reframe cuts on the number.** Film the daily "N days left" as one iPhone take, then cut on each new beat (sale attempt, call, fail) with a 3-5% punch-in or a mirror-shift, and fire a dissolve of 0.13 s (4 frames at 30 fps). It reads as a deliberate list without needing b-roll. Cuts about every 6-7 s is the number this video lives at.
2. **Tag pill on the cut, card after it.** At every cut the label ("Call 1 of 5", "Sale attempt #3", "Day 41") appears first, over the face, for 0.3-0.8 s; then the proof insert (Stripe, inbox, agent log, call recording) dissolves in over the face. Label before proof is the whole trick.
3. **Time-compress the screen, hold the result.** Type the agent prompt or the email in about 1 s (speed ramp the screen recording 4x), flash a submit highlight, slide the result in, then hold it about 4 s while the voice explains. One consistent timing shape across all items so viewers pick up the rhythm.
4. **Face goes under the card on purpose.** Put the insert card over the lower-middle of the face while the result is up. Two things never compete; her/our voice carries. For ZAB the comedy beat (a nervous face reacting) can break the rule: pop the card out for 0.5 s on a reaction, then back in.
5. **Three text zones.** Top: pills only (title pill for 3 s, then numbered tags). Bottom third at about 82%: uppercase white one-word captions with shadow, no box. Nothing sits between. Keep our brand colour for one pill type only.
6. **Promise-count hook plus the same words on screen.** A title pill that says the count and payoff while the spoken line says it too ("5 ..., learn anything" form). For ZAB: "Day 41: 3 sales calls, 0 sales" style pill for exactly 3.0 s, gone on the first cut.
7. **Comment-keyword CTA in the last 4 s**, a one-word keyword and two pills, no end card. Pick a keyword that is a joke from the series ("PANIC", "DAYS") so comments are cheap to leave and rewarding to read.
