"""The rubric as data: IDs, weights and judge methods parsed from 01-plan/RUBRIC.md.

RUBRIC.md is the single source. The runner refuses to score if the parse does not give 100 points of
scored rows and the nine hard gates HG1 to HG9, so a edit that drops a row cannot raise a score.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

PASS_MARK = 98
GATE_IDS = tuple(f"HG{n}" for n in range(1, 10))
# The point table of 01-plan/RUBRIC.md, pinned: a RUBRIC.md that drops a row, adds one or moves points between rows (and
# still adds up to 100) does not load. Change this only together with an approved rubric change.
WEIGHTS: dict[str, int] = {
    "A1": 2, "A2": 3, "A3": 3, "A4": 2, "B1": 3, "B2": 4, "B3": 3, "B4": 2, "B5": 2, "C1": 3, "C2": 4, "C3": 2, "C4": 3,
    "D1": 2, "D2": 3, "D3": 4, "D4": 3, "D5": 2, "D6": 4, "D7": 3, "D8": 3, "E1": 3, "E2": 3, "E3": 1, "E4": 1, "F1": 3,
    "F2": 2, "G1": 4, "G2": 4, "H1": 3, "H2": 3, "I1": 3, "I2": 3, "I3": 1, "I4": 2, "J1": 2, "K1": 2,
}
_ROW = re.compile(r"^\|\s*((?:[A-K]\d)|(?:HG\d))\s*\|(.*)\|\s*$")


@dataclass(frozen=True)
class Row:
    id: str
    weight: int            # 0 for a hard gate
    kind: str              # "row" | "gate"
    section: str           # "A".."K" or "HG"
    judge: str             # the Judge column text, e.g. "CMD plus PANEL plus HUMAN"
    proof: str
    text: str

    @property
    def methods(self) -> tuple[str, ...]:
        return tuple(m for m in ("CMD", "FILE", "PANEL", "HUMAN", "ASTRA", "Jev") if m.lower() in self.judge.lower())


class RubricError(ValueError):
    pass


def load(root: Path) -> list[Row]:
    p = Path(root) / "01-plan" / "RUBRIC.md"
    try:
        lines = p.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        raise RubricError(f"cannot read {p}: {exc}") from exc
    rows: list[Row] = []
    seen: set[str] = set()
    for ln in lines:
        m = _ROW.match(ln)
        if not m:
            continue
        rid = m.group(1)
        rest = [c.replace("\x00", "|").strip() for c in m.group(2).replace("\\|", "\x00").split("|")]   # `\|` is text
        if rid in seen:
            raise RubricError(f"duplicate rubric id {rid}")
        seen.add(rid)
        if rid.startswith("HG"):
            if len(rest) < 4:
                raise RubricError(f"gate row {rid} has too few columns")
            rows.append(Row(rid, 0, "gate", "HG", rest[-1], rest[-2], rest[1]))
        else:
            if len(rest) < 4 or not rest[0].isdigit() or int(rest[0]) <= 0:
                raise RubricError(f"row {rid} has no positive point value")
            rows.append(Row(rid, int(rest[0]), "row", rid[0], rest[-1], rest[-2], rest[1]))
    scored = [r for r in rows if r.kind == "row"]
    total = sum(r.weight for r in scored)
    if total != 100:
        raise RubricError(f"rubric rows add up to {total}, not 100")
    missing = [g for g in GATE_IDS if g not in seen]
    if missing:
        raise RubricError(f"hard gates missing from the rubric: {missing}")
    extra_gates = sorted(r.id for r in rows if r.kind == "gate" and r.id not in GATE_IDS)
    got = {r.id: r.weight for r in scored}
    if got != WEIGHTS or extra_gates:
        diff = sorted(set(got.items()) ^ set(WEIGHTS.items()))
        raise RubricError(f"rubric rows or weights differ from the pinned point table: {diff[:6]}; unknown gates {extra_gates}")
    return scored + [r for r in rows if r.kind == "gate"]


def by_id(rows: list[Row]) -> dict[str, Row]:
    return {r.id: r for r in rows}
