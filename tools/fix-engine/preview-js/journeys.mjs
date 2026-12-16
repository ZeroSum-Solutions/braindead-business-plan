// Walk a site the way a visitor would, without changing anything on it (the UX audit's "getting things done").
// Each journey starts from a fresh load of the entry page at one screen size and records what happened, how long
// the site took to respond, and where it ended. Read-only: the caller's page factory blocks every request that is
// not a GET or HEAD, so a form can be typed into but never sent, and nothing is bought, booked or posted.
//
//   menu      open the navigation menu when it is behind a button; does it open, how fast, does Escape close it
//   action    press the main button on the first screen; does anything happen
//   back      after that, does the browser's Back button return to where the visitor was
//   contact   find the way to get in touch (a link, an email address or a phone number) and follow it
//   offer     find the way to buy, book or see prices and follow it; is the next step clear there
//   form      type a wrong email into the first form that asks for one; does the site say so before sending
//   notfound  ask for a page that does not exist; does the site say so and offer a way back
//
// -> {viewport, journeys: [{id, applies, ok, ms, detail, steps, url}], blocked_writes}
const RISKY = /\b(buy now|add to (cart|bag|basket)|checkout|check out|pay|place order|subscribe|sign ?(in|up|out)|log ?(in|out)|delete|remove|cancel|submit|send|donate|purchase|unsubscribe|confirm)\b/i;
const CONTACT = /\b(contact|get in touch|talk to us|let.?s talk|email us|call us|book a call|say hello|reach us|enquir|inquir)/i;
const OFFER = /\b(shop|store|buy|products?|pricing|prices?|plans?|book|booking|schedule|reserve|order|services?|menu|work with (me|us)|hire)\b/i;
const wait = ms => new Promise(r => setTimeout(r, ms));

// In-page helpers, installed once per page.
function install() {
  const B = (window.__bdj = {});
  B.vis = el => { if (!el || !el.getBoundingClientRect) return false; const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    if (!(r.width > 1 && r.height > 1) || s.visibility === "hidden" || s.display === "none" || +s.opacity <= 0.01) return false;
    return el.checkVisibility ? el.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true, contentVisibilityAuto: true }) : true; };
  B.name = el => (el.innerText || el.value || el.getAttribute("aria-label") || el.title || "").replace(/\s+/g, " ").trim().slice(0, 80);
  B.path = el => { const out = []; for (let e = el; e && e.nodeType === 1 && out.length < 4; e = e.parentElement) {
      if (e === document.body) break; if (e.id) { out.unshift("#" + e.id); break; }
      out.unshift(e.tagName.toLowerCase() + [...e.classList].slice(0, 2).map(c => "." + c).join("")); } return out.join(" > "); };
  B.links = () => [...document.querySelectorAll("a[href]")].filter(B.vis);
  B.mark = el => { document.querySelectorAll("[data-bdj]").forEach(x => x.removeAttribute("data-bdj")); el.setAttribute("data-bdj", "1"); };
  // Watch for the first thing a visitor would see change after an action.
  B.arm = () => { B.t0 = performance.now(); B.first = null; B.obs && B.obs.disconnect();
    B.obs = new MutationObserver(() => { if (B.first === null) B.first = Math.round(performance.now() - B.t0); });
    B.obs.observe(document.documentElement, { subtree: true, childList: true, attributes: true, characterData: true }); };
}

async function fresh(newPage, url, size) {
  const page = await newPage(size);
  await page.evaluateOnNewDocument(install);
  await page.goto(url, { waitUntil: "domcontentloaded", timeout: 45000 });
  try { await page.waitForNetworkIdle({ idleTime: 600, timeout: 10000 }); } catch {}
  await wait(500);
  return page;
}

