"""CTC forced alignment worker. Run through uv (torch and transformers are not engine dependencies):

    uv run --no-project --python 3.12 --with torch --with transformers --with numpy python ctc_worker.py <jobs.json> <out.json>

jobs.json: {"wav": "<16 kHz mono wav>", "chunks": [{"id": 0, "start": s, "end": e, "words": ["Nothing", "works", "yet."]}, ...]}
out.json:  {"model": "...", "chunks": [{"id": 0, "words": [[start_s, end_s] | null, ...]}, ...]}

The model is facebook/wav2vec2-base-960h (open weights, runs on the CPU, nothing is sent anywhere). The words are the
ones whisper heard; the model only decides WHEN each one is said, by Viterbi over the CTC lattice (frame = 20 ms).
Standard library plus numpy for the lattice; torch only runs the network.
"""
from __future__ import annotations

import json
import re
import sys
import wave

import numpy as np

MODEL = "facebook/wav2vec2-base-960h"
SR = 16000
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def spell(n: int) -> str:
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("" if n % 10 == 0 else " " + ONES[n % 10])
    if n < 1000:
        return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + spell(n % 100))
    return " ".join(ONES[int(c)] for c in str(n))


def letters(word: str) -> str:
    w = re.sub(r"\d+", lambda m: " " + spell(int(m.group())) + " ", word)
    return re.sub(r"[^A-Z' ]", "", w.upper().replace("’", "'")).strip()


def read_wav(path: str) -> np.ndarray:
    with wave.open(path, "rb") as w:
        assert w.getframerate() == SR and w.getnchannels() == 1 and w.getsampwidth() == 2
        return np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32) / 32768.0


def viterbi(logp: np.ndarray, tokens: list[int], blank: int) -> list[int] | None:
    """Best state per frame over the blank-interleaved lattice; state 2k+1 is token k."""
    T, L = logp.shape[0], len(tokens)
    S = 2 * L + 1
    if T < L:
        return None
    ext = np.full(S, blank, dtype=np.int64)
    ext[1::2] = tokens
    NEG = -1e30
    dp = np.full((T, S), NEG, dtype=np.float64)
    bp = np.zeros((T, S), dtype=np.int8)
    dp[0, 0] = logp[0, blank]
    if S > 1:
        dp[0, 1] = logp[0, ext[1]]
    skip_ok = np.zeros(S, dtype=bool)
    for s in range(2, S):
        skip_ok[s] = ext[s] != blank and ext[s] != ext[s - 2]
    for t in range(1, T):
        stay = dp[t - 1]
        prev1 = np.concatenate(([NEG], dp[t - 1, :-1]))
        prev2 = np.concatenate(([NEG, NEG], dp[t - 1, :-2]))
        prev2 = np.where(skip_ok, prev2, NEG)
        stack = np.stack([stay, prev1, prev2])
        arg = stack.argmax(axis=0)
        dp[t] = stack.max(axis=0) + logp[t, ext]
        bp[t] = arg
    s = S - 1 if S == 1 or dp[T - 1, S - 1] >= dp[T - 1, S - 2] else S - 2
    path = [0] * T
    for t in range(T - 1, -1, -1):
        path[t] = s
        s -= int(bp[t, s])
    return path


def main() -> int:
    import torch
    from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
    jobs = json.load(open(sys.argv[1]))
    audio = read_wav(jobs["wav"])
    proc = Wav2Vec2Processor.from_pretrained(MODEL)
    model = Wav2Vec2ForCTC.from_pretrained(MODEL).eval()
    vocab = proc.tokenizer.get_vocab()
    blank, delim = vocab["<pad>"], vocab["|"]
    out = []
    for ch in jobs["chunks"]:
        lo, hi = max(0, int(ch["start"] * SR)), min(len(audio), int(ch["end"] * SR))
        clip = audio[lo:hi]
        words = ch["words"]
        spans: list[list[float] | None] = [None] * len(words)
        if len(clip) < 800 or not words:
            out.append({"id": ch["id"], "words": spans})
            continue
        x = (clip - clip.mean()) / np.sqrt(clip.var() + 1e-7)
        with torch.no_grad():
            lg = model(torch.from_numpy(x)[None]).logits[0]
        logp = torch.log_softmax(lg, dim=-1).numpy().astype(np.float64)
        tokens, owner = [], []
        for wi, w in enumerate(words):
            ids = [vocab[c] for c in letters(w).replace(" ", "|") if c in vocab]
            if not ids:
                continue
            if tokens:
                tokens.append(delim)
                owner.append(-1)
            tokens += ids
            owner += [wi] * len(ids)
        path = viterbi(logp, tokens, blank) if tokens else None
        if path is not None:
            first, last = {}, {}
            for t, s in enumerate(path):
                if s % 2 == 1:
                    k = (s - 1) // 2
                    wi = owner[k]
                    if wi >= 0:
                        first.setdefault(wi, t)
                        last[wi] = t
            for wi in first:
                spans[wi] = [round(ch["start"] + first[wi] * 0.02, 3), round(ch["start"] + (last[wi] + 1) * 0.02, 3)]
        out.append({"id": ch["id"], "words": spans})
    json.dump({"model": MODEL, "chunks": out}, open(sys.argv[2], "w"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
