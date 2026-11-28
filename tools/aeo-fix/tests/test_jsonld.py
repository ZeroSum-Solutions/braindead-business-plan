import contextlib
import copy
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from zs_aeo_fix.cli import main  # noqa: E402
from zs_aeo_fix.jsonld import FactsError, build  # noqa: E402

FIXTURE = os.path.join(HERE, "fixtures", "facts.example.json")


def fact(value, who="Sample Owner", src="https://shop.example.com/about"):
    return {"value": value, "source_url": src, "confirmed_by": who}


def load():
    with open(FIXTURE) as f:
        return json.load(f)


class Build(unittest.TestCase):
    def test_field_without_verified_fact_is_left_out(self):
        doc, left = build({"facts": {"name": fact("Example Shop"), "telephone": fact("555 010 0199")}})
        self.assertEqual(doc["name"], "Example Shop")
        self.assertEqual(doc["telephone"], "555 010 0199")
        for k in ("email", "address", "sameAs", "logo", "description", "openingHours", "priceRange", "url"):
            self.assertNotIn(k, doc)
        self.assertIn(("email", "no verified fact"), left)

    def test_fact_without_confirmer_or_source_is_left_out(self):
        d = {"facts": {"name": fact("Example Shop"),
                       "email": {"value": "hi@example.com", "source_url": "https://example.com/c"},
                       "priceRange": {"value": "$$", "confirmed_by": "Sample Owner"},
                       "description": fact("A shop.", who="  ")}}
        doc, left = build(d)
        self.assertEqual(set(doc), {"@context", "@type", "name"})
        self.assertEqual({k for k, _ in left} >= {"email", "priceRange", "description"}, True)

    def test_homefacts_alone_are_not_verified(self):
        d = load()
        d["facts"] = {"name": fact("Example Shop")}
        doc, _ = build(d)
        self.assertEqual(set(doc), {"@context", "@type", "name"})

    def test_confirmed_facts_are_written_with_their_value(self):
        doc, left = build(load())
        self.assertEqual(doc["telephone"], "(555) 010-0199")
        self.assertEqual(doc["address"], "100 Example Street, Sampletown, EX 00000")
        self.assertEqual(len(doc["sameAs"]), 2)
        self.assertEqual(doc["@type"], "LocalBusiness")
        self.assertNotIn("priceRange", doc)  # no confirmed_by
        self.assertIn("priceRange", dict(left))

    def test_homefacts_candidate_is_suggested_never_emitted(self):
        d = load()  # a confirmer with no value, and a scrape that may belong to another shop
        for k in ("telephone", "address", "sameAs"):
            d["facts"][k] = {"confirmed_by": "Sample Owner"}
        doc, left = build(d)
        for k in ("telephone", "address", "sameAs"):
            self.assertNotIn(k, doc)
            self.assertIn("confirm by adding value", dict(left)[k])
        self.assertIn("(555) 010-0199", dict(left)["telephone"])

    def test_placeholder_confirmers_are_refused(self):
        for who in ("TBD", "unknown", "N/A", "?", "-", " Unknown "):
            doc, left = build({"facts": {"name": fact("Example Shop"), "email": fact("hi@example.com", who=who)}})
            self.assertNotIn("email", doc, who)
            self.assertIn("email", dict(left))

    def test_hours_and_price_only_for_local_business(self):
        d = {"facts": {"name": fact("Example Shop"), "openingHours": fact(["Mo-Fr 09:00-17:00"]), "priceRange": fact("$$")}}
        doc, left = build(d)
        self.assertEqual(doc["@type"], "Organization")
        self.assertNotIn("openingHours", doc)
        self.assertNotIn("priceRange", doc)
        self.assertEqual(dict(left)["priceRange"], "only written for LocalBusiness")
        doc, _ = build({**d, "schema_type": "LocalBusiness"})
        self.assertEqual(doc["openingHours"], ["Mo-Fr 09:00-17:00"])
        self.assertEqual(doc["priceRange"], "$$")

    def test_opening_hours_must_be_schema_org_format(self):
        for ok in ("Mo-Fr 09:00-17:00", "Sa,Su 10:00-14:00", "Mo 08:00-24:00"):
            doc, _ = build({"schema_type": "LocalBusiness", "facts": {"name": fact("S"), "openingHours": fact([ok])}})
            self.assertEqual(doc["openingHours"], [ok])
        for bad in ("Every weekday from 9 to 5", "Mon-Fri 9-5", "Mo-Fr 25:00-17:00"):
            doc, left = build({"schema_type": "LocalBusiness", "facts": {"name": fact("S"), "openingHours": fact([bad])}})
            self.assertNotIn("openingHours", doc, bad)

    def test_malformed_url_or_source_is_refused(self):
        for bad in ("https://bad host.example.com/", "https://exa mple.com", "https://-.com", "https://example..com/", "https://localhost/"):
            doc, _ = build({"facts": {"name": fact("S"), "url": fact(bad)}})
            self.assertNotIn("url", doc, bad)
            doc, _ = build({"facts": {"name": fact("S"), "email": fact("a@example.com", src=bad)}})
            self.assertNotIn("email", doc, bad)

    def test_address_country_na_survives(self):
        a = {"streetAddress": "1 Example Street", "addressCountry": "NA"}
        doc, _ = build({"facts": {"name": fact("S"), "address": fact(a)}})
        self.assertEqual(doc["address"]["addressCountry"], "NA")

    def test_bad_values_are_left_out(self):
        d = {"facts": {"name": fact("Example Shop"), "url": fact("javascript:alert(1)"),
                       "telephone": fact("call us"), "email": fact("not-an-email"),
                       "description": fact("TBD"), "sameAs": fact(["https://x.example.com/a", "ftp://x.example.com"]),
                       "logo": fact("/logo.png")}}
        doc, left = build(d)
        self.assertEqual(set(doc), {"@context", "@type", "name"})
        self.assertEqual({k for k, _ in left if k not in ("address", "openingHours", "priceRange")},
                         {"url", "telephone", "email", "description", "sameAs", "logo"})

    def test_unknown_field_is_not_copied(self):
        doc, left = build({"facts": {"name": fact("Example Shop"), "aggregateRating": fact("5")}})
        self.assertNotIn("aggregateRating", doc)
        self.assertIn(("aggregateRating", "not a supported field"), left)

    def test_structured_address(self):
        a = {"streetAddress": "100 Example Street", "addressLocality": "Sampletown", "postalCode": "00000"}
        doc, _ = build({"facts": {"name": fact("Example Shop"), "address": fact(a)}})
        self.assertEqual(doc["address"], {"@type": "PostalAddress", **a})
        doc, left = build({"facts": {"name": fact("Example Shop"), "address": fact({"geo": "x"})}})
        self.assertNotIn("address", doc)

    def test_name_is_required(self):
        with self.assertRaises(FactsError):
            build({"facts": {"telephone": fact("555 010 0199")}})
        with self.assertRaises(FactsError):
            build({"facts": {"name": {"value": "Example Shop"}}})

    def test_type_defaults_to_organization_and_rejects_others(self):
        doc, _ = build({"facts": {"name": fact("Example Shop")}})
        self.assertEqual(doc["@type"], "Organization")
        with self.assertRaises(FactsError):
            build({"schema_type": "Restaurant", "facts": {"name": fact("Example Shop")}})

    def test_input_is_not_changed(self):
        d = load()
        before = copy.deepcopy(d)
        build(d)
        self.assertEqual(d, before)


