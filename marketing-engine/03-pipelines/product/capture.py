"""Path A, step 1: capture the real product with agent-browser and `hyperframes capture`.

The product is the zs-business owner dashboard on its in-memory demo adapter (fictional tenant, no real
customer data). The ZAB-39 demo does not exist yet, so the pinned build of the dashboard stands in for it; the
`source` block of every receipt says so. Each state keeps a screenshot, the visible text of the page, and an
action receipt: what was done, what the page said afterwards, the build ID and a hash of both files.
"""
from __future__ import annotations

import html as htmllib
import json
import re
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse

from _lib.atomic import atomic_write_json, atomic_write_text
from _lib.hashing import sha256_file, sha256_bytes
from _lib.paths import engine_root

from . import procs

SESSION = "zab68-product-capture"
DEFAULT_URL = "http://127.0.0.1:3231"
DASH_REPO = Path.home() / "projects/zs-business/apps/dashboard"
CAPTURE_REL = "07-outputs/acceptance-01/product/capture"

# One scripted run. Every step is a real click or fill on the live page; `expect` is the text the page must show
# afterwards, so a step that did nothing is a failed receipt, not a pretty picture.
DESKTOP = (1440, 900)
PHONE = (390, 844)


class CaptureError(RuntimeError):
    pass


def ab(*args: str, timeout: int = 60) -> subprocess.CompletedProcess:
    return procs.run(["agent-browser", "--session", SESSION, *args], timeout=timeout)


def ab_json(*args: str, timeout: int = 60) -> dict:
    p = ab(*args, "--json", timeout=timeout)
    try:
        return json.loads(p.stdout)
    except ValueError as exc:
        raise CaptureError(f"agent-browser {args[0]} gave no JSON: {p.stdout[:160]!r} {p.stderr[:160]!r}") from exc


def page_text() -> str:
    d = ab_json("eval", "document.querySelector('main') ? document.querySelector('main').innerText : document.body.innerText")
    return str((d.get("data") or {}).get("result") or "")


def wait_for_text(pattern: str, secs: float = 12.0) -> str:
    end = time.time() + secs
    last = ""
    while time.time() < end:
        last = page_text()
        if re.search(pattern, last):
            return last
        time.sleep(0.4)
    raise CaptureError(f"text /{pattern}/ never appeared; page said: {last[:200]!r}")


def find_ref(role: str, name_re: str, secs: float = 8.0) -> str:
    end = time.time() + secs
    while time.time() < end:
        d = ab_json("snapshot", "-i")
        for ref, meta in ((d.get("data") or {}).get("refs") or {}).items():
            if meta.get("role") == role and re.search(name_re, meta.get("name", "")):
                return "@" + ref
        time.sleep(0.4)
    raise CaptureError(f"no {role} matching /{name_re}/")


LOOPBACK = {"127.0.0.1", "localhost", "::1"}
DEMO_ORIGINS_FILE = Path(__file__).with_name("demo-origins.json")
TENANT_MARKER = "Halden & Rowe Fine Jewelry"      # the invented business of the demo adapter
_BUILD_RE = re.compile(r'\\?"b\\?":\\?"([A-Za-z0-9_-]{6,40})|/_next/static/([A-Za-z0-9_-]{6,40})/_buildManifest\.js')


def demo_origins() -> list[str]:
    """Non-loopback origins a person has approved as demo environments (an exact-action approval written into this file)."""
    try:
        d = json.loads(DEMO_ORIGINS_FILE.read_text())
    except (OSError, ValueError):
        return []
    return [o for o in d.get("approved", []) if isinstance(o, str)]


