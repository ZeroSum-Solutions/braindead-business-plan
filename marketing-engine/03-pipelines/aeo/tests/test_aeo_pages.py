"""Page parsing and build, lint on the real pages and on planted faults, claim parsing, claim-check merge."""
from __future__ import annotations

import argparse
import copy
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from _lib import paths
from aeo import claimcheck, lint, pagebuild

OUT = paths.DEFAULT_ROOT / "07-outputs" / "acceptance-01" / "aeo"
ORG = pagebuild.load_org()
PAGES = lint.page_dirs(OUT)


class RealPages(unittest.TestCase):
    def test_three_pages_and_all_lint(self):
        self.assertEqual(len(PAGES), 3)
        for d in PAGES:
            rep = lint.lint_page(d, out_root=OUT)
            self.assertTrue(rep["pass"], [c for c in rep["checks"] if not c["pass"]])

    def test_shape(self):
        for d in PAGES:
            page = pagebuild.parse((d / "page.md").read_text(encoding="utf-8"))
            self.assertGreaterEqual(len(page["sections"]), 3)
            for s in page["sections"]:
                self.assertTrue(s["q"].endswith("?"))
                self.assertTrue(40 <= pagebuild.words(s["answer"]) <= 60, (d.name, s["q"]))
            g = pagebuild.graph(page, ORG)
            types = {t for n in g["@graph"] for t in ([n["@type"]] if isinstance(n["@type"], str) else n["@type"])}
            self.assertTrue({"FAQPage", "Organization", "WebPage"} <= types)

    def test_prompt_17_is_one_of_the_pages(self):
        ids = {pagebuild.parse((d / "page.md").read_text(encoding="utf-8"))["meta"]["prompt_id"] for d in PAGES}
        self.assertIn("17", ids)

class TickMode(unittest.TestCase):
    """Strict mode (`--require-tick`) on isolated copies: what a person has or has not ticked in the shipped files must not decide
    whether these tests pass, so an unticked copy and a fully ticked copy are built here."""
    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.addCleanup(self._t.cleanup)
        self.out = Path(self._t.name)
        shutil.copytree(OUT / "evidence", self.out / "evidence")
        self.dir = self.out / "pages" / PAGES[0].name
        shutil.copytree(PAGES[0], self.dir)
        self.claims = self.dir / "claims.md"

    def set_ticks(self, tick: str | None):
        rows = []
        for line in self.claims.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
            if len(cells) >= 5 and cells[0] not in ("id", "") and not line.startswith("|---"):
                cells[4] = tick or "[ ]"
                line = "| " + " | ".join(cells) + " |"
            rows.append(line)
        self.claims.write_text("\n".join(rows) + "\n", encoding="utf-8")

    def test_unticked_claims_are_reported_not_hidden(self):
        self.set_ticks(None)
        rep = lint.lint_page(self.dir, out_root=self.out, require_tick=True)
        self.assertFalse(rep["pass"])
        self.assertGreater(rep["pending_ticks"], 0)
        self.assertEqual(rep["pending_ticks"], len(lint.parse_claims(self.claims.read_text(encoding="utf-8"))))

    def test_fully_ticked_claims_pass_strict_mode(self):
        self.set_ticks("[x] Meagan 2026-11-19")
        rep = lint.lint_page(self.dir, out_root=self.out, require_tick=True)
        self.assertEqual(rep["pending_ticks"], 0)
        self.assertEqual([c["check"] for c in rep["checks"] if not c["pass"]], [])

    def test_one_missing_tick_keeps_strict_mode_failing(self):
        self.set_ticks("[x] Meagan 2026-11-19")
        text = self.claims.read_text(encoding="utf-8")
        self.claims.write_text(text.replace("[x] Meagan 2026-11-19", "[ ]", 1), encoding="utf-8")
        rep = lint.lint_page(self.dir, out_root=self.out, require_tick=True)
        self.assertEqual(rep["pending_ticks"], 1)
        self.assertFalse(rep["pass"])


