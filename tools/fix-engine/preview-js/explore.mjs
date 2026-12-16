// Explore a page the way a visitor would before judging it (ZAB-216).
// Job on stdin: {chrome, proxy, url, width, height, max_states}
// For the default view and for each built-in control that changes the view on the same page (view switches such as
// Field/List, tabs, expanders, menus, disclosure buttons), load the page fresh, use the control, and run axe-core
// (WCAG 2.2 A/AA rules). Never clicks anything that could buy, submit, delete, sign in or out, or leave the page.
// Then a keyboard-only run of the default view (keyboard.mjs, ZAB-211); its findings join the default view's.
// Prints {states: [{label, how, violations, text_chars}], rendered_html, controls_skipped, keyboard, scripts, forms_html, links}.
import puppeteer from "puppeteer-core";
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { keyboardRun } from "./keyboard.mjs";
import { closePopups, readOnly } from "./readonly.mjs";
const BLOCKED = { count: 0, methods: {} };

const require = createRequire(import.meta.url);
const AXE = readFileSync(require.resolve("axe-core/axe.min.js"), "utf8");
const job = JSON.parse(readFileSync(0, "utf8"));
const RISKY = /\b(buy|add to (cart|bag|basket)|checkout|check out|pay|order|subscribe|sign ?(in|up|out)|log ?(in|out)|delete|remove|cancel|submit|send|book now|reserve|donate|purchase|unsubscribe)\b/i;

const browser = await puppeteer.launch({
  executablePath: job.chrome, headless: true,
  args: [`--proxy-server=http://127.0.0.1:${job.proxy}`, "--proxy-bypass-list=<-loopback>", "--no-first-run", "--disable-gpu",
         // WebRTC can open UDP connections that skip the proxy: allow only proxied traffic
         "--force-webrtc-ip-handling-policy=disable_non_proxied_udp", "--webrtc-ip-handling-policy=disable_non_proxied_udp"],
});
closePopups(browser);   // new windows a click opens are closed, so nothing escapes the read-only guard

async function newPage() {
  const page = await browser.newPage();
  await readOnly(page, BLOCKED);   // nothing but reads leaves the browser: no form posts or API writes on the live site
  await page.evaluateOnNewDocument(() => {   // no peer connections at all (belt and braces with the flags above)
    for (const k of ["RTCPeerConnection", "webkitRTCPeerConnection", "RTCDataChannel"]) { try { delete window[k]; window[k] = undefined; } catch {} }
  });
  return page;
}

async function open() {
  const page = await newPage();
  await page.setViewport({ width: job.width || 1280, height: job.height || 900 });
  await page.goto(job.url, { waitUntil: "domcontentloaded", timeout: 45000 });
  try { await page.waitForNetworkIdle({ idleTime: 800, timeout: 15000 }); } catch {}
  // scroll through once so lazy content loads, then back to the top
  await page.evaluate(async () => {
    for (let y = 0; y < document.body.scrollHeight; y += innerHeight * 0.8) { scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); }
    scrollTo(0, 0);
  });
  await new Promise(r => setTimeout(r, 800));
  return page;
}

