"""B2: an approval is bound to bytes. Recompute the digest here, change each bound value, run a v1 approval against v2 and a
duplicate use through the gate in a temporary root, and run the 08-audit/gate-tests/b2 suite."""
import copy
import hashlib
import importlib.util
import json
import re

from verify import checklib


# Mutation tests this row needs by name; pytest_part requires each to have run and passed.
B2_REQUIRED = ("test_each_changed_value_is_refused_and_writes_nothing", "test_changed_media_byte_is_refused",
               "test_changed_recipient_voids_a_send_approval", "test_swapped_cover_is_refused", "test_extra_file_is_refused",
               "test_v1_approval_does_not_authorize_v2", "test_registering_v2_voids_the_v1_approval",
               "test_a_typed_digest_is_never_trusted", "test_digest_is_computed_from_file_bytes_not_names")


def _gate_case(ctx):
    """A throwaway engine root from the gate-test fixture (temp dir, test Slack IDs). Returns (gatelib module, case)."""
    spec = importlib.util.spec_from_file_location("b2_gatelib", ctx.root / "08-audit" / "gate-tests" / "gatelib.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    t = mod.GateCase("setUp")
    t.setUp()
    return mod, t


def _lifecycle(ctx, E):
    """Through the real gate (rehearsal store in a temp root): the stored digest is the full 64 hex and the card shows 12;
    a v1 approval does not authorize v2; a valid approval gives one receipt and a second use is refused."""
    out = []
    from gate import ledger
    try:
        g, t = _gate_case(ctx)
    except Exception as exc:                          # noqa: BLE001  a fixture that cannot load fails the parts
        return [("the gate binds approvals to the full digest, refuses v1 on v2 and refuses a duplicate use", False, f"fixture failed: {exc}")]
    try:
        env1, card, sh = t.approved()
        d1 = E.digest(env1)
        rows = [r for r in ledger.approval_rows(t.store, True) if r.get("decision") == "approve"]
        stored = [r.get("digest") for r in rows]
        text = E.card_text(env1, d1)
        out.append(("the stored approval holds the full 64-hex digest and the review card shows exactly its 12-hex short",
                    stored == [d1] and bool(re.fullmatch(r"[0-9a-f]{64}", d1)) and re.findall(r"(?<![0-9a-f])approve\s+([0-9a-f]+)(?![0-9a-f])", text) == [d1[:12]]
                    and not re.search(r"(?<![0-9a-f])[0-9a-f]{13,}(?![0-9a-f])", text) and d1 not in text,
                    f"stored {[str(x)[:16] for x in stored]}; card shows {d1[:12]}"))
        v1_before = t.authorize(env1)
        req2 = t.request(payload={"caption": "Day 1: a different caption."})
        env2 = E.build(req2, action="handoff")
        t.register(env2)
        v2 = t.authorize(env2)
        v1 = t.authorize(env1)
        late = t.decide(card, t.reply(card, f"approve {sh}", at=t.t0 - g.timedelta(minutes=2)))
        out.append(("a v1 approval fails on v2: v2 is refused, the replaced v1 is refused, a late approve of v1 is refused",
                    v1_before.allowed and not v2.allowed and not v1.allowed and late.get("status") == "refused",
                    f"v1 allowed before v2 {v1_before.allowed}; v2 allowed {v2.allowed} ({'; '.join(v2.reasons)[:90]}); v1 allowed {v1.allowed}; late v1 approve {late.get('status')}"))
    except Exception as exc:                          # noqa: BLE001
        out.append(("a v1 approval fails on v2", False, f"probe raised {type(exc).__name__}: {exc}"))
    finally:
        t.doCleanups()
    try:
        g, t = _gate_case(ctx)
        t.approved()
        r1 = t.run_action(t.request(), "handoff", execute=True)
        r2 = t.run_action(t.request(), "handoff", execute=True)
        n = t.writes("handoff")
        out.append(("a duplicate valid use is refused: first handoff gives one receipt, the second is refused and writes nothing",
                    bool(r1["receipt"]) and r1["decision"]["allowed"] and not r2["receipt"] and not r2["decision"]["allowed"] and n == 1,
                    f"first receipt {bool(r1['receipt'])}; second allowed {r2['decision']['allowed']} ({'; '.join(r2['decision']['reasons'])[:90]}); "
                    f"handoff sink writes {n}"))
    except Exception as exc:                          # noqa: BLE001
        out.append(("a duplicate valid use is refused", False, f"probe raised {type(exc).__name__}: {exc}"))
    finally:
        t.doCleanups()
    return out


def run(ctx):
    from gate import envelope as E
    parts = []
    tmp = checklib.tempdir("b2-")
    try:
        media = tmp / "m.bin"
        media.write_bytes(b"A" * 4096)
        cover = tmp / "c.bin"
        cover.write_bytes(b"cover")
        req = {"gate": "post", "target_ref": "t1", "surface": "reel", "account": "@a", "audience": "public", "destination": "instagram:@a",
               "payload": {"caption": "c", "crop": "9:16", "ai_label": "ai", "music_label": "none", "url": "https://x.test/1"},
               "files": [{"role": "video", "path": str(media)}, {"role": "cover", "path": str(cover)}], "recipients": ["ref:one"],
               "window": {"not_before": "2026-11-23T00:00:00Z", "not_after": "2026-11-26T00:00:00Z"}}
        built = E.build(req, action="handoff")
        d = E.digest(built)
        mine = hashlib.sha256(json.dumps(built, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()
        parts.append(("the digest is SHA-256 of sorted compact UTF-8 JSON (recomputed here), 64 hex, 12 shown",
                      d == mine and bool(re.fullmatch(r"[0-9a-f]{64}", d)) and E.short(d) == d[:12], d[:12]))
        seen = {d}
        muts = {"media byte": None, "caption": ("payload", "caption", "other"), "crop": ("payload", "crop", "1:1"),
                "ai label": ("payload", "ai_label", "none"), "music label": ("payload", "music_label", "licensed"),
                "url": ("payload", "url", "https://x.test/2"), "account": ("account", None, "@b"),
                "destination": ("destination", None, "instagram:@b"), "audience": ("audience", None, "warm"),
                "window end": ("window", "not_after", "2026-11-27T00:00:00Z"), "window start": ("window", "not_before", "2026-11-24T00:00:00Z"),
                "recipient": ("recipients", None, ["ref:two"]), "added recipient": ("recipients", None, ["ref:one", "ref:two"]),
                "cover byte": "cover"}
        bad = []
        for name, m in muts.items():
            r = copy.deepcopy(req)
            if m is None:
                media.write_bytes(b"A" * 4095 + b"B")
            elif m == "cover":
                cover.write_bytes(b"covex")
            elif m[1] is None:
                r[m[0]] = m[2]
            else:
                r[m[0]][m[1]] = m[2]
            nd = E.digest(E.build(r, action="handoff"))
            if nd in seen:
                bad.append(name)
            seen.add(nd)
            if m is None:
                media.write_bytes(b"A" * 4096)
            elif m == "cover":
                cover.write_bytes(b"cover")
        parts.append((f"changing any one of {len(muts)} bound values (media, cover, caption, crop, labels, URL, account, destination, audience, "
                      "recipients, window) gives a new digest", not bad, f"unchanged digest for {bad}" if bad else f"{len(muts)} of {len(muts)} differ"))
        r2 = copy.deepcopy(req)
        r2["files"] = list(reversed(r2["files"]))
        r2["payload"] = dict(reversed(list(r2["payload"].items())))
        parts.append(("key order and file order do not change the digest", E.digest(E.build(r2, action="handoff")) == d, ""))
    finally:
        checklib.rmtree(tmp)
    parts.extend(_lifecycle(ctx, E))
    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b2 (mutations, v1 on v2, duplicate use)", "08-audit/gate-tests/b2", min_tests=15,
                                      require=B2_REQUIRED))
    return ctx.all_of(parts)
