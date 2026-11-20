# Greg Isenberg, "How to 10x your Claude with 4 .md files" (YouTube Short)

Study only. Local media file (git-ignored): `media/ovLAIhbk3ek.mp4`. Do not republish. We reuse techniques, not content.

## Source and real metadata (yt-dlp, pulled 2026-11-19)
| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=ovLAIhbk3ek |
| Creator | Greg Isenberg (745,000 subscribers) |
| Views / likes / comments | 845,780 / 39,265 / 255 |
| Uploaded | 2026-03-31 |
| Duration | 46.7 s (container); 24 fps; 608x1080 (9:16); AV1 + Opus |
| Why it is in the set | About 48x the median of his last 40 Shorts (17,500 views). AI-field tutorial, not a build log. |
| Origin | A cut-down of a long podcast episode (description: a guest walks through agent loops, context files, memory, skills). The short is a re-edit, so it is built to carry meaning with no outside context. |
| Transcript | NOT available. YouTube returned HTTP 429 on every caption pull (yt-dlp and the watch script, `--no-whisper`, 5 tries over ~4 min). Everything below comes from frames, scene detection and audio analysis. Spoken words are not quoted; only on-screen text is. |

## Verdict in one line
It is not a screen recording. About 85% of the runtime is a rendered, tactile 3D-look motion-graphics explainer, with three 2-second talking-head inserts used as "breath" cuts. The graphics carry the tutorial, so it works muted.

## Hook, 0 to 3 s
- Words on screen: "Why would you ..." in a bold-italic serif. "Why" is teal (accent), "would you" is near-black, each word drops in on a staggered baseline (so the phrase steps down-left).
- Visual: warm off-white paper background, a coral 12-arm "creature" with two dot eyes at centre, soft drop shadow, 3D/clay feel.
- Motion: at ~1.0 s the text is already in; at ~1.5 s the creature shrinks and the frame dissolves into a faint grey diagram grid (circles, node lines) as the camera pulls back; by ~2.5 s long tentacles grow from the creature and grab dark glossy orbs labelled "Writing" and "Transcribing"; by 3 s more tentacles reach out ("Automation, Systems, Workflow, Strategy").
- Reading: question opener ("Why would you [limit your AI to X]?") plus a visual of the small tasks versus the big ones. The hook is a character doing something, not a face saying something. No talking head until 4.4 s.
- Frames: `t00_2.jpg`, `t01_0.jpg`, `t02_0.jpg`, `t03_0.jpg`.

## Structure, beat by beat (timestamps from scene detection and frame review)
| Time | Beat | What you see |
|---|---|---|
| 0.0-4.4 | Hook: the problem | Creature + question title, tentacles pull in small-task orbs, then big ones (automation, systems, workflow, strategy). |
| 4.4-6.4 | Promise: "4 files" | Split stack: four file chips (Agents.md, Context.md, Memory.md, Skills.md) pop in at the top, speaker in the bottom half. First face, 2 s. |
| 6.4-9.8 | File 1 intro | One chip (Agents.md) grows into a dark document card; text lines "type" in, filename pill stays centred on the card. |
| 9.8-15.2 | File 1 explained | Avatar icons fly in and out; a green card builds with label bars "What you do / How you sound / How you work". |
| 15.2-22.2 | Proof: file in use | A chat-box UI (styled like a Claude prompt bar) types "Write a LinkedIn post about AI". A dotted line plus a coral burst shows Agents.md being "referenced"; "Referencing agents.md..." appears. Then Context.md builds a card (Brand details, Ideal customer profile, Decision factors, Buying triggers). |
| 22.2-24.5 | Face beat 2 | Talking head with word-by-word caption: "feeding / context / alone / isn't / enough". A pivot line: setup is not enough, skills are next. |
| 24.5-36.1 | Files 3 and memory demo | A drawer cabinet fills with skill chips (Critical Thinking, First Principles, Short answers, Structured, Step by Step); then a second prompt "Stop signing emails with 'cheers'", reply "Understood, won't use it again. Logging in Memory.md". The typed words fly along a dotted path into the Memory.md chip. This is the best single beat: cause (user correction) to effect (saved) shown as one moving object. |
| 36.1-42.8 | File 4: Skills.md | Skills.md chip becomes a card "research a competitor" with a flow: Identify, Analyze, Break down, Summarize. A coral spark runs through each node, ending in a coral burst and bars. |
| 42.8-44.8 | Face beat 3 | Talking head, caption "how you can turn a four hour task ...". The payoff claim, spoken, in 2 s. |
| 44.8-46.7 | Close | The prompt bar types "Apply everything we've set up." with all four files linked to it by dotted lines. Hard stop on this image. No CTA, no outro. |

## Shot count and rhythm
- Hard cuts (ffmpeg scene > 0.3): 8, so 9 shots. Cut times: 4.42, 6.42, 15.21, 22.21, 24.54, 36.13, 42.79, 44.83.
- Shot lengths (s): 4.42, 2.00, 8.79, 7.00, 2.33, 11.58, 6.67, 2.04, 1.88. Average 5.19 s, median 4.42 s, longest 11.58 s, shortest 1.88 s.
- The true edit rate is higher. Inside the long graphic shots, objects morph into each other without a cut (chip becomes card, card becomes prompt bar). A lower scene threshold finds these beats at about 1.8, 9.8, 11.8, 18.2, 20.4, 26.7, 33.0 s. So the viewer gets a new visual event about every 2.7 s (about 17 beats in 47 s), while the file has few hard cuts.
- Shape: long graphic run, short face, long graphic run, short face, long graphic run, short face, last graphic. Faces arrive at 4.4, 22.2 and 42.8 s, each about 2 s, each on a "turn" in the argument. Graphics are the explanation; faces are the emphasis.

