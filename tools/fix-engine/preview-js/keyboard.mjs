// Keyboard run (ZAB-211): use the page with the Tab key only, the way someone who can't use a mouse does.
// Records each focus stop and checks:
//   - focus visible (WCAG 2.4.7): the stop looks different focused vs not (pixel comparison of the element's area)
//   - focus not hidden (2.4.11): the focused element is on screen and not covered by something else (a sticky bar)
//   - no keyboard trap (2.1.2): Tab keeps moving and doesn't loop inside part of the page (open modal dialogs excepted)
//   - focus order (2.4.3): no positive tabindex jumping the natural order
//   - keyboard reachable (2.1.1): things with a click handler that Tab can't reach
// Nothing is typed, clicked or submitted. Returns {summary, violations} with violations shaped like axe-core's.

const sleep = ms => new Promise(r => setTimeout(r, ms));
let differ = null;   // a blank page used to count changed pixels between two screenshots
async function focusChange(page, on, off, again) {
  // pixels that change between focused and unfocused but NOT between two focused pictures: the focus style alone,
  // with animation and a blinking caret masked out. Returns {changed, moving, area} in pixels.
  if (!differ) {
    differ = await page.browser().newPage();
    await page.bringToFront();   // a page without window focus draws no focus rings
  }
  const u = x => "data:image/png;base64," + Buffer.from(x).toString("base64");
  return differ.evaluate(async (a, b, c) => {
    const load = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });
    const [x, y, z] = await Promise.all([load(a), load(b), load(c)]);
    const w = Math.min(x.width, y.width, z.width), h = Math.min(x.height, y.height, z.height);
    const px = img => { const cv = new OffscreenCanvas(w, h), g = cv.getContext("2d"); g.drawImage(img, 0, 0); return g.getImageData(0, 0, w, h).data; };
    const p = px(x), q = px(y), r = px(z);
    const d = (m, n, i) => Math.abs(m[i] - n[i]) + Math.abs(m[i + 1] - n[i + 1]) + Math.abs(m[i + 2] - n[i + 2]) > 40;
    let changed = 0, moving = 0;
    for (let i = 0; i < p.length; i += 4) {
      if (d(p, r, i)) { moving++; continue; }
      if (d(p, q, i)) changed++;
    }
    return { changed, moving, area: w * h };
  }, u(on), u(off), u(again));
}

// The element's own look, for the style witness: what a focus style changes, and the colour behind it
function styleOf(key) {
  const el = document.querySelector(`[data-zs-key="${key}"]`);
  if (!el) return null;
  const pick = cs => ["outlineStyle", "outlineWidth", "outlineColor", "boxShadow", "borderTopWidth", "borderBottomWidth", "borderBottomColor",
                      "borderTopColor", "color", "backgroundColor", "textDecorationLine", "transform", "opacity"].reduce((m, k) => (m[k] = cs[k], m), {});
  const st = pick(getComputedStyle(el));
  for (const ps of ["::before", "::after"]) { const c = getComputedStyle(el, ps); st[ps] = c.content + "|" + c.borderBottomWidth + "|" + c.backgroundColor + "|" + c.opacity + "|" + c.transform; }
  let bg = "rgb(255, 255, 255)";
  for (let e = el.parentElement; e; e = e.parentElement) { const b = getComputedStyle(e).backgroundColor; if (b && !/rgba\(.*, 0\)$|transparent/.test(b)) { bg = b; break; } }
  st.behind = bg;
  return st;
}

function contrast(a, b) {
  const rgb = s => (s.match(/[\d.]+/g) || [0, 0, 0]).slice(0, 3).map(Number);
  const lum = c => { const [r, g, b2] = rgb(c).map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * g + 0.0722 * b2; };
  const [x, y] = [lum(a), lum(b)].sort((m, n) => n - m);
  return (x + 0.05) / (y + 0.05);
}