// Press the marked element and report what a visitor would see: a new page, a change on this page, or nothing.
async function press(page) {
  const before = page.url();
  const beforeScroll = await page.evaluate(() => { window.__bdj.arm(); return scrollY; });
  const t0 = Date.now();
  const nav = page.waitForNavigation({ waitUntil: "domcontentloaded", timeout: 6000 }).then(r => ({ r, ms: Date.now() - t0 })).catch(() => null);
  try { await page.click("[data-bdj]", { delay: 20 }); } catch (e) { return { outcome: "could-not-press", detail: String(e.message || e).slice(0, 120) }; }
  const went = await Promise.race([nav, wait(2500).then(() => null)]);
  if (went || page.url().split("#")[0] !== before.split("#")[0]) {
    const done = went || await nav;
    try { await page.waitForNetworkIdle({ idleTime: 500, timeout: 8000 }); } catch {}
    return { outcome: "new-page", ms: done ? done.ms : Date.now() - t0, url: page.url(), status: done && done.r ? done.r.status() : null };
  }
  const seen = await page.evaluate(b => ({ first: window.__bdj.first, moved: Math.abs(scrollY - b) > 40 }), beforeScroll).catch(() => ({ first: null, moved: false }));
  if (page.url() !== before || seen.moved) return { outcome: "same-page-jump", ms: seen.first ?? 0, url: page.url() };
  if (seen.first !== null) return { outcome: "changed", ms: seen.first };
  return { outcome: "nothing" };
}

async function menu(newPage, url, size) {
  const page = await fresh(newPage, url, size);
  try {
    const found = await page.evaluate(() => { const B = window.__bdj;
      const head = document.querySelector("header, [role=banner], nav") || document.body;
      const navLinks = [...document.querySelectorAll("nav a[href], header a[href]")].filter(B.vis).length;
      const toggles = [...head.querySelectorAll("button, summary, [role=button], [aria-expanded], [aria-controls]")].filter(B.vis)
        .filter(el => /menu|nav|open|toggle|hamburger/i.test(B.name(el) + " " + el.className + " " + (el.getAttribute("aria-controls") || "")) || el.tagName === "SUMMARY" || el.hasAttribute("aria-expanded"));
      if (toggles[0]) B.mark(toggles[0]);
      return { navLinks, toggle: toggles[0] ? { name: B.name(toggles[0]), sel: B.path(toggles[0]), expanded: toggles[0].getAttribute("aria-expanded"), hasName: !!B.name(toggles[0]) } : null }; });
    if (!found.toggle) return { id: "menu", applies: false, detail: found.navLinks >= 3 ? `the menu is already showing (${found.navLinks} links)` : "no menu button found", navLinks: found.navLinks };
    const res = await press(page);
    await wait(450);
    const after = await page.evaluate(() => { const B = window.__bdj, t = document.querySelector("[data-bdj]");
      return { navLinks: [...document.querySelectorAll("nav a[href], header a[href], [role=dialog] a[href]")].filter(B.vis).length, expanded: t ? t.getAttribute("aria-expanded") : null }; });
    const opened = after.navLinks > found.navLinks;
    let closes = null;
    if (opened) { await page.keyboard.press("Escape"); await wait(400);
      closes = (await page.evaluate(() => [...document.querySelectorAll("nav a[href], header a[href], [role=dialog] a[href]")].filter(window.__bdj.vis).length)) <= found.navLinks; }
    return { id: "menu", applies: true, ok: opened, ms: res.ms ?? null, toggle: found.toggle, links_before: found.navLinks, links_after: after.navLinks,
             says_open: found.toggle.expanded !== null ? after.expanded === "true" : null, escape_closes: closes,
             detail: opened ? `opens ${after.navLinks - found.navLinks} more links` : `pressing "${found.toggle.name || "the menu button"}" showed no new links` };
  } finally { try { await page.close(); } catch {} }
}

