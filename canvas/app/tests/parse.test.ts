import { describe, expect, it } from "vitest";
import { MAX_ARTBOARD_SIDE, parseProject, ProjectParseError } from "../src/core/parse";
import { updateArtboard } from "../src/core/project";
import type { Project } from "../src/core/types";
import { fixtureProject } from "./helpers";

function withChange(change: (project: Record<string, unknown> & Project) => unknown): unknown {
  return change(structuredClone(fixtureProject()) as Record<string, unknown> & Project);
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

describe("parseProject", () => {
  it("accepts the fixture and returns a copy", () => {
    const project = fixtureProject();
    const parsed = parseProject(project);
    expect(parsed).toStrictEqual(project);
    expect(parsed).not.toBe(project);
    expect(parsed.artboards).not.toBe(project.artboards);
  });

  it("strips unknown keys", () => {
    const parsed = parseProject(withChange((p) => ({ ...p, extra: 1, artboards: p.artboards.map((a) => ({ ...a, extra: 2 })) })));
    expect(parsed).not.toHaveProperty("extra");
    expect(parsed.artboards[0]).not.toHaveProperty("extra");
  });

  it("rejects a non-object, a wrong schema and a bad id", () => {
    expectRejected("project", /project/);
    expectRejected(withChange((p) => ({ ...p, schema: "zs.canvas.project/2" })), /schema/);
    expectRejected(withChange((p) => ({ ...p, id: "../escape" })), /id/);
  });

  it("rejects bad artboard sizes and revisions", () => {
    expectRejected(withChange((p) => updateArtboard(p, "ab-web", (a) => ({ ...a, width: 0 }))), /width/);
    expectRejected(withChange((p) => updateArtboard(p, "ab-web", (a) => ({ ...a, height: 900.5 }))), /height/);
    expectRejected(withChange((p) => updateArtboard(p, "ab-web", (a) => ({ ...a, width: MAX_ARTBOARD_SIDE + 1 }))), /width/);
    expectRejected(
      withChange((p) => ({ ...p, artboards: p.artboards.map((a) => ({ ...a, revision: -1 })) })),
      /revision/,
    );
  });

  it("rejects duplicate artboard ids", () => {
    expectRejected(withChange((p) => ({ ...p, artboards: [...p.artboards, p.artboards[0]] })), /duplicate|unique/i);
  });

  it("rejects positions for unknown artboards and non-finite or empty frames", () => {
    expectRejected(
      withChange((p) => ({ ...p, board: { positions: { ...p.board.positions, ghost: { x: 0, y: 0, w: 1, h: 1, z: 0 } } } })),
      /ghost/,
    );
    expectRejected(
      withChange((p) => ({ ...p, board: { positions: { ...p.board.positions, "ab-web": { x: Number.NaN, y: 0, w: 1, h: 1, z: 0 } } } })),
      /x/,
    );
    expectRejected(
      withChange((p) => ({ ...p, board: { positions: { ...p.board.positions, "ab-web": { x: 0, y: 0, w: 0, h: 1, z: 0 } } } })),
      /\bw\b/,
    );
  });

  it("checks references between flow, assets and jobs", () => {
    expectRejected(
      withChange((p) => ({ ...p, flow: { nodes: [], edges: [{ id: "e1", source: "n1", target: "n2" }] } })),
      /source|n1/,
    );
    expectRejected(
      withChange((p) => ({
        ...p,
        flow: { nodes: [{ id: "n1", type: "copy", position: { x: 0, y: 0 }, data: {}, artboardId: "ghost" }], edges: [] },
      })),
      /artboardId|ghost/,
    );
    expectRejected(
      withChange((p) => updateArtboard(p, "ab-web", (a) => ({ ...a, assetIds: ["missing-asset"] }))),
      /missing-asset|asset/,
    );
    expectRejected(
      withChange((p) => ({
        ...p,
        assets: [{ id: "a1", kind: "image", uri: "data:image/png;base64,AA==", rights: { inputs: [], source: "demo", licence: "demo" }, jobId: "j9" }],
      })),
      /j9|job/,
    );
  });

  it("requires a rights line on every asset", () => {
    expectRejected(
      withChange((p) => ({ ...p, assets: [{ id: "a1", kind: "image", uri: "data:,", rights: { inputs: [], source: "", licence: "demo" } }] })),
      /source/,
    );
  });

  it("accepts flow data, assets, jobs and versions that fit the contract", () => {
    const project = parseProject(
      withChange((p) => ({
        ...p,
        flow: {
          nodes: [
            { id: "brief", type: "brief", position: { x: 0, y: 0 }, data: { text: "Demo brief", tags: ["a"], nested: { n: 1, ok: true, none: null } } },
            { id: "render", type: "html", position: { x: 300, y: 0 }, data: {}, artboardId: "ab-web", revision: 2, stale: true },
          ],
          edges: [{ id: "e1", source: "brief", target: "render" }],
        },
        jobs: [{ id: "j1", provider: "demo", status: "done", createdAt: "2026-11-28T00:00:00.000Z", credits: 0 }],
        assets: [
          { id: "a1", kind: "image", uri: "data:image/png;base64,AA==", rights: { inputs: ["brief"], source: "demo job", licence: "demo" }, jobId: "j1" },
        ],
        versions: [{ id: "v1", targetId: "ab-web", revision: 1, createdAt: "2026-11-28T00:00:00.000Z" }],
      })),
    );
    expect(project.flow.nodes).toHaveLength(2);
    expect(project.assets[0]?.jobId).toBe("j1");
  });

  it("rejects prototype keys inside open data", () => {
    expectRejected(
      JSON.parse(
        JSON.stringify(
          withChange((p) => ({ ...p, flow: { nodes: [{ id: "n1", type: "copy", position: { x: 0, y: 0 }, data: {} }], edges: [] } })),
        ).replace('"data":{}', '"data":{"__proto__":{"polluted":true}}'),
      ),
      /__proto__/,
    );
    expect(({} as Record<string, unknown>).polluted).toBeUndefined();
  });
});

describe("updateArtboard", () => {
  it("bumps the revision and leaves other artboards alone", () => {
    const project = fixtureProject();
    const next = updateArtboard(project, "ab-ad", (artboard) => ({ ...artboard, name: "Renamed ad" }));
    expect(next.artboards[1]).toMatchObject({ name: "Renamed ad", revision: 2 });
    expect(next.artboards[0]).toBe(project.artboards[0]);
    expect(project.artboards[1]?.revision).toBe(1);
  });
});
