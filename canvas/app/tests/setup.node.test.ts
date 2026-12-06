// @vitest-environment node
import { describe, expect, it } from "vitest";

describe("test setup in a node environment", () => {
  it("runs without window", () => {
    expect(typeof window).toBe("undefined");
  });
});
