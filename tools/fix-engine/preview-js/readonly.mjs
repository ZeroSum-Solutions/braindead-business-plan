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

// A click can open a new window (window.open, target=_blank). That page isn't ours and has no guard, so it is closed
// at once: exploring stays on the page we were asked to check.
export function closePopups(browser) {
  browser.on("targetcreated", async t => {
    if (t.type() !== "page" || !t.opener()) return;
    try { const p = await t.page(); if (p) await p.close(); } catch {}
  });
}