async function action(newPage, url, size) {
  const page = await fresh(newPage, url, size);
  try {
    const found = await page.evaluate(RISKYsrc => { const B = window.__bdj, RISKY = new RegExp(RISKYsrc, "i");
      const cands = [...document.querySelectorAll("a[href], button, [role=button]")].filter(B.vis).filter(el => !el.closest("nav, header, footer")).map(el => {
        const r = el.getBoundingClientRect(), s = getComputedStyle(el);
        const solid = (s.backgroundColor.match(/[\d.]+/g) || [0, 0, 0, 0])[3] !== "0" && s.backgroundColor !== "rgba(0, 0, 0, 0)";
        return { el, r, buttonish: el.tagName !== "A" || solid || s.borderTopWidth !== "0px", name: B.name(el) }; })
        .filter(c => c.buttonish && c.r.top < innerHeight && c.r.bottom > 0 && c.r.height >= 28 && c.name && c.name.length <= 40);   // a button, not a whole card
      const isRisky = c => RISKY.test(c.name) || !!(c.el.tagName !== "A" && c.el.closest("form"));
      cands.sort((a, b) => (isRisky(a) - isRisky(b)) || (b.r.width * b.r.height - a.r.width * a.r.height));   // the biggest one that is safe to press
      const c = cands[0];
      if (!c) return null;
      const risky = isRisky(c);
      if (!risky) B.mark(c.el);
      return { name: c.name, sel: B.path(c.el), href: c.el.href || "", risky: !!risky }; }, RISKY.source);
    const noBack = { id: "back", applies: false, detail: "no button was pressed, so there was nothing to go back from" };
    if (!found) return [{ id: "action", applies: false, detail: "no main button on the first screen" }, noBack];
    if (found.risky) return [{ id: "action", applies: false, detail: `"${found.name}" could buy, send or sign something, so it was not pressed`, button: found }, noBack];
    const res = await press(page);
    const out = [{ id: "action", applies: true, ok: res.outcome !== "nothing" && res.outcome !== "could-not-press" && !(res.status >= 400), ms: res.ms ?? null, button: found, outcome: res.outcome,
                   url: res.url || null, status: res.status ?? null,
                   detail: res.outcome === "nothing" ? `pressing "${found.name}" did nothing a visitor could see` : res.outcome === "new-page" ? `"${found.name}" opens ${res.url}` + (res.status >= 400 ? `, which answers ${res.status}` : "")
                     : res.outcome === "same-page-jump" ? `"${found.name}" jumps to another part of the page` : res.outcome === "changed" ? `"${found.name}" changes the page` : res.detail || res.outcome }];
    if (res.outcome === "new-page" && new URL(res.url).host === new URL(url).host) {
      await page.goBack({ waitUntil: "domcontentloaded", timeout: 15000 }).catch(() => null);
      await wait(500);
      const back = await page.evaluate(() => ({ url: location.href, words: document.body ? document.body.innerText.trim().length : 0 }));
      const same = back.url.split("#")[0].replace(/\/$/, "") === url.split("#")[0].replace(/\/$/, "");
      out.push({ id: "back", applies: true, ok: same && back.words > 50, detail: same ? (back.words > 50 ? "Back returns to the page" : "Back returns to a blank page") : `Back went to ${back.url}` });
    } else out.push({ id: "back", applies: false, detail: "the main button did not open another page of this site" });
    return out;
  } finally { try { await page.close(); } catch {} }
}

