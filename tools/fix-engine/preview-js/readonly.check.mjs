// Proves in a real browser that no window can send a write (ZAB-195). Run it after a change to readonly.mjs:
//   node readonly.check.mjs <path to Chrome>
import http from "node:http";
import puppeteer from "puppeteer-core";
import { closePopups, readOnly } from "./readonly.mjs";

const writes = [];
const server = http.createServer((req, res) => {
  if (req.method !== "GET") writes.push(`${req.method} ${req.url}`);
  res.setHeader("content-type", "text/html");
  res.end(req.url === "/new" ? "<script>fetch('/on-load', {method: 'POST'}); navigator.sendBeacon('/beacon', 'x')</script>"
    : `<form method="post" action="/new-tab" target="_blank"><button>form into a new tab</button></form>
       <form method="post" action="/same-tab"><button>form in this tab</button></form>
       <button onclick="open('/new')">window.open</button>
       <a href="/new" target="_blank" rel="noopener"><button>link without an opener</button></a>`);
});
await new Promise(r => server.listen(0, "127.0.0.1", r));
const browser = await puppeteer.launch({ executablePath: process.argv[2], headless: true, args: process.getuid?.() === 0 ? ["--no-sandbox"] : [] });
const blocked = await closePopups(browser);
for (let i = 0; i < 4; i++) {
  const page = await browser.newPage();
  await readOnly(page, blocked);
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await (await page.$$("button"))[i].click();
  await new Promise(r => setTimeout(r, 500));
  await page.close();
}
await browser.close();
server.close();
console.log(writes.length ? `FAILED: these writes got out: ${writes.join(", ")}` : `OK: ${blocked.count} writes stopped, none got out`);
process.exitCode = writes.length || !blocked.count ? 1 : 0;
