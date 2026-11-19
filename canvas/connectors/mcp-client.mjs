// Minimal MCP client over streamable HTTP + OAuth (discovery, dynamic registration, PKCE).
// No dependencies. Tokens live in ~/.config/zs-canvas/ (mode 0600), never in this repo.
import { createServer } from "node:http";
import { createHash, randomBytes } from "node:crypto";
import { mkdir, readFile, writeFile, chmod, rename, unlink } from "node:fs/promises";
import { homedir } from "node:os";
import { join } from "node:path";

const confDir = () => process.env.ZS_CANVAS_CONF_DIR ?? join(homedir(), ".config", "zs-canvas");
const callbackPort = () => Number(process.env.ZS_CANVAS_CALLBACK_PORT ?? 53682);
const redirectUri = () => `http://localhost:${callbackPort()}/callback`;
const b64u = (b) => Buffer.from(b).toString("base64url");

// Errors expose only a status and an allowlisted code. Response bodies and server error text can echo
// credentials, so they are never copied into messages.
const OAUTH_CODES = new Set(["invalid_request", "invalid_client", "invalid_grant", "invalid_token", "invalid_scope", "unauthorized_client", "unsupported_grant_type", "access_denied", "server_error", "temporarily_unavailable", "insufficient_scope"]);
export function errCode(t) {
  try { const j = JSON.parse(t); const c = String(j.error ?? j.code ?? ""); return OAUTH_CODES.has(c) ? c : ""; } catch { return ""; }
}
// Last line of defence for anything that does reach a message: strip bearer values and long token-like runs.
export function redact(s) {
  return String(s).replace(/Bearer\s+\S+/gi, "Bearer [redacted]").replace(/[A-Za-z0-9._~+\/=-]{40,}/g, "[redacted]");
}

async function getJson(url, init) {
  const r = await fetch(url, init);
  const t = await r.text();
  const u = new URL(url);
  if (!r.ok) throw new Error(redact(`${init?.method ?? "GET"} ${u.origin}${u.pathname} -> ${r.status} ${errCode(t)}`.trim()));
  return parseJson(t);
}
// JSON.parse errors quote the input; keep the body out of the message.
function parseJson(t) { try { return JSON.parse(t); } catch { throw new Error("response was not valid JSON"); } }

async function readAuth(name) {
  try { return JSON.parse(await readFile(join(confDir(), `${name}.json`), "utf8")); } catch { return null; }
}
// Atomic: write a private temp file, then rename over the target.
async function writeAuth(name, data) {
  const dir = confDir();
  await mkdir(dir, { recursive: true, mode: 0o700 });
  await chmod(dir, 0o700);
  const p = join(dir, `${name}.json`);
  const tmp = `${p}.${process.pid}.${randomBytes(4).toString("hex")}.tmp`;
  try {
    await writeFile(tmp, JSON.stringify(data), { mode: 0o600 });
    await chmod(tmp, 0o600);
    await rename(tmp, p);
  } catch (e) { await unlink(tmp).catch(() => {}); throw e; }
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
    body: JSON.stringify({ client_name: "ZS Canvas connector", redirect_uris: [redirectUri()], grant_types: ["authorization_code", "refresh_token"], response_types: ["code"], token_endpoint_auth_method: "none", ...(scope ? { scope } : {}) }),
  });
  const verifier = b64u(randomBytes(32));
  const state = b64u(randomBytes(16));
  const url = new URL(meta.authorization_endpoint);
  url.search = new URLSearchParams({ response_type: "code", client_id: reg.client_id, redirect_uri: redirectUri(), code_challenge: b64u(createHash("sha256").update(verifier).digest()), code_challenge_method: "S256", state, resource: pr.resource, ...(scope ? { scope } : {}) }).toString();
  // Bind the loopback listeners first and fail fast if neither address is available.
  const servers = [];
  const stop = () => { for (const x of servers) { x.closeAllConnections?.(); x.close(); } };
  let onCallback;
  const callback = new Promise((resolve, reject) => {
    onCallback = { resolve, reject };
    setTimeout(() => { stop(); reject(new Error("sign-in timed out")); }, 300_000).unref();
  });
  callback.catch(() => {}); // the caller awaits `wait`; avoid an unhandled rejection if nobody does yet
  const handler = (req, res) => {
    const q = new URL(req.url, redirectUri()).searchParams;
    res.setHeader("connection", "close");
    // Ignore anything that is not the real callback (favicon, forged requests); only a matching state ends sign-in.
    if (q.get("state") !== state || (!q.get("code") && !q.get("error"))) { res.statusCode = 404; return res.end(); }
    res.end("Signed in. You can close this tab.");
    stop();
    if (q.get("error")) return onCallback.reject(new Error(OAUTH_CODES.has(q.get("error")) ? q.get("error") : "authorization_failed"));
    onCallback.resolve(q.get("code"));
  };
  const bound = await Promise.allSettled(["127.0.0.1", "::1"].map((host) => new Promise((resolve, reject) => {
    const x = createServer(handler);
    x.once("error", reject);
    x.listen(callbackPort(), host, () => { x.removeListener("error", reject); servers.push(x); resolve(); });
  })));
  if (!bound.some((r) => r.status === "fulfilled")) throw new Error(`sign-in callback port ${callbackPort()} is not available`);
  const wait = callback.then(async (code) => {
    const tok = await getJson(meta.token_endpoint, { method: "POST", headers: { "content-type": "application/x-www-form-urlencoded" }, body: new URLSearchParams({ grant_type: "authorization_code", code, redirect_uri: redirectUri(), client_id: reg.client_id, code_verifier: verifier, resource: pr.resource }) });
    await writeAuth(name, { mcpUrl, tokenEndpoint: meta.token_endpoint, clientId: reg.client_id, resource: pr.resource, accessToken: tok.access_token, refreshToken: tok.refresh_token, expiresAt: Date.now() + (tok.expires_in ?? 3600) * 1000 });
    return { signedIn: true };
  });
  wait.catch(() => {}); // callers await `wait`; a rejection must not be unhandled before they attach
  return { url: url.toString(), wait };
}

