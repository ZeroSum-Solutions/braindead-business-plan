"""Fixtures for the daily-v1 builder tests. Everything writes under tmp_path; the real brand.json, blocks and footage are never touched."""
import copy, importlib.machinery, importlib.util, json, shutil, subprocess
from pathlib import Path
import pytest

HERE = Path(__file__).resolve().parents[1]
ME = HERE.parent.parent.parent


@pytest.fixture(scope="session")
def build():
    loader = importlib.machinery.SourceFileLoader("daily_build", str(HERE / "build.py"))
    spec = importlib.util.spec_from_loader("daily_build", loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


@pytest.fixture()
def brand_dir(tmp_path):
    """A temp copy of 05-brand (brand.json, claims.md, safe-zones.json, fonts) that a test may edit."""
    d = tmp_path / "brand"
    d.mkdir()
    for f in ("brand.json", "claims.md", "safe-zones.json"):
        shutil.copy(ME / "05-brand" / f, d / f)
    shutil.copytree(ME / "05-brand" / "fonts", d / "fonts")
    return d


def set_brand(brand_dir, **kw):
    p = brand_dir / "brand.json"
    b = json.loads(p.read_text())
    b.update(kw)
    p.write_text(json.dumps(b, indent=2))
    return p


@pytest.fixture()
def plan():
    """The shipped example plan without footage (fast, no media), as a dict."""
    p = json.loads((HERE / "plan.example.json").read_text())
    p.pop("footage", None)
    return copy.deepcopy(p)


@pytest.fixture()
def write_plan(tmp_path):
    n = [0]

    def w(plan):
        n[0] += 1
        p = tmp_path / f"plan{n[0]}.json"
        p.write_text(json.dumps(plan))
        return p
    return w


def make_clip(path, seconds, w=720, h=1280):
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"testsrc2=size={w}x{h}:rate=30", "-t", str(seconds), "-pix_fmt", "yuv420p", str(path)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return path
