"""engine send: the send gate: release an approved mail pack to the outbox (inert; nothing is sent)."""
from __future__ import annotations

SUMMARY = "the send gate: release an approved mail pack to the outbox (inert; nothing is sent)"


def register(parser) -> None:
    from gate import runner
    runner.add_args(parser)
    parser.set_defaults(func=lambda a: runner.run(a, "send"))
