# Read-only Executor pilot

User authorized local installation and a comparison using existing MCP servers.

1. Verify existing sources and pin the official image. Done: ZS Design and ZS Memory tools/list responded; image pulled by digest.
2. Start loopback-only Docker service and complete first-run owner setup. Verify /health and authenticated dashboard.
3. Connect the two existing MCP endpoints. Limit gateway exposure to search_library and search_memory. Verify forbidden tool names cannot dispatch.
4. Run equivalent direct and composed read-only queries. Record result equivalence, timing, bytes, errors, and tool lists. Token savings need a model-level measurement; do not infer them from payload bytes.
5. Inspect configuration and pilot receipts independently. Publish a short results report and leave the local service usable.

Assumptions: use devszerosum@gmail.com for the new local owner; preserve existing global MCP configs; use local reference/memory data rather than client operational data; no new money. The pilot can succeed even if results show no performance improvement.