// "visible" when the style changes in a way people can see; "blends" when the only change is an outline the same
// colour as what's behind it; "none" when nothing changes
function styleWitness(on, off) {
  if (!on || !off) return "unknown";
  const diff = Object.keys(on).filter(k => k !== "behind" && on[k] !== off[k]);
  if (!diff.length) return "none";
  const outlineOnly = diff.every(k => k.startsWith("outline"));
  if (outlineOnly && on.outlineStyle !== "none" && parseFloat(on.outlineWidth) > 0 && contrast(on.outlineColor, on.behind) < 1.5) return "blends";
  return "visible";
}

let why = "";      // why the last focus check couldn't judge, for the report
let blend = false; // the focus outline is there but the same colour as what's behind it
let shots = null;  // focused and unfocused pictures of a stop with no visible focus: evidence for the report

function describe() {   // runs in the page: the focused element as a stop
  const el = document.activeElement;
  if (!el || el === document.body || el === document.documentElement) return null;
  const sel = e => {
    const parts = [];
    for (let n = e, i = 0; n && n.nodeType === 1 && i < 5; n = n.parentElement, i++) {
      if (n.id && /^[A-Za-z][\w-]*$/.test(n.id)) { parts.unshift("#" + n.id); break; }
      const cls = [...n.classList].filter(c => /^[A-Za-z][\w-]*$/.test(c)).slice(0, 2).map(c => "." + c).join("");
      const sib = n.parentElement ? [...n.parentElement.children].filter(c => c.tagName === n.tagName) : [];
      parts.unshift(n.tagName.toLowerCase() + cls + (sib.length > 1 ? `:nth-of-type(${sib.indexOf(n) + 1})` : ""));
    }
    return parts.join(" > ");
  };
  el.scrollIntoView({ block: "nearest", inline: "nearest", behavior: "instant" });
  const r = el.getBoundingClientRect();
  const cs = getComputedStyle(el);
  const onScreen = r.width >= 2 && r.height >= 2 && r.bottom > 0 && r.right > 0 && r.top < innerHeight && r.left < innerWidth &&
    cs.visibility !== "hidden" && +cs.opacity > 0.05;
  // WCAG 2.4.11 fails focus that is entirely hidden: covered only when every sample point is under something else
  let covered = "";
  if (onScreen) {
    const pts = [[0.5, 0.5], [0.15, 0.25], [0.85, 0.25], [0.15, 0.75], [0.85, 0.75]].map(([fx, fy]) =>
      [Math.min(Math.max(r.left + r.width * fx, 1), innerWidth - 1), Math.min(Math.max(r.top + r.height * fy, 1), innerHeight - 1)]);
    const tops = pts.map(([x, y]) => document.elementFromPoint(x, y));
    if (tops.every(t => t && t !== el && !el.contains(t) && !t.contains(el))) {
      const top = tops[0];
      covered = top.tagName.toLowerCase() + ([...top.classList][0] ? "." + [...top.classList][0] : "");
    }
  }
  // focus inside something the page can't see into (a frame, or a sealed widget such as a human check): the page
  // keeps reporting the outer element while Tab moves through its insides
  const NATIVE = "a[href], button, input, select, textarea, summary, [tabindex], [contenteditable=true]";
  const sealed = el.tagName === "IFRAME" || (!el.matches(NATIVE) && !(el.innerText || "").trim());
  const check = !!el.closest(".cf-turnstile, .g-recaptcha, .h-captcha, .frc-captcha, [data-sitekey]") ||
    /challenges\.cloudflare|recaptcha|hcaptcha/.test(el.src || "") ||
    [...document.querySelectorAll("script[src]")].some(x => /challenges\.cloudflare\.com|recaptcha|hcaptcha/.test(x.src)) && sealed;
  const modal = !!el.closest("dialog[open], [role=dialog][aria-modal=true], [aria-modal=true]");
  if (!el.dataset.zsKey) el.dataset.zsKey = String((window.__zsKeys = (window.__zsKeys || 0) + 1));   // identity, not a selector
  return { key: el.dataset.zsKey, sel: sel(el), html: el.outerHTML.replace(/ data-zs-key="\d+"/, "").slice(0, 300), tag: el.tagName.toLowerCase(), tabindex: el.getAttribute("tabindex"),
           text: (el.innerText || el.getAttribute("aria-label") || el.value || "").trim().slice(0, 60), modal, onScreen, covered, sealed, check,
           rect: { x: Math.max(0, r.left - 8) + scrollX, y: Math.max(0, r.top - 8) + scrollY, width: Math.min(innerWidth, r.width + 16), height: Math.min(innerHeight, r.height + 16) } };
}