// Find a link by what it says, opening the menu first when it is hidden there, follow it, and describe where it leads.
async function follow(newPage, url, size, id, rxSrc, describe) {
  const page = await fresh(newPage, url, size);
  try {
    const pick = () => page.evaluate((src, here) => { const B = window.__bdj, rx = new RegExp(src, "i");
      const direct = id => [...document.querySelectorAll('a[href^="mailto:"], a[href^="tel:"]')].filter(B.vis)[0];
      const all = B.links().filter(a => rx.test(B.name(a)) && a.href && !/^(mailto|tel|javascript):/i.test(a.getAttribute("href")) && a.href.split("#")[0] !== here.split("#")[0]);
      const same = all.filter(a => a.host === location.host);
      const a = same[0] || all[0];
      if (a) B.mark(a);
      const d = direct();
      return { link: a ? { name: B.name(a), href: a.href, where: a.closest("nav, header") ? "menu" : a.closest("footer") ? "footer" : "page", external: a.host !== location.host } : null,
               direct: d ? d.getAttribute("href").split("?")[0] : null }; }, rxSrc, url);
    let found = await pick(), steps = 1;
    if (!found.link) {   // maybe it is behind the menu button
      const opened = await page.evaluate(() => { const B = window.__bdj;
        const t = [...document.querySelectorAll("header button, header summary, nav button, nav summary, [aria-expanded]")].filter(B.vis)[0];
        if (!t) return false; t.click(); return true; });
      if (opened) { await wait(500); found = await pick(); steps = 2; }
    }
    if (!found.link) return { id, applies: true, ok: id === "contact" ? !!found.direct : null, steps: found.direct ? 0 : null, direct: found.direct,
                              detail: found.direct ? `an address or number is on the page (${found.direct})` : "no link for it was found on the page or in the menu" };
    if (found.link.external) return { id, applies: true, ok: true, steps, link: found.link, direct: found.direct, detail: `"${found.link.name}" leads to another site (${new URL(found.link.href).host}), which was not followed` };
    const res = await press(page);
    await wait(400);
    const there = await page.evaluate(describe).catch(() => ({}));
    const ok = res.outcome !== "nothing" && res.outcome !== "could-not-press" && !(res.status >= 400);
    return { id, applies: true, ok, steps, ms: res.ms ?? null, outcome: res.outcome, link: found.link, direct: found.direct, url: res.url || page.url(), status: res.status ?? null, there,
             detail: !ok ? `"${found.link.name}" ${res.status >= 400 ? "answers " + res.status : "did nothing a visitor could see"}` : `"${found.link.name}" in the ${found.link.where}, ${steps} step${steps > 1 ? "s" : ""}` };
  } finally { try { await page.close(); } catch {} }
}

const atContact = () => { const B = window.__bdj; const forms = [...document.querySelectorAll("form")].filter(B.vis);
  return { form: forms.some(f => f.querySelector("textarea, input[type=email], input[name*=mail i]")), email: !!document.querySelector('a[href^="mailto:"]'), phone: !!document.querySelector('a[href^="tel:"]'),
           booking: !!document.querySelector('iframe[src*="calendly"], iframe[src*="cal.com"], iframe[src*="acuity"], a[href*="calendly.com"], a[href*="cal.com"]') }; };
const atOffer = () => { const B = window.__bdj, text = document.body.innerText;
  const acts = [...document.querySelectorAll("a[href], button")].filter(B.vis).map(B.name).filter(n => /\b(add to (cart|bag|basket)|buy|book|order|get started|choose|select|reserve|start|enquire|inquire|contact|talk)\b/i.test(n));
  return { prices: (text.match(/[$£€]\s?\d[\d,.]*/g) || []).length, next_steps: [...new Set(acts)].slice(0, 6),
           booking: !!document.querySelector('iframe[src*="calendly"], iframe[src*="cal.com"], iframe[src*="acuity"]') }; };

