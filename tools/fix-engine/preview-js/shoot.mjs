// Before/after screenshots of proposed changes on the live page (ZAB-198).
// Reads one job as JSON on stdin:
//   {chrome, proxy, url, out_dir, prefix, sizes: {name: [w, h]}, css: "...", attrs: [{tag, match: {k: v}, set: {k: v} | "aria-from-text"}], focus: "selector"}
// Every request goes through the public-only proxy. Writes <prefix>-<size>-before.png and -after.png, and prints a JSON
// report (which screenshots exist, how many elements each change touched, the spoken names before/after).
import puppeteer from "puppeteer-core";
import { readFileSync } from "node:fs";
import { join } from "node:path";
import { closePopups, readOnly } from "./readonly.mjs";
const BLOCKED = { count: 0, methods: {} };

const job = JSON.parse(readFileSync(0, "utf8"));
const browser = await puppeteer.launch({
  executablePath: job.chrome,
  headless: true,
  args: [`--proxy-server=http://127.0.0.1:${job.proxy}`, "--proxy-bypass-list=<-loopback>", "--no-first-run", "--disable-gpu",
         // WebRTC can open UDP connections that skip the proxy: allow only proxied traffic
         "--force-webrtc-ip-handling-policy=disable_non_proxied_udp", "--webrtc-ip-handling-policy=disable_non_proxied_udp"],
});
closePopups(browser);   // new windows a click opens are closed, so nothing escapes the read-only guard
const report = { shots: {}, touched: {}, names: [] };

async function newPage() {
  const page = await browser.newPage();
  await readOnly(page, BLOCKED);   // nothing but reads leaves the browser: no form posts or API writes on the live site
  await page.evaluateOnNewDocument(() => {   // no peer connections at all (belt and braces with the flags above)
    for (const k of ["RTCPeerConnection", "webkitRTCPeerConnection", "RTCDataChannel"]) { try { delete window[k]; window[k] = undefined; } catch {} }
  });
  return page;
}

async function settle(page) {
  try { await page.waitForNetworkIdle({ idleTime: 800, timeout: 15000 }); } catch {}
  await new Promise(r => setTimeout(r, 1200));   // let scripted layouts and fonts finish
}

// Find what to photograph, once, before the change, so "before" and "after" show exactly the same thing:
// the first matching element that is on screen, shown with its own card (button, link, list item);
// else hover its card and look again (labels shown on hover); else a copy on a swatch of its real background.
async function findTarget(page) {
  if (!job.focus) return null;
  const pick = () => page.evaluateHandle(sel => {
    const visible = el => { const cs = getComputedStyle(el); const r = el.getBoundingClientRect();
      return r.width > 2 && r.height > 2 && cs.visibility !== "hidden" && cs.display !== "none" && parseFloat(cs.opacity || "1") > 0.05; };
    const el = [...document.querySelectorAll(sel)].find(e => !e.closest("#__bd_swatch") && visible(e));
    if (!el) return null;
    const host = el.closest("a,button,[role=button],li,figure,article");
    const big = h => { const r = h.getBoundingClientRect(); return r.width * r.height > innerWidth * innerHeight * 0.6; };
    return host && !big(host) ? host : el;
  }, job.focus);
  let h = (await pick()).asElement();
  if (!h) {
    const host = (await page.evaluateHandle(sel => {
      const el = document.querySelector(sel);
      return el && el.closest("a,button,[role=button],li,figure,article");
    }, job.focus)).asElement();
    if (host) { try { await host.hover(); await new Promise(r => setTimeout(r, 500)); } catch {} h = (await pick()).asElement(); }
  }
  if (h) return h;
  if (!job.swatch_bg) return null;
  const sw = (await page.evaluateHandle((sel, bg) => {
    const src = [...document.querySelectorAll(sel)].find(e => !e.closest("#__bd_swatch"));
    if (!src) return null;
    const card = document.createElement("div");
    card.id = "__bd_swatch";
    card.style.cssText = `position:fixed;top:24px;left:24px;z-index:2147483647;padding:28px 36px;background:${bg};` +
                         "border:1px solid #999;border-radius:6px;min-width:160px";
    const cs = getComputedStyle(src);
    const clone = src.cloneNode(true);
    for (const k of ["color", "opacity", "font-family", "font-size", "font-weight", "font-style", "letter-spacing", "text-transform", "line-height"])
      clone.style.setProperty(k, cs.getPropertyValue(k));
    if (parseFloat(cs.opacity || "1") < 0.05) clone.style.setProperty("opacity", "1");   // shown only on hover: show it
    for (const [k, v] of [["display", "inline-block"], ["visibility", "visible"], ["transform", "none"], ["position", "static"]])
      clone.style.setProperty(k, v);
    if (!clone.textContent.trim()) clone.textContent = "Sample 01";
    card.appendChild(clone);
    document.body.appendChild(card);
    return card;
  }, job.focus, job.swatch_bg)).asElement();
  if (sw) report.notes = (report.notes || []).concat([`${job.focus} isn't on screen in this view: shown as a copy with its real font, colour and background`]);
  return sw;
}

