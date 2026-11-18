"""Launch the scoped Executor MCP connection. Tokens stay in Vault/process memory.

The bearer is fixed for the life of this process. oauth() guarantees it outlives one model run
(MODEL_RUN_SECONDS) plus STARTUP_MARGIN. A longer interactive session gets HTTP 401 after expiry
and must be restarted; the next launch refreshes.
"""
import os
from mcp_client import RESOURCE, oauth

bundle = oauth()
os.environ["EXECUTOR_LOCAL_PILOT_TOKEN"] = bundle["access_token"]
os.execv("/Users/zero-suminc./.local/share/mise/installs/node/24/bin/node", [
    "node", "/Users/zero-suminc./.local/mcp/node_modules/mcp-remote/dist/proxy.js",
    RESOURCE, "--header", "Authorization: Bearer ${EXECUTOR_LOCAL_PILOT_TOKEN}",
])
