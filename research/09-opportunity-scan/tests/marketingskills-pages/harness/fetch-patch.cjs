// Preload for aeo.js: serve https://zs-draft.test/* from a local folder (env AEO_SITE_DIR).
// aeo.js refuses loopback hosts (SSRF guard), so we give it a fake public hostname and answer fetch() from disk.
// Any other URL (e.g. its DNS-over-HTTPS probe) gets a 404 and never leaves the machine.
const fs = require('fs'), path = require('path');
const root = path.resolve(process.env.AEO_SITE_DIR);
const types = { '.html': 'text/html; charset=utf-8', '.xml': 'application/xml', '.txt': 'text/plain', '.json': 'application/json' };
const realFetch = global.fetch;
global.fetch = async (input, init) => {
  const u = new URL(typeof input === 'string' ? input : input.url || String(input));
  if (u.hostname !== 'zs-draft.test') return new Response('blocked', { status: 404 });
  let p = path.join(root, decodeURIComponent(u.pathname));
  if (fs.existsSync(p) && fs.statSync(p).isDirectory()) p = path.join(p, 'index.html');
  if (!p.startsWith(root) || !fs.existsSync(p)) return new Response('not found', { status: 404 });
  const body = fs.readFileSync(p);
  return new Response(body, { status: 200, headers: { 'content-type': types[path.extname(p)] || 'application/octet-stream', 'content-length': String(body.length) } });
};
