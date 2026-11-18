"""Expose only the relay's memory search to the direct-MCP model control."""
import os
from mcp_client import vault
os.environ['EXECUTOR_SOURCE_MEMORY_TOKEN']=vault('zs_memory_token_codex')
os.execv('/Users/zero-suminc./.local/share/mise/installs/node/24/bin/node',[
 'node','/Users/zero-suminc./.local/mcp/node_modules/mcp-remote/dist/proxy.js',
 'http://127.0.0.1:14465/memory/mcp','--header','Authorization: Bearer ${EXECUTOR_SOURCE_MEMORY_TOKEN}'])
