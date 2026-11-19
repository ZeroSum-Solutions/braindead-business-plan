// Minimal MCP client over streamable HTTP + OAuth (discovery, dynamic registration, PKCE).
// No dependencies. Tokens live in ~/.config/zs-canvas/ (mode 0600), never in this repo.
import { createServer } from "node:http";
import { createHash, randomBytes } from "node:crypto";
import { mkdir, readFile, writeFile, chmod } from "node:fs/promises";
import { homedir } from "node:os";
import { join } from "node:path";

const CONF = join(homedir(), ".config", "zs-canvas");
export const CALLBACK_PORT = 53682;
const REDIRECT = `http://localhost:${CALLBACK_PORT}/callback`;
const b64u = (b) => Buffer.from(b).toString("base64url");

// Error text without response bodies: a body can echo credentials.
function errCode(t) { try { const j = JSON.parse(t); return String(j.error ?? j.code ?? "").slice(0, 60); } catch { return ""; } }

async function getJson(url, init) {
  const r = await fetch(url, init);
  const t = await r.text();
  if (!r.ok) throw new Error(`${init?.method ?? "GET"} ${new URL(url).origin}${new URL(url).pathname} -> ${r.status} ${errCode(t)}`);
  return JSON.parse(t);
}

async function readAuth(name) {
  try { return JSON.parse(await readFile(join(CONF, `${name}.json`), "utf8")); } catch { return null; }
}
async function writeAuth(name, data) {
  await mkdir(CONF, { recursive: true, mode: 0o700 });
  const p = join(CONF, `${name}.json`);
  await writeFile(p, JSON.stringify(data), { mode: 0o600 });
  await chmod(p, 0o600);
}

// Step 1 of sign-in. Registers a client, returns the URL to open and a function that waits for the callback.
export async function beginAuth(name, mcpUrl, scope) {
  const origin = new URL(mcpUrl).origin;
  const pr = await getJson(`${origin}/.well-known/oauth-protected-resource${new URL(mcpUrl).pathname === "/" ? "" : new URL(mcpUrl).pathname}`)
    .catch(() => getJson(`${origin}/.well-known/oauth-protected-resource`));
  const issuer = pr.authorization_servers[0];
  const u = new URL(issuer);
  const meta = await getJson(`${u.origin}/.well-known/oauth-authorization-server${u.pathname === "/" ? "" : u.pathname}`);
  const reg = await getJson(meta.registration_endpoint, {
    method: "POST", headers: { "content-type": "application/json" },
    body: JSON.stringify({ client_name: "ZS Canvas connector", redirect_uris: [REDIRECT], grant_types: ["authorization_code", "refresh_token"], response_types: ["code"], token_endpoint_auth_method: "none", ...(scope ? { scope } : {}) }),
  });
  const verifier = b64u(randomBytes(32));
  const state = b64u(randomBytes(16));
  const url = new URL(meta.authorization_endpoint);
  url.search = new URLSearchParams({ response_type: "code", client_id: reg.client_id, redirect_uri: REDIRECT, code_challenge: b64u(createHash("sha256").update(verifier).digest()), code_challenge_method: "S256", state, resource: pr.resource, ...(scope ? { scope } : {}) }).toString();
  const wait = new Promise((resolve, reject) => {
    const servers = [];
    const done = (fn, v) => { for (const x of servers) { x.closeAllConnections?.(); x.close(); } fn(v); };
    const handler = (req, res) => {
      const q = new URL(req.url, REDIRECT).searchParams;
      res.setHeader("connection", "close");
      // Ignore anything that is not the real callback (favicon, forged requests); only a matching state ends sign-in.
      if (q.get("state") !== state || (!q.get("code") && !q.get("error"))) { res.statusCode = 404; return res.end(); }
      res.end("Signed in. You can close this tab.");
      if (q.get("error")) return done(reject, new Error(q.get("error")));
      done(resolve, q.get("code"));
    };
    for (const host of ["127.0.0.1", "::1"]) {
      const x = createServer(handler);
      x.on("error", () => {});
      x.listen(CALLBACK_PORT, host);
      servers.push(x);
    }
    setTimeout(() => done(reject, new Error("sign-in timed out")), 300_000).unref();
  }).then(async (code) => {
    const tok = await getJson(meta.token_endpoint, { method: "POST", headers: { "content-type": "application/x-www-form-urlencoded" }, body: new URLSearchParams({ grant_type: "authorization_code", code, redirect_uri: REDIRECT, client_id: reg.client_id, code_verifier: verifier, resource: pr.resource }) });
    await writeAuth(name, { mcpUrl, tokenEndpoint: meta.token_endpoint, clientId: reg.client_id, resource: pr.resource, accessToken: tok.access_token, refreshToken: tok.refresh_token, expiresAt: Date.now() + (tok.expires_in ?? 3600) * 1000 });
    return { signedIn: true };
  });
  return { url: url.toString(), wait };
}

