import { describe, expect, it } from "vitest";
import { assetRef, assetRefsInHtml, parseAssetRef } from "../src/core/assetRef";
import { ASSET_URI_SCHEMES, META_KEY_PATTERN, parseProject, ProjectParseError } from "../src/core/parse";
import { createLocalProjectStore } from "../src/core/store.local";
import { createMemoryProjectStore, MemoryStorage } from "../src/core/store.memory";
import type { Asset, Job, Project, Version } from "../src/core/types";
import { fixtureProject } from "./helpers";

/**
 * Saves through both store adapters (memory and localStorage), each time loading in a fresh store
 * as a reload does, and returns the localStorage copy after checking both copies match.
 */
async function reload(project: Project): Promise<Project | null> {
  const storage = new MemoryStorage();
  await createMemoryProjectStore(storage).save(project);
  const fromMemory = await createMemoryProjectStore(storage).load(project.id);
  await createLocalProjectStore().save(project);
  const fromLocal = await createLocalProjectStore().load(project.id);
  expect(fromMemory).toStrictEqual(fromLocal);
  return fromLocal;
}

function expectRejected(input: unknown, path: RegExp) {
  let error: unknown;
  try {
    parseProject(input);
  } catch (caught) {
    error = caught;
  }
  expect(error).toBeInstanceOf(ProjectParseError);
  expect((error as Error).message).toMatch(path);
}

const RIGHTS = { inputs: [], source: "Savee board, link only", licence: "no rights granted: reference only" };

function asset(extra: Partial<Asset> = {}): Asset {
  return { id: "ref-1", kind: "reference", uri: "https://savee.com/i/abc/", rights: RIGHTS, ...extra };
}

function job(extra: Partial<Job> = {}): Job {
  return { id: "j1", provider: "higgsfield", status: "done", createdAt: "2026-11-28T00:00:00.000Z", ...extra };
}

function version(extra: Partial<Version> = {}): Version {
  return { id: "v1", targetId: "ab-ad", revision: 1, createdAt: "2026-11-28T00:00:00.000Z", ...extra };
}

function withProject(change: (project: Project) => Project): Project {
  return change(fixtureProject());
}