// One refresh per connection at a time: callers in this process share the result, and the credentials are
// re-read inside the lock so a refresh by another process is picked up instead of repeated.
const refreshing = new Map();
export async function freshToken(name) {
  const a = await readAuth(name);
  if (!a) throw new Error(`not signed in: run "node canvas/connectors/cli.mjs auth ${name}"`);
  if (Date.now() < a.expiresAt - 60_000) return a;
  if (!refreshing.has(name)) {
    const p = (async () => {
      const cur = (await readAuth(name)) ?? a;
      if (Date.now() < cur.expiresAt - 60_000) return cur;
      if (!cur.refreshToken) throw new Error(`token expired: sign in again (${name})`);
      const tok = await getJson(cur.tokenEndpoint, { method: "POST", headers: { "content-type": "application/x-www-form-urlencoded" }, body: new URLSearchParams({ grant_type: "refresh_token", refresh_token: cur.refreshToken, client_id: cur.clientId, resource: cur.resource }) });
      const n = { ...cur, accessToken: tok.access_token, refreshToken: tok.refresh_token ?? cur.refreshToken, expiresAt: Date.now() + (tok.expires_in ?? 3600) * 1000 };
      await writeAuth(name, n);
      return n;
    })().finally(() => refreshing.delete(name));
    refreshing.set(name, p);
  }
  return refreshing.get(name);
}

// Server-sent events: CRLF, CR or LF line ends; an event ends at a blank line; several data lines join with \n.
export function parseSse(text) {
  const out = [];
  for (const ev of text.replace(/\r\n?/g, "\n").split("\n\n")) {
    const data = ev.split("\n").filter((l) => l.startsWith("data:")).map((l) => l.slice(5).replace(/^ /, ""));
    if (!data.length) continue;
    try { out.push(JSON.parse(data.join("\n"))); } catch {}
  }
  return out;
}

async function rpc(a, sid, body) {
  const r = await fetch(a.mcpUrl, { method: "POST", headers: { "content-type": "application/json", accept: "application/json, text/event-stream", authorization: `Bearer ${a.accessToken}`, ...(sid ? { "mcp-session-id": sid } : {}) }, body: JSON.stringify(body) });
  const text = await r.text();
  if (!r.ok) throw new Error(redact(`MCP ${r.status} ${errCode(text)}`.trim()));
  const ct = r.headers.get("content-type") ?? "";
  let msg = null;
  if (ct.includes("text/event-stream")) msg = parseSse(text).find((m) => m.id === body.id) ?? null;
  else if (text) msg = parseJson(text);
  return { msg, sid: r.headers.get("mcp-session-id") ?? sid };
}

// Call one MCP tool. Returns the parsed JSON text content (or raw text).
export async function callTool(name, tool, args = {}) {
  const a = await freshToken(name);
  let { sid } = await rpc(a, null, { jsonrpc: "2.0", id: 1, method: "initialize", params: { protocolVersion: "2025-03-26", capabilities: {}, clientInfo: { name: "zs-canvas", version: "0.1" } } });
  await rpc(a, sid, { jsonrpc: "2.0", method: "notifications/initialized" });
  const { msg } = await rpc(a, sid, { jsonrpc: "2.0", id: 2, method: "tools/call", params: { name: tool, arguments: args } });
  if (msg?.error) throw new Error(`${tool}: JSON-RPC error ${Number.isInteger(msg.error.code) ? msg.error.code : "unknown"}`);
  if (msg?.result?.isError) throw new Error(`${tool}: tool reported an error`);
  const parts = (msg?.result?.content ?? []).filter((c) => c.type === "text").map((c) => c.text);
  for (const t of parts) { try { const j = JSON.parse(t); if (j && typeof j === "object") return j; } catch {} }
  return parts.join("\n");
}
