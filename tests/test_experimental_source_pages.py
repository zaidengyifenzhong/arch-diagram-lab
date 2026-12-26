"""Public source-page mutations must fail even when image hashes are intact."""
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.validate_experimental_gallery import ROOT, check


class ExperimentalSourcePageTests(unittest.TestCase):
    def test_published_pages_match_manifest(self):
        check()

    def test_missing_or_wrong_public_page_is_rejected(self):
        original = Path.read_text
        target = ROOT / 'experimental/credits-taco-2026-looppoint.md'
        source = 'looppoint_taco2026.pdf#page=17'
        for replacement in ('looppoint_taco2026.pdf#page=999',
                            'looppoint_taco2026.pdf'):
            with self.subTest(replacement=replacement):
                def changed(path, *args, **kwargs):
                    text = original(path, *args, **kwargs)
                    return text.replace(source, replacement) if path == target else text

                with patch.object(Path, 'read_text', changed):
                    with self.assertRaisesRegex(AssertionError,
                                                'taco-2026-looppoint-f5: public source page'):
                        check()
