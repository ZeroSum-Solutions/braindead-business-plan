import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import "../src/board/register";
import { App } from "../src/app/App";
import { projectKey } from "../src/core/store";
import { createLocalProjectStore } from "../src/core/store.local";
import { createMemoryProjectStore, MemoryStorage } from "../src/core/store.memory";
import { fixtureProject } from "./helpers";

function snapshotOf(storage: MemoryStorage): Record<string, string | null> {
  const out: Record<string, string | null> = {};
  for (let i = 0; i < storage.length; i++) {
    const key = storage.key(i);
    if (key !== null) out[key] = storage.getItem(key);
  }
  return out;
}

describe("app start-up", () => {
  it("seeds an empty store with the three-artboard sample in dev", async () => {
    const storage = new MemoryStorage();
    render(<App store={createMemoryProjectStore(storage)} seedOnEmpty />);

    await screen.findByTestId("board");
    expect(screen.getAllByTestId("artboard-snapshot")).toHaveLength(3);
    expect(JSON.parse(storage.getItem(projectKey("demo-three-artboards")) ?? "null")).toStrictEqual(fixtureProject());
  });

  it("shows the empty state without seeding, and loads the sample on request", async () => {
    const storage = new MemoryStorage();
    render(<App store={createMemoryProjectStore(storage)} />);

    const button = await screen.findByRole("button", { name: "Load sample project" });
    expect(storage.length).toBe(0);

    fireEvent.click(button);
    await screen.findByTestId("board");
    expect(storage.getItem(projectKey("demo-three-artboards"))).not.toBeNull();
  });

  it("opens the newest saved project instead of the sample", async () => {
    const store = createLocalProjectStore();
    const mine = { ...fixtureProject(), id: "my-board", name: "My board", updatedAt: "2026-11-29T00:00:00.000Z" };
    await store.save({ ...fixtureProject(), updatedAt: "2026-11-01T00:00:00.000Z" });
    await store.save(mine);

    render(<App store={store} seedOnEmpty />);
    await screen.findByTestId("board");
    expect(screen.getByText("My board")).toBeInTheDocument();
  });

  it("shows the error state for a corrupt store and writes nothing", async () => {
    const storage = new MemoryStorage();
    storage.setItem(projectKey("demo-three-artboards"), '{"schema":"zs.canvas.project/1","id":"demo-three-artboards"');
    const before = snapshotOf(storage);

    render(<App store={createMemoryProjectStore(storage)} seedOnEmpty />);

    expect(await screen.findByText(/could not be/)).toBeInTheDocument();
    expect(screen.getByTestId("error-detail")).toHaveTextContent("zs.canvas/project/demo-three-artboards");
    expect(screen.queryByTestId("board")).toBeNull();
    expect(snapshotOf(storage)).toEqual(before);
  });
});
