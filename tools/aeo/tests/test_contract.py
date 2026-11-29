import copy
import importlib.util
import hashlib
import json
import re
import unittest
from pathlib import Path

from zs_aeo import __version__, contract
from zs_aeo.contract import ContractError, envelope, idempotency_key, payload, validate

AEO = Path(__file__).resolve().parent.parent
FIXTURE = AEO / "contract" / "v1" / "fixtures" / "check.example.json"
SPEC_KEYS = ["schema_version", "kind", "job_id", "idempotency_key", "status", "errors", "producer",
             "subject", "run", "limits", "payload", "evidence", "draft_release_files"]
ERR = {"code": "captcha", "where": "google_ai_mode:3", "message": "blocked by a check"}
SHA = hashlib.sha256(b"x").hexdigest()
CHECK_BODY = {"check_version": "1", "sections": []}


def make(kind="check", status="ok", body=None, **kw):
    return envelope(kind, "aeo-0123456789ab", status, CHECK_BODY if body is None else body,
                    input_digest="d", subject={"domain": "example-studio.example", "brand": "Example Studio"},
                    run={"id": "r1"}, **kw)


def fixture():
    return json.loads(FIXTURE.read_text())


def draft(path):
    return {"path": path, "mediaType": "text/html", "sha256": SHA, "bytes": 1,
            "storage_key": "evidence://aeo/drafts/" + path}


class Envelope(unittest.TestCase):
    def test_envelope_fills_every_required_field(self):
        doc = make()
        validate(doc)
        self.assertEqual(list(doc), SPEC_KEYS)
        self.assertEqual(doc["schema_version"], "1.0.0")
        self.assertEqual(doc["producer"], {"name": "zs_aeo", "version": __version__, "git_sha": None})
        self.assertEqual(doc["subject"]["tenant_ref"], None)
        self.assertEqual(doc["run"], {"id": "r1", "started_at": None, "finished_at": None})
        for k in ("errors", "limits", "evidence", "draft_release_files"):
            self.assertEqual(doc[k], [])

    def test_envelope_copies_its_inputs(self):
        def inputs():
            return {"payload": {"check_version": "1", "sections": [{"id": "a"}]},
                    "subject": {"domain": "a.example", "brand": "A"}, "run": {"id": "r1"},
                    "errors": [dict(ERR)], "producer": {"name": "p", "version": "1", "git_sha": None},
                    "limits": ["l"], "evidence": [{"id": "e", "sha256": SHA, "media_type": "image/png", "bytes": 1,
                                                   "storage_key": "evidence://aeo/a.png"}],
                    "draft_release_files": [draft("a.html")]}
        args = inputs()
        doc = envelope("work_order", "aeo-1", "partial", args["payload"], input_digest="d", subject=args["subject"],
                       run=args["run"], errors=args["errors"], producer=args["producer"], limits=args["limits"],
                       evidence=args["evidence"], draft_release_files=args["draft_release_files"])
        self.assertEqual(args, inputs(), "the call changed an input")
        before = copy.deepcopy(doc)
        args["payload"]["sections"].append(1)
        args["payload"]["new"] = 1
        args["subject"]["domain"] = "b.example"
        args["run"]["id"] = "r2"
        args["errors"][0]["code"] = "other"
        args["producer"]["version"] = "9"
        args["limits"].append("x")
        args["evidence"][0]["bytes"] = 99
        args["draft_release_files"][0]["path"] = "z.html"
        self.assertEqual(doc, before, "an input change reached the envelope")

    def test_envelope_refuses_bad_kind_and_status(self):
        with self.assertRaises(ContractError):
            make(kind="scan")
        with self.assertRaises(ContractError):
            make(status="done")
        with self.assertRaises(ContractError):
            envelope("check", "bad id", "ok", CHECK_BODY, input_digest="d",
                     subject={"domain": "a.example", "brand": "A"}, run={"id": "r"})
        with self.assertRaises(ContractError):
            envelope("check", "aeo-1", "ok", CHECK_BODY, input_digest="",
                     subject={"domain": "a.example", "brand": "A"}, run={"id": "r"})

    def test_status_ok_needs_empty_errors(self):
        with self.assertRaises(ContractError):
            make(status="ok", errors=[ERR])
        for st in ("partial", "failed"):
            with self.assertRaises(ContractError):
                make(status=st)
            self.assertEqual(make(status=st, errors=[ERR])["status"], st)

    def test_error_shape(self):
        for bad in ({**ERR, "code": "has space"}, {**ERR, "message": "two\nlines"}, {**ERR, "where": "x" * 121}):
            with self.assertRaises(ContractError):
                make(status="partial", errors=[bad])

    def test_storage_key_disk_path_refused(self):
        def ev(key):
            return [{"id": "e", "sha256": SHA, "media_type": "image/png", "bytes": 1, "storage_key": key}]
        for bad in ("/Users/x/a.png", "~/a.png", "file:///a", "C:\\a", "runs/a.png",
                    "evidence://aeo/../x", "evidence://aeo/", "evidence://aeo//a", "evidence://aeo/a\\b",
                    "evidence://aeo/a/", "evidence://aeo/a/../b"):
            with self.assertRaises(ContractError, msg=bad):
                make(evidence=ev(bad))
        make(evidence=ev("evidence://aeo/prospects/c/a.png"))

    def test_idempotency_key_is_sha256_of_the_four_inputs(self):
        args = ("aeo-1", "check", "0.1.0", "digest")
        want = hashlib.sha256(json.dumps(list(args), separators=(",", ":")).encode()).hexdigest()
        self.assertEqual(idempotency_key(*args), want)
        for i, other in enumerate(("aeo-2", "audit", "0.2.0", "other")):
            changed = list(args)
            changed[i] = other
            self.assertNotEqual(idempotency_key(*changed), want)
        self.assertNotEqual(idempotency_key("a", "bc", "v", "d"), idempotency_key("ab", "c", "v", "d"))

    def test_draft_release_files_only_for_work_order(self):
        with self.assertRaises(ContractError):
            make(kind="check", draft_release_files=[draft("a.html")])
        wo = make(kind="work_order", body={}, draft_release_files=[draft("a.html"), draft("b/c.html")])
        self.assertEqual(len(wo["draft_release_files"]), 2)
        for bad in ([draft("b.html"), draft("a.html")], [draft("a.html"), draft("a.html")]):
            with self.assertRaises(ContractError):
                make(kind="work_order", body={}, draft_release_files=bad)
        # The storage key is valid here, so the error must come from the path field.
        for bad_path in ("../a.html", "/a.html"):  # work_order() gives a valid storage key
            with self.assertRaises(ContractError) as cm:
                work_order(bad_path)
            self.assertIn("draft_release_files[0].path", str(cm.exception))
            self.assertNotIn("storage_key", str(cm.exception))


