# Camoufox Google capture (ZAB-140, spec 2.1)

Anonymous capture of Google AI Overview and AI Mode answers, Places and ordinary results. Decision D1: automated,
anonymous, 30 queries a day (at most 60 after clean days), no proxies, stop at the first CAPTCHA, never in ZSB,
never resold.

```bash
python3 -m zs_aeo evidence init                      # once
camoufox-session run --minutes 45 -- ~/.local/share/uv/tools/camoufox/bin/python \
  tools/aeo/camoufox/google_capture.py --job job.json --run-dir <evidence run dir>
```

`job.json` shape: spec 2.1 (`job_id`, `priority`, `cell`, `run`, `surfaces`, `prompts`). The run dir comes from
`zs_aeo.evidence.open_run`. Output: `raw/<surface>-run<n>.json`, shots, page HTML and `observations.jsonl` in the
evidence store, never in git.

Rules:
- Never signs in. Every query opens a new context with no storage state and no cookies (R1).
- Every query first takes a grant from `zs-google-budget take --wait`. A refusal exits 75 and writes no row.
- A CAPTCHA or "unusual traffic" page writes the row, trips the budget and exits 75.
- A consent wall is not clicked through. A failed expand click is `incomplete`; no Overview is `no_ai_overview`.
- `--search-url` accepts only Google or a loopback `http` URL (tests). Tests use local HTML files; none touches Google.

Exit codes: 0 done, 75 budget or CAPTCHA stop, 2 bad arguments, 1 other failure.
