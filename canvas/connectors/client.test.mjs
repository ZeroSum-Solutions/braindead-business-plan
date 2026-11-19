import test from "node:test";
import assert from "node:assert/strict";
import { createServer } from "node:http";
import { mkdtemp, readFile, writeFile, stat, readdir } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";

const conf = await mkdtemp(join(tmpdir(), "zs-conf-"));
process.env.ZS_CANVAS_CONF_DIR = conf;
const TEST_PORT = 53000 + Math.floor(Math.random() * 500);
process.env.ZS_CANVAS_CALLBACK_PORT = String(TEST_PORT);
const { beginAuth, callTool, freshToken, parseSse, redact } = await import("./mcp-client.mjs");

const FAKE = "sk_live_" + "A1b2C3d4E5f6G7h8I9j0K1l2M3n4O5p6Q7r8S9t0"; // fake 48-char token
const listen = (h) => new Promise((res) => { const s = createServer(h); s.listen(0, "127.0.0.1", () => res(s)); });
const shut = (s) => { s?.closeAllConnections?.(); s?.close(); };
const base = (s) => `http://127.0.0.1:${s.address().port}`;
const readBody = (req) => new Promise((r) => { let b = ""; req.on("data", (d) => (b += d)); req.on("end", () => r(b)); });
const seed = (name, extra) => writeFile(join(conf, `${name}.json`), JSON.stringify({ mcpUrl: "", tokenEndpoint: "", clientId: "c", resource: "r", accessToken: "old", refreshToken: "rt", expiresAt: 0, ...extra }));

test("parseSse handles CRLF, CR and multi-line data fields", () => {
  const body = 'event: message\r\ndata: {"id":1,\r\ndata: "result":{"ok":true}}\r\n\r\nevent: message\r\ndata: {"id":2}\r\n\r\n';
  assert.deepEqual(parseSse(body), [{ id: 1, result: { ok: true } }, { id: 2 }]);
  assert.deepEqual(parseSse('data: {"id":3}\n\n'), [{ id: 3 }]);
  assert.deepEqual(parseSse('data: {"id":4}\r\r'), [{ id: 4 }]);
});

test("redact strips bearer values and long token-like runs", () => {
  assert.ok(!redact(`bad Bearer ${FAKE} here`).includes(FAKE));
  assert.ok(!redact(`token ${FAKE}`).includes(FAKE));
});

test("concurrent refreshes share one token request and write the file atomically with mode 0600", async () => {
  let calls = 0;
  const tokenSrv = await listen(async (req, res) => { calls++; await readBody(req); await new Promise((r) => setTimeout(r, 50)); res.setHeader("content-type", "application/json"); res.end(JSON.stringify({ access_token: "new", refresh_token: "rt2", expires_in: 3600 })); });
  await seed("conc", { tokenEndpoint: `${base(tokenSrv)}/token` });
  const [a, b, c] = await Promise.all([freshToken("conc"), freshToken("conc"), freshToken("conc")]);
  shut(tokenSrv);
  assert.equal(calls, 1);
  assert.deepEqual([a.accessToken, b.accessToken, c.accessToken], ["new", "new", "new"]);
  assert.equal((await stat(join(conf, "conc.json"))).mode & 0o777, 0o600);
  assert.equal(JSON.parse(await readFile(join(conf, "conc.json"), "utf8")).refreshToken, "rt2");
  assert.ok(!(await readdir(conf)).some((n) => n.endsWith(".tmp")));
});

test("a refresh error exposes status and an allowlisted code only, never the body", async () => {
  const tokenSrv = await listen(async (req, res) => { await readBody(req); res.statusCode = 400; res.end(JSON.stringify({ error: "invalid_grant", error_description: `refresh_token ${FAKE} revoked` })); });
  await seed("bad", { tokenEndpoint: `${base(tokenSrv)}/token` });
  await assert.rejects(freshToken("bad"), (e) => { assert.match(e.message, /400 invalid_grant/); assert.ok(!e.message.includes(FAKE)); return true; });
  shut(tokenSrv);
});