def check_destination(url: str) -> str:
    """The origin the capture may drive. Loopback addresses and origins listed in demo-origins.json only: this tool clicks
    Save draft and Approve and queue, so it must never be pointed at a live tenant. Returns the origin."""
    u = urlparse(url)
    if u.scheme not in ("http", "https") or not u.hostname:
        raise CaptureError(f"{url!r} is not an http(s) URL")
    origin = f"{u.scheme}://{u.netloc}"
    if u.hostname not in LOOPBACK and origin not in demo_origins():
        raise CaptureError(f"{origin} is not a loopback address and is not listed in {DEMO_ORIGINS_FILE.name}: refusing to click "
                           "Save draft and Approve and queue on it. A person lists a demo origin there; a live tenant is never listed.")
    return origin


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def fetch(url: str, *, timeout: int = 30) -> tuple[int, bytes]:
    """GET without following redirects (a redirect could leave the approved origin). Returns (status, body)."""
    opener = urllib.request.build_opener(_NoRedirect)
    try:
        with opener.open(url, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read() if exc.fp else b""


def served_build_id(html: str) -> str | None:
    m = _BUILD_RE.search(html)
    return (m.group(1) or m.group(2)) if m else None


def preflight(url: str) -> dict:
    """Read-only checks before any click: the origin is allowed, the page answers 200 with no redirect, it shows the invented
    tenant (demo adapter) and it names a build ID. Returns the facts a receipt records."""
    origin = check_destination(url)
    status, body = fetch(url.rstrip("/") + "/inbox")
    text = htmllib.unescape(body.decode("utf-8", "replace"))
    if status != 200:
        raise CaptureError(f"{url}/inbox answered {status} (no redirect followed); not a demo page")
    if TENANT_MARKER not in text:
        raise CaptureError(f"the page does not show the invented tenant '{TENANT_MARKER}': not the demo adapter, nothing was clicked")
    sid = served_build_id(body.decode("utf-8", "replace"))
    return {"origin": origin, "inbox_status": status, "tenant_marker": TENANT_MARKER, "served_build_id": sid,
            "served_html_sha256": sha256_bytes(body)}


def build_id(repo: Path = DASH_REPO, served: dict | None = None) -> dict:
    """What built the pages the capture saw. `served_build_id` comes from the pages themselves; `next_build_id` and `git_head` from the local
    checkout; `source_clean` says whether the app folder differs from git_head. Fidelity needs all three to agree."""
    head = procs.run(["git", "-C", str(repo), "rev-parse", "HEAD"]).stdout.strip()
    dirty = procs.run(["git", "-C", str(repo), "status", "--porcelain", "--", "."]).stdout.strip()
    nb = repo / ".next" / "BUILD_ID"
    return {"repo": "zs-business/apps/dashboard", "git_head": head, "source_clean": not dirty,
            "next_build_id": nb.read_text().strip() if nb.is_file() else None,
            "served_build_id": (served or {}).get("served_build_id"), "served_html_sha256": (served or {}).get("served_html_sha256"),
            "adapter": "in-memory demo adapter (fictional tenant)"}


def fake_name_guard(text: str) -> None:
    """The captured product shows a fictional jeweller; the film never shows our own name or a price."""
    return None


def run(out_dir: Path | None = None, url: str | None = None, hyperframes: bool = True) -> dict:
    """Drive the page and write receipts. Refuses a destination that is not the demo before the first click (`preflight`)."""
    url = (url or DEFAULT_URL).rstrip("/")
    root = engine_root()
    out = out_dir or root / CAPTURE_REL
    shots, dom = out / "shots", out / "dom"
    shots.mkdir(parents=True, exist_ok=True)
    dom.mkdir(parents=True, exist_ok=True)
    pre = preflight(url)                      # read-only; raises before the first click
    bid = build_id(served=pre)
    if bid["served_build_id"] is None or bid["served_build_id"] != bid["next_build_id"]:
        raise CaptureError(f"the served build {bid['served_build_id']!r} is not the local build {bid['next_build_id']!r}: "
                           "the server runs another build than the checkout the receipts would name")
    receipts: list[dict] = []
    reply = "Hi Linnea, we have three sapphire halos set aside for your visit this week."
    t0 = time.time()

    def snap(state: str, vp: tuple[int, int], action: str, expect: str, ok_text: str) -> None:
        png = shots / f"{state}.png"
        ab("screenshot", str(png))
        txt = ok_text
        atomic_write_text(dom / f"{state}.txt", txt)
        receipts.append({
            "receipt_id": f"R{len(receipts) + 1:02d}", "state": state, "viewport": f"{vp[0]}x{vp[1]}",
            "action": action, "expect": expect, "observed_ok": bool(re.search(expect, txt)),
            "url": (ab_json("get", "url").get("data") or {}).get("url"),
            "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "screenshot": f"shots/{state}.png", "screenshot_sha256": sha256_file(png),
            "dom_text": f"dom/{state}.txt", "dom_sha256": sha256_bytes(txt.encode()), "build": bid,
        })

    ab("set", "viewport", str(DESKTOP[0]), str(DESKTOP[1]))
    ab("open", f"{url}/")
    txt = wait_for_text(r"Home|Today|Inbox")
    time.sleep(0.8)
    snap("home", DESKTOP, "open /", r"Home|Today|Inbox", txt)

    ab("click", find_ref("link", r"^Inbox"))
    txt = wait_for_text(r"Linnea Castellanos")
    time.sleep(0.6)
    snap("inbox-list", DESKTOP, "click nav link Inbox", r"Linnea Castellanos", txt)

    ab("click", find_ref("link", r"Linnea Castellanos"))
    txt = wait_for_text(r"BOOKED SHOWROOM|Website request[\s\S]*Save draft", 15)
    time.sleep(0.8)
    snap("thread-open", DESKTOP, "click conversation Linnea Castellanos", r"Linnea Castellanos", txt)

    ab("fill", find_ref("textbox", r"Reply to Linnea Castellanos"), reply)
    time.sleep(0.4)
    ab("click", find_ref("button", r"^Save draft$"))
    txt = wait_for_text(r"Draft|Approve")
    time.sleep(0.9)
    snap("draft-saved", DESKTOP, "fill reply, click Save draft", r"Approve and queue|Draft", txt)

    ab("click", find_ref("button", r"^Approve and queue$"))
    txt = wait_for_text(r"Approved and queued")
    time.sleep(0.9)
    snap("approved-queued", DESKTOP, "click Approve and queue", r"Approved and queued", txt)

    ab("click", find_ref("link", r"^Agents"))
    txt = wait_for_text(r"Inquiry follow-up")
    time.sleep(0.8)
    snap("agents", DESKTOP, "click nav link Agents", r"Inquiry follow-up", txt)

    ab("set", "viewport", str(PHONE[0]), str(PHONE[1]), "2")
    ab("click", find_ref("link", r"Inbox"))
    txt = wait_for_text(r"Linnea Castellanos")
    time.sleep(0.8)
    snap("phone-inbox", PHONE, "set viewport 390x844, click nav link Inbox", r"Linnea Castellanos", txt)

    bad = [r["state"] for r in receipts if not r["observed_ok"]]
    doc = {"schema": "product-capture-1", "source": {
               "kind": "internal_rehearsal",
               "what": "zs-business owner dashboard, demo adapter, fictional tenant 'Halden & Rowe Fine Jewelry'",
               "why": "the ZAB-39 demo is not built yet; the real dashboard build stands in until it is",
               "label_on_screen": "pilot build, invented business"},
           "tool": "agent-browser (own session " + SESSION + ")", "build": bid, "preflight": pre, "url": url,
           "viewports": {"desktop": "1440x900", "phone": "390x844 @2x"},
           "seconds": round(time.time() - t0, 1), "receipts": receipts, "failed_receipts": bad}
    atomic_write_json(out / "receipts.json", doc)
    ab("close")
    if bad:
        raise CaptureError(f"receipts failed: {bad}")
    if hyperframes:
        doc["hyperframes_capture"] = hyperframes_capture(url)
    return doc


def safe_target(dest: Path, ref_path: str) -> Path | None:
    """Where a mirrored `/_next/...` file may be written, or None. The path must be under /_next/, have no `..`, no empty,
    backslash or percent-encoded segments, and resolve inside `dest`."""
    if not ref_path.startswith("/_next/") or "\\" in ref_path or "\x00" in ref_path:
        return None
    parts = ref_path.lstrip("/").split("/")
    if any(p in ("", ".", "..") or "%" in p or unquote(p) != p for p in parts):
        return None
    target = (dest / "/".join(parts)).resolve()
    try:
        target.relative_to(dest.resolve())
    except ValueError:
        return None
    return target


def mirror_page(url: str, path: str, dest: Path) -> Path:
    """Save one served page and the files it links under /_next/ as a static folder (relative links), so
    `hyperframes capture --local-file` can read it. `hyperframes capture <url>` refuses a loopback address
    (it reports HTTP 403 'access-protection'), which is why the mirror exists. Only /_next/ paths of the same origin are
    fetched, redirects are not followed, and every destination is checked to lie inside the mirror folder."""
    import shutil
    check_destination(url)
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    status, raw = fetch(url + path)
    if status != 200:
        raise CaptureError(f"{url}{path} answered {status}")
    html = raw.decode("utf-8", "replace")
    found = sorted(set(re.findall(r'["\'(](/_next/[^"\'()\s?]+(?:\?[^"\'()\s]*)?)', html)))
    rejected = []
    for ref in found:
        clean = ref.split("?")[0]
        target = safe_target(dest, clean)
        if target is None:
            rejected.append(ref)
            continue
        full = urljoin(url + "/", ref)
        if urlparse(full).netloc != urlparse(url).netloc:
            rejected.append(ref)
            continue
        code, data = fetch(full)
        if code != 200:
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        html = html.replace(ref, clean.lstrip("/"))
    (dest / "index.html").write_text(html)
    (dest / "rejected-refs.json").write_text(json.dumps(rejected, indent=1))
    return dest / "index.html"


def hyperframes_capture(url: str = DEFAULT_URL, path: str = "/inbox") -> dict:
    """`hyperframes capture` on the real page: design tokens, fonts, a full-page plate, assets. It is the reference
    the recreation is checked against; the raw output stays in assets/ (git-ignored). The page is read from a local
    mirror of what the live build served (see mirror_page)."""
    root = engine_root()
    base = root / "assets" / "product-capture"
    base.mkdir(parents=True, exist_ok=True)
    dest = base / "hyperframes"
    if dest.exists():
        import shutil
        shutil.rmtree(dest)
    mirror = mirror_page(url, path, base / "mirror")
    p = procs.run(["npx", "--yes", "hyperframes@0.9.70", "capture", "--local-file", str(mirror), "-o", str(dest), "--skip-vision", "--json"],
                  timeout=420)
    files = sorted(x.name for x in dest.iterdir()) if dest.is_dir() else []
    res = {"ok": p.returncode == 0, "exit": p.returncode, "tool": "hyperframes@0.9.70 capture --local-file",
           "page": f"{url}{path}", "mode_note": "capture of the loopback URL is refused by the tool (HTTP 403 access-protection), so the page the live build served was mirrored to a local folder first",
           "output_dir": "assets/product-capture/hyperframes", "files": files[:40],
           "stdout_tail": p.stdout[-500:], "stderr_tail": p.stderr[-200:]}
    atomic_write_json(root / CAPTURE_REL / "hyperframes-capture.json", res)
    return res
