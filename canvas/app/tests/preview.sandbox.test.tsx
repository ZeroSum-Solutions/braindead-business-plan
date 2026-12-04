import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { ArtboardPreview } from "../src/preview/ArtboardPreview";
import { buildSrcdoc, PREVIEW_CSP } from "../src/preview/srcdoc";
import { fixtureProject } from "./helpers";

function renderPreview() {
  const artboard = fixtureProject().artboards[2];
  if (artboard === undefined) throw new Error("fixture has no third artboard");
  render(<ArtboardPreview artboard={artboard} />);
  return { artboard, iframe: screen.getByTestId("artboard-preview") as HTMLIFrameElement };
}

describe("live preview iframe", () => {
  it("is sandboxed without allow-same-origin", () => {
    const { iframe } = renderPreview();

    expect(iframe.hasAttribute("sandbox")).toBe(true);
    const tokens = (iframe.getAttribute("sandbox") ?? "").split(/\s+/).filter(Boolean);
    expect(tokens).not.toContain("allow-same-origin");
    expect(tokens).not.toContain("allow-scripts");
    expect(tokens).toEqual([]);
  });

  it("uses srcdoc, not a URL", () => {
    const { iframe, artboard } = renderPreview();

    expect(iframe.hasAttribute("srcdoc")).toBe(true);
    expect(iframe.hasAttribute("src")).toBe(false);
    expect(iframe).toHaveAttribute("referrerpolicy", "no-referrer");
    expect(iframe).toHaveAttribute("width", String(artboard.width));
    expect(iframe).toHaveAttribute("height", String(artboard.height));
  });

  it("carries a restrictive CSP as the first element of <head>", () => {
    const { iframe } = renderPreview();
    const doc = new DOMParser().parseFromString(iframe.getAttribute("srcdoc") ?? "", "text/html");

    const first = doc.head.firstElementChild;
    expect(first?.tagName).toBe("META");
    expect(first?.getAttribute("http-equiv")).toBe("Content-Security-Policy");
    const csp = first?.getAttribute("content") ?? "";
    expect(csp).toBe(PREVIEW_CSP);
    expect(csp).toMatch(/(^|;\s*)default-src 'none'/);
    expect(csp).not.toMatch(/connect-src/);
    expect(csp).not.toMatch(/script-src/);
    expect(csp).not.toMatch(/https?:|\*/);
    expect(doc.querySelectorAll('meta[http-equiv="Content-Security-Policy"]')).toHaveLength(1);
  });

  it("keeps author CSP and base tags out, so they cannot loosen the policy", () => {
    const srcdoc = buildSrcdoc(
      '<head><meta http-equiv="Content-Security-Policy" content="default-src *"><base href="https://example.invalid/"></head><p>Demo</p>',
    );
    const doc = new DOMParser().parseFromString(srcdoc, "text/html");

    expect(doc.querySelectorAll('meta[http-equiv="Content-Security-Policy"]')).toHaveLength(1);
    expect(doc.head.firstElementChild?.getAttribute("content")).toBe(PREVIEW_CSP);
    expect(doc.querySelector("base")).toBeNull();
    expect(srcdoc).not.toContain("example.invalid");
  });

  it("strips scripts from the srcdoc", () => {
    const srcdoc = buildSrcdoc('<p>Demo</p><script>parent.localStorage.clear()</script><img src="x" onerror="alert(1)">');

    expect(srcdoc.toLowerCase()).not.toContain("<script");
    expect(srcdoc).not.toContain("onerror");
    expect(srcdoc).not.toContain('src="x"');
  });
});
