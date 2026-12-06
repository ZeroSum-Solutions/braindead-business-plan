"""ZAB-216: render a page the way a visitor gets it and open its built-in views, for the audit.

`CamoufoxRenderer` runs camoufox/render_page.py under the Camoufox tool's Python and returns
{"snapshots": [html, ...], "explored": [...], "not_explored": [...]}. Anything it cannot operate is listed under
`not_explored` (never a failure). `RenderError` means the browser could not be used at all; the audit then records
the page as not explored and the score does not change. Stdlib only; the browser code lives in the script.
"""
import json
import os
import re
import signal
import subprocess
from pathlib import Path

from .htmlparse import analyze_page

AEO = Path(__file__).resolve().parent.parent
SCRIPT = AEO / "camoufox" / "render_page.py"
CAMOUFOX_PY = Path.home() / ".local/share/uv/tools/camoufox/bin/python"
TIMEOUT_S = 90
TERM_GRACE_S = 5
MAX_OUT = 12_000_000

# Controls whose label says they act (buy, send, sign in, delete) are never pressed. render_page.py applies the same list.
UNSAFE = re.compile(r"\b(buy|purchase|cart|bag|checkout|check out|pay|order|submit|send|subscribe|sign|log ?in|log ?out|"
                    r"register|join|delete|remove|cancel|unsubscribe|donate|download|share|reset|save|confirm|apply)\b", re.I)

# A later view only adds content. Page facts (title, h1, images, lengths) come from the first, loaded view: a view that
# adds more headings must not change them.
ADD_OR = ("has_faqpage", "has_logo", "has_sameas", "has_breadcrumb", "has_details_faq", "has_og", "has_canonical",
          "has_author_byline", "has_date")
ADD_MAX = ("answer_blocks_40_60w", "answer_blocks_total", "headings", "words", "ld_nodes")
ADD_UNION = ("ld_types", "ld_top_types")


class RenderError(Exception):
    """The page could not be rendered at all (no browser, timeout, bad output)."""


def safe_label(label: str) -> bool:
    return not UNSAFE.search(label or "")


def analyze_snapshots(snapshots):
    """analyze_page over the loaded view, plus the content that only later views show."""
    first, *rest = [analyze_page(h) for h in snapshots]
    out = dict(first)
    for an in rest:
        for k in ADD_OR:
            out[k] = bool(out[k] or an[k])
        for k in ADD_MAX:
            out[k] = max(out[k], an[k])
        for k in ADD_UNION:
            out[k] = sorted(set(out[k]) | set(an[k]))
        out["question_headings"] = (out["question_headings"] + [q for q in an["question_headings"] if q not in out["question_headings"]])[:6]
    return out


class CamoufoxRenderer:
    """Callable: url -> {"snapshots", "explored", "not_explored"}. The URL must be one the audit's Fetcher already
    got a 200 for; the script refuses to leave that origin."""

    def __init__(self, python=CAMOUFOX_PY, timeout=TIMEOUT_S):
        self.python, self.timeout = Path(python), timeout

    def __call__(self, url):
        if not self.python.exists():
            raise RenderError(f"{self.python} not installed")
        if not SCRIPT.is_file():
            raise RenderError(f"{SCRIPT} missing")
        proc = subprocess.Popen([str(self.python), str(SCRIPT), url], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                text=True, start_new_session=True)

        def group(sig):
            try:
                os.killpg(proc.pid, sig)
            except (ProcessLookupError, PermissionError):
                pass
        try:
            out, err = proc.communicate(timeout=self.timeout)
        except subprocess.TimeoutExpired:
            group(signal.SIGTERM)
            try:
                proc.communicate(timeout=TERM_GRACE_S)
            except subprocess.TimeoutExpired:
                pass
            group(signal.SIGKILL)
            try:
                proc.communicate(timeout=5)
            except subprocess.TimeoutExpired:
                pass
            raise RenderError(f"render exceeded {self.timeout}s")
        except BaseException:
            group(signal.SIGKILL)  # cancelled: never leave the browser running
            raise
        if proc.returncode != 0:
            raise RenderError(f"render script exit {proc.returncode}: {(err or '').strip()[-200:]}")
        if len(out) > MAX_OUT:
            raise RenderError("render output too large")
        try:
            doc = json.loads(out)
            return {"snapshots": [s for s in doc["snapshots"] if isinstance(s, str)],
                    "explored": [str(x) for x in doc.get("explored", [])],
                    "not_explored": [str(x) for x in doc.get("not_explored", [])]}
        except (ValueError, KeyError, TypeError):
            raise RenderError("render script returned bad JSON")