test("callTool reads an SSE (CRLF, split data) response and hides server error text", async () => {
  let mode = "ok";
  const mcp = await listen(async (req, res) => {
    const msg = JSON.parse(await readBody(req) || "{}");
    if (!msg.id) { res.statusCode = 202; return res.end(); }
    res.setHeader("mcp-session-id", "s1");
    if (msg.method === "initialize") { res.setHeader("content-type", "application/json"); return res.end(JSON.stringify({ jsonrpc: "2.0", id: msg.id, result: {} })); }
    res.setHeader("content-type", "text/event-stream");
    if (mode === "rpcerror") return res.end(`data: ${JSON.stringify({ jsonrpc: "2.0", id: msg.id, error: { code: -32000, message: `bad token ${FAKE}` } })}\r\n\r\n`);
    const lines = JSON.stringify({ jsonrpc: "2.0", id: msg.id, result: { content: [{ type: "text", text: '{"hello":"world"}' }] } }, null, 1).split("\n");
    res.end(`event: message\r\n${lines.map((l) => `data: ${l}`).join("\r\n")}\r\n\r\n`);
  });
  await seed("sse", { mcpUrl: `${base(mcp)}/mcp`, accessToken: FAKE, expiresAt: Date.now() + 3600_000 });
  assert.deepEqual(await callTool("sse", "t"), { hello: "world" });
  mode = "rpcerror";
  await assert.rejects(callTool("sse", "t"), (e) => { assert.ok(!e.message.includes(FAKE)); assert.match(e.message, /-32000/); return true; });
  const http401 = await listen(async (req, res) => { await readBody(req); res.statusCode = 401; res.end(JSON.stringify({ error: "invalid_token", error_description: FAKE })); });
  await seed("e401", { mcpUrl: `${base(http401)}/mcp`, accessToken: FAKE, expiresAt: Date.now() + 3600_000 });
  await assert.rejects(callTool("e401", "t"), (e) => { assert.ok(!e.message.includes(FAKE)); assert.match(e.message, /401 invalid_token/); return true; });
  shut(mcp); shut(http401);
});

function oauthServer() {
  return listen(async (req, res) => {
    const u = new URL(req.url, "http://x"); const b = await readBody(req);
    res.setHeader("content-type", "application/json");
    const o = `http://${req.headers.host}`;
    if (u.pathname.startsWith("/.well-known/oauth-protected-resource")) return res.end(JSON.stringify({ resource: `${o}/mcp`, authorization_servers: [o] }));
    if (u.pathname.startsWith("/.well-known/oauth-authorization-server")) return res.end(JSON.stringify({ authorization_endpoint: `${o}/authorize`, token_endpoint: `${o}/token`, registration_endpoint: `${o}/register` }));
    if (u.pathname === "/register") return res.end(JSON.stringify({ client_id: "cid" }));
    if (u.pathname === "/token") { assert.match(b, /code_verifier=/); return res.end(JSON.stringify({ access_token: "at", refresh_token: "rt", expires_in: 3600 })); }
    res.statusCode = 404; res.end("{}");
  });
}

test("callback: forged requests are ignored, the real one finishes sign-in and stores 0600 credentials", async () => {
  const as = await oauthServer();
  const { url, wait } = await beginAuth("cb", `${base(as)}/mcp`, "profile:read");
  const state = new URL(url).searchParams.get("state");
  assert.equal(new URL(url).searchParams.get("scope"), "profile:read");
  assert.equal((await fetch(`http://127.0.0.1:${TEST_PORT}/callback?code=x&state=forged`)).status, 404);
  assert.equal((await fetch(`http://127.0.0.1:${TEST_PORT}/favicon.ico`)).status, 404);
  assert.equal((await fetch(`http://127.0.0.1:${TEST_PORT}/callback?code=good&state=${state}`)).status, 200);
  assert.deepEqual(await wait, { signedIn: true });
  assert.equal((await stat(join(conf, "cb.json"))).mode & 0o777, 0o600);
  shut(as);
});

test("callback failure: beginAuth fails fast when no loopback address can bind", async () => {
  const as = await oauthServer();
  const blockers = await Promise.all(["127.0.0.1", "::1"].map((h) => new Promise((res) => { const s = createServer(); s.once("error", () => res(null)); s.listen(TEST_PORT, h, () => res(s)); })));
  await assert.rejects(beginAuth("busy", `${base(as)}/mcp`, "profile:read"), /not available/);
  for (const s of blockers) shut(s);
  shut(as);
});

test("callback failure: an error callback rejects wait with an allowlisted code", async () => {
  const as = await oauthServer();
  const { url, wait } = await beginAuth("denied", `${base(as)}/mcp`, "profile:read");
  const state = new URL(url).searchParams.get("state");
  await fetch(`http://127.0.0.1:${TEST_PORT}/callback?error=access_denied&state=${state}`);
  await assert.rejects(wait, /access_denied/);
  shut(as);
});
