// Before/after screenshots of proposed changes on the live page (ZAB-198).
// Reads one job as JSON on stdin:
//   {chrome, proxy, url, out_dir, prefix, sizes: {name: [w, h]}, css: "...", attrs: [{tag, match: {k: v}, set: {k: v} | "aria-from-text"}], focus: "selector"}
// Every request goes through the public-only proxy. Writes <prefix>-<size>-before.png and -after.png, and prints a JSON
// report (which screenshots exist, how many elements each change touched, the spoken names before/after).
import puppeteer from "puppeteer-core";
import { readFileSync } from "node:fs";
import { join } from "node:path";

const job = JSON.parse(readFileSync(0, "utf8"));
const browser = await puppeteer.launch({
  executablePath: job.chrome,
  headless: true,
  args: [`--proxy-server=http://127.0.0.1:${job.proxy}`, "--proxy-bypass-list=<-loopback>", "--no-first-run", "--disable-gpu"],
});
const report = { shots: {}, touched: {}, names: [] };

async function settle(page) {
  try { await page.waitForNetworkIdle({ idleTime: 800, timeout: 15000 }); } catch {}
  await new Promise(r => setTimeout(r, 1200));   // let scripted layouts and fonts finish
}

async function reveal(page, sel) {
  // Labels that only appear on hover: hover the element's own control (button, link, list item) and look again.
  const handle = await page.evaluateHandle(sel => {
    const el = document.querySelector(sel);
    const host = el && el.closest("a,button,[role=button],li,figure,article");
    if (!host) return null;
    host.scrollIntoView({ block: "center", inline: "center" });
    return host;
  }, sel);
  const el = handle.asElement();
  if (el) { try { await el.hover(); await new Promise(r => setTimeout(r, 500)); } catch {} }
}

async function shoot(page, file) {
  if (job.focus) await reveal(page, job.focus);
  if (job.focus) {
    const box = await page.evaluate(sel => {
      // the first matching element that is really on screen (some are hidden until hover, or sit in a scrolling canvas)
      const visible = el => {
        const cs = getComputedStyle(el);
        const r = el.getBoundingClientRect();
        return r.width > 2 && r.height > 2 && cs.visibility !== "hidden" && cs.display !== "none" && parseFloat(cs.opacity || "1") > 0.05;
      };
      const el = [...document.querySelectorAll(sel)].find(e => !e.closest("#__bd_swatch") && visible(e));
      if (!el) return null;
      el.scrollIntoView({ block: "center", inline: "center" });
      const r = el.getBoundingClientRect();
      if (r.bottom < 0 || r.right < 0 || r.top > innerHeight || r.left > innerWidth) return null;
      return { x: r.left, y: r.top, w: r.width, h: r.height };
    }, job.focus);
    if (!box && job.swatch_bg) {
      // Not on screen (hidden until a hover, a view switch, a scroll): show a copy of the real element, with its own
      // font and text, on the real background colour. The injected CSS rule applies to the copy too.
      const ok = await page.evaluate((sel, bg) => {
        const src = [...document.querySelectorAll(sel)].find(e => !e.closest("#__bd_swatch"));
        if (!src) return false;
        let card = document.getElementById("__bd_swatch");
        if (!card) {
          card = document.createElement("div");
          card.id = "__bd_swatch";
          card.style.cssText = `position:fixed;top:24px;left:24px;z-index:2147483647;padding:28px 36px;background:${bg};` +
                               "border:1px solid #999;border-radius:6px;min-width:160px";
          document.body.appendChild(card);
        }
        card.innerHTML = "";
        const cs = getComputedStyle(src);
        const clone = src.cloneNode(true);
        for (const k of ["color", "font-family", "font-size", "font-weight", "font-style", "letter-spacing", "text-transform", "line-height"])
          clone.style.setProperty(k, cs.getPropertyValue(k));
        clone.style.setProperty("display", "inline-block");
        clone.style.setProperty("visibility", "visible");
        clone.style.setProperty("opacity", "1");
        clone.style.setProperty("transform", "none");
        clone.style.setProperty("position", "static");
        if (!clone.textContent.trim()) clone.textContent = "Sample 01";
        card.appendChild(clone);
        return true;
      }, job.focus, job.swatch_bg);
      if (ok) {
        const r = await page.evaluate(() => { const b = document.getElementById("__bd_swatch").getBoundingClientRect(); return { x: b.left, y: b.top, w: b.width, h: b.height }; });
        report.notes = (report.notes || []).concat([`${job.focus} isn't on screen by default: shown as a copy on its background`]);
        await page.screenshot({ path: file, clip: { x: r.x - 8, y: r.y - 8, width: r.w + 16, height: r.h + 16 } });
        return true;
      }
    }
    if (!box) report.notes = (report.notes || []).concat([`no visible ${job.focus} on screen: full view shown`]);
    if (box) {
      await new Promise(r => setTimeout(r, 400));
      const vp = page.viewport();
      const pad = 160;
      const x = Math.max(0, box.x - pad), y = Math.max(0, box.y - pad);
      const clip = { x, y, width: Math.min(vp.width - x, box.w + 2 * pad), height: Math.min(vp.height - y, box.h + 2 * pad) };
      if (clip.width > 20 && clip.height > 20) { await page.screenshot({ path: file, clip }); return true; }
    }
  }
  await page.screenshot({ path: file });
  return true;
}

