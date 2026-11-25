# Cut sheet: day 01, v2

Script `script-v1`: Day 1: 56 days left. Source `phone-assembled-day01.mp4` (sha256 e13468e0a8d6), 50.9 s of footage, cut to 26.90 s.

Change request that made this version: **tighten the opening to under 3 s and end on the question card**

## Take choice

| line | script | pick | by | why |
|---|---|---|---|---|
| L1 | Oh my gosh, that was... | L1-t1 | model | This is the only take, and it is complete and clean with no repairs. |
| L2 | Terrible. | L2-t1 | model | This is the only take, and it is complete and clean. |
| L3 | 58 days to build a company that lets anyone build a business from nothing. | L3-t1 | model | This is the only take, and it reads the full line with no repairs. |
| L4 | I'm not really good at calls. I'm worse in person. | L4-t1 | model | This is the only take, and it is complete and clean. |
| L5 | Man, wish me luck. | L5-t1 | model | This is the only take, and it is complete and clean. |
| L6 | Oh, man, I need help. I need some professional help, probably. If this happens, it's gonna be a miracle, basically. But, yeah, we'll see. We'll see. | L6-t1 | model | This is the only take, and it is complete, clean and the loudest. |
| L7 | You want to direct our social media campaign? Yeah. | L7-t1 | model | This is the only take, and it is complete; the one extra word needs a trim. |

Pick notes: model answered

## Cuts

| # | output time | source before | source after | level before | level after | in silence |
|---|---|---|---|---|---|---|
| 1 | 00:01.200 | 00:39.567 | 00:40.033 | -48.5 dB | -55.4 dB | yes |
| 2 | 00:02.167 | 00:41.000 | 00:41.800 | -48.5 dB | -55.3 dB | yes |
| 3 | 00:02.900 | 00:42.533 | 00:09.933 | -49.5 dB | -51.8 dB | yes |
| 4 | 00:04.567 | 00:11.600 | 00:11.667 | -49.9 dB | -48.0 dB | yes |
| 5 | 00:08.033 | 00:15.133 | 00:28.700 | -52.2 dB | -32.3 dB | NO |
| 6 | 00:12.067 | 00:32.733 | 00:35.700 | -49.3 dB | -52.2 dB | yes |
| 7 | 00:12.733 | 00:36.367 | 00:36.600 | -40.8 dB | -50.4 dB | NO |
| 8 | 00:13.733 | 00:37.600 | 00:42.700 | -59.9 dB | -51.0 dB | yes |
| 9 | 00:19.300 | 00:48.267 | 00:48.533 | -52.7 dB | -52.9 dB | yes |
| 10 | 00:22.033 | 00:51.267 | 00:18.367 | -120.0 dB | -48.6 dB | yes |

## Removed

- 00:39.567 to 00:40.033 (source, take L1-t1): pause 0.78 s kept as 0.16 s. dead air trimmed.
- 00:11.600 to 00:11.667 (source, take L3-t1): pause 0.78 s kept as 0.30 s. dead air trimmed.
- 00:36.367 to 00:36.600 (source, take L5-t1): pause 0.48 s kept as 0.30 s. dead air trimmed.
- 00:48.267 to 00:48.533 (source, take L6-t1): pause 0.64 s kept as 0.30 s. dead air trimmed.
- 00:22.140 to 00:22.380 (source, take L7-t1): Yeah.. repeat after the last kept word.

## Quiet-word check

Every caption word is audible in the shipped audio: 0 lost, 0 negations lost, 3 words the transcript heard differently (sound present, locked to the script spelling).

- 00:18.073 caption `gonna`: sound present (-1.4 dB re speech), transcript differs.
- 00:20.447 caption `we'll`: sound present (-1.0 dB re speech), transcript differs.
- 00:20.687 caption `see.`: sound present (0.9 dB re speech), transcript differs.

## Zooms

Punch-ins alternate 100% and 108% on every jump cut: 00:00 100%, 00:01 108%, 00:02 100%, 00:02 108%, 00:04 100%, 00:08 108%, 00:12 100%, 00:12 108%, 00:13 100%, 00:19 108%, 00:22 100%.

## QC

