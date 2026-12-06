import { render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it } from "vitest";
import type { Artboard, Asset } from "../src/core/types";
import { ArtboardPreview } from "../src/preview/ArtboardPreview";
import { ArtboardSnapshot } from "../src/preview/ArtboardSnapshot";
import { AssetUrlCache, assetUrlCache, isResolvedDataUrl, NO_ASSETS, registerAssetResolver, type AssetResolver } from "../src/preview/assets";
import { sanitizeArtboardHtml } from "../src/preview/sanitize";
import { snapshotCache, snapshotKey } from "../src/preview/snapshot";
import { buildSrcdoc } from "../src/preview/srcdoc";

const PNG = "data:image/png;base64,iVBORw0KGgo=";
const OTHER_PNG = "data:image/png;base64,R0lGODlh";

const RIGHTS = { inputs: [], source: "test fixture", licence: "test only" };

function mishAsset(id = "hero"): Asset {
  return { id, kind: "image", uri: `mish:proj-1/${id}.png`, rights: RIGHTS };
}

function artboard(html: string): Artboard {
  return { id: "ab-1", name: "One", kind: "web", width: 200, height: 100, content: { html }, assetIds: [], revision: 0 };
}

function resolverReturning(answer: string | null | (() => never), id = "test"): AssetResolver & { calls: string[] } {
  const calls: string[] = [];
  return {
    id,
    calls,
    async resolve(asset) {
      calls.push(asset.id);
      if (typeof answer === "function") answer();
      return answer as string | null;
    },
  };
}

async function settle(): Promise<void> {
  for (let i = 0; i < 5; i++) await Promise.resolve();
}

afterEach(() => {
  assetUrlCache.clear();
  snapshotCache.clear();
});

describe("sanitizer asset substitution", () => {
  it("swaps a resolved asset: reference into URL attributes and CSS url()", () => {
    const urls = new Map([["hero", PNG]]);
    const doc = sanitizeArtboardHtml(
      `<img src="asset:hero"><div style="background:url(asset:hero)"></div><style>p{background:url('ASSET:hero')}</style>`,
      urls,
    );
    expect(doc.querySelector("img")?.getAttribute("src")).toBe(PNG);
    expect(doc.querySelector("div")?.getAttribute("style")).toBe(`background:url("${PNG}")`);
    expect(doc.querySelector("style")?.textContent).toBe(`p{background:url("${PNG}")}`);
  });

  it("renders an unresolved reference blank", () => {
    const doc = sanitizeArtboardHtml(`<img src="asset:ghost"><div style="background:url(asset:ghost)"></div>`);
    expect(doc.querySelector("img")?.hasAttribute("src")).toBe(false);
    expect(doc.querySelector("div")?.getAttribute("style")).toBe("background:none");
  });

  it("refuses a resolved value that could break out of a CSS string or an attribute", () => {
    const breakout = 'data:image/png;base64,AA");background:url(https://example.invalid/x';
    const urls = new Map([["hero", breakout]]);
    const doc = sanitizeArtboardHtml(`<img src="asset:hero"><div style="background:url(asset:hero)"></div>`, urls);
    expect(doc.querySelector("img")?.hasAttribute("src")).toBe(false);
    expect(doc.querySelector("div")?.getAttribute("style")).toBe("background:none");
    expect(buildSrcdoc('<p style="background:url(asset:hero)">x</p>', urls)).not.toContain("example.invalid");
  });

  it("still applies the URL allowlist to a resolved value", () => {
    const urls = new Map([["hero", "javascript:alert(1)"], ["remote", "https://example.invalid/x.png"]]);
    const doc = sanitizeArtboardHtml(`<img src="asset:hero"><img src="asset:remote"><a href="asset:hero">x</a>`, urls);
    for (const element of doc.querySelectorAll("img, a")) {
      expect(element.hasAttribute("src") || element.hasAttribute("href")).toBe(false);
    }
  });
});