class Cli(unittest.TestCase):
    def run_cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = main(list(args))
            except SystemExit as e:
                code = e.code
        return code, out.getvalue(), err.getvalue()

    def test_prints_json_and_names_what_it_left_out(self):
        code, out, err = self.run_cli("jsonld", "--facts", FIXTURE)
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["name"], "Example Shop")
        self.assertIn("left out: email (no verified fact)", err)

    def test_script_wrap_is_valid_and_escapes_close_tag(self):
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, "f.json")
            with open(p, "w") as f:
                json.dump({"facts": {"name": fact("A </script> Shop")}}, f)
            code, out, _ = self.run_cli("jsonld", "--facts", p, "--script")
        self.assertEqual(code, 0)
        self.assertEqual(out.count("</script>"), 1)
        body = out.split("\n", 1)[1].rsplit("\n</script>", 1)[0]
        self.assertEqual(json.loads(body)["name"], "A </script> Shop")

    def test_homefacts_file_is_merged(self):
        with tempfile.TemporaryDirectory() as t:
            facts, home = os.path.join(t, "f.json"), os.path.join(t, "h.json")
            d = load()
            d["facts"]["telephone"] = {"confirmed_by": "Sample Owner"}
            with open(home, "w") as f:
                json.dump(d.pop("homefacts"), f)
            with open(facts, "w") as f:
                json.dump(d, f)
            code, out, err = self.run_cli("jsonld", "--facts", facts, "--homefacts", home)
        self.assertEqual(code, 0)
        self.assertNotIn("telephone", json.loads(out))
        self.assertIn("candidate for telephone: (555) 010-0199, confirm by adding value", err)

    def test_out_inside_a_git_checkout_is_refused(self):
        with tempfile.TemporaryDirectory() as t:
            os.mkdir(os.path.join(t, ".git"))
            dest = os.path.join(t, "ld.json")
            code, _, err = self.run_cli("jsonld", "--facts", FIXTURE, "--out", dest)
            self.assertEqual(code, 2)
            self.assertIn("git repository", err)
            self.assertFalse(os.path.exists(dest))
        with tempfile.TemporaryDirectory() as t:
            dest = os.path.join(t, "ld.json")
            self.assertEqual(self.run_cli("jsonld", "--facts", FIXTURE, "--out", dest)[0], 0)
            self.assertTrue(os.path.exists(dest))

    def test_no_name_exits_2(self):
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, "f.json")
            with open(p, "w") as f:
                json.dump({"facts": {}}, f)
            code, out, err = self.run_cli("jsonld", "--facts", p)
        self.assertEqual((code, out), (2, ""))
        self.assertIn("no verified name", err)

    def test_out_same_as_input_is_refused(self):
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, "f.json")
            with open(p, "w") as f:
                f.write(json.dumps(load()))
            code, _, _ = self.run_cli("jsonld", "--facts", p, "--out", p)
            self.assertEqual(code, 2)
            with open(p) as f:
                self.assertEqual(json.load(f)["schema_type"], "LocalBusiness")

    def test_module_output_passes_json_tool(self):
        r = subprocess.run([sys.executable, "-m", "zs_aeo_fix", "jsonld", "--facts", FIXTURE],
                           cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        t = subprocess.run([sys.executable, "-m", "json.tool"], input=r.stdout, capture_output=True, text=True)
        self.assertEqual(t.returncode, 0, t.stderr)


if __name__ == "__main__":
    unittest.main()
