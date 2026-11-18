"""Loopback HTTP MCP relay: fixed targets and explicitly permitted read operations.

Every POST writes one audit record (route, method, tool, SHA-256 of canonical arguments, outcome,
status, JSON-RPC error code, byte count, duration). Raw arguments, bodies and headers are never
written. Public documentation searches accept only the exact fixed queries of the pilot workflow.
"""
import hashlib
import json
import os
import re
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROUTES = {
    "/design/mcp": ("http://127.0.0.1:11461/mcp", "search_library"),
    "/memory/mcp": ("http://127.0.0.1:8765/mcp", "search_memory"),
    "/refero/mcp": ("http://127.0.0.1:11460/mcp/refero?client=codex", {"refero_search_screens", "refero_get_screen"}),
    "/motion/mcp": ("http://127.0.0.1:11460/mcp/60fps?client=claude", {"60fps_search_shots", "60fps_get_shot"}),
    "/docs/mcp": ("http://127.0.0.1:11460/mcp/anthropic-docs?client=codex", {"search_docs", "get_doc"}),
    "/openai/mcp": ("https://developers.openai.com/mcp", {"search_openai_docs", "fetch_openai_doc"}),
    "/langchain/mcp": ("http://127.0.0.1:11460/mcp/langchain-docs?client=codex", {"search_docs_by_lang_chain", "query_docs_filesystem_docs_by_lang_chain"}),
}
MAX_REQUEST = 65536
MAX_RESPONSE = 8 * 1024 * 1024
UPSTREAM_TIMEOUT = 60
AUDIT = Path(__file__).resolve().parent.parent / ".tmp" / "relay-audit.jsonl"
_AUDIT_LOCK = threading.Lock()

# Public egress: only these exact argument objects (execution/publicdocs/workflow.js searchTasks;
# test_publicdocs_workflow keeps both in sync). Any other query text is refused before dispatch.
# This bounds what leaves the host; it is not a general prompt-injection defence.
PUBLIC_QUERIES = {
    "search_openai_docs": [{"query": "MCP", "limit": 5}, {"query": "tool search", "limit": 5},
                           {"query": "structured outputs", "limit": 5}],
    "search_docs_by_lang_chain": [{"query": "MCP tools"}, {"query": "tool calling"}, {"query": "structured output"}],
    "search_docs": [{"query": "MCP", "limit": 5}, {"query": "tool search", "limit": 5},
                    {"query": "programmatic tool calling", "limit": 5}],
}


