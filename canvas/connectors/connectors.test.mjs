import test from "node:test";
import assert from "node:assert/strict";
import { mkdtemp } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";

process.env.ZS_CANVAS_CACHE_DIR = await mkdtemp(join(tmpdir(), "zs-canvas-"));
const { cached, purgeExpired, MAX_TTL_MS } = await import("./cache.mjs");
const { parseSaves, parseBoards } = await import("./savee.mjs");
const { toCase } = await import("./rebrand.mjs");

test("cache never serves an entry older than 24 hours, even if a longer TTL is asked", async () => {
  let loads = 0;
  const load = async () => ({ n: ++loads });
  const t0 = 1_000_000;
  assert.equal((await cached("k", 99 * MAX_TTL_MS, load, t0)).cache, "miss");
  assert.equal((await cached("k", 99 * MAX_TTL_MS, load, t0 + MAX_TTL_MS - 1)).cache, "hit");
  assert.equal((await cached("k", 99 * MAX_TTL_MS, load, t0 + MAX_TTL_MS)).cache, "miss");
  assert.equal(loads, 2);
});

test("purgeExpired deletes entries past 24 hours", async () => {
  await cached("old", 1000, async () => ({ x: 1 }), 5);
  assert.ok((await purgeExpired(5 + MAX_TTL_MS + 1)) >= 1);
});

test("parseSaves keeps ids and links only", () => {
  const t = `1 saves:\n\n1. Title\n   savee: https://savee.com/i/abc/\n   source: https://example.com/p\n   image 10×10: https://dm.savee-cdn.com/x.avif\n   private\n   id: 123\n\nMore results are available. To get the next page, call this tool again with cursor: 5`;
  const r = parseSaves(t);
  assert.deepEqual(r.saves[0], { id: "123", title: "Title", url: "https://savee.com/i/abc/", sourceUrl: "https://example.com/p", imageUrl: "https://dm.savee-cdn.com/x.avif", private: true });
  assert.equal(r.nextCursor, "5");
});

test("parseBoards reads id, short id, link and privacy", () => {
  const b = parseBoards(`1 boards:\n\n1. UI references\n   15 saves\n   savee: https://savee.com/u/boards/ui/\n   private\n   id: aa\n   short id: bb`);
  assert.deepEqual(b[0], { name: "UI references", saveCount: 15, url: "https://savee.com/u/boards/ui/", private: true, id: "aa", shortId: "bb" });
});

test("toCase drops write-ups and tracking, keeps links", () => {
  const c = toCase({ name: "A", slug: "a", type: "bento", url: "https://www.rebrand.gallery/bento/a?utm_source=x&utm_medium=y", excerpt: "long text", tags: ["t"], industry: ["Health"] });
  assert.equal(c.url, "https://www.rebrand.gallery/bento/a");
  assert.equal("excerpt" in c, false);
});

import { stat, readdir, writeFile as wf, mkdir, chmod } from "node:fs/promises";

test("expired entry plus a failing load: the file is gone", async () => {
  const dir = process.env.ZS_CANVAS_CACHE_DIR;
  const t0 = 10_000_000;
  await cached("stale", 1000, async () => ({ v: 1 }), t0);
  const before = (await readdir(dir)).length;
  await assert.rejects(cached("stale", 1000, async () => { throw new Error("offline"); }, t0 + MAX_TTL_MS + 1), /offline/);
  assert.equal((await readdir(dir)).length, before - 1);
});

test("reads purge other expired entries too", async () => {
  const dir = process.env.ZS_CANVAS_CACHE_DIR;
  const t0 = 20_000_000;
  await cached("a", 1000, async () => ({ v: 1 }), t0);
  await cached("b", 1000, async () => ({ v: 2 }), t0 + MAX_TTL_MS + 5); // purges "a" before it loads
  const names = await readdir(dir);
  assert.equal(names.length, 1);
});

test("cache dir is 0700 and files are 0600; looser existing modes are repaired", async () => {
  const dir = process.env.ZS_CANVAS_CACHE_DIR;
  const t0 = 30_000_000;
  await cached("perm", 1000, async () => ({ v: 1 }), t0);
  await chmod(dir, 0o755);
  for (const n of await readdir(dir)) await chmod(join(dir, n), 0o644);
  await cached("perm", 1000, async () => ({ v: 1 }), t0 + 1); // a read repairs
  assert.equal((await stat(dir)).mode & 0o777, 0o700);
  for (const n of await readdir(dir)) assert.equal((await stat(join(dir, n))).mode & 0o777, 0o600);
});

test("hit results are marked cached, misses live", async () => {
  const t0 = 40_000_000;
  const m = await cached("mark", 1000, async () => ({ v: 1 }), t0);
  const h = await cached("mark", 1000, async () => ({ v: 1 }), t0 + 1);
  assert.deepEqual([m.live, m.cache, h.live, h.cache], [true, "miss", false, "hit"]);
});
