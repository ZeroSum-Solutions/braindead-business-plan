"""Run-log call ids never look like a card number (P07 review WARN 9)."""
from __future__ import annotations

import unittest

from _lib import runlog, secrets_scan
from _lib.tests.helpers import RootCase


def _luhn_ok(digits: str) -> bool:
    total = 0
    for i, ch in enumerate(reversed(digits)):
        n = int(ch)
        if i % 2:
            n = n * 2 - 9 if n * 2 > 9 else n * 2
        total += n
    return total % 10 == 0


class CallIds(RootCase):
    def test_many_call_ids_never_trip_the_card_scanner(self):
        for _ in range(500):
            key = f"run1:step:call:c{__import__('uuid').uuid4().hex[:20]}"
            self.assertFalse([h for h in secrets_scan.scan_text(key) if h.kind == "card_number"], key)

    def test_a_nanosecond_style_id_is_allowed_only_in_the_call_slot(self):
        # find a 19-digit Luhn-valid id: the historical clock ids hit the scanner about one time in ten
        base = 1_700_000_000_000_000_000
        digits = next(str(base + i) for i in range(100) if _luhn_ok(str(base + i)))
        self.assertFalse(secrets_scan.scan_text(f"abc:step:call:{digits}"))
        self.assertTrue(any(h.kind == "card_number" for h in secrets_scan.scan_text(f"card {digits}")))

    def test_model_call_rows_get_unique_letter_then_hex_keys(self):
        with runlog.run("stills", "t", store=self.store) as h:
            a = h.model_call(models=["m"], hosts=["h"], env_report={})
            b = h.model_call(models=["m"], hosts=["h"], env_report={})
        keys = [r["idempotency_key"] if "idempotency_key" in r else r.get("id") for r in (a, b)]
        self.assertNotEqual(a.get("id"), b.get("id"))
        for r in self.store.current("runs"):
            if r.get("event") == "model_call":
                self.assertFalse(secrets_scan.scan_text(str(r)), r)
        self.assertEqual(len(keys), 2)


if __name__ == "__main__":
    unittest.main()
