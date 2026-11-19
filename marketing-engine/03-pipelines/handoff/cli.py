"""engine handoff: the post gate: hand an approved pack to a person (writes a local outbox folder, never posts)."""
from __future__ import annotations

SUMMARY = "the post gate: hand an approved pack to a person (writes a local outbox folder, never posts)"


def register(parser) -> None:
    from gate import runner
    runner.add_args(parser)
    parser.set_defaults(func=lambda a: runner.run(a, "handoff"))
