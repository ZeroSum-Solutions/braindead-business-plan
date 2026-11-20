"""B5: the audit chain verifies; a planted break names the row; every gate decision is logged; spend over the cap is refused.

The check recomputes both audit chains from the raw bytes itself (canonical-JSON hash, prev_hash links from the genesis hash,
no blank or unterminated line) and requires `engine audit verify --both` to agree. On a temporary copy of data/ it plants an
edit at the first, middle and last row, a deleted row and a row re-hashed alone, and requires the CLI to fail and name the
first broken row that its own recompute names. In temporary roots it drives one refused and one allowed gate decision and
requires a gate.decision audit row for each, and asks the spend gate for 1000 USD (over the 10 USD monthly cap): exit nonzero,
refused on the cap so no approval can unlock it, nothing recorded, a refused spend.decision row. The control: a 0.01 USD dry
run is held for approval, not refused on the cap.
"""
import importlib.util
import json
import re
import shutil

from verify import checklib


# Chain and spend tests this row needs by name; pytest_part requires each to have run and passed.
B5_REQUIRED = ("test_a_planted_edit_breaks_verify_and_names_the_row", "test_an_edit_that_recomputes_the_hash_still_breaks_the_next_link",
               "test_a_deleted_middle_row_is_named", "test_every_allow_and_refusal_is_a_decision_row",
               "test_dollars_without_approval_are_refused", "test_over_the_monthly_cap_is_refused_even_with_an_approval",
               "test_package_cap_is_150_and_no_approval_raises_it", "test_weekly_cap_is_300", "test_every_spend_decision_is_audited",
               "test_the_spend_sink_count_equals_the_ledger_rows")

GENESIS = "0" * 64


def _chain(data: bytes):
    """(ok, first broken 1-based row or None, rows, head hash, message) recomputed from the raw bytes."""
    from _lib.hashing import sha256_json
    if data and not data.endswith(b"\n"):
        return False, None, 0, None, "unterminated last line"
    prev, n = GENESIS, 0
    for raw in data.split(b"\n")[:-1] if data else []:
        n += 1
        if not raw.strip():
            return False, n, n, None, f"row {n} is blank"
        try:
            row = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, ValueError):
            return False, n, n, None, f"row {n} is not JSON"
        if not isinstance(row, dict) or row.get("prev_hash") != prev:
            return False, n, n, None, f"row {n}: prev_hash does not link"
        if sha256_json({k: v for k, v in row.items() if k != "hash"}) != row.get("hash"):
            return False, n, n, None, f"row {n}: content does not match its hash"
        prev = row["hash"]
    return True, None, n, (prev if n else None), "intact"


def _named_row(text: str):
    m = re.search(r"\b(?:row|line) (\d+)\b", text or "")
    return int(m.group(1)) if m else None


