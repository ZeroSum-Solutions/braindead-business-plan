"""C1 source/payload regressions, using retained bytes and complete temporary observations."""
import hashlib
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("c1_existing_cases", Path(__file__).with_name("test_c1_acceptance.py"))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
c1 = base.c1


class SourceProvenance(base.Acceptance):
    def setUp(self):
        super().setUp()
        for row in self.obs:
            if row["kind"] in ("outlier", "signal"):
                row["title"] = "Public title " + row["id"]
        for creator in self.creators:
            self.youtube_capture(creator["channel_id"], [r for r in self.scan if r["channel_id"] == creator["channel_id"]])
        self.persist()

    def youtube_capture(self, cid, uploads, entry_cid=None, link=None):
        items = ''.join(
            f'<entry><yt:videoId>{r["video_id"]}</yt:videoId><yt:channelId>{entry_cid or cid}</yt:channelId>'
            f'<title>Public upload</title><published>{r["published"]}</published>'
            f'<link rel="alternate" href="{link or r["url"]}"/></entry>' for r in uploads)
        body = (f'<feed xmlns="http://www.w3.org/2005/Atom" xmlns:yt="http://www.youtube.com/xml/schemas/2015">'
                f'<yt:channelId>{cid}</yt:channelId>{items}</feed>').encode()
        path = f"inputs/responses/youtube-{len(self.captures)}.xml"
        self.write(f"{c1.I}/{path}", body)
        self.captures.append({"url": f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}", "status": 200,
                              "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest(), "body_path": path})

    def assert_unproven(self, result):
        self.assertFalse(self.part(result, "every scan upload has one creator")["ok"])
        self.assertFalse(self.part(result, "every scan row re-scores")["ok"])

    def test_missing_retained_sources_fail_coverage_and_rescoring(self):
        self.captures = []
        self.persist()
        result = self.evaluate()
        self.assert_unproven(result)
        self.assertFalse(self.part(result, "the scan covers at least 20")["ok"])

    def test_capture_metadata_without_response_bytes_is_insufficient(self):
        for capture in self.captures:
            capture.pop("body_path")
        self.persist()
        result = self.evaluate()
        self.assert_unproven(result)
        self.assertFalse(self.part(result, "the scan covers at least 20")["ok"])

    def test_one_creators_uploads_copied_under_twenty_channels_fail(self):
        uploads = [r for r in self.scan if r["channel_id"] == self.creators[0]["channel_id"]]
        self.scan = [{**r, **creator} for creator in self.creators for r in uploads]
        self.persist()
        result = self.evaluate()
        self.assert_unproven(result)
        self.assertFalse(self.part(result, "the scan covers at least 20")["ok"])

    def test_alias_assigned_to_another_creator_is_rejected(self):
        row = {**self.scan[0], "channel_id": self.creators[1]["channel_id"],
               "url": "https://youtu.be/" + self.scan[0]["video_id"] + "?t=9"}
        self.scan.append(row)
        self.persist()
        self.assert_unproven(self.evaluate())

    def test_same_upload_in_two_retained_creator_feeds_is_rejected(self):
        self.youtube_capture(self.creators[1]["channel_id"], [self.scan[0]])
        self.persist()
        self.assert_unproven(self.evaluate())

    def test_feed_channel_must_match_capture_url(self):
        self.captures[1]["url"] = "https://www.youtube.com/feeds/videos.xml?channel_id=another-channel"
        self.persist()
        result = self.evaluate()
        self.assert_unproven(result)
        self.assertFalse(self.part(result, "the scan covers at least 20")["ok"])

    def test_entry_channel_and_video_link_must_match_feed(self):
        original = self.captures.pop(1)
        for entry_cid, link in (("another-channel", None), (None, "https://youtu.be/another-upload")):
            with self.subTest(entry_cid=entry_cid, link=link):
                self.youtube_capture(self.creators[0]["channel_id"], self.scan[:8], entry_cid, link)
                self.persist()
                self.assert_unproven(self.evaluate())
                self.captures.pop()
        self.captures.insert(1, original)

    def test_scan_video_id_must_match_its_url(self):
        self.scan[0]["video_id"] = "different-upload"
        self.persist()
        self.assert_unproven(self.evaluate())

    def test_changed_source_bytes_and_escaping_paths_cannot_prove_coverage(self):
        capture = self.captures[1]
        original = capture.copy()
        body = (self.root / c1.I / capture["body_path"]).read_bytes()
        self.write("07-outputs/acceptance-01/outside.xml", body)
        for changes in ({"sha256": "invalid"}, {"bytes": len(body) + 1}, {"body_path": "../outside.xml"}):
            with self.subTest(changes=changes):
                capture.clear()
                capture.update({**original, **changes})
                self.persist()
                self.assert_unproven(self.evaluate())
        capture.clear()
        capture.update(original)
        self.write(f"{c1.I}/{capture['body_path']}", body.replace(b"upload-0-0", b"upload-X-0"))
        self.persist()
        self.assert_unproven(self.evaluate())

    def test_query_without_hostname_fails_both_sourcing_checks(self):
        for i, row in enumerate(self.hooks):
            row["source_url"] = f"https://?hook={i}"
        self.persist()
        result = self.evaluate()
        self.assertFalse(self.part(result, "at least 30")["ok"])
        self.assertFalse(self.part(result, "every observation carries")["ok"])

    def test_invalid_payloads_do_not_meet_any_quota(self):
        for kind, field in (("hook", "text"), ("keyword-question", "term"), ("signal", "title"), ("outlier", "title")):
            rows = [r for r in self.obs if r["kind"] == kind]
            original = [r[field] for r in rows]
            for value in (None, "", "  ", 42, True, [], {}):
                with self.subTest(kind=kind, value=value):
                    for row in rows:
                        row[field] = value
                    self.persist()
                    result = self.evaluate()
                    self.assertFalse(self.part(result, "at least 30")["ok"])
                    self.assertFalse(self.part(result, "every observation and stored hook")["ok"])
            for row, value in zip(rows, original):
                row[field] = value

    def test_absent_signal_content_is_rejected(self):
        for row in self.obs:
            if row["kind"] == "signal":
                row.pop("title")
        self.persist()
        result = self.evaluate()
        self.assertFalse(self.part(result, "at least 30")["ok"])
        self.assertFalse(self.part(result, "every observation and stored hook")["ok"])

    def test_nonstring_hook_class_is_rejected_without_counting(self):
        for row in self.hooks:
            row["hook_type"] = ["question"]
        self.persist()
        result = self.evaluate()
        self.assertFalse(self.part(result, "at least 30")["ok"])
        self.assertFalse(self.part(result, "every hook (file and store)")["ok"])

    def test_invalid_signal_and_keyword_sources_do_not_meet_quotas(self):
        for kind in ("signal", "keyword-question"):
            rows = [r for r in self.obs if r["kind"] == kind]
            original = [r["source_url"] for r in rows]
            for row in rows:
                row["source_url"] = "https://?source=missing"
            self.persist()
            result = self.evaluate()
            self.assertFalse(self.part(result, "at least 30")["ok"])
            self.assertFalse(self.part(result, "every observation carries")["ok"])
            for row, url in zip(rows, original):
                row["source_url"] = url


class SourceURL(unittest.TestCase):
    def test_http_urls_require_a_valid_hostname(self):
        for url in ("https://?hook=1", "https:///path", "ftp://example.com/item", "//example.com/item",
                    "https://bad_host/item", "https://-bad.example/item", "https://example..com/item", "https://example.com../item",
                    "https://example.com:wrong/item", "https://[bad]/item", "https://example.com/\nitem", 42, None):
            with self.subTest(url=url):
                self.assertFalse(c1.source_url_ok(url))

    def test_valid_hosts_remain_accepted(self):
        for url in ("https://example.com/item?x=1", "http://example.com/item", "https://example.com.:443/item",
                    "https://[2001:db8::1]/item", "https://xn--bcher-kva.example/item"):
            with self.subTest(url=url):
                self.assertTrue(c1.source_url_ok(url))


if __name__ == "__main__":
    unittest.main()
