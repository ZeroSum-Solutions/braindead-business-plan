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
//   motion       the page being used, not a still: a clip of the first screen while it loads and is scrolled (when
//                ffmpeg is given), every animation that ran (what moved, how long, how many times, which
//                properties), every layout jump, every sound or video that started by itself, and how many
//                animations still ran for a visitor who asked for reduced motion (one extra load, first size only)
//   journeys     the entry page only: the site walked the way a visitor would (open the menu, press the main button,
//                go back, find the way to get in touch and to buy or book, try a wrong email in a form, ask for a
//                page that does not exist). See journeys.mjs. Nothing is sent, bought or booked.
// Read-only: nothing but GET and HEAD leaves the browser, popups are closed, and all traffic goes through the
// public-only proxy. Files are written under `out`; prints {pages: [...], stats} as the last line of stdout.
import puppeteer from "puppeteer-core";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { closePopups, readOnly } from "./readonly.mjs";
import { walk } from "./journeys.mjs";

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
// Installed before the page's own scripts. Watches without touching: animations are sampled, layout jumps and media
// starts are logged. Nothing here changes what the page does.
function watch() {
  const W = (window.__bd = { anims: new Map(), shifts: [], media: [], audio: 0, t0: performance.now() });
  const where = el => { if (!el || el.nodeType !== 1) return "";
    return el.tagName.toLowerCase() + (el.id ? "#" + el.id : "") + [...el.classList].slice(0, 2).map(c => "." + c).join(""); };
  try { new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput && W.shifts.length < 200)
    W.shifts.push({ t: Math.round(e.startTime), v: +e.value.toFixed(4), el: where((e.sources && e.sources[0] && e.sources[0].node) || null) }); })
    .observe({ type: "layout-shift", buffered: true }); } catch {}
  setInterval(() => { let all = []; try { all = document.getAnimations(); } catch {}
    W.peak = Math.max(W.peak || 0, all.filter(a => a.playState === "running").length);
    for (const a of all) { const el = a.effect && a.effect.target, name = a.animationName || a.transitionProperty || "script";
      const key = name + "|" + where(el);
      if (W.anims.has(key) || W.anims.size >= 300) continue;
      let t = {}, props = []; try { t = a.effect.getComputedTiming(); props = [...new Set(a.effect.getKeyframes().flatMap(k => Object.keys(k)))].filter(k => !["offset", "easing", "composite", "computedOffset"].includes(k)); } catch {}
      const r = el && el.getBoundingClientRect ? el.getBoundingClientRect() : null;
      W.anims.set(key, { kind: a.animationName ? "animation" : a.transitionProperty ? "transition" : "script", name, el: where(el),
        ms: typeof t.duration === "number" ? Math.round(t.duration) : null, delay: Math.round(t.delay || 0),
        loops: t.iterations === Infinity ? "forever" : t.iterations, easing: t.easing || "", props: props.slice(0, 8),
        area: r ? Math.round(r.width * r.height) : 0, at: Math.round(performance.now() - W.t0) }); } }, 100);
  // Parallax: big things that move at a different speed from the page while it scrolls. For something in the normal
  // flow, its distance from the top of the page never changes; a fixed bar moves one-for-one with the scroll. Anything
  // in between is moving on its own track.
  W.par = null; let lastPar = 0;
  addEventListener("scroll", () => { const now = performance.now(); if (now - lastPar < 90) return; lastPar = now;
    if (!W.par) W.par = [...document.querySelectorAll("img, video, canvas, svg, picture, section, div, h1, h2")].filter(el => { const r = el.getBoundingClientRect();
      return r.width * r.height > 30000 && r.width > 120; }).slice(0, 120).map(el => ({ el, s: [] }));
    for (const c of W.par) { if (c.s.length < 40) c.s.push([scrollY, c.el.getBoundingClientRect().top + scrollY]); } }, { passive: true });
  addEventListener("play", e => { const m = e.target; if (W.media.length < 50) W.media.push({ tag: m.tagName.toLowerCase(), el: where(m), muted: !!m.muted, volume: m.volume, controls: !!m.controls, loop: !!m.loop, src: (m.currentSrc || "").slice(0, 200), at: Math.round(performance.now() - W.t0) }); }, true);
  for (const k of ["AudioContext", "webkitAudioContext"]) { const C = window[k]; if (!C) continue;
    window[k] = function (...a) { W.audio++; return new C(...a); }; window[k].prototype = C.prototype; }
}
const motionLog = page => page.evaluate(() => { const W = window.__bd; if (!W) return null;
  const where = el => el.tagName.toLowerCase() + (el.id ? "#" + el.id : "") + [...el.classList].slice(0, 2).map(c => "." + c).join("");
  const parallax = [];
  for (const c of W.par || []) { if (c.s.length < 5) continue;
    const pos = getComputedStyle(c.el).position; if (pos === "fixed" || pos === "sticky") continue;
    const dy = c.s[c.s.length - 1][0] - c.s[0][0], dp = c.s[c.s.length - 1][1] - c.s[0][1];
    if (dy > 400) { const rate = dp / dy; if (Math.abs(rate) > 0.04 && Math.abs(rate) < 0.96) parallax.push({ el: where(c.el), rate: +rate.toFixed(2) }); } }
  const libs = []; const has = (n, t) => { try { if (t()) libs.push(n); } catch {} };
  has("GSAP", () => window.gsap || window.TweenMax); has("ScrollTrigger", () => window.ScrollTrigger); has("Lenis", () => window.Lenis || window.lenis || document.documentElement.classList.contains("lenis"));
  has("Locomotive Scroll", () => window.LocomotiveScroll || document.querySelector("[data-scroll-container]")); has("three.js", () => window.THREE); has("Lottie", () => window.lottie || window.bodymovin || document.querySelector("lottie-player, dotlottie-player"));
  has("AOS", () => window.AOS || document.querySelector("[data-aos]")); has("anime.js", () => window.anime); has("Swiper", () => window.Swiper || document.querySelector(".swiper")); has("Barba", () => window.barba);
  has("Framer Motion", () => document.querySelector("[data-framer-name], [data-projection-id]")); has("Rive", () => window.rive || document.querySelector("canvas[data-rive]"));
  const smooth = getComputedStyle(document.documentElement).scrollBehavior === "smooth" || libs.includes("Lenis") || libs.includes("Locomotive Scroll") || !!window.ScrollSmoother;
  return { parallax: parallax.slice(0, 12), parallax_count: parallax.length, libraries: libs, smooth_scroll: smooth, view_transitions: !!document.startViewTransition && [...document.styleSheets].some(sh => { try { return [...sh.cssRules].some(r => /view-transition/.test(r.cssText)); } catch { return false; } }), animations: [...W.anims.values()], peak_running: W.peak || 0, shifts: W.shifts, cls: +W.shifts.reduce((t, s) => t + s.v, 0).toFixed(4),
           media_started: W.media, audio_contexts: W.audio, watched_ms: Math.round(performance.now() - W.t0) }; });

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
  // How much craft is on the page (read by the cool-factor score): counted here because every element's style is already being read.
  const craft = { gradients: 0, shadows: 0, blurs: 0, blends: 0, clips: 0, rounded: 0, canvases: 0, webgl: 0, videos: 0, background_videos: 0, svgs: 0, images: 0,
                  interactive: 0, responds: 0, hero_media: 0, hero_kind: "", text_gradients: 0, custom_cursor: false };
  const heroArea = innerWidth * innerHeight;
  for (const el of document.querySelectorAll("body *")) {
    const s = getComputedStyle(el);
    if (vis(el)) {
      const r0 = el.getBoundingClientRect(), big = r0.width * r0.height > 2500;
      if (big && /gradient\(/.test(s.backgroundImage)) craft.gradients++;
      if (big && s.boxShadow !== "none") craft.shadows++;
      if ((s.backdropFilter && s.backdropFilter !== "none") || /blur\(/.test(s.filter)) craft.blurs++;
      if (s.mixBlendMode !== "normal") craft.blends++;
      if (s.clipPath !== "none" || (s.maskImage && s.maskImage !== "none")) craft.clips++;
      if (/gradient\(/.test(s.backgroundImage) && (s.backgroundClip === "text" || s.webkitBackgroundClip === "text")) craft.text_gradients++;
      if (/url\(/.test(s.cursor)) craft.custom_cursor = true;
      const t = el.tagName;
      if (t === "CANVAS") { craft.canvases++; try { if (el.getContext("webgl2") || el.getContext("webgl")) craft.webgl++; } catch {} }
      if (t === "VIDEO") { craft.videos++; if (el.autoplay && el.muted && !el.controls) craft.background_videos++; }
      if (t === "svg" && r0.width > 60) craft.svgs++;
      if (t === "IMG" && r0.width > 80) craft.images++;
      if (t === "A" || t === "BUTTON" || el.getAttribute("role") === "button") { craft.interactive++;
        if (s.transitionDuration.split(",").some(d => parseFloat(d) > 0) || s.animationName !== "none") craft.responds++; }
      if ((t === "IMG" || t === "VIDEO" || t === "CANVAS" || t === "svg" || t === "PICTURE" || /url\(/.test(s.backgroundImage)) && r0.top < innerHeight) {
        const seen = Math.max(0, Math.min(r0.right, innerWidth) - Math.max(r0.left, 0)) * Math.max(0, Math.min(r0.bottom, innerHeight) - Math.max(r0.top, 0)) / heroArea;
        if (seen > craft.hero_media) { craft.hero_media = +seen.toFixed(3); craft.hero_kind = t === "VIDEO" ? "video" : t === "CANVAS" ? "canvas" : t === "svg" ? "illustration" : "picture"; }
      }
    }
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
    elements: els, elements_skipped: skipped, fixed, craft };
}

async function load(url, name, size, first) {
  const page = await browser.newPage();
  await readOnly(page, blocked);
  await page.evaluateOnNewDocument(() => {
    for (const k of ["RTCPeerConnection", "webkitRTCPeerConnection", "RTCDataChannel"]) { try { delete window[k]; window[k] = undefined; } catch {} }
  });
  const phone = size[0] <= 480;
  const motion = want.has("motion");
  if (motion) await page.evaluateOnNewDocument(watch);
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
    let rec = null;   // the clip starts before the page does, so what a visitor sees first is on it
    const recStart = Date.now();
    const dir0 = join(job.out, job.slugs[url]);
    mkdirSync(dir0, { recursive: true });
    if (motion && job.ffmpeg) { try { rec = await page.screencast({ path: join(dir0, `motion-${name}.webm`), ffmpegPath: job.ffmpeg }); } catch { rec = null; } }
    await page.goto(url, { waitUntil: "domcontentloaded", timeout: 45000 });
    try { await page.waitForNetworkIdle({ idleTime: 800, timeout: 15000 }); } catch {}
    if (motion) await new Promise(r => setTimeout(r, 1500));   // what moves by itself on arrival
    const stillUntil = Date.now();   // up to here the clip shows the page by itself; after it, our scrolling changes the picture
    await page.evaluate(async slow => {   // slower with motion on, so scroll-triggered movement plays and is recorded
      for (let y = 0; y < document.body.scrollHeight && y < 40000; y += innerHeight * (slow ? 0.5 : 0.8)) { scrollTo(0, y); await new Promise(r => setTimeout(r, slow ? 260 : 120)); }
      scrollTo(0, 0);
    }, motion);
    await new Promise(r => setTimeout(r, 800));
    if (rec) { try { await rec.stop(); out.clip = join(job.slugs[url], `motion-${name}.webm`); } catch { out.clip = null; } }
    if (motion) { out.motion = save0(dir0, job.slugs[url], `motion-${name}.json`, JSON.stringify(Object.assign(await motionLog(page) || {}, { clip: out.clip || null, recorded: !!rec, clip_still_seconds: Math.round((stillUntil - recStart) / 100) / 10 }))); }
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

function save0(dir, slug, file, data) { writeFileSync(join(dir, file), data); return join(slug, file); }

// One more load for a visitor who asked their device for less motion: which animations still run?
async function reducedMotion(url, name, size) {
  const page = await browser.newPage();
  try {
    await readOnly(page, blocked);
    await page.emulateMediaFeatures([{ name: "prefers-reduced-motion", value: "reduce" }]);
    await page.evaluateOnNewDocument(watch);
    await page.setViewport({ width: size[0], height: size[1] });
    stats.page_loads++;
    await page.goto(url, { waitUntil: "domcontentloaded", timeout: 45000 });
    try { await page.waitForNetworkIdle({ idleTime: 800, timeout: 15000 }); } catch {}
    await new Promise(r => setTimeout(r, 1500));
    await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight && y < 40000; y += innerHeight * 0.5) { scrollTo(0, y); await new Promise(r => setTimeout(r, 260)); } });
    const log = await motionLog(page);
    return { animations: log ? log.animations : [], viewport: name };
  } catch (e) { return { error: String(e && e.message || e).slice(0, 200) }; } finally { try { await page.close(); } catch {} }
}

// A fresh read-only page at one screen size, for the journeys.
async function journeyPage(size) {
  const page = await browser.newPage();
  await readOnly(page, blocked);
  await page.evaluateOnNewDocument(() => {
    for (const k of ["RTCPeerConnection", "webkitRTCPeerConnection", "RTCDataChannel"]) { try { delete window[k]; window[k] = undefined; } catch {} }
  });
  const phone = size[0] <= 480;
  await page.setViewport({ width: size[0], height: size[1], isMobile: phone, hasTouch: size[0] <= 1024, deviceScaleFactor: phone ? 2 : 1 });
  if (phone) await page.setUserAgent(PHONE_UA);
  page.on("dialog", d => d.dismiss().catch(() => {}));
  stats.page_loads++;
  return page;
}

const pages = [];
try {
  for (const url of job.pages) {
    const views = [];
    let first = true;
    for (const [name, size] of Object.entries(job.viewports)) { views.push(await load(url, name, size, first)); first = false; }
    if (want.has("motion") && views[0] && views[0].motion) {
      const [name, size] = Object.entries(job.viewports)[0];
      const reduced = await reducedMotion(url, name, size);
      const file = join(job.out, views[0].motion);
      writeFileSync(file, JSON.stringify(Object.assign(JSON.parse(readFileSync(file, "utf8")), { reduced })));
    }
    if (want.has("journeys") && url === job.entry) {
      for (const v of views) {
        if (v.error) continue;
        const res = await walk(journeyPage, v.final_url || url, v.viewport, v.size);
        v.journeys = save0(join(job.out, job.slugs[url]), job.slugs[url], `journeys-${v.viewport}.json`, JSON.stringify(res));
      }
    }
    pages.push({ url, views });
  }
} finally {
  await browser.close();
}
stats.blocked_writes = blocked.count;
stats.seconds = Math.round((Date.now() - stats.started) / 100) / 10;
delete stats.started;
console.log(JSON.stringify({ pages, stats }));