async function looksFocused(page, rect, key) {
  // compare the element's area focused and unfocused; identical pixels = no visible focus indicator. Focus moves
  // with Shift+Tab and Tab (not script), so the browser keeps drawing its keyboard focus style; scroll is held still.
  if (!rect || rect.width < 4 || rect.height < 4) { why = "too small to compare"; return null; }
  const clip = { x: rect.x, y: rect.y, width: rect.width, height: Math.min(rect.height, 600) };
  const pos = await page.evaluate(() => [scrollX, scrollY]);
  if (!(await page.evaluate(() => document.hasFocus()))) { why = "the test window lost focus"; return null; }
  const hold = () => page.evaluate(([x, y]) => scrollTo(x, y), pos);
  try {
    const styleOn = await page.evaluate(styleOf, key);
    const on = await page.screenshot({ clip });
    await page.keyboard.down("Shift"); await page.keyboard.press("Tab"); await page.keyboard.up("Shift");
    await hold(); await sleep(200);   // let transitions finish
    const off = await page.screenshot({ clip });
    const styleOff = await page.evaluate(styleOf, key);
    await page.keyboard.press("Tab");
    await hold(); await sleep(200);
    const back = await page.evaluate(() => document.activeElement && document.activeElement.dataset.zsKey);
    if (back !== key) {   // focus went elsewhere (a check widget appeared, say): put it back so the run carries on from here
      await page.evaluate(k => { const e = document.querySelector(`[data-zs-key="${k}"]`); if (e) e.focus({ preventScroll: true }); }, key);
      why = "focus moved during the check"; return null;
    }
    const again = await page.screenshot({ clip });
    const f = await focusChange(page, on, off, again);
    if (f.moving > f.area * 0.6) { why = "the area changes by itself (animation)"; return null; }
    // a focus style changes a line or more of pixels: an outline, an underline, a colour change of the text
    const seen = f.changed >= Math.max(12, Math.min(rect.width, rect.height) * 0.5);
    if (seen) return true;
    // the pictures show no change: fail it only if the styles agree (nothing changes, or the outline blends in)
    const w = styleWitness(styleOn, styleOff);
    if (w === "visible" || w === "unknown") { why = "the pictures and the styles disagree"; return null; }
    blend = w === "blends";
    shots = { focused: Buffer.from(on).toString("base64"), unfocused: Buffer.from(off).toString("base64"), changed: f.changed, moving: f.moving,
              blend, outline: styleOn.outlineColor, behind: styleOn.behind, own: styleOn.backgroundColor, text: styleOn.color };
    return false;
  } catch (e) { why = "screenshot failed"; return null; }
}

