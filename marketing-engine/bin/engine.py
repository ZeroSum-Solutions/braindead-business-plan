"""engine: the one command line of the marketing engine.

Subcommands come from two places
  * built-ins from 03-pipelines/_lib/builtin_cli.py (db, data, manifest, models, assets, budget, scan,
    pipelines, test);
  * one subcommand per folder under 03-pipelines/ (not starting with `_` or `.`). A pipeline's
    03-pipelines/<name>/cli.py has a module-level `SUMMARY = "one line"` and `register(parser)`, which
    adds arguments and calls `parser.set_defaults(func=fn)` where `fn(args) -> int`.

The module is imported only for the subcommand that runs, so `engine --help` stays fast and a broken
pipeline cannot break the others. A pipeline folder without a cli.py still shows up in --help.
"""
from __future__ import annotations

import argparse
import ast
import importlib.util
import sys
from pathlib import Path

if sys.version_info < (3, 12):
    sys.exit("engine needs Python 3.12 or newer (run bin/engine, which uses uv)")

ROOT = Path(__file__).resolve().parents[1]
PIPELINES = ROOT / "03-pipelines"
sys.path.insert(0, str(PIPELINES))

from _lib import builtin_cli  # noqa: E402


def discover() -> dict[str, dict]:
    """name -> {summary, cli (Path or None)} for every pipeline folder."""
    found: dict[str, dict] = {}
    if not PIPELINES.is_dir():
        return found
    for d in sorted(PIPELINES.iterdir()):
        if not d.is_dir() or d.name.startswith(("_", ".")):
            continue
        cli = d / "cli.py"
        summary = "(no cli.py yet)"
        if cli.is_file():
            summary = _read_summary(cli) or "(cli.py has no SUMMARY)"
        found[d.name] = {"summary": summary, "cli": cli if cli.is_file() else None}
    return found


def _read_summary(cli: Path) -> str | None:
    try:
        tree = ast.parse(cli.read_text(encoding="utf-8"))
    except (OSError, SyntaxError):
        return None
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "SUMMARY" for t in node.targets):
            try:
                v = ast.literal_eval(node.value)
            except ValueError:
                return None
            return v if isinstance(v, str) else None
    return None


def _load(name: str, cli: Path):
    spec = importlib.util.spec_from_file_location(f"pipeline_{name.replace('-', '_')}_cli", cli)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(cli.parent))
    spec.loader.exec_module(mod)
    return mod


def _no_cli(args: argparse.Namespace) -> int:
    print(f"engine {args.cmd}: this pipeline folder has no cli.py yet", file=sys.stderr)
    return 2


def build_parser(selected: str | None) -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="engine", description="ZS marketing engine: run pipelines, check the data, verify manifests.",
        epilog="Run `engine <command> --help` for a command's options. Files are the interface: each run "
               "writes a folder with manifest.json; data/*.jsonl is the durable record.")
    ap.add_argument("--root", help="engine root (default: this checkout)")
    sub = ap.add_subparsers(dest="cmd", metavar="<command>", title="commands")
    builtin_cli.register_all(sub)
    pipes = discover()
    for name, info in pipes.items():
        if name in builtin_cli.BUILTIN_NAMES:
            continue
        p = sub.add_parser(name, help=f"[pipeline] {info['summary']}", description=info["summary"])
        p.set_defaults(func=_no_cli)
        if selected == name and info["cli"] is not None:
            mod = _load(name, info["cli"])
            if not hasattr(mod, "register"):
                raise SystemExit(f"{info['cli']} has no register(parser)")
            mod.register(p)
    return ap


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    selected = next((a for a in argv if not a.startswith("-")), None)
    if "--root" in argv:                          # `--root X` consumes its value
        i = argv.index("--root")
        rest = argv[:i] + argv[i + 2:]
        selected = next((a for a in rest if not a.startswith("-")), None)
        import os
        os.environ["ZS_ENGINE_ROOT"] = argv[i + 1]
    ap = build_parser(selected)
    args = ap.parse_args(argv)
    fn = getattr(args, "func", None)
    if fn is None:
        ap.print_help()
        return 0
    rc = fn(args)
    return 0 if rc is None else int(rc)


if __name__ == "__main__":
    sys.exit(main())