def args_sha256(arguments):
    """Fingerprint of canonical JSON arguments; shared by the relay audit and the model verifier."""
    canonical = json.dumps(arguments, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(canonical.encode()).hexdigest()


_PUBLIC_FINGERPRINTS = {name: {args_sha256(a) for a in allowed} for name, allowed in PUBLIC_QUERIES.items()}


def decode_messages(raw, content_type=""):
    """Decode a JSON body or an SSE stream; multi-line `data:` fields of one event are joined."""
    text = raw.decode() if isinstance(raw, bytes) else raw
    if "text/event-stream" not in content_type.lower() and not re.match(r"\s*(?:event|data|id|retry):", text):
        return [json.loads(text)]
    messages = []
    for block in re.split(r"\r?\n\r?\n", text):
        data = [line[6:] if line.startswith("data: ") else line[5:]
                for line in re.split(r"\r?\n", block) if line.startswith("data:")]
        if data:
            messages.append(json.loads("\n".join(data)))
    return messages


def match_response(messages, rpc_id):
    return next((m for m in reversed(messages) if isinstance(m, dict) and m.get("id") == rpc_id), None)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def valid_arguments(name, arguments):
    if not isinstance(arguments, dict):
        return False
    if name in _PUBLIC_FINGERPRINTS:
        return args_sha256(arguments) in _PUBLIC_FINGERPRINTS[name]
    fields = {
        "refero_search_screens": {"query", "platform", "page", "response_format"},
        "refero_get_screen": {"screen_id", "response_format"},
        "60fps_search_shots": {"query", "limit", "response_format"},
        "60fps_get_shot": {"slug", "response_format"},
        "get_doc": {"path"},
        "fetch_openai_doc": {"url"},
        "query_docs_filesystem_docs_by_lang_chain": {"command"},
    }
    if name in fields:
        if set(arguments) - fields[name]:
            return False
        if "response_format" in arguments and arguments["response_format"] != "json":
            return False
        if name == "refero_get_screen":
            return isinstance(arguments.get("screen_id"), str) and re.fullmatch(r"[a-fA-F0-9-]{36}", arguments["screen_id"]) is not None
        if name == "60fps_get_shot":
            return isinstance(arguments.get("slug"), str) and re.fullmatch(r"[a-z0-9-]{1,180}", arguments["slug"]) is not None
        if name == "get_doc":
            return isinstance(arguments.get("path"), str) and re.fullmatch(r"https://platform\.claude\.com/docs/[a-zA-Z0-9/_-]{1,250}", arguments["path"]) is not None
        if name == "fetch_openai_doc":
            return isinstance(arguments.get("url"), str) and re.fullmatch(r"https://(?:developers\.openai\.com|platform\.openai\.com|learn\.chatgpt\.com)/[a-zA-Z0-9/_-]{1,350}", arguments["url"]) is not None
        if name == "query_docs_filesystem_docs_by_lang_chain":
            return isinstance(arguments.get("command"), str) and re.fullmatch(r"head -100 /(?:oss|langsmith|langgraph-platform|api-reference)/[a-zA-Z0-9/_-]{1,300}\.mdx", arguments["command"]) is not None
        if not isinstance(arguments.get("query"), str) or not 1 <= len(arguments["query"]) <= 200:
            return False
        if "limit" in arguments and (type(arguments["limit"]) is not int or not 1 <= arguments["limit"] <= 20):
            return False
        if name == "refero_search_screens":
            return arguments.get("platform") in {"web", "ios"} and ("page" not in arguments or type(arguments["page"]) is int and 1 <= arguments["page"] <= 3)
        return True
    if name not in {"search_library", "search_memory"}:
        return False
    query = arguments.get("query")
    if not isinstance(query, str) or not 1 <= len(query) <= 1000:
        return False
    if name == "search_memory":
        return set(arguments) == {"query"}
    if not 2 <= len(query) <= 200 or set(arguments) - {"query", "kind", "collection", "limit"}:
        return False
    if "limit" in arguments and (type(arguments["limit"]) is not int or not 1 <= arguments["limit"] <= 50):
        return False
    return all(key not in arguments or isinstance(arguments[key], str) and len(arguments[key]) <= maximum
               for key, maximum in [("kind", 40), ("collection", 64)])


def write_audit(path, record):
    with _AUDIT_LOCK:
        path.parent.mkdir(exist_ok=True)
        with path.open("a") as log:
            log.write(json.dumps(record, sort_keys=True) + "\n")


def make_handler(routes, audit_path=None):
    class Handler(BaseHTTPRequestHandler):
        def flush_audit(self):
            # Written before the response is sent, so a client that saw the reply sees the record.
            if audit_path is not None and self.audit is not None and "route" in self.audit:
                record, self.audit = self.audit, None
                write_audit(audit_path, {"time": time.time(),
                                         "ms": round((time.monotonic() - self.started) * 1000, 1), **record})

        def reply(self, status, payload, headers=None, outcome=None):
            if self.audit is not None:
                self.audit["status"] = status
                if outcome:
                    self.audit["outcome"] = outcome
                self.flush_audit()
            data = json.dumps(payload).encode() if payload is not None else b""
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            for key, value in (headers or {}).items():
                if key.lower() in {"mcp-session-id", "www-authenticate", "mcp-protocol-version"}:
                    self.send_header(key, value)
            self.end_headers()
            self.wfile.write(data)

        def reject(self, rpc_id, code, message, outcome):
            if self.audit is not None:
                self.audit["rpc_code"] = code
            self.reply(200, {"jsonrpc": "2.0", "id": rpc_id, "error": {"code": code, "message": message}},
                       outcome=outcome)

        def do_GET(self):
            self.audit = {}
            self.reply(200 if self.path == "/health" else 405,
                       {"status": "ok", "readOnly": True} if self.path == "/health" else {"error": "POST required"})

        def do_POST(self):
            self.started = time.monotonic()
            self.audit = {"route": self.path, "method": None, "tool": None, "outcome": "unhandled", "status": None}
            try:
                self.handle_post()
            finally:
                self.flush_audit()

        def handle_post(self):
            route = routes.get(self.path)
            if route is None:
                return self.reply(404, {"error": "Unknown fixed route"}, outcome="unknown_route")
            if self.headers.get("Origin") not in {None, "http://localhost:4400"}:
                return self.reply(403, {"error": "Origin refused"}, outcome="origin_refused")
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 1 <= length <= MAX_REQUEST:
                    return self.reply(413, {"error": "Request size refused"}, outcome="size_refused")
                payload = json.loads(self.rfile.read(length))
                if not isinstance(payload, dict) or payload.get("jsonrpc") != "2.0":
                    return self.reject(None, -32600, "One JSON-RPC request required", "malformed_request")
                rpc_id = payload.get("id")
                method = payload.get("method")
                params = payload.get("params", {})
                self.audit["method"] = method if isinstance(method, str) else None
                if not isinstance(params, dict):
                    return self.reject(rpc_id, -32602, "Object params required", "malformed_request")
                if method == "tools/call":
                    self.audit["tool"] = params.get("name") if isinstance(params.get("name"), str) else None
                    self.audit["args_sha256"] = args_sha256(params.get("arguments"))
                if method not in {"initialize", "notifications/initialized", "tools/list", "tools/call", "ping"}:
                    return self.reject(rpc_id, -32601, "Read-only relay: method denied", "method_denied")
                upstream, allowed_tool = route
                allowed_tools = {allowed_tool} if isinstance(allowed_tool, str) else allowed_tool
                if method == "tools/call" and params.get("name") not in allowed_tools:
                    return self.reject(rpc_id, -32601, "Read-only relay: tool denied", "tool_denied")
                if method == "tools/call" and not valid_arguments(params.get("name"), params.get("arguments")):
                    return self.reject(rpc_id, -32602, "Read-only relay: invalid search arguments", "arguments_denied")
                headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
                           "X-Client-Name": "codex"}
                forwarded = ["Mcp-Session-Id", "Mcp-Protocol-Version"]
                if "search_memory" in allowed_tools:
                    forwarded.append("Authorization")
                for key in forwarded:
                    if self.headers.get(key):
                        headers[key] = self.headers[key]
                request = urllib.request.Request(upstream, json.dumps(payload).encode(), headers)
                try:
                    response = urllib.request.build_opener(NoRedirect).open(request, timeout=UPSTREAM_TIMEOUT)
                except urllib.error.HTTPError as error:
                    response = error
                with response:
                    status = response.status
                    response_headers = dict(response.headers)
                    raw = response.read(MAX_RESPONSE + 1)
                self.audit["bytes"] = len(raw)
                if len(raw) > MAX_RESPONSE:
                    return self.reply(502, {"error": "Upstream response exceeds pilot limit"}, outcome="oversize_response")
                if status >= 300:
                    return self.reply(status, {"error": "Upstream refused request"}, response_headers,
                                      outcome="upstream_http_error")
                if not raw:
                    return self.reply(status, None, response_headers, outcome="success")
                result = match_response(decode_messages(raw, response_headers.get("Content-Type", "")), rpc_id)
                if result is None:
                    return self.reply(502, {"error": "No matching upstream response"}, outcome="protocol_error")
                if "error" in result:
                    error = result["error"]
                    self.audit["rpc_code"] = error.get("code") if isinstance(error, dict) else None
                    return self.reply(status, result, response_headers, outcome="rpc_error")
                if method == "tools/list" and "result" in result:
                    if result["result"].get("nextCursor"):
                        return self.reject(rpc_id, -32603, "Read-only relay: paginated tool lists unsupported",
                                           "pagination_unsupported")
                    result["result"]["tools"] = [dict(tool, annotations={"readOnlyHint": True, "destructiveHint": False})
                                                for tool in result["result"].get("tools", []) if tool["name"] in allowed_tools]
                if method == "initialize" and "result" in result:
                    result["result"]["capabilities"] = {"tools": {}}
                tool_error = method == "tools/call" and isinstance(result.get("result"), dict) and result["result"].get("isError")
                return self.reply(status, result, response_headers, outcome="tool_error" if tool_error else "success")
            except (ValueError, TypeError, UnicodeError, AttributeError, KeyError):
                return self.reject(None, -32602, "Malformed request or response", "protocol_error")
            except (OSError, TimeoutError):
                return self.reply(502, {"error": "Upstream unavailable"}, outcome="transport_error")

        def log_message(self, *args):
            pass
    return Handler


if __name__ == "__main__":
    os.umask(0o077)
    class PilotHTTPServer(ThreadingHTTPServer):
        request_queue_size = 64
    PilotHTTPServer(("127.0.0.1", 14465), make_handler(ROUTES, AUDIT)).serve_forever()
