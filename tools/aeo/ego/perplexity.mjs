// Capture Perplexity (free web UI) answers in EGO Lite. Run: ego-browser nodejs < perplexity.mjs
// Set the prompts path and output path first (see usage below); both are required. Slow and polite on purpose: one query per ~33 s, free account, no API.
// Streaming answers can be cut off at 25 s: re-open the saved session URL later and read again.
// Afterwards finish the task space in a separate script: task.finish({keep:[]}).
// Paths come from the command line or the environment. The script is piped to ego-browser, so the
// environment form is the usual one: ZS_AEO_PROMPTS=<prompts.json> ZS_AEO_OUT=<raw.json> ego-browser nodejs < perplexity.mjs
const argv = process.argv.slice(2).filter(a => !a.endsWith(".mjs"));
const PROMPTS_JSON = argv[0] || process.env.ZS_AEO_PROMPTS;
const OUT = argv[1] || process.env.ZS_AEO_OUT;
if (!PROMPTS_JSON || !OUT) {
  console.error("usage: ZS_AEO_PROMPTS=<prompts.json> ZS_AEO_OUT=<raw-output.json> ego-browser nodejs < perplexity.mjs\n   or: node perplexity.mjs <prompts.json> <raw-output.json>   (both paths are required)");
  process.exit(2);
}
const fs = await import("node:fs/promises");
const prompts = JSON.parse(await fs.readFile(PROMPTS_JSON, "utf8"));
const task = await taskSpace("perplexity free baseline");
const page = task.page("p1");
const out = [];
for (const p of prompts) {
  await page.goto("https://www.perplexity.ai/search/new?q=" + encodeURIComponent(p.q));
  await new Promise(r => setTimeout(r, 25000));
  const r = await page.evaluate(() => {
    const root = document.querySelector('main') || document.body;
    const host = h => { try { return new URL(h).hostname.toLowerCase(); } catch { return ""; } };
    return {
      url: location.href, text: root.innerText,  // main only: the Recents sidebar is not answer text
      links: [...root.querySelectorAll('a[href^="http"]')]
        .filter(a => !a.closest('nav, aside, header, footer')).map(a => a.href)
        .filter(h => { const n = host(h); return n && !/(^|\.)perplexity\.ai$/.test(n); })};
  });
  out.push({ id: p.id, q: p.q, ...r });
  await new Promise(r => setTimeout(r, 8000));
}
await fs.writeFile(OUT, JSON.stringify({ date: new Date().toISOString().slice(0, 10), engine: "perplexity", results: out }, null, 1));
console.log("saved", out.length);
