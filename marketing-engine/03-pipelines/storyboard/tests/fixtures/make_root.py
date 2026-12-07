"""Make a throwaway engine root for the storyboard tests and the fixture run (like `_lib.tests.helpers.RootCase`).

    python3 make_root.py <dest> [--test-budget]

<dest> must not exist yet and must be outside git. It gets 02-stack/versions.lock.json and 02-stack/budget.json copied
from this checkout (with --test-budget: the test caps and the owner hold off, as `RootCase` writes them) and empty
data tables. Use it with `bin/engine --root <dest> storyboard ...`: the spend gate then writes only into <dest>/data.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

PIPELINES = Path(__file__).resolve().parents[3]
if str(PIPELINES) not in sys.path:
    sys.path.insert(0, str(PIPELINES))

from _lib.data import Store  # noqa: E402
from _lib.paths import DEFAULT_ROOT  # noqa: E402
from _lib.tests.helpers import write_test_budget  # noqa: E402

FIXTURE_DIR = Path(__file__).resolve().parent / "storyboard-15s"
STORYBOARD = FIXTURE_DIR / "storyboard.json"
RESPONSES = FIXTURE_DIR / "responses.json"


def make_root(dest: Path, *, test_budget: bool = False) -> Path:
    dest = Path(dest)
    stack = dest / "02-stack"
    stack.mkdir(parents=True)
    shutil.copy(DEFAULT_ROOT / "02-stack" / "versions.lock.json", stack / "versions.lock.json")
    if test_budget:
        write_test_budget(DEFAULT_ROOT / "02-stack" / "budget.json", stack / "budget.json")
    else:
        shutil.copy(DEFAULT_ROOT / "02-stack" / "budget.json", stack / "budget.json")
    root = dest.resolve()
    Store(root).ensure_files()
    return root


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1 or set(argv) - {args[0] if args else "", "--test-budget"}:
        print(__doc__, file=sys.stderr)
        return 2
    dest = Path(args[0])
    if dest.exists():
        print(f"{dest} exists; pick a new folder", file=sys.stderr)
        return 1
    print(make_root(dest, test_budget="--test-budget" in argv))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