def _gate_case(ctx):
    spec = importlib.util.spec_from_file_location("b5_gatelib", ctx.root / "08-audit" / "gate-tests" / "gatelib.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    t = mod.GateCase("setUp")
    t.setUp()
    return mod, t


def _plants(ctx, eng):
    """Plant breaks in a temporary copy of data/ and compare the CLI's verdict with the recompute."""
    src = ctx.path("data/audit.jsonl").read_bytes()
    lines = src.split(b"\n")[:-1]
    if len(lines) < 2:
        return [("planted breaks are caught and named", False, f"only {len(lines)} audit rows: too few to plant")]
    tmp = checklib.tempdir("b5-")
    out = []
    try:
        shutil.copytree(ctx.root / "data", tmp / "data",
                        ignore=shutil.ignore_patterns("*.sqlite", "*.sqlite-*", ".writer.lock", "_quarantine"))
        audit = tmp / "data" / "audit.jsonl"
        c0 = ctx.sh([eng, "--root", str(tmp), "audit", "verify"], cache=False)
        out.append(("the untouched copy of data/ verifies through the CLI (exit 0)", c0.rc == 0 and checklib.cmd_json(c0).get("ok") is True,
                    f"exit {c0.rc}; {str((checklib.cmd_json(c0).get('live') or {}).get('chain'))[:120]}"))
        last = len(lines) - 1
        plants = []
        for k in sorted({0, last // 2, last}):
            row = json.loads(lines[k])
            row["actor"] = f"{row.get('actor')}-planted"
            plants.append((f"edit row {k + 1}", lines[:k] + [json.dumps(row, ensure_ascii=False).encode()] + lines[k + 1:], k + 1))
        for k in sorted({0, last // 2}):
            if k < last:
                plants.append((f"delete row {k + 1}", lines[:k] + lines[k + 1:], k + 1))
                from _lib.hashing import sha256_json
                row = json.loads(lines[k])
                row["actor"] = f"{row.get('actor')}-rehashed"
                row["hash"] = sha256_json({kk: v for kk, v in row.items() if kk != "hash"})
                plants.append((f"re-hash row {k + 1} alone", lines[:k] + [json.dumps(row, ensure_ascii=False).encode()] + lines[k + 1:], k + 2))
        bad = []
        for label, new, want in plants:
            data = b"\n".join(new) + b"\n"
            if data == src:
                bad.append(f"{label}: the plant did not change the bytes")
                continue
            audit.write_bytes(data)
            mine = _chain(data)
            c = ctx.sh([eng, "--root", str(tmp), "audit", "verify"], cache=False)
            j = checklib.cmd_json(c)
            chain = str((j.get("live") or {}).get("chain") or c.out[-200:])
            got = _named_row(chain)
            if not (c.rc != 0 and j.get("ok") is not True and got == want and mine[1] == want and not mine[0]):
                bad.append(f"{label}: exit {c.rc}, CLI names row {got}, recompute names row {mine[1]}, expected row {want} ({chain[:90]})")
        audit.write_bytes(src)
        out.append((f"{len(plants)} planted breaks (edits at first, middle and last row, a deleted row, a row re-hashed alone) "
                    "each fail the CLI, which names the first broken row", not bad and bool(plants),
                    "; ".join(bad)[:400] or f"all {len(plants)} caught at the expected row"))
    except Exception as exc:                          # noqa: BLE001  a crash proves nothing: fail the part
        out.append(("planted breaks are caught and named", False, f"plant run raised {type(exc).__name__}: {exc}"))
    finally:
        checklib.rmtree(tmp)
    return out


def _decisions_logged(ctx):
    name = "every gate decision writes an audit row: one refused and one allowed decision each add a matching gate.decision row"
    try:
        _g, t = _gate_case(ctx)
    except Exception as exc:                          # noqa: BLE001
        return (name, False, f"fixture failed: {exc}")
    try:
        env = t.env()
        n0 = len(t.decisions())
        refused = t.authorize(env)
        rows1 = t.decisions()
        env2, _card, _sh = t.approved()
        n1 = len(t.decisions())
        allowed = t.authorize(env2)
        rows2 = t.decisions()
        ok_store, msg = t.store.verify_audit_chain(rehearsal=True)
        ok = (not refused.allowed and len(rows1) == n0 + 1 and rows1[-1]["detail"].get("allowed") is False
              and allowed.allowed and len(rows2) == n1 + 1 and rows2[-1]["detail"].get("allowed") is True and ok_store)
        det = (f"refused -> {len(rows1) - n0} row (allowed {rows1[-1]['detail'].get('allowed') if rows1 else None}); "
               f"allowed -> {len(rows2) - n1} row (allowed {rows2[-1]['detail'].get('allowed') if rows2 else None}); chain {msg}")
    except Exception as exc:                          # noqa: BLE001
        ok, det = False, f"probe raised {type(exc).__name__}: {exc}"
    finally:
        t.doCleanups()
    return (name, ok, det)


def _spend(ctx, eng):
    name = "spend over the cap is refused before any approval: 1000 USD to deepseek exits nonzero, records nothing and logs a refused spend.decision"
    budget = ctx.json("02-stack/budget.json", {}) or {}
    tmp = checklib.tempdir("b5-spend-")
    try:
        (tmp / "02-stack").mkdir()
        (tmp / "05-brand").mkdir()
        shutil.copy(ctx.root / "02-stack" / "budget.json", tmp / "02-stack" / "budget.json")
        shutil.copy(ctx.root / "05-brand" / "people.json", tmp / "05-brand" / "people.json")
        base = [eng, "--root", str(tmp), "gate", "spend", "--vendor", "deepseek", "--unit", "usd"]
        small = ctx.sh(base + ["--amount", "0.01", "--purpose", "b5 in-cap control (dry run)"], cache=False)
        big = ctx.sh(base + ["--amount", "1000", "--purpose", "b5 over-cap probe", "--execute"], cache=False)
        bj, sj = checklib.cmd_json(big), checklib.cmd_json(small)
        data = tmp / "data"
        spend_rows = [ln for ln in (data / "spend.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()] \
            if (data / "spend.jsonl").exists() else []
        sink_files = [p for p in (data / "_sinks").rglob("*") if p.is_file() and p.stat().st_size] if (data / "_sinks").exists() else []
        audit = [json.loads(ln) for ln in (data / "audit.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()] \
            if (data / "audit.jsonl").exists() else []
        refused_rows = [a for a in audit if a.get("action") == "spend.decision" and a["detail"].get("amount") == 1000
                        and a["detail"].get("allowed") is False and a["detail"].get("executed") is False]
        receipts = [a for a in audit if a.get("action") == "spend.receipt"]
        cap = (budget.get("caps") or {}).get("monthly_metered_usd")
        capped = any("cap" in str(r) for r in bj.get("reasons") or [])
        ok = (sj.get("needs_approval") is True and not any("cap" in str(r) for r in sj.get("reasons") or [])
              and big.rc != 0 and bj.get("allowed") is False and bj.get("needs_approval") is False and capped
              and not bj.get("executed")
              and not spend_rows and not sink_files and not receipts and len(refused_rows) == 1)
        det = (f"cap {cap} USD; 0.01 USD dry run asks for approval {sj.get('needs_approval')}; 1000 USD exit {big.rc}, "
               f"allowed {bj.get('allowed')}, an approval could fix it {bj.get('needs_approval')}, "
               f"reasons {str(bj.get('reasons'))[:120]}; spend rows {len(spend_rows)}, sink files {len(sink_files)}, "
               f"receipts {len(receipts)}, refused spend.decision rows {len(refused_rows)}")
    except Exception as exc:                          # noqa: BLE001
        ok, det = False, f"spend probe raised {type(exc).__name__}: {exc}"
    finally:
        checklib.rmtree(tmp)
    return (name, ok, det)


def run(ctx):
    from _lib.data import Store
    parts = []
    eng = str(ctx.root / "bin" / "engine")
    store = Store(ctx.root)
    both = ctx.engine("audit", "verify", "--both", cache=False)
    bj = checklib.cmd_json(both)
    for flag, key in ((False, "live"), (True, "rehearsal")):
        p = store.table_path("audit", flag)
        data = p.read_bytes() if p.exists() else b""
        ok, broken, n, head, msg = _chain(data)
        cli = bj.get(key) or {}
        agree = cli.get("chain_ok") is ok and cli.get("audit_rows", n) == n
        need_rows = n >= 1 if key == "live" else True
        parts.append((f"the {key} audit chain recomputed from its bytes is intact"
                      + (" and holds rows" if key == "live" else "") + ", and engine audit verify agrees",
                      ok and need_rows and agree and cli.get("cross_check") == [],
                      f"{ctx.rel(p)}: {n} rows, {msg}; CLI chain_ok {cli.get('chain_ok')}, rows {cli.get('audit_rows')}, "
                      f"cross_check {str(cli.get('cross_check'))[:80]}"))
        if key == "live":
            live_head = head
    parts.append(("engine audit verify --both exits 0 and reports ok, with the head hash the recompute gives",
                  both.rc == 0 and bj.get("ok") is True and bj.get("head_hash") == live_head,
                  f"exit {both.rc}; ok {bj.get('ok')}; head {str(bj.get('head_hash'))[:12]} vs recompute {str(live_head)[:12]}"))
    parts.extend(_plants(ctx, eng))
    parts.append(_decisions_logged(ctx))
    parts.append(_spend(ctx, eng))
    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b5 (chain, every decision logged, spend cap)",
                                      "08-audit/gate-tests/b5", min_tests=10, require=B5_REQUIRED))
    return ctx.all_of(parts)
