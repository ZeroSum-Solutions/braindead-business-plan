// One capture of a site that every audit can read (the efficiency engine).
// Job on stdin: {chrome, proxy, out, pages: [url], viewports: {name: [width, height]}, collect: [need]}
// For each page and each viewport: load the page fresh (its own scripts run), let it settle, scroll once so lazy
// content loads, then collect only what was asked for:
//   html         the main document as the server sent it, with its status and headers (first viewport only)
//   rendered     the DOM after scripts ran
//   screenshots  the whole page (height capped) and the first screen
//   layout       measurements of what is on screen: text, headings, links, buttons, fields, images, fixed bars
//   network      every request the page made: type, status, size, same site or third party
//   timing       navigation and paint times
// Read-only: nothing but GET and HEAD leaves the browser, popups are closed, and all traffic goes through the
// public-only proxy. Files are written under `out`; prints {pages: [...], stats} as the last line of stdout.
import puppeteer from "puppeteer-core";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { closePopups, readOnly } from "./readonly.mjs";

const job = JSON.parse(readFileSync(0, "utf8"));
const want = new Set(job.collect || []);
const MAX_SHOT_HEIGHT = 12000, MAX_ELEMENTS = 2500, MAX_HTML = 3_000_000;
const PHONE_UA = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1";
const stats = { page_loads: 0, requests: 0, bytes: 0, blocked_writes: 0, started: Date.now() };
const blocked = { count: 0, methods: {} };

const browser = await puppeteer.launch({
  executablePath: job.chrome, headless: true,
  args: [`--proxy-server=http://127.0.0.1:${job.proxy}`, "--proxy-bypass-list=<-loopback>", "--no-first-run", "--disable-gpu", "--hide-scrollbars",
         "--force-webrtc-ip-handling-policy=disable_non_proxied_udp", "--webrtc-ip-handling-policy=disable_non_proxied_udp"],
});
closePopups(browser);

