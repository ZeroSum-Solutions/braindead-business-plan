# Social Studio: build spec (wire formats)

Date: 2026-11-28. Companion to `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/PLAN.md`. The plan holds the decisions. This file holds the shapes a builder needs for phases 0 to 2. Written in the review fix pass; **not reviewed**. Anything marked "confirm" is a phase 0 check, not a known fact.

## 1. Pairing and auth

- `bridge pair` prints a QR code in the terminal. Payload: `{"base": "https://devins-macbook-pro.<tailnet>.ts.net:8840", "token": "<32 random bytes, base64url>"}`.
- Every request: `Authorization: Bearer <token>`. A wrong or missing token gets `401`.
- The bridge reads the token at start with `zsvault run --env STUDIO_TOKEN=<id> -- studio-bridge`. The token is never logged and never put in a prompt.
- Media: `GET /v1/media/:id` needs `?exp=<unix>&sig=<HMAC-SHA256(token, id + exp)>`, valid 10 minutes. The bridge hands out these URLs inside timeline and feed replies.

## 2. Capture contract (phone)

| Item | Value |
|---|---|
| File | One continuous `.mov` per project |
| Video | 1080 x 1920, 30 fps fixed, SDR (`activeColorSpace = .sRGB`, HDR video off), HEVC 8-bit or H.264 |
| Audio | AAC, 48 kHz |
| Time base | Tick 0 is the first video frame of this file. The Mac uses the uploaded file as the engine source with no re-timing. |
| Sidecar | `markers.json`: `[{line, take, t}]`. Stored in v1, not used by the cut. |

Phase 0 check: the first word's start from the engine equals its time in the phone file within one frame.

## 3. Upload

| Call | Body or headers | Reply |
|---|---|---|
| `POST /v1/uploads` | `{project_id, size, sha256, name}` | `201 {upload_id, offset: 0}` |
| `HEAD /v1/uploads/:id` | none | `200`, header `Upload-Offset: <n>` |
| `PATCH /v1/uploads/:id` | headers `Upload-Offset: <n>`, `Content-Length`; body = the bytes from `n` to the end | `204`, header `Upload-Offset: <new>`; `409` with the right offset if `n` is wrong |
| `POST /v1/uploads/:id/finish` | none | `200 {source_id}` or `422 sha_mismatch` |

iOS design: one background-session `uploadTask(with:fromFile:)` for the remaining bytes. After a suspend or relaunch the app calls `HEAD`, cuts a temp file from that offset and starts one new task. The server accepts one large `PATCH`; it also accepts several smaller ones. A repeated range that matches what is stored is accepted; one that differs gets `409`.

## 4. Projects, draft, timeline

| Call | Body | Reply |
|---|---|---|
| `POST /v1/projects` | `{script_id}` | `201 {project_id}`. The bridge allocates the next unused engine day in lane `real-footage-studio`, and writes `source.json` and `script.json` there once the upload finishes. |
| `POST /v1/projects/:id/draft` | `{source_id}` | `202 {job_id}`. Stages in events: `ingest`, `transcript`, `align`, `takes`, `cut`, `captions`. |
| `GET /v1/projects/:id/timeline` | none | `200 timeline-v1` |

Caption layout (bridge): phrases come from the engine's own grouping (`phrases()` in `03-pipelines/cut/pack.py`, 4 words at most). Each caption holds explicit lines as lists of word ids, with `start` and `end` in output ticks. The phone draws each line as given, scaled to fit the safe zone, and never wraps.

Output time of a kept word = the sum of the lengths of the clips before its clip, plus its offset inside its clip.

## 5. Edits

`POST /v1/projects/:id/ops`

```json
{"base_rev": 14, "client_id": "iphone193", "batch_id": "b_91", "ops": [
  {"op_id": "o_1", "kind": "cut_word", "word": "w31"},
  {"op_id": "o_2", "kind": "set_pad", "line": "L1", "edge": "lead", "ticks": 20000}
]}
```

| Reply | Meaning |
|---|---|
| `200 {rev, timeline}` | Applied. The timeline holds the server's cut points. |
| `409 {rev, timeline}` | `base_rev` is not the head. Nothing applied. |
| `422 {op_id, reason}` | The engine's word-safe rules refused it. Nothing in the batch applied. |

A repeated `op_id` is ignored, so a retry is safe.

| Kind | Fields |
|---|---|
| `cut_word`, `restore_word` | `word` |
| `swap_take` | `line`, `take` |
| `set_pad` | `line`, `edge` (`lead` or `tail`), `ticks` (snapped to 4,000) |
| `set_tight` | `line`, `on` |
| `set_text` | `target` (`hook`), `text` |
| `set_zoom`, `captions_on` | `on` |
| `set_recipe` | `name` (from `bin/engine cut recipes`) |

Other calls: `POST …/undo {base_rev}` and `POST …/redo {base_rev}` act on the caller's last batch and answer like `ops`. `POST …/final {rev}` marks "Looks good". `POST …/proposals/:pid/keep {base_rev}` turns a proposal into a batch with `actor: "reel"`; `…/drop` discards it.

Engine inputs (confirm units in phase 0): `cut_word` becomes a time range in `build_edl(cut=…)`; `restore_word` an entry in `restore`; `swap_take` an entry in `picks`; `set_tight` an entry in `tight_lines`; `set_pad` an entry in the new per-line pad argument. If per-line pads cannot keep the engine's quiet-frame placement, `set_pad` is dropped from v1 and the edge drag becomes `set_tight`. The learning loop then reads the tight toggles (PLAN.md section 9.1).

## 6. Master

`POST /v1/projects/:id/master {rev}` → `202 {job_id, master_id}`. The record is `{master_id, based_on_rev, timeline_sha256, engine_version, state, qc}`. `state` is `queued`, `rendering`, `done`, `failed_qc` or `interrupted`. A `failed_qc` master is playable and lists the failed checks. The file is published by atomic rename.

## 7. Events

`GET /v1/events?since=<seq>`, server-sent events. `seq` is global, monotonic and kept 7 days in `studio.sqlite`. The server sends a `:ping` comment every 15 s. The phone reconnects with the last `seq` when it returns to the foreground.

| `event_type` | Fields |
|---|---|
| `job` | `job_id`, `project_id`, `stage`, `state` (queued, running, done, failed, interrupted), `progress` 0 to 1, `message`, `eta_s` |
| `message_delta`, `message_done` | `thread_id`, `role_chip`, `text` |
| `card` | `card_type` (`script`, `proposal`, `trend`, `ready_to_schedule`, `learned_change`), `payload` |

## 8. Approval

`POST /v1/approvals {post_id, video_sha256, caption}`. The digest is SHA-256 over the video hash, the caption text and the platform name, using the engine gate's digest rule (confirm the function in phase 4). `video_sha256` is the master file's hash when a current master exists, else the hash of `timeline_sha256 + source sha256`.

## 9. Tables in `studio.sqlite`

`projects` (id, lane, day, script_id, state), `uploads`, `masters`, `events`, `threads`, `messages`, `proposals`, `posts` (schedule, approval, rating, simulated numbers), `changes` (the learned-change log). `ops.jsonl` and `overrides.json` are plain files next to it.

## 10. Phase 0 script

`bridge/scripts/phase0.py` prints, for the 60 s SDR clip: the time of each draft step (cold and warm), the master time and QC result, whether per-line pads were honoured, and a before-and-after hash of the live engine tree.
