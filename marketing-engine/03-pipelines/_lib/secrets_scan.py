"""Secret and card patterns (HG3). Used by the manifest writer and the nightly scan.

A hit never carries the matched value: only the kind, the line number and a short masked preview.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("anthropic_key", re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}")),
    ("openai_key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_\-]{32,}")),
    ("github_token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}")),
    ("slack_token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("aws_access_key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("google_api_key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("private_key_block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("bearer_token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._\-]{24,}")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}")),
)
# A card number is not part of a longer number or a decimal: digits glued to a "." or another digit
# (fractional pixel sizes such as 6.8292824074074066) are measurements.
_CARD = re.compile(r"(?<![\d.])\b(?:\d[ -]?){13,19}\b(?![.]?\d)")
# A dotted lowercase identifier ("color.accent", "spacing.4") is a design token name, not a secret.
# Run-log call ids written before the fix were ":call:" plus the 19-digit nanosecond clock, and some of them are
# Luhn-valid by chance. Only this exact shape is allowed (":call:" directly before the whole digit run).
_LEGACY_CALL_ID = re.compile(r"^:call:\d{19}$")
# The exact TikTok video ids Devin rated (00-research/reference-videos/picks.json). Some are Luhn-valid by chance. Only these
# exact numbers are skipped: a shape rule is not safe (WEX fleet cards are 19 digits starting 707138).
def _load_video_ids() -> frozenset[str]:
    import json
    from pathlib import Path
    f = Path(__file__).resolve().parents[2] / "00-research" / "reference-videos" / "picks.json"
    try:
        return frozenset(p["id"] for p in json.loads(f.read_text())["picks"] if str(p.get("id", "")).isdigit())
    except (OSError, ValueError, KeyError, TypeError):
        return frozenset()


_VIDEO_IDS = _load_video_ids()
_TOKEN_NAME = re.compile(r"^[a-z][a-z0-9_-]*(?:\.[a-z0-9_-]+)+$")
_ASSIGNED = re.compile(r"""(?i)\b(?:api[_-]?key|secret|token|passw(?:or)?d|passwd)\b["']?\s*[:=]\s*["']([^"'\s]{8,})["']""")
# Loose form used only to redact logs: unquoted values, "Authorization: Bearer x", "password=x".
_LOOSE = re.compile(r"""(?i)\b(api[_-]?key|secret|token|passw(?:or)?d|passwd|authorization)\b(["']?\s*[:=]\s*)(?:bearer\s+)?("[^"]*"|'[^']*'|\S+)""")
_BEARER = re.compile(r"(?i)\b(bearer)\s+[A-Za-z0-9._\-+/=]{8,}")


def _luhn(digits: str) -> bool:
    total, alt = 0, False
    for ch in reversed(digits):
        d = int(ch)
        if alt:
            d *= 2
            if d > 9:
                d -= 9
        total += d
        alt = not alt
    return total % 10 == 0


@dataclass(frozen=True)
class Hit:
    kind: str
    line: int
    preview: str  # masked

    def as_dict(self) -> dict:
        return {"kind": self.kind, "line": self.line, "preview": self.preview}


def _mask(s: str) -> str:
    s = s.strip()
    return (s[:4] + "..." + f"[{len(s)} chars]") if len(s) > 8 else "***"


def scan_text(text: str) -> list[Hit]:
    hits: list[Hit] = []
    for n, line in enumerate(text.splitlines(), 1):
        for kind, pat in PATTERNS:
            for m in pat.finditer(line):
                hits.append(Hit(kind, n, _mask(m.group(0))))
        for m in _ASSIGNED.finditer(line):
            if not _TOKEN_NAME.match(m.group(1)):
                hits.append(Hit("assigned_secret", n, _mask(m.group(0).split(m.group(1))[0] + m.group(1))))
        for m in _CARD.finditer(line):
            digits = re.sub(r"[ -]", "", m.group(0))
            if _LEGACY_CALL_ID.search(line[max(0, m.start() - 6):m.end()]):
                continue                      # a historical run-log call id (nanosecond clock), not a card
            if m.group(0) in _VIDEO_IDS:
                continue                      # a rated TikTok video id (exact match), not a card
            if 13 <= len(digits) <= 19 and _luhn(digits) and len(set(digits)) > 1:
                hits.append(Hit("card_number", n, _mask(digits)))
    return hits


def redact(text: str, *, secrets: list[str] | tuple[str, ...] = (), prompt: str = "") -> str:
    """Remove secret-like text from a string that is about to be logged: known patterns, assigned values
    (quoted or not), bearer tokens, literal secret values, and any line of the prompt echoed back."""
    if not text:
        return text
    for v in secrets:
        if v and len(v) >= 6:
            text = text.replace(v, "[REDACTED]")
    for kind, pat in PATTERNS:
        text = pat.sub(f"[REDACTED:{kind}]", text)
    text = _LOOSE.sub(lambda m: f"{m.group(1)}{m.group(2)}[REDACTED]", text)
    text = _BEARER.sub(r"\1 [REDACTED]", text)
    for m in _CARD.finditer(text):
        digits = re.sub(r"[ -]", "", m.group(0))
        if 13 <= len(digits) <= 19 and _luhn(digits) and len(set(digits)) > 1:
            text = text.replace(m.group(0), "[REDACTED:card]")
    if prompt:
        for ln in {x.strip() for x in prompt.splitlines()}:
            if len(ln) >= 12:
                text = text.replace(ln, "[PROMPT TEXT]")
    return text


def scan_file(path) -> list[Hit]:
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError:
        return []
    return scan_text(text)


SKIP_DIRS = frozenset({".git", "node_modules", ".venv", "__pycache__", ".hyperframes", "assets", "_quarantine"})
SKIP_SUFFIXES = frozenset({".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".wav", ".mp3", ".sqlite",
                           ".bin", ".pdf", ".woff", ".woff2", ".zip", ".gz"})
MAX_BYTES = 2_000_000


def scan_tree(root, *, skip_dirs=SKIP_DIRS) -> list[tuple[str, Hit]]:
    """Scan every text file under `root`. Returns (relative path, Hit). Values are masked."""
    import os
    from pathlib import Path
    base = Path(root)
    out: list[tuple[str, Hit]] = []
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in skip_dirs]
        for name in filenames:
            p = Path(dirpath) / name
            if p.suffix.lower() in SKIP_SUFFIXES or p.is_symlink():
                continue
            try:
                if p.stat().st_size > MAX_BYTES:
                    continue
                raw = p.read_bytes()
            except OSError:
                continue
            if b"\x00" in raw[:4096]:
                continue
            for h in scan_text(raw.decode("utf-8", errors="replace")):
                out.append((p.relative_to(base).as_posix(), h))
    return out