class Planted(unittest.TestCase):
    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.addCleanup(self._t.cleanup)
        self.out = Path(self._t.name)
        shutil.copytree(OUT / "evidence", self.out / "evidence")
        self.dir = self.out / "pages" / PAGES[0].name
        shutil.copytree(PAGES[0], self.dir)

    def failing(self) -> list[str]:
        rep = lint.lint_page(self.dir, out_root=self.out)
        return [c["check"] for c in rep["checks"] if not c["pass"]]

    def test_clean_copy_passes(self):
        self.assertEqual(self.failing(), [])

    def test_banned_phrase_fails(self):
        p = self.dir / "page.md"
        p.write_text(p.read_text(encoding="utf-8").replace("\n## ", "\nThis is a game-changing result.\n\n## ", 1), encoding="utf-8")
        self.assertTrue(self.failing())

    def test_heading_that_is_not_a_question_fails(self):
        p = self.dir / "page.md"
        s = p.read_text(encoding="utf-8")
        i = s.index("?\n", s.index("\n## "))
        p.write_text(s[:i] + s[i + 1:], encoding="utf-8")
        self.assertTrue(any("question" in c for c in self.failing()))

    def test_stale_html_fails(self):
        h = self.dir / "index.html"
        h.write_text(h.read_text(encoding="utf-8") + "\n<!-- edited -->", encoding="utf-8")
        self.assertTrue(any("index.html" in c for c in self.failing()))

    def test_changed_snapshot_fails(self):
        snap = sorted((self.out / "evidence").rglob("*.txt"))[0] if list((self.out / "evidence").rglob("*.txt")) else sorted((self.out / "evidence").rglob("*"))[0]
        snap.write_text(snap.read_text(encoding="utf-8", errors="ignore") + " altered", encoding="utf-8")
        self.assertTrue(any("snapshot" in c or "evidence" in c for c in self.failing()))

    def test_uncovered_sentence_fails(self):
        c = self.dir / "claims.md"
        lines = c.read_text(encoding="utf-8").splitlines()
        idx = next(i for i, ln in enumerate(lines) if ln.startswith("| C"))
        del lines[idx]
        c.write_text("\n".join(lines) + "\n", encoding="utf-8")
        self.assertTrue(self.failing())


class BannedWords(unittest.TestCase):
    def test_word_boundaries(self):
        rules = {"banned_phrases": ["ai-powered", "unlock"], "banned_patterns": [], "price_approved": False,
                 "price_patterns": [r"\$\s?\d"], "name_approved": False, "withheld_names": []}
        self.assertTrue(lint.banned_hits("Unlock more time.", rules))
        self.assertEqual(lint.banned_hits("We relock the door.", rules), [])
        self.assertEqual(lint.banned_hits("The padlocked gate.", rules), [])
        self.assertTrue(lint.banned_hits("It costs $99.", rules))
        rules["price_approved"] = True
        self.assertEqual(lint.banned_hits("It costs $99.", rules), [])