class Validate(unittest.TestCase):
    def test_validate_rejects_unknown_major_and_accepts_new_minor(self):
        for v in ("2.0.0", "0.9.0", "1.0", "one"):
            d = fixture()
            d["schema_version"] = v
            with self.assertRaises(ContractError, msg=v):
                validate(d)
        d = fixture()
        d["schema_version"] = "1.1.0"
        d["new_minor_field"] = {"x": 1}
        self.assertIs(validate(d), d)

    def test_check_payload_needs_check_version_and_sections(self):
        for drop in ("check_version", "sections"):
            d = fixture()
            d["payload"].pop(drop)
            with self.assertRaises(ContractError, msg=drop):
                validate(d)
        d = fixture()
        d["payload"]["sections"] = {"summary": {}}
        d["payload"]["extra"] = 1
        validate(d, kind="check")
        r = make(kind="report", body={})
        validate(r)
        with self.assertRaises(ContractError):
            validate(r, kind="check")

    def test_validate_lists_every_problem(self):
        d = fixture()
        d.pop("job_id")
        d["kind"] = "scan"
        with self.assertRaises(ContractError) as cm:
            validate(d)
        self.assertIn("job_id", str(cm.exception))
        self.assertIn("kind", str(cm.exception))

    def test_bytes_rejects_bool_and_negative(self):
        for bad in (True, -1, 1.5):
            d = fixture()
            d["evidence"][0]["bytes"] = bad
            with self.assertRaises(ContractError):
                validate(d)


class Payload(unittest.TestCase):
    def test_payload_returns_body_of_envelope_and_pre_v1_file(self):
        doc = fixture()
        self.assertEqual(payload(doc), doc["payload"])
        old = {"results": [1, 2]}
        self.assertIs(payload(old), old)
        runs = sorted((AEO / "runs").glob("*.json"))
        self.assertTrue(runs)
        for f in runs:
            d = json.loads(f.read_text())
            self.assertNotIn("schema_version", d, f.name)
            self.assertIs(payload(d), d)
        bad = fixture()
        bad.pop("job_id")
        with self.assertRaises(ContractError):
            payload(bad)
        with self.assertRaises(ContractError):
            payload([1])


