# Cut sheet: day 01, v2

Script `script-v1`: Day 1: nothing works yet. Source `rehearsal-session.mp4` (sha256 605be9059812), 215.2 s of footage, cut to 21.80 s.

Change request that made this version: **use L3-t3**

## Take choice

| line | script | pick | by | why |
|---|---|---|---|---|
| L1 | Nothing works yet. We start anyway. | L1-t2 | model | This take reads the full line cleanly and needs no repairs. t1 opens with an 'Um' that would have to be cut. |
| L2 | Three friends. One company. We do not have a name yet. | L2-t3 | model | t1 and t3 are both complete and clean with equal scores. I chose the later take as the warmer delivery, and t2 is incomp |
| L3 | We are building it in public, one short video every day. | L3-t3 | change request | asked for in the note: use L3-t3 |
| L4 | This screen is our engine checking itself. | L4-t3 | model | t2 and t3 are both clean and score the same. I chose the later take, and t1 has a stumble ('N, N') that can't be cut. |
| L5 | Every line you see is real output from this machine. | L5-t3 | model | t1 and t3 are both clean and score the same. I chose the later take, and t2 repeats 'from this'. |
| L6 | Today the plan is simple. Run every check, then fix whatever breaks. | L6-t3 | model | t1 and t3 are both complete and clean with equal scores. I chose the later take, and t2 breaks off with 'no, sorry'. |
| L7 | What should we build next? | L7-t2 | model | t1 and t2 are both clean and score the same. I chose the later take, and t3 has 'Sorry, one more' after the line. |

Pick notes: model answered

## Cuts

| # | output time | source before | source after | level before | level after | in silence |
|---|---|---|---|---|---|---|
| 1 | 00:02.467 | 00:28.100 | 00:59.700 | -66.7 dB | -67.3 dB | yes |
| 2 | 00:06.500 | 01:03.733 | 01:32.767 | -66.5 dB | -67.1 dB | yes |
| 3 | 00:08.067 | 01:34.333 | 01:35.100 | -66.6 dB | -67.7 dB | yes |
| 4 | 00:09.800 | 01:36.833 | 02:06.667 | -67.0 dB | -67.1 dB | yes |
| 5 | 00:12.000 | 02:08.867 | 02:27.433 | -67.1 dB | -67.4 dB | yes |
| 6 | 00:14.800 | 02:30.233 | 03:01.900 | -66.9 dB | -66.7 dB | yes |
| 7 | 00:18.967 | 03:06.067 | 03:16.233 | -67.2 dB | -66.6 dB | yes |

## Removed

- 01:34.333 to 01:35.100 (source, take L3-t3): Ah.. filler or false start, pause on both sides.

## Quiet-word check

Every caption word is audible in the shipped audio: 0 lost, 0 negations lost, 0 words the transcript heard differently (sound present, locked to the script spelling).


## Zooms

Punch-ins alternate 100% and 108% on every jump cut: 00:00 100%, 00:02 108%, 00:06 100%, 00:08 108%, 00:09 100%, 00:11 108%, 00:14 100%, 00:18 108%.

## QC

