# Stack: every tool and model, with its fallback

Pins live in `versions.lock.json` (checked by `bin/engine doctor`). Spend caps live in `budget.json`.
Model routing per step is in `04-agents/ROUTING.md` (package P10). A person changes a pin or a cap.
Agents do not.

Rule for every row: the first lane is a subscription or a local tool. A metered lane is a fallback
and needs `budget.json` to list it. There is no BILLED use of `api.anthropic.com` or `api.openai.com`
(no API key, no metered call). The subscription CLI routes (`claude -p`, `codex exec`, the :11455 and
:11456 proxies) are allowed. The adapter `03-pipelines/_lib/models.py` refuses direct calls to both hosts
and strips billed keys from the child environment.

## Runtime

| Piece | Choice | Pin | Fallback |
|---|---|---|---|
| Language | Python via `uv` | 3.12 (prefix) | none; `bin/engine` stops with a clear message |
| Shell and scripts | zsh, `bin/engine` sh wrapper | n/a | `uv run bin/engine.py` directly |
| Node (HyperFrames) | node | 24.22.1 (min) | `npx` fetches `hyperframes@0.9.70` on demand |
| Data | JSONL files in `data/`, one writer lock | schema_version 1 | SQLite index is disposable: `engine db rebuild` |
| Index | SQLite `data/engine.sqlite` (git-ignored) | stdlib | delete and rebuild |
| Schedules | launchd `com.zs.zab.engine.*` (plists in `02-stack/launchd/`, package P12) | n/a | run the subcommand by hand |
| Queue | Plane project ZAB via `zs-plane` | n/a | files under `data/` stay the record |
| Human channel | `zs-slack inbox` | n/a | Plane comment |
| Secrets | ZS Vault, `zsvault run --env NAME=<id> -- <cmd>` | n/a | none; stop and report |

## Video and audio

| Piece | Choice | Pin | Fallback |
|---|---|---|---|
| Captions and motion graphics | HyperFrames | 0.9.70 (exact) | none. ffmpeg here has no `ass`, `subtitles` or `drawtext` filter |
| Encode, mux, loudness, QC | ffmpeg | 9.0.2 (exact; `libx264`, `h264_videotoolbox`) | none |
| Decode check before publish | ffprobe | 9.0.2 (exact) | none |
| Transcripts | `whisper-cli` with `large-v3-turbo` (size and sha pinned) | 1.9.5_2 (exact) | `base.en` model for a draft only; never for a shipped caption |
| HDR to SDR | ffmpeg `zscale+tonemap` or `libplacebo` | probed by doctor | this ffmpeg has neither: `engine doctor` reports `tone-map: no`. HDR phone clips are converted on the phone (Most Compatible) or by a person before ingest |
| Free voice (not shipped) | Kokoro-82M | not installed | none; no generated voice ships (rule 3) |
| Generated b-roll and stills | Higgsfield CLI, `generate cost` before every job | 1.2.2 (exact) | Kie.ai then FAL, only from the OK list and only with a person's yes. Never product UI |
| Generated audio | Higgsfield `seed_audio` | n/a | `assets/audio/LICENCES.md`: nothing ships until a person reads the licence; use no audio |

## Models (all by subscription CLI or loopback proxy)

| Model | Lane | Pin | Fallback |
|---|---|---|---|
| Claude Fable 5.2 | `claude -p --model claude-fable-5-2`, Max OAuth | claude 2.1.328 (min) | Opus 5.5. Fable 5.1 is banned |
| Claude Opus 5.5 | `claude -p`, proxy :11455 | same | Sonnet 5.5 |
| Claude Sonnet 5.5 | `claude -p` | same | Haiku 5.5 for trivial work only |
| Claude Haiku 5.5 | `claude -p` | same | none |
| GPT-6.1 Sol | `codex exec ... < /dev/null`, priority tier | codex 0.170.0 (min) | Claude fresh-context Opus as the second family |
| GPT-6.2 Astra | `codex exec`, on request only | same | Sol |
| Gemini 4 Neon | `agy -p --model gemini-4-neon-medium` (the :11458 proxy was retired 2026-11-27) | agy 1.5.12 (min) | Sol or a Claude subagent |
| Gemini 3.8 Flash | `agy`, search and discovery | same | `WebSearch` |
| Grok | `grok-subscription -p` | n/a | Sol |
| DeepSeek V4.1 Flash | `codex-deepseek exec`, metered, cap in `budget.json` | n/a | Sonnet 5.5. Never `deepseek-v4-pro`; after two failures, diagnose, then Sol |
| Kimi K3 | inactive (balance suspended) | n/a | DeepSeek Flash |
| TypeSafe Jev | `jev_evaluate` MCP tool | n/a | Sonnet 5.5 yes/no prompt, logged as a fallback |
| Embeddings | `embeddinggemma` on Ollama :11434 | n/a | keyword retrieval |

Banned ids (refused by the adapter and by the manifest writer): `fable-5-1`, `deepseek-v4-pro`,
`gpt-6-terra`. Step-down on failure: Fable 5.2, Opus 5.5, Sonnet 5.5; retry once.

## Design and browser

| Piece | Choice | Fallback |
|---|---|---|
| References | zs-design MCP | HTML study pages under `05-brand/references/` |
| Our own design | Paper MCP (needs Paper.app open; not in the canvas product) | zs-design plus HTML |
| Anonymous capture and QA | `agent-browser` | `ego-browser` where a login is needed |
| Logged-in pages | `ego-browser` (EGO Lite) | a person does it |

The machine never signs in to a social account to post. A person posts from the native app and
sends back the URL.

## Not in the stack

Zernio, Buffer paid, Tella, Descript, Remotion, ElevenLabs direct, Postiz Cloud, ScrapeCreators,
Apify, X API, warm-up tools, paid ads, AI avatars, scraping of TikTok or private Instagram. Any of
them needs a person's yes to that exact spend (SPEC section 10).
