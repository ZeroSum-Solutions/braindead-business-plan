# Anthropic, "Introducing Claude Code"

Study only. Local copy: `../media/AJpK3YTTKZ4.mp4` (git-ignored). Do not republish or re-upload. We copy techniques, not content.

## Source and real metadata (yt-dlp, pulled 2026-11-19)
- URL: https://www.youtube.com/watch?v=AJpK3YTTKZ4
- Channel: Anthropic (845,000 subscribers at pull time). Uploaded 2025-02-24. Duration 234 s (234.1 s).
- Views 982,869. Likes 20,892 (2.1%). Comments 1,600. (The brief said 982,859 views; the live pull is slightly higher.)
- Picture: 1920x1080, 24 fps (23.976), VP9. Audio AAC stereo 44.1 kHz.
- Creator chapters (from the upload): 0:00 Introduction, 0:24 Exploring the codebase, 0:51 Codebase analysis, 1:15 Implementing chat history, 2:27 Adding automated tests, 3:05 Building and debugging, 3:27 Commit and push to GitHub.
- Transcript: none. YouTube returned HTTP 429 on every caption fetch (yt-dlp three tries, watch script, `--no-whisper`). This breakdown is frames plus audio levels only. I did not hear the words, so no quote is claimed. The on-screen terminal text, the chapters and the description give the story.
- Method: ffmpeg scene detection at 0.3, 0.2 and 0.1; contact sheets (every 8 s and one frame per cut); hook frames at 0, 1, 2, 3 and 5 s; ffmpeg volumedetect, silencedetect and per-5-s RMS.
- Key frames (8, all under 50 KB): `frames/introducing-claude-code-AJpK3YTTKZ4/` (0, 3, 8, 20, 40, 64, 106, 233 s).

## What kind of video this is
A product launch demo built as a talking-heads-plus-screen cutback. Two Anthropic engineers sit at one desk with a laptop. Their on-camera lines are cut against a long screen recording of the product doing one real job (add chat history to a customer-support app, write tests, fix a build error, commit and push). The screen recording is the proof. The faces are the story and the pacing.

