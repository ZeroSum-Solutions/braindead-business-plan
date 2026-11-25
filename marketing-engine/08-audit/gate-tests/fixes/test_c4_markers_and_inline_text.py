"""C4 painted CSS ranks and adjacent inline text, with no live services."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_c4_painted_ranks as painted
import test_c4_sol_findings as fixtures


class C4MarkersAndInlineText(unittest.TestCase):
    render = painted.C4PaintedRanks.render

    def test_inline_word_fragments_stay_adjacent(self):
        for body in ('Out<strong>lier</strong> 1', '<b>Out</b><i>lier</i> 1',
                     '<span>Outlier</span> <strong>1</strong>'):
            with self.subTest(body=body):
                self.assertEqual(self.render(f'<article>{body}</article>')[0]['text'], 'Outlier 1')

    def test_blocks_and_breaks_still_separate_words(self):
        for body in ('<p>Outlier</p><p>1</p>', 'Outlier<br>1',
                     '<span style="display:block">Outlier</span><span>1</span>'):
            with self.subTest(body=body):
                self.assertEqual(self.render(f'<article>{body}</article>')[0]['text'], 'Outlier 1')

    def test_literal_markers_supply_the_painted_rank(self):
        body = '<ol>' + ''.join(f'<li>Idea {n}</li>' for n in range(1, 11)) + '</ol>'
        self.assertEqual([i['rank'] for i in self.render(body, 'li::marker{content:"99. "}')], [99] * 10)

    def test_resolved_css_counters_supply_the_rank(self):
        body = '<ol><li>First</li><li>Second</li></ol>'
        for css, want in (('li::marker{content:counter(list-item) ". "}', [1, 2]),
                          ('li{counter-increment:list-item 0}', [0, 0]),
                          ('ol{counter-reset:rank}li{counter-increment:rank}li::marker{content:counter(rank) ". "}', [1, 2]),
                          ('li::marker{content:"1. "}li+li::marker{content:"2. "}', [1, 2])):
            with self.subTest(css=css):
                self.assertEqual([i['rank'] for i in self.render(body, css)], want)

    def test_unpainted_markers_cannot_supply_ranks(self):
        body = '<ol><li>First</li><li>Second</li></ol>'
        for css in ('li::marker{content:none}', 'li{list-style:none}',
                    'li::marker{color:transparent}', 'li::marker{font-size:0}',
                    'li{clip-path:inset(0)}', 'li{clip-path:inset(0 0 0 -8px)}', 'li{display:block}'):
            with self.subTest(css=css):
                self.assertEqual([i['rank'] for i in self.render(body, css)], [None, None])

    def test_inside_markers_keep_their_rank(self):
        items = self.render('<ol><li>First</li><li>Second</li></ol>', 'li{list-style-position:inside}')
        self.assertEqual([i['rank'] for i in items], [1, 2])

    def test_separate_marker_numbers_cannot_merge_into_one_rank(self):
        items = self.render('<ol><li>First</li></ol>', 'li::marker{content:"0" " " "1. "}')
        self.assertEqual([i['rank'] for i in items], [None])


class C4DigestMarkerEvidence(unittest.TestCase):
    for name in ('setUp', 'url', 'markdown', 'card', 'evaluate', 'part', 'assert_fails'):
        locals()[name] = getattr(fixtures.C4SolFindings, name)

    def page(self):
        page = fixtures.C4SolFindings.page(self).replace('</span>', '</span> ').replace('</p>', '</p> ')
        return ('<style>body{font:12px/16px Arial}h2{font:14px/18px Arial;margin:0}'
                'p{display:inline;margin:0}a{text-decoration:none}</style>' + page)

    def ordered_ideas(self):
        start = self.page().split('<section id="ideas">')[0]
        ideas = ''.join(f'<li>Idea {n} <a href="{self.url(4, n)}">Source</a></li>'
                        for n in range(1, 11))
        return start + f'<section id="ideas"><h2>Ten ranked ideas</h2><ol>{ideas}</ol></section></body></html>'

    def test_identical_painted_ranks_fail_the_html_gate(self):
        self.assert_fails(page='<style>li::marker{content:"99. "}</style>' + self.ordered_ideas())

    def test_correct_css_counters_pass_the_html_gate(self):
        result = self.evaluate(page='<style>li::marker{content:counter(list-item) ". "}</style>' + self.ordered_ideas())
        self.assertTrue(result['passed'], result.get('blocker'))

    def test_inline_formatting_passes_the_html_gate(self):
        page = self.page().replace('Outlier', 'Out<strong>lier</strong>')
        page = page.replace('Source', 'Sour<b>ce</b>').replace('Specific results', 'Spe<i>cific</i> results')
        result = self.evaluate(page=page)
        self.assertTrue(result['passed'], result.get('blocker'))


if __name__ == '__main__':
    unittest.main()