describe("AssetUrlCache", () => {
  it("resolves a data: asset without a resolver", () => {
    const cache = new AssetUrlCache();
    const asset = { ...mishAsset(), uri: PNG };
    const resolved = cache.lookup([asset]);
    expect(resolved.urls.get("hero")).toBe(PNG);
    expect(resolved.key).not.toBe("");
    expect(cache.lookup([{ ...asset, uri: OTHER_PNG }]).key).not.toBe(resolved.key);
  });

  it("asks resolvers in order, skips a failing one and changes the key when the answer arrives", async () => {
    const cache = new AssetUrlCache();
    const failing = resolverReturning(() => {
      throw new Error("offline");
    }, "failing");
    const passing = resolverReturning(null, "passing");
    const answering = resolverReturning(PNG, "answering");
    for (const resolver of [failing, passing, answering]) cache.register(resolver);
    const before = cache.lookup([mishAsset()]);
    expect(before.urls.size).toBe(0);
    cache.request([mishAsset()]);
    cache.request([mishAsset()]);
    await settle();
    const after = cache.lookup([mishAsset()]);
    expect(after.urls.get("hero")).toBe(PNG);
    expect(after.key).not.toBe(before.key);
    expect([failing.calls, passing.calls, answering.calls]).toEqual([["hero"], ["hero"], ["hero"]]);
  });

  it("refuses an answer that is not an allowed data: URL", async () => {
    for (const answer of ["https://example.invalid/hero.png", 'data:image/png;base64,AA"onerror="x', "data:text/html,<script>", "blob:x"]) {
      const cache = new AssetUrlCache();
      cache.register(resolverReturning(answer));
      cache.request([mishAsset()]);
      await settle();
      expect(cache.lookup([mishAsset()]).urls.size, answer).toBe(0);
      expect(isResolvedDataUrl(answer)).toBe(false);
    }
  });

  it("asks a resolver registered after an asset went unresolved", async () => {
    const cache = new AssetUrlCache();
    cache.request([mishAsset()]);
    await settle();
    expect(cache.lookup([mishAsset()]).urls.size).toBe(0);
    cache.register(resolverReturning(PNG));
    cache.request([mishAsset()]);
    await settle();
    expect(cache.lookup([mishAsset()]).urls.get("hero")).toBe(PNG);
  });

  it("asks again when the asset's revision changes", async () => {
    const cache = new AssetUrlCache();
    const resolver = resolverReturning(PNG);
    cache.register(resolver);
    cache.request([{ ...mishAsset(), revision: 1 }]);
    await settle();
    cache.request([{ ...mishAsset(), revision: 1 }]);
    cache.request([{ ...mishAsset(), revision: 2 }]);
    await settle();
    expect(resolver.calls).toEqual(["hero", "hero"]);
    expect(cache.lookup([{ ...mishAsset(), revision: 2 }]).urls.get("hero")).toBe(PNG);
  });

  it("refuses two resolvers with one id", () => {
    const cache = new AssetUrlCache();
    cache.register(resolverReturning(PNG));
    expect(() => cache.register(resolverReturning(PNG))).toThrow(/already registered/);
  });
});

describe("snapshot and preview with asset references", () => {
  it("keys the snapshot by resolution state", () => {
    const board = artboard('<img src="asset:hero">');
    expect(snapshotKey(board)).toBe("ab-1@0");
    const resolved = new AssetUrlCache().lookup([{ ...mishAsset(), uri: PNG }]);
    expect(snapshotKey(board, resolved)).toMatch(/^ab-1@0#hero=d\d+$/);
    expect(snapshotCache.get(board, NO_ASSETS)).not.toContain(encodeURIComponent(PNG));
    expect(snapshotCache.get(board, resolved)).toContain(encodeURIComponent(PNG));
  });

  it("puts the resolved URL in the srcdoc and keeps the stored HTML", () => {
    const html = '<img src="asset:hero">';
    expect(buildSrcdoc(html, new Map([["hero", PNG]]))).toContain(`src="${PNG}"`);
    expect(buildSrcdoc(html)).not.toContain("asset:hero");
    expect(html).toBe('<img src="asset:hero">');
  });

  it("redraws a snapshot and a preview once a registered resolver answers", async () => {
    const unregister = registerAssetResolver(resolverReturning(PNG, "mish-test"));
    try {
      const board = artboard('<img src="asset:hero" alt="hero">');
      render(
        <>
          <ArtboardSnapshot artboard={board} assets={[mishAsset()]} />
          <ArtboardPreview artboard={board} assets={[mishAsset()]} />
        </>,
      );
      await waitFor(() => expect(screen.getByTestId("artboard-snapshot").getAttribute("src")).toContain(encodeURIComponent(PNG)));
      await waitFor(() => expect(screen.getByTestId("artboard-preview").getAttribute("srcdoc")).toContain(PNG));
      expect(board.content.html).toBe('<img src="asset:hero" alt="hero">');
    } finally {
      unregister();
    }
  });
});