| check | result | value | limit |
|---|---|---|---|
| container.size | pass | 1080x1920 | 1080x1920 |
| container.codec | pass | h264 yuv420p | h264 yuv420p |
| container.profile | pass | High | High |
| container.fps | pass | r=30/1 avg=30/1 | 30/1 |
| container.audio | pass | aac 48000 Hz 1 ch | aac 48000 |
| container.duration | pass | 21.8 | 20-45 s |
| container.bitrate | pass | 8953097 | 8-12 Mbps |
| container.proxy | pass | 1701397 bytes, 480x854 | 4000000 bytes |
| container.watermark | pass | 12 corner reads clean | none |
| cuts.silence | pass | 7/7 in silence | all |
| cuts.word | pass | 0 cuts inside a word | 0 |
| cuts.dead_air | pass | longest 0.07 s | < 0.6 s |
| cuts.end_hold | pass | 1.47 | <= 2.0 s |
| cuts.black | pass | 0 black runs | 0 |
| cuts.freeze | pass | 0 freezes | 0 |
| rhythm.visual | pass | longest still stretch 3.17 s over 59 changes | <= 4.0 s |
| cuts.repeat | pass | max segment text similarity 0.42; lines with more than one take: none | <= 0.80, one take per line |
| captions.wer | pass | 0.00% (0 of 62 words) | <= 2% |
| captions.offset | pass | median 7 ms, p95 17 ms over 62 words | median <= 80 ms, p95 <= 200 ms |
| captions.onset | pass | median 5 ms, p95 10 ms over 13 onsets | median <= 80 ms, p95 <= 200 ms |
| captions.cues | pass | 62 cues, 0 zero-length, 0 out of order | 0 |
| captions.last_sentence | pass | what should we build next | what should we build next |
| captions.vtt | pass | 20 blocks, 0 differ | same as the cues |
| captions.schedule | pass | 20 chunks, 62 words | 62 words |
| captions.no_overlap | pass | 0 overlaps; latest arrival 200 ms after its first word | 0 overlaps |
| captions.late | pass | 200 ms | <= 250 ms |
| captions.safe_zone | pass | 20/20 frames inside x[120, 780] y[1000, 1248]; 0 with no caption | all |
| captions.lines | pass | max 2 rows | <= 2 |
| captions.contrast | pass | worst 4.71:1 at t=8.18 | >= 4.5:1 |
| captions.no_overlap_frames | pass | 19/19 clean (median text 9720 px) | all |
| captions.font | pass | brand 64 px, tallest one-line text 62 px | >= 56 px |
| captions.ocr | pass | 20/20 chunks read back at 70% or better; 0 with stray text | >= 85% of chunks, 0 with stray text |
| hook.words | pass | 6 | <= 7 |
| hook.visible | pass | {'0.55': 1.0, '1.0': 1.0, '1.5': 1.0} | match >= 0.70 |
| hook.first_word | pass | 0.235 | <= 0.4 s |
| hook.day_label | pass | DAY 01 | DAY 01 |
| hook.first_frame_content | pass | 10.8 | >= 8 |
| hook.first_frame | pass | p=0.79 | >= 0.5 |
| ending.question | pass | What should we build next? | What should we build next? |
| ending.no_begging | pass | clean | none |
| audio.loudness | pass | -14.0 LUFS | -14 +/- 1 |
| audio.true_peak | pass | -1.4 dBTP | <= -1.0 |
| audio.lra | pass | 1.4 | reported |
| truth.negation | pass | 0 lost | 0 |
| truth.quiet_words | pass | 0 lost, 0 misheard by the transcript only | 0 unresolved |
| truth.removed_words | pass | 63 spoken words examined, 0 problems | 0 |
| rules.publish_scan | pass | 26 files scanned, 0 hits | 0 |
| rules.promise | pass | 0 hits | 0 |
| rules.price | pass | 0 hits | 0 |
| rules.name | pass | 0 hits | 0 |
| rules.other_business | pass | rehearsal: no person, no such name in text or frames | no such name |
| rules.consent | pass | rehearsal footage holds no person | written permission on the ticket |
| rules.staged | pass | a rehearsal is staged by design and is marked not postable; 7/7 script | not postable |
| rules.ai_person | pass | p=0.14 | < 0.5 |
| sensitive.hits | pass | 0 unmasked, 0 masked over 44 frames (44 OCR'd, 8 Jev-checked) | 0 |
| sensitive.file | pass | 0f59dd9685ff | 0f59dd9685ff |
| sensitive.coverage | pass | 44 of 44 frames OCR'd; at least 41 needed | all frames |
| sensitive.jev | pass | 8 of 8 frames; 8 frames, highest p(secret) 0.26 | ran on all |
| sensitive.excerpts | pass | 0 residual hits over 43 frames (43 OCR'd, 8 Jev) | 0 residual, full coverage |
| sensitive.human_tick | HUMAN | pending: no ledger given | approval in the gate ledger for this exact video |

## Rights

Rights: inputs assets/raw/day-01/rehearsal-session.mp4, assets/raw/day-01/script.json; source internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech); licence internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded; scope not postable: internal rehearsal, review and QC proof only; AI: synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person.

## Shot list for the phone version

- Rehearsal: terminal replay of real engine output; replace with the phone shot list from P3 when a person films.