describe("C1 meta", () => {
  it("keeps namespaced meta on Project, Artboard, Asset, Job and Version through a reload", async () => {
    const project = withProject((p) => ({
      ...p,
      meta: { "refs:panelOpen": true },
      artboards: p.artboards.map((a, i) => (i === 0 ? { ...a, meta: { "presets:source": { name: "web", n: [1, null] } } } : a)),
      assets: [asset({ meta: { "refs:pinnedAt": "2026-11-28" } })],
      jobs: [job({ meta: { "flow:attempt": 2 } })],
      versions: [version({ meta: { "export:format": "png" } })],
    }));
    const parsed = parseProject(project);
    expect(parsed).toStrictEqual(project);
    expect(await reload(parsed)).toStrictEqual(project);
  });

  it("rejects a meta key without a namespace, an upper-case namespace and __proto__", () => {
    expect(META_KEY_PATTERN.test("refs:pinnedAt")).toBe(true);
    expectRejected(withProject((p) => ({ ...p, meta: { pinnedAt: 1 } })), /project\.meta\.pinnedAt/);
    expectRejected(withProject((p) => ({ ...p, meta: { "Refs:x": 1 } })), /project\.meta\.Refs:x/);
    expectRejected(JSON.parse(JSON.stringify(fixtureProject()).replace(/^\{/, '{"meta":{"__proto__":{"x":1}},')), /__proto__/);
  });
});

describe("C2 reference assets and the asset URI allowlist", () => {
  it("keeps provider, externalId and previewUrl, with empty rights inputs, through a reload", async () => {
    const project = withProject((p) => ({
      ...p,
      assets: [asset({ provider: "savee", externalId: "123", previewUrl: "https://dm.savee-cdn.com/x.avif" })],
    }));
    const parsed = parseProject(project);
    expect(parsed.assets[0]?.rights.inputs).toEqual([]);
    expect(await reload(parsed)).toStrictEqual(project);
  });

  it("accepts each allowed scheme", () => {
    expect(ASSET_URI_SCHEMES).toEqual(["https:", "data:", "mish:"]);
    for (const uri of [
      "https://example.com/a.png",
      "HTTPS://EXAMPLE.COM/",
      "data:image/png;base64,AA==",
      "mish:proj-1/hero.png",
      "mish:proj-1/renders/2026-11/hero_final.v2.mp4",
      "mish:_scratch/café-plakat.png",
      "mish:.hidden-project/x.png",
    ]) {
      expect(parseProject(withProject((p) => ({ ...p, assets: [asset({ uri })] }))).assets[0]?.uri).toBe(uri);
    }
  });

  it("rejects other schemes, bare paths and malformed bodies", () => {
    for (const uri of [
      "http://127.0.0.1:7456/api/projects/p/raw/a.png",
      "javascript:alert(1)",
      "file:///etc/passwd",
      "hero.png",
      "/raw/hero.png",
      "data:image/png",
      "blob:https://app/1234",
      "asset:hero",
      "mish:",
      "mish:proj-1",
      "mish:proj-1/",
      "https://",
      " https://example.com/",
    ]) {
      expectRejected(withProject((p) => ({ ...p, assets: [asset({ uri })] })), /project\.assets\[0\]\.uri/);
    }
  });

  it("refuses a mish: path that could leave the Mish project", () => {
    for (const uri of [
      "mish:proj-1/../secrets.png",
      "mish:proj-1/renders/../../x.png",
      "mish:proj-1/./x.png",
      "mish:proj-1//x.png",
      "mish:/proj-1/x.png",
      "mish:proj-1/renders\\x.png",
      "mish:proj-1/%2e%2e/x.png",
      "mish:proj-1/x.png?y=1",
      "mish:../x.png",
      "mish:./x.png",
      "mish:proj 1/x.png",
      "mish:proj-1/x\npng",
      "mish:proj-1/hero final.mp4",
    ]) {
      expectRejected(withProject((p) => ({ ...p, assets: [asset({ uri })] })), /project\.assets\[0\]\.uri/);
    }
  });

  it("allows only an https: previewUrl", () => {
    for (const previewUrl of ["http://example.com/p.png", "data:image/png;base64,AA==", "not a url"]) {
      expectRejected(withProject((p) => ({ ...p, assets: [asset({ previewUrl })] })), /previewUrl/);
    }
  });

  it("still requires a source and a licence", () => {
    expectRejected(withProject((p) => ({ ...p, assets: [asset({ rights: { ...RIGHTS, licence: " " } })] })), /licence/);
  });
});

describe("C3 jobs and flow", () => {
  it("keeps a cancelled job with runtimeId and model, inputRevisions and the viewport through a reload", async () => {
    const project = withProject((p) => ({
      ...p,
      jobs: [job({ status: "cancelled", externalId: "hf-1", runtimeId: "mish-task-1", model: "nano-banana-2" })],
      flow: {
        nodes: [
          { id: "brief", type: "brief", position: { x: 0, y: 0 }, data: {}, revision: 3 },
          { id: "constructor", type: "image", position: { x: 1, y: 0 }, data: {}, revision: 0, inputRevisions: { brief: 2 } },
        ],
        edges: [{ id: "e1", source: "brief", target: "constructor" }],
        viewport: { x: -10.5, y: 4, zoom: 0.75 },
      },
    }));
    const parsed = parseProject(project);
    expect(parsed).toStrictEqual(project);
    expect(await reload(parsed)).toStrictEqual(project);
  });

  it("rejects inputRevisions that name no node or hold a bad revision, and a zero zoom", () => {
    const node = (inputRevisions: unknown) => ({ id: "n1", type: "image", position: { x: 0, y: 0 }, data: {}, inputRevisions });
    expectRejected(withProject((p) => ({ ...p, flow: { nodes: [node({ ghost: 1 })], edges: [] } as never })), /inputRevisions\.ghost: names no flow node/);
    expectRejected(withProject((p) => ({ ...p, flow: { nodes: [node({ n1: -1 })], edges: [] } as never })), /inputRevisions\.n1/);
    expectRejected(withProject((p) => ({ ...p, flow: { nodes: [node({ "../x": 1 })], edges: [] } as never })), /inputRevisions key/);
    expectRejected(withProject((p) => ({ ...p, flow: { nodes: [], edges: [], viewport: { x: 0, y: 0, zoom: 0 } } })), /viewport\.zoom/);
  });
});

describe("C4 presets, brand kit references, exports and approvals", () => {
  it("keeps presetId, brandKitRef, export fields and an approved version with content through a reload", async () => {
    const project = withProject((p) => ({
      ...p,
      brandKitRef: { source: "zs-business", id: "kit-demo", version: "3" },
      artboards: p.artboards.map((a) => ({ ...a, presetId: "instagram-square" })),
      assets: [asset({ id: "export-1", kind: "image", uri: "data:image/png;base64,AA==", targetId: "ab-ad", revision: 2 })],
      versions: [
        version({
          revision: 2,
          content: { html: "<p>Approved</p>", width: 1080, height: 1080 },
          approvedAt: "2026-11-28T12:00:00.000Z",
          approvedBy: "Devin",
        }),
      ],
    }));
    const parsed = parseProject(project);
    expect(parsed).toStrictEqual(project);
    expect(await reload(parsed)).toStrictEqual(project);
  });

  it("keeps an approved version's content when the artboard changes later", () => {
    const content = { html: "<p>Approved</p>", width: 1080, height: 1080 };
    const project = withProject((p) => ({
      ...p,
      versions: [version({ revision: 1, content, approvedAt: "2026-11-28T12:00:00.000Z", approvedBy: "Devin" })],
    }));
    const edited = parseProject({
      ...project,
      artboards: project.artboards.map((a) => (a.id === "ab-ad" ? { ...a, content: { html: "<p>Edited</p>" }, revision: a.revision + 1 } : a)),
    });
    expect(edited.versions[0]?.content).toEqual(content);
  });

  it("rejects half an approval, a bad version size and an empty brand kit id", () => {
    expectRejected(withProject((p) => ({ ...p, versions: [version({ approvedAt: "2026-11-28T12:00:00.000Z" })] })), /approvedBy/);
    expectRejected(withProject((p) => ({ ...p, versions: [version({ approvedBy: "Devin" })] })), /approvedAt/);
    expectRejected(withProject((p) => ({ ...p, versions: [version({ content: { html: "", width: 0, height: 10 } })] })), /content\.width/);
    expectRejected(withProject((p) => ({ ...p, brandKitRef: { source: "zs-business", id: "" } })), /brandKitRef\.id/);
    expectRejected(withProject((p) => ({ ...p, artboards: p.artboards.map((a) => ({ ...a, presetId: "bad id" })) })), /presetId/);
  });

  it("drops brand kit fields other than the reference", () => {
    const parsed = parseProject(
      withProject((p) => ({ ...p, brandKitRef: { source: "zs-business", id: "kit-demo", tokens: { primary: "#000" } } as never })),
    );
    expect(parsed.brandKitRef).toEqual({ source: "zs-business", id: "kit-demo" });
  });
});

describe("C5 asset references in artboard HTML", () => {
  it("builds and reads asset: references", () => {
    expect(assetRef("hero")).toBe("asset:hero");
    expect(() => assetRef("../x")).toThrow();
    expect(parseAssetRef(" asset:hero\n")).toBe("hero");
    expect(parseAssetRef("ASSET:hero")).toBe("hero");
    expect(parseAssetRef("asset:")).toBeNull();
    expect(parseAssetRef("https://x/asset:hero")).toBeNull();
  });

  it("finds each referenced asset once, in order of first use", () => {
    const html = `<img src="asset:hero"><div style="background:url('asset:bg.png')"></div><img src="asset:hero">
      <a href="myasset:no">x</a><img src="asset:${"a".repeat(129)}"><video poster="ASSET:poster"></video>`;
    expect(assetRefsInHtml(html)).toEqual(["hero", "bg.png", "poster"]);
  });

  it("leaves asset: references in stored HTML untouched through a reload", async () => {
    const project = withProject((p) => ({
      ...p,
      assets: [asset({ id: "hero", kind: "image", uri: "data:image/png;base64,AA==" })],
      artboards: p.artboards.map((a, i) => (i === 0 ? { ...a, content: { html: '<img src="asset:hero">' }, assetIds: ["hero"] } : a)),
    }));
    const loaded = await reload(parseProject(project));
    expect(loaded?.artboards[0]?.content.html).toBe('<img src="asset:hero">');
  });

  it("does not fail parseProject for a reference to an unknown asset", () => {
    const project = withProject((p) => ({ ...p, artboards: p.artboards.map((a) => ({ ...a, content: { html: '<img src="asset:ghost">' } })) }));
    expect(() => parseProject(project)).not.toThrow();
  });
});