async function clickOnly(page) {
  // elements with their own click handler that the keyboard can't reach (no native focus, no tabindex).
  // The page marks likely candidates first (pointer cursor, onclick or an interactive role); then each one's own
  // listeners are read over the DevTools protocol.
  const infos = await page.evaluate(() => {
    const out = [];
    for (const el of document.querySelectorAll("body *")) {
      if (out.length >= 150) break;
      if (el.matches("a[href], button, input, select, textarea, summary, [tabindex], [contenteditable=true], label, option, iframe, video, audio, svg *")) continue;
      if (el.closest("a[href], button, summary, [tabindex]:not([tabindex='-1']), label")) continue;
      const cs = getComputedStyle(el);
      const role = el.getAttribute("role") || "";
      if (cs.cursor !== "pointer" && !el.hasAttribute("onclick") && !/^(button|link|tab|menuitem|checkbox|switch|option)$/.test(role)) continue;
      if (el.parentElement && getComputedStyle(el.parentElement).cursor === "pointer" && !el.hasAttribute("onclick") && !role) continue;   // inherited pointer
      const r = el.getBoundingClientRect();
      if (r.width < 4 || r.height < 4 || cs.visibility === "hidden") continue;
      el.setAttribute("data-zs-click", String(out.length));
      out.push({ html: el.outerHTML.slice(0, 300), tag: el.tagName.toLowerCase(), cls: [...el.classList].filter(c => /^[A-Za-z][\w-]*$/.test(c)).slice(0, 2).join("."),
                 role, onclick: el.hasAttribute("onclick"), pointer: cs.cursor === "pointer" });
    }
    return out;
  });
  const cdp = await page.createCDPSession();
  const out = [];
  for (let i = 0; i < infos.length && out.length < 20; i++) {
    const info = infos[i];
    let click = info.onclick;
    if (!click) {
      const h = await page.$(`[data-zs-click="${i}"]`);
      if (!h) continue;
      try {
        const { listeners } = await cdp.send("DOMDebugger.getEventListeners", { objectId: h.remoteObject().objectId });
        click = listeners.some(l => /^(click|mousedown|mouseup|pointerdown|pointerup)$/.test(l.type));
      } catch {}
    }
    if (click || (info.role && info.pointer)) out.push({ ...info, sel: info.tag + (info.cls ? "." + info.cls.replace(".", ".") : "") });
  }
  await cdp.detach().catch(() => {});
  return out;
}