async function keyFocus(page) {
  // keyboard-style focus on the first visible match, so :focus-visible styles show (ZAB-211)
  await page.keyboard.press("Shift");
  return page.evaluate(sel => {
    const el = [...document.querySelectorAll(sel)].find(e => e.getClientRects().length);
    if (!el) return null;
    el.scrollIntoView({ block: "center", behavior: "instant" });
    el.focus();
    const r = el.getBoundingClientRect();
    return { x: Math.max(0, r.left - 14) + scrollX, y: Math.max(0, r.top - 14) + scrollY, width: r.width + 28, height: r.height + 28 };
  }, job.focus);
}

// The element in its surroundings (ZAB-218): a 640x240 window around it, so the owner sees where it is on the page.
// "Before" gets a red box around the element, unless the point is keyboard focus (the focus ring is the subject).
async function contextShot(page, file, target, mark) {
  const handle = target || (job.focus ? await page.$(job.focus) : null);
  if (!handle) return false;
  await handle.evaluate(el => el.scrollIntoView({ block: "center", behavior: "instant" }));
  await new Promise(r => setTimeout(r, 1500));   // sections that fade or slide in on scroll settle first
  const { clip, label } = await handle.evaluate((el, mark) => {
    const r = el.getBoundingClientRect();
    const w = Math.min(640, innerWidth), h = Math.min(Math.max(240, Math.ceil(r.height) + 48), 480, innerHeight);
    const x = Math.max(0, Math.min(innerWidth - w, r.left + r.width / 2 - w / 2));
    const y = Math.max(0, Math.min(innerHeight - h, r.top + r.height / 2 - h / 2));
    if (mark) {
      const d = document.createElement("div");
      d.id = "__bd_mark";
      d.style.cssText = `position:absolute;left:${r.left + scrollX - 8}px;top:${r.top + scrollY - 6}px;width:${r.width + 16}px;` +
        `height:${r.height + 12}px;border:3px solid #e5372a;border-radius:8px;z-index:2147483647;pointer-events:none`;
      document.body.appendChild(d);
    }
    // the words as written (textContent: not upper-cased by CSS); a checkbox or field is named by its label
    const field = /^(INPUT|SELECT|TEXTAREA)$/.test(el.tagName);
    const words = n => { const w = document.createTreeWalker(n, NodeFilter.SHOW_TEXT); const out = []; let t;
      while ((t = w.nextNode())) if (t.data.trim()) out.push(t.data.trim()); return out.join(" "); };
    const label = ((field ? (el.closest("label")?.textContent || (el.id && document.querySelector(`label[for="${CSS.escape(el.id)}"]`)?.textContent)
                           || el.getAttribute("aria-label") || el.dataset.label || el.placeholder)
                         : (el.getAttribute("aria-label") && !el.textContent.trim() ? el.getAttribute("aria-label") : words(el))) || "")
      .replace(/\s+/g, " ").trim().slice(0, 40);
    return { clip: { x: x + scrollX, y: y + scrollY, width: w, height: h }, label };
  }, mark);
  if (label && !report.label) report.label = label;
  await new Promise(r => setTimeout(r, 400));
  await page.screenshot({ path: file, clip });
  await page.evaluate(() => document.getElementById("__bd_mark")?.remove());
  return true;
}

