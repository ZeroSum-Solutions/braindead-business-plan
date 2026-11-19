// Short-lived cache. Hard cap 24 h (ZAB-10 restriction). Lives outside the repo; never in zs-design.
import { mkdir, readFile, writeFile, readdir, unlink } from "node:fs/promises";
import { homedir } from "node:os";
import { join } from "node:path";
import { createHash } from "node:crypto";

export const MAX_TTL_MS = 24 * 60 * 60 * 1000;
const dir = () => process.env.ZS_CANVAS_CACHE_DIR ?? join(homedir(), ".cache", "zs-canvas");

export async function cached(key, ttlMs, load, now = Date.now()) {
  const ttl = Math.min(ttlMs, MAX_TTL_MS);
  const f = join(dir(), createHash("sha1").update(key).digest("hex") + ".json");
  try {
    const e = JSON.parse(await readFile(f, "utf8"));
    if (now - e.at < ttl && now - e.at >= 0) return { ...e.value, cache: "hit", fetchedAt: e.at };
  } catch {}
  const value = await load();
  await mkdir(dir(), { recursive: true });
  await purgeExpired(now); // expired entries are deleted on every write, not only on panel start
  await writeFile(f, JSON.stringify({ at: now, value }));
  return { ...value, cache: "miss", fetchedAt: now };
}

// Delete every entry older than the cap. Call on panel start.
export async function purgeExpired(now = Date.now()) {
  let n = 0;
  try {
    for (const name of await readdir(dir())) {
      const f = join(dir(), name);
      try { const e = JSON.parse(await readFile(f, "utf8")); if (now - e.at < MAX_TTL_MS) continue; } catch {}
      await unlink(f); n++;
    }
  } catch {}
  return n;
}
