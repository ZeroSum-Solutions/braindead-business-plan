#!/usr/bin/env node
import { beginAuth } from "./mcp-client.mjs";
const URLS = { savee: ["https://mcp.savee.com/mcp", "profile:read saves:read boards:read" /* read-only: the connector never writes */], rebrand: ["https://mcp.rebrand.gallery/mcp", undefined] };
const [cmd, ...rest] = process.argv.slice(2);
if (cmd === "auth") {
  const [u, scope] = URLS[rest[0]] ?? [];
  if (!u) { console.error("usage: cli.mjs auth savee|rebrand"); process.exit(2); }
  const { url, wait } = await beginAuth(rest[0], u, scope);
  console.log("OPEN THIS URL:", url);
  await wait; console.log("signed in");
} else { console.error("commands: auth <savee|rebrand>"); process.exit(2); }