class Claims(unittest.TestCase):
    def test_parse_claims_and_tick(self):
        md = ("| id | claim | evidence | agent check | tick |\n|---|---|---|---|---|\n"
              "| C1 | A fact. | E1 | sol: supported | [x] Meagan 2026-11-20 |\n"
              "| C2 | Another. | E1, E2 | pending |  |\n")
        rows = lint.parse_claims(md)
        self.assertEqual([r["id"] for r in rows], ["C1", "C2"])
        self.assertTrue(rows[0]["ticked"])
        self.assertFalse(rows[1]["ticked"])
        self.assertEqual(rows[1]["evidence"], ["E1", "E2"])

    def test_tick_needs_name_and_date(self):
        for t in ("[x]", "[x] Meagan", "[ ] Meagan 2026-11-20", "ok"):
            self.assertFalse(lint.TICK_RE.match(t), t)

    def test_parse_evidence_strips_quote_marks(self):
        ev = lint.parse_evidence('## E1\n- url: https://x.test/\n- quote: "A quote here."\n- snapshot: s.txt\n')
        self.assertEqual(ev["E1"]["quote"], "A quote here.")

    def test_fingerprint_changes_with_wording_or_quote(self):
        c = {"claim": "A.", "evidence": [{"quote": "q"}]}
        a = claimcheck.fingerprint(c)
        self.assertEqual(a, claimcheck.fingerprint(copy.deepcopy(c)))
        self.assertNotEqual(a, claimcheck.fingerprint({"claim": "B.", "evidence": [{"quote": "q"}]}))
        self.assertNotEqual(a, claimcheck.fingerprint({"claim": "A.", "evidence": [{"quote": "r"}]}))

    def test_merge_marks_unsourced(self):
        page = {"slug": "p", "claims": [{"id": "C1", "claim": "A.", "evidence": [{"quote": "q"}]},
                                        {"id": "C2", "claim": "B.", "evidence": [{"quote": "q"}]},
                                        {"id": "C3", "claim": "C.", "evidence": [{"quote": "q"}]},
                                        {"id": "C4", "claim": "D.", "evidence": [{"quote": "q"}]}]}
        fp = {c["id"]: claimcheck.fingerprint(c) for c in page["claims"]}
        sol = {"p": {"model": "x", "verdicts": {"C1": {"verdict": "supported"}, "C2": {"verdict": "unsupported", "reason": "r"},
                                                "C3": {"verdict": "supported"}},
                      "fingerprints": {c["id"]: claimcheck.sol_fingerprint(c, claimcheck.SOL_PROMPT) for c in page["claims"]}}}
        jev = {fp["C1"]: 0.9, fp["C2"]: 0.9, fp["C3"]: 0.2}
        doc = claimcheck.merge([page], sol, jev)
        self.assertEqual(doc["pages"]["p"]["unsourced"], ["C2", "C3", "C4"])
        self.assertFalse(doc["totals"]["pass"])
        ok = claimcheck.merge([{"slug": "p", "claims": page["claims"][:1]}], sol, jev)
        self.assertTrue(ok["totals"]["pass"])

    def test_the_recorded_check_has_no_unsourced_claim(self):
        import json
        doc = json.loads((OUT / "claim-check.json").read_text(encoding="utf-8"))
        self.assertTrue(doc["totals"]["pass"])
        self.assertEqual(doc["totals"]["unsourced"], 0)
        pages = claimcheck.collect(OUT)
        jev = claimcheck.load_jev(OUT / "jev-answers.json")
        for p in pages:
            for c in p["claims"]:
                self.assertIn(claimcheck.fingerprint(c), jev, f"{p['slug']} {c['id']} has no Jev answer for its current wording")




def _custom_org() -> dict:
    org = copy.deepcopy(ORG)
    org["site"] = "https://custom-client.example"
    org["og_image"] = "https://custom-client.example/og.png"
    o = org["organization"]
    o.update({"@id": "https://custom-client.example/#organization", "name": "Custom Client Co", "url": "https://custom-client.example",
              "description": "Custom Client Co makes things.", "disambiguatingDescription": "Custom Client Co (custom-client.example) makes things."})
    o["logo"]["url"] = "https://custom-client.example/logo.png"
    o["address"]["addressLocality"] = "Springfield"
    org.pop("copy", None)
    for k in ("alternateName", "founder"):
        o.pop(k, None)
    return org