class Fixture(unittest.TestCase):
    def test_fixture_validates_and_is_invented(self):
        validate(fixture(), kind="check")
        text = FIXTURE.read_text()
        self.assertNotIn("/Users/", text)
        for bad in (".com", ".org", ".net"):
            self.assertNotIn(bad, text)
        self.assertTrue(fixture()["subject"]["domain"].endswith(".example"))
        self.assertNotIn("http", text)

    @unittest.skipUnless(importlib.util.find_spec("jsonschema"), "jsonschema not installed")
    def test_fixture_matches_json_schema(self):
        import jsonschema
        env = json.loads((AEO / "contract/v1/envelope.schema.json").read_text())
        chk = json.loads((AEO / "contract/v1/check.schema.json").read_text())
        jsonschema.Draft202012Validator.check_schema(env)
        jsonschema.Draft202012Validator.check_schema(chk)
        doc = fixture()
        jsonschema.validate(doc, env, cls=jsonschema.Draft202012Validator)
        jsonschema.validate(doc["payload"], chk, cls=jsonschema.Draft202012Validator)
        bad = copy.deepcopy(doc)
        bad.pop("job_id")
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.validate(bad, env, cls=jsonschema.Draft202012Validator)
        # The schema and validate() agree on the rules a schema can hold.
        cases = []
        for mut in (lambda d: d.update(status="partial"),
                    lambda d: d.update(draft_release_files=[draft("a.html")]),
                    lambda d: d["evidence"][0].update(storage_key="/Users/x/a.png"),
                    lambda d: d["evidence"][0].update(storage_key="evidence://aeo/../x"),
                    lambda d: d.update(schema_version="2.0.0")):
            d = copy.deepcopy(doc)
            mut(d)
            cases.append(d)
        for d in cases:
            with self.assertRaises(jsonschema.ValidationError):
                jsonschema.validate(d, env, cls=jsonschema.Draft202012Validator)
            with self.assertRaises(ContractError):
                validate(d)


def base_doc(**over):
    d = fixture()
    d.update(over)
    return d


def refuses(test, fn, *a, **kw):
    """The call must raise ContractError, and nothing else."""
    with test.assertRaises(ContractError):
        fn(*a, **kw)


def work_order(path="a.html", key="evidence://aeo/x/a.html"):
    f = draft(path)
    f["storage_key"] = key
    return make(kind="work_order", body={}, draft_release_files=[f])


