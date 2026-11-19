// Savee links-only connector (ZAB-10). Reads our own boards and saves live; keeps IDs, Savee links and
// source URLs. No image bytes, no catalogue copy, no import into zs-design. Never posts comments.
import { callTool } from "./mcp-client.mjs";
import { cached } from "./cache.mjs";

const TTL = 60 * 60 * 1000; // 1 h default; cache.mjs caps at 24 h

export function parseBoards(text) {
  return text.split(/\n(?=\d+\. )/).filter((b) => /^\d+\. /.test(b)).map((b) => {
    const g = (re) => b.match(re)?.[1];
    return {
      name: b.match(/^\d+\. (.+)/)[1].trim(),
      saveCount: Number(g(/(\d+) saves?/) ?? 0),
      url: g(/savee: (\S+)/),
      private: /\n\s+private\b/.test(b),
      id: g(/\n\s+id: (\S+)/),
      shortId: g(/short id: (\S+)/),
    };
  });
}

export function parseSaves(text) {
  const body = text.split("\n").slice(1).join("\n");
  const next = text.match(/cursor: (\S+)/)?.[1] ?? null;
  const saves = body.split(/\n(?=\d+\. )/).filter((b) => /^\d+\. /.test(b)).map((b) => {
    const g = (re) => b.match(re)?.[1];
    return {
      id: g(/\n\s+id: (\S+)/),
      title: b.match(/^\d+\. ([^\n]*)/)[1].trim().slice(0, 140),
      url: g(/savee: (\S+)/),
      sourceUrl: g(/source: (\S+)/) ?? null,
      imageUrl: g(/(?:image|video) \d+×\d+: (\S+)/) ?? null, // link only, hot-linked by the panel, never downloaded
      private: /\n\s+private\b/.test(b),
    };
  });
  return { saves, nextCursor: next };
}

export const listBoards = () => cached("savee:boards", TTL, async () => ({ boards: parseBoards(await callTool("savee", "list_boards")) }));

export async function boardByName(name) {
  const { boards } = await listBoards();
  const b = boards.find((x) => x.name.toLowerCase() === name.toLowerCase());
  if (!b) throw new Error(`no Savee board named "${name}"`);
  return b;
}

export const boardSaves = (boardId, { limit = 30, cursor } = {}) =>
  cached(`savee:board:${boardId}:${limit}:${cursor ?? ""}`, TTL, async () =>
    parseSaves(await callTool("savee", "list_board_saves", { board_id: boardId, limit, ...(cursor ? { cursor } : {}) })));

export const search = (query, { limit = 10 } = {}) =>
  cached(`savee:search:${query}:${limit}`, TTL, async () => parseSaves(await callTool("savee", "search", { query, limit })));