async function shoot(page, file, target) {
  if (job.keyfocus) {
    const clip = await keyFocus(page);
    await new Promise(r => setTimeout(r, 300));
    if (clip) { await page.screenshot({ path: file, clip }); return true; }
  }
  if (target) {
    try { await target.screenshot({ path: file }); return true; } catch {}
  }
  if (job.focus) report.notes = (report.notes || []).concat([`no ${job.focus} found on screen: full view shown`]);
  await page.screenshot({ path: file });
  return true;
}

if (job.probe) {
  // Read the real styles of the first matching element: its own colour and opacity, and the faded parents.
  const page = await newPage();
  try {
    await page.goto(job.url, { waitUntil: "domcontentloaded", timeout: 45000 });
    await settle(page);
    if (job.click) { try { const c = await page.$(job.click); if (c) { await c.click({ delay: 20 }); await new Promise(r => setTimeout(r, 1200)); } } catch {} }
    // scroll it into view first: sections that fade in on scroll ("reveal") are see-through until then (ZAB-218)
    await page.evaluate(sel => { const el = document.querySelector(sel); if (el) el.scrollIntoView({ block: "center", behavior: "instant" }); }, job.focus);
    await new Promise(r => setTimeout(r, 1500));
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
    const page = await newPage();
    const wide = size === "desktop" && !job.names_only;
    await page.setViewport({ width: w, height: h, deviceScaleFactor: wide ? 2 : 1 });
    await page.goto(job.url, { waitUntil: "domcontentloaded", timeout: 45000 });
    await settle(page);
    if (job.click) {   // the element lives in another view of the page (List, a tab, a menu): open it the way a visitor would
      try { const c = await page.$(job.click); if (c) { await c.click({ delay: 20 }); await new Promise(r => setTimeout(r, 1200)); } } catch {}
    }
    const before = join(job.out_dir, `${job.prefix}-${size}-before.png`);
    const target = job.names_only ? null : await findTarget(page);
    const ctx = [`${job.prefix}-context-before.png`, `${job.prefix}-context-after.png`];
    let ctxOk = false;
    if (wide) {
      if (job.keyfocus) await keyFocus(page);
      ctxOk = await contextShot(page, join(job.out_dir, ctx[0]), job.keyfocus ? null : target, !job.keyfocus);
      if (job.keyfocus) await page.evaluate(() => document.activeElement?.blur());
    }
    if (!job.names_only) {
      if (job.mark_css) await page.addStyleTag({ content: job.mark_css }).catch(() => {});
      await shoot(page, before, target);
      if (job.mark_css) await page.evaluate(() => document.querySelectorAll("style").forEach(s => { if (s.textContent.includes("#e5007e")) s.remove(); }));
    }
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
    if (wide && ctxOk) {
      if (job.keyfocus) await keyFocus(page);
      if (await contextShot(page, join(job.out_dir, ctx[1]), job.keyfocus ? null : target, false)) report.context = ctx;
      if (job.keyfocus) await page.evaluate(() => document.activeElement?.blur());
    }
    const after = join(job.out_dir, `${job.prefix}-${size}-after.png`);
    if (!job.names_only) {
      if (job.mark_css) await page.addStyleTag({ content: job.mark_css }).catch(() => {});
      await shoot(page, after, target);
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
