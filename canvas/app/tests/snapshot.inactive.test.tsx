import { render, screen, within } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { Board } from "../src/board/Board";
import { updateArtboard } from "../src/core/project";
import type { Project } from "../src/core/types";
import { buildSnapshotSvg, SnapshotCache, snapshotDataUrl } from "../src/preview/snapshot";
import { fixtureProject, snapshotSvg } from "./helpers";

function renderBoard(project: Project, focusedArtboardId: string | null) {
  return render(
    <Board project={project} focusedArtboardId={focusedArtboardId} onFocusChange={() => {}} onBoardChange={() => {}} />,
  );
}

function slot(artboardId: string): HTMLElement[] {
  return screen.getAllByTestId("artboard-slot").filter((element) => element.dataset.artboardId === artboardId);
}

describe("inactive artboards", () => {
  it("show a snapshot image and no iframe while artboard 2 is focused", () => {
    renderBoard(fixtureProject(), "ab-ad");

    for (const id of ["ab-web", "ab-social"]) {
      const [only, ...rest] = slot(id);
      expect(rest).toHaveLength(0);
      const box = within(only as HTMLElement);
      const img = box.getByTestId("artboard-snapshot");
      expect(img.tagName).toBe("IMG");
      expect(img).toHaveAttribute("data-artboard-id", id);
      expect(box.queryByTestId("artboard-preview")).toBeNull();
      expect((only as HTMLElement).querySelector("iframe")).toBeNull();
    }
    expect(screen.getAllByTestId("artboard-snapshot").map((img) => img.dataset.artboardId)).toEqual(["ab-web", "ab-social"]);
    const iframes = document.querySelectorAll("iframe");
    expect(iframes).toHaveLength(1);
    expect(iframes[0]).toHaveAttribute("data-artboard-id", "ab-ad");
  });

  it("snapshots hold no <script>", () => {
    renderBoard(fixtureProject(), "ab-ad");

    for (const img of screen.getAllByTestId("artboard-snapshot") as HTMLImageElement[]) {
      const svg = snapshotSvg(img);
      expect(svg.startsWith("<svg")).toBe(true);
      expect(svg).toContain("<foreignObject");
      expect(svg.toLowerCase()).not.toContain("<script");
    }
  });

  it("strip scripts, handlers and remote URLs from hostile artboard HTML", () => {
    const hostile = updateArtboard(fixtureProject(), "ab-web", (artboard) => ({
      ...artboard,
      content: {
        html:
          '<p onclick="alert(1)">Hi</p><script>alert(2)</script><SCRIPT src="https://example.invalid/x.js"></SCRIPT>' +
          '<img src="https://example.invalid/pixel.png" onerror="alert(3)"><a href="javascript:alert(4)">x</a>' +
          '<svg><script>alert(5)</script><animate attributeName="href" to="javascript:alert(6)"/></svg>' +
          '<iframe src="https://example.invalid"></iframe><style>@import url(https://example.invalid/a.css); body{background:url("https://example.invalid/b.png")}</style>',
      },
    }));
    renderBoard(hostile, null);

    const img = screen.getAllByTestId("artboard-snapshot").find((element) => element.dataset.artboardId === "ab-web");
    const svg = snapshotSvg(img as HTMLImageElement).toLowerCase();
    expect(svg).not.toContain("<script");
    expect(svg).not.toContain("onclick");
    expect(svg).not.toContain("onerror");
    expect(svg).not.toContain("javascript:");
    expect(svg).not.toContain("<iframe");
    expect(svg).not.toContain("<animate");
    expect(svg).not.toContain("example.invalid");
    expect(svg).not.toContain("@import");
    expect(svg).toContain("hi");
  });

  it("render as well-formed SVG at the artboard's native size", () => {
    const project = fixtureProject();
    for (const artboard of project.artboards) {
      const svg = buildSnapshotSvg(artboard);
      const parsed = new DOMParser().parseFromString(svg, "image/svg+xml");
      expect(parsed.querySelector("parsererror")).toBeNull();
      expect(parsed.documentElement.getAttribute("width")).toBe(String(artboard.width));
      expect(parsed.documentElement.getAttribute("height")).toBe(String(artboard.height));
    }
  });

  it("render well-formed SVG when attributes carry a prefix", () => {
    const base = fixtureProject().artboards[0];
    if (base === undefined) throw new Error("fixture has no artboards");
    for (const html of ['<p preview:label="d">a</p>', '<button x-on:click="go()">b</button>', '<p xlink:href="#a">c</p>']) {
      const svg = buildSnapshotSvg({ ...base, content: { html } });
      const parsed = new DOMParser().parseFromString(svg, "image/svg+xml");
      expect(parsed.querySelector("parsererror"), html).toBeNull();
    }
    const svg = buildSnapshotSvg({ ...base, content: { html: '<svg><defs><g id="a"></g></defs><use xlink:href="#a"/></svg>' } });
    const parsed = new DOMParser().parseFromString(svg, "image/svg+xml");
    expect(parsed.querySelector("parsererror")).toBeNull();
    expect(parsed.getElementsByTagNameNS("http://www.w3.org/2000/svg", "use")[0]?.getAttributeNS("http://www.w3.org/1999/xlink", "href")).toBe("#a");
  });

  it("are cached by artboard id and revision", () => {
    const cache = new SnapshotCache();
    const project = fixtureProject();
    const artboard = project.artboards[0];
    if (artboard === undefined) throw new Error("fixture has no artboards");

    const first = cache.get(artboard);
    expect(cache.get({ ...artboard })).toBe(first);
    expect(cache.size).toBe(1);

    const edited = { ...artboard, revision: artboard.revision + 1, content: { html: "<p>New demo copy</p>" } };
    const second = cache.get(edited);
    expect(second).not.toBe(first);
    expect(second).toBe(snapshotDataUrl(edited));
    expect(cache.size).toBe(1);
  });
});
