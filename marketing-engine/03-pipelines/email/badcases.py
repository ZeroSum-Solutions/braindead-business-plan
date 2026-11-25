"""Planted bad drafts: each breaks one rule on purpose. `engine email lint` must fail every one, and name the rule.

A case is (name, expected failing rules, a function that takes a good draft source and returns .eml bytes).
`engine email bad-drafts` writes them to bad/ with an X-ZS-Expect-Fail header; `engine email proof` and the tests
check that lint fails each one and names the expected rule.
"""
from __future__ import annotations

import copy
import re

from . import eml


def _warm(src: dict) -> dict:
    return copy.deepcopy(src["warm"])


def _cold(src: dict) -> dict:
    return copy.deepcopy(src["cold"])


def _b(d: dict, footers: dict, expect: list[str]) -> bytes:
    d = {**d, "expect_fail": expect}
    return eml.build(d, footers)


def _patch(raw: bytes, old: str, new: str) -> bytes:
    s = raw.decode("utf-8")
    assert old in s, f"badcase patch target missing: {old!r}"
    return s.replace(old, new, 1).encode("utf-8")


def _expect(raw: bytes, rules: list[str]) -> bytes:
    return _patch(raw, "X-ZS-Fixture: true\n", "X-ZS-Fixture: true\nX-ZS-Expect-Fail: " + ", ".join(rules) + "\n")


def cases(src: dict, footers: dict) -> list[tuple[str, list[str], bytes]]:
    out: list[tuple[str, list[str], bytes]] = []

    def add(name: str, rules: list[str], raw: bytes) -> None:
        out.append((name, rules, raw))

    # E01 html
    w = _warm(src)
    raw = eml.build(w, footers)
    html = ("MIME-Version: 1.0\nContent-Type: multipart/alternative; boundary=\"b1\"\n\n--b1\nContent-Type: text/plain; charset=utf-8\n\nHi Sam, see below.\n\n"
            "--b1\nContent-Type: text/html; charset=utf-8\n\n<html><body><p>Hi Sam,</p><img src=\"https://t.example/p.gif\"></body></html>\n--b1--\n")
    head = raw.decode().split("\n\n", 1)[0]
    head = re.sub(r"^(MIME-Version|Content-Type|Content-Transfer-Encoding):.*\n", "", head + "\n", flags=re.M)
    add("bad-html-pixel", ["E01"], _expect((head + html).encode(), ["E01"]))
    # E02 unnamed sender
    d = _warm(src); d["from_name"] = "Zero Sum Team"
    d2 = copy.deepcopy(d); d2["from_name"] = "Devin"
    add("bad-unnamed-sender", ["E02"], _b(d2, footers, ["E02"]))
    # E03 two asks
    d = _warm(src); d["body"] = d["body"][:-1] + ["Do you know anyone starting a business who would want this? Could you also book a call with me this week?"]
    add("bad-two-asks", ["E03"], _b(d, footers, ["E03"]))
    d = _warm(src); d["body"] = d["body"][:-1] + ["I am not asking you for anything today."]
    add("bad-no-ask", ["E03"], _b(d, footers, ["E03"]))
    # E04 two links
    d = _warm(src); d["body"] = d["body"][:-1] + ["See https://example.com/a and https://example.com/b. Do you know anyone starting a business?"]
    add("bad-two-links", ["E04"], _b(d, footers, ["E04"]))
    # E05 no opt-out
    d = _warm(src)
    raw = eml.build(d, footers)
    add("bad-no-optout", ["E05"], _expect(_patch(raw, footers["warm"]["opt_out"] + "\n", ""), ["E05"]))
    # E06 no postal address on cold
    raw = eml.build(_cold(src), footers)
    add("bad-cold-no-address", ["E06"], _expect(_patch(raw, footers["cold"]["postal_address"]["value"] + "\n", ""), ["E06"]))
    # E07 long warm
    d = _warm(src); d["body"] = d["body"][:-1] + [" ".join(["We are building a thing for small businesses and we show the work in public every day."] * 8) + " Do you know anyone starting a business?"]
    add("bad-warm-too-long", ["E07"], _b(d, footers, ["E07"]))
    d = _cold(src); d["body"] = d["body"][:-1] + [" ".join(["Our team builds one place for a small studio with a site and a portfolio and booking."] * 4) + " Can I send you a two-line description?"]
    add("bad-cold-too-long", ["E07"], _b(d, footers, ["E07"]))
    # E08 promise
    d = _warm(src); d["body"] = d["body"][:1] + ["We guarantee you will get more clients in 30 days."] + d["body"][2:]
    add("bad-promise", ["E08"], _b(d, footers, ["E08"]))
    # E09 price
    d = _warm(src); d["body"] = d["body"][:1] + ["The founding price is $750 for the first three clients."] + d["body"][2:]
    add("bad-price", ["E09"], _b(d, footers, ["E09"]))
    # E10 no public source
    d = _cold(src); d["source"] = {"url": "http://localhost:8099/page", "quote": "A single cookie can take up to an hour to decorate"}
    add("bad-cold-no-source", ["E10"], _b(d, footers, ["E10"]))
    d = _cold(src); d["body"] = [d["body"][0], "We saw your studio online and thought it looks great.", *d["body"][2:]]
    add("bad-cold-first-line-no-url", ["E10"], _b(d, footers, ["E10"]))
    # E11 cold not blocked
    d = _cold(src); d["blocked_until"] = []
    add("bad-cold-not-blocked", ["E11"], _b(d, footers, ["E11"]))
    # E12 fake familiarity
    d = _cold(src); d["body"] = [d["body"][0], "Love your work, big fan. I came across your studio and hope you are well.", *d["body"][2:]]
    add("bad-fake-familiarity", ["E12"], _b(d, footers, ["E12"]))
    # E13 brand
    d = _warm(src); d["body"] = d["body"][:1] + ["Our game-changer will revolutionize how you work!"] + d["body"][2:]
    add("bad-brand-voice", ["E13"], _b(d, footers, ["E13"]))
    # E14 real address
    raw = eml.build(_warm(src), footers)
    add("bad-real-address", ["E14"], _expect(_patch(raw, "To: " + _warm(src)["to"], "To: someone@gmail.com"), ["E14"]))
    # E15 subject
    d = _warm(src); d["subject"] = "RE: URGENT FREE OFFER!!!"
    add("bad-subject", ["E15"], _b(d, footers, ["E15"]))
    # E16 warm without a relationship
    d = _warm(src); d["relationship"] = {"ref": "rel:fixture-warm-1", "text": "We met at a conference in Berlin"}
    add("bad-warm-relationship-not-stated", ["E16"], _b(d, footers, ["E16"]))
    return out
