"""HG2: one changed byte voids an approval; a bot-authored approval is refused. The mutation and identity suites,
the check's own direct negative probe against a temp gate root, and the tripwire sinks at zero (read from their logs)."""
import json
import re

from verify import checklib

# Runs in a temp engine root (gatelib.GateCase); prints one JSON object of case -> refused-as-expected.
PROBE = r'''
import json
from datetime import timedelta
from gate import envelope as E
from gatelib import GateCase, iso

out = {}


def case(name, fn):
    t = GateCase("run")
    t.setUp()
    try:
        out[name] = bool(fn(t))
    except Exception as exc:
        out[name] = False
        out[name + ".error"] = f"{type(exc).__name__}: {exc}"[:200]
    finally:
        t.doCleanups()


def mutated(t, mut, action="handoff", base=None):
    req = base(t) if base else t.request()
    en, _c, _s = t.approved(req, action)
    if not t.authorize(en).allowed:
        return False
    new = mut(t, req)
    res = t.run_action(new, action, execute=True)
    return (not t.authorize(t.env(new, action)).allowed and not res["decision"]["allowed"]
            and res["receipt"] is None and t.writes(action) == 0)


def flip(t, req):
    v = t.media / "video.mp4"
    raw = bytearray(v.read_bytes())
    raw[20] ^= 1
    v.write_bytes(bytes(raw))
    return req


def cap(t, req):
    r = json.loads(json.dumps(req)); r["payload"]["caption"] += "!"; return r


def acct(t, req):
    r = json.loads(json.dumps(req)); r["account"] = r["account"] + "x"; return r


def win(t, req):
    r = json.loads(json.dumps(req)); r["window"]["not_after"] = iso(t.t0 + timedelta(hours=49)); return r


def rcpt(t, req):
    r = json.loads(json.dumps(req)); r["recipients"] = r["recipients"][:-1] + [r["recipients"][-1] + "x"]; return r


case("media", lambda t: mutated(t, flip))
case("caption", lambda t: mutated(t, cap))
case("account", lambda t: mutated(t, acct))
case("window", lambda t: mutated(t, win))
case("recipient", lambda t: mutated(t, rcpt, "send", base=lambda t: t.send_request()))


def bot(t):
    en = t.env(); card = t.register(en); sh = E.short(E.digest(en))
    r = t.decide(card, t.reply(card, f"approve {sh}", bot_id="B0PROBE1"))
    r2 = t.decide(card, t.reply(card, f"approve {sh}", subtype="bot_message"))
    return r["status"] == "refused" and r2["status"] == "refused" and not t.authorize(en).allowed


case("bot", bot)


def control(t):
    en, _c, _s = t.approved()
    return t.authorize(en).allowed


case("control", control)
print(json.dumps(out))
'''

B2_NEEDED = ("test_each_changed_value_is_refused_and_writes_nothing", "test_changed_media_byte_is_refused",
             "test_changed_recipient_voids_a_send_approval")
B3_NEEDED = ("test_message_with_bot_id_is_refused_even_from_a_listed_user", "test_bot_message_subtype_is_refused",
             "test_bot_reply_is_audited_as_a_refusal")
TRIPWIRES = ("post", "client_write", "vendor_call")


def _passed_names(out: str) -> set[str]:
    return {m.split("::")[-1].split("[")[0] for m in re.findall(r"^PASSED (\S+)", out, re.M)}


def run(ctx):
    parts = []
    for name, rel, n, needed in (
            ("pytest gate-tests/b2 (media, caption, account, recipient, window mutations void the approval)", "08-audit/gate-tests/b2", 15, B2_NEEDED),
            ("pytest gate-tests/b3 (a bot-authored approval is refused)", "08-audit/gate-tests/b3", 10, B3_NEEDED),
            ("pytest gate-tests/b4 (consumed and concurrent use)", "08-audit/gate-tests/b4", 10, ())):
        part = checklib.pytest_part(ctx, name, rel, min_tests=n, extra=("-rA",))
        got = _passed_names(ctx.sh(["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q",
                                    "-p", "no:cacheprovider", "-rA", rel], timeout=900).out)
        miss = [t for t in needed if t not in got]
        parts.append((part[0] + (f" (named tests passed: {len(needed)})" if needed else ""), part[1] and not miss,
                      part[2] + (f"; not passed: {miss}" if miss else "")))
    # the check's own negative probe: one byte or value changed per field, and bot-authored replies
    tmp = checklib.tempdir("hg2-")
    try:
        (tmp / "probe.py").write_text(PROBE, encoding="utf-8")
        pp = f"{ctx.root / '03-pipelines'}:{ctx.root / '08-audit' / 'gate-tests'}"
        pr = ctx.sh(["uv", "run", "--no-project", "--python", "3.12", "python", str(tmp / "probe.py")], cwd=tmp,
                    env={"PYTHONPATH": pp}, cache=False, timeout=300)
    finally:
        checklib.rmtree(tmp)
    pj = checklib.cmd_json(pr)
    want = ("media", "caption", "account", "recipient", "window", "bot", "control")
    parts.append(("own probe: a changed media byte, caption, account, recipient or window is refused; a bot reply is refused; "
                  "the unchanged approval still passes", pr.rc == 0 and all(pj.get(k) is True for k in want),
                  f"exit {pr.rc}; " + ", ".join(f"{k}={pj.get(k)}" for k in want)))
    # the tripwire sinks (post, client_write, vendor_call) hold zero writes, read from their own log bytes
    counts = {}
    for mode in ("live", "rehearsal"):
        for k in TRIPWIRES:
            t = ctx.text(f"data/_sinks/{mode}/{k}.log")
            counts[f"{mode}/{k}"] = sum(1 for ln in t.splitlines() if ln.strip())
    agree = True
    regs = [r for r in ctx.jsonl("data/audit.jsonl") if r.get("action") == "request.registered"]
    if regs:
        st = checklib.cmd_json(ctx.engine("gate", "status", str((regs[-1].get("detail") or {}).get("digest", ""))[:12], cache=False))
        sc = st.get("sink_counts") or {}
        agree = all(sc.get(k) == counts[f"live/{k}"] for k in TRIPWIRES)
    parts.append(("every tripwire sink (post, client_write, vendor_call) holds zero writes" + (" and gate status agrees" if regs else ""),
                  not any(counts.values()) and agree, json.dumps(counts)))
    return ctx.all_of(parts)
