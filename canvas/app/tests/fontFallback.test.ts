import { readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { describe, expect, it } from "vitest";
import { rewriteExcalidrawFontFallback } from "../build/excalidrawFontFallback";

// Vitest runs from canvas/app.
const dist = join(process.cwd(), "node_modules/@excalidraw/excalidraw/dist");

/** Excalidraw's own JS files (dev and prod builds) that name esm.sh. */
function filesWithEsmSh(): string[] {
  return ["dev", "prod"].flatMap((mode) =>
    readdirSync(join(dist, mode))
      .filter((name) => name.endsWith(".js"))
      .map((name) => join(dist, mode, name))
      .filter((path) => readFileSync(path, "utf8").includes("esm.sh")),
  );
}

describe("Excalidraw font fallback rewrite", () => {
  it("leaves no esm.sh URL in the installed Excalidraw build", () => {
    const files = filesWithEsmSh();
    expect(files.length).toBeGreaterThan(0);
    for (const file of files) {
      const out = rewriteExcalidrawFontFallback(readFileSync(file, "utf8"), file, "excalidraw-assets");
      if (out === null) throw new Error(`${file} was not rewritten`);
      expect(out.includes("esm.sh")).toBe(false);
      expect(/"ASSETS_FALLBACK_URL",\s*new URL\("excalidraw-assets\/", document\.baseURI\)\.href\)/.test(out)).toBe(true);
    }
  });

  it("fails loudly when the pattern changes", () => {
    expect(() => rewriteExcalidrawFontFallback('const u = "https://esm.sh/other";', "/x/node_modules/@excalidraw/excalidraw/dist/prod/a.js", "excalidraw-assets")).toThrow(
      /font fallback/,
    );
  });

  it("ignores other modules", () => {
    expect(rewriteExcalidrawFontFallback('const u = "https://esm.sh/x";', "/x/node_modules/other/index.js", "excalidraw-assets")).toBeNull();
  });
});