export async function keyboardRun(page, maxTabs = 60) {
  const stops = [], keys = [];
  let trap = null, wrapped = false, stuck = 0, sealedStop = null;
  // smooth scrolling would still be gliding when we measure: the test browser jumps instead (looks are unchanged)
  await page.evaluate(() => {
    const st = document.createElement("style");
    st.textContent = "html, body, * { scroll-behavior: auto !important; }";
    document.head.appendChild(st);
    if (document.activeElement) document.activeElement.blur();
    scrollTo(0, 0);
  });
  for (let i = 0; i < maxTabs + 40; i++) {
    if (stops.length >= maxTabs) break;
    await page.keyboard.press("Tab");
    await sleep(140);
    const s = await page.evaluate(describe).catch(() => null);
    if (!s) { if (stops.length) { wrapped = true; break; } continue; }   // focus left the page: the run went all the way round
    if (keys.length && s.key === keys[keys.length - 1]) {
      // inside an embedded frame the page keeps reporting the frame while Tab moves through the frame's own
      // controls: allow a long walk there before calling it stuck
      if (++stuck >= (s.sealed ? 40 : 3) && !s.modal) {
        if (s.sealed) { sealedStop = s; break; }   // can't see inside to judge: listed for a manual check, not scored
        trap = { kind: "stuck", stop: s }; break;
      }
      continue;
    }
    stuck = 0;
    const first = keys.indexOf(s.key);
    if (first >= 0) {
      // back to a stop already seen without leaving the page: a loop. A loop through everything is the page's own
      // wrap-around; a loop through a small part (not an open modal dialog) is a trap.
      const loop = keys.length - first;
      const total = await page.evaluate(() => [...document.querySelectorAll("a[href], button:not([disabled]), input:not([type=hidden]):not([disabled]), select, textarea, summary, [tabindex]:not([tabindex='-1'])")]
        .filter(e => e.getClientRects().length).length);
      if (!s.modal && loop < total * 0.5 && loop < keys.length) trap = { kind: "loop", stop: s, loop };
      else wrapped = true;
      break;
    }
    why = ""; shots = null; blend = false; s.focus_visible = s.onScreen && !s.sealed ? await looksFocused(page, s.rect, s.key) : null;
    if (s.focus_visible === false) {   // a failure must hold up a second time
      const first = shots, firstBlend = blend;
      await sleep(400);
      why = ""; shots = null; blend = false;
      const again = await looksFocused(page, s.rect, s.key);
      if (again !== false) { s.focus_visible = null; why = "the second look disagreed"; }
      else { shots = first; blend = firstBlend; }
    }
    s.why = why; s.blend = blend; if (shots) s.shots = shots;
    keys.push(s.key);
    stops.push(s);
  }
  if (differ) { await differ.close().catch(() => {}); differ = null; }
  const v = [];
  const node = (s, summary) => ({ target: s.sel, html: s.html, summary, state: "", state_sel: "", ...(s.shots ? { shots: s.shots } : {}) });
  const add = (id, impact, help, tags, nodes) => nodes.length && v.push({ id, impact, help, tags, nodes: nodes.slice(0, 50), count: nodes.length, states: { "": nodes.length } });
  add("keyboard-focus-visible", "serious", "Keyboard focus can't be seen", ["wcag2aa", "wcag247"],
      stops.filter(s => s.focus_visible === false).map(s => node(s, s.blend
        ? `The focus outline is there but the same colour as what's behind it (${s.shots && s.shots.outline} on ${s.shots && s.shots.behind}), so it can't be seen. Give it a colour that stands out.`
        : "Nothing on screen changes when this gets keyboard focus. Add a visible focus style (:focus-visible).")));
  add("keyboard-focus-hidden", "moderate", "Keyboard focus lands on something hidden or covered", ["wcag22aa", "wcag2411"],
      stops.filter(s => (!s.onScreen || s.covered) && !s.sealed).map(s => node(s, s.onScreen ? `Covered by ${s.covered} when focused.` : `Gets focus but isn't visible on screen (${Math.round(s.rect.width)}x${Math.round(s.rect.height)}).`)));
  if (trap) add("keyboard-trap", "critical", "Keyboard focus gets stuck", ["wcag2a", "wcag212"],
      [node(trap.stop, trap.kind === "stuck" ? "Pressing Tab doesn't move focus on from here." : `Tab keeps looping through ${trap.loop} items and can't reach the rest of the page.`)]);
  add("keyboard-tabindex", "moderate", "Tab order is forced (positive tabindex)", ["wcag2a", "wcag243"],
      stops.filter(s => +s.tabindex > 0).map(s => node(s, `tabindex="${s.tabindex}" makes this jump the natural order.`)));
  const clicks = await clickOnly(page).catch(() => []);
  add("keyboard-click-only", "serious", "Works with a mouse but not the keyboard", ["wcag2a", "wcag211"],
      clicks.map(c => ({ target: c.sel, html: c.html, summary: "Has a click action but the Tab key can't reach it. Use a button or link, or add tabindex=\"0\" and Enter/Space handling.", state: "", state_sel: "" })));
  const skip = stops.length && /skip|jump to|main content/i.test(stops[0].text) ? stops[0].text : "";
  return { summary: { stops: stops.length, wrapped,
                      not_judged_widget: sealedStop ? (sealedStop.check ? "a human check (it opens for automated browsers) kept keyboard focus in our test browser" : `focus stayed inside ${sealedStop.tag === "iframe" ? "an embedded frame" : "a sealed widget"} (${sealedStop.sel.slice(-60)}): check by hand`) : "", trap: trap ? trap.stop.sel : "", skip_link: skip,
                      no_focus_style: stops.filter(s => s.focus_visible === false).length,
                      not_judged: stops.filter(s => s.focus_visible === null).length, not_judged_why: [...new Set(stops.map(s => s.why).filter(Boolean))].slice(0, 5), order: stops.slice(0, 40).map(s => s.text || s.tag) },
           violations: v };
}
