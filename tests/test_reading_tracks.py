import unittest
from scripts.check_reading_tracks import check


class ReadingTracksTests(unittest.TestCase):
    def test_entry_links_and_asset_boundaries(self):
        check()

    def test_missing_design_thumbnail_is_rejected(self):
        from pathlib import Path
        from unittest.mock import patch
        import re
        original = Path.read_text

        def without_thumbnail(path, *args, **kwargs):
            text = original(path, *args, **kwargs)
            if path.name == 'design-browse.md':
                text = re.sub(r'<img src="[^\"]*asplos-2026-pipm-F9[^\"]*"[^>]*>', '', text)
            return text

        with patch.object(Path, 'read_text', without_thumbnail):
            with self.assertRaisesRegex(AssertionError, 'Every full design card needs a thumbnail'):
                check()

    def test_legacy_routes_and_page_size(self):
        from scripts.build_design_navigation import build, check_routes, routes
        build(check=True)
        self.assertGreaterEqual(len(routes()), 260)
        self.assertGreater(check_routes(), 260)

    def test_experimental_legacy_routes_and_page_size(self):
        from scripts.build_experimental_navigation import build, check_routes, routes
        build(check=True)
        self.assertGreaterEqual(len(routes()), 224)
        self.assertGreater(check_routes(), 224)
