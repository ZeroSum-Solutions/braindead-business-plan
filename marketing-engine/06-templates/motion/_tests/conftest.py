"""Shared fixtures: load the `mb` tool as a module and build throwaway copies of the brand and blocks.

Nothing here touches the real 05-brand/brand.json or the real block files: every test that writes
works in a temp copy.
"""
import argparse, importlib.machinery, importlib.util, json, shutil
from pathlib import Path
import pytest

MOTION = Path(__file__).resolve().parents[1]
ME = MOTION.parent.parent
BRAND = ME / "05-brand"


def _load_mb():
    loader = importlib.machinery.SourceFileLoader("mb", str(MOTION / "_tools" / "mb"))
    spec = importlib.util.spec_from_loader("mb", loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


@pytest.fixture(scope="session")
def mb():
    return _load_mb()


@pytest.fixture()
def brand():
    return json.loads((BRAND / "brand.json").read_text())


@pytest.fixture()
def sandbox(tmp_path, mb):
    """A temp motion root + temp brand dir. Returns a factory: sandbox(**brand_overrides) -> argparse.Namespace."""
    n = [0]

    def make(overrides=None, only=None):
        n[0] += 1
        base = tmp_path / f"sb{n[0]}"
        root = base / "motion"
        shutil.copytree(MOTION, root, ignore=shutil.ignore_patterns("frame-*.png", "tall-*.png", "demo*.mp4", "contact-sheet.png", "_reports", "_tests", "__pycache__"))
        bdir = base / "brand"
        bdir.mkdir(exist_ok=True)
        shutil.copytree(BRAND / "fonts", bdir / "fonts", dirs_exist_ok=True)
        for f in ("claims.md", "safe-zones.json"):
            shutil.copy(BRAND / f, bdir / f)
        b = json.loads((BRAND / "brand.json").read_text())
        for k, v in (overrides or {}).items():
            b[k] = v
        (bdir / "brand.json").write_text(json.dumps(b, indent=2))
        return argparse.Namespace(root=str(root), brand=str(bdir / "brand.json"), stage=str(base / "stage"),
                                  only=only, need_frames=False, token="color.accent", value="#ff6a3d",
                                  image=None, platform="instagram")
    return make


@pytest.fixture(scope="session")
def real_brand_snapshot():
    p = BRAND / "brand.json"
    return p.read_text()


@pytest.fixture(autouse=True, scope="session")
def real_brand_untouched(real_brand_snapshot):
    """The suite must never modify the shipped brand.json."""
    yield
    assert (BRAND / "brand.json").read_text() == real_brand_snapshot, "tests modified 05-brand/brand.json"
