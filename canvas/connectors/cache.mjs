// Short-lived cache. Hard cap 24 h (ZAB-10 restriction). Lives outside the repo; never in zs-design.
import { mkdir, readFile, writeFile, readdir, unlink, chmod, rename } from "node:fs/promises";
import { homedir } from "node:os";
import { join } from "node:path";
import { createHash } from "node:crypto";

export const MAX_TTL_MS = 24 * 60 * 60 * 1000;
const dir = () => process.env.ZS_CANVAS_CACHE_DIR ?? join(homedir(), ".cache", "zs-canvas");

async function ensureDir() {
  await mkdir(dir(), { recursive: true, mode: 0o700 });
  await chmod(dir(), 0o700); // repairs a directory created with looser permissions
}

// Expired entries are deleted first, on every read and write, whether or not load() succeeds.
export async function cached(key, ttlMs, load, now = Date.now()) {
  const ttl = Math.min(ttlMs, MAX_TTL_MS);
  const f = join(dir(), createHash("sha1").update(key).digest("hex") + ".json");
  await purgeExpired(now);
  try {
    const e = JSON.parse(await readFile(f, "utf8"));
    if (now - e.at < ttl && now - e.at >= 0) return { ...e.value, cache: "hit", live: false, fetchedAt: e.at };
  } catch {}
  const value = await load();
  await ensureDir();
  const tmp = `${f}.${process.pid}.tmp`;
  await writeFile(tmp, JSON.stringify({ at: now, value }), { mode: 0o600 });
  await rename(tmp, f);
  return { ...value, cache: "miss", live: true, fetchedAt: now };
}

// Delete every entry older than the cap (or unreadable) and tighten permissions on the rest.
export async function purgeExpired(now = Date.now()) {
  let n = 0;
  let names;
  try { names = await readdir(dir()); await chmod(dir(), 0o700); } catch { return 0; }
  for (const name of names) {
    const f = join(dir(), name);
    try {
      const e = JSON.parse(await readFile(f, "utf8"));
      if (now - e.at < MAX_TTL_MS && now - e.at >= 0) { await chmod(f, 0o600); continue; }
    } catch {}
    await unlink(f).catch(() => {}); n++;
  }
  return n;
}