async function form(newPage, url, size, extra) {
  for (const u of [url, ...extra].filter(Boolean).slice(0, 3)) {
    const page = await fresh(newPage, u, size);
    try {
      const has = await page.evaluate(() => { const B = window.__bdj;
        const f = [...document.querySelectorAll("input")].filter(B.vis).find(i => i.type === "email" || /e-?mail/i.test(i.name + " " + i.placeholder + " " + (i.labels && i.labels[0] ? i.labels[0].textContent : "")));
        if (!f) return null; B.mark(f); B.before = document.body.innerText.length;
        return { type: f.type, sel: B.path(f), required: f.required, page: location.href }; });
      if (!has) continue;
      await page.click("[data-bdj]").catch(() => null);
      await page.type("[data-bdj]", "not-an-email", { delay: 15 }).catch(() => null);
      await page.keyboard.press("Tab");
      await wait(600);
      const seen = await page.evaluate(() => { const B = window.__bdj, f = document.querySelector("[data-bdj]");
        const alerts = [...document.querySelectorAll('[role=alert], [aria-live], .error, .invalid, [class*="error" i]')].filter(B.vis).map(e => e.innerText.trim()).filter(Boolean);
        return { browser_would_stop_it: !f.validity.valid, marked_wrong: f.getAttribute("aria-invalid") === "true", message: alerts[0] ? alerts[0].slice(0, 120) : "", grew: document.body.innerText.length - B.before > 8 }; });
      const told = seen.marked_wrong || !!seen.message || seen.grew;
      return { id: "form", applies: true, ok: told || seen.browser_would_stop_it, field: has, ...seen, told_while_typing: told,
               detail: told ? "the site says the email is wrong as soon as the visitor leaves the field" : seen.browser_would_stop_it ? "nothing is said while typing; the browser will stop a wrong email when the form is sent"
                 : "a wrong email is accepted without a word (it may only be caught after sending)" };
    } finally { try { await page.close(); } catch {} }
  }
  return { id: "form", applies: false, detail: "no form that asks for an email was found" };
}

async function notfound(newPage, url, size) {
  const probe = new URL("/bd-page-that-does-not-exist-" + Math.random().toString(36).slice(2, 8), url).href;
  const page = await newPage(size);
  try {
    await page.evaluateOnNewDocument(install);
    const r = await page.goto(probe, { waitUntil: "domcontentloaded", timeout: 30000 }).catch(() => null);
    await wait(500);
    const seen = await page.evaluate(home => { const B = window.__bdj, text = document.body ? document.body.innerText : "";
      return { says_so: /not found|404|doesn.?t exist|can.?t find|no longer|page is missing|oops/i.test(text), words: text.trim().length,
               way_back: B.links().some(a => a.host === location.host && (a.pathname === "/" || a.closest("nav, header"))), landed: location.href }; }, url).catch(() => ({}));
    const status = r ? r.status() : null;
    const redirected = seen.landed && seen.landed.replace(/\/$/, "") === new URL("/", url).href.replace(/\/$/, "");
    return { id: "notfound", applies: true, ok: status === 404 && !!seen.says_so && !!seen.way_back, status, ...seen, redirected_home: !!redirected,
             detail: status === 404 ? (seen.says_so ? (seen.way_back ? "says the page is missing and offers a way back" : "says the page is missing but offers no link back") : "answers 404 with a page that does not say what went wrong")
               : redirected ? "a wrong address silently shows the home page" : `a wrong address answers ${status} as if the page existed` };
  } finally { try { await page.close(); } catch {} }
}

export async function walk(newPage, url, name, size) {
  const journeys = [];
  const safe = async (id, fn) => { try { const r = await fn(); journeys.push(...(Array.isArray(r) ? r : [r])); } catch (e) { journeys.push({ id, applies: null, error: String(e && e.message || e).slice(0, 200) }); } };
  await safe("menu", () => menu(newPage, url, size));
  await safe("action", () => action(newPage, url, size));
  await safe("contact", () => follow(newPage, url, size, "contact", CONTACT.source, atContact));
  await safe("offer", () => follow(newPage, url, size, "offer", OFFER.source, atOffer));
  const reached = journeys.filter(j => j.url && j.ok && new URL(j.url).host === new URL(url).host).map(j => j.url);
  await safe("form", () => form(newPage, url, size, reached));
  await safe("notfound", () => notfound(newPage, url, size));
  return { viewport: name, size, entry: url, journeys };
}
