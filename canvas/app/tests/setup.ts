import "@testing-library/jest-dom/vitest";
import { cleanup } from "@testing-library/react";
import { afterEach, vi } from "vitest";
import { mockExcalidraw } from "./mocks/excalidraw";

// jsdom has no canvas: every test uses the Excalidraw test double.
vi.mock("@excalidraw/excalidraw", () => import("./mocks/excalidraw"));

afterEach(() => {
  cleanup();
  mockExcalidraw.reset();
  // A file with `@vitest-environment node` has no window.
  if (typeof window !== "undefined") window.localStorage.clear();
});