if (job.probe) {
  // Read the real styles of the first matching element: its own colour and opacity, and the faded parents.
  const page = await browser.newPage();
  try {
    await page.goto(job.url, { waitUntil: "domcontentloaded", timeout: 45000 });
    await settle(page);
    report.probe = await page.evaluate(sel => {
      const el = [...document.querySelectorAll(sel)][0];
      if (!el) return null;
      const cs = getComputedStyle(el);
      let parentOpacity = 1, e = el.parentElement;
      while (e && e !== document.documentElement) { parentOpacity *= parseFloat(getComputedStyle(e).opacity || "1"); e = e.parentElement; }
      return { color: cs.color, opacity: parseFloat(cs.opacity || "1"), parentOpacity };
    }, job.focus);
  } catch (e) { report.error = String(e && e.message || e).slice(0, 300); }
  await browser.close();
  console.log(JSON.stringify(report));
  process.exit(0);
}

try {
  for (const [size, [w, h]] of Object.entries(job.sizes)) {
    const page = await browser.newPage();
    await page.setViewport({ width: w, height: h });
    await page.goto(job.url, { waitUntil: "domcontentloaded", timeout: 45000 });
    await settle(page);
    const before = join(job.out_dir, `${job.prefix}-${size}-before.png`);
    if (!job.names_only) await shoot(page, before);
    const res = await page.evaluate((css, attrs) => {
      const out = { touched: [], names: [] };
      if (css) {
        const s = document.createElement("style");
        s.textContent = css;
        document.head.appendChild(s);
      }
      for (const a of attrs) {
        let n = 0;
        for (const el of document.getElementsByTagName(a.tag)) {
          if (!Object.entries(a.match).every(([k, v]) => el.getAttribute(k) === v)) continue;
          if (a.set === "aria-from-text") {
            const text = (el.innerText || "").replace(/\s+/g, " ").trim();
            if (!text) continue;
            if (out.names.length < 5) out.names.push({ before: el.getAttribute("aria-label") || "", after: text });
            el.setAttribute("aria-label", text);
          } else {
            for (const [k, v] of Object.entries(a.set)) el.setAttribute(k, v);
          }
          n++;
        }
        out.touched.push(n);
      }
      return out;
    }, job.css || "", job.attrs || []);
    await new Promise(r => setTimeout(r, 300));
    const after = join(job.out_dir, `${job.prefix}-${size}-after.png`);
    if (!job.names_only) {
      await shoot(page, after);
      report.shots[size] = [`${job.prefix}-${size}-before.png`, `${job.prefix}-${size}-after.png`];
    }
    report.touched[size] = res.touched;
    if (!report.names.length) report.names = res.names;
    await page.close();
  }
} catch (e) {
  report.error = String(e && e.message || e).slice(0, 300);
} finally {
  await browser.close();
}
console.log(JSON.stringify(report));
