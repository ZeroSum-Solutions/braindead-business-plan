"""Incomplete or unauthenticated revisions cannot expose an older passing panel."""
import shutil
import unittest

import test_f1_eligibility_revisions_glyphs as fixtures


class F1IncompleteRevisions(unittest.TestCase):
    setUp = fixtures.F1QualifiedRevisions.setUp
    prepare = fixtures.F1QualifiedRevisions.prepare
    panel = fixtures.F1QualifiedRevisions.panel
    result = fixtures.F1QualifiedRevisions.result

    def revisions(self):
        self.prepare()
        self.panel('slide-01-r1')
        newer = self.panel('slide-01-r2', passed=False)
        self.assertFalse(self.result()[1])
        return newer

    def test_missing_newer_verdict_cannot_expose_old_pass(self):
        newer = self.revisions()
        (newer / 'verdict.json').unlink()
        result = self.result()
        self.assertFalse(result[1], result[2])

    def test_missing_newer_pack_cannot_expose_old_pass(self):
        newer = self.revisions()
        shutil.rmtree(newer / 'pack')
        result = self.result()
        self.assertFalse(result[1], result[2])

    def test_corrupt_newer_ledger_cannot_expose_old_pass(self):
        newer = self.revisions()
        (newer / 'pack/ledger.jsonl').write_text('not JSON\n')
        result = self.result()
        self.assertFalse(result[1], result[2])

    def test_missing_newer_ledger_cannot_expose_old_pass(self):
        newer = self.revisions()
        (newer / 'pack/ledger.jsonl').unlink()
        result = self.result()
        self.assertFalse(result[1], result[2])

    def test_missing_newer_opened_key_cannot_expose_old_pass(self):
        newer = self.revisions()
        (newer / 'pack/sealed/key.opened.json').unlink()
        result = self.result()
        self.assertFalse(result[1], result[2])

    def test_missing_newer_sealed_key_cannot_expose_old_pass(self):
        newer = self.revisions()
        (newer / 'pack/sealed/key.enc.json').unlink()
        result = self.result()
        self.assertFalse(result[1], result[2])

    def test_incomplete_revision_directory_cannot_be_ignored(self):
        self.prepare()
        self.panel('slide-01-r1')
        self.assertTrue(self.result()[1])
        (self.ctx.A / 'blind/still/slide-01-r2').mkdir()
        result = self.result()
        self.assertFalse(result[1], result[2])


if __name__ == '__main__':
    unittest.main()
