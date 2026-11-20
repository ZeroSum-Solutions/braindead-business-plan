"""Deterministic CODE source reader. Run with /usr/bin/python3 -I FILE PATH [START END].

Standalone, standard library only: isolated Python cannot load a repo-supplied masking hook.
Each chunk commits to the complete source bytes, including values hidden in the displayed lines.
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path


_PATTERNS = tuple(re.compile(pattern) for pattern in (
    r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{16,}",
    r"\b(?:gh[pousr]_|github_pat_)[A-Za-z0-9_]{20,}",
    r"\bxox[abprs]-[A-Za-z0-9-]{10,}",
    r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b|\bAIza[0-9A-Za-z_-]{35}\b",
    r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}",
    r"(?i)\bbearer\s+[A-Za-z0-9._+/=-]{8,}",
    r"[a-zA-Z][a-zA-Z0-9+.-]*://[^\s/@:]+:[^\s/@]+@",
    r"(?<![\d.])\b(?:\d[ -]?){13,19}\b(?![.]?\d)",
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----",
))
_QUOTED = r"""((?:br|rb|[bru])?)('''|\"\"\"|'|\")((?:\\[\s\S]|(?!\3)[^\\])*)\3"""
_LITERAL_VALUES = tuple(re.compile(prefix + _QUOTED, re.I) for prefix in (
    r'''(\b(?:[a-z0-9_]*(?:api[_-]?key|secret|token|password|passwd)|authorization)\b["']?\s*[:=]\s*)''',
    r'''(--(?:api[-_]?key|secret|token|password|passwd)(?:["']\s*,\s*|=|\s+))''',
))


def _hide(text: str) -> str:
    return re.sub(r"[^\r\n]+", lambda m: f"[masked:{len(m.group())}]", text)


def render(source: bytes, first: int = 1, last: int | None = None) -> str:
    """Number all requested lines without exposing credentials; keep line count and source digest."""
    if first < 1 or (last is not None and last < first):
        raise ValueError("invalid line range")
    text = source.decode("utf-8")
    # Keep variable names, annotations and executable expressions visible. Generic credential
    # fields hide only quoted literal contents, never an unquoted RHS or a dictionary value call.
    for pattern in _LITERAL_VALUES:
        text = pattern.sub(lambda m: m[1] + m[2] + m[3] + _hide(m[4]) + m[3], text)
    # Replace non-newline characters only, preserving coverage even for multiline private keys.
    for pattern in _PATTERNS:
        text = pattern.sub(lambda m: _hide(m.group()), text)
    lines = text.splitlines(keepends=True)
    stop = len(lines) if last is None else min(last, len(lines))
    return ("source-sha256: " + hashlib.sha256(source).hexdigest() + "\n" +
            "".join(f"{i + 1:6d}  {lines[i].rstrip(chr(10) + chr(13))}\n" for i in range(first - 1, stop)))


if __name__ == "__main__":
    if len(sys.argv) not in (2, 4):
        raise SystemExit("usage: masked_read.py PATH [START END]")
    start, end = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) == 4 else (1, None)
    sys.stdout.write(render(Path(sys.argv[1]).read_bytes(), start, end))
