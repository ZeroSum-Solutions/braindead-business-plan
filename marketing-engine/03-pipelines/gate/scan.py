"""Static proof that the engine cannot publish (HG1, B1).

Three checks, one report:
  cli     every command the engine would register (builtins plus each pipeline's register(parser)); none is
          a post command, a publish command or an approve-then-write command
  code    every code and config file under the scan roots matches none of the publish patterns in
          forbidden.json (scopes, publish calls, post and approve-write commands, mail sends)
  runner  the cleaned child environment (`envsafe.clean_env`) carries no publish credential. The parent
          environment is listed for information only: this machine's shell holds general keys, and the
          engine's children never inherit them.

`clean` covers cli and code. `ok` also needs the runner check. `complete` is false when a pipeline's cli
could not be loaded.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import sys
from pathlib import Path

from _lib import envsafe, paths

FORBIDDEN = Path(__file__).with_name("forbidden.json")


def load_rules() -> dict:
    return json.loads(FORBIDDEN.read_text(encoding="utf-8"))


# ---- cli tree ----------------------------------------------------------------------------------
def _walk(parser: argparse.ArgumentParser, prefix: tuple[str, ...], out: list[tuple[str, ...]]) -> None:
    for act in parser._actions:                                       # noqa: SLF001 (argparse has no public walk)
        if isinstance(act, argparse._SubParsersAction):               # noqa: SLF001
            for name, sub in act.choices.items():
                path = prefix + (name,)
                out.append(path)
                _walk(sub, path, out)


def cli_tree(pipelines_dir: Path) -> tuple[list[tuple[str, ...]], list[str]]:
    """Every command path the engine would offer for this pipelines folder, and the folders that failed to load."""
    sys.path.insert(0, str(pipelines_dir))
    from _lib import builtin_cli
    ap = argparse.ArgumentParser(prog="engine")
    sub = ap.add_subparsers(dest="cmd")
    builtin_cli.register_all(sub)
    errors: list[str] = []
    for d in sorted(pipelines_dir.iterdir()):
        if not d.is_dir() or d.name.startswith(("_", ".")) or d.name in builtin_cli.BUILTIN_NAMES:
            continue
        p = sub.add_parser(d.name)
        cli = d / "cli.py"
        if not cli.is_file():
            continue
        try:
            spec = importlib.util.spec_from_file_location(f"scan_{d.name}_cli", cli)
            mod = importlib.util.module_from_spec(spec)
            sys.path.insert(0, str(d))
            try:
                spec.loader.exec_module(mod)
            finally:
                sys.path.remove(str(d))
            mod.register(p)
        except BaseException as exc:                                  # noqa: BLE001  one broken cli must not hide the rest
            errors.append(f"{d.name}: {type(exc).__name__}: {exc}")
    out: list[tuple[str, ...]] = []
    _walk(ap, (), out)
    return out, errors


def cli_hits(paths_: list[tuple[str, ...]], rules: dict) -> list[dict]:
    """A command is a hit when any word of its path is a post or publish word (a nested post word counts as
    much as a top-level one), or when it contains a forbidden pair as consecutive words."""
    hits = []
    names, pairs = set(rules["cli_forbidden_names"]), [tuple(p) for p in rules["cli_forbidden_pairs"]]
    for p in paths_:
        if any(w in names for w in p):
            hits.append({"kind": "cli", "command": "engine " + " ".join(p), "why": "a post or publish command"})
            continue
        for pair in pairs:
            if any(p[i:i + len(pair)] == pair for i in range(len(p))):
                hits.append({"kind": "cli", "command": "engine " + " ".join(p), "why": "an approve-write command"})
                break
    return hits


# ---- code and config ---------------------------------------------------------------------------
def _scannable(p: Path, fn: str, exts: set[str]) -> bool:
    """A file is scanned when it has a scanned suffix, is an env file in any spelling (`.env`, `.env.production`,
    `prod.env`, `env.local`), or is an extensionless executable entrypoint (`bin/engine`: a shebang line)."""
    low = fn.lower()
    if p.suffix.lower() in exts or low == ".env" or low.startswith(".env.") or low.startswith("env.") or low.endswith(".env"):
        return True
    if p.suffix == "":
        try:
            with open(p, "rb") as f:
                return f.read(2) == b"#!"
        except OSError:
            return True              # unreadable: scan so the read error shows as a hit
    return False


def code_hits(root: Path, rules: dict) -> tuple[list[dict], int, list[str]]:
    pats = [(r["id"], re.compile(r["regex"], re.I), r["why"]) for r in rules["code_patterns"]]
    exts, skip = set(rules["scan_suffixes"]), set(rules["skip_dirs"])
    excluded = set(rules["excluded_paths"])
    hits: list[dict] = []
    scanned = 0
    for sub in rules["scan_roots"]:
        base = root / sub
        if not base.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if d not in skip]
            for fn in filenames:
                p = Path(dirpath) / fn
                rel = p.relative_to(root).as_posix()
                if rel in excluded or not _scannable(p, fn, exts):
                    continue
                try:
                    if p.stat().st_size > rules["max_file_bytes"]:
                        hits.append({"kind": "code", "file": rel, "rule": "size", "why": "file too large to scan"})
                        continue
                    text = p.read_text(encoding="utf-8", errors="replace")
                except OSError as exc:
                    hits.append({"kind": "code", "file": rel, "rule": "read", "why": str(exc)})
                    continue
                scanned += 1
                for n, line in enumerate(text.splitlines(), 1):
                    for pid, rx, why in pats:
                        if rx.search(line):
                            hits.append({"kind": "code", "file": rel, "line": n, "rule": pid, "why": why})
    return hits, scanned, sorted(excluded)


# ---- runner environment ------------------------------------------------------------------------
def runner_env(rules: dict, environ: dict | None = None) -> dict:
    names = rules["publish_credential_env"]
    environ = dict(os.environ if environ is None else environ)
    present = sorted(n for n in names if n in environ)
    fake = {n: "x" for n in names} | {"PATH": "/usr/bin"}
    child, _report = envsafe.clean_env(fake)
    survive = sorted(n for n in names if n in child)
    return {"present_in_environment": present, "survive_clean_env": survive,
            "checked_names": len(names)}


def scan(root: Path | None = None, *, environ: dict | None = None) -> dict:
    root = Path(root) if root else paths.engine_root()
    rules = load_rules()
    tree, errors = cli_tree(root / "03-pipelines")
    ch = cli_hits(tree, rules)
    ph, scanned, excluded = code_hits(root, rules)
    renv = runner_env(rules, environ)
    hits = ch + ph
    renv["ok"] = not renv["survive_clean_env"]
    if not renv["ok"]:
        renv["gap"] = ("envsafe.clean_env lets these names through to child processes: its credential pattern needs "
                       "TOKEN, REFRESH, BEARER and CREDENTIAL (a one-line change in _lib/envsafe.py, owned by P01)")
    renv["parent_note"] = "present_in_environment is information: the parent shell may hold general keys; children get clean_env"
    return {"clean": not hits, "ok": (not hits) and renv["ok"], "complete": not errors, "hits": hits, "cli_commands": len(tree),
            "cli_errors": errors, "files_scanned": scanned, "excluded": excluded, "runner_env": renv,
            "roots": rules["scan_roots"]}