class OrgArgument(unittest.TestCase):
    """`--org <path>` swaps the Organization for one command; with no path the shipped org.json stays the default."""
    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.addCleanup(self._t.cleanup)
        self.dir = Path(self._t.name)
        self.org_file = self.dir / "o.json"
        self.org_file.write_text(json.dumps(_custom_org()), encoding="utf-8")

    def _run(self, *argv) -> int:
        from aeo import cli
        ap = argparse.ArgumentParser()
        cli.register(ap)
        args = ap.parse_args(list(argv))
        return args.func(args)

    def _out(self) -> Path:
        out = self.dir / "out"
        shutil.copytree(OUT / "evidence", out / "evidence")
        shutil.copytree(PAGES[0], out / "pages" / PAGES[0].name)
        return out

    def test_default_is_the_shipped_file(self):
        self.assertEqual(pagebuild.load_org(), pagebuild.load_org(pagebuild.ORG_FILE))

    def test_cli_build_lint_and_site_fixes_use_the_custom_org(self):
        out = self._out()
        self.assertEqual(self._run("build", "--org", str(self.org_file), "--out", str(out)), 0)
        page = out / "pages" / PAGES[0].name
        html_text = (page / "index.html").read_text(encoding="utf-8")
        self.assertIn("Custom Client Co", html_text)
        self.assertIn("Springfield", html_text)
        self.assertIn("Custom Client Co is based in Springfield.", html_text)  # footer comes from the org file
        self.assertNotIn("business systems studio in Los Angeles", html_text.split("<footer>")[1])
        self.assertNotIn("zerosumsolutions.com/apple-icon", html_text)  # the page body is the page's own text
        self.assertIn("custom-client.example", (page / "schema.jsonld").read_text(encoding="utf-8"))
        hub = (out / "preview" / "index.html").read_text(encoding="utf-8")
        self.assertIn("Answers from Custom Client Co", hub)
        self.assertNotIn("Zero Sum", hub)
        self.assertEqual(self._run("site-fixes", "--org", str(self.org_file), "--out", str(out)), 0)
        apply_txt = (out / "site-fixes" / "APPLY.txt").read_text(encoding="utf-8")
        self.assertIn("custom-client.example", apply_txt)
        self.assertNotIn("zerosumsolutions", apply_txt)
        self.assertNotIn("Zero Sum", (out / "site-fixes" / "organization.jsonld").read_text(encoding="utf-8"))
        # lint judges the page against the custom org: the shared-entity checks pass; only the page's claim row
        # for the custom logo URL is missing, which is page data this test does not own
        self._run("lint", "--org", str(self.org_file), "--out", str(out))
        checks = {c["check"]: c for c in json.loads((out / "lint.json").read_text(encoding="utf-8"))["pages"][0]["checks"]}
        self.assertTrue(checks["Organization @id is the one shared entity"]["pass"])
        self.assertTrue(checks["Organization has @id, name, logo, sameAs"]["pass"])

    def test_a_later_command_without_org_gets_the_default(self):
        out = self._out()
        self._run("build", "--org", str(self.org_file), "--out", str(out))
        self._run("build", "--out", str(out))
        self.assertIn("Zero Sum", (out / "pages" / PAGES[0].name / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(pagebuild.load_org(), ORG)

    def test_org_needs_an_out_outside_a_checkout(self):
        with self.assertRaises(SystemExit):
            self._run("build", "--org", str(self.org_file))
        with self.assertRaises(SystemExit):
            self._run("build", "--org", str(self.org_file), "--out", str(OUT))

    def test_invalid_org_is_refused_before_any_output(self):
        out = self._out()
        bad = _custom_org()
        del bad["organization"]["disambiguatingDescription"]
        f = self.dir / "bad.json"
        f.write_text(json.dumps(bad), encoding="utf-8")
        with self.assertRaises(SystemExit):
            self._run("build", "--org", str(f), "--out", str(out))
        self.assertFalse((out / "preview").exists())
        for body in ("[1]", "{}", '{"site": 3}'):
            f.write_text(body, encoding="utf-8")
            with self.assertRaises(pagebuild.PageError):
                pagebuild.load_org(f)
        for p in (self.dir, self.dir / "missing.json"):
            with self.assertRaises(pagebuild.PageError):
                pagebuild.load_org(p)

    def test_package_records_the_org_file_used(self):
        import hashlib
        from aeo import package
        out = self._out()
        res = package.run(paths.DEFAULT_ROOT, out, org_file=self.org_file)
        m = json.loads(Path(res["manifest"]).read_text(encoding="utf-8"))
        entry = next(e for e in m["inputs"] if e["path"] == "org-used.json")
        self.assertEqual(entry["sha256"], hashlib.sha256(self.org_file.read_bytes()).hexdigest())
        self.assertFalse(any(e["path"].endswith("aeo/org.json") for e in m["inputs"]))


if __name__ == "__main__":
    unittest.main()
