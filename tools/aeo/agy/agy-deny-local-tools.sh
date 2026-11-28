#!/bin/bash
# agy PreToolUse hook for the zs_aeo gemini lane home (from zs-gemini-proxy, 2026-10-13; moved here 2026-11-27).
#
# Proxy callers send an Anthropic-style text request; they should not be able to
# make agy read files, run commands or call MCP tools on Devin's Mac. Only web
# search stays allowed. Unparsable payloads are denied.
#
# Image requests (2026-10-23): agy takes no image input on stdin, so the proxy writes
# the request's images to a per-request folder and the model opens them with read_file.
# The proxy sets ZS_PROXY_IMAGE_DIR to that folder in the child env; read_file is allowed
# for a regular file directly inside it, nothing else. Paths are resolved (.. and
# links) before the check.
#
# `finish` is how agy returns the answer under --json-schema (checked 2026-10-23: with
# it denied, the model reports "the call is blocked" and the reply is not clean JSON).
# It only hands the final text back; it touches nothing on this machine.
payload=$(cat)
name=$(printf '%s' "$payload" | jq -r '.toolCall.name // empty' 2>/dev/null)
allow() { printf '%s\n' '{"decision":"allow"}'; exit 0; }
deny() { printf '%s\n' '{"decision":"deny","reason":"Tools that touch this machine are disabled for proxy requests. Answer from your own knowledge, or use search_web."}'; exit 0; }
case "$name" in
  search_web|finish) allow ;;
  read_file)
    # agy decodes tool args case-insensitively, so {"Path":ok,"path":"/etc/hosts"} would
    # read the second key (Sol review, 2026-10-23). Check EVERY argument whose name looks
    # like a location, and require the canonical "Path" to be present and unique.
    dir=${ZS_PROXY_IMAGE_DIR:-}
    [ -n "$dir" ] || { deny; }
    real_dir=$(cd "$dir" 2>/dev/null && pwd -P) || { deny; }
    canon=$(printf '%s' "$payload" | jq -r '[.toolCall.args | keys[] | select(. == "Path")] | length' 2>/dev/null)
    [ "$canon" = "1" ] || { deny; }
    n=0
    while IFS= read -r -d '' path; do
      n=$((n + 1))
      [[ "$path" == /* ]] || { deny; }
      parent=$(cd "$(dirname "$path")" 2>/dev/null && pwd -P) || { deny; }
      real="$parent/$(basename "$path")"
      [ "$parent" = "$real_dir" ] && [ -f "$real" ] && [ ! -L "$real" ] || { deny; }
    done < <(printf '%s' "$payload" | jq -j '.toolCall.args | to_entries[] | select(.key | ascii_downcase | test("path|file|uri|url|dir|name|target|source")) | (.value | if type == "string" then . else "\u0000not-a-path" end), "\u0000"' 2>/dev/null)
    [ "$n" -ge 1 ] && allow
    ;;
esac
deny