class Strictness(unittest.TestCase):
    def test_r1_whole_string_ascii_digits_and_canonical_version(self):
        for v in ("1.0.0", "1.1.0", "1.10.3"):
            validate(base_doc(schema_version=v))
        for v in ("2.0.0", "0.9.0", "01.0.0", "1.00.0", "1.0.00", "1.0", "1", "1.0.0\n", "1.\u0662.0",
                  "9" * 5000 + ".0.0", None, 1, 1.0):
            refuses(self, validate, base_doc(schema_version=v))
        refuses(self, validate, base_doc(job_id="aeo-1\n"))
        refuses(self, validate, base_doc(idempotency_key="0" * 64 + "\n"))
        refuses(self, validate, base_doc(idempotency_key="\u0660" * 64))
        d = base_doc()
        d["evidence"][0]["sha256"] = "0" * 64 + "\n"
        refuses(self, validate, d)
        refuses(self, make, status="partial", errors=[dict(ERR, code="captcha\n")])
        validate(base_doc(job_id="aeo-1"))
        validate(base_doc(schema_version="1." + "9" * 5000 + ".0"))  # no int() on input

    def test_r2_nullable_keys_must_be_present(self):
        for sect, key in (("producer", "git_sha"), ("subject", "tenant_ref"), ("run", "started_at"),
                          ("run", "finished_at")):
            d = fixture()
            del d[sect][key]
            with self.assertRaises(ContractError, msg=key) as cm:
                validate(d)
            self.assertIn(key, str(cm.exception))
        doc = envelope("check", "aeo-1", "ok", CHECK_BODY, input_digest="d",
                       subject={"domain": "a.example", "brand": "A"}, run={"id": "r"},
                       producer={"name": "zs_aeo", "version": "0.1.0"})
        self.assertIsNone(doc["producer"]["git_sha"])
        self.assertIsNone(doc["subject"]["tenant_ref"])
        validate(doc)

    def test_r3_only_json_values_and_only_contract_error(self):
        def check(value):
            return lambda: make(body={"check_version": "1", "sections": [value]})
        for bad in (float("nan"), float("inf"), float("-inf"), "\ud800", b"x", (1, 2), {1, 2}, object()):
            refuses(self, check(bad))
        refuses(self, lambda: make(body={"check_version": "1", "sections": {1: "a"}}))
        refuses(self, lambda: make(body={"check_version": "1", "sections": {"\ud800": 1}}))
        refuses(self, lambda: validate(base_doc(extra={1, 2})))
        refuses(self, lambda: validate(base_doc(extra=float("nan"))))
        refuses(self, lambda: validate(base_doc(extra=(1,))))
        cyc = {"check_version": "1", "sections": []}
        cyc["self"] = cyc
        refuses(self, lambda: make(body=cyc))
        refuses(self, lambda: validate(base_doc(payload=cyc)))
        deep = cur = []
        for _ in range(1500):
            nxt = []
            cur.append(nxt)
            cur = nxt
        refuses(self, lambda: make(body={"check_version": "1", "sections": deep}))
        refuses(self, lambda: validate(base_doc(extra=deep)))
        refuses(self, lambda: payload(base_doc(extra=deep)))
        refuses(self, lambda: idempotency_key(object(), "check", "1", "d"))
        # Within the limit, nesting is fine; so are bools, None, ints and finite floats.
        fine = []
        for _ in range(contract.MAX_DEPTH - 5):
            fine = [fine]
        make(body={"check_version": "1", "sections": [fine, True, None, 1, 1.5, "\u00e9"]})

    def test_r4_one_path_rule(self):
        good = ["a", "a.html", "a/b/c.html", "a b/c d.txt", "a/b:c", "x.y/z", "\u00e9/\u00fc"]
        bad = ["", "/a", "a//b", "a/", ".", "..", "./a.html", "a/./b", "a/..", "../a", "a\\b", "%2e%2e/x", "a%20b",
               "a\x00b", "a\nb", "a\n", "a\x7fb", "a\x85b", "a\u2028b", "a\u2029b", " a.html", "a.html ", "a/ b",
               "a/b ", "\u00a0a", "~/a", "~a", "C:/a", "C:a", "file:x", "a:b/c"]
        for p in good:
            work_order(p)
            work_order("a.html", "evidence://aeo/" + p)
        for p in bad:
            refuses(self, work_order, p)
            refuses(self, work_order, "a.html", "evidence://aeo/" + p)
        work_order("a")
        work_order("a.html", "evidence://aeo/a")
        for k in ("/Users/x/a.png", "~/a.png", "file:///a", "C:\\a", "runs/a.png", "evidence://other/a",
                  "evidence://aeo", "evidence:/aeo/a"):
            refuses(self, work_order, "a.html", k)

    def test_r5_error_text(self):
        for field in ("where", "message"):
            for bad in ("a\nb", "a\r", "a\x00b", "a\tb", "a\x7f", "a\x85", "a\u2028b", "a\u2029b"):
                refuses(self, make, status="partial", errors=[dict(ERR, **{field: bad})])
        make(status="partial", errors=[dict(ERR, where="google_ai_mode:3", message="caf\u00e9 blocked")])
        refuses(self, make, status="partial", errors=[dict(ERR, code="a b")])

    def test_r7_draft_list_names_both_faults(self):
        with self.assertRaises(ContractError) as cm:
            make(kind="work_order", body={}, draft_release_files=[draft("b"), draft("a"), draft("a")])
        self.assertIn("once", str(cm.exception))
        self.assertIn("sorted", str(cm.exception))
        with self.assertRaises(ContractError) as cm:
            make(kind="work_order", body={}, draft_release_files=[draft("a"), draft("a")])
        self.assertIn("once", str(cm.exception))
        self.assertNotIn("sorted", str(cm.exception))

    def test_r8_payload_refuses_a_damaged_envelope(self):
        for lookalike in (
            {k: v for k, v in fixture().items() if k != "schema_version"},
            {"idempotency_key": "0" * 64},
            {"kind": "check", "status": "ok", "payload": {}},
        ):
            refuses(self, payload, lookalike)
        plain = {"date": "2026-11-01", "results": [], "kind": "x"}
        self.assertIs(payload(plain), plain)
        refuses(self, payload, base_doc(schema_version=None))
        failed = make(status="failed", errors=[ERR])
        self.assertEqual(payload(failed), CHECK_BODY)


SCHEMA_DIR = AEO / "contract" / "v1"
PATH_GOOD = ["a", "a/b.html", "a b/c d", "a/b:c", "x.y/z"]
PATH_BAD = ["", "/a", "a//b", "a/", ".", "a/.", "./a", "a/./b", "a/..", "../a", "a\\b", "%2e%2e/x", "a\x00b",
            "a\nb", "a\n", "a\n/../b", "a\n//b", "a\u2028b", " a", "a ", "a/ b", "a/b ", "~/a", "~a", "C:/a", "file:x"]
