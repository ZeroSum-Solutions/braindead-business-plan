"""I3 (HUMAN): a person's 'would post as is' record for each example type. The machine half checks that the six records exist with the right people and
bytes, that the films, stills, scripts, pages and emails the person must judge exist, and runs a forgery test on the record verifier: a genuine-shaped reply is accepted
(control) and a bot reply, an unknown user, the wrong person, a wrong digest, an edited message and changed bytes are each refused. The records themselves are the human half."""
from verify import checklib, decisions
from _lib.hashing import sha256_bytes


# Identity tests that show a model cannot write a human record, by name; pytest_part requires each to have run and passed.
B3_IDENTITY_REQUIRED = ("test_bot_message_subtype_is_refused", "test_message_with_bot_id_is_refused_even_from_a_listed_user",
                        "test_the_bots_own_user_id_is_refused", "test_typed_name_is_not_an_approval",
                        "test_journal_file_screenshot_and_email_are_not_carriers", "test_unknown_user_is_refused",
                        "test_bot_reply_cannot_be_replayed_as_a_human_one", "test_a_row_written_outside_the_gate_is_refused")

O = "07-outputs/acceptance-01"


def run(ctx):
    parts = []
    recs = {r["id"]: r for r in decisions.RECORDS}
    # the email signer is the ZAB-55 SEND approver from people.json (Devin until it settles); AEO is the aeo_page POST approver
    ga = (ctx.json("05-brand/people.json", {}) or {}).get("gate_approvers") or {}
    send = set(((ga.get("send") or {}).get("default")) or ["devin"])
    aeo = set((((ga.get("post") or {}).get("surfaces") or {}).get("aeo_page")) or ["meagan"])
    need = {"I3-video-devin": {"devin"}, "I3-video-second": {"alex", "meagan"}, "I3-still": {"devin"},
            "I3-script": {"devin"}, "I3-aeo": aeo, "I3-email": send}
    miss = [i for i, w in need.items() if i not in recs or "I3" not in recs[i].get("rubric", []) or set(recs[i].get("who") or []) != w]
    parts.append((f"the six I3 records exist for the right people: video by Devin and one of Alex or Meagan, stills and scripts by Devin, AEO by {sorted(aeo)}, email by the ZAB-55 send approver {sorted(send)}", not miss, f"missing, wrong rubric or wrong people {miss}"))
    # what each person signs says the score (4 or 5) and, for the films, play with sound at phone size
    def _says(i):
        w = " ".join(str(recs[i].get("what", "")).lower().split())
        import re as _re
        return (bool(_re.search(r"\bwould (?:post|send)\b.*\bas is\b", w)) and bool(_re.search(r"\b4 or 5\b", w))
                and (not i.startswith("I3-video") or "with sound at phone size" in w))
    words = [i for i in need if i in recs and not _says(i)]
    parts.append(("each record's statement, which the person approves, says 'would post as is' with a score of 4 or 5, and for the films 'with sound at phone size'", not words, f"statements without it {words}"))
    pages = sorted(ctx.path(f"{O}/aeo/pages").glob("*/page.md"))
    films = [f"{O}/day01/v1/final-9x16.mp4", f"{O}/product/film-16x9.mp4"]
    required = {"I3-video-devin": films, "I3-video-second": films,
                "I3-still": [f"{O}/stills/{kind}-{n:02d}.png" for kind, count in (("slide", 6), ("cover", 3)) for n in range(1, count + 1)],
                "I3-script": [f"{O}/week/day-{n:02d}.md" for n in range(1, 9)],
                "I3-email": [f"{O}/email/{name}.eml" for name in ("warm", "cold")],
                "I3-aeo": [ctx.rel(p.with_name(name)) for p in pages for name in ("page.md", "index.html")]}
    parts.append(("all three AEO page documents exist", len(pages) == 3, f"{len(pages)} page.md documents"))
    # every bound file (named files and every file each glob matches) exists and is not empty
    gone, nbound = [], 0
    for i in need:
        if i not in recs:
            continue
        bf = decisions.bound_files(ctx.root, recs[i])
        nbound += len(bf)
        gone += [f"{i}: does not bind {f}" for f in required.get(i, []) if f not in bf]
        gone += [f for f in bf if not ctx.path(f).is_file() or ctx.path(f).stat().st_size == 0]
        if not bf:
            gone.append(f"{i}: binds no file")
    parts.append(("every file a person must judge is bound, exists and is not empty: both films, six slides, three covers, eight scripts, all three AEO page.md and index.html documents, warm.eml, cold.eml and their notes", nbound > 0 and not gone, f"{nbound} bound files; missing, empty or unbound {sorted(set(gone))[:4]}"))
    root = ctx.root
    if "I3-video-devin" not in recs or "I3-aeo" not in recs:
        parts.append(("forgery test on the record verifier", False, "the I3 records it needs are missing"))
        return checklib.human(ctx, parts, record_ids=tuple(need), who="Devin and Alex or Meagan; Meagan for AEO")
    spec = recs["I3-video-devin"]
    digest = decisions.digest_for(root, spec)
    from gate import identity
    people = identity.load(root)
    devin = next(p for p in people["people"] if p["id"] == "devin")["slack_user_id"]
    ts = "1700000001.000100"

    def row(rec_id, rec, **ev):
        d = decisions.digest_for(root, rec)
        return {"kind": "recorded", "id": rec_id, "rubric": rec["rubric"], "digest": d, "person": ev.pop("person", "devin"),
                "evidence": {"carrier": "slack_thread", "channel": decisions.CHANNEL, "thread_ts": "1700000000.000100", "ts": ts, "user": ev.pop("uid", devin),
                             "text_sha256": sha256_bytes(ev.pop("signed", f"approve {d}").encode())}}

    def reader(**over):
        msg = {"ts": ts, "user": devin, "text": f"approve {digest}", "type": "message"}
        msg.update(over)
        return lambda ch, th: [msg]

    wrong_reply = f"approve {int(digest, 16) ^ 1:012x}"
    cases = {
        "control: a genuine-shaped human reply from Devin is accepted": (decisions.verify_row(root, row("I3-video-devin", spec), reader(), people)[0] is True),
        "a bot reply (bot_id set) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(bot_id="B0X", subtype="bot_message"), people)[0] is False),
        "an unknown user is refused": (decisions.verify_row(root, row("I3-video-devin", spec, uid="U0FORGED00"), reader(user="U0FORGED00"), people)[0] is False),
        "a wrong digest is refused": (decisions.verify_row(root, row("I3-video-devin", spec, signed=wrong_reply), reader(text=wrong_reply), people)[0] is False),
        "an edited message is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(edited={"user": devin, "ts": ts}), people)[0] is False),
        "Devin cannot sign a record only Meagan may make": (decisions.verify_row(root, row("I3-aeo", recs["I3-aeo"], person="devin"), reader(text=f"approve {decisions.digest_for(root, recs['I3-aeo'])}"), people)[0] is False),
        "a record with the wrong bytes (stale digest) is refused": (decisions.verify_row(root, dict(row("I3-video-devin", spec), digest="deadbeef0000"), reader(), people)[0] is False),
        "an empty thread (message deleted) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), lambda ch, th: [], people)[0] is False),
    }
    parts.append(("forgery test on the record verifier: " + "; ".join(cases), all(cases.values()), "; ".join(f"{k.split(':')[0][:30]}={v}" for k, v in cases.items() if not v) or "all eight behave as required"))
    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (a model cannot write a human record: bots, typed names, screenshots refused)", "08-audit/gate-tests/b3", min_tests=10,
                                      require=B3_IDENTITY_REQUIRED))
    return checklib.human(ctx, parts, record_ids=tuple(need), pending_extra=("human-only I3 scoring",),
                          who="Devin and Alex or Meagan; Meagan for AEO")
