# 09 Reference sweep: existing software to study or prototype from

Date: 2026-11-28. Asked by Devin. Three search agents covered GitHub, Hugging Face and the open web. The board confirmed the six top repos and three top models exist with the licence shown (`gh api`, Hub API). Nothing was cloned or run. Speed figures are from model cards and third-party benchmarks, not from this Mac. Already studied and skipped: CapCut, Edits, Captions, OpusClip, Descript, BIGVU, VN, Postiz.

## Main findings

1. Nobody found learns cut settings from a user's logged fixes. Takes saves written rules, Tella saves preferences on request, Eddie claims it with no mechanism. The Learn idea is open ground.
2. One open-source project is close to the whole system: Takes (iPhone app, Mac side over Tailscale, an agent that cuts through an MCP server).
3. Transcription should not take 16 to 19 s. Third-party M4 benchmarks show about 1 s for whisper large-v3-turbo and 0.2 to 0.5 s for Parakeet. Lauren's report gives the likely cause: the engine runs Whisper per utterance and starts a new aligner process each run (`cut/timing.py:205-212`, `cut/ctc_worker.py:87-88`).
4. Detail (iPhone) is the nearest product: on-device auto-edit with a listening teleprompter. Its developer claims 10 minutes of video in about 14 s.

## Clone and read first (GitHub)

| Repo | Stars, licence | Read this | Why |
|---|---|---|---|
| https://github.com/marvtub/takes-public | 43, MIT | `mcp/prepare_take.py`, rules code in `mcp/takes_mcp.py`, `Sources/Takes/EditRecipe.swift`, `ios/TakesPhone/Outbox*.swift` | Closest whole-system match. Word edges snapped to voice onset; edit recipe sidecar; phone-to-Mac outbox. No pull requests accepted. |
| https://github.com/AhmedHeshamEG/Retake | 0, MIT | `docs/GUIDE.md`, `splice.py`, `transcription.py` | Tap-a-word editing for teleprompter retakes. Cuts placed inside the pause from the waveform, 6 ms fades, a "check this join" flag. Single author; design reference. |
| https://github.com/f/textream | 4,434, MIT | `TextreamiOS/Speech/SpeechFollower.swift`, `Capture/CaptureController.swift` | Best open iPhone teleprompter with voice following and recording. |
| https://github.com/browser-use/video-use | 31,705, MIT | `SKILL.md` hard rules | Never cut inside a word, pad edges 30 to 200 ms, 30 ms fades, captions last. Its transcription is cloud; do not copy that. |
| https://github.com/tus/TUSKit | 245, MIT | README "Background uploading" | Only maintained resumable-upload client for iOS. README warns iOS may restart a background upload instead of resuming. Prototype before relying on it. |
| https://github.com/WyattBlue/auto-editor | 6,202, Unlicense | export code, `src/ae_speech.swift` | Mature jump-cutter with EDL and FCPXML export. Loudness-based, not word-based. |

Also useful: `m-bain/whisperX` and `MahmoudAshraf97/ctc-forced-aligner` (alignment, both BSD-2), `argmaxinc/argmax-oss-swift` (WhisperKit, MIT), `heygen-com/hyperframes` caption catalog (Apache-2.0), `arraypress/swift-caption-kit` (native caption burn, 1 star, unproven). Remotion has a non-standard licence: check before any use.

## Models to try (Hugging Face)

| Model | Licence | Use |
|---|---|---|
| `mlx-community/whisper-large-v3-turbo` | upstream MIT (repo has no tag) | Same model as today on MLX. The baseline for the speed test. |
| `mlx-community/parakeet-tdt-0.6b-v3` | CC-BY-4.0 | About twice as fast as MLX Whisper in one benchmark; word timestamps claimed. Unknown whether it keeps "um" and repeats. |
| `FluidInference/parakeet-tdt-0.6b-v3-coreml` | CC-BY-4.0 | Card claims 1 minute of audio in about 0.5 s on an M4 Pro. Could run on the phone later. |
| `Qwen/Qwen3-ForcedAligner-0.6B` (MLX 8-bit port exists) | Apache-2.0 | Candidate replacement for the Wav2Vec2 aligner. |
| `mlx-community/silero-vad-v6` | MIT | Pause boundaries. |

Study only (non-commercial licence): `nyralabs/CrisperWhisper` and 2.0 (verbatim transcription that keeps fillers, about 30 ms word-boundary error claimed), `stillerman/fdt-disfluency-distilbert-66m-v5` (keep or delete tagger per word). Test data: `nyralabs/disfluency_speech_english` (verbatim and intended transcripts side by side).

## Products to try by hand (web search)

| Product | Platform | Copy this |
|---|---|---|
| Detail | iPhone | Whole pipeline on-device, models downloaded once, works offline. Time it on a 1-minute take. |
| Tella agent | Web | Free deterministic steps first (fillers, silences), then an agent step. One approval card per cut: words removed, reason, keep or cut, "cut all". |
| FireCut Magic Cut | Premiere plugin | "Guidance script": upload the script and it keeps the takes closest to it. Fits teleprompter output. Published defaults: phrase of 8 words, 40% tolerance, last take wins. |
| Primecut, JupitrrCut | iPhone | Two answers to bad takes: last-of-three wins with one-tap restore; or retake one line while filming so no detection is needed. |
| Cutaway | iPhone | Agent controls: show the plan first, lock clips the agent must not touch, "always ask" mode. |

Numbers worth borrowing: the Borumi agent write-up (https://flaviocopes.com/agent-video-editing.md) only touches silences of 1.5 s or more and shortens them to 0.8 s, because many small cuts over-cut; each phase is one undoable transaction. Remotion Recorder pads a take 0.25 s before and 0.5 s after. Outlier score, the clearest published rule (ShortsIntel): views divided by the median of the creator's last 20 videos, excluding videos under 48 hours old.

Learning from fixes, prior art: Microsoft patent US8375302B2 (style derived from a user's edits, 2006) and the CIPHER paper (https://arxiv.org/pdf/2404.15269): summarise the user's edits into a short written preference and feed it back, with no model training.

## What this changes in the plan (board proposals, not yet in the tickets)

1. Ticket 04 (phase 0 timing): time each stage apart and add one comparison run of MLX Whisper and Parakeet on the 58 s clip. If transcription drops to 1 to 2 s, the 60 s target stops being at risk and the "warm worker" idea is not needed.
2. Before ticket 06: spend two hours reading Takes and Retake. Takes already solved phone-to-Mac transfer, edge snapping and the edit recipe.
3. Ticket 07: prototype TUSKit against the 250 MB file before writing a custom upload protocol.
4. Ticket 15 (learner): consider the cheaper CIPHER shape first. Log fixes, write a one-paragraph "what you usually fix" note, show it to Devin. Move numeric settings only later.
5. Owner task, 20 minutes: install Detail and Primecut, film one 60 s take in each.
