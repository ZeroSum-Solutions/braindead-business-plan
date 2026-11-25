"""D3 stroke segmentation must consume both dark and light components."""
import itertools
import unittest

import numpy as np

from test_d3_acceptance import d3


class D3GlyphSegmentationProgress(unittest.TestCase):
    def test_uniform_components_keep_their_polarity_and_terminate(self):
        for value, background in ((0., 1.), (1., 0.), (2 / 255 / 12.92, 4 / 255 / 12.92)):
            with self.subTest(value=value, background=background):
                region = np.full((8, 8), value)
                strokes = list(itertools.islice(d3.glyph_ink(region, background), 3))
                self.assertEqual(len(strokes), 1, "the same component must not be re-queued")
                mask, threshold, light = strokes[0]
                self.assertTrue(mask.all())
                self.assertEqual(light, value > background)
                self.assertLess(min(value, background), threshold)
                self.assertLess(threshold, max(value, background))

    def test_background_has_no_strokes(self):
        self.assertEqual(list(d3.glyph_ink(np.full((8, 8), .5), .5)), [])


if __name__ == "__main__":
    unittest.main()