## Hook, first 3 s
- Words: not verified (no transcript). Both people are already mid-conversation: the man speaks and gestures, the woman looks at him and reacts. At 0 s her eyes are closed in a half-blink, at 2 to 3 s she is looking at him smiling.
- Visual: a static wide two-shot, warm wood-slat wall, laptop between them, a small red pixel-creature toy on the desk (Claude's mascot as a prop). No logo, no title card, no caption, no music sting. A very slow digital push-in (people are visibly larger at 3 s than at 0 s).
- Audio: voice from frame 0, about -18.7 dB RMS. No fade-in.
- Read: it is a calm "two colleagues talk" open. Not a hook for a cold viewer by itself; it leans on the Anthropic name and on human warmth. First visual change is a cut to the man in close-up at 6.7 s. Lesson: the open is a face already in motion, no ceremony.

## Structure, beat by beat (cut times are measured; labels are from frames and chapters)
| t (s) | Beat |
|---|---|
| 0 - 6.7 | Wide two-shot, slow push-in. Intro talk. |
| 6.7 - 8.0 | Man close-up (cutaway). |
| 8.0 - 9.9 | Woman close-up (cutaway). |
| 9.9 - 14.8 | Back to wide two-shot. |
| 14.8 - 17.6 | Man close-up. |
| 17.6 - 19.0 | Wide two-shot. |
| 19.0 - 25.0 | First screen: terminal window on a cream field, zoomed so only the top-left corner shows. A bordered welcome box types in "Welcome to the Claude ..." with an orange asterisk. Brand colours on the screen. |
| 25.0 - 29.7 | Wide two-shot (chapter "Exploring the codebase" starts at 24 s). |
| 29.7 - 31.6 | Man close-up. |
| 31.6 - 38.5 | Screen on coral: a Finder window with a project folder, cursor moving. A macOS context menu is open. |
| 38.5 - 46.3 | Screen: fresh shell prompt ("Last login ... customer-support-agent %") floating on coral over the Finder window, cursor visible. |
| 46.3 - 50.9 | Wide two-shot. |
| 50.9 - 98.5 | Longest take (47.5 s). Terminal on coral. User types "explain to me this project structure". The agent runs "Task" sub-steps, reads files, streams a summary. A small caption fades in at the bottom, "Responses accelerated for demo viewing purposes" (faint at 62 s, full at 64 s). Inside this take there are many fast UI changes (the 0.1 threshold fires 71 to 77 s), but they are scrolls and zooms of the recording, not edits. |
| 98.5 - 123.5 | Second long screen take (25 s). Chat-history task: the agent reads files, edits code, shows a green and red diff. A "Cooking ... esc to interrupt" status line is visible. |
| 123.5 - 125.8 | Man close-up (reaction). |
| 125.8 - 129.3 | Terminal summary of the change. |
| 129.3 - 130.6 | Wide two-shot. |
| 130.6 - 147.7 | Result: the finished web app on white, cursor clicking "New Chat" (13 to 17 s long). |
| 147.7 - 149.9 | Woman close-up (chapter "Adding automated tests" at 147 s). |
| 149.9 - 162.9 | Terminal on coral: the agent proposes `npm install` of Jest and asks permission (Yes / No box). |
| 162.9 - 164.2 | Woman close-up, thoughtful. |
| 164.2 - 177.8 | Terminal: writes `jest.config`, edits `package.json`, test run shows failures. |
| 177.8 - 178.9 | Woman close-up. |
| 178.9 - 185.6 | Terminal: summary of the new tests. Brief silence of 0.5 s at 184.1 to 184.6 s (the only silence). |
| 185.6 - 188.6 | Woman close-up (chapter "Building and debugging" at 185 s). |
| 188.6 - 201.5 | Terminal: build error, the agent finds a type mismatch and edits it (green and red lines). |
| 201.5 - 202.9 | Woman close-up. |
| 202.9 - 208.3 | Terminal: fixing the type. |
| 208.3 - 212.1 | Wide two-shot (chapter "Commit and push" at 207 s). |
| 212.1 - 224.1 | Terminal: `git commit` message and `git push origin main`, with a permission box. |
| 224.1 - 226.9 | Man close-up, laughing (eyes shut). |
| 226.9 - 229.0 | Wide two-shot, both smiling. |
| 229.0 - 234.1 | End card: the Claude asterisk mark and wordmark on cream. Voice level falls to about -30 dB in the last 5 s. No black fade. |

Pattern: a "three-beat cycle" repeats. Talk (wide), cut in (close-up reaction, 1 to 3 s), screen proof (12 to 47 s), back to a reaction. The presenters are never on screen while the terminal is doing the actual work. The voice carries on over the cut.

## Shot count and rhythm
- Cuts at threshold 0.3: 32. At 0.2: 35. At 0.1: 95 (mostly the screen recording scrolling, zooming and re-laying out, not edits).
- Shots at 0.3: 33. Average shot 234.1 / 33 = 7.1 s. Median 4.7 s. Shortest 1.1 s. Longest 47.5 s (terminal), then 25.0 s (terminal), 17.1 s (app result).
- Two shot lengths, in two jobs. Person shots: 1.1 to 6.7 s, usually 1.1 to 2.8 s for a reaction cutaway. Screen shots: 12 to 47 s, held so the viewer can follow the work. First 51 s average 4.25 s per shot (12 shots), then slower.
- The cut rate is steady, not accelerating. Energy comes from the face cutaways.

## Caption style
- No captions on speech. No karaoke or word-by-word text.
- One functional disclosure line, bottom centre: "Responses accelerated for demo viewing purposes". Small, sentence case, white (about 80% opacity) humanist sans on the coral field, fades in over about 2 s. It is a legal and honesty note, and it also builds trust.
- Everything else readable is real UI text: the terminal is white on black in a monospace font, with an orange asterisk and a boxed welcome prompt. Diffs use red and green line fills. No emphasis colour was added by the editor.

## Motion graphics
- Almost none that is graphic. The motion is staged screen capture.
- Screen windows float as cards with soft drop shadows on a flat colour field: coral (about #DE6A50) for the long demo, cream for the opening terminal and the end card. A Finder window sits behind the terminal as a second layer.
- Digital zoom and crop: the first terminal shot is a punched-in corner view, then the layout pulls out to the whole window.
- Cursor kept visible and large; clicks are shown.
- The recording is sped up (disclosed) so typing and agent steps finish quickly.
- End card: asterisk mark plus serif wordmark on cream, static.

## Sound, music, silence
- Voice throughout. Per-5-s RMS stays between about -17 and -23 dB for the whole film (mean -19.6 dB, peak -0.5 dB). No obvious music bed, no big swells and no sound effects in the level data. I could not isolate stems, so a quiet music bed is not ruled out.
- Silence: only one gap over 0.5 s, 0.52 s at 184.1 to 184.6 s. A dip to about -28.5 dB at 180 to 185 s and about -30.7 dB at the end.
- The audio is continuous across cuts (voice under the screen shots), which glues the film.

## Framing and camera
- Locked-off tripod camera, two framings: wide two-shot (people at the desk, laptop and toy centred) and single close-ups with shallow depth of field. Camera at eye level. Warm, soft window light. The wood wall and the red toy give a recognisable set.
- The two-shot has a slow digital push-in. Close-ups are a little off-centre with the eyeline toward the other person.
- Screen shots are flat 16:9 and untouched; the text is large enough to read at the phone's width only at the bigger moments, so the voice does the explaining.

## Ending and CTA
- No spoken CTA I can verify (no transcript). Last on-camera beat is a warm laugh and a smile at 224 to 229 s, then the logo card from 229 s with no URL and no button. The CTA lives in the description and the title ("limited research preview"). The ending is the brand mark held 5 s.

## Steal for ZAB (daily founder countdown, real phone footage, comedy of nerves)
1. Talk, cut-in, proof, cut-in loop. Hold the founder's nervous face for 1 to 3 s as a reaction cutaway between longer proof shots (a phone screen, the agent working). The 1.1 to 2.8 s cutaways are the rhythm. In our edit: a 1.5 s close-up of the founder's blink or wince every 6 to 12 s, with the voice-over running underneath.
2. Honest speed-up disclosure line. "Responses accelerated for demo viewing purposes" is a small bottom-centre caption that fades in. Use the same trick for jokes: "Founder calm: not real time", "Countdown shown 40x speed". Deadpan small text beats big text for comedy of nerves, and it keeps our claims honest.
3. Colour field behind floating windows. The long demo sits on one solid colour with soft-shadow windows and a visible cursor. Use one solid brand colour behind phone screen recordings (the agent inbox, the draft reply) with a floating rounded phone frame, so the real footage looks designed without any extra shoot.
4. Punch-in to the corner, then pull out. The first terminal shot starts zoomed onto the top-left, then reveals the whole window. For ZAB: start a screen recording at 180% on the one line that matters (the draft or the countdown number), then ease out to the full phone.
5. Hold the proof take long, cut the faces short. Screen takes of 12 to 47 s with a single voice carrying them. For us: let one real phone take run 10 to 20 s with the voice-over, and break it only with reaction cutaways, not with new B-roll. Fewer assets, less fatigue.
6. Prop as a series mascot. The small red toy sits in every wide shot. A recurring object (a mug, a cheap desk clock) in the same spot every episode is free branding and a motion-designer anchor for the countdown overlay.
7. Do not copy: the 0 to 3 s has no hook line on screen and no countdown, and the ending has no CTA. For the daily series, the countdown number and one line must appear in the first second, and the last second needs "see you tomorrow" or the next number.