| check | result | value | limit |
|---|---|---|---|
| container.size | pass | 1080x1920 | 1080x1920 |
| container.codec | pass | h264 yuv420p | h264 yuv420p |
| container.profile | pass | High | High |
| container.fps | pass | r=30/1 avg=30/1 | 30/1 |
| container.audio | pass | aac 48000 Hz 1 ch | aac 48000 |
| container.duration | pass | 26.85 | 20-45 s |
| container.bitrate | pass | 9089559 | 8-12 Mbps |
| container.proxy | pass | 2175299 bytes, 480x854 | 4000000 bytes |
| container.watermark | pass | 19 corner and full-frame reads clean | none |
| cuts.silence | FAIL | 8/10 in silence | all |
| cuts.word | pass | 0 cuts inside a word | 0 |
| cuts.dead_air | pass | longest 0.09 s | < 0.6 s |
| cuts.end_hold | pass | 1.48 | <= 2.0 s |
| cuts.black | pass | 0 black runs | 0 |
| cuts.freeze | pass | 0 freezes | 0 |
| rhythm.visual | FAIL | longest still stretch 4.17 s over 60 changes | <= 4.0 s |
| cuts.repeat | pass | max segment text similarity 0.34; lines with more than one take: none | <= 0.80, one take per line |
| captions.wer | FAIL | 5.80% (4 of 69 words) | <= 2% |
| captions.offset | pass | median 7 ms, p95 91 ms over 66 words | median <= 80 ms, p95 <= 200 ms |
| captions.onset | FAIL | median 9900 ms, p95 0 ms over 0 onsets | median <= 80 ms, p95 <= 200 ms |
| captions.cues | pass | 69 cues, 0 zero-length, 0 out of order | 0 |
| captions.last_sentence | pass | you want to direct our social media campaign yeah | you want to direct our social media campaign yeah |
| captions.vtt | pass | 23 blocks, 0 differ | same as the cues |
| captions.schedule | pass | 23 chunks, 69 words | 69 words |
| captions.no_overlap | pass | 0 overlaps; latest arrival 200 ms after its first word | 0 overlaps |
| captions.late | pass | 200 ms | <= 250 ms |
| captions.safe_zone | FAIL | 19/23 frames inside x[120, 780] y[1000, 1248]; 1 with no caption | all |
| captions.lines | pass | max 2 rows | <= 2 |
| captions.contrast | FAIL | worst 5.09:1 at t=23.817 | >= 4.5:1 |
| captions.no_overlap_frames | FAIL | 19/22 clean (median text 10488 px) | all |
| captions.font | pass | brand 64 px, tallest one-line text 314 px | >= 56 px |
| captions.ocr | FAIL | 19/23 chunks read back at 70% or better; 4 with stray text | >= 85% of chunks, 0 with stray text |
| hook.words | pass | 6 | <= 7 |
| hook.visible | pass | {'0.55': 1.0, '1.0': 0.85, '1.5': 0.98} | match >= 0.70 |
| hook.first_word | pass | 0.26 | <= 0.4 s |
| hook.day_label | FAIL | A | A | A | A | DAY 01 |
| hook.day_label_loose | FAIL | no read finds the label | DAY 01 |
| hook.first_frame_content | pass | 22.6 | >= 8 |
| hook.first_frame | HUMAN | not asked: local-only pack, no frame left this Mac | a person looks at the first frame |
| ending.question | FAIL | ~ VAN T Ul You want to direct our social aA, | You want to direct our social media campaign? Yeah. |
| ending.no_begging | pass | clean | none |
| audio.loudness | pass | -15.0 LUFS | -14 +/- 1 |
| audio.true_peak | pass | -1.5 dBTP | <= -1.0 |
| audio.lra | pass | 3.0 | reported |
| truth.negation | pass | 0 lost | 0 |
| truth.quiet_words | pass | 0 lost, 3 misheard by the transcript only | 0 unresolved |
| truth.removed_words | pass | 70 spoken words examined, 0 problems | 0 |
| rules.publish_scan | pass | 28 files scanned, 0 hits | 0 |
| rules.promise | pass | 0 hits | 0 |
| rules.price | pass | 0 hits | 0 |
| rules.name | pass | 0 hits | 0 |
| rules.other_business | HUMAN | real footage: a person checks | no such name |
| rules.consent | HUMAN | consent not recorded | written permission on the ticket |
| rules.staged | HUMAN | 7/7 script lines carry an evidence_ref; a person checks the day log | day log traced by a person |
| rules.ai_person | HUMAN | not asked: local-only pack, no frame left this Mac | a person looks at the cut |
| sensitive.hits | pass | 0 unmasked, 0 masked over 54 frames (54 OCR'd, 0 Jev-checked) | 0 |
| sensitive.file | pass | a3cc85fb0a03 | a3cc85fb0a03 |
| sensitive.coverage | pass | 54 of 54 frames OCR'd; at least 51 needed | all frames |
| sensitive.jev | pass | 0 of 0 frames; not asked: local-only run, no frame left this Mac; a pe | ran on all |
| sensitive.excerpts | pass | 0 residual hits over 52 frames (52 OCR'd, 0 Jev) | 0 residual, full coverage |
| sensitive.human_tick | HUMAN | pending: no ledger given | approval in the gate ledger for this exact video |

## Rights

Rights: inputs assets/raw/day-01/phone-assembled-day01.mp4, assets/raw/day-01/script.json; source team member phone footage; licence owned by ZeroSum Solutions; speaker consent NOT recorded; scope not postable until the speaker's consent is recorded in source.json (cut swap-footage --consent <ticket>); no AI-generated material.

## Shot list for the phone version

- Real phone footage, edit-B segments in recorded order; no lead-identifying lines; Meagan and Alex appear in IMG_0285 and IMG_0286 (consent pending).