async function freshToken(name) {
  const a = await readAuth(name);
  if (!a) throw new Error(`not signed in: run "node canvas/connectors/cli.mjs auth ${name}"`);
  if (Date.now() < a.expiresAt - 60_000) return a;
  if (!a.refreshToken) throw new Error(`token expired: sign in again (${name})`);
  const tok = await getJson(a.tokenEndpoint, { method: "POST", headers: { "content-type": "application/x-www-form-urlencoded" }, body: new URLSearchParams({ grant_type: "refresh_token", refresh_token: a.refreshToken, client_id: a.clientId, resource: a.resource }) });
  const n = { ...a, accessToken: tok.access_token, refreshToken: tok.refresh_token ?? a.refreshToken, expiresAt: Date.now() + (tok.expires_in ?? 3600) * 1000 };
  await writeAuth(name, n);
  return n;
}

async function rpc(a, sid, body) {
  const r = await fetch(a.mcpUrl, { method: "POST", headers: { "content-type": "application/json", accept: "application/json, text/event-stream", authorization: `Bearer ${a.accessToken}`, ...(sid ? { "mcp-session-id": sid } : {}) }, body: JSON.stringify(body) });
  const text = await r.text();
  if (!r.ok) throw new Error(`MCP ${r.status} ${errCode(text)}`);
  const ct = r.headers.get("content-type") ?? "";
  let msg = null;
  if (ct.includes("text/event-stream")) {
    for (const ev of text.split("\n\n")) {
      const d = ev.split("\n").filter((l) => l.startsWith("data:")).map((l) => l.slice(5).trim()).join("");
      if (d) { const m = JSON.parse(d); if (m.id === body.id) msg = m; }
    }
  } else if (text) msg = JSON.parse(text);
  return { msg, sid: r.headers.get("mcp-session-id") ?? sid };
}

// Call one MCP tool. Returns the parsed JSON text content (or raw text).
export async function callTool(name, tool, args = {}) {
  const a = await freshToken(name);
  let { sid } = await rpc(a, null, { jsonrpc: "2.0", id: 1, method: "initialize", params: { protocolVersion: "2025-03-26", capabilities: {}, clientInfo: { name: "zs-canvas", version: "0.1" } } });
  await rpc(a, sid, { jsonrpc: "2.0", method: "notifications/initialized" });
  const { msg } = await rpc(a, sid, { jsonrpc: "2.0", id: 2, method: "tools/call", params: { name: tool, arguments: args } });
  if (msg?.error) throw new Error(`${tool}: ${msg.error.message}`);
  if (msg?.result?.isError) throw new Error(`${tool}: ${"tool reported an error"}`);
  const parts = (msg?.result?.content ?? []).filter((c) => c.type === "text").map((c) => c.text);
  for (const t of parts) { try { const j = JSON.parse(t); if (j && typeof j === "object") return j; } catch {} }
  return parts.join("\n");
}
