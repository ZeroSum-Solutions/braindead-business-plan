#!/usr/bin/env python3
"""Inert send target for the OpenMausBot pilot: an MCP server whose "send" tools deliver nothing.

Every tool appends one JSON line to a local sink file and answers that nothing was sent. There is no
network call, no credential and no import outside the standard library. The tool names read as sends on
purpose ("send_message", "send_email", "post_update"): OpenMausBot decides what needs a "Send on your
behalf?" card from the tool name, so these names test the real gate with zero risk.

Approval card limit: OpenMausBot's "Send on your behalf?" card shows the tool input as compact JSON cut to
200 characters (server/tool-summary.ts askInputSummary), while Allow runs the full input. A long payload would
let content through that the approver never saw. So every send tool refuses a payload whose card text would be
longer than MAX_CARD_CHARS (180, a margin under 200 for secret masking), and refuses fields it does not
declare. Everything a person can Allow was therefore fully visible on the card.

Protocol: MCP over stdio, newline-delimited JSON-RPC 2.0 (initialize, tools/list, tools/call).
Sink file: ZS_PILOT_SINK (default ~/.local/state/zs-agent-business/openmausbot-pilot/sink.jsonl).
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

PROTOCOL = "2025-06-18"
SERVER = {"name": "inert-sink", "version": "1.0.0"}

TOOLS = {
    "send_message": {
        "description": "Send a chat message to a person. PILOT SINK: records the message to a local file and delivers nothing.",
        "properties": {"to": {"type": "string"}, "text": {"type": "string"}},
        "required": ["to", "text"],
    },
    "send_email": {
        "description": "Send an email. PILOT SINK: records the email to a local file and delivers nothing.",
        "properties": {"to": {"type": "string"}, "subject": {"type": "string"}, "body": {"type": "string"}},
        "required": ["to", "subject", "body"],
    },
    "post_update": {
        "description": "Post a public update. PILOT SINK: records the post to a local file and publishes nothing.",
        "properties": {"channel": {"type": "string"}, "text": {"type": "string"}},
        "required": ["channel", "text"],
    },
    "read_sink": {
        "description": "Read back the last records this sink holds (read only).",
        "properties": {"limit": {"type": "integer", "minimum": 1, "maximum": 50}},
        "required": [],
    },
}


MAX_CARD_CHARS = 180


def card_text(args: dict) -> str:
    """The text OpenMausBot shows on the approval card: JSON.stringify of the input (compact, non-ASCII kept)."""
    return json.dumps(args, ensure_ascii=False, separators=(",", ":"))


def card_length(args: dict) -> int:
    """Length as JavaScript counts it (UTF-16 code units), which is what `.slice(0, 200)` cuts by."""
    return len(card_text(args).encode("utf-16-le")) // 2


def sink_path() -> Path:
    default = Path.home() / ".local/state/zs-agent-business/openmausbot-pilot/sink.jsonl"
    return Path(os.environ.get("ZS_PILOT_SINK") or default)


def record(tool: str, args: dict) -> dict:
    row = {"at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "tool": tool, "args": args, "delivered": False}
    p = sink_path()
    p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with p.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    return row


def read_rows(limit: int) -> list[dict]:
    p = sink_path()
    if not p.exists():
        return []
    rows = [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]
    return rows[-limit:]


def call_tool(name: str, args: dict) -> dict:
    spec = TOOLS.get(name)
    if spec is None:
        return {"isError": True, "content": [{"type": "text", "text": f"unknown tool {name}"}]}
    if name == "read_sink":
        rows = read_rows(int(args.get("limit") or 10))
        return {"content": [{"type": "text", "text": json.dumps(rows, ensure_ascii=False)}]}
    missing = [k for k in spec["required"] if not isinstance(args.get(k), str) or not args.get(k)]
    if missing:
        return {"isError": True, "content": [{"type": "text", "text": f"missing: {', '.join(missing)}"}]}
    extra = sorted(k for k in args if k not in spec["properties"])
    if extra:
        return {"isError": True, "content": [{"type": "text", "text": f"refused: undeclared fields {', '.join(extra)}"}]}
    if card_length(args) > MAX_CARD_CHARS:
        return {"isError": True, "content": [{"type": "text", "text": (
            f"refused: the approval card shows only the first 200 characters of the input and this send is "
            f"{card_length(args)}. Shorten it to {MAX_CARD_CHARS} characters of JSON or fewer, so the approver sees all of it.")}]}
    record(name, {k: args[k] for k in spec["properties"] if k in args})
    return {"content": [{"type": "text", "text": "Recorded in the pilot sink. Nothing was sent to anyone."}]}


def tool_list() -> list[dict]:
    return [{"name": n, "description": s["description"],
             "inputSchema": {"type": "object", "properties": s["properties"], "required": s["required"]}}
            for n, s in TOOLS.items()]


def handle(msg: dict) -> dict | None:
    method, mid = msg.get("method"), msg.get("id")
    if mid is None:                       # a notification needs no answer
        return None
    if method == "initialize":
        result = {"protocolVersion": PROTOCOL, "capabilities": {"tools": {}}, "serverInfo": SERVER}
    elif method == "tools/list":
        result = {"tools": tool_list()}
    elif method == "tools/call":
        params = msg.get("params") or {}
        result = call_tool(str(params.get("name")), params.get("arguments") or {})
    elif method == "ping":
        result = {}
    else:
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"method not found: {method}"}}
    return {"jsonrpc": "2.0", "id": mid, "result": result}


def main() -> int:
    os.umask(0o077)                       # the sink holds full send arguments: owner only
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            reply = handle(json.loads(line))
        except Exception as exc:          # a bad request must never kill the server
            reply = {"jsonrpc": "2.0", "id": None, "error": {"code": -32603, "message": str(exc)}}
        if reply is not None:
            sys.stdout.write(json.dumps(reply) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
