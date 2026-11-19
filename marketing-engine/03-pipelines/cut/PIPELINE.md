# cut

Footage in, a review pack out. A person reviews and posts; the engine never does (BRIEF rule 6). Every version is a new
folder: `07-outputs/acceptance-01/dayNN/vN/`. A finished version is never overwritten.

## Commands

    bin/engine cut run --day 01 [--no-model]           v1: ingest, transcribe, choose takes, cut, render, QC, pack
    bin/engine cut revise --day 01 --note "restore the word at 00:12"   v2 from a change request (v1 untouched)
    bin/engine cut replay --day 01 [--version N]       rebuild the EDL from inputs.json, no model call, compare
    bin/engine cut swap-footage <clip> --day 01 --script script.json --consent <ticket>   phone footage in, one command
    bin/engine cut status --day 01                     latest version, manifest check, QC result
    bin/engine cut seeded --day 01                     seeded tests: lost negation, planted secret frame, planted product name
    bin/engine cut recover --day 01                    kill a render mid-job, replay, one canonical file
    bin/engine cut approval-demo --day 01              an approval of v1 fails on v2 (rehearsal gate store)
    bin/engine cut rehearsal --day 01                  build the internal rehearsal footage

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 ingest | ffprobe, ffmpeg, sha256 | `assets/raw/day-NN/source.json`, footage, `script.json` | `ingest.json`, 48 kHz and 16 kHz audio | engine | none (internal) |
| 2 transcribe | whisper-cli large-v3-turbo (says what), CTC forced alignment with open-weights wav2vec2-base-960h through `uv --with torch --with transformers` (says when; CPU, no network after the first model download), 10 ms loudness curve (snap and fallback) | 16 kHz audio, lexicon prompt | word times (cached by source hash) | engine | none |
| 3 takes | `takes.py`; Opus 5.5 high through `claude -p` (score fallback) | words, script lines | take pick and reason per line in `inputs.json` | editor | none |
| 4 edl | `edl.py` | picks, source loudness curve | `edl.json` (cuts in pauses, frame grid) | engine | none |
| 5 render | ffmpeg, HyperFrames 0.9.70 `daily-v1`, loudnorm | edl, footage, brand tokens | `final-9x16.mp4` (published atomically) | engine | none |
| 6 sensitive scan | tesseract OCR, patterns, Jev image check, ffmpeg masks | footage and shipped file frames at 2 fps | `redactions.json`, masks | engine | a person ticks "I looked for anything private" |
| 7 review extras | ffmpeg | final | `proxy-480.mp4`, `cover.png`, `proof-shot.png`, `original-proxy-360.mp4`, `captions.vtt` | engine | none |
| 8 qc | `engine qc run` | final, edl, inputs | `qc.json` | qc-inspector | none |
| 9 pack | templates | everything above | `cut-sheet.md`, `post-checklist.md`, `rights.json`, `judge.json`, `caption-ig.txt`, `caption-tiktok.txt`, `review.html`, `manifest.json` | engine | a person approves on the Slack card |

## Rules

- No take is invented, no word is cut, every cut sits in a pause under -48 dBFS on the 30 fps grid.
- A revision keeps the same take choices unless the note changes them. `inputs.json` stores the choice and the reason.
- Rehearsal footage is internal: the rights line says so, `postable` is false, and the checklist tells a person to turn on the AI label.