KEY = "evidence://aeo/"


def _semver(s):
    m = contract._SEMVER.fullmatch(s)
    return bool(m) and m.group(1) == "1"


def _hex(s):
    return bool(contract._HEX64.fullmatch(s))


def _text(s):
    return contract._clean_text(s, 10 ** 6)


# json pointer of each schema pattern -> (module rule, accept rows, reject rows)
PARITY = {
    "properties/schema_version": (_semver, ["1.0.0", "1.1.0", "1.10.3"],
                                  ["2.0.0", "1.0.0\n", "1.00.0", "01.0.0", "1.\u0662.0", "1.0", "1.0.0 "]),
    "properties/job_id": (lambda s: bool(contract._JOB_ID.fullmatch(s)), ["aeo-0123456789ab", "a.b:c_d-e"],
                          ["", "a b", "aeo-1\n", "a/b", "x" * 129]),
    "properties/idempotency_key": (_hex, ["0" * 64, "abcdef0123456789" * 4], ["0" * 63, "0" * 64 + "\n", "A" * 64]),
    "properties/errors/items/properties/code": (lambda s: bool(contract._CODE.fullmatch(s)), ["captcha", "a_1"],
                                                ["", "captcha\n", "a b", "a-b"]),
    "properties/errors/items/properties/where": (_text, ["google_ai_mode:3", "", "caf\u00e9"],
                                                 ["a\nb", "a\n", "a\x00", "a\x7f", "a\x85", "a\u2028", "a\u2029"]),
    "properties/errors/items/properties/message": (_text, ["blocked by a check"], ["a\nb", "a\r", "a\t", "a\u2028"]),
    "properties/evidence/items/properties/sha256": (_hex, ["0" * 64], ["0" * 64 + "\n", "0" * 65]),
    "properties/evidence/items/properties/storage_key": (contract._storage_key_ok,
                                                         [KEY + p for p in PATH_GOOD],
                                                         [KEY + p for p in PATH_BAD] +
                                                         ["", KEY, "/Users/x/a.png", "file:///a", "evidence://other/a",
                                                          "runs/a.png"]),
    "properties/draft_release_files/items/properties/path": (contract._rel_path_ok, PATH_GOOD, PATH_BAD),
    "properties/draft_release_files/items/properties/sha256": (_hex, ["0" * 64], ["0" * 64 + "\n"]),
    "properties/draft_release_files/items/properties/storage_key": (contract._storage_key_ok,
                                                                    [KEY + p for p in PATH_GOOD],
                                                                    [KEY + p for p in PATH_BAD] + ["", KEY]),
}


def _patterns(node, path=""):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == "pattern" and isinstance(v, str):
                yield path, v
            else:
                yield from _patterns(v, f"{path}/{k}".lstrip("/"))
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from _patterns(v, f"{path}/{i}".lstrip("/"))


class SchemaFiles(unittest.TestCase):
    def test_schema_files_are_valid_json(self):
        for name in ("envelope.schema.json", "check.schema.json"):
            doc = json.loads((SCHEMA_DIR / name).read_text())
            self.assertEqual(doc["$schema"], "https://json-schema.org/draft/2020-12/schema")

    def test_schema_patterns_agree_with_the_module_row_by_row(self):
        main = json.loads((SCHEMA_DIR / "envelope.schema.json").read_text())
        chk = json.loads((SCHEMA_DIR / "check.schema.json").read_text())
        found = dict(_patterns(main))
        self.assertEqual(list(_patterns(chk)), [])
        self.assertEqual(set(found), set(PARITY), "a schema pattern has no parity row, or a row has no pattern")
        for ptr, pattern in found.items():
            self.assertNotIn("\\d", pattern, ptr)
            self.assertTrue(pattern.startswith("^") and pattern.endswith(r"(?![\s\S])"), ptr)
            rule, accept, reject = PARITY[ptr]
            rx = re.compile(pattern)
            for row in accept:
                self.assertTrue(rx.search(row), f"{ptr}: pattern rejects {row!r}")
                self.assertTrue(rule(row), f"{ptr}: module rejects {row!r}")
            for row in reject:
                self.assertFalse(rx.search(row), f"{ptr}: pattern accepts {row!r}")
                self.assertFalse(rule(row), f"{ptr}: module accepts {row!r}")



if __name__ == "__main__":
    unittest.main()
