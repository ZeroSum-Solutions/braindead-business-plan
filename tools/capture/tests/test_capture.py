"""The shared capture: planning, what a capture holds, top-ups, age, and where it may be written. No browser."""
import json
import os
import sys
import tempfile
import types
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_capture import AUDIT_NEEDS, Capture, Missing, capture, ensure, plan  # noqa: E402
from zs_capture.capture import gaps, slug  # noqa: E402

A, B = "https://z.example/", "https://z.example/about"


class FakeBrowser:
    """Stands in for capture.mjs: writes the files a job asks for and counts the loads."""

    def __init__(self, fail=()):
        self.jobs, self.fail = [], set(fail)

    def __call__(self, job):
        self.jobs.append(job)
        pages = []
        for url in job["pages"]:
            views, first = [], True
            d = os.path.join(job["out"], job["slugs"][url])
            os.makedirs(d, exist_ok=True)
            for name, size in job["viewports"].items():
                v = {"viewport": name, "size": size, "requested": url}
                if (url, name) in self.fail:
                    v["error"] = "timeout"
                else:
                    v.update(final_url=url, status=200)
                    for need in job["collect"]:
                        if need == "html" and not first:
                            continue
                        if need == "screenshots":
                            v[need] = {"fold": f"{job['slugs'][url]}/fold-{name}.png", "full": f"{job['slugs'][url]}/full-{name}.png"}
                            continue
                        if need == "timing":
                            v[need] = {"ttfb": 10}
                            continue
                        ext = "json" if need in ("layout", "network") else "html"
                        rel = f"{job['slugs'][url]}/{'response' if need == 'html' else need + '-' + name}.{ext}"
                        with open(os.path.join(job["out"], rel), "w") as f:
                            f.write(json.dumps({"elements": [], "viewport": size}) if need == "layout" else "[]" if need == "network" else "<html>x</html>")
                        v[need] = rel
                first = False
                views.append(v)
            pages.append({"url": url, "views": views})
        loads = sum(len(job["viewports"]) for _ in job["pages"])
        return types.SimpleNamespace(stdout=json.dumps({"pages": pages, "stats": {"page_loads": loads, "requests": 5 * loads, "bytes": 100, "blocked_writes": 0, "seconds": 1.0}}), stderr="")


class Plan(unittest.TestCase):
    def test_union_of_needs_and_sizes(self):
        p = plan(["ui", "sec"])
        self.assertEqual(set(p["needs"]), AUDIT_NEEDS["ui"]["needs"] | AUDIT_NEEDS["sec"]["needs"])
        self.assertEqual(list(p["viewports"]), ["phone", "tablet", "desktop"])
        self.assertEqual(p["separate_loads_per_page"], 4, "ui alone loads 3 sizes, sec 1")

    def test_unknown_audit_is_an_error(self):
        with self.assertRaises(ValueError):
            plan(["ui", "nope"])

    def test_every_audit_names_known_needs_and_sizes(self):
        from zs_capture import NEEDS, VIEWPORTS
        for name, spec in AUDIT_NEEDS.items():
            self.assertTrue(spec["needs"] <= set(NEEDS), name)
            self.assertTrue(spec["viewports"] and spec["viewports"] <= set(VIEWPORTS), name)


