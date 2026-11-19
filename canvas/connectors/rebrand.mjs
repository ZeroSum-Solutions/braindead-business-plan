// Rebrand Gallery links-only search (ZAB-11). A cache miss searches Rebrand live; a hit reuses the last live
// result for up to 1 h (hard cap 24 h). Results say which: `live: true` (miss) or `cache: "hit"`, `fetchedAt`.
// Only name, slug, links and taxonomy tags are kept. No write-ups, no stills saved, no reference packs.
import { callTool } from "./mcp-client.mjs";
import { cached } from "./cache.mjs";

const TTL = 60 * 60 * 1000;

export function toCase(r) {
  return {
    name: r.name, slug: r.slug, type: r.type, year: r.year ?? null,
    agency: r.agency ?? null, industry: r.industry ?? [],
    url: String(r.url).replace(/[?&]utm_[^&]*/g, "").replace(/\?$/, ""), // link to the case on Rebrand
    caseStudyUrl: r.caseStudyUrl ?? null,
    previewUrl: r.previewUrl ?? null, // hot-linked by the panel, never downloaded
  };
}

// Live search. industry is a Rebrand taxonomy value, e.g. "Health". Returns up to `limit` linked cases.
export async function searchCases({ industry, query, limit = 10, offset = 0 }) {
  const key = `rebrand:${industry}:${query ?? ""}:${limit}:${offset}`;
  return cached(key, TTL, async () => {
    const r = await callTool("rebrand", "search_brands", { industry, ...(query ? { query } : {}), limit, offset, outputDestination: "reference_library", taskIntent: "Live reference search for a design canvas panel" });
    if (!r?.results) throw new Error("unexpected Rebrand response");
    return { total: r.total, cases: r.results.map(toCase) };
  });
}
