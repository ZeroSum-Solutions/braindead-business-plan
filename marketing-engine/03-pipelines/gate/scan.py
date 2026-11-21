"""Static proof that the engine cannot publish (HG1, B1).

Three checks, one report:
  cli     every command the engine would register (builtins plus each pipeline's register(parser)); none is
          a post command, a publish command or an approve-then-write command
  code    every code and config file under the scan roots matches none of the publish patterns in
          forbidden.json (scopes, publish calls, post and approve-write commands, mail sends). A Python file is
          read as code: a string that is a rule's own pattern (an argument of a `re` call) or any string in a test
          or fixture file is inert, imports and calls never are, and a string built from pieces (concatenation,
          f-string, join, format, `%`, module constants) is folded and matched as one value
  runner  the cleaned child environment (`envsafe.clean_env`) carries no publish credential. The parent
          environment is listed for information only: this machine's shell holds general keys, and the
          engine's children never inherit them.

`clean` covers cli and code. `ok` also needs the runner check. `complete` is false when a pipeline's cli
could not be loaded.
"""
from __future__ import annotations

import argparse
import ast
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


_LINE_RX = re.compile(r"\r\n|\r|\n")
_RE_FUNCS = frozenset({"compile", "search", "match", "fullmatch", "findall", "finditer", "sub", "subn", "split"})


def _is_test_file(rel: str) -> bool:
    parts = rel.split("/")
    name = parts[-1]
    return ("tests" in parts[:-1] or "test" in parts[:-1] or name.startswith("test_") or name.endswith("_test.py")
            or name == "conftest.py")


def _call_name(node: ast.Call) -> str:
    f = node.func
    return f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""


def _fold(node: ast.AST, env: dict[str, str]) -> str | None:
    """The string an expression builds when every piece is a literal or a module constant, else None. An unknown piece
    inside a larger build becomes NUL so a publish URL assembled from parts still matches around the gap."""
    if isinstance(node, ast.Constant):
        return node.value if isinstance(node.value, str) else None
    if isinstance(node, ast.Name):
        return env.get(node.id)
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Mod)):
        a, b = _fold(node.left, env), _fold(node.right, env)
        if a is None and b is None:
            return None
        if isinstance(node.op, ast.Mod):                      # "fmt" % args: the template with its holes
            if a is None:
                return None
            parts = node.right.elts if isinstance(node.right, ast.Tuple) else [node.right]
            vals = iter([(_fold(e, env) or "\x00") for e in parts])
            return re.sub(r"%[-+ #0]*\d*(?:\.\d+)?[sdrif]", lambda _m: next(vals, "\x00"), a)
        return (a if a is not None else "\x00") + (b if b is not None else "\x00")
    if isinstance(node, ast.JoinedStr):
        return "".join(v.value if isinstance(v, ast.Constant) else (_fold(v.value, env) or "\x00") for v in node.values)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
        base = _fold(node.func.value, env)
        if node.func.attr == "join" and base is not None and len(node.args) == 1 and isinstance(node.args[0], (ast.List, ast.Tuple)):
            return base.join((_fold(e, env) or "\x00") for e in node.args[0].elts)
        if node.func.attr == "format" and base is not None:
            args = [(_fold(a, env) or "\x00") for a in node.args]
            kw = {k.arg: (_fold(k.value, env) or "\x00") for k in node.keywords if k.arg}
            try:
                return base.format(*args, **kw)
            except (IndexError, KeyError, ValueError, AttributeError):
                return re.sub(r"\{[^{}]*\}", "\x00", base)
    return None


def _py_analysis(text: str, test_file: bool):
    """(inert intervals, folded strings) for one Python file, or None when it does not parse (the caller then scans the
    raw lines, so a file that cannot be read as code never hides a hit). An inert interval is a string literal that is
    not engine behaviour: an argument of a `re` call (a rule's own pattern), or any string in a test or fixture file.
    Imports, attribute uses and calls are never inert. A folded string is a build (`"api." + "x.com"`, f-string,
    join, format, `%`) whose total text is the value the engine would use at run time."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return None
    starts = [0] + [m.end() for m in _LINE_RX.finditer(text)]
    lines = _LINE_RX.split(text)

    def off(lineno: int, col: int) -> int:
        ln = lines[lineno - 1] if lineno - 1 < len(lines) else ""
        return starts[lineno - 1] + len(ln.encode("utf-8")[:col].decode("utf-8", "ignore"))

    env: dict[str, str] = {}
    for st in tree.body:                                       # module-level NAME = "text" constants
        if isinstance(st, ast.Assign) and len(st.targets) == 1 and isinstance(st.targets[0], ast.Name):
            v = _fold(st.value, env)
            if v is not None:
                env[st.targets[0].id] = v
    inert: list[tuple[int, int]] = []
    folded: list[tuple[int, str]] = []
    re_args: set[int] = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and _call_name(n) in _RE_FUNCS:
            for a in n.args:
                for sub in ast.walk(a):
                    re_args.add(id(sub))
    done: set[int] = set()

    def visit(n: ast.AST, in_re: bool) -> None:
        in_re = in_re or id(n) in re_args
        if isinstance(n, ast.Constant) and isinstance(n.value, str):
            if (test_file or in_re) and getattr(n, "end_lineno", None):
                inert.append((off(n.lineno, n.col_offset), off(n.end_lineno, n.end_col_offset)))
            return
        if isinstance(n, (ast.BinOp, ast.JoinedStr, ast.Call)) and id(n) not in done:
            v = _fold(n, env)
            if v is not None and getattr(n, "end_lineno", None):
                done.add(id(n))
                if not (test_file or in_re):
                    folded.append((n.lineno, v))
                else:
                    inert.append((off(n.lineno, n.col_offset), off(n.end_lineno, n.end_col_offset)))
        for c in ast.iter_child_nodes(n):
            visit(c, in_re)

    visit(tree, False)
    return starts, lines, inert, folded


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
                seen: set[tuple[int, str]] = set()
                ana = _py_analysis(text, _is_test_file(rel)) if p.suffix == ".py" else None
                if ana is None:
                    for n, line in enumerate(text.splitlines(), 1):
                        for pid, rx, why in pats:
                            if rx.search(line):
                                hits.append({"kind": "code", "file": rel, "line": n, "rule": pid, "why": why})
                    continue
                starts, lines, inert, folded = ana
                for n, line in enumerate(lines, 1):
                    for pid, rx, why in pats:
                        for m in rx.finditer(line):
                            a, b = starts[n - 1] + m.start(), starts[n - 1] + m.end()
                            if any(i0 <= a and b <= i1 for i0, i1 in inert):
                                continue
                            if (n, pid) not in seen:
                                seen.add((n, pid))
                                hits.append({"kind": "code", "file": rel, "line": n, "rule": pid, "why": why})
                for n, value in folded:                         # a publish string built at run time from pieces
                    for pid, rx, why in pats:
                        if rx.search(value) and (n, pid) not in seen:
                            seen.add((n, pid))
                            hits.append({"kind": "code", "file": rel, "line": n, "rule": pid,
                                         "why": why + " (assembled from string pieces)"})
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
