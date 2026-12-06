import { describe, expect, it } from "vitest";
import { isAllowedUrl, sanitizeArtboardHtml, sanitizeCss } from "../src/preview/sanitize";

/** Body markup of the sanitised document. Input starts with a <p> so the parser stays in <body>. */
function clean(html: string): string {
  return sanitizeArtboardHtml(`<p>kept</p>${html}`).body.innerHTML;
}

function cleanDocument(html: string): string {
  return sanitizeArtboardHtml(html).documentElement.outerHTML;
}

describe("isAllowedUrl", () => {
  it.each(["#scents", "data:image/png;base64,AA==", "data:image/svg+xml,%3Csvg/%3E", "DATA:font/woff2;base64,AA", "blob:http://localhost/1"])(
    "allows %s",
    (url) => expect(isAllowedUrl(url)).toBe(true),
  );

  it.each([
    "https://example.invalid/a.png",
    "//example.invalid/a.png",
    "javascript:alert(1)",
    " java\tscript:alert(1)",
    "data:text/html,<script>alert(1)</script>",
    "data:image/png",
    "relative/path.png",
    "",
  ])("refuses %j", (url) => expect(isAllowedUrl(url)).toBe(false));
});

describe("sanitizeCss", () => {
  it("removes @import and remote url() values, keeps data: ones", () => {
    const css = sanitizeCss(
      '@import "https://example.invalid/a.css"; a{background:url(https://example.invalid/b.png)} b{background:url("data:image/png;base64,AA==")} c{src:url( \'//x.invalid/f.woff\' )}',
    );
    expect(css).not.toMatch(/@import|example\.invalid|x\.invalid/);
    expect(css).toContain('url("data:image/png;base64,AA==")');
    expect(css).toContain("background:none");
    expect(css).toContain("src:none");
  });

  it("cannot be tricked into rebuilding a removed rule", () => {
    expect(sanitizeCss("@im@importport url(https://example.invalid/a.css);")).not.toContain("example.invalid");
  });
});

describe("sanitizeArtboardHtml", () => {
  it("removes code, embeds and resource loaders", () => {
    const out = clean(
      "<script>1</script><noscript>2</noscript><iframe></iframe><object></object><embed><link rel=stylesheet href=x>" +
        "<meta http-equiv=refresh content=0><base href=x><template><p>t</p></template><svg><set attributeName=href to=x /><animate /></svg>",
    );
    expect(out).toBe("<p>kept</p><svg></svg>");
  });

  it("removes handlers, srcset, ping, srcdoc and unsafe URLs, keeps safe attributes", () => {
    const out = clean(
      '<img src="https://example.invalid/a.png" srcset="a.png 1x" onload="x()" alt="Demo" width="10">' +
        '<a href="javascript:alert(1)" ping="https://example.invalid" class="link">a</a><a href="#scents">b</a>' +
        '<svg><use xlink:href="https://example.invalid/s.svg#i"></use></svg><form action="https://example.invalid"><button formaction="x">c</button></form>',
    );
    expect(out).not.toMatch(/example\.invalid|onload|srcset|ping|javascript/);
    expect(out).toContain('alt="Demo"');
    expect(out).toContain('width="10"');
    expect(out).toContain('class="link"');
    expect(out).not.toContain("href");
    expect(out).toContain(">b</a>");
  });

  it("sanitises CSS in style elements and style attributes", () => {
    const out = cleanDocument('<style>@import url(https://example.invalid/a.css); p{color:red}</style><p style="background:url(https://example.invalid/b.png);color:blue">x</p>');
    expect(out).not.toContain("example.invalid");
    expect(out).toContain("color:red");
    expect(out).toContain("color:blue");
  });

  it("removes head-only loaders too", () => {
    const out = cleanDocument('<head><link rel="preload" href="https://example.invalid/f"><meta http-equiv="refresh" content="0;url=https://example.invalid"><script src="https://example.invalid/a.js"></script><noscript><img src="https://example.invalid/n.png"></noscript></head><p>x</p>');
    expect(out).not.toMatch(/example\.invalid|<link|<meta|<script|<noscript/);
  });

  it("drops comments and characters XML cannot hold, so the result serialises as XHTML", () => {
    const doc = sanitizeArtboardHtml("<p title=\"a\u0001b\">x\u0002y<!-- secret --></p><bad:el>inner</bad:el>");
    const xhtml = new XMLSerializer().serializeToString(doc.documentElement);
    expect(xhtml).not.toContain("secret");
    expect(xhtml).not.toMatch(/[\u0001\u0002]/);
    expect(xhtml).toContain("inner");
    expect(new DOMParser().parseFromString(xhtml, "application/xhtml+xml").querySelector("parsererror")).toBeNull();
  });
});