async function axe(page) {
  await page.evaluate(AXE);
  return page.evaluate(async () => {
    // A deliberate state the site puts an element in (sold out, unavailable, disabled). Its styling is a design
    // choice for that state, and the state's normal look may differ: the report keeps them apart.
    const STATE = /(^|[-_])(sold[-_]?out|sold|out[-_]of[-_]stock|unavailable|disabled|inactive|archived|coming[-_]soon|expired)($|[-_])/i;
    // -> [state name, selector of the element that carries it ("button.is-sold")]
    const stateOf = el => {
      for (let e = el, i = 0; e && i < 5 && e !== document.body; e = e.parentElement, i++) {
        const tag = e.tagName.toLowerCase();
        if (e.getAttribute("aria-disabled") === "true") return ["disabled", `${tag}[aria-disabled="true"]`];
        if (e.hasAttribute("disabled")) return ["disabled", `${tag}[disabled]`];
        for (const c of e.classList || []) {
          const m = c.match(STATE);
          if (m) return [m[2].toLowerCase() === "sold" ? "sold out" : m[2].toLowerCase().replace(/[-_]/g, " "), `${tag}.${c}`];
        }
      }
      return ["", ""];
    };
    const r = await window.axe.run(document, { runOnly: { type: "tag", values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"] }, resultTypes: ["violations"] });
    return r.violations.map(v => {
      const nodes = v.nodes.map(n => {
        let el = null;
        try { el = document.querySelector(n.target[n.target.length - 1]); } catch {}
        const [state, state_sel] = el ? stateOf(el) : ["", ""];
        return { target: n.target.join(" "), html: n.html.slice(0, 400), summary: (n.failureSummary || "").slice(0, 400), state, state_sel };
      });
      return { id: v.id, impact: v.impact, help: v.help, tags: v.tags.filter(t => /^wcag\d/.test(t)), nodes: nodes.slice(0, 50), count: v.nodes.length,
               states: nodes.reduce((m, n) => (m[n.state || ""] = (m[n.state || ""] || 0) + 1, m), {}) };
    });
  });
}

async function controls(page) {
  return page.evaluate((riskySrc) => {
    const risky = new RegExp(riskySrc, "i");
    const label = el => (el.getAttribute("aria-label") || el.innerText || el.getAttribute("title") || "").replace(/\s+/g, " ").trim().slice(0, 60);
    const path = el => {   // a unique CSS path from the body
      const parts = [];
      for (let e = el; e && e.nodeType === 1 && e !== document.body; e = e.parentElement) {
        const p = e.parentElement;
        const i = p ? [...p.children].filter(c => c.tagName === e.tagName).indexOf(e) + 1 : 1;
        parts.unshift(`${e.tagName.toLowerCase()}:nth-of-type(${i})`);
      }
      return "body > " + parts.join(" > ");
    };
    const visible = el => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el); return r.width > 2 && r.height > 2 && cs.visibility !== "hidden" && cs.display !== "none"; };
    const seen = new Set(), out = [], skipped = [];
    const cands = document.querySelectorAll('[role=tab], button[aria-expanded], [role=button][aria-expanded], button[aria-pressed], button[aria-controls], summary, button, [role=button]');
    for (const el of cands) {
      if (!visible(el) || el.closest("form") || el.disabled) continue;
      const text = label(el);
      if (!text || seen.has(text)) continue;
      if (el.matches("[role=tab][aria-selected=true], button[aria-pressed=true], button[aria-expanded=true]")) continue;
      if (risky.test(text) || el.type === "submit") { skipped.push(text); continue; }
      const how = el.matches("[role=tab]") ? "tab" : el.hasAttribute("aria-expanded") ? "expander" : el.hasAttribute("aria-pressed") ? "toggle"
        : el.tagName === "SUMMARY" ? "details" : /^(list|grid|field|map|table|gallery|view|all|show)/i.test(text) ? "view switch" : "button";
      seen.add(text);
      out.push({ label: text, how, path: path(el) });
    }
    const rank = { "view switch": 0, tab: 1, toggle: 2, expander: 3, details: 4, button: 5 };
    out.sort((a, b) => rank[a.how] - rank[b.how]);
    return { out, skipped };
  }, RISKY.source);
}

const report = { states: [], controls_skipped: [] };
try {
  const page = await open();
  // The page as visitors and screen readers get it: after scripts ran, without what is hidden from both
  // (display:none, visibility:hidden, aria-hidden, the hidden attribute). Hidden templates aren't judged.
  report.rendered_html = (await page.evaluate(() => {
    const clone = document.documentElement.cloneNode(true);
    const orig = [document.documentElement, ...document.documentElement.querySelectorAll("*")];
    const copy = [clone, ...clone.querySelectorAll("*")];
    const drop = [];
    orig.forEach((el, i) => {
      if (el === document.documentElement || el.closest("head")) return;
      const cs = getComputedStyle(el);
      if (cs.display === "none" || cs.visibility === "hidden" || el.getAttribute("aria-hidden") === "true" || el.hidden) drop.push(copy[i]);
    });
    drop.forEach(e => e.remove());
    return "<!doctype html>" + clone.outerHTML;
  })).slice(0, 3_000_000);
  report.item_states = await page.evaluate(() => {
    const STATE = /(^|[-_])(sold[-_]?out|sold|out[-_]of[-_]stock|unavailable)($|[-_])/i;
    const groups = {};
    for (const el of document.querySelectorAll("[class]")) {
      const cls = [...el.classList];
      const st = cls.find(c => STATE.test(c));
      if (!st) continue;
      const base = cls.find(c => !STATE.test(c) && !/^(is|has|js)-/.test(c)) || el.tagName.toLowerCase();
      const key = el.tagName.toLowerCase() + "." + base;
      groups[key] = groups[key] || { total: document.querySelectorAll(key).length, in_state: 0, state: st };
      groups[key].in_state++;
    }
    return groups;
  });
  // Every script and stylesheet the page really loads, including ones other scripts add later (ZAB-204).
  report.scripts = await page.evaluate(() => {
    const seen = new Map();
    for (const s of document.querySelectorAll("script[src], link[rel~=stylesheet][href]")) {
      const src = s.src || s.href;
      if (src) seen.set(src, { src, kind: s.tagName === "SCRIPT" ? "script" : "style", integrity: s.integrity || "", dom: true });
    }
    for (const e of performance.getEntriesByType("resource")) {
      const style = e.initiatorType === "link" && /\.css(\?|$)/.test(e.name);
      if ((e.initiatorType === "script" || style) && !seen.has(e.name))
        seen.set(e.name, { src: e.name, kind: e.initiatorType === "script" ? "script" : "style", integrity: "", dom: false });
    }
    return [...seen.values()].slice(0, 300);
  });
  // Forms as built (hidden honeypot fields and invisible human checks included) and the page's own links (ZAB-217).
  // Inputs outside any <form> (script-driven signups) are wrapped so they count as a form too.
  // Many sites load their human check only once a visitor starts on a form: focus each form's first field like a
  // visitor would (nothing is typed or sent) and record any check that loads.
  report.focus_loaded = await page.evaluate(async () => {
    const CHECK = /challenges\.cloudflare\.com|recaptcha|hcaptcha|friendlycaptcha|altcha/i;
    const fields = [...document.querySelectorAll("form input:not([type=hidden]), form textarea, input[type=email], textarea")]
      .filter(i => i.offsetParent !== null).slice(0, 6);
    for (const f of fields) { try { f.focus(); f.dispatchEvent(new FocusEvent("focusin", { bubbles: true })); } catch (e) {} await new Promise(r => setTimeout(r, 700)); }
    await new Promise(r => setTimeout(r, 1500));
    if (document.activeElement) document.activeElement.blur();
    const hits = performance.getEntriesByType("resource").map(e => e.name).filter(n => CHECK.test(n));
    for (const s of document.scripts) if (s.src && CHECK.test(s.src)) hits.push(s.src);
    return [...new Set(hits)].slice(0, 10);
  });
  const forms = await page.evaluate(() => {
    // mark fields people can't see (CSS-hidden, off-screen, zero-size): a filled one means a bot (a honeypot)
    for (const i of document.querySelectorAll("input:not([type=hidden]), textarea")) {
      const cs = getComputedStyle(i), r = i.getBoundingClientRect(), box = i.closest("div,p,label,span") || i;
      const bs = getComputedStyle(box);
      if (cs.display === "none" || cs.visibility === "hidden" || bs.display === "none" || bs.visibility === "hidden" ||
          r.width < 2 || r.height < 2 || r.right < 0 || r.left < -500 || +cs.opacity === 0 || +bs.opacity === 0)
        i.setAttribute("data-zs-unseen", "1");
    }
    const parts = [...document.forms].map(f => f.outerHTML.slice(0, 20000));
    const loose = [...document.querySelectorAll("input[type=email], input[type=password], textarea")].filter(i => !i.form);
    const boxes = new Set(loose.map(i => i.parentElement?.parentElement?.parentElement || i.parentElement).filter(Boolean));
    for (const b of boxes) parts.push(`<form data-loose="1">${b.innerHTML.slice(0, 20000)}</form>`);
    const widgets = [...document.querySelectorAll(".cf-turnstile, .g-recaptcha, .h-captcha, .frc-captcha, [data-sitekey], iframe[src*=challenges], iframe[src*=recaptcha], iframe[src*=hcaptcha]")]
      .map(w => `<div class="${w.className}" src="${w.src || ""}"></div>`);
    const links = [...document.querySelectorAll("a[href]")].map(a => a.href).filter(h => h.startsWith(location.origin)).slice(0, 300);
    return { html: widgets.join("") + parts.join("\n"), links };
  });
  report.forms_html = forms.html;
  report.links = forms.links;
  report.states.push({ label: "default view", how: "load", violations: await axe(page),
                       text_chars: await page.evaluate(() => document.body.innerText.length) });
  const { out, skipped } = await controls(page);
  report.controls_skipped = skipped.slice(0, 20);
  await page.close();
  if (job.keyboard !== false) {   // keyboard run on a fresh load of the default view (ZAB-211)
    const kp = await open();
    try {
      const k = await keyboardRun(kp, job.max_tabs || 60);
      report.keyboard = k.summary;
      report.states[0].violations.push(...k.violations);
    } catch (e) {
      report.keyboard = { error: String(e && e.message || e).slice(0, 200) };
    }
    await kp.close();
  }
  for (const c of out.slice(0, job.max_states ?? 8)) {
    const p = await open();
    try {
      const startUrl = p.url();
      const el = await p.$(c.path);
      if (!el) { await p.close(); continue; }
      await el.click({ delay: 20 });
      await new Promise(r => setTimeout(r, 1200));
      if (p.url().split("#")[0] !== startUrl.split("#")[0]) { await p.close(); continue; }   // it left the page: not a view
      report.states.push({ label: c.label, how: c.how, path: c.path, violations: await axe(p),
                           text_chars: await p.evaluate(() => document.body.innerText.length) });
    } catch (e) {
      report.states.push({ label: c.label, how: c.how, error: String(e && e.message || e).slice(0, 200) });
    }
    await p.close();
  }
} catch (e) {
  report.error = String(e && e.message || e).slice(0, 300);
} finally {
  await browser.close();
}
report.blocked_writes = BLOCKED;   // requests stopped because they weren't plain reads
console.log(JSON.stringify(report));
