import unittest

from zs_aeo.stats import change_verdict, facts_accuracy, noise_band, wilson_interval

TOL = 5e-4  # hand values are rounded to 4 decimals


class Wilson(unittest.TestCase):
    def test_half_of_ten(self):
        # k=5, n=10, z=1.96. p=0.5, z^2=3.8416, denom=1+3.8416/10=1.38416.
        # centre=(0.5+3.8416/20)/1.38416=0.69208/1.38416=0.5.
        # half=1.96*sqrt(0.25/10+3.8416/400)/1.38416=1.96*sqrt(0.025+0.009604)/1.38416
        #     =1.96*0.186021/1.38416=0.364601/1.38416=0.26341.
        # low=0.5-0.26341=0.2366, high=0.5+0.26341=0.7634.
        lo, hi = wilson_interval(5, 10)
        self.assertAlmostEqual(lo, 0.2366, delta=TOL)
        self.assertAlmostEqual(hi, 0.7634, delta=TOL)

    def test_one_of_ten(self):
        # k=1, n=10. p=0.1, denom=1.38416.
        # centre=(0.1+0.19208)/1.38416=0.29208/1.38416=0.21101.
        # half=1.96*sqrt(0.09/10+0.009604)/1.38416=1.96*sqrt(0.018604)/1.38416
        #     =1.96*0.136397/1.38416=0.267338/1.38416=0.19315.
        # low=0.21101-0.19315=0.0179, high=0.21101+0.19315=0.4042.
        lo, hi = wilson_interval(1, 10)
        self.assertAlmostEqual(lo, 0.0179, delta=TOL)
        self.assertAlmostEqual(hi, 0.4042, delta=TOL)

    def test_zero_of_ten_edge(self):
        # k=0, n=10 (p=0). centre=(0+0.19208)/1.38416=0.13877.
        # half=1.96*sqrt(0+3.8416/400)/1.38416=1.96*0.098/1.38416=0.19208/1.38416=0.13877.
        # low=centre-half=0 (clamped against float error); high=0.27755. A zero rate still has an upper bound.
        lo, hi = wilson_interval(0, 10)
        self.assertEqual(lo, 0.0)
        self.assertAlmostEqual(hi, 0.2775, delta=TOL)

    def test_all_of_ten_edge(self):
        # k=n=10 mirrors k=0: low=1-0.27755=0.7225, high=1 (clamped).
        lo, hi = wilson_interval(10, 10)
        self.assertAlmostEqual(lo, 0.7225, delta=TOL)
        self.assertEqual(hi, 1.0)

    def test_no_samples_is_the_whole_range(self):
        self.assertEqual(wilson_interval(0, 0), (0.0, 1.0))

    def test_bad_counts_raise(self):
        for bad in ((-1, 5), (6, 5), (1, -1)):
            with self.assertRaises(ValueError):
                wilson_interval(*bad)

    def test_noise_band_fields(self):
        b = noise_band(5, 10)
        self.assertEqual((b["rate"], b["n"]), (0.5, 10))
        self.assertAlmostEqual(b["low"], 0.2366, delta=TOL)
        self.assertIsNone(noise_band(0, 0)["rate"])


class Verdict(unittest.TestCase):
    def test_small_change_is_noise(self):
        self.assertEqual(change_verdict((5, 10), (7, 10)), "within noise")

    def test_clear_rise_is_improved(self):
        # 0/20 -> high about 0.161; 18/20 -> low about 0.699. 0.699 > 0.161.
        self.assertEqual(change_verdict((0, 20), (18, 20)), "improved")

    def test_clear_drop_is_worse(self):
        self.assertEqual(change_verdict((18, 20), (0, 20)), "worse")

    def test_same_rate_is_noise(self):
        self.assertEqual(change_verdict((3, 12), (3, 12)), "within noise")

    def test_touching_intervals_are_noise(self):
        # z=2: 0/2 has high z^2/(n+z^2)=4/6; 8/8 has low n/(n+z^2)=8/12. Both are 2/3, so they only touch.
        self.assertEqual(change_verdict((0, 2), (8, 8), z=2), "within noise")
        self.assertEqual(change_verdict((8, 8), (0, 2), z=2), "within noise")

    def test_empty_run_is_noise(self):
        self.assertEqual(change_verdict((0, 0), (10, 10)), "within noise")


class Facts(unittest.TestCase):
    VERIFIED = {"phone": "(555) 123-4567", "city": "Los Angeles", "hours": ["9-5", "9am-5pm"]}

    def test_correct_wrong_unverified_not_stated(self):
        r = facts_accuracy({"phone": "555-123-4567", "city": "Pasadena", "founded": "2019"}, self.VERIFIED)
        self.assertEqual(r["correct"], ["phone"])
        self.assertEqual(r["wrong"], ["city"])
        self.assertEqual(r["unverified"], ["founded"])
        self.assertEqual(r["not_stated"], ["hours"])
        self.assertEqual((r["checked"], r["accuracy"]), (2, 0.5))

    def test_alternate_spelling_accepted(self):
        self.assertEqual(facts_accuracy({"hours": "9AM - 5PM"}, self.VERIFIED)["correct"], ["hours"])

    def test_price_decimal_is_kept(self):
        self.assertEqual(facts_accuracy({"price": "$19.99"}, {"price": "$1999"})["wrong"], ["price"])
        self.assertEqual(facts_accuracy({"price": "$1,999"}, {"price": "1,999"})["correct"], ["price"])

    def test_non_ascii_letters_are_kept(self):
        self.assertEqual(facts_accuracy({"city": "東京"}, {"city": "大阪"})["wrong"], ["city"])

    def test_unicode_encodings_match(self):
        # "Qu\u00e9bec" is one code point for e-acute; "Que\u0301bec" is e plus a combining accent.
        self.assertEqual(facts_accuracy({"city": "Que\u0301bec"}, {"city": "Qu\u00e9bec"})["correct"], ["city"])

    def test_nothing_checked_has_no_accuracy(self):
        r = facts_accuracy({"founded": "2019"}, self.VERIFIED)
        self.assertIsNone(r["accuracy"])
        self.assertEqual(r["wrong"], [])


if __name__ == "__main__":
    unittest.main()