class Shared(unittest.TestCase):
    def test_one_capture_serves_two_audits_and_counts_what_it_saved(self):
        with tempfile.TemporaryDirectory() as out:
            br = FakeBrowser()
            cap = capture([A, B, A], ["ui", "sec"], out=out, run=br, now=1000)
            self.assertEqual(list(cap.pages), [A, B], "a page named twice is captured once")
            run = cap.data["runs"][0]
            self.assertEqual(run["page_loads"], 6)
            self.assertEqual((run["loads_if_each_audit_crawled_alone"], run["loads_saved"]), (8, 2))
            for audit in ("ui", "sec"):
                ensure(Capture.load(out), audit)
            self.assertIn("x", cap.read(A, "desktop", "rendered"))
            self.assertEqual(cap.read(A, "phone", "layout")["viewport"], [390, 844])

    def test_a_capture_made_for_one_audit_is_not_enough_for_a_deeper_one(self):
        with tempfile.TemporaryDirectory() as out:
            cap = capture([A], ["sec"], out=out, run=FakeBrowser(), now=1000)
            with self.assertRaises(Missing) as e:
                ensure(cap, "ui")
            self.assertTrue(any("phone" in g for g in e.exception.gaps), e.exception.gaps)
            with self.assertRaises(Missing):
                cap.read(A, "desktop", "layout")

    def test_top_up_loads_only_what_is_missing(self):
        with tempfile.TemporaryDirectory() as out:
            cap = capture([A], ["sec"], out=out, run=FakeBrowser(), now=1000)
            br = FakeBrowser()
            cap = capture([A, B], ["sec"], into=cap, run=br, now=2000)
            self.assertEqual([j["pages"] for j in br.jobs], [[B]], "the page already held is not loaded again")
            br = FakeBrowser()
            cap = capture([A, B], ["ui"], into=cap, run=br, now=3000)
            ensure(cap, "ui")
            ensure(cap, "sec")
            self.assertEqual(sum(len(j["viewports"]) * len(j["pages"]) for j in br.jobs), 6, "ui needs data sec did not collect at every size")
            self.assertTrue(cap.data["runs"][-1]["top_up"])

    def test_a_view_that_failed_is_a_gap_not_a_pass(self):
        with tempfile.TemporaryDirectory() as out:
            cap = capture([A], ["ui"], out=out, run=FakeBrowser(fail={(A, "tablet")}), now=1000)
            with self.assertRaises(Missing) as e:
                ensure(cap, "ui")
            self.assertIn("did not load", e.exception.gaps[0])

    def test_a_page_the_audit_asks_for_must_be_there(self):
        with tempfile.TemporaryDirectory() as out:
            cap = capture([A], ["sec"], out=out, run=FakeBrowser(), now=1000)
            self.assertEqual(gaps(cap, ["rendered"], ["desktop"], pages=[A, B]), [f"the page {B}"])


class Age(unittest.TestCase):
    def test_an_old_capture_is_refused_when_a_fresh_one_is_needed(self):
        with tempfile.TemporaryDirectory() as out:
            cap = capture([A], ["sec"], out=out, run=FakeBrowser(), now=1000)
            ensure(cap, "sec", max_age=600, now=1300)
            with self.assertRaises(Missing):
                ensure(cap, "sec", max_age=600, now=5000)

    def test_a_top_up_does_not_make_old_views_look_fresh(self):
        with tempfile.TemporaryDirectory() as out:
            cap = capture([A], ["sec"], out=out, run=FakeBrowser(), now=1000)
            cap = capture([A, B], ["sec"], into=cap, run=FakeBrowser(), now=9000)
            self.assertEqual(cap.age(now=9000), 8000)


class Storage(unittest.TestCase):
    def test_refuses_a_folder_inside_git(self):
        here = os.path.dirname(os.path.abspath(__file__))
        with self.assertRaises(ValueError) as e:
            capture([A], ["sec"], out=os.path.join(here, "cap"), run=FakeBrowser())
        self.assertIn("git", str(e.exception))
        self.assertFalse(os.path.exists(os.path.join(here, "cap")))

    def test_a_file_name_cannot_leave_the_capture(self):
        with tempfile.TemporaryDirectory() as out:
            cap = capture([A], ["sec"], out=out, run=FakeBrowser(), now=1000)
            cap.pages[A]["views"]["desktop"]["rendered"] = "../../etc/hosts"
            with self.assertRaises(ValueError):
                cap.read(A, "desktop", "rendered")

    def test_slugs_are_unique_and_safe(self):
        self.assertEqual(slug("https://z.example/"), "home")
        self.assertEqual(slug("https://z.example/a/b?x=1"), "a-b-x-1")
        self.assertEqual(slug("https://z.example/a_b", {"a-b"}), "a-b-2")

    def test_a_failed_browser_run_is_an_error(self):
        with tempfile.TemporaryDirectory() as out:
            with self.assertRaises(RuntimeError):
                capture([A], ["sec"], out=out, run=lambda j: types.SimpleNamespace(stdout="", stderr="no chrome"))


if __name__ == "__main__":
    unittest.main()
