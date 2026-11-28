// Capture Google AI Mode answers in EGO Lite (signed in). Run: ego-browser nodejs < google_ai_mode.mjs
// Set the prompts path and output path first (see usage below); both are required. If a dialog intercepts clicks, use page.mouse.click(x, y).
// A CAPTCHA page is recorded as captcha:true and skipped; hand it to a person.
// Paths come from the command line or the environment. The script is piped to ego-browser, so the
// environment form is the usual one: ZS_AEO_PROMPTS=<prompts.json> ZS_AEO_OUT=<raw.json> ego-browser nodejs < google_ai_mode.mjs
const argv = process.argv.slice(2).filter(a => !a.endsWith(".mjs"));
const PROMPTS_JSON = argv[0] || process.env.ZS_AEO_PROMPTS;
const OUT = argv[1] || process.env.ZS_AEO_OUT;
if (!PROMPTS_JSON || !OUT) {
  console.error("usage: ZS_AEO_PROMPTS=<prompts.json> ZS_AEO_OUT=<raw-output.json> ego-browser nodejs < google_ai_mode.mjs\n   or: node google_ai_mode.mjs <prompts.json> <raw-output.json>   (both paths are required)");
  process.exit(2);
}
const fs = await import("node:fs/promises");
const prompts = JSON.parse(await fs.readFile(PROMPTS_JSON, "utf8"));
const task = await taskSpace("google ai mode baseline");
const page = task.page("g1");
const out = [];
for (const p of prompts) {
  await page.goto("https://www.google.com/search?udm=50&q=" + encodeURIComponent(p.q));
  await new Promise(r => setTimeout(r, 20000));
  const r = await page.evaluate(() => {
    // querySelector('main, #main, body') returns the first match in tree order (body); pick main first.
    const root = document.querySelector('main') || document.querySelector('#main') || document.body;
    const host = h => { try { return new URL(h).hostname.toLowerCase(); } catch { return ""; } };
    return {
      text: document.body.innerText,
      links: [...root.querySelectorAll('a[href^="http"]')]
        .filter(a => !a.closest('nav, aside, header, footer')).map(a => a.href)
        .filter(h => { const n = host(h); return n && !/(^|\.)google\.[a-z.]+$/.test(n) && !/(^|\.)gstatic\.com$/.test(n); }),
      captcha: /unusual traffic|captcha/i.test(document.body.innerText)};
  });
  out.push({ id: p.id, q: p.q, ...r });
  if (r.captcha) { console.log("captcha at prompt", p.id, "- stopping; hand this page to a person"); break; }
  await new Promise(r => setTimeout(r, 8000));
}
await fs.writeFile(OUT, JSON.stringify({ date: new Date().toISOString().slice(0, 10), engine: "google_ai_mode", results: out }, null, 1));
console.log("saved", out.length);
