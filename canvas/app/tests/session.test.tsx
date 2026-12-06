import { act, renderHook } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { SAVE_DELAY_MS, useProjectSession } from "../src/app/session";
import { projectKey, type ProjectStore } from "../src/core/store";
import { createMemoryProjectStore, MemoryStorage } from "../src/core/store.memory";
import type { Project } from "../src/core/types";
import { fixtureProject } from "./helpers";

function stored(storage: MemoryStorage): Project | null {
  const text = storage.getItem(projectKey("demo-three-artboards"));
  return text === null ? null : (JSON.parse(text) as Project);
}

function moveAd(y: number) {
  return (project: Project): Project => ({
    ...project,
    board: { positions: { ...project.board.positions, "ab-ad": { x: 1560, y, w: 1080, h: 1080, z: 1 } } },
  });
}

describe("project session", () => {
  beforeEach(() => {
    vi.useFakeTimers();
  });
  afterEach(() => {
    vi.useRealTimers();
  });

  it("saves once after a quiet period, with the latest change", async () => {
    const storage = new MemoryStorage();
    const store = createMemoryProjectStore(storage);
    const save = vi.spyOn(store, "save");
    const { result } = renderHook(() => useProjectSession(store, fixtureProject()));

    act(() => result.current.updateProject(moveAd(100)));
    act(() => result.current.updateProject(moveAd(200)));
    expect(result.current.saveState).toBe("pending");
    expect(save).not.toHaveBeenCalled();

    await act(async () => {
      await vi.advanceTimersByTimeAsync(SAVE_DELAY_MS);
    });
    expect(save).toHaveBeenCalledTimes(1);
    expect(stored(storage)?.board.positions["ab-ad"]?.y).toBe(200);
    expect(result.current.saveState).toBe("saved");
    expect(result.current.project.updatedAt).not.toBe(fixtureProject().updatedAt);
  });

  it("saves at once when the page hides", async () => {
    const storage = new MemoryStorage();
    const { result } = renderHook(() => useProjectSession(createMemoryProjectStore(storage), fixtureProject()));

    act(() => result.current.updateProject(moveAd(321)));
    act(() => {
      window.dispatchEvent(new Event("pagehide"));
    });
    // The key-value adapter writes synchronously, before any timer or microtask runs.
    expect(stored(storage)?.board.positions["ab-ad"]?.y).toBe(321);
  });

  it("saves pending changes on unmount", () => {
    const storage = new MemoryStorage();
    const { result, unmount } = renderHook(() => useProjectSession(createMemoryProjectStore(storage), fixtureProject()));

    act(() => result.current.updateProject(moveAd(55)));
    unmount();
    expect(stored(storage)?.board.positions["ab-ad"]?.y).toBe(55);
  });

  it("rejects an invalid change and keeps the project as it was", () => {
    const store = createMemoryProjectStore();
    const { result } = renderHook(() => useProjectSession(store, fixtureProject()));

    expect(() =>
      act(() => result.current.updateProject((project) => ({ ...project, artboards: [...project.artboards, project.artboards[0] as never] }))),
    ).toThrow();
    expect(result.current.project.artboards).toHaveLength(3);
    expect(result.current.saveState).toBe("saved");
  });

  it("reports a failed save and retries on the next flush", async () => {
    const storage = new MemoryStorage();
    const inner = createMemoryProjectStore(storage);
    let fail = true;
    const store: ProjectStore = {
      list: () => inner.list(),
      load: (id) => inner.load(id),
      save: (project) => (fail ? Promise.reject(new Error("browser storage is full")) : inner.save(project)),
    };
    const { result } = renderHook(() => useProjectSession(store, fixtureProject()));

    act(() => result.current.updateProject(moveAd(10)));
    await act(async () => {
      await vi.advanceTimersByTimeAsync(SAVE_DELAY_MS);
    });
    expect(result.current.saveState).toBe("error");
    expect(result.current.saveError).toMatch(/storage is full/);

    fail = false;
    await act(async () => {
      await result.current.flush();
    });
    expect(result.current.saveState).toBe("saved");
    expect(stored(storage)?.board.positions["ab-ad"]?.y).toBe(10);
  });
});