// Runs in the page. What is on screen and how it is styled, in page coordinates. No judgement here: audits judge.
function measure(MAX) {
  // On screen for a visitor: it has a box, and neither it nor anything above it is hidden. checkVisibility also
  // catches content the browser skips, such as the inside of a closed <details> menu.
  const vis = el => { const s = getComputedStyle(el); const r = el.getBoundingClientRect();
    if (!(r.width > 0 && r.height > 0) || s.visibility === "hidden" || s.display === "none" || +s.opacity <= 0.01) return false;
    return el.checkVisibility ? el.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true, contentVisibilityAuto: true }) : true; };
  const rgba = c => { const m = c.match(/[\d.]+/g) || []; return [+m[0] || 0, +m[1] || 0, +m[2] || 0, m.length > 3 ? +m[3] : 1]; };
  const background = el => {   // the first solid colour behind the element; a picture or gradient is reported as such
    for (let e = el; e; e = e.parentElement) {
      const s = getComputedStyle(e);
      if (s.backgroundImage && s.backgroundImage !== "none") return { image: true };
      const c = rgba(s.backgroundColor);
      if (c[3] >= 0.99) return { color: s.backgroundColor };
    }
    return { color: "rgb(255, 255, 255)" };
  };
  const path = el => { const out = [];
    for (let e = el; e && e.nodeType === 1 && out.length < 5; e = e.parentElement) {
      if (e.id && /^[A-Za-z][\w-]*$/.test(e.id)) { out.unshift("#" + e.id); break; }
      if (e === document.body || e === document.documentElement) { out.unshift(e.tagName.toLowerCase()); break; }
      const cls = [...e.classList].filter(c => /^[A-Za-z_][\w-]*$/.test(c)).slice(0, 2).map(c => "." + c).join("");
      const same = e.parentElement ? [...e.parentElement.children].filter(x => x.tagName === e.tagName) : [];
      out.unshift(e.tagName.toLowerCase() + cls + (same.length > 1 ? `:nth-of-type(${same.indexOf(e) + 1})` : ""));
    }
    return out.join(" > "); };
  const ownText = el => [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.data).join(" ").replace(/\s+/g, " ").trim();
  const kindOf = el => { const t = el.tagName, role = el.getAttribute("role") || "";
    if (/^H[1-6]$/.test(t)) return "heading";
    if (t === "A" && el.hasAttribute("href")) return "link";
    if (t === "BUTTON" || t === "SUMMARY" || role === "button" || (t === "INPUT" && /^(submit|button|reset|image)$/.test(el.type))) return "button";
    if (t === "INPUT" || t === "SELECT" || t === "TEXTAREA") return "field";
    if (t === "IMG" || t === "PICTURE" || t === "VIDEO" || t === "SVG" || t === "svg") return t === "VIDEO" ? "video" : "image";
    if (t === "NAV" || role === "navigation") return "nav";
    if (t === "FORM") return "form";
    if (t === "IFRAME") return "frame";
    return ownText(el).length >= 2 ? "text" : ""; };
  // What a control is called when it has no words of its own: its label, or the picture inside it.
  const inner = el => { const i = el.querySelector && el.querySelector("img[alt]:not([alt='']), svg[aria-label], svg title, [aria-label]");
    return i ? (i.getAttribute("alt") || i.getAttribute("aria-label") || i.textContent || "") : ""; };
  const labelled = el => { const id = el.getAttribute("aria-labelledby"); const t = id && document.getElementById(id.split(" ")[0]); return t ? t.textContent : ""; };
  const labelOf = el => (el.labels && el.labels[0] && el.labels[0].textContent.trim()) || el.getAttribute("aria-label")
    || (el.getAttribute("aria-labelledby") && (document.getElementById(el.getAttribute("aria-labelledby").split(" ")[0]) || {}).textContent) || "";
  const els = [], fixed = [];
  let skipped = 0;
  for (const el of document.querySelectorAll("body *")) {
    const s = getComputedStyle(el);
    if ((s.position === "fixed" || s.position === "sticky") && vis(el)) {
      const r = el.getBoundingClientRect();
      if (r.width * r.height > 2000) fixed.push({ sel: path(el), position: s.position, rect: [r.left, r.top, r.width, r.height].map(Math.round), z: s.zIndex });
    }
    const kind = kindOf(el);
    if (!kind || !vis(el)) continue;
    if (els.length >= MAX) { skipped++; continue; }
    const r = el.getBoundingClientRect();
    const e = { kind, tag: el.tagName.toLowerCase(), sel: path(el),
      rect: [Math.round(r.left + scrollX), Math.round(r.top + scrollY), Math.round(r.width), Math.round(r.height)],
      text: (kind === "text" ? ownText(el) : (el.innerText || el.value || el.alt || el.getAttribute("aria-label") || labelled(el) || el.title || inner(el) || "")).replace(/\s+/g, " ").trim().slice(0, 160),
      // Declared decorative by the site itself (hidden from assistive technology): an illustration, not content.
      decor: !!el.closest('[aria-hidden="true"]'),
      chars: (el.innerText || "").replace(/\s+/g, " ").trim().length,
      style: { size: parseFloat(s.fontSize), family: s.fontFamily.split(",")[0].replace(/["']/g, "").trim(), weight: s.fontWeight,
               line: s.lineHeight === "normal" ? null : parseFloat(s.lineHeight), color: s.color, bg: background(el), align: s.textAlign,
               transform: s.textTransform, radius: s.borderTopLeftRadius, border: s.borderTopWidth !== "0px" ? s.borderTopColor : "",
               ownbg: rgba(s.backgroundColor)[3] > 0 ? s.backgroundColor : "", pad: [s.paddingTop, s.paddingRight].map(parseFloat),
               decoration: s.textDecorationLine, cursor: s.cursor } };
    if (kind === "heading") e.level = +el.tagName[1];
    if (kind === "link") { e.href = el.href; e.external = el.host !== location.host;
      e.inline = !!(el.parentElement && ownText(el.parentElement).length > 12 && getComputedStyle(el).display.startsWith("inline"));   // a link inside a sentence
      e.in = el.closest("nav,header,[role=navigation]") ? "nav" : el.closest("footer") ? "footer" : "body"; }
    if (kind === "button") e.in = el.closest("nav,header") ? "nav" : el.closest("form") ? "form" : el.closest("footer") ? "footer" : "body";
    if (kind === "field") Object.assign(e, { type: el.type || el.tagName.toLowerCase(), name: el.name || "", autocomplete: el.getAttribute("autocomplete") || "",
      label: (labelOf(el) || "").trim().slice(0, 80), placeholder: el.placeholder || "", required: !!el.required, inputmode: el.getAttribute("inputmode") || "",
      form: el.form ? path(el.form) : "" });
    if (kind === "image" && el.tagName === "IMG") Object.assign(e, { natural: [el.naturalWidth, el.naturalHeight], src: (el.currentSrc || el.src || "").slice(0, 300),
      alt: el.getAttribute("alt"), lazy: el.loading === "lazy", sized: el.hasAttribute("width") && el.hasAttribute("height"), fit: s.objectFit });
    if (kind === "video") Object.assign(e, { autoplay: el.autoplay, muted: el.muted, controls: el.controls });
    if (kind === "form") Object.assign(e, { method: (el.getAttribute("method") || "get").toLowerCase(), action: el.action || "", fields: el.elements.length });
    els.push(e);
  }
  const d = document.documentElement, vp = document.querySelector('meta[name="viewport"]');
  return { url: location.href, title: document.title, lang: d.lang || "", viewport: [innerWidth, innerHeight], viewport_meta: vp ? vp.content : null,
    doc: { width: Math.max(d.scrollWidth, document.body.scrollWidth), height: Math.max(d.scrollHeight, document.body.scrollHeight), client_width: d.clientWidth },
    body_style: (s => ({ size: parseFloat(s.fontSize), family: s.fontFamily.split(",")[0].replace(/["']/g, "").trim(), color: s.color, bg: s.backgroundColor }))(getComputedStyle(document.body)),
    reduced_motion_rules: [...document.styleSheets].some(sh => { try { return [...sh.cssRules].some(r => r.media && /prefers-reduced-motion/.test(r.media.mediaText)); } catch { return false; } }),
    elements: els, elements_skipped: skipped, fixed };
}

async function load(url, name, size, first) {
  const page = await browser.newPage();
  await readOnly(page, blocked);
  await page.evaluateOnNewDocument(() => {
    for (const k of ["RTCPeerConnection", "webkitRTCPeerConnection", "RTCDataChannel"]) { try { delete window[k]; window[k] = undefined; } catch {} }
  });
  const phone = size[0] <= 480;
  await page.setViewport({ width: size[0], height: size[1], isMobile: phone, hasTouch: size[0] <= 1024, deviceScaleFactor: phone ? 2 : 1 });
  if (phone) await page.setUserAgent(PHONE_UA);
  const requests = [], host = new URL(url).host.replace(/^www\./, "");
  let main = null;
  page.on("response", async res => {
    const req = res.request(), h = res.headers();
    stats.requests++;
    const len = +(h["content-length"] || 0); stats.bytes += len;
    if (req.isNavigationRequest() && req.frame() === page.mainFrame()) main = res;   // the last one after redirects
    let rhost = ""; try { rhost = new URL(res.url()).host.replace(/^www\./, ""); } catch {}
    requests.push({ url: res.url().slice(0, 500), type: req.resourceType(), status: res.status(), bytes: len,
                    third_party: !(rhost === host || rhost.endsWith("." + host)), from_cache: res.fromCache() });
  });
  const out = { viewport: name, size, requested: url };
  try {
    stats.page_loads++;
    await page.goto(url, { waitUntil: "domcontentloaded", timeout: 45000 });
    try { await page.waitForNetworkIdle({ idleTime: 800, timeout: 15000 }); } catch {}
    await page.evaluate(async () => {
      for (let y = 0; y < document.body.scrollHeight && y < 40000; y += innerHeight * 0.8) { scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); }
      scrollTo(0, 0);
    });
    await new Promise(r => setTimeout(r, 800));
    out.final_url = page.url();
    out.status = main ? main.status() : null;
    const dir = join(job.out, job.slugs[url]);
    mkdirSync(dir, { recursive: true });
    const save = (file, data) => { writeFileSync(join(dir, file), data); return join(job.slugs[url], file); };
    if (first && want.has("html") && main) {
      out.headers = main.headers();
      try { out.html = save("response.html", (await main.text()).slice(0, MAX_HTML)); } catch { out.html = null; }   // a redirected body can be gone
    }
    if (want.has("rendered")) out.rendered = save(`rendered-${name}.html`, (await page.content()).slice(0, MAX_HTML));
    if (want.has("layout")) out.layout = save(`layout-${name}.json`, JSON.stringify(await page.evaluate(measure, MAX_ELEMENTS)));
    if (want.has("timing")) out.timing = await page.evaluate(() => { const n = performance.getEntriesByType("navigation")[0] || {};
      const paint = Object.fromEntries(performance.getEntriesByType("paint").map(p => [p.name, Math.round(p.startTime)]));
      return { ttfb: Math.round(n.responseStart || 0), dom_ready: Math.round(n.domContentLoadedEventEnd || 0), load: Math.round(n.loadEventEnd || 0), ...paint }; });
    if (want.has("screenshots")) {
      const h = await page.evaluate(() => Math.max(document.documentElement.scrollHeight, document.body.scrollHeight));
      await page.screenshot({ path: join(dir, `fold-${name}.png`) });
      await page.screenshot({ path: join(dir, `full-${name}.png`), clip: { x: 0, y: 0, width: size[0], height: Math.min(h, MAX_SHOT_HEIGHT) } });
      out.screenshots = { fold: join(job.slugs[url], `fold-${name}.png`), full: join(job.slugs[url], `full-${name}.png`), page_height: h, cut_at: h > MAX_SHOT_HEIGHT ? MAX_SHOT_HEIGHT : null };
    }
    if (want.has("network")) out.network = save(`network-${name}.json`, JSON.stringify(requests));
  } catch (e) {
    out.error = String(e && e.message || e).slice(0, 300);
  } finally {
    try { await page.close(); } catch {}
  }
  return out;
}

const pages = [];
try {
  for (const url of job.pages) {
    const views = [];
    let first = true;
    for (const [name, size] of Object.entries(job.viewports)) { views.push(await load(url, name, size, first)); first = false; }
    pages.push({ url, views });
  }
} finally {
  await browser.close();
}
stats.blocked_writes = blocked.count;
stats.seconds = Math.round((Date.now() - stats.started) / 100) / 10;
delete stats.started;
console.log(JSON.stringify({ pages, stats }));
