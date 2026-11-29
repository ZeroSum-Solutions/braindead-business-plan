import copy
import importlib.util
import hashlib
import json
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
        body = {"check_version": "1", "sections": []}
        doc = make(body=body)
        body["sections"].append(1)
        self.assertEqual(doc["payload"]["sections"], [])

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
        for bad in ([draft("b.html"), draft("a.html")], [draft("a.html"), draft("a.html")], [draft("../a.html")],
                    [draft("/a.html")]):
            with self.assertRaises(ContractError):
                make(kind="work_order", body={}, draft_release_files=bad)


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
        for chunk in text.split("http")[1:]:
            host = chunk.lstrip(":/").split("/")[0].split('"')[0]
            self.assertTrue(host.endswith(".example"), host)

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


if __name__ == "__main__":
    unittest.main()