## Caption style
- Not the standard bottom-third creator caption. No full transcript captions at all.
- Face beats only: a few key words, one at a time, accumulating (not replacing). Heavy bold-italic serif, lowercase, white with one teal word for emphasis ("context", "task"). Words stack with offset baselines and mixed sizes (the key word is larger). Placed upper-left over the shelves and, for the last words, lower-right. The words move, they do not sit in a bar.
- Graphic beats: the text is part of the art (serif labels on pills and cards, same family as the captions). The typed prompt text carries one teal italic word for emphasis ("signing emails", "Apply everything"). One font family for everything gives a single brand feel.
- Frame: `t23_5.jpg`.

## Motion graphics
- Look: paper off-white with a faint grid, forest-green glossy cards and pills, coral accent, soft long shadows, a slight depth-of-field blur on moving objects. Reads as tactile 3D but is flat-lit.
- A mascot (coral 12-arm creature with eyes) opens the video and returns as a burst/spark whenever an action happens ("the AI is reading this file").
- Technique list: type-on text inside pills; chip to card morphs (pill grows into a document, label stays centred); dotted connector lines that draw on; sparks travelling along a flow; text that peels off the prompt box and travels along a path into a file; motion blur on fast moves; bouncy overshoot on pop-ins.
- UI mimicry: the chat bar is a real-looking prompt bar ("Sonnet 4.6" label, send arrow). This borrows trust from the real product UI without recording a screen.
- Frames: `t05_0.jpg` (split stack), `t16_0.jpg` (prompt bar mid-blur), `t45_5.jpg` (end).

## Sound, music, silence (from audio analysis, not by ear)
- Continuous voice-over from start to end. No gap longer than 0.25 s below -35 dB (ffmpeg silencedetect found none). So there is no silence beat used; pace is driven by speech.
- Loudness: mean -20.5 dB, peak -0.8 dB. Voice is loudest at the face beats and quieter under the graphic beats.
- Spectrogram shows no sustained music bed. It shows a few broadband transients (about 14, 16.5, 32 and 36.4 s) that line up with graphic section changes, which look like whoosh or hit effects. Treat this as a likely read; I did not listen.
- Voice over the opening 4.4 s runs while no face is on screen, so the hook is voice plus graphic.

## Framing and camera
- Format: 9:16, 608x1080. Talking head is a locked-off medium close-up: head and shoulders, shelf background with warm practical lights, a large studio mic in the lower right foreground, no handheld movement, no punch-in. Looks like a podcast video cropped to vertical.
- During the first face beat the frame is a split stack: graphic on top 45%, face on bottom 55%.
- The "camera" in graphic scenes is virtual: pull-back on the hook, push-in on cards, rack-focus blur.

## Ending / CTA
- None. No on-screen follow, no spoken ask visible, no end card. The last 1.9 s is the "Apply everything we've set up." prompt with four files plugged in. The close is a payoff image, so it also works as a loop point to the hook.

## Steal for ZAB (daily founder countdown series, real phone footage, comedy of nerves)
1. **Question-plus-object hook, no face for the first 4 s.** Open with a staggered serif question ("Why would you ...") over one animated object, and let the voice-over run. For us: the object is a countdown number or a nervous-sweat doodle; the face shows up at about 4 s. Hook words in the first 1 s, first change by 1.5 s, new object by 2.5 s.
2. **Three face "breath" cuts of about 2 s on the turns.** Put real phone footage only where the argument turns (setup, pivot, payoff), and run graphics between them. For us: the founder's face lands on the day number, the joke turn and the payoff line. Quick to edit, and it keeps the footage honest without a long talking head.
3. **One-family kinetic captions on key words only.** Lowercase bold-italic serif, one teal accent word per phrase, words accumulate with offset baselines, not a bottom-third bar. For us: Motion Designer builds one caption template (font, accent colour, offset stack) and Video Editor applies it to the 3-5 words per video that carry the joke or the number. Do not caption everything.
4. **Show cause to effect as one moving object.** The "cheers" correction flows as flying text into Memory.md. For us: a nervous thought flies into a "to-do" chip; the day counter ticks down with the failure attached; a rejection email slides into a "lessons.md" pill. One object, one path, one idea per beat.
5. **Chip-to-card morph as the explainer unit.** A pill grows into a card, contents type in, the label stays centred. It makes a list feel built, not shown. For us: the day chip ("Day 23") grows into a card with the three numbers (spend, users, revenue). Reuse the same morph every day so the series gets a recognisable motion signature.
6. **Hard stop on the payoff image, no CTA outro.** Cut on the final prompt (here "Apply everything we've set up.") at 46.7 s and let the loop point do the work. For us: end on the next-day number with the nerves joke, not a "follow me" card. Test one CTA variant against it before we lock the pattern.
7. **Cut-rate budget.** Aim for a new visual event every 2.5-3 s with only about 8 hard cuts per 47 s; the rest are morphs. This is cheap for Motion Designer (one scene, many state changes) and avoids jump-cut fatigue in real footage.

Caveats for the bots: this is a podcast clip re-edited into a graphic explainer, and the mascot and green/coral look belong to the creator. Copy the structure and the motion grammar only. Our own palette, typeface and characters must come from our design contract. I could not confirm the spoken script or the music. Re-pull captions later (the 429 clears) before quoting any line.

## Files
- Frames (8, each under 40 KB): `isenberg-4-md-files-ovLAIhbk3ek-frames/` (`t00_2`, `t01_0`, `t02_0`, `t03_0`, `t05_0`, `t16_0`, `t23_5`, `t45_5`).
- Source video and info JSON: `../media/ovLAIhbk3ek.mp4`, `../media/ovLAIhbk3ek.info.json` (git-ignored).
