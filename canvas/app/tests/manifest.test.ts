import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";

interface Manifest {
  dependencies?: Record<string, string>;
  devDependencies?: Record<string, string>;
}

function readJson<T>(path: string): T {
  return JSON.parse(readFileSync(new URL(path, import.meta.url), "utf8")) as T;
}

describe("dependency manifest", () => {
  it("pins every dependency to an exact version that the lockfile holds", () => {
    const manifest = readJson<Manifest>("../package.json");
    const lock = readJson<{ packages: Record<string, Manifest> }>("../package-lock.json");
    const root = lock.packages[""] ?? {};

    for (const group of ["dependencies", "devDependencies"] as const) {
      const declared = manifest[group] ?? {};
      for (const [name, version] of Object.entries(declared)) {
        expect(version, `${group}.${name}`).toMatch(/^\d+\.\d+\.\d+$/);
      }
      expect(root[group] ?? {}).toEqual(declared);
    }
    expect(manifest.dependencies?.["@xyflow/react"]).toBeDefined();
  });
});
