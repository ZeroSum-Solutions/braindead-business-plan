#!/usr/bin/env node
// Demonstration of the C2 connection layer. Run: node canvas/connectors/demo.mjs [industry]
import { searchCases } from "./rebrand.mjs";
import { boardByName, boardSaves } from "./savee.mjs";
import { purgeExpired } from "./cache.mjs";

console.log("expired cache entries purged:", await purgeExpired());
const industry = process.argv[2] ?? "Health";
const rb = await searchCases({ industry, query: "calm, trustworthy identity for a solo wellness practitioner", limit: 10 });
console.log(`\nRebrand live search, industry=${industry}: ${rb.cases.length} cases of ${rb.total} (cache ${rb.cache})`);
rb.cases.forEach((c, i) => console.log(`${String(i + 1).padStart(2)}. ${c.name} (${c.agency}) ${c.url}`));

const board = await boardByName("ZS Agent Business canvas refs");
const s = await boardSaves(board.shortId);
console.log(`\nSavee board "${board.name}" ${board.url} (${board.private ? "private" : "public"}): ${s.saves.length} saves (cache ${s.cache})`);
s.saves.forEach((v, i) => console.log(`${String(i + 1).padStart(2)}. ${v.id} ${v.url}  source: ${v.sourceUrl}`));
