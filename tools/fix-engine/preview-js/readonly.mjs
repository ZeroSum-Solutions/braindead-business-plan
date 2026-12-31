// Read-only browsing (ZAB-195): exploring a live site must never change anything on it. Pressing a button runs the
// site's own code, and a button with a harmless-looking name ("Join", "Notify me", "+") can still send a form or
// call an API. So every request the page makes that isn't a plain read (GET or HEAD) is stopped before it leaves
// the browser: form posts, fetch/XHR writes, beacons, preflights. Counted in `blocked` for the report.
export async function readOnly(page, blocked = { count: 0, methods: {} }) {
  await page.setRequestInterception(true);
  page.on("request", req => {
    if (req.isInterceptResolutionHandled()) return;
    const m = req.method().toUpperCase();
    if (m === "GET" || m === "HEAD") return req.continue();
    blocked.count++;
    blocked.methods[m] = (blocked.methods[m] || 0) + 1;
    return req.abort("blockedbyclient");
  });
  return blocked;
}

// A click can open a new window (window.open, target=_blank). It is closed at once: exploring stays on the page we
// were asked to check. Closing alone is too late, though: the window's first request (a form that posts into a new
// tab, a script that sends on load) leaves before the page object exists. So writes are also stopped for the whole
// browser, every window included, before any page opens. Await it before the first page.
export async function closePopups(browser, blocked = { count: 0, methods: {} }) {
  const cdp = await browser.target().createCDPSession();
  cdp.on("Fetch.requestPaused", ({ requestId, request }) => {
    const m = request.method.toUpperCase();
    if (m === "GET" || m === "HEAD") return void cdp.send("Fetch.continueRequest", { requestId }).catch(() => {});
    blocked.count++;
    blocked.methods[m] = (blocked.methods[m] || 0) + 1;
    cdp.send("Fetch.failRequest", { requestId, errorReason: "BlockedByClient" }).catch(() => {});
  });
  await cdp.send("Fetch.enable", { patterns: [{ urlPattern: "*" }] });
  browser.on("targetcreated", async t => {
    if (t.type() !== "page" || !t.opener()) return;
    try { const p = await t.page(); if (p) await p.close(); } catch {}
  });
  return blocked;
}
