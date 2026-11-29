/**
 * Artboard HTML is untrusted. Before it reaches a preview iframe or a snapshot image it passes
 * through this DOM sanitiser (DOMParser plus node removal, never regular expressions over HTML):
 *
 * - elements that run code, embed other documents or load resources are removed
 *   (script, iframe, object, embed, link, meta, base, template, SVG animation, ...);
 * - event-handler attributes (on*) are removed;
 * - URL attributes keep only "#fragment", data: URLs of image, video, audio or font types,
 *   and blob: URLs; srcset and ping are removed;
 * - links (`<a>` and `<area>`, HTML or SVG) lose `href` and `xlink:href` entirely: a srcdoc
 *   document resolves even "#fragment" against the app URL, so a click would load the app in
 *   the frame. `<use href="#id">` keeps its fragment;
 * - CSS in <style> and style attributes loses @import and non-data url() values (best effort:
 *   the preview CSP and the SVG image mode block remote loads in any case);
 * - comments and invalid XML names are removed, and characters XML cannot hold become U+FFFD,
 *   so the snapshot serialises to well-formed XHTML. Replacing (not deleting) a character keeps
 *   raw text such as `</sty\u000ble>` from turning into a real end tag when the srcdoc is
 *   parsed again.
 *
 * Both consumers add their own hard boundary on top: the preview iframe is sandboxed with no
 * permissions and a `default-src 'none'` CSP; the snapshot is an SVG image, which browsers render
 * with scripts off and no external loads.
 */

const REMOVED_ELEMENTS = [
  "script",
  "noscript",
  "iframe",
  "frame",
  "frameset",
  "object",
  "embed",
  "applet",
  "portal",
  "fencedframe",
  "base",
  "link",
  "meta",
  "template",
  "animate",
  "animateMotion",
  "animateTransform",
  "set",
  "discard",
  "handler",
  "listener",
].join(",");

/** Attributes that always go, whatever their value. */
const REMOVED_ATTRIBUTES = new Set(["srcset", "imagesrcset", "ping", "srcdoc"]);

/** Attributes whose value is a URL. */
const URL_ATTRIBUTES = new Set([
  "href",
  "xlink:href",
  "src",
  "poster",
  "data",
  "action",
  "formaction",
  "background",
  "cite",
  "longdesc",
  "lowsrc",
  "dynsrc",
  "manifest",
  "codebase",
  "archive",
  "profile",
  "usemap",
  "icon",
]);

const SAFE_DATA_URL =
  /^data:(?:image\/(?:png|jpeg|gif|webp|avif|bmp|svg\+xml)|video\/(?:mp4|webm|ogg)|audio\/(?:mpeg|mp4|ogg|wav|webm)|font\/(?:woff2?|ttf|otf))[;,]/i;

const XML_NAME = /^[A-Za-z_][A-Za-z0-9_.-]*(?::[A-Za-z_][A-Za-z0-9_.-]*)?$/;
const XML_ELEMENT_NAME = /^[A-Za-z_][A-Za-z0-9_.-]*$/;
// Characters XML 1.0 cannot hold: C0 controls other than tab, LF and CR; U+FFFE; U+FFFF;
// and unpaired surrogate halves.
const XML_INVALID_CHARS = /[\u0000-\u0008\u000B\u000C\u000E-\u001F\uFFFE\uFFFF]|[\uD800-\uDBFF](?![\uDC00-\uDFFF])|(?<![\uD800-\uDBFF])[\uDC00-\uDFFF]/g;

/** Browsers ignore ASCII whitespace and controls inside a URL scheme; check the value without them. */
function normaliseUrl(value: string): string {
  return value.replace(/[\u0000-\u0020]/g, "");
}

/** True for "#fragment", allowed data: URLs and blob: URLs. */
export function isAllowedUrl(value: string): boolean {
  const url = normaliseUrl(value);
  return url.startsWith("#") || SAFE_DATA_URL.test(url) || /^blob:/i.test(url);
}

/**
 * Removes @import rules and url() values that are not allowed URLs. Replacements are non-empty
 * so that removing one match cannot join its neighbours into a new match.
 */
export function sanitizeCss(css: string): string {
  return css
    .replace(/@import\b[^;]*;?/gi, "/* removed */")
    .replace(/url\(\s*(?:"([^"]*)"|'([^']*)'|([^)]*))\s*\)/gi, (match, dq?: string, sq?: string, bare?: string) =>
      isAllowedUrl(dq ?? sq ?? bare ?? "") ? match : "none",
    );
}

function stripInvalidXmlChars(value: string): string {
  return value.replace(XML_INVALID_CHARS, "\uFFFD");
}

/** Elements that navigate when clicked: they keep no href at all. */
const LINK_ELEMENTS = new Set(["a", "area"]);

function sanitizeAttributes(element: Element): void {
  for (const attribute of [...element.attributes]) {
    const name = attribute.name.toLowerCase();
    const value = attribute.value;
    if (
      name.startsWith("on") ||
      REMOVED_ATTRIBUTES.has(name) ||
      name === "xmlns" ||
      name.startsWith("xmlns:") ||
      !XML_NAME.test(attribute.name) ||
      // A prefixed name with no namespace (`x-on:click`, `xlink:href` on an HTML element)
      // serialises with an unbound prefix and breaks the snapshot XML. The HTML parser gives
      // SVG's `xlink:href` its namespace, so that one stays; `xml:` is always bound.
      (attribute.namespaceURI === null && attribute.name.includes(":") && !name.startsWith("xml:")) ||
      (URL_ATTRIBUTES.has(name) && !isAllowedUrl(value)) ||
      (LINK_ELEMENTS.has(element.localName) && (name === "href" || name === "xlink:href"))
    ) {
      element.removeAttributeNode(attribute);
      continue;
    }
    let next = stripInvalidXmlChars(value);
    if (name === "style" || /url\s*\(|@import/i.test(next)) next = sanitizeCss(next);
    if (next !== value) attribute.value = next;
  }
}

/** Replaces an element with its children (used for element names XML cannot hold). */
function unwrap(element: Element): void {
  element.replaceWith(...element.childNodes);
}

/**
 * Parses untrusted HTML and returns a sanitised Document. Callers serialise it: as HTML for the
 * preview `srcdoc`, as XHTML for the snapshot.
 */
export function sanitizeArtboardHtml(html: string): Document {
  const doc = new DOMParser().parseFromString(html, "text/html");
  for (const element of doc.querySelectorAll(REMOVED_ELEMENTS)) element.remove();

  const comments: Node[] = [];
  const walker = doc.createTreeWalker(doc, NodeFilter.SHOW_COMMENT | NodeFilter.SHOW_PROCESSING_INSTRUCTION);
  for (let node = walker.nextNode(); node !== null; node = walker.nextNode()) comments.push(node);
  for (const node of comments) node.parentNode?.removeChild(node);

  for (const element of [...doc.querySelectorAll("*")]) {
    if (!XML_ELEMENT_NAME.test(element.localName)) {
      unwrap(element);
      continue;
    }
    sanitizeAttributes(element);
    if (element.localName === "style") element.textContent = sanitizeCss(stripInvalidXmlChars(element.textContent ?? ""));
  }

  const texts: Text[] = [];
  const textWalker = doc.createTreeWalker(doc, NodeFilter.SHOW_TEXT);
  for (let node = textWalker.nextNode(); node !== null; node = textWalker.nextNode()) texts.push(node as Text);
  for (const text of texts) {
    const clean = stripInvalidXmlChars(text.data);
    if (clean !== text.data) text.data = clean;
  }
  return doc;
}
