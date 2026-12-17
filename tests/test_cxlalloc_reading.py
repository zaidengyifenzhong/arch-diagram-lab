import unittest
from scripts.build_cxlalloc_reading import outputs


class CxlallocReadingTests(unittest.TestCase):
    def test_published_views_match_manifest_and_regeneration_is_idempotent(self):
        for path, generated in outputs().items():
            self.assertEqual(path.read_text(), generated, str(path))
