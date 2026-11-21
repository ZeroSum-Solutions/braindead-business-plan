"""Refresh directives must not bypass the offline review index check."""

from verify import index
from verify.tests.test_verify import Tmp


class MetaRefreshTests(Tmp):
    def setUp(self):
        super().setUp()
        self.put("07-outputs/acceptance-01/example.txt", "example\n")

    def check_meta(self, element):
        self.assertTrue(index.build(self.root)["ok"])
        page = self.root / "07-outputs/acceptance-01/review.html"
        page.write_text(page.read_text(encoding="utf-8").replace("</head>", element + "</head>"),
                        encoding="utf-8")
        return index.check(self.root)

    def test_refresh_redirects_with_spaced_url_assignments_are_rejected(self):
        for content in ("0;url=https://example.invalid/",
                        "0; URL = https://example.invalid/",
                        "0; url= https://example.invalid/",
                        "0; uRl\t=\nhttps://example.invalid/",
                        "5; https://example.invalid/"):
            with self.subTest(content=content):
                result = self.check_meta(f'<meta http-equiv="ReFrEsH" content="{content}">')
                self.assertFalse(result["ok"], result)
                self.assertTrue(any(ref.startswith("meta refresh:") for ref in result["external"]), result)

    def test_refresh_without_a_url_is_rejected(self):
        for element in ('<meta http-equiv="refresh" content="0">',
                        '<meta http-equiv="refresh" content="">',
                        '<meta http-equiv="refresh">',
                        '<META HTTP-EQUIV="REFRESH"/>'):
            with self.subTest(element=element):
                result = self.check_meta(element)
                self.assertFalse(result["ok"], result)
                self.assertTrue(result["external"], result)

    def test_non_refresh_metadata_still_passes(self):
        for element in ('<meta charset="utf-8">',
                        '<meta name="description" content="URL = https://example.invalid/">',
                        '<meta http-equiv="content-type" content="text/html; charset=utf-8">'):
            with self.subTest(element=element):
                result = self.check_meta(element)
                self.assertTrue(result["ok"], result)
                self.assertEqual(result["external"], [])
