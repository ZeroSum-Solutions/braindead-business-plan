import { describe, expect, it } from "vitest";
import { parseProject, ProjectParseError } from "../src/core/parse";
import { updateArtboard } from "../src/core/project";
import { projectKey, StoreError, type ProjectStore } from "../src/core/store";
import { createLocalProjectStore } from "../src/core/store.local";
import { createMemoryProjectStore, MemoryStorage } from "../src/core/store.memory";
import { PROJECT_SCHEMA, type Project } from "../src/core/types";
import { fixtureProject } from "./helpers";

/** Each adapter, with a way to open a second store over the same storage (a reload). */
const adapters: { name: string; open: () => { first: ProjectStore; reopen: () => ProjectStore } }[] = [
  {
    name: "memory",
    open: () => {
      const storage = new MemoryStorage();
      return { first: createMemoryProjectStore(storage), reopen: () => createMemoryProjectStore(storage) };
    },
  },
  {
    name: "localStorage",
    open: () => ({ first: createLocalProjectStore(), reopen: () => createLocalProjectStore() }),
  },
];

describe.each(adapters)("ProjectStore ($name adapter)", ({ open }) => {
  it("loads a deep-equal project in a new store instance", async () => {
    const project = fixtureProject();
    const { first, reopen } = open();
    await first.save(project);

    const loaded = await reopen().load(project.id);

    expect(loaded).toStrictEqual(project);
  });

  it("keeps the three artboards' ids, sizes, positions and HTML intact", async () => {
    const project = fixtureProject();
    const { first, reopen } = open();
    await first.save(project);

    const loaded = (await reopen().load(project.id)) as Project;

    expect(loaded.artboards.map(({ id, kind, width, height }) => ({ id, kind, width, height }))).toEqual([
      { id: "ab-web", kind: "web", width: 1440, height: 900 },
      { id: "ab-ad", kind: "ad", width: 1080, height: 1080 },
      { id: "ab-social", kind: "social", width: 1080, height: 1920 },
    ]);
    expect(loaded.board.positions).toEqual({
      "ab-web": { x: 0, y: 0, w: 1440, h: 900, z: 0 },
      "ab-ad": { x: 1560, y: 0, w: 1080, h: 1080, z: 1 },
      "ab-social": { x: 2760, y: 0, w: 1080, h: 1920, z: 2 },
    });
    loaded.artboards.forEach((artboard, index) => {
      expect(artboard.content.html).toBe(project.artboards[index]?.content.html);
    });
  });

  it("saves moved positions and edited content", async () => {
    const { first, reopen } = open();
    const edited = updateArtboard(
      { ...fixtureProject(), board: { positions: { ...fixtureProject().board.positions, "ab-ad": { x: -320.5, y: 740, w: 540, h: 540, z: 3 } } } },
      "ab-ad",
      (artboard) => ({ ...artboard, content: { html: "<p>Edited demo copy</p>" } }),
    );
    await first.save(edited);

    const loaded = (await reopen().load(edited.id)) as Project;

    expect(loaded.board.positions["ab-ad"]).toEqual({ x: -320.5, y: 740, w: 540, h: 540, z: 3 });
    expect(loaded.artboards[1]).toMatchObject({ revision: 2, content: { html: "<p>Edited demo copy</p>" } });
  });

  it("lists saved projects, newest first", async () => {
    const { first } = open();
    const older = { ...fixtureProject(), id: "older", name: "Older", updatedAt: "2026-11-01T00:00:00.000Z" };
    await first.save(older);
    await first.save(fixtureProject());

    expect(await first.list()).toEqual([
      { id: "demo-three-artboards", name: "Demo: three artboards", updatedAt: "2026-11-28T00:00:00.000Z" },
      { id: "older", name: "Older", updatedAt: "2026-11-01T00:00:00.000Z" },
    ]);
  });

  it("returns null for a project it does not hold", async () => {
    expect(await open().first.load("missing-project")).toBeNull();
  });

  it("refuses to save a project with the wrong schema and writes nothing", async () => {
    const { first } = open();
    const wrong = { ...fixtureProject(), schema: "zs.canvas.project/2" } as unknown as Project;

    await expect(first.save(wrong)).rejects.toBeInstanceOf(StoreError);
    expect(await first.list()).toEqual([]);
  });
});

describe.each([
  { name: "memory", make: () => new MemoryStorage(), store: (storage: MemoryStorage | Storage) => createMemoryProjectStore(storage as MemoryStorage) },
  { name: "localStorage", make: () => window.localStorage, store: (storage: MemoryStorage | Storage) => createLocalProjectStore(storage) },
])("saving over an existing entry ($name adapter)", ({ make, store }) => {
  const project = fixtureProject();
  const key = projectKey(project.id);
  it.each([
    ["corrupt JSON", "{"],
    ["another schema", JSON.stringify({ ...project, schema: "zs.canvas.project/2" })],
    ["another project's id", JSON.stringify({ ...project, id: "someone-else" })],
  ])("refuses to save over a corrupt or foreign entry and keeps its bytes (%s)", async (_case, bytes) => {
    const storage = make();
    storage.setItem(key, bytes);
    await expect(store(storage).save(project)).rejects.toBeInstanceOf(StoreError);
    expect(storage.getItem(key)).toBe(bytes);
  });

  it("still overwrites a valid entry of the same project", async () => {
    const storage = make();
    const target = store(storage);
    await target.save(project);
    const renamed = { ...project, name: "Renamed" };
    await target.save(renamed);
    expect(await target.load(project.id)).toEqual(renamed);
  });
});

describe("stored data with the wrong schema", () => {
  it("is rejected on load and on list", async () => {
    const storage = new MemoryStorage();
    const project = fixtureProject();
    storage.setItem(projectKey(project.id), JSON.stringify({ ...project, schema: "zs.canvas.project/0" }));
    const store = createMemoryProjectStore(storage);

    await expect(store.load(project.id)).rejects.toThrow(/schema/);
    await expect(store.list()).rejects.toBeInstanceOf(StoreError);
  });

  it("is rejected when the JSON is corrupt", async () => {
    const storage = new MemoryStorage();
    storage.setItem(projectKey("demo-three-artboards"), "{not json");

    await expect(createMemoryProjectStore(storage).load("demo-three-artboards")).rejects.toBeInstanceOf(StoreError);
  });

  it("is rejected by parseProject at the boundary", () => {
    expect(() => parseProject({ ...fixtureProject(), schema: "zs.canvas.project/2" })).toThrow(ProjectParseError);
    expect(() => parseProject(null)).toThrow(ProjectParseError);
    expect(PROJECT_SCHEMA).toBe("zs.canvas.project/1");
  });
});

describe("derived data", () => {
  it("never saves snapshots with the project", async () => {
    const storage = new MemoryStorage();
    await createMemoryProjectStore(storage).save(fixtureProject());
    const text = storage.getItem(projectKey("demo-three-artboards")) ?? "";

    expect(text).not.toContain("data:image/svg+xml");
    expect(text).not.toContain("snapshot");
  });
});
